---
icon: material/view-dashboard
---

# Interface Tab

*Where the panels show, confirmation dialogs, list row heights, column visibility, tree appearance.*

## :material-window-maximize: Panels

Where the Takes panels show, and which tab each place opens with. These settings are saved per machine, so a shared configuration never changes a colleague's layout.

| Setting | Default | Description |
|---------|---------|-------------|
| **Takes Panels** | Both | **Sidebar**, **Own Editor** or **Both**: show the Takes panels in the 3D View sidebar, in an own Takes editor, or in both. |
| **Tab per Place** | On | The sidebar and the Takes editor each keep their own open tab. Each Takes editor saves its open tab with the file. Off: both show the same tab. Greyed unless **Takes Panels** is **Both**. |
| **Sidebar Start Tab** | Inspector | The tab the sidebar opens with (Context, Globals, Inspector or Batch Render), applied when Blender starts and after a file is opened. Greyed while **Takes Panels** is **Own Editor**. |
| **Editor Start Tab** | Context | The tab the Takes editor and the Takes window open with. Greyed unless **Takes Panels** is **Both** and **Tab per Place** is on. |

## :material-comment-question: Confirmations

Every confirmation dialog can be switched off here. All default to **on**.

A few dialogs, such as Remove from Watchlist, Add Cut on a taken frame and New Project Preferences, also carry **Don't remind me for this Blender session**. It lasts until you close Blender and is not saved.

**{{ op('tks.confirm_dialogs_restore').bl_label }}** turns every confirmation back on and forgets the skips of this session.

??? info "Every confirmation, by group"
    | Group | Settings |
    |----------|----------|
    | Context | Delete Selected Item (Tree), Delete Scene, Delete View Layer, Delete Scene Group, Delete View Layer Group, Delete Take, Marker Moved to a Free Frame. |
    | Inspector | Remove from Watchlist, Delete Action, Delete Slot, Clean Empty Slots/Actions, Delete Keyframe. |
    | Globals | Delete Tag, Delete Tag / Variant Group, Delete Variant, Delete Bookmark, Delete Custom Token. |
    | Batch Render | Start Batch Render, Overwrite Existing Files. |
    | System | Orphan Cleanup, Override Persistence, Shortcut Override. |
    | Data Integrity | Rest State Protection. |

    *Context* through *Batch Render* confirm the delete or start they are named
    after. The last groups are less obvious:

    | Confirmation | What it guards |
    |--------------|----------------|
    | **Orphan Cleanup** | Cleaning up unused add-on data. |
    | **Override Persistence** | Property-persistence rules. It also gates deleting a preference config and resetting preferences to defaults. |
    | **Shortcut Override** | Resetting the add-on's global hotkeys back to their defaults. |
    | **Rest State Protection** | Edits to properties guarded by the Rest State (frame 0). |

### :material-information-outline: Info Boxes

Two switches for the explanatory boxes drawn throughout the add-on.

| Setting | Default | Description |
|---------|---------|-------------|
| **Show Tip Boxes** | On | The tip boxes that explain a workflow where you meet it. |
| **Show Warning Details** | On | The explanation paragraphs inside warning panels. |

Every box also carries a **✕** that hides its whole category everywhere at once. These two switches bring the boxes back.

??? note "What stays after you turn them off"
    Warnings still appear whenever there is an actual problem. A warning keeps its
    headline and its fix buttons — only the explanation paragraph goes.

    The **✕** asks for a quick confirmation first.

## :material-format-list-bulleted-square: Lists

Row heights for the add-on's lists, from 5 to 30 rows.

**Default Rows** is the master. It applies to every list you have not given its own height.

Each list can follow the global row height or carry its own: **{{ op('tks.toggle_list_override').bl_label }}** switches that on, **{{ op('tks.reset_list_field').bl_label }}** returns one list to the global value and **{{ op('tks.reset_all_list_fields').bl_label }}** all of them.

??? info "Lists you can override one by one"
    Scenes, View Layers, Takes Tree, Scene Groups, View Layer Groups, Takes,
    Objects, Actions, Slots, Swap List, Swap Materials, Tags, Variants, Prompts,
    Batch Queue, Process Monitor, Debug Log, Profiler, Preferences Setup.

### :material-palette-outline: List Design { #list-design }

