"""
MkDocs hook: the NIWO page frame around every wiki page.

Header, menu rail, pinned columns, home page and footer are built here from the
nav in `mkdocs.yml`, so a new page shows up by itself. The content pages stay
untouched: own icons and the name "Feature Tracker" are put in at build time,
because `docs/roadmap/` and `docs/changelog/` are generated on every deploy.

  hooks/niwo/parts.json    drawings, buttons, and which Material icon becomes
                           which NIWO icon
  hooks/niwo/elements.md   the hidden page with every element, for the owner
  docs/overrides/main.html the template that places the parts
  docs/stylesheets/niwo.css, docs/javascripts/niwo.js   look and behaviour
"""

import gzip
import hashlib
import json
import re
from html import escape, unescape
from pathlib import Path
from urllib.parse import urlsplit

from mkdocs.plugins import event_priority
from mkdocs.structure.files import File
from mkdocs.utils import get_relative_url

HERE = Path(__file__).parent / "niwo"
PARTS = json.loads((HERE / "parts.json").read_text(encoding="utf-8"))
ELEMENTS = "elements.md"

# Section title in mkdocs.yml -> icon in the rail
SECTION_ICONS = {
    "Start here": "download",
    "Course": "play",
    "Guides": "list",
    "How it works": "tree",
    "Look it up": "search",
    "Help": "question",
    "What's new": "changelog",
}
# The four course stages on the home page: number, name, size
STAGES = [
    ("1", "Learn the basics", "36 lessons, 2 h 48"),
    ("2", "Cameras, lights, looks", "20 lessons, 1 h 36"),
    ("3", "Render and deliver", "16 lessons, 1 h 17"),
    ("4", "Work faster", "7 lessons, 33 min"),
]

NAV = []   # [(section, icon, [(group, [page title])])]
URLS = {}  # {(section, page title): url}
HOME = ""


# ---------------------------------------------------------------- small parts
def icon(name, size=24, width=1.4):
    ink, accent = PARTS["icons"][name]
    return (
        f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
        f'stroke="currentColor" stroke-width="{width * 24 / size:.2f}" stroke-linecap="round" '
        f'stroke-linejoin="round" aria-hidden="true">{ink}<g class="bl">{accent}</g></svg>'
    )


ARROW = '<span class="pf" aria-hidden="true">→</span>'
CHEVRON = PARTS["chevron"]
CROSS = PARTS["cross"]


def page_link(page, section, css="", after=""):
    url = URLS.get((section, page)) or next(
        (u for (_, p), u in URLS.items() if p == page), None
    )
    if url is None:
        raise KeyError(f"niwo_theme: no page called {page!r} in the nav")
    return (
        f'<a href="{{{{{url}}}}}" class="{css}" data-p="{escape(page)}" '
        f'data-s="{escape(section)}"><span>{escape(page)}</span>{after}</a>'
    )


def groups(section, pages, wrap):
    out = ""
    for group, titles in pages:
        head = f"<p>{escape(group)}</p>" if group else ""
        items = "".join(f"<li>{page_link(t, section)}</li>" for t in titles)
        out += f"{wrap}{head}<ul>{items}</ul></div>"
    return out


def accordion():
    return "".join(
        f'<details data-sec="{escape(name)}"><summary>{icon(ico, 22)}<span>{escape(name)}</span>'
        f'{CHEVRON}</summary>{groups(name, pages, "<div class=gr>")}</details>'
        for name, ico, pages in NAV
    )


def columns():
    return "".join(
        f'<div class="li" data-sec="{escape(name)}" hidden><strong>{escape(name)}</strong>'
        f'<div class="lb"><div>{groups(name, pages, "<div>")}</div></div></div>'
        for name, _, pages in NAV
    )


def pin(label, pressed, side):
    return (
        f'<button type="button" class="nd" data-{side} aria-pressed="{pressed}" '
        f'aria-label="{label}">{PARTS["pin"]}</button>'
    )


