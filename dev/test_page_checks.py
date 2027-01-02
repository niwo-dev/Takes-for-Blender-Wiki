"""The stamps of `page_checks.py`: what opens a checked part again.

    python -m pytest --rootdir <wiki> <wiki>/dev/test_page_checks.py
"""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import page_checks  # noqa: E402

PAGE = """---
icon: x
---
# Rules

Intro.

## :material-shape: Types

Text of the types.

```
## no heading, this is code
```

## Pick { #assign }

{{ ui_view('pop', marks=['A']) }}

### Detail

More.
"""


FAULT = {"part": "rules", "wrong": "Old name.", "fix": "Write the new one.",
         "who": "text", "weight": "high", "proof": "ops.py:1 def pick():"}


@pytest.fixture
def wiki(tmp_path, monkeypatch):
    docs, takes = tmp_path / "docs", tmp_path / "takes"
    (docs / "assets/ui").mkdir(parents=True)
    takes.mkdir()
    (docs / "rules.md").write_text(PAGE, encoding="utf-8")
    picture = docs / page_checks.macros.ui_view_file(
        "pop", marks=["A"]).relative_to("docs")
    picture.write_text("<p>A</p>", encoding="utf-8")
    (takes / "ops.py").write_text(
        "def pick():\n    return 1\n\n\nclass Row:\n    def draw(self):\n"
        "        pass\n", encoding="utf-8")
    monkeypatch.setattr(page_checks, "WIKI", tmp_path)
    monkeypatch.setattr(page_checks, "STORE", tmp_path / "checks.json")
    return tmp_path, docs / "rules.md", picture, takes


def reasons(takes):
    return {p: why for p, why in page_checks.open_parts(takes)}


def stamp_all(takes):
    for part in page_checks.parts():
        page_checks.stamp(part, ["ops.py::pick"], takes, "2027-01-02")


def test_a_part_is_a_level_two_section_with_its_sub_headings(wiki):
    parts = page_checks.parts()
    assert list(parts) == ["rules", "rules#types", "rules#assign"]
    assert "### Detail" in parts["rules#assign"]
    assert "no heading" in parts["rules#types"]


def test_a_new_part_is_open_and_a_stamped_one_is_not(wiki):
    assert set(reasons(wiki[3]).values()) == {"new"}
    stamp_all(wiki[3])
    assert reasons(wiki[3]) == {}


def test_changed_text_opens_only_its_own_part(wiki):
    _, page, _, takes = wiki
    stamp_all(takes)
    page.write_text(PAGE.replace("Text of", "Words of"), encoding="utf-8")
    assert reasons(takes) == {"rules#types": "text changed"}


def test_line_ends_and_spaces_change_nothing(wiki):
    _, page, _, takes = wiki
    stamp_all(takes)
    page.write_bytes(PAGE.replace("\n", " \r\n").encode("utf-8"))
    assert reasons(takes) == {}


def test_a_changed_picture_opens_the_part_that_shows_it(wiki):
    _, _, picture, takes = wiki
    stamp_all(takes)
    picture.write_text("<p>B</p>", encoding="utf-8")
    assert reasons(takes) == {"rules#assign": "picture changed"}


def test_changed_code_counts_only_when_the_named_piece_changed(wiki):
    takes = wiki[3]
    stamp_all(takes)
    code = (takes / "ops.py").read_text("utf-8")
    (takes / "ops.py").write_text(code.replace("pass", "x = 2"), encoding="utf-8")
    assert reasons(takes) == {}
    (takes / "ops.py").write_text(code.replace("return 1", "return 2"),
                                  encoding="utf-8")
    assert set(reasons(takes).values()) == {"Takes code changed: ops.py::pick"}


def test_a_stamp_refuses_code_and_parts_that_do_not_exist(wiki):
    with pytest.raises(SystemExit):
        page_checks.stamp("rules", ["ops.py::gone"], wiki[3], "2027-01-02")
    with pytest.raises(SystemExit):
        page_checks.stamp("rules#gone", [], wiki[3], "2027-01-02")


def test_a_part_with_an_open_fault_takes_no_stamp(wiki):
    takes = wiki[3]
    page_checks.add_faults([FAULT])
    with pytest.raises(SystemExit):
        page_checks.stamp("rules", [], takes, "2027-01-02")
    page_checks.close_fault(1)
    page_checks.stamp("rules", [], takes, "2027-01-02")
    assert "rules" not in reasons(takes)


def test_faults_keep_their_number_and_need_a_known_hand(wiki):
    page_checks.add_faults([FAULT, FAULT])
    page_checks.close_fault(1)
    page_checks.add_faults([FAULT])
    stored = json.loads(page_checks.STORE.read_text("utf-8"))
    assert [f["id"] for f in stored["faults"]] == [2, 3]
    for field in ("who", "weight", "part"):
        with pytest.raises(SystemExit):
            page_checks.add_faults([dict(FAULT, **{field: "unknown"})])


def test_the_table_starts_with_the_heavy_faults(wiki):
    page_checks.add_faults([dict(FAULT, weight="low"), dict(FAULT, weight="high")])
    assert [line[:5] for line in page_checks.table().splitlines()[2:]] == [
        "| 2 |", "| 1 |"]
