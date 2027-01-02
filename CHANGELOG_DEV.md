# Changelog (technical)

Mirror of [CHANGELOG.md](CHANGELOG.md) with the full detail: causes, file
references, and the reasoning behind each decision. Same sections, same
numbering, so an entry can be traced across both files.

Same scope as the mirror: **technical work only** — build, theme, navigation,
generators, CI. Page wording and content edits are not logged in either file.

## [Unreleased]

### Added

1. 🟢 **A Progress column on the roadmap board.** Every card already carried a
   `## Phases` checklist, but the board only exposed it on hover, so the page
   could not answer "how far along is this" without pointing at each row in
   turn. The count is produced in the add-on repo
   (`Takes-for-Blender/dev/scripts/build_wiki_roadmap.py`, `phases_count()` and
   `progress_cell()`), which reads the SAME lines `phases_tooltip()` renders, so
   the number and the hover checklist cannot disagree. Plain bullets count as
   OPEN work, not as no work: an untouched idea reads `0/6`, and an em dash
   would hide how big it is.

   This repo owns the presentation. `docs/stylesheets/extra.css`: the board's
   fixed layout gained a fourth narrow column, so Progress takes
   `nth-child(4)` and When moves to `nth-child(5)`. The width is 7.8em and it
   was measured, not guessed — at 7.2em the twelve widest cells
   (`18/18 · 100%`) overflowed by 2px and the header sat flush against its sort
   caret. At 7.8em all 169 cells and the header fit on one line at 1500, 1280,
   1024 and 768px, with the Item column still taking 286-411px. Tabular figures
   and `--md-default-fg-color--light` keep the column reading as numbers beside
   the item names rather than competing with them.

   `docs/javascripts/roadmap-sort.js` needed no code change — it already reads
   `data-sort`. Its header comment was corrected: the generator writes the
   share zero-padded to three digits (`075-003`) because the sorter compares
   keys as STRINGS, and the visible "100%" would otherwise land between "1/4"
   and "29%". Ties break on the done count.

   Verified on the live site 2026-09-20 after the deploy went green: 169
   `data-sort="NNN-NNN"` cells and four sortable Progress headers, one per
   table. An earlier check that counted the word "Progress" was worthless — it
   matched the "In Progress" section headings.

2. 🟢 **A section reached by an anchor link gets a fading color band.**
   `docs/javascripts/manual-target-mark.js` (registered in `mkdocs.yml`) runs on
   `document$` and `hashchange`, finds the `:target` heading and lays an
   absolutely positioned overlay over it and its section, up to the next
   heading of the same or higher level. A 12 % accent band with a 3 px accent
   bar; it holds 4 s, fades over 1 s, ignores clicks, moves with a resize, and drops the
   fade under `prefers-reduced-motion`. `docs/stylesheets/extra.css` also
   styles `::target-text` at 30 % accent, the mark a browser draws for the
   add-on's `:~:text=` links. Measured in headless Chrome: heading top and
   page height are identical with and without the band, so nothing moves.
   Commit `4b4b746` (before rebase).

3. 🟢 **A focus pop-up shows only the linked section, with its words marked.**
   `docs/javascripts/manual-target-mark.js` stays the one home of the section
   walk (`sectionNodes`; `sectionBox` reuses it). On the FIRST `document$`
   emission with a hash that names an h2–h6, and on a click on a heading's
   title text, it clones the section into a `role="dialog"` box over a
   `.tks-focus-scrim`; the scrim joins the shared `.md-overlay, .tks-toc-scrim`
   blur rule in `extra.css`, so the menu, the contents panel and the pop-up
   share one backdrop. In-page jumps, `hashchange`, instant navigation and the
   `¶` permalink open nothing. Cloned ids are stripped or suffixed so tabs,
   `<details>` and code copy work inside. Scroll is locked with the scrollbar
   gap filled; page scroll, heading position and document height measure
   identical before open and after close. Closing (scrim, Esc, ×) hands focus
   back to the heading (no focus ring: the band marks it) and starts the
   existing 4 s band; no band runs while the pop-up is open.

   The add-on's `:~:text=` words are marked inside the clone as
   `mark.tks-text-mark`. Browsers hide the directive from `location`, so the
   words are read from wherever the engine leaves them, first load only:
   Chromium keeps them in the navigation timing entry's `name`, Firefox in
   `navigation.currentEntry.url`; an engine that keeps them in the hash gets
   the hash stripped from `:~:` on. WebKit hides them from every script
   source, so Safari shows the pop-up without marked words and marks the page
   itself after close; the owner accepted that limit on 2026-11-03 rather
   than add a second copy of the words to the add-on's links. The mark colour
   lives once, in `--tks-text-mark-bg`, read by `::target-text` and
   `.tks-text-mark` in separate rules (a shared selector list would be dropped
   whole by an engine without `::target-text`).

   Diagrams: Material draws each `mermaid` block into a host with a CLOSED
   shadow root, which `cloneNode` never copies, so the first build showed an
   empty box where the flowchart sits. Elements a clone cannot carry (the
   `MOVE` constant: diagram hosts, the undrawn source `pre`, `iframe`,
   `video`, `audio`, `canvas`, `object`, `embed`, open shadow roots) are now
   MOVED into the pop-up while it is open, with a same-size hollow left on
   the page, and moved back on every way of closing. The slot is tracked, not
   the node, so a diagram Material draws while it sits in the pop-up still
   goes home. The box width (`fitWidth`) follows resizes and late scrollbars
   through a `ResizeObserver`, so the pop-up text column stays the page's.

   Probe: `dev/check_section_focus.py` + `dev/probe_section_focus.js`, 105/105
   in Chromium; a sweep of 83 pages, 495 sections and 2252 blocks compares
   every page block with its pop-up twin, 0 mismatches. Playwright pass in
   Chromium, Firefox and WebKit, except WebKit's pop-up marks as above.
   Commits `257fdb3e`, `16008476`, `3b0a6804`, `0b6d89fe`, `be080762`
   (before rebase).

