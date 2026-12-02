"""Checks the lesson files for mistakes before the site is built.

Run on its own:  python3 tools/check_content.py
It also runs automatically at the start of build.py, and on GitHub before every publish.
If it finds a problem, it says which file, lesson and part, and nothing is published.

Each lesson is its own file: lessons/<unit>/lesson-01.json, lesson-02.json, and so on.
The number in the file name sets the lesson's place in the unit.
"""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LESSON_NAME = re.compile(r"lesson-(\d\d)\.json")
JSON_HINT = "(Often a missing or extra comma, or a missing quote mark.)"


def lesson_files(unit_slug):
    """The unit's lesson files, in lesson order."""
    folder = ROOT / "lessons" / unit_slug
    return sorted(folder.glob("lesson-*.json")) if folder.exists() else []


def load_lessons(unit_slug):
    """Every lesson in the unit, in order. Run check() first: this doesn't explain mistakes."""
    return [json.loads(f.read_text(encoding="utf-8")) for f in lesson_files(unit_slug)]


def where(label, path):
    """Turn a JSON path like ['cycles', 0, 'iDo'] into 'label > cycles > 1 > iDo'."""
    return " > ".join([label] + [str(p + 1) if isinstance(p, int) else str(p) for p in path])


def check_quiz(f):
    """Checks one quiz set. Runs each program in Python, to be sure the answer given is what it really outputs."""
    rel, problems = f.relative_to(ROOT).as_posix(), []
    try:
        questions = json.loads(f.read_text(encoding="utf-8"))["questions"]
    except json.JSONDecodeError as err:
        return [f"{rel}, line {err.lineno}: {err.msg}. {JSON_HINT}"]
    except (KeyError, TypeError):
        return [f"{rel}: it needs a list of \"questions\"."]
    for n, q in enumerate(questions, 1):
        label = f"{rel}, question {n}"
        missing = [k for k in ("options", "answer", "why") if not q.get(k)] + ([] if q.get("code") or q.get("question") else ["code"])
        if missing:
            problems.append(f"{label}: missing {', '.join(missing)}.")
            continue
        if q["options"].count(q["answer"]) != 1 or len(set(q["options"])) != len(q["options"]):
            problems.append(f"{label}: the answer must be one of the options, and no option can appear twice.")
        strays = [k for k in q.get("feedback", {}) if k not in q["options"] or k == q["answer"]]
        if strays:
            problems.append(f"{label}: feedback for {strays[0]!r}, which isn't one of the wrong options.")
        if q.get("code"):
            # "value": the answer is what that variable holds at the end. Otherwise it's what the program outputs.
            # "output" is the exact output, when the answer says it in words (such as "Nothing is printed").
            want, code = q.get("output", q["answer"]), q["code"]
            if q.get("value"):
                code += f"\nprint('=END=')\nprint({q['value']})"
            try:
                run = subprocess.run([sys.executable, "-I", "-X", "utf8", "-c", code], stdin=subprocess.DEVNULL,
                                     capture_output=True, text=True, encoding="utf-8", timeout=10)
                got = run.stdout.split("=END=\n")[-1].rstrip("\n") if run.returncode == 0 else f"an error ({run.stderr.strip().splitlines()[-1]})"
            except subprocess.TimeoutExpired:
                got = "nothing: it never stops"
            if got != want:
                problems.append(f"{label}: the answer is {q['answer']!r}, but the program gives {got!r}.")
    return problems


