"""What is checked on the wiki, and which faults are open.

Do text and picture of a part say the same, and does Takes really work so? Only
a person can tell, so a checked part keeps a stamp and is skipped next time. A
part is the top of a page or one `##` section, named `features/rules#assigning-a-rule`.
The stamp falls when the part's text, one of its UI copies or the Takes code
named in the stamp changes.

    python dev/page_checks.py open [page ...] --takes <add-on folder>
    python dev/page_checks.py stamp <part> [--code file.py::Name ...] --takes <add-on folder>
    python dev/page_checks.py faults                  # the open faults as a table
    python dev/page_checks.py add <faults.json>       # rows with part, wrong, fix, who, weight, proof
    python dev/page_checks.py close <number>

The add-on folder is `takes_for_blender` of the version the wiki describes.
"""

import argparse
import ast
import datetime
import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import required_anchors  # noqa: E402

WIKI = Path(__file__).resolve().parents[1]
STORE = WIKI / "dev" / "page_checks.json"
# raise it when a field changes its meaning; an older file must then be converted
FORMAT = 1
# written by a generator from another source: checked there
GENERATED = ("roadmap/", "changelog/", "assets/", "_data/")
WHO = {
    "text": "Text",
    "other-picture": "Another picture that exists",
    "new-picture": "New picture from WikiShot",
    "takes": "Takes add-on",
}

# high: the reader does the wrong thing or cannot go on; medium: learns something
# false or searches; low: the rest
WEIGHT = ("high", "medium", "low")

_spec = importlib.util.spec_from_file_location("wiki_macros", WIKI / "macros.py")
macros = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(macros)

CALL = re.compile(r"\{\{\s*((?:ui_view|ui_howto)\(.*?\))\s*\}\}")
SECTION = re.compile(r"##\s+(.*?)\s*$")


def parts():
    """`{part: its Markdown}` of every page, in page order."""
    found = {}
    docs = WIKI / "docs"
    for path in sorted(docs.rglob("*.md")):
        page = path.relative_to(docs).with_suffix("").as_posix()
        if page.startswith(GENERATED):
            continue
        name, fence = page, None
        found[name] = ""
        for line in path.read_text(encoding="utf-8").splitlines():
            mark = macros.FENCE.match(line)
            if mark and (fence is None or mark.group(1).startswith(fence)):
                fence = mark.group(1) if fence is None else None
            head = None if fence else SECTION.match(line)
            if head:
                explicit = required_anchors.EXPLICIT_ID.search(head.group(1))
                anchor = (explicit.group(1) if explicit
                          else required_anchors.slug(head.group(1)))
                name = "%s#%s" % (page, anchor)
                if name in found:
                    sys.exit("two sections of one name: " + name)
                found[name] = ""
            found[name] += line.rstrip() + "\n"
    return found


def _hash(text):
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]


def pictures(markdown):
    """`{file name: hash}` of the UI copies a part shows."""
    files = {}
    for call in CALL.findall(markdown):
        node = ast.parse(call, mode="eval").body
        args = [ast.literal_eval(a) for a in node.args]
        named = {k.arg: ast.literal_eval(k.value) for k in node.keywords}
        path = getattr(macros, node.func.id + "_file")(*args, **named)
        files[path.name] = _hash((WIKI / path).read_text(encoding="utf-8"))
    return files


def code_hash(place, takes):
    """The hash of `file.py` or of one function or class `file.py::Name` below
    the add-on folder; None when it is gone."""
    name, _, piece = place.partition("::")
    path = Path(takes) / name
    if not path.is_file():
        return None
    text = path.read_text(encoding="utf-8")
    if not piece:
        return _hash(text)
    for node in ast.walk(ast.parse(text)):
        if getattr(node, "name", None) == piece:
            return _hash(ast.get_source_segment(text, node))
    return None


