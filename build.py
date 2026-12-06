"""Builds the Y9 Digital Technology student site from site.json.

Every page shares one header, breadcrumb, footer and stylesheet, so a layout
change made here applies to all pages.

Run: python3 build.py            (builds into dist/)
     python3 build.py <folder>   (builds into another folder)
The lesson files are checked first (tools/check_content.py). If there's a mistake,
it says where, and nothing is built.
"""
import json, sys, shutil, html
from pathlib import Path

SRC = Path(__file__).parent
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else SRC / "dist")
sys.dont_write_bytecode = True   # no __pycache__ folder in tools/
sys.path.insert(0, str(SRC / "tools"))
from check_content import check, load_lessons

data = None   # site.json plus every unit's lessons: loaded in load_site(), after the check
e = html.escape


def load_site():
    """site.json, with each unit's lessons read from lessons/<unit>/lesson-NN.json, in order."""
    site = json.loads((SRC / "site.json").read_text(encoding="utf-8"))
    for u in site["units"]:
        u["lessons"] = [{k: v for k, v in l.items() if not k.startswith("_")} for l in load_lessons(u["slug"])]
    return site

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600&display=swap" rel="stylesheet">')

# Minimal unit icons: navy line work, one blue accent (KHS palette). Decorative only.
ICONS = {
    "computer-science": """<svg viewBox="0 0 48 48" aria-hidden="true" focusable="false"><g fill="#69b3e3"><rect x="8" y="8" width="9" height="9"/><rect x="31" y="19.5" width="9" height="9"/><rect x="19.5" y="31" width="9" height="9"/><rect x="31" y="31" width="9" height="9"/></g><g fill="none" stroke="#202657" stroke-width="2.5" stroke-linejoin="round"><rect x="8" y="8" width="9" height="9"/><rect x="19.5" y="8" width="9" height="9"/><rect x="31" y="8" width="9" height="9"/><rect x="8" y="19.5" width="9" height="9"/><rect x="19.5" y="19.5" width="9" height="9"/><rect x="31" y="19.5" width="9" height="9"/><rect x="8" y="31" width="9" height="9"/><rect x="19.5" y="31" width="9" height="9"/><rect x="31" y="31" width="9" height="9"/></g></svg>""",
    "programming": """<svg viewBox="0 0 48 48" aria-hidden="true" focusable="false"><g fill="none" stroke="#202657" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><polyline points="16,14 6,24 16,34"/><polyline points="32,14 42,24 32,34"/></g><line x1="27" y1="11" x2="21" y2="37" stroke="#69b3e3" stroke-width="3" stroke-linecap="round"/></svg>""",
    "vector-character": """<svg viewBox="0 0 48 48" aria-hidden="true" focusable="false"><path d="M8 38 C 14 14, 34 34, 40 10" fill="none" stroke="#202657" stroke-width="3" stroke-linecap="round"/><g stroke="#69b3e3" stroke-width="2"><line x1="8" y1="38" x2="14" y2="22"/><line x1="40" y1="10" x2="34" y2="26"/></g><g fill="#ffffff" stroke="#202657" stroke-width="2.5"><rect x="5" y="35" width="6" height="6"/><rect x="37" y="7" width="6" height="6"/></g><g fill="#69b3e3"><circle cx="14" cy="22" r="3"/><circle cx="34" cy="26" r="3"/></g></svg>""",
}


def lesson_title(lesson):
    return lesson.get("title") or "Title to be added"


# ---------- Lesson page sections (science of learning structure) ----------
# Do now -> one or more cycles of I do / We do / You do -> Exit pass.
# Each lesson lives in its own file: lessons/<unit>/lesson-NN.json.
# A phase can be a plain string, or an object:
#   {"text": "...", "steps": ["..."], "prompts": ["..."], "tools": [{"label": "...", "url": "..."}],
#    "note": "safety or reminder text"}
# Anything missing shows as a clearly marked placeholder.

PH = lambda text: f'<span class="placeholder">{e(text)}</span>'

PHASES = {
    "i":   ("I do", "Watch", 1),
    "we":  ("We do", "Try together", 2),
    "iwe": ("I do, We do", "Watch, then try together", 2),
    "you": ("You do", "Your turn", 3),
}


