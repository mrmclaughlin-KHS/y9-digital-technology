"""Checks the lesson files for mistakes before the site is built.

Run on its own:  python3 tools/check_content.py
It also runs automatically at the start of build.py, and on GitHub before every publish.
If it finds a problem, it says which unit, lesson and part, and nothing is published.
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def where(unit_name, path):
    """Turn a JSON path like [9, 'cycles', 0, 'iDo'] into 'Computer Science lesson 10 > cycles 1 > iDo'."""
    parts = []
    for i, p in enumerate(path):
        if i == 0 and isinstance(p, int):
            parts.append(f"{unit_name} lesson {p + 1}")
        elif isinstance(p, int):
            parts.append(str(p + 1))
        else:
            parts.append(str(p))
    return " > ".join(parts) or unit_name


def check():
    problems = []
    try:
        site = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
    except json.JSONDecodeError as err:
        return [f"site.json, line {err.lineno}: {err.msg}. (Often a missing or extra comma, or a missing quote mark.)"]

    slugs = {i["slug"] for i in site.get("interactives", [])}
    for i in site.get("interactives", []):
        if not (ROOT / "interactives" / f"{i['slug']}.html").exists():
            problems.append(f"site.json: interactive '{i['slug']}' has no file interactives/{i['slug']}.html")

    try:
        import jsonschema
        schema = json.loads((ROOT / "schemas" / "lessons.schema.json").read_text(encoding="utf-8"))
        validator = jsonschema.Draft7Validator(schema)
    except ImportError:
        validator = None
        print("Note: jsonschema isn't installed, so only basic checks ran. (pip install jsonschema)")

    for unit in site["units"]:
        f = ROOT / "lessons" / f"{unit['slug']}.json"
        if not f.exists():
            continue
        name = unit["name"]
        try:
            lessons = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError as err:
            problems.append(f"{f.relative_to(ROOT)}, line {err.lineno}: {err.msg}. "
                            "(Often a missing or extra comma, or a missing quote mark.)")
            continue
        if validator:
            for err in sorted(validator.iter_errors(lessons), key=lambda x: list(x.absolute_path)):
                # A box can be text or an object: report the most useful reason, not "not valid under any".
                while err.context:
                    err = max(err.context, key=lambda x: (x.validator != "type", len(x.absolute_path)))
                msg = err.message
                if err.validator == "additionalProperties":
                    known = err.schema.get("properties", {})
                    unknown = [k for k in err.instance if k not in known and not k.startswith("_")]
                    msg = (f"unknown part name {', '.join(repr(k) for k in unknown)}. "
                           f"Check the spelling. Parts allowed here: {', '.join(known)}.")
                problems.append(f"{where(name, list(err.absolute_path))}: {msg}")
        if len(lessons) != len(unit["lessons"]):
            problems.append(f"{f.relative_to(ROOT)} has {len(lessons)} lessons but site.json lists "
                            f"{len(unit['lessons'])} for {name}.")
        prefix = {"computer-science": "cs", "programming": "pr", "vector-character": "vc"}.get(unit["slug"], unit["slug"])
        for n, l in enumerate(lessons, 1):
            if not isinstance(l, dict):
                continue
            if l.get("workbook") and not (ROOT / "worksheets" / f"{prefix}-lesson-{n:02d}.html").exists():
                problems.append(f"{name} lesson {n}: marked \"workbook\": true but worksheets/{prefix}-lesson-{n:02d}.html is missing.")
            for c_i, c in enumerate(l.get("cycles") or [], 1):
                for phase, content in (c.items() if isinstance(c, dict) else []):
                    if isinstance(content, dict) and content.get("embed"):
                        base = content["embed"].split("?")[0]
                        if base not in slugs:
                            problems.append(f"{name} lesson {n} > cycles > {c_i} > {phase}: embed '{base}' "
                                            "isn't one of the interactives listed in site.json.")
    return problems


if __name__ == "__main__":
    found = check()
    if found:
        print(f"Found {len(found)} problem(s):")
        for p in found:
            print(" -", p)
        sys.exit(1)
    print("Content check passed.")
