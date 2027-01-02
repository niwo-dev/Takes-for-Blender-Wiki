"""The `ui_view`, `ui_howto` and `ui_mark` macros: what they put into a page, and which
pages fail the build.

    python -m pytest --rootdir <wiki> <wiki>/dev/test_ui_macros.py
"""

import importlib.util
from pathlib import Path

import pytest

SPEC = importlib.util.spec_from_file_location(
    "wiki_macros", Path(__file__).resolve().parents[1] / "macros.py")
macros = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(macros)


class Page:
    url = "features/external_files/"


class Env:
    def __init__(self):
        self.variables, self.page = {}, Page()

    def macro(self, function):
        setattr(self, function.__name__, function)
        return function


@pytest.fixture
def env(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    macros.UI_DIR.mkdir(parents=True)
    for name, text in (("kit.css", "a{}"), ("player.js", "go()")):
        (macros.UI_DIR / name).write_text(text, encoding="utf-8")
    for marks in (None, ["a", "b"]):
        path = macros.ui_view_file("tab", 560, marks=marks)
        path.write_text("<span>copy</span>\n", encoding="utf-8")
    env = Env()
    macros.define_env(env)
    return env


def test_marks_give_a_file_of_their_own():
    plain = macros.ui_view_file("tab", 560)
    one = macros.ui_view_file("tab", 560, marks=["a", ("b", "c")])
    ends = macros.ui_view_file("tab", 560, until=("b", "c"))
    assert ends == macros.ui_view_file("tab", 560, until=["b", "c"])
    assert ends not in (plain, macros.ui_view_file("tab", 560, until="b"))
    assert one == macros.ui_view_file("tab", 560, marks=["a", ["b", "c"]])
    assert one != plain
    assert one != macros.ui_view_file("tab", 560, marks=["a"])


def test_the_start_page_links_the_stylesheet_from_the_site_root(env):
    link = env.ui_view("tab", 560).split("<span", 1)[0]
    assert macros.ui_start_link(macros.UI_DIR / "kit.css") == link.replace(
        "../../assets/ui/", "wiki/assets/ui/")


def test_only_a_marked_copy_loads_the_player(env):
    first = env.ui_view("tab", 560)
    assert first.startswith('<link rel="stylesheet" href="../../assets/ui/')
    assert "<script" not in first
    marked = env.ui_view("tab", 560, marks=["a", "b"])
    assert "<link" not in marked and marked.endswith(
        '"></script>') and 'src="../../assets/ui/player.js?v=' in marked
    assert "\n" not in first + marked


def test_a_number_in_the_text_is_the_kit_mark(env):
    assert env.ui_mark(2) == (
        '<span class="tks-replica is-inline" data-search-exclude>'
        '<span class="ui-mark" tabindex="0" data-ui-mark="2">2</span></span>')


def write_page(env, *pieces):
    """The page as it stands after its macros ran."""
    env.markdown = "\n\n".join(pieces)


def copy_of(env, marks):
    if marks:
        macros.ui_view_file("tab", 560, marks=marks).write_text(
            "<span>copy</span>", encoding="utf-8")
    return env.ui_view("tab", 560, marks=marks)


def test_a_page_with_every_number_passes(env):
    write_page(env, env.ui_mark(2), copy_of(env, ["a", "b"]), env.ui_mark(1),
               env.ui_mark(1))
    macros.on_post_page_macros(env)
    # the next page starts clean
    env.page = Page()
    write_page(env, "plain")
    macros.on_post_page_macros(env)


def test_each_section_has_a_marked_copy_of_its_own(env):
    write_page(env, "# Page",
               "## One", env.ui_mark(1), env.ui_mark(2),
               copy_of(env, ["a", "b"]),
               "## Two", env.ui_mark(1),
               # not a heading: a line of a fenced block
               "```text\n# comment\n```",
               copy_of(env, ["a"]),
               "### Three { #three }", copy_of(env, ["a", "b"]),
               env.ui_mark(1), env.ui_mark(2))
    macros.on_post_page_macros(env)


@pytest.mark.parametrize("numbers, copies, told", [
    ((1, 2, 3), (["a", "b"],), "ui_mark\\(3\\).*2 parts"),
    ((1,), (["a", "b"],), "no ui_mark for part 2"),
    ((0, 1, 2), (["a", "b"],), "ui_mark\\(0\\)"),
    ((1,), (None,), "no marked copy"),
    ((1, 2), (["a", "b"], ["a"]), "one marked copy")])
def test_a_section_whose_numbers_do_not_match_fails(env, numbers, copies, told):
    write_page(env, "## Fine", env.ui_mark(1), copy_of(env, ["a"]),
               "## Wrong", *[env.ui_mark(n) for n in numbers],
               *[copy_of(env, marks) for marks in copies])
    with pytest.raises(ValueError,
                       match="external_files.*section 'Wrong'.*" + told):
        macros.on_post_page_macros(env)


NOTES = """??? ui-notes "What the numbers mean"
    1. **One.** Says one.
    2. **Two.** Says two.
       More of two.
"""


def test_a_list_of_notes_stands_for_the_numbers(env):
    write_page(env, "## Parts", copy_of(env, ["a", "b"]), NOTES)
    macros.on_post_page_macros(env)
    env.page = Page()
    # the text may still show a number, and only one the copy has
    write_page(env, "## Parts", env.ui_mark(1), copy_of(env, ["a", "b"]), NOTES)
    macros.on_post_page_macros(env)


@pytest.mark.parametrize("marks, told", [
    (["a"], "2 notes.*1 parts"), (["a", "b", "c"], "2 notes.*3 parts"),
    (None, "notes but no marked copy")])
def test_a_list_of_notes_that_does_not_match_fails(env, marks, told):
    write_page(env, "## Parts", copy_of(env, marks), NOTES)
    with pytest.raises(ValueError, match=told):
        macros.on_post_page_macros(env)


def test_a_number_does_not_belong_to_the_copy_of_another_section(env):
    write_page(env, "## Text", env.ui_mark(1), "## Copy",
               copy_of(env, ["a"]))
    with pytest.raises(ValueError, match="section 'Text'.*no marked copy"):
        macros.on_post_page_macros(env)


def test_a_missing_player_is_named(env):
    (macros.UI_DIR / "player.js").unlink()
    with pytest.raises(FileNotFoundError, match="player.js.*build_wiki_view"):
        env.ui_view("tab", 560, marks=["a", "b"])


def _howtos(*names):
    for name in names:
        macros.ui_howto_file(name).write_text("<span>how-to</span>\n",
                                              encoding="utf-8")


def test_a_how_to_has_a_file_of_its_own():
    assert macros.ui_howto_file("tab") != macros.ui_view_file("tab")
    assert macros.ui_howto_file("tab").parent == macros.UI_DIR


def test_a_page_links_stylesheet_and_player_once_for_all_its_how_tos(env):
    _howtos("one", "two")
    first, second = env.ui_howto("one"), env.ui_howto("two")
    assert first.startswith('<link rel="stylesheet" href="../../assets/ui/')
    assert 'src="../../assets/ui/player.js?v=' in first
    assert first.endswith('"></script>')
    marked = env.ui_view("tab", 560, marks=["a", "b"])
    for later in (second, marked):
        assert "<link" not in later and "<script" not in later
    assert "\n" not in first + second
    # a how-to is no marked copy: the numbers belong to the tour alone
    write_page(env, first, second, env.ui_mark(1), env.ui_mark(2), marked)
    macros.on_post_page_macros(env)
    env.page = Page()
    assert "<script" in env.ui_howto("two")


def test_a_missing_how_to_names_the_file_and_the_export(env):
    with pytest.raises(FileNotFoundError, match="nothing.*build_wiki_view"):
        env.ui_howto("nothing")