def phase_marker(filled):
    dots = "".join(f'<span class="dot{" on" if k < filled else ""}"></span>' for k in range(3))
    return f'<span class="release" aria-hidden="true">{dots}</span>'


def learning_intention(l):
    text = e(l["intention"]) if l.get("intention") else PH("Learning intention to be added.")
    wb = l.get("_wb")   # set in build(): the unit workbook file
    btn = (f'<a class="btn ws-btn" href="../worksheets/{e(wb)}" target="_blank" rel="noopener">'
           f'<small>Download (PDF, A4)</small>Unit workbook</a>') if wb else ""
    # An optional short explanation of the lesson's key idea, inside the same box.
    more = f'<p class="explanation">{e(l["explanation"])}</p>' if l.get("explanation") else ""
    return f'<div class="intention"><p><strong>We are learning to:</strong> {text}</p>{more}</div>{btn}'


def tool_links(tools):
    if not tools:
        return ""
    links = "".join(
        f'<li><a class="tool-link" href="{e(t["url"])}" target="_blank" rel="noopener">'
        f'<span>{e(t["label"])}</span><span class="opens">Opens in a new tab ↗</span></a></li>'
        for t in tools)
    return f'<ul class="tools">{links}</ul>'


def more_block(m):
    """A collapsible extra: a title, some text, and optionally a horizontal table (rows of cells;
    the first cell of each row is its label)."""
    parts = [f"<p>{e(t)}</p>" for t in ([m["text"]] if isinstance(m.get("text"), str) else m.get("text", []))]
    if m.get("table"):
        rows = ""
        for row in m["table"]:
            rows += "<tr>" + f'<th scope="row">{e(row[0])}</th>' + "".join(f"<td>{e(c)}</td>" for c in row[1:]) + "</tr>"
        parts.append(f'<div class="more-scroll"><table class="more-table">{rows}</table></div>')
    return f'<details class="more"><summary>{e(m["title"])}</summary><div class="more-body">{"".join(parts)}</div></details>'


def code_block(code):
    """Python code with line numbers (the plan asks for line-numbered code)."""
    lines = code.rstrip("\n").split("\n")
    rows = "".join(f'<span class="ln">{i}</span><span class="cl">{e(t) or " "}</span>' for i, t in enumerate(lines, 1))
    return f'<pre class="code" aria-label="Python code"><code>{rows}</code></pre>'


def video_block(v):
    """A YouTube video with optional start/end (seconds) and section buttons that jump the player."""
    def mmss(t): return f"{int(t)//60}:{int(t)%60:02d}"
    params = []
    if v.get("start"): params.append(f"start={int(v['start'])}")
    if v.get("end"): params.append(f"end={int(v['end'])}")
    q = ("?" + "&amp;".join(params)) if params else ""
    secs = ""
    if v.get("sections"):
        items = []
        for sec in v["sections"]:
            if sec.get("start") is not None:
                end = f' data-end="{int(sec["end"])}"' if sec.get("end") else ""
                items.append(f'<li><a class="vjump" href="https://www.youtube.com/watch?v={e(v["id"])}&amp;t={int(sec["start"])}s" '
                             f'target="_blank" rel="noopener" data-start="{int(sec["start"])}"{end}>'
                             f'<span class="vt">{mmss(sec["start"])}</span>{e(sec["title"])}</a></li>')
            else:
                items.append(f'<li>{e(sec["title"])}</li>')
        pending = any(sec.get("start") is None for sec in v["sections"])
        secs = (f'<p class="vlabel">Jump to a section</p><ol class="vsecs">{"".join(items)}</ol>'
                + (f'<p>{PH("Section start times to be added, so each one opens at the right point.")}</p>' if pending else ""))
    start_t = int(v.get("start") or 0)
    fallback = (f'<p class="vblocked">The video can\'t play inside this page here. '
                f'<a href="https://www.youtube.com/watch?v={e(v["id"])}&amp;t={start_t}s" target="_blank" rel="noopener">'
                f'Watch it on YouTube ↗</a>. The section links below open YouTube at the right point.</p>')
    return (f'{VIDEO_DETECT}<div class="vwrap" data-vid="{e(v["id"])}">{fallback}<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{e(v["id"])}{q}" '
            f'title="{e(v.get("title", "Video"))}" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" '
            f'allowfullscreen loading="lazy"></iframe></div>{secs}</div>')