def check():
    problems = []
    try:
        site = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
    except json.JSONDecodeError as err:
        return [f"site.json, line {err.lineno}: {err.msg}. {JSON_HINT}"]

    slugs = {i["slug"] for i in site.get("interactives", [])}
    for i in site.get("interactives", []):
        if not (ROOT / "interactives" / f"{i['slug']}.html").exists():
            problems.append(f"site.json: interactive '{i['slug']}' has no file interactives/{i['slug']}.html")

    quizzes = sorted((ROOT / "quizzes").glob("*.json"))
    for f in quizzes:
        problems += check_quiz(f)

    try:
        import jsonschema
        schema = json.loads((ROOT / "schemas" / "lessons.schema.json").read_text(encoding="utf-8"))
        validator = jsonschema.Draft7Validator(schema)
    except ImportError:
        validator = None
        print("Note: jsonschema isn't installed, so only basic checks ran. (pip install jsonschema)")

    for unit in site["units"]:
        name, folder = unit["name"], ROOT / "lessons" / unit["slug"]
        files = lesson_files(unit["slug"])
        if not files:
            problems.append(f"{name}: no lesson files. Add lessons/{unit['slug']}/lesson-01.json.")
            continue

        if unit.get("sections") and sum(s["lessons"] for s in unit["sections"]) != len(files):
            problems.append(f"site.json: {name}'s sections add up to {sum(s['lessons'] for s in unit['sections'])} lessons, "
                            f"but there are {len(files)} lesson files.")

        # File names must be lesson-01.json, lesson-02.json, ... with no gaps.
        for stray in sorted(set(folder.glob("*.json")) - set(files)):
            problems.append(f"lessons/{unit['slug']}/{stray.name}: lesson files must be named lesson-01.json, lesson-02.json, and so on.")
        numbers = [int(m.group(1)) for f in files if (m := LESSON_NAME.fullmatch(f.name))]
        if numbers != list(range(1, len(numbers) + 1)):
            expected = ", ".join(f"lesson-{n:02d}.json" for n in range(1, len(numbers) + 1) if n not in numbers)
            problems.append(f"{name}: the lesson files skip a number. Missing: {expected or 'check the numbering'}. "
                            "Rename the files so they run 01, 02, 03 and so on, in order.")

        prefix = {"computer-science": "cs", "programming": "pr", "vector-character": "vc"}.get(unit["slug"], unit["slug"])
        for f in files:
            n = int(LESSON_NAME.fullmatch(f.name).group(1)) if LESSON_NAME.fullmatch(f.name) else 0
            rel = f.relative_to(ROOT).as_posix()
            label = f"{name} lesson {n} ({rel})"
            try:
                l = json.loads(f.read_text(encoding="utf-8"))
            except json.JSONDecodeError as err:
                problems.append(f"{rel}, line {err.lineno}: {err.msg}. {JSON_HINT}")
                continue
            if validator:
                for err in sorted(validator.iter_errors(l), key=lambda x: list(x.absolute_path)):
                    # A box can be text or an object: report the most useful reason, not "not valid under any".
                    while err.context:
                        err = max(err.context, key=lambda x: (x.validator != "type", len(x.absolute_path)))
                    msg = err.message
                    if err.validator == "additionalProperties":
                        known = err.schema.get("properties", {})
                        unknown = [k for k in err.instance if k not in known and not k.startswith("_")]
                        msg = (f"unknown part name {', '.join(repr(k) for k in unknown)}. "
                               f"Check the spelling. Parts allowed here: {', '.join(known)}.")
                    elif err.validator == "pattern" and list(err.absolute_path) == ["code"]:
                        msg = f"'{err.instance}' isn't a plan code. Use the form CS4, PR2 or V1."
                    problems.append(f"{where(label, list(err.absolute_path))}: {msg}")
            if not isinstance(l, dict):
                continue
            if l.get("workbook") and not (ROOT / "worksheets" / f"{prefix}-lesson-{n:02d}.html").exists():
                problems.append(f"{label}: marked \"workbook\": true but worksheets/{prefix}-lesson-{n:02d}.html is missing.")
            elif l.get("workbook"):
                for name in re.findall(r'data-quiz="([^"]*)"', (ROOT / "worksheets" / f"{prefix}-lesson-{n:02d}.html").read_text(encoding="utf-8")):
                    if name not in [q.stem for q in quizzes]:
                        problems.append(f"worksheets/{prefix}-lesson-{n:02d}.html: there is no quizzes/{name}.json.")
            dn = l.get("doNow")
            for c_i, c in enumerate(([{"doNow": dn}] if isinstance(dn, dict) else []) + (l.get("cycles") or []), 0 if isinstance(dn, dict) else 1):
                for phase, content in (c.items() if isinstance(c, dict) else []):
                    diagram = content.get("diagram") if isinstance(content, dict) else None
                    if isinstance(diagram, dict) and not (ROOT / "diagrams" / f"{diagram.get('name')}.svg").exists():
                        problems.append(f"{label} > cycles > {c_i} > {phase}: there is no diagrams/{diagram.get('name')}.svg.")
                    embeds = content.get("embed") if isinstance(content, dict) else None
                    spot = f"{label} > {'' if phase == 'doNow' else f'cycles > {c_i} > '}{phase}"
                    for embed in [embeds] if isinstance(embeds, str) else embeds or []:
                        base = embed.split("?")[0]
                        m = re.search(r"[?&]set=([^&]+)", embed)
                        if base == "code-quiz" and (not m or m.group(1) not in [q.stem for q in quizzes]):
                            problems.append(f"{spot}: there is no quizzes/{m.group(1) if m else '(none)'}.json.")
                        if base not in slugs:
                            problems.append(f"{spot}: embed '{base}' isn't one of the interactives listed in site.json.")
    return problems


if __name__ == "__main__":
    found = check()
    if found:
        print(f"Found {len(found)} problem(s):")
        for p in found:
            print(" -", p)
        sys.exit(1)
    print("Content check passed.")
