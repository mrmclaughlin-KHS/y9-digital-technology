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
A worksheet can show a quiz with <div data-quiz="reading-1"></div>. The questions come from quizzes/reading-1.json,
so the workbook and the site always have the same questions. Students circle an answer. The choices are
mixed up (the same way every time), with the right answer spread evenly over A, B, C and D.

If any page's content is too tall for A4, or a line of code is too wide, it stops and says which page, instead of making a PDF.
"""
import html, io, json, random, sys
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


QUIZ = """
[data-quiz]{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6mm}
.qcol{display:flex;flex-direction:column;justify-content:space-between;gap:2mm}   /* each question is only as tall as it needs */
.pq{display:flex;flex-direction:column;gap:.8mm;min-width:0}
.pq p{font-size:8.8pt;font-weight:600;line-height:4mm}
.pq .work{display:flex;flex-wrap:wrap;gap:1mm;flex:1}
.pq pre{background:#f3f6f8;padding:.8mm 1.5mm;font-size:9pt;line-height:3.65mm;overflow:hidden;flex:none;min-width:37mm;max-width:100%}
/* The choices: A B over C D, beside the code, or under it if the code is wide. */
.pq .opts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:1fr;flex:1 1 0;min-width:0}
.pq .opts div{display:flex;align-items:center;gap:1mm;padding-left:1mm;border:1px solid var(--lb);margin:0 -1px -1px 0;min-height:5mm;
  font:8.4pt/3.5mm Consolas,"Liberation Mono","DejaVu Sans Mono",monospace;white-space:pre-wrap;overflow:hidden}
.pq .opts b{flex:none;width:2.6mm;font-family:Montserrat,Arial,sans-serif;color:var(--navy);font-weight:600}
.pq .wide .opts{flex:none;width:100%}
"""


class TooTall(Exception):
    pass


def quiz_html(name):
    """The questions of one quiz set, numbered down the first column and then the second."""
    def text(s):
        return html.escape(s, quote=False)

    quiz = json.loads((ROOT / "quizzes" / f"{name}.json").read_text(encoding="utf-8"))
    def choices(q):
        options = [o for o in q["options"] if o != q["answer"]]
        dice.shuffle(options)
        options.insert(places.pop(), q["answer"])
        return "".join(f"<div><b>{letter}</b><span>{text(o)}</span></div>" for letter, o in zip("ABCDEFGH", options))

    dice = random.Random(name)
    places = []                  # where each right answer goes
    while len(places) < len(quiz["questions"]):
        places += [0, 1, 2, 3]
    places = [min(p, len(q["options"]) - 1) for p, q in zip(places, quiz["questions"])]
    dice.shuffle(places)

    def wide(q):
        return " wide" if max(map(len, q.get("code", "").split("\n"))) > 30 else ""

    cells = [
        f'<div class="pq"><p>{n}. {text(q.get("question") or "What does this program output?")}</p>'
        f'<div class="work{wide(q)}"><pre>{text(q.get("code", ""))}</pre><div class="opts">{choices(q)}</div></div></div>'
        for n, q in enumerate(quiz["questions"], 1)]
    half = (len(cells) + 1) // 2
    columns = "".join(f'<div class="qcol">{"".join(col)}</div>' for col in (cells[:half], cells[half:]))
    return {"columns": columns}


def render(page, html_file):
    page.goto(html_file.as_uri())
    for name in page.evaluate("[...document.querySelectorAll('[data-quiz]')].map(d => d.dataset.quiz)"):
        page.evaluate("""([name, q]) => {
            const d = document.querySelector(`[data-quiz="${name}"]`);
            d.innerHTML = q.columns;
        }""", [name, quiz_html(name)])
    page.add_style_tag(content=FONTS + HIDE + QUIZ)
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(300)
    tall = page.evaluate("[...document.querySelectorAll('.sheet')].map((s, i) => s.scrollHeight > s.clientHeight + 1 ? i + 1 : 0).filter(Boolean)")
    if tall:
        raise TooTall(f"{html_file.relative_to(ROOT)}: side {', '.join(map(str, tall))} is too tall for A4. "
                      "Shorten the wording or remove a line, then try again.")
    wide = page.evaluate("[...document.querySelectorAll('pre, .pq .work, .pq .opts div')].filter(p => p.scrollWidth > p.clientWidth + 1).map(p => p.textContent)")
    if wide:
        raise TooTall(f"{html_file.relative_to(ROOT)}: this is too wide for its box: {wide[0]!r}")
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