# Some hosts (such as Claude's preview) block other sites' frames. When that happens, show the YouTube
# link instead of an empty player, and let the section links open YouTube.
VIDEO_DETECT = """<script>(function(){if(window.__y9v)return;window.__y9v=1;
function blocked(){document.documentElement.classList.add("video-blocked","frames-blocked");}
if(/claude/i.test(location.hostname))blocked();
document.addEventListener("securitypolicyviolation",function(ev){if(/^frame-src|^child-src/.test(ev.effectiveDirective||ev.violatedDirective||""))blocked();});})();</script>"""

VIDEO_JUMP = """<script>document.addEventListener("click",function(ev){var b=ev.target.closest(".vjump");if(!b||document.documentElement.classList.contains("video-blocked"))return;ev.preventDefault();
var w=b.closest(".vwrap"),f=w.querySelector("iframe"),u="https://www.youtube-nocookie.com/embed/"+w.dataset.vid+"?autoplay=1&start="+b.dataset.start+(b.dataset.end?"&end="+b.dataset.end:"");
f.src=u;w.querySelectorAll(".vjump").forEach(function(x){x.classList.toggle("on",x===b);});});</script>"""


def frame_block(f):
    """Another site's page shown inside the lesson (only where that site allows it), with a link fallback."""
    url, title = f["url"], f.get("title", "Activity")
    ratio = f.get("ratio", "4/3")
    fit, attrs, script, box = f.get("fit"), "", "", "xframe-box"
    if f.get("size") == "full":     # fills the box's width and the screen's height, at full size (our own tools)
        return (f'{VIDEO_DETECT}<div class="xframe">'
                f'<p class="vblocked"><a href="{e(url)}" target="_blank" rel="noopener">Open the {e(title)} ↗</a></p>'
                f'<div class="xframe-box full"><iframe src="{e(url)}" title="{e(title)}" '
                f'allow="fullscreen" allowfullscreen></iframe></div>'
                f'<a class="embed-open" href="{e(url)}" target="_blank" rel="noopener">Open the {e(title)} ↗</a></div>')
    if fit:     # show the site at the size it needs, scaled to the page (see FRAME_FIT)
        ratio = f'{fit["width"]}/{fit["height"]}'
        attrs = f' data-w="{int(fit["width"])}" data-h="{int(fit["height"])}" data-phone="{int(fit["phoneHeight"])}"'
        script = FRAME_FIT
    return (f'{VIDEO_DETECT}<div class="xframe">'
            f'<p class="vblocked"><a href="{e(url)}" target="_blank" rel="noopener">Open the {e(title)} ↗</a></p>'
            f'<div class="xframe-box" style="aspect-ratio:{e(ratio)}"{attrs}><iframe src="{e(url)}" title="{e(title)}" loading="lazy" '
            f'allow="fullscreen" allowfullscreen></iframe></div>'
            f'<a class="embed-open" href="{e(url)}" target="_blank" rel="noopener">Open the {e(title)} ↗</a></div>{script}')


# A frame with "fit" is drawn at the size the outside site needs, then scaled to the page's width, so it
# never scrolls inside the page. On phones it isn't scaled (the buttons would be too small): it's just taller.
FRAME_FIT = """<script>document.querySelectorAll(".xframe-box[data-w]").forEach(function(b){if(b.dataset.fit)return;b.dataset.fit=1;
var f=b.querySelector("iframe"),w=+b.dataset.w,h=+b.dataset.h;
function fit(){var r=b.clientWidth;if(!r)return;
if(r<480){b.style.aspectRatio="auto";b.style.height=b.dataset.phone+"px";f.style.cssText="";}
else{var s=Math.min(1,r/w);b.style.aspectRatio="auto";b.style.height=Math.ceil(h*s)+"px";
f.style.cssText="width:"+w+"px;height:"+h+"px;transform-origin:0 0;transform:scale("+s+");left:"+Math.max(0,(r-w)/2)+"px";}}
new ResizeObserver(fit).observe(b);fit();});</script>"""