The look the tree lists share. The same settings sit in the **List Design** popover; see [List Design](../interface/navigation_panel.md#list-design).

**All Lists** holds the tree lines. **Takes and Variant Tree** holds the tag colour and the view layer marker.

| Setting | Default | Description |
|---------|---------|-------------|
| **Tree Line** | On | Draws the thin lines that show the tree levels in every list. |
| **Line Strength** | 100 % | How strong the plain lines and the divider read, from 0 to 100 %. |
| **Tag Color** | On | Paints a tag's colour as a line on the row. |
| **Tag Strip Width** | Medium | Thin, Medium or Wide for the tag line and the shared-action mark. Greyed while **Tag Color** is off. |
| **View Layer Icon** | Box | **Box** or **Socket** for the active View Layer. **Color** tints the Socket only. |

## :material-table-column: Columns

Extra columns on the Inspector lists. All default to **on**.

| List | Columns |
|--------|------|
| Objects | Action, Slot |
| Actions | Slot Count, Key Count, Fake User |
| Slots | User Count, Key Count, Action |
| Inspector Channels | **Source Button**: the small info button at the end of each Channels row. Hover it to see who holds the value. On |

## :material-file-tree: Tree Icons { #tree }

Which icons the Takes tree rows show, and when they fold. The same settings sit in the **Tree Icons** popover; see [Tree Icons](../interface/navigation_panel.md#tree-display-settings).

| Setting | Default | Description |
|---------|---------|-------------|
| **Icons** | On | Per-icon visibility for the ten tree icons. Each toggle carries the icon's own name — Tag, Variant, Action, Compositor and so on. |
| **Collapse Mode** | Auto | When the overflow `⋯` replaces the icons: Auto (by panel width), Pinned, Show All, or Compact (each row shows only its pinned icons and the icons that hold a value on that row, at any width). |
| **Fold When Narrow** | On | When a list is too narrow for its rows, every icon folds into `⋯`, so names and tree lines keep their size. It overrules the Collapse mode. |
| **Show All Button** | Off | Shows the **Show All** button beside the tree. See [Show All](../interface/navigation_panel.md#show-all). |

??? info "The rest of the tree settings"
    | Setting | Default | Description |
    |---------|---------|-------------|
    | **Pin Outside Collapse** | Still and Render | Which icons stay visible when the overflow `⋯` takes over, one toggle per icon. |
    | **Min Width** | 600 | Panel width in pixels at which Auto collapses. Range 200–1600. At Normal or Wide spacing, raise it. Shown only in Auto. |
    | **Spacing** | Tight | Tight, Normal or Wide space between the icons of every row. More space makes the icon strip wider and the names shorter. At Normal or Wide a narrow list folds sooner. |
    | **Order** | Built-in | Pick an icon, then move it left or right. The reset button puts the built-in order back. Every tree row, the Pinned and Compact modes and the `⋯` popup follow it. **Render** always stays last. The icon pie keeps its own layout. |
    | **Divider** | On | Draws a thin line between the names and the icons of every row, so a cut name shows where it is cut. Its strength follows **Line Strength** in [List Design](#list-design). |
    | **Mark Shared Actions** | Button | **Off**, **Button** or **Tree Line**: how View Layers that share an action are marked. **Color** (blue) applies to Tree Line only. |

    The ten icons are Tag, Still, Variant, Action, Compositor, World, Camera,
    Automation Rule, Prompts and Render.

## :material-monitor-dashboard: Viewport Overlay

A status banner drawn directly in the 3D viewport. One coloured pill per active mode, plus a progress row for each running background task.

It keeps a mode — or a busy pause — visible even when the Takes panel is closed.

The tab has three topics. **Banner** holds **Placement** and **Content**. **Diff State** holds its own marks and colours, described on the [Diff State](../features/diff_state.md) page. **Mode Row** stands alone at the bottom.

### :material-map-marker: Placement

Where the banner sits and how it reads. Inside **Banner**.

| Setting | Default | Description |
|---------|---------|-------------|
| **Anchor** | Top Center | Which corner or edge the banner sits in. **Off** disables the overlay. |
| **Offset X / Offset Y** | 0 | Pixel nudge from the anchor. |
| **Opacity** | 1.0 | Banner transparency. |
| **Scale** | 1.0 | Size of the banner text and pills. |

### :material-toggle-switch: Content { #modes }

What the banner shows. Inside **Banner**.

A mode toggle only *allows* its pill — the pill shows only while that mode is actually active.

| Setting | Default | Description |
|---------|---------|-------------|
| **Hide when Takes Panel Open** (Progress Bars) | Off | Hides the progress rows while the Takes panel is visible. |
| **Show Mode Badges** | On | Master switch for the mode-badge row. |
| **Autokey / Value Lock / Rest Mode / Still Mode / Frame Sync / Scene Follow / Variant Live / Diff State** | On | Per-mode pill visibility, one switch each. |
| **Brightness** | Medium | How bright the badge backgrounds are: Dark, Medium, Light or Bright. |
| **Show Badge Icon / Show Badge Text** | On | Hide the icon or the text of a badge. One of the two always stays. |
| **Hide when Takes Panel Open** (Mode Badges) | Off | Hides only the badge row while the panel is open. Progress rows stay. |

??? info "Which tasks get a progress row"
    Background tasks add a labelled progress bar under the pills. There is nothing to configure per task.

    The **View-Layer Preload** row shows the total run plus the layer currently
    building. The **Batch Render** row shows the queue.

    Percentages align in a right-hand column, and each row appears only while its
    task is running.

### :material-gesture-tap-button: Mode Row

The seven mode buttons at the top of the Takes panel: which ones you see, and what a plain click does.

| Setting | Default | Description |
|---------|---------|-------------|
| **Icons** | All on | One toggle per button, in the row's order. A hidden button stays in the [Mode Pie](../features/pie_menus.md#mode-pie). |
| **Still Mode** (click) | Last Used | What a plain click switches on: the kind it was in when you switched it off, or always **Still** or **Animation**. |
| **Timeline** (click) | Last Used | Same for the Timeline: last used, or always **Frame Sync**, **Scene Follow** or **Viewport Preview**. |
| **Diff State** (click) | Last Used | Same for Diff State: last used, or always **Drift State**, **Take State**, **Parent State**, **Rest State** or **All**. |

++shift++ + click on any of the three buttons picks the kind instead.

## :material-help-circle-outline: Tooltips

What a tooltip shows when you hover a button.

| Setting | What it does |
|---|---|
| **Show Explanation in Tooltips** | Off hides the long text and keeps the one-line purpose |
| **Show Shortcuts in Tooltips** | Off hides the key list under the text |
| **Value Style** | **Value First** puts what is set at the top, purpose underneath; **Plain** keeps the purpose first |

## :material-translate: Language

Which technical terms stay in English while the rest of the interface is translated. The interface language itself follows Blender's own setting.

| Control | What it does |
|---|---|
| **Keep Technical Terms in English** | The master switch for the whole list below |
| Term list | Tick a term to print it in English, untick to print the translation |
| **Add Term** | Adds a word of your own: the translated spelling and the English word to print instead |
| **Remove Term** | Removes one of your own terms |
| **Reset Terms** | Puts every shipped term back to its default for the current language |

??? info "What the list can and cannot do"
    A shipped term follows grammar (cases and compounds). A term you add is a
    plain text swap, so pick one that reads right wherever it appears.

## :material-format-list-checks: Every Interface Setting

Everything on the Interface tab, in one place.

??? info "Every interface setting"
    | Setting | What it does |
    | --- | --- |
    | **Batch Operations** | Confirm before starting a Batch Render. Found in: Batch Render tab |
    | **Default Folder** | Default folder pattern for Smart Output reset button |
    | **Delete Group** | Confirm before deleting a Group from the Split View lists. Found in: Context tab (Tree) |
    | **Diff State Click** | Which kind a plain click on the Diff State button switches on |
    | **Divider** | Draw a thin line between the names and the icons of every row. On in new files |
    | **Editor Start Tab** | The tab the Takes editor and the Takes window open with |
    | **F12 / Ctrl+F12 (Native)** | Play sound after Blender's built-in F12 / Ctrl+F12 render finishes (any render not started by the Takes add-on) |
    | **Fold When Narrow** | Fold every tree icon into the ⋯ button when a list is too narrow for its rows. On in new files |
    | **Frame Budget** | How much time Auto may spend rebuilding outlines in a single frame. One frame at 60 frames per second is about 17 milliseconds, so half of that leaves the other half for Blender's own drawing |
    | **Line Strength** | How strong the plain tree lines and the divider read, in percent. 100 % in new files |
    | **Mark Shared Actions** | Mark the View Layers that share the active View Layer's action |
    | **Marker Moved to a Free Frame** | Confirm when a new camera marker has to land on a later frame because the one asked for is taken. Found in: Camera popover, Multi-Cam |
    | **Order** | The order of the icons in every tree row. Built-in order in new files |
    | **Pin Automation Rule** | Start new files with the Automation Rule column pinned open |
    | **Pin Camera** | Start new files with the Camera column pinned open |
    | **Pin Compositor** | Start new files with the Compositor column pinned open |
    | **Pin Render** | Start new files with the Render column pinned open |
    | **Pin Still** | Start new files with the Still column pinned open |
    | **Pin Tag** | Start new files with the Tag column pinned open |
    | **Pin World** | Start new files with the World column pinned open |
    | **Shape Refresh** | How eagerly a marked outline follows a shape that is being deformed, by a shape key or anything else. Auto measures what each object costs and lets the cheap ones keep up while the heavy ones wait for playback to stop |
    | **Shared Action Color** | Color of the bar marking View Layers that share the active action |
    | **Show All Button** | Show the Show All button beside the tree. Off in new files |
    | **Show In Mode Row** | Show the Diff State switch in the Takes mode row |
    | **Show In Overlays Menu** | Show the Diff State switch in Blender's own Overlays menu |
    | **Show Tree Lines** | Draw the tree indent lines by default (tag colors have their own switch) |
    | **Sidebar Start Tab** | The tab the 3D View sidebar opens with |
    | **Source Button** | Show the info button at the end of each Inspector Channels row. Found in: Columns |
    | **Tag Strip Width** | Thin, Medium or Wide for the tag line and the shared-action mark |
    | **Spacing** | Tight, Normal or Wide space between the icons. Tight in new files |
    | **Still Mode Click** | Which kind a plain click on the Still Mode button switches on |
    | **Swap Materials List** | How many rows the Swap List shows for materials |
    | **Tab per Place** | Let the sidebar and the Takes editor each keep their own open tab |
    | **Tag** | Show the Tag column in the tree. On in new files |
    | **Takes Panels** | Where the Takes panels show: sidebar, own editor or both |
    | **Timeline Click** | Which kind a plain click on the Timeline button switches on |