4. 🔴 **Pages can show drawn copies of the add-on's panels, in light and dark mode, with numbers that belong to the text and short click animations.**
   Three macros in `macros.py`: `ui_view(set, width, marks=[…])` places a still
   copy, `ui_mark(n)` prints the matching number in a sentence, `ui_howto(name)`
   places a click animation. The copies are generated HTML files in
   `docs/assets/ui/`, with their own `kit.css` and font, and a reader cannot
   click the controls in them. A missing file fails the build with the page's
   name. `player.js` runs the tours and the animations; its back, play and next
   buttons come with each player.

   `docs/javascripts/manual-target-mark.js` moves a player (`data-tks-move`)
   into the section pop-up instead of copying it, because a copy loses its
   listeners.

   `dev/test_ui_macros.py`: 16 passed. `dev/wiki_gate.py` passes against the
   add-on's main of 2027-01-01.

5. 🟢 **The NIWO page frame.** `hooks/niwo_theme.py` builds header, rail, pinned
   columns, home page and footer from the nav in `mkdocs.yml`;
   `docs/overrides/main.html` places them, `docs/stylesheets/niwo.css` and
   `docs/javascripts/niwo.js` give look and behaviour. Drawings, buttons and
   the map from Material icons to own icons live in `hooks/niwo/parts.json`,
   the icons in `docs/overrides/.icons/niwo/`. Links to the website are under
   `extra.niwo` in `mkdocs.yml`.

   No content page was edited for it. Own icons and the name Feature Tracker
   are put in by `on_page_markdown`, because `docs/roadmap/` and
   `docs/changelog/` are generated on every deploy.

   `navigation.instant` is off: niwo.js runs once per page. Pages fade with a
   cross-document view transition and are fetched ahead on hover.
   `manual-target-mark.js` remembers the first page of a visit in
   `sessionStorage`, so the pop-up still opens only on entry.

   No longer loaded, files kept: `nav-icons.js`, `toc-icons.js`,
   `footer-nav-sticky.js`, `changelog-toc.js`, `toc-min-pill.js`,
   `toc-popover.js`.

   The 404 page is drawn by `on_template_context` with full paths.
   Confirmed by the owner on the live site 2027-01-02.
6. 🟢 **Light and dark.** Without a choice the page follows
   `prefers-color-scheme`; a choice is kept in `localStorage` (`nwdk`, drawn
   panels `nwdu`). `assets/ui/kit.css` ties the panels to the page mode;
   `on_post_build` cuts that tie in the built file, so the generated source
   stays as it is. Confirmed by the owner on the live site 2027-01-02.
7. 🟢 **Accessibility switches** in `niwo.js`, kept in `localStorage` (`nwsicht`).
   Confirmed by the owner on the live site 2027-01-02.
8. 🟢 **Hidden Elements page** at `elements/`, generated from
   `hooks/niwo/elements.md`. Not in the menu, the search or the sitemap, and
   `noindex`. Its button appears only in a browser that has opened the page
   once. The page also links to the page editor, which had its button in the
   old header.

   Checked: strict build without a warning, all 1226 add-on links land, text
   and anchors of all pages unchanged, `verify_wiki.py` passes.

   Live proof 2027-01-02: the page shows 16 numbered sections, has `noindex`,
   and is not in the live sitemap or search index; its menu link is hidden.

### Changed

1. 🟢 **Feature Tracker.** Only the name; address `roadmap/` and anchor
   `#roadmap` stay. Live proof 2027-01-02: title, heading and menu show the
   new name at the old address and anchor.