def embed_block(slug):
    """An interactive shown inside a lesson. It sizes itself to the tool (see EMBED_RESIZE).
    The slug may carry options for the tool, such as "pixel-grid?mode=copy"."""
    base, _, query = slug.partition("?")
    q = f"?{query}" if query else ""
    title = next((i["title"] for i in data.get("interactives", []) if i["slug"] == base), base)
    quiz = SRC / "quizzes" / f"{query.removeprefix('set=')}.json"
    if base == "code-quiz" and quiz.exists():     # name the quiz set, because a lesson can have two
        title = json.loads(quiz.read_text(encoding="utf-8"))["title"]
    return (f'<div class="embed"><iframe class="embed-frame" src="../interactives/{e(base)}-embed.html{e(q)}" '
            f'title="{e(title)}" loading="lazy" allow="clipboard-write"></iframe>'
            f'<a class="embed-open" href="../interactives/{e(base)}.html{e(q)}" target="_blank" rel="noopener">'
            f'Open {e(title)} on its own page ↗</a></div>')


# The embed page reports its height; the lesson page sets the matching frame's height.
EMBED_REPORT = """<script>(function(){function send(){if(parent!==window)parent.postMessage({y9h:document.body.getBoundingClientRect().height},"*");}
new ResizeObserver(send).observe(document.body);addEventListener("load",send);
addEventListener("message",function(ev){if(ev.source===parent&&ev.data&&ev.data.y9fit)document.documentElement.style.overflowY="hidden";});})();</script>"""
EMBED_RESIZE = """<script>addEventListener("message",function(ev){if(!ev.data||typeof ev.data.y9h!=="number")return;
document.querySelectorAll("iframe.embed-frame").forEach(function(f){if(f.contentWindow===ev.source){f.style.height=Math.ceil(ev.data.y9h)+"px";ev.source.postMessage({y9fit:1},"*");}});});</script>"""


def rich(content, placeholder, want_tool_slot):
    """Render a phase or stretch body from a string or an object."""
    if not content:
        slot = f'<div class="tool-slot">{PH("Tool or link goes here.")}</div>' if want_tool_slot else ""
        return f"<p>{PH(placeholder)}</p>{slot}"
    if isinstance(content, str):
        content = {"text": content}
    out = []
    if not any(content.get(k) for k in ("text", "steps", "code", "video", "embed", "frame", "prompts", "diagram", "tools")):
        out.append(f"<p>{PH(placeholder)}</p>")
    if content.get("text"):
        out.append(f'<p class="lead">{e(content["text"])}</p>')
    if content.get("steps"):
        out.append('<ol class="steps">' + "".join(f"<li>{e(s)}</li>" for s in content["steps"]) + "</ol>")
    if content.get("diagram"):
        d = content["diagram"]
        svg = (SRC / "diagrams" / f"{d['name']}.svg").read_text(encoding="utf-8")
        pic = f'<div class="diagram" role="img" aria-label="{e(d["alt"])}">{svg}</div>'
        if d.get("side") == "right":     # beside the instruction and steps (underneath on phones)
            out = [f'<div class="beside"><div class="beside-text">{"".join(out)}</div>{pic}</div>']
        else:
            out.append(pic)
    for pr in content.get("prompts", []):
        out.append(f'<p class="prompt">{e(pr)}</p>')
    for code in content.get("code", []):
        out.append(code_block(code))
    if content.get("video"):
        out.append(video_block(content["video"]))
    if content.get("embed"):
        many = content["embed"] if isinstance(content["embed"], list) else [content["embed"]]
        out += [embed_block(slug) for slug in many]
    if content.get("frame"):
        out.append(frame_block(content["frame"]))
    if content.get("toolPlaceholder"):
        out.append(f'<div class="tool-slot">{PH(content["toolPlaceholder"])}</div>')
    if content.get("tools"):
        out.append(tool_links(content["tools"]))
    if content.get("more"):
        out.append(more_block(content["more"]))
    if content.get("note"):
        out.append(f'<p class="note"><strong>Remember:</strong> {e(content["note"])}</p>')
    if content.get("after"):      # an optional extra, shown last and quieter
        out.append(f'<p class="after">{e(content["after"])}</p>')
    return "".join(out)