def load():
    if not STORE.is_file():
        return {"format": FORMAT, "next_fault": 1, "stamps": {}, "faults": []}
    data = json.loads(STORE.read_text(encoding="utf-8"))
    if data["format"] != FORMAT:
        sys.exit("%s has format %s, this script reads %s"
                 % (STORE.name, data["format"], FORMAT))
    return data


def save(data):
    data["stamps"] = dict(sorted(data["stamps"].items()))
    STORE.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n",
                     encoding="utf-8", newline="\n")


def open_parts(takes, pages=()):
    """`(part, why)` of each part that needs a check."""
    stamps = load()["stamps"]
    for part, markdown in parts().items():
        if pages and part.partition("#")[0] not in pages:
            continue
        held = stamps.get(part)
        if held is None:
            yield part, "new"
        elif held["text"] != _hash(markdown):
            yield part, "text changed"
        elif held["pictures"] != pictures(markdown):
            yield part, "picture changed"
        else:
            moved = [c for c, h in held["code"].items()
                     if code_hash(c, takes) != h]
            if moved:
                yield part, "Takes code changed: " + ", ".join(moved)


def stamp(part, code, takes, date):
    """Keep that `part` is checked, as it is now."""
    every, data = parts(), load()
    if part not in every:
        sys.exit("no such part: " + part)
    if any(f["part"] == part for f in data["faults"]):
        sys.exit("%s has an open fault" % part)
    held = {c: code_hash(c, takes) for c in code}
    gone = [c for c, h in held.items() if h is None]
    if gone:
        sys.exit("not in the add-on: " + ", ".join(gone))
    data["stamps"][part] = {"date": date, "text": _hash(every[part]),
                            "pictures": pictures(every[part]), "code": held}
    save(data)


def add_faults(rows):
    every, data = parts(), load()
    for row in rows:
        if row["part"] not in every:
            sys.exit("no such part: " + row["part"])
        if row["who"] not in WHO:
            sys.exit("who is one of: " + ", ".join(WHO))
        if row["weight"] not in WEIGHT:
            sys.exit("weight is one of: " + ", ".join(WEIGHT))
        data["faults"].append({"id": data["next_fault"], **{
            k: row[k] for k in ("part", "who", "weight", "wrong", "fix", "proof")}})
        data["next_fault"] += 1
    save(data)


def close_fault(number):
    data = load()
    left = [f for f in data["faults"] if f["id"] != number]
    if len(left) == len(data["faults"]):
        sys.exit("no open fault %s" % number)
    data["faults"] = left
    save(data)


def table():
    lines = ["| No. | Weight | Part | What is wrong | Fix | Who |",
             "|---|---|---|---|---|---|"]
    for f in sorted(load()["faults"],
                    key=lambda f: (WEIGHT.index(f["weight"]), f["id"])):
        cells = [str(f["id"]), f["weight"], f["part"], f["wrong"], f["fix"],
                 WHO[f["who"]]]
        lines.append("| %s |" % " | ".join(c.replace("|", "\\|") for c in cells))
    return "\n".join(lines)


def main():
    ask = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    does = ask.add_subparsers(dest="do", required=True)
    one = does.add_parser("open")
    one.add_argument("pages", nargs="*")
    one.add_argument("--takes", required=True)
    one = does.add_parser("stamp")
    one.add_argument("part")
    one.add_argument("--code", nargs="*", default=[])
    one.add_argument("--takes", required=True)
    does.add_parser("faults")
    does.add_parser("add").add_argument("file")
    does.add_parser("close").add_argument("number", type=int)
    got = ask.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    if got.do == "open":
        rows = list(open_parts(got.takes, got.pages))
        for part, why in rows:
            print("%-60s %s" % (part, why))
        print("%d open" % len(rows))
    elif got.do == "stamp":
        stamp(got.part, got.code, got.takes, datetime.date.today().isoformat())
    elif got.do == "faults":
        print(table())
    elif got.do == "add":
        add_faults(json.loads(Path(got.file).read_text(encoding="utf-8")))
    else:
        close_fault(got.number)


if __name__ == "__main__":
    main()
