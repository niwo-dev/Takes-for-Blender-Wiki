# Changelog

Technical changes to this wiki are documented here.
Full detail lives in [CHANGELOG_DEV.md](CHANGELOG_DEV.md).

**Scope: technical work only** — the build, the theme, the navigation, the
generators and the CI. Page wording, rewrites and new pages are NOT logged
here; the pages themselves are the record of those, and the git history has
the rest.

The add-on's own changelog is a different thing: it is written in
`Takes-for-Blender` and published here as the Changelog page.

> **Legend:** 🟢 confirmed on the live site &nbsp;·&nbsp; 🔴 changed but not yet seen live

Started 2026-09-20. Earlier work is in the git history, not here.

## [Unreleased]

### Added

1. 🟢 The roadmap board has a Progress column: how many of an item's steps are done, out of how many, and the share. Click the header to sort by it.
2. 🟢 A page opened from the add-on's Online Manual marks the section it lands on with a soft color band that fades after a few seconds.
3. 🟢 A page opened from the add-on's Online Manual, or a click on a section title, shows that section alone in a pop-up over a blurred page, with the linked words marked.
4. 🔴 Pages can show drawn copies of the add-on's panels, in light and dark mode, with numbers that belong to the text and short click animations.
5. 🔴 The wiki has the NIWO look: a menu rail on the left, "On this page" on the right, both can be pinned. On a phone the header stays in place and the menu slides in from the left.
6. 🔴 Light or dark follows the reader's system until they choose. The drawn panels have their own light and dark button and start dark.
7. 🔴 Larger text, more contrast and no animations can be switched on at the bottom right.
8. 🔴 A hidden page shows every element of the wiki with a number, for the owner.

### Changed

1. 🔴 The roadmap in the wiki is now called Feature Tracker. Its address is the same.
2. 🔴 Headings and cards have their own icons. Icons that stand for a button of the add-on are unchanged.
3. 🔴 The colored band after the section pop-up goes away with a click beside it or Esc.
4. 🔴 The versions of MkDocs and its theme are fixed, so the nightly build can no longer pick up a new one untested.
5. 🔴 The menus beside the rail open next to their icon, fit between header and footer, and keep title and pin in view.
6. 🔴 "On this page" is pinned from the start on wide screens. Unpinning it is remembered.

### Fixed

1. 🟢 The section pop-up shows no sideways scroll bar, and its close button sits clear of the scroll bar.
2. 🟢 Videos, sound, embedded frames and drawings keep playing and keep their state when the section pop-up opens and closes.
3. 🔴 The page editor behind the login button lists every page again, and new pages show up there by themselves. Pictures put in through it now get a working address.
