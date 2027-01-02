---
hide: [navigation]
search:
  exclude: true
---
# Elemente im Wiki

Alles, was auf deinen Wiki-Seiten vorkommt, mit echten Inhalten. Nenn mir einfach **die Nummer** und was sich ändern soll.

[Seiten bearbeiten](https://niwo-dev.github.io/Takes-for-Blender-Wiki/wiki/admin/){ .md-button }

## 1 · Titel

### Create the Product

#### First angle

## 2 · Text und Links

You set **Global** in the [Globals](features/globals.md) panel. The other five live in the *Takes Tree*. Type `{take}` to add the name.

## 3 · Listen

1. Open the **Globals** panel.
2. Click **+** and choose **Add Product**.
3. Double-click the name and type "Bottle".

<!-- -->

- One scene for all shots
- One take per round

<!-- -->

- [x] Find fields with an old token
- [ ] One dialog for all of them

## 4 · Tasten

Press ++ctrl+shift+f++ to open the pie menu, or ++f2++ to rename.

## 5 · Tabelle

| Level | What it holds | Example |
|---|---|---|
| **Global** | Your project defaults | The camera every shot starts with |
| **Scene Group** | A folder of scenes | "Interior", "Exterior" |
| **Take** | One saved round of that shot | "Take 2 · Night Lighting" |

## 6 · Kurs, Stufen

<p class="tks-live-key"><span class="tks-live tks-live--on"></span> Video online &nbsp; <span class="tks-live tks-live--off"></span> Not online yet</p>

<div class="tks-stages" markdown="1">

| Stage | What you get | |
|---|---|---|
| <span class="tks-id">A</span> | **Learn the basics** — Everything you need for real work. | <span class="tks-min">36 <span class="tks-min__u">videos</span></span> <span class="tks-min">2 <span class="tks-min__u">h</span> 48</span> |
| <span class="tks-id">B</span> | **Set up cameras, lights and looks** — Cameras, lighting, finishes, presets and tags. | <span class="tks-min">20 <span class="tks-min__u">videos</span></span> <span class="tks-min">1 <span class="tks-min__u">h</span> 36</span> |
| <span class="tks-id">D</span> | **Work faster** — Hotkeys and pies, the sequencer, the assistant. | <span class="tks-min">7 <span class="tks-min__u">videos</span></span> <span class="tks-min">33 <span class="tks-min__u">min</span></span> |

</div>

## 7 · Kurs, Lektionen

???+ info "Stage A · Learn the basics — 36 videos · 2 h 48"

    <div class="tks-lessons" markdown="1">

    | [<span class="tks-id">A1</span> · Why Takes exists](course/a1-why-takes.md) — One file instead of a folder of copies | <span class="tks-min">3 <span class="tks-min__u">videos</span></span> <span class="tks-min">14 <span class="tks-min__u">min</span></span> |
    |---|---|
    | <span class="tks-live tks-live--on"></span> 1 · [The problem with saved copies](course/a1-why-takes.md){ data-tip="A folder of near-identical files, and no way to tell which one the client approved. See the same three rounds kept live in one file, one click apart." } | <span class="tks-min">4 <span class="tks-min__u">min</span></span> |
    | <span class="tks-live tks-live--off"></span> 2 · [What Takes does, and what it does not](course/a1-why-takes.md){ .tipp-zeigen data-tip="Takes runs the stage behind a shot: camera, world, materials, animation and render settings. It is not a video editor, and it does not cut a story together for you." } | <span class="tks-min">4 <span class="tks-min__u">min</span></span> |
    | <span class="tks-live tks-live--off"></span> 3 · [Who builds this, and why](course/a1-why-takes.md){ data-tip="A product artist's reasons for building Takes." } | <span class="tks-min">6 <span class="tks-min__u">min</span></span> |

    </div>

??? info "Stage B · Set up cameras, lights and looks — 20 videos · 1 h 36"

    Text

## 8 · Video, noch nicht online

<div class="tks-video">Stop saving scene_v7_FINAL.blend - one file, many looks</div>

## 9 · Aufklapper

???+ info "Two things never share a frame"

    Move a marker by hand while the take is active and the change is kept.

??? tip "Every button, by the name its tooltip shows"

    Text

??? warning "Before you delete a take"

    Text

## 10 · Hinweise

!!! note "Good to know"
    The timeline is the editor. Open the popover again and the list **already agrees** with it.

!!! warning "This cannot be undone"
    Clear List throws the cuts away.

## 11 · Code

```
//renders/{scene}/{take}_####.png
```

## 12 · Karten

<div class="grid cards" markdown>

-   :material-text-box-outline:{ .lg .middle } __Changelog__

    ---

    Every release in plain language.

    [:octicons-arrow-right-24: Read the changelog](changelog/index.md)

-   :material-map-outline:{ .lg .middle } __Feature Tracker__

    ---

    What's planned, in progress, and already shipped.

    [:octicons-arrow-right-24: Open the tracker](roadmap/index.md)

</div>

## 13 · Feature Tracker

<details class="roadmap-section roadmap-board" markdown="1" open>
<summary>12 items</summary>

| Type {: .sortable } | Item {: .sortable } | Meta | Progress {: .sortable } | When {: .sortable } |
|---|---|---|---|---|
| <span class="rm-type rm-type-refactor">Refactor</span> | [Multi-Select Core](roadmap/index.md){: data-tip="☑ Select-all and invert work in every list&#10;☐ Port each panel and verify it" } | :material-information-outline:{ data-tip="One shared multi-select system for every list" } :material-circle:{ .sz-l data-tip="Size: Large" } | 4/6 · 67% | 7 Dec 2026 |
| <span class="rm-type rm-type-feature">Feature</span> | [Token Repair Dialog](roadmap/index.md){: data-tip="☑ Find fields with an old token" } | :material-information-outline:{ data-tip="Fix broken tokens" } :material-circle:{ .sz-m data-tip="Size: Medium" } | 6/10 · 60% | 7 Dec 2026 |
| <span class="rm-type rm-type-fix">Fix</span> | [List Buttons Follow Their Rows](roadmap/index.md){: data-tip="☐ Changelog" } | :material-information-outline:{ data-tip="Buttons grey out" } :material-circle:{ .sz-s data-tip="Size: Small" } | 0/3 · 0% | 26 Nov 2026 |

</details>

## 14 · Diagramm

```mermaid
graph LR
    Scene[Scene] --> Layer[View Layer] --> Take[Take]
```

## 15 · Bild aus dem Add-on, mit Tooltip

{{ ui_view('prefs-debug-support', 700, marks=['Report a Problem…', 'Something not working? Send a report to the developer.', 'Ask to Report Problems', '30']) }}

??? ui-notes "What the numbers mean"
    1. **Report a Problem…** sends us what happened, step by step.
    2. **The box above the button** lists the steps of the report.
    3. **Ask to Report Problems** shows a notice when Takes noticed a problem.
    4. **Keep Reports for** sets how many days a sent report's copy stays.

## 16 · Icons

Alle eigenen Icons, die im Wiki vorkommen.

<div class="nwi" markdown="1">
<div markdown="span">:niwo-addon:<small>Add-on</small></div>
<div markdown="span">:niwo-ai-workflow:<small>AI workflows</small></div>
<div markdown="span">:niwo-animation:<small>Animation</small></div>
<div markdown="span">:niwo-archive:<small>Archive</small></div>
<div markdown="span">:niwo-arrow:<small>Next</small></div>
<div markdown="span">:niwo-attention:<small>Please look</small></div>
<div markdown="span">:niwo-batch-render:<small>Batch render</small></div>
<div markdown="span">:niwo-blocks:<small>Blocks</small></div>
<div markdown="span">:niwo-bookmark:<small>Bookmark</small></div>
<div markdown="span">:niwo-bug:<small>Report a bug</small></div>
<div markdown="span">:niwo-camera:<small>Camera</small></div>
<div markdown="span">:niwo-cascade:<small>Cascade</small></div>
<div markdown="span">:niwo-chat:<small>Chat</small></div>
<div markdown="span">:niwo-checkbox:<small>Ticked</small></div>
<div markdown="span">:niwo-checkbox-empty:<small>Not ticked</small></div>
<div markdown="span">:niwo-checklist:<small>Checklist</small></div>
<div markdown="span">:niwo-code:<small>Code</small></div>
<div markdown="span">:niwo-collapse:<small>Collapse</small></div>
<div markdown="span">:niwo-compare:<small>Compare</small></div>
<div markdown="span">:niwo-copy:<small>Copy</small></div>
<div markdown="span">:niwo-cursor:<small>Click</small></div>
<div markdown="span">:niwo-cut:<small>Cut</small></div>
<div markdown="span">:niwo-database:<small>Data</small></div>
<div markdown="span">:niwo-decision:<small>How it decides</small></div>
<div markdown="span">:niwo-delete:<small>Delete</small></div>
<div markdown="span">:niwo-design-system:<small>Design system</small></div>
<div markdown="span">:niwo-desktop:<small>Computer</small></div>
<div markdown="span">:niwo-done:<small>Done</small></div>
<div markdown="span">:niwo-download:<small>Download</small></div>
<div markdown="span">:niwo-edit:<small>Edit</small></div>
<div markdown="span">:niwo-expand:<small>Expand</small></div>
<div markdown="span">:niwo-film:<small>Film</small></div>
<div markdown="span">:niwo-filter:<small>Filter</small></div>
<div markdown="span">:niwo-folder:<small>Folder</small></div>
<div markdown="span">:niwo-folder-add:<small>New folder</small></div>
<div markdown="span">:niwo-grid:<small>Stage</small></div>
<div markdown="span">:niwo-group:<small>Group</small></div>
<div markdown="span">:niwo-header:<small>Header</small></div>
<div markdown="span">:niwo-health:<small>Health</small></div>
<div markdown="span">:niwo-hide:<small>Hide</small></div>
<div markdown="span">:niwo-history:<small>History</small></div>
<div markdown="span">:niwo-idea:<small>Share an idea</small></div>
<div markdown="span">:niwo-info:<small>More about this</small></div>
<div markdown="span">:niwo-key:<small>Key</small></div>
<div markdown="span">:niwo-keyboard:<small>Keyboard</small></div>
<div markdown="span">:niwo-keyframe:<small>Keyframe</small></div>
<div markdown="span">:niwo-layers:<small>View layers</small></div>
<div markdown="span">:niwo-link:<small>Link</small></div>
<div markdown="span">:niwo-list:<small>List</small></div>
<div markdown="span">:niwo-lock:<small>Locked</small></div>
<div markdown="span">:niwo-magnet:<small>Magnet</small></div>
<div markdown="span">:niwo-material:<small>Material</small></div>
<div markdown="span">:niwo-menu:<small>Menu</small></div>
<div markdown="span">:niwo-merge:<small>Merge</small></div>
<div markdown="span">:niwo-minus:<small>Remove one</small></div>
<div markdown="span">:niwo-more:<small>More</small></div>
<div markdown="span">:niwo-navigation:<small>Navigation</small></div>
<div markdown="span">:niwo-new:<small>New</small></div>
<div markdown="span">:niwo-object:<small>Object</small></div>
<div markdown="span">:niwo-online-shop:<small>Online shop</small></div>
<div markdown="span">:niwo-open:<small>Open</small></div>
<div markdown="span">:niwo-option-a:<small>Option A</small></div>
<div markdown="span">:niwo-option-b:<small>Option B</small></div>
<div markdown="span">:niwo-option-c:<small>Option C</small></div>
<div markdown="span">:niwo-packaging:<small>Packaging</small></div>
<div markdown="span">:niwo-pause:<small>Pause</small></div>
<div markdown="span">:niwo-people:<small>Seats</small></div>
<div markdown="span">:niwo-pie-menu:<small>Pie menu</small></div>
<div markdown="span">:niwo-pin:<small>Pin</small></div>
<div markdown="span">:niwo-place:<small>Address</small></div>
<div markdown="span">:niwo-play:<small>Play</small></div>
<div markdown="span">:niwo-plugin:<small>Plugin</small></div>
<div markdown="span">:niwo-preset:<small>Render presets</small></div>
<div markdown="span">:niwo-project:<small>Projects</small></div>
<div markdown="span">:niwo-question:<small>Question</small></div>
<div markdown="span">:niwo-renew:<small>Renew</small></div>
<div markdown="span">:niwo-rest-pose:<small>Rest state</small></div>
<div markdown="span">:niwo-retouch:<small>Retouching</small></div>
<div markdown="span">:niwo-roadmap:<small>Roadmap</small></div>
<div markdown="span">:niwo-rocket:<small>Growing</small></div>
<div markdown="span">:niwo-save:<small>Save</small></div>
<div markdown="span">:niwo-search:<small>Search</small></div>
<div markdown="span">:niwo-settings:<small>Settings</small></div>
<div markdown="span">:niwo-show:<small>Show</small></div>
<div markdown="span">:niwo-smart-output:<small>Smart output</small></div>
<div markdown="span">:niwo-speed:<small>Speed</small></div>
<div markdown="span">:niwo-star:<small>Review</small></div>
<div markdown="span">:niwo-storyboard:<small>Storyboard</small></div>
<div markdown="span">:niwo-swap:<small>Swap</small></div>
<div markdown="span">:niwo-switch:<small>Switch</small></div>
<div markdown="span">:niwo-table:<small>Table</small></div>
<div markdown="span">:niwo-tag:<small>Tags and rules</small></div>
<div markdown="span">:niwo-test:<small>Experimental</small></div>
<div markdown="span">:niwo-text:<small>Text</small></div>
<div markdown="span">:niwo-time:<small>Time</small></div>
<div markdown="span">:niwo-timeline:<small>Sequencer</small></div>
<div markdown="span">:niwo-tool:<small>Tools</small></div>
<div markdown="span">:niwo-tree:<small>Takes tree</small></div>
<div markdown="span">:niwo-undo:<small>Undo</small></div>
<div markdown="span">:niwo-unlink:<small>Unlinked</small></div>
<div markdown="span">:niwo-unlock:<small>Unlocked</small></div>
<div markdown="span">:niwo-update:<small>Update</small></div>
<div markdown="span">:niwo-warranty:<small>Warranty</small></div>
<div markdown="span">:niwo-wiki:<small>Wiki</small></div>
<div markdown="span">:niwo-window:<small>Panel</small></div>
<div markdown="span">:niwo-world:<small>World</small></div>
</div>
