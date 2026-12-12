#!/usr/bin/env python3
"""Build or check The SAP Knowledge Graph page.

The page (index.html) is the template (src/template.html) with the knowledge
model (data/sap-knowledge-graph.json) placed where the template says __KG__.

Usage (run from the repository root):
  python3 tools/build.py              render index.html (and CHANGELOG.md) from the template and data
  python3 tools/build.py --check      fail if index.html is out of date with the data
  python3 tools/build.py --extract    copy the JSON out of index.html into the data file
                                      (use this after editing a page built elsewhere)
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "src" / "template.html"
DATA = ROOT / "data" / "sap-knowledge-graph.json"
PAGE = ROOT / "index.html"
CHANGELOG = ROOT / "CHANGELOG.md"
PLACEHOLDER = "__KG__"
OPEN_TAG = '<script type="application/json" id="kg">'

REQUIRED_KEYS = ("meta", "sources", "nodes", "edges", "flows", "clusters")


def load_data():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    missing = [k for k in REQUIRED_KEYS if k not in data]
    if missing:
        sys.exit(f"data file is missing keys: {', '.join(missing)}")
    return data


def validate(data):
    """Basic integrity checks: ids are unique and every reference resolves."""
    problems = []
    ids = [n["id"] for n in data["nodes"]]
    dupes = {i for i in ids if ids.count(i) > 1}
    if dupes:
        problems.append(f"duplicate node ids: {sorted(dupes)}")
    known = set(ids)
    for e in data["edges"]:
        for end in ("from", "to"):
            if e.get(end) not in known:
                problems.append(f"edge {e.get('from')} -> {e.get('to')}: unknown node '{e.get(end)}'")
    for f in data["flows"]:
        for step in f.get("steps", []):
            sid = step if isinstance(step, str) else step.get("node") if isinstance(step, dict) else None
            if isinstance(sid, str) and sid not in known:
                problems.append(f"flow '{f.get('id')}': unknown node '{sid}'")
    return problems


def render(data):
    template = TEMPLATE.read_text(encoding="utf-8")
    if template.count(PLACEHOLDER) != 1:
        sys.exit(f"{TEMPLATE} must contain {PLACEHOLDER} exactly once")
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    # Keep the JSON from closing its <script> element early.
    payload = payload.replace("</", "<\\/")
    return template.replace(PLACEHOLDER, payload)


def changelog_md(data):
    lines = ["# Change log", "",
             "Generated from `meta.changelog` in the data file by `tools/build.py`. Newest first.", ""]
    for entry in data["meta"].get("changelog", []):
        lines.append(f"## {entry.get('version')} ({entry.get('date')})")
        lines.append("")
        lines += [f"- {c}" for c in entry.get("changes", [])]
        lines.append("")
    return "\n".join(lines)


def extract():
    page = PAGE.read_text(encoding="utf-8")
    start = page.index(OPEN_TAG) + len(OPEN_TAG)
    end = page.index("</script>", start)
    data = json.loads(page[start:end])
    DATA.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {DATA.relative_to(ROOT)} (guide version {data['meta'].get('guideVersion')})")


def main(argv):
    if "--extract" in argv:
        extract()
        return
    data = load_data()
    problems = validate(data)
    if problems:
        print("warnings:", *problems, sep="\n  ")
    html = render(data)
    if "--check" in argv:
        current = PAGE.read_text(encoding="utf-8") if PAGE.exists() else ""
        if current != html:
            sys.exit("index.html is out of date: run python3 tools/build.py")
        print("index.html is up to date")
        return
    PAGE.write_text(html, encoding="utf-8")
    CHANGELOG.write_text(changelog_md(data), encoding="utf-8")
    meta = data["meta"]
    print(f"built index.html: guide version {meta.get('guideVersion')}, "
          f"{len(data['nodes'])} topics, {len(data['edges'])} connections, {len(data['flows'])} journeys")


if __name__ == "__main__":
    main(sys.argv[1:])