def do_now(l):
    dn = l.get("doNow")
    if isinstance(dn, dict):           # an activity rather than questions
        body = rich(dn, "Do now to be added.", False)
        ans = ""
    elif dn:
        body = '<ol class="qs">' + "".join(f"<li>{e(x['q'])}</li>" for x in dn) + "</ol>"
        ans_items = "".join(f"<li>{e(x['a'])}</li>" if x.get("a") else f'<li>{PH("Answer to be added.")}</li>' for x in dn)
        ans = f'<details class="answers"><summary>Show answers</summary><ol class="qs">{ans_items}</ol></details>'
    else:
        body = '<ol class="qs">' + "".join(f'<li>{PH(f"Retrieval question {k} to be added.")}</li>' for k in (1, 2, 3)) + "</ol>"
        ans = ('<details class="answers"><summary>Show answers</summary><ol class="qs">'
               + "".join(f'<li>{PH(f"Answer {k} to be added.")}</li>' for k in (1, 2, 3)) + "</ol></details>")
    return f"""
<section class="phase bookend" aria-labelledby="do-now">
  <div class="phase-head"><h2 id="do-now">Do now</h2><span class="sub">Start straight away</span></div>
  {body}{ans}
</section>"""


def cycle_phase(key, content, n_cycle, extra=""):
    name, sub, filled = PHASES[key]
    hid = f"{key}-{n_cycle}"
    body = rich(content, f"{name} content to be added.", key not in ("i", "iwe"))
    return f"""
<section class="phase" aria-labelledby="{hid}">
  <div class="phase-head">{phase_marker(filled)}<h2 id="{hid}">{name}</h2><span class="sub">{sub}</span></div>
  {body}{extra}
</section>"""


def lesson_sections(l):
    cycles = l.get("cycles") or [{}]
    out = [] if l.get("doNow") is False else [do_now(l)]     # "doNow": false means no Do now
    for c_i, c in enumerate(cycles, 1):
        if len(cycles) > 1:
            out.append(f'<p class="cycle-label">Part {c_i} of {len(cycles)}</p>')
        # "stretch": false means this lesson has no Challenge
        stretch = ("" if c.get("stretch") is False else
                   f'<div class="stretch"><h3>Challenge</h3>'
                   f'{rich(c.get("stretch"), "Challenge task to be added (optional).", False)}</div>')
        if c.get("iWeDo"):     # I do and We do run together in one box
            out.append(cycle_phase("iwe", c.get("iWeDo"), c_i))
        else:
            out.append(cycle_phase("i", c.get("iDo"), c_i))
            out.append(cycle_phase("we", c.get("weDo"), c_i))
        out.append(cycle_phase("you", c.get("youDo"), c_i, stretch))
    ep = l.get("exitPass") or {}
    qs = "".join(f"<li>{e(q)}</li>" for q in ep.get("questions", [])) or \
         "".join(f'<li>{PH(f"Exit question {k} to be added.")}</li>' for k in (1, 2))
    intro = f'<p class="lead">{e(ep["text"])}</p>' if ep.get("text") else ""
    hand_in = f'<p class="note"><strong>Hand in:</strong> {e(ep["handIn"])}</p>' if ep.get("handIn") else ""
    # No hand-in line by default: the teacher says how to hand in (teacher, 2 Dec).
    link = f'<a class="btn" href="{e(ep["link"])}" target="_blank" rel="noopener">Hand in your exit pass</a>' if ep.get("link") else ""
    out.append(f"""
<section class="phase bookend" aria-labelledby="exit-pass">
  <div class="phase-head"><h2 id="exit-pass">{e(ep.get("title") or "Exit pass")}</h2><span class="sub">Before you go</span></div>
  {intro}
  <ol class="qs">{qs}</ol>
  {hand_in}{link}
</section>""")
    if l.get("credit"):
        out.append(f'<p class="credit">{e(l["credit"])}</p>')
    return "".join(out)


