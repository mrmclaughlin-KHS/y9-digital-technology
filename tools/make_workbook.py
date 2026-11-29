"""Build a unit workbook: the only printable for the unit.

Makes worksheets/<prefix>-workbook.pdf: A4 pages in reading order. The school printers turn it
into a folded booklet, so it stays as plain A4 pages here. Every page but the cover gets a faint
page number at the bottom.

Order: cover, then each lesson's worksheet (one or two sides), in lesson order, then Notes
pages so the total is a multiple of 4. A two-sided worksheet always lands on a facing spread
(a Notes page is added before it if needed), so the "Turn over" tag is hidden in the workbook.

Usage: python3 tools/make_workbook.py                     (every unit that has a workbook)
       python3 tools/make_workbook.py computer-science    (one unit)
Needs: pip install -r requirements.txt ; python3 -m playwright install chromium
The fonts come from the fonts/ folder, so the PDF looks the same on any computer.
If any page's content is too tall for A4, it stops and says which page, instead of making a PDF.
"""
import io, json, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
from check_content import load_lessons   # lessons/<unit>/lesson-NN.json, in order
WS = ROOT / "worksheets"
PREFIX = {"computer-science": "cs", "programming": "pr", "vector-character": "vc"}

site = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
units = sys.argv[1:] or [u["slug"] for u in site["units"] if u.get("workbook")]

FONTS = "".join(
    f'@font-face{{font-family:"{fam}";src:url("{(ROOT / "fonts" / f"{fam}[wght].ttf").as_uri()}");font-weight:100 900}}'
    for fam in ("Montserrat", "Gelasio"))
HIDE = ".side-tag{visibility:hidden}"


class TooTall(Exception):
    pass


def render(page, html):
    page.goto(html.as_uri())
    page.add_style_tag(content=FONTS + HIDE)
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(300)
    tall = page.evaluate("[...document.querySelectorAll('.sheet')].map((s, i) => s.scrollHeight > s.clientHeight + 1 ? i + 1 : 0).filter(Boolean)")
    if tall:
        raise TooTall(f"{html.relative_to(ROOT)}: side {', '.join(map(str, tall))} is too tall for A4. "
                      "Shorten the wording or remove a line, then try again.")
    return PdfReader(io.BytesIO(page.pdf(format="A4", print_background=True, prefer_css_page_size=True)))


# Faint page numbers at the bottom of every page except the cover.
from reportlab.pdfgen import canvas
from reportlab.lib.colors import Color


def number_stamp(n, w, h):
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=(w, h))
    c.setFillColor(Color(0.55, 0.58, 0.63))   # light grey: visible but quiet
    c.setFont("Helvetica", 8)
    c.drawCentredString(w / 2, 5.5 * 72 / 25.4, str(n))   # 5.5 mm above the bottom edge
    c.save()
    buf.seek(0)
    return PdfReader(buf).pages[0]



def make(unit):
    prefix = PREFIX[unit]
    lessons = load_lessons(unit)
    # Each lesson with "workbook": true has its pages in worksheets/<prefix>-lesson-NN.html
    sources = [(n, WS / f"{prefix}-lesson-{n:02d}.html")
               for n, l in enumerate(lessons, 1) if l.get("workbook")]
    with sync_playwright() as p:
        # Use the system Chrome if Playwright's own browser isn't installed.
        try:
            browser = p.chromium.launch()
        except Exception:
            browser = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        page = browser.new_page()
        pages = list(render(page, WS / f"{prefix}-workbook-cover.html").pages)
        page_map = {}
        notes = render(page, WS / "notes-page.html").pages[0]
        for n, src in sources:
            ws = list(render(page, src).pages)
            # A two-sided worksheet must start on a left (even) page so its sides face each other.
            if len(ws) > 1 and len(pages) % 2 == 0:
                pages.append(notes)
            page_map[n] = list(range(len(pages) + 1, len(pages) + len(ws) + 1))
            pages += ws
        browser.close()

    while len(pages) % 4:
        pages.append(notes)

    reading = PdfWriter()
    for i, pg in enumerate(pages, 1):
        reading.add_page(pg)
        if i > 1:
            out = reading.pages[-1]
            out.merge_page(number_stamp(i, float(out.mediabox.width), float(out.mediabox.height)))
    out_a4 = WS / f"{prefix}-workbook.pdf"
    reading.write(out_a4)

    print(f"{unit}: {len(pages)} pages ({len(sources)} lessons) -> {out_a4.name}; lesson pages: {page_map}")


if __name__ == "__main__":
    try:
        for u in units:
            make(u)
    except TooTall as err:
        print("Workbook not made:", err)
        sys.exit(1)