# ---------------------------------------------------------------- page frame
def header(links, version):
    small = f"<small>v{escape(version)}</small>" if version else ""
    return (
        '<header class="hk"><div class="rn ko">'
        f'<button type="button" class="mb" data-mobil aria-expanded="false" aria-label="Menu">{icon("menu", 24)}{CROSS}</button>'
        f'<a href="{{{{{HOME}}}}}" class="lo" data-home aria-label="NIWO Docs">{PARTS["wordmark"]}</a>'
        f'<div class="pw"><a class="pw-1" href="{{{{{HOME}}}}}"><span class="pn"><b>Takes</b>{small}</span></a></div>'
        "@@SEARCH@@"
        f'<a class="ge" href="{links["shop"]}">Get Takes {ARROW}</a>'
        f'<button type="button" class="lu" data-lupe aria-expanded="false" aria-label="Search">{icon("search", 24)}{CROSS}</button>'
        "</div></header>"
    )


def phone_menu(links):
    return (
        f'<div class="mm-o"><button type="button" data-mobil aria-label="Close">{CROSS.replace(" ix-x", "")}</button><b>Takes</b></div>'
        f'{accordion()}{PARTS["phone_switches"]}<a class="bt mm-k" href="{links["shop"]}">Get Takes {ARROW}</a>'
    )


def rail(page, elements_url):
    buttons = "".join(
        f'<button type="button" data-sch="{escape(n)}" data-sec="{escape(n)}" aria-expanded="false">'
        f"{icon(i, 28, 1.5)}<span>{escape(n)}</span></button>"
        for n, i, _ in NAV
    )
    # Shown only in a browser that has opened the page before (niwo.js)
    here = " data-da" if page and page.file.src_uri == ELEMENTS else ""
    buttons += (
        f'<a data-team hidden rel="nofollow" href="{{{{{elements_url}}}}}"{here}>'
        f'{icon("design-system", 28, 1.5)}<span>Elements</span></a>'
    )
    return (
        f'<div class="sa"><nav class="sc" aria-label="Docs">{buttons}</nav></div>'
        f'<div class="po" hidden>{pin("Keep open", "false", "nadel")}{columns()}</div>'
        f'<div class="fp" hidden>{pin("Unpin", "true", "nadel")}{columns()}</div>'
    )


def contents_column(page):
    links = "".join(
        f'<a href="{u.url}" data-anker="1">{re.sub("<[^>]+>", "", u.title)}</a>'
        for t in page.toc
        for u in t.children
    )
    if not links:
        return ""
    block = f'<div class="tl"><strong>On this page</strong><div class="lb">{links}</div></div>'
    return (
        f'<aside class="tf" hidden>{pin("Unpin", "true", "nadelr")}{block}</aside>'
        '<div class="sr"><div class="sc"><button type="button" data-tocr aria-expanded="false">'
        f'{icon("list", 28, 1.5)}<span>On this page</span></button></div></div>'
        f'<div class="tp" hidden>{pin("Keep open", "false", "nadelr")}{block}</div>'
    )


def help_row():
    rows = (
        ("question", "Something looks wrong?", "Find what you see, read what to check first.", "Troubleshooting", "Help"),
        ("search", "Look up a button", "Every panel and setting, one short line each.", "Navigation Panel", "Look it up"),
        ("changelog", "What’s new", "What just came, and what comes next.", "Changelog", "What's new"),
    )
    out = ""
    for ico, title, text, page, section in rows:
        out += (
            f'<a href="{{{{{URLS[(section, page)]}}}}}" data-p="{escape(page)}" data-s="{escape(section)}">'
            f"{icon(ico, 30, 1.5)}<span><b>{title}</b><small>{text}</small></span>{ARROW}</a>"
        )
    return f'<div class="hi">{out}</div>'