def page(title, root, crumbs, body):
    """root: relative path back to the site root ('' or '../')."""
    crumb_items = []
    for i, (label, href) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            crumb_items.append(f'<li><span aria-current="page">{e(label)}</span></li>')
        else:
            crumb_items.append(f'<li><a href="{href}">{e(label)}</a></li>')
    crumb_html = (f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(crumb_items)}</ol></nav>'
                  if len(crumbs) > 1 else "")
    return f"""<!DOCTYPE html>
<html lang="en-NZ">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} · {e(data['siteName'])}</title>
{FONTS}
<link rel="stylesheet" href="{root}css/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="site-header">
  <div class="inner">
    <a class="logo" href="{root}index.html"><picture><source media="(max-width: 600px)" srcset="{root}assets/khs-badge-on-navy.png"><img src="{root}assets/khs-logo-light-on-navy.png" alt="{e(data['school'])}: home" width="162" height="56"></picture></a>
    <a class="site-name" href="{root}index.html">{e(data['siteName'])}</a>
  </div>
</header>
{crumb_html}
<main id="main">
{body}
</main>
<footer class="site-footer"><div class="inner">{e(data['school'])} · {e(data['siteName'])}</div></footer>
{EMBED_RESIZE if 'embed-frame' in body else ''}
{VIDEO_JUMP if 'vjump' in body else ''}
</body>
</html>
"""


def clear(folder):
    """Empty the output folder. OneDrive can stop a synced folder being deleted, so a folder
    that won't go is left (empty) and reused."""
    for p in sorted(folder.rglob("*"), key=lambda p: len(p.parts), reverse=True):
        if p.is_dir():
            try:
                p.rmdir()
            except OSError:
                pass
        else:
            p.unlink()


def build():
    if OUT.exists():
        clear(OUT)
    (OUT / "css").mkdir(parents=True, exist_ok=True)
    shutil.copy(SRC / "site.css", OUT / "css" / "site.css")
    shutil.copytree(SRC / "assets", OUT / "assets", dirs_exist_ok=True)
    # A folder in interactives/ is a whole tool with its own files (such as python-debug), copied as it is.
    for tool in (p for p in (SRC / "interactives").iterdir() if p.is_dir()):
        shutil.copytree(tool, OUT / "interactives" / tool.name, dirs_exist_ok=True)
    (OUT / "worksheets").mkdir(exist_ok=True)
    # The unit workbooks are the only printables.
    for pdf in (SRC / "worksheets").glob("*-workbook.pdf"):
        shutil.copy(pdf, OUT / "worksheets" / pdf.name)
    home = ("Home", "index.html")

    # Home
    cards = "".join(
        f'<a class="unit-card" href="{u["slug"]}/index.html"><span class="unit-icon">{ICONS.get(u["slug"], "")}</span><h2>{e(u["name"])}</h2>'
        f'<span class="count">{len(u["lessons"])} lessons</span>'
        f'<span class="go">Open unit →</span></a>'
        for u in data["units"])
    body = (f'<div class="page-head"><h1>Welcome to Year 9 Digital Technology</h1>'
            f'<p>Kia ora! This is where you will find the activities and tools for each lesson. Choose a unit to get started.</p></div>'
            f'<section class="units" aria-label="Units">{cards}</section>')
    (OUT / "index.html").write_text(page(data["siteName"], "", [home], body), encoding="utf-8")

    for u in data["units"]:
        d = OUT / u["slug"]
        d.mkdir(exist_ok=True)
        n = len(u["lessons"])
        unit_crumb = (u["name"], "index.html")

        cards = [
            f'<li><a class="lesson-card" href="lesson-{i:02d}.html"><span class="card-top">'
            f'<span class="num">Lesson {i}</span></span>'
            f'<span class="t">{e(lesson_title(l))}</span></a></li>'
            for i, l in enumerate(u["lessons"], 1)]
        if u.get("sections"):       # lessons grouped under headings (site.json: sections)
            grid, done = "", 0
            for s in u["sections"]:
                grid += (f'<h3 class="section-sub">{e(s["title"])}</h3>'
                         f'<ol class="lesson-grid" start="{done + 1}">{"".join(cards[done:done + s["lessons"]])}</ol>')
                done += s["lessons"]
        else:
            grid = f'<ol class="lesson-grid">{"".join(cards)}</ol>'
        intro = (f'<p>{e(u["intro"])}</p>' if u["intro"] and "to be added" not in u["intro"]
                 else '<p class="placeholder">Unit introduction to be added.</p>')
        goal = (f'<p>{e(u["goal"])}</p>' if u.get("goal")
                else '<p class="placeholder">Big question or goal to be added.</p>')
        booklet = (f'<div class="booklet"><a class="btn" href="../worksheets/{e(u["workbook"]["file"])}" target="_blank" rel="noopener"><small>Download (PDF, A4)</small>Unit workbook</a>'
                   f'</div>'
                   if u.get("workbook") else "")
        body = (f'<div class="unit-head"><span class="unit-icon">{ICONS.get(u["slug"], "")}</span>'
                f'<div class="page-head"><h1>{e(u["name"])}</h1>{intro}</div></div>'
                f'<section class="big-goal" aria-label="Unit goal"><h2>By the end of this unit</h2>{goal}</section>'
                f'{booklet}'
                f'<section aria-labelledby="lessons-h"><h2 id="lessons-h" class="section-h">Lessons</h2>'
                f'{grid}</section>')
        (d / "index.html").write_text(page(u["name"], "../", [("Home", "../index.html"), unit_crumb], body), encoding="utf-8")

        for i, l in enumerate(u["lessons"], 1):
            if u.get("workbook") and l.get("workbook"):
                l["_wb"] = u["workbook"]["file"]
            t = lesson_title(l)
            tasks = lesson_sections(l)
            prev = (f'<a class="btn secondary" href="lesson-{i-1:02d}.html"><small>← Previous lesson</small>{e(lesson_title(u["lessons"][i-2]))}</a>'
                    if i > 1 else f'<a class="btn secondary" href="index.html"><small>← Back to</small>{e(u["name"])}</a>')
            nxt = (f'<a class="btn next" href="lesson-{i+1:02d}.html"><small>Next lesson →</small>{e(lesson_title(u["lessons"][i]))}</a>'
                   if i < n else f'<a class="btn next" href="index.html"><small>Finished the unit →</small>Back to {e(u["name"])}</a>')
            body = (f'<div class="page-head"><span class="kicker">{e(u["name"])} · Lesson {i} of {n}</span>'
                    f'<h1>{e(t)}</h1>{learning_intention(l)}</div>{tasks}'
                    f'<nav class="pager" aria-label="Lesson navigation">{prev}{nxt}</nav>')
            # l["code"] is internal only and is not shown to students.
            (d / f"lesson-{i:02d}.html").write_text(
                page(f"Lesson {i}: {t}", "../", [("Home", "../index.html"), (u["name"], "index.html"), (f"Lesson {i}", "")], body), encoding="utf-8")