2. 🔴 **Own icons** in headings, cards and on the tracker page.
3. 🟢 **The band after the pop-up** goes away on a press outside it or Esc
   (`dismiss()` in `manual-target-mark.js`). Confirmed by the owner on the live site 2027-01-02.
4. 🔴 **Fixed versions.** `requirements.txt` pins MkDocs 1.6.1, Material 9.8.3,
   macros 1.5.0, pymdown-extensions 14.1 and Markdown 3.11.5. The workflow used
   to install the newest of each on every run, the nightly one included. MkDocs 2
   stays out until the Material team confirms support.
5. 🔴 **Rail menus.** `.po` and `.tp` are fixed boxes, placed by `setze()` in
   `niwo.js`: top edge at their icon, height limited to the space between header
   and footer. Only `.lb` scrolls, so title and pin stay. The pin no longer has a
   view-transition name of its own, it travels inside its menu.
6. 🔴 **"On this page" starts pinned** when the text keeps 860px beside it. The
   choice is kept in `localStorage` (`nwpins`).
7. 🔴 **Style address.** `hooks/niwo_theme.py` (`on_config`) sets the `?v=` of
   `niwo.css` itself, `mkdocs.yml` no longer has to be touched for it.

### Fixed

1. 🟢 **The section pop-up shows no sideways scroll bar, and its close button sits clear of the scroll bar.**
   Root cause: Material's `.md-typeset__scrollwrap` (tables) reaches 0.8rem
   past the text column on both sides; the page's margin absorbs that, the
   pop-up body had none, so every section with a table overflowed by 16 px.
   Same at device scale 1–1.75 and widths 800–1920, so not a rounding fault.
   `.tks-focus__body` now takes 0.8rem horizontal padding with a matching
   negative margin, so the text column keeps its width; no `overflow-x`
   guard. The × gets its own row above the scrolling body, which starts 4 px
   below it; the inset, size and gap are CSS variables in `extra.css`.
   Sweep (`dev/check_section_focus.py sweep --dpr --width`, 83 pages, 495
   sections): sideways 76 → 0, block overhang 76 → 0, × under 4 px from the
   bar 495 → 0, at scale 1/1.25/1.5/1.75. Probe 109/109. Known and older:
   at ≤1000 px the pop-up column is 35 px narrower than the page column
   (the box's own side insets). Commits `2f002a8e`, `a8201487` (before rebase).
   Live proof 2026-11-03 (deploy `580637dc`): probe 109/109; sweep of the live
   site 0 sideways, 0 overhang, 0 × under 4 px; `features/rest_state/` 0/0/0
   at scale 1, 1.25, 1.5 and widths 840/1440.
2. 🟢 **Videos, sound, embedded frames and drawings keep playing and keep their state when the section pop-up opens and closes.**
   One `relocate()` helper in `docs/javascripts/manual-target-mark.js` moves
   the `MOVE` kinds both ways: `Element.prototype.moveBefore` where it
   exists, `insertBefore` as fallback (also when `moveBefore` throws).
   Chromium had reloaded frames because the pop-up was not yet attached and
   `moveBefore` refuses a disconnected target; the pop-up is now attached
   before the move, with the hollow measured first. `MOVE` is exposed as
   `window.tksTargetMark.movable`; the fixture and engine script read it.
   Results: Chromium keeps every state; Firefox reloads `object`/`embed`;
   WebKit (no `moveBefore`) reloads frames, `object` and `embed`. The owner
   accepted those reloads on 2026-11-03, no overlay trick. Checks:
   `dev/make_media_fixture.py`, `dev/check_media_engines.mjs`,
   `dev/check_section_focus.py media`. Commits `530fcd84`, `8e0ade70`
   (before rebase).
   Live proof 2026-11-03: the live page loads `manual-target-mark.js?v=0821fc5e`,
   the same file the engine checks passed on; probe 109/109 on the live site.
   No live page holds media yet, so the engine checks stay the behaviour proof.
3. 🔴 **The page editor lists every page again, and a picture inserted there gets a working address.**
   `docs/admin/config.yml` listed 33 pages one by one; 57 of the 86 pages
   were missing and 4 entries pointed at files that no longer exist. The
   collections are now folders, so a new page needs no entry; only a new
   folder under `docs/` does. The fields cover every setting used in `docs/`
   (title, description, icon, hide, search). The body opens as raw Markdown,
   because the pages use macros and Material blocks. Creating and deleting
   stay off: a page also needs its line in the nav, and the add-on links to
   pages by address. Pictures: `public_folder` was `/wiki/assets`, which does
   not exist on the site; each collection now writes the relative path the
   pages already use (`../assets/shots/`).
   Checked with Sveltia 5.30.0 on a local copy: 86 of 86 pages open and save,
   text and settings unchanged; 18 pages get another order or quotes in the
   page head on their first save, with the same values. Not yet seen live.