def home(links):
    course = next(pages for name, _, pages in NAV if name == "Course")
    stages = [titles for group, titles in course if group]
    first = stages[0][0]
    way = ""
    for (number, name, size), titles in zip(STAGES, stages):
        items = "".join(
            f'<li><a href="{{{{{URLS[("Course", t)]}}}}}" data-p="{escape(t)}" data-s="Course">'
            f"<i></i><span>{escape(t)}</span></a></li>"
            for t in titles
        )
        way += f"<section><header><em>{number}</em><h2>{name}</h2><small>{size}</small></header><ol>{items}</ol></section>"
    return (
        '<div class="a-k"><div><h1>Takes for Blender</h1>'
        '<p class="un">Every shot, look and render setting in <b>one Blender file</b>.</p><div class="f-b">'
        f'<a href="{{{{{URLS[("Course", first)]}}}}}" class="bt" data-p="{escape(first)}" data-s="Course">Start the course {ARROW}</a>'
        f'{page_link("Install Takes", "Start here", "f-i", ARROW)}'
        f'<a class="bt f-g" href="{links["shop"]}">Get Takes {ARROW}</a></div></div>'
        f'<div class="a-b">{PARTS["picture"]}</div></div>'
        '<div class="f-k"><h2>Learn it step by step</h2>'
        "<p>The course has four stages. <b>Stage 1 is enough</b> for real work.</p></div>"
        f'<div class="d-w">{way}</div>'
        '<p class="d-o">The videos are not online yet. Every lesson already has <b>its pages to read</b>.</p>'
        f"{help_row()}"
    )


def footer(links, year):
    return (
        f'<footer><div class="rn"><a href="{links["home"]}" class="lo" aria-label="NIWO">{PARTS["mark"]}</a>'
        f'<nav><a href="{links["support"]}">Support</a><a href="{links["imprint"]}">Impressum</a>'
        f'<a href="{links["privacy"]}">Datenschutz</a></nav><span class="ve">© {year} NIWO</span></div></footer>'
        f'{PARTS["floating"]}'
    )


def relative(html, page=None, root=""):
    """`{{url}}` in an href becomes the address as seen from this page. The 404
    page is served at any address, so it gets full paths from `root`."""
    return re.sub(
        r'href="\{\{(.*?)\}\}"',
        lambda m: f'href="{get_relative_url(unescape(m[1]), page.url) if page else root + unescape(m[1])}"',
        html,
    )


# ---------------------------------------------------------------- text at build time
def own_icons(markdown, src):
    """Headings, cards and the tracker get own icons. An icon that stands for a
    button of the add-on, in a sentence or a table, stays as it is."""
    everywhere = src.startswith("roadmap/") or src == ELEMENTS
    fenced, out = False, []
    for line in markdown.split("\n"):
        if re.match(r"\s*(```|~~~)", line):
            fenced = not fenced
        heading = re.match(r"\s*#", line)

        def swap(m):
            name = PARTS["material"].get(m[1])
            card = ".lg" in line[m.end() : m.end() + 14]
            if fenced or not name or m[1] == "circle" or not (heading or everywhere or card):
                return m[0]
            return f":niwo-{name}:"

        swapped = re.sub(r":material-([a-z0-9-]+):", swap, line)
        out.append(swapped.replace(":octicons-arrow-right-24:", ":niwo-arrow:"))
    return "\n".join(out)


def on_config(config):
    """A changed stylesheet gets a new address by itself, so no browser keeps the old one."""
    sheet = Path(config["docs_dir"]) / "stylesheets" / "niwo.css"
    mark = hashlib.md5(sheet.read_bytes()).hexdigest()[:8]
    config["extra_css"] = [
        re.sub(r"\?v=.*", f"?v={mark}", css) if "niwo.css" in css else css
        for css in config["extra_css"]
    ]
    return config


def on_files(files, config):
    files.append(
        File.generated(config, ELEMENTS, content=(HERE / ELEMENTS).read_text(encoding="utf-8"))
    )
    return files


@event_priority(100)  # before the macros put the add-on's own icons in
def on_page_markdown(markdown, page, config, files):
    src = page.file.src_uri
    markdown = (
        markdown.replace("[Roadmap](", "[Feature Tracker](")
        .replace("__Roadmap__", "__Feature Tracker__")
        .replace("View the roadmap", "Open the tracker")
        .replace(":octicons-arrow-right-24: Roadmap]", ":octicons-arrow-right-24: Feature Tracker]")
    )
    if src == "roadmap/index.md":  # the anchor stays #roadmap
        markdown = markdown.replace("# Roadmap", "# Feature Tracker { #roadmap }", 1)
    return own_icons(markdown, src)