def build_interactives():
    """Each interactive gets a site page (with header and footer) and a bare embed page for Google Sites."""
    items = data.get("interactives", [])
    if not items:
        return
    d = OUT / "interactives"
    d.mkdir(exist_ok=True)
    # Every quiz set (quizzes/<set>.json), for the code quiz.
    sets = {f.stem: json.loads(f.read_text(encoding="utf-8")) for f in sorted((SRC / "quizzes").glob("*.json"))}
    (d / "quizzes.js").write_text("window.Y9_QUIZZES=" + json.dumps(sets, ensure_ascii=False) + ";\n", encoding="utf-8")
    for it in items:
        tool = (SRC / "interactives" / f"{it['slug']}.html").read_text(encoding="utf-8")
        body = (f'<div class="page-head"><h1>{e(it["title"])}</h1></div>{tool}')
        (d / f"{it['slug']}.html").write_text(
            page(it["title"], "../", [("Home", "../index.html"), (it["title"], "")], body), encoding="utf-8")
        embed = f"""<!DOCTYPE html>
<html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(it['title'])}</title>{FONTS}
<style>body{{margin:0;padding:16px;font-family:"Montserrat",Arial,sans-serif;font-size:17px;line-height:1.55;color:#000;background:#fff}}
p{{margin:0;max-width:66ch}}</style></head><body>
{tool}
{EMBED_REPORT}
</body></html>
"""
        (d / f"{it['slug']}-embed.html").write_text(embed, encoding="utf-8")

if __name__ == "__main__":
    problems = check()
    if problems:
        print(f"Not built. Found {len(problems)} problem(s) in the content:")
        for p in problems:
            print(" -", p)
        sys.exit(1)
    data = load_site()
    build()
    build_interactives()
    print("Built", sum(1 for _ in OUT.rglob("*.html")), "pages in", OUT)