def on_nav(nav, config, files):
    global HOME
    HOME = nav.homepage.url if nav.homepage else ""
    NAV.clear()
    URLS.clear()

    def pages_in(items):
        for item in items:
            if item.is_page:
                yield item
            elif item.is_section:
                yield from pages_in(item.children)

    for section in nav.items:
        if not section.is_section:
            continue
        blocks = [(c.title, list(pages_in([c]))) for c in section.children if not c.is_page]
        loose = [c for c in section.children if c.is_page]
        if loose:
            blocks.insert(0, ("", loose))
        listed = []
        for group, pages in blocks:
            titles = []
            for p in pages:
                title = re.sub(r"^[A-D]\d · ", "", p.title or "") or (
                    "What’s New" if section.title == "What's new" else "Overview"
                )
                URLS[(section.title, title)] = p.file.url
                titles.append(title)
            listed.append((group, titles))
        NAV.append((section.title, SECTION_ICONS.get(section.title, "list"), listed))
    return nav


def script_url(config):
    script = Path(config["docs_dir"]) / "javascripts" / "niwo.js"
    return "javascripts/niwo.js?v=" + hashlib.md5(script.read_bytes()).hexdigest()[:8]


def on_template_context(context, template_name, config):
    if template_name != "404.html":
        return context
    links = config["extra"]["niwo"]
    root = urlsplit(config["site_url"] or "/").path
    elements = "elements/" if config["use_directory_urls"] else "elements.html"
    version = config["extra"].get("addon_version")
    context["niwo"] = {
        "header": relative(header(links, version), root=root).split("@@SEARCH@@"),
        "menu": relative(phone_menu(links), root=root),
        "rail": relative(rail(None, elements), root=root),
        "footer": footer(links, context["build_date_utc"].year),
        "script": script_url(config),
        "missing": True,
    }
    return context


def on_page_context(context, page, config, nav):
    links = config["extra"]["niwo"]
    elements = "elements/" if config["use_directory_urls"] else "elements.html"
    section, title = next((k for k, u in URLS.items() if u == page.file.url), ("", ""))
    if page.file.src_uri.startswith("roadmap/"):
        section, title = "What's new", "Feature Tracker"
    if page.file.src_uri == ELEMENTS:
        section, title = "", "Elements"
    context["niwo"] = {
        "header": relative(header(links, config["extra"].get("addon_version")), page).split("@@SEARCH@@"),
        "menu": relative(phone_menu(links), page),
        "rail": relative(rail(page, elements), page),
        "toc": contents_column(page),
        "home": relative(home(links), page) if page.is_homepage else "",
        "footer": footer(links, context["build_date_utc"].year),
        "section": section,
        "page": title,
        "hidden": page.file.src_uri == ELEMENTS,
        "script": script_url(config),
    }
    return context


def on_post_build(config):
    site = Path(config["site_dir"])
    # The hidden page is not for search engines
    sitemap = site / "sitemap.xml"
    if sitemap.exists():
        text = re.sub(
            r"\s*<url>(?:(?!</url>).)*?/elements(?:/|\.html)</loc>.*?</url>",
            "",
            sitemap.read_text(encoding="utf-8"),
            flags=re.S,
        )
        sitemap.write_text(text, encoding="utf-8")
        with gzip.open(str(sitemap) + ".gz", "wb") as fh:
            fh.write(text.encode())
    # The drawn panels have their own light and dark switch. kit.css is
    # generated and ties them to the page mode, so that tie is cut in the build.
    kit = site / "assets" / "ui" / "kit.css"
    if kit.exists():
        text = kit.read_text(encoding="utf-8")
        tie = '[data-md-color-scheme="default"] .md-typeset .tks-replica,[data-ui-theme="light"]'
        kit.write_text(text.replace(tie, '[data-ui-theme="light"]'), encoding="utf-8")
