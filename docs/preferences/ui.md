---
icon: material/view-dashboard
---

# Interface Tab

*Where the panels show, confirmation dialogs, list row heights, column visibility, the tree and its icon sets.*

## :material-window-maximize: Panels

Where the Takes panels show, and which tab each place opens with. These settings are saved per machine, so a shared configuration never changes a colleague's layout.

The sidebar and each Takes editor always keep their own open tab. A Takes editor saves its open tab with the file.

| Setting | Default | Description |
|---------|---------|-------------|
| **Takes Panels** | Both | **Sidebar**, **Own Editor** or **Both**: show the Takes panels in the 3D View sidebar, in an own Takes editor, or in both. |
| **Sidebar Start Tab** | Inspector | The tab the sidebar opens with (Context, Globals, Inspector, Batch Render or External Files), applied when Blender starts and after a file is opened. Greyed while **Takes Panels** is **Own Editor**. |
| **Editor Start Tab** | Context | The tab the Takes editor and the Takes window open with. Greyed while **Takes Panels** is **Sidebar**. |

**Sidebar Start Tab** and **Editor Start Tab** show only with [Show Advanced](index.md#show-advanced) on.

## :material-comment-question: Confirmations

Most confirmation dialogs have a switch here. All default to **on**. The groups of switches show only with [Show Advanced](index.md#show-advanced) on.

Most dialogs carry **Don't remind me**, for **This session** or **Today**. **This session** lasts until you close Blender.

Most dialogs with a switch here also carry **Don't ask again**, which turns that switch off. Some do not, such as **Reset Shortcuts** and **Overwrite Existing Files**.

**{{ op('tks.confirm_dialogs_restore').bl_label }}** turns every confirmation back on and forgets every skip, the **Today** ones too.

??? info "Every switch, by group"
    | Group | Settings |
    |----------|----------|
    | Context | Delete Take, Delete Several Ticked Takes, Delete Scene, Delete View Layer, Delete Selected Item (Tree), Delete Selected Item (Context), Delete Scene Group, Delete View Layer Group, Delete Several Ticked Items, Marker Moved to a Free Frame. |
    | Inspector | Remove from Watchlist, Delete Action, Delete Slot, Delete Animation Slot, Delete Rest Slot, Delete Rest Slots of Many Objects, Clean Up Empty Slots and Actions, Delete Keys at This Frame, Repair Blocked Shortcuts, Keep My Shortcuts, Clear Orphaned Camera Cuts, Clear Camera Cuts. |
    | Globals | Delete Tag, Delete Tag / Variant Group, Delete Several Ticked Tag Rows, Delete Variant State, Delete Variant Product, Delete Variant Part, Delete Pool Material, Clear Bookmarks, Remove Custom Token. |
    | Batch Render | Start Batch Render, Overwrite Existing Files / Overwrite Existing Files (Active View Layer). |
    | System | Set Up Project Settings, Reset Preferences / Delete Settings File, Reset Shortcuts, Clear All Custom Properties, Clear Selected Property Patterns. |
    | Data Integrity | Rest State Protection. |

    *Context* through *Batch Render* confirm the action they are named
    after. The last groups are less obvious:

    | Confirmation | What it guards |
    |--------------|----------------|
    | **Set Up Project Settings** | Creating project settings beside your `.blend`. |
    | **Reset Preferences / Delete Settings File** | Resetting preferences to defaults, and deleting a settings file. |
    | **Reset Shortcuts** | Resetting the add-on's global hotkeys back to their defaults. |
    | **Clear All Custom Properties** | Removing every custom property from the file. |
    | **Clear Selected Property Patterns** | Removing the ticked property patterns from the file. |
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

**Default Rows** applies to every list you have not given its own height. The lists sit in groups below it. The groups with one row per list show only with [Show Advanced](index.md#show-advanced) on.

{{ ui_view('prefs-ui-lists', 700, marks=['10', 'Context', 'System']) }}

??? ui-notes "What the numbers mean"
    1. **Default Rows** is the master height for lists without their own.
    2. **Context** is the group that holds the list of the takes tree.
    3. **System** is the group that holds the lists of the monitors.

Each list can follow the global row height or carry its own: **{{ op('tks.toggle_list_override').bl_label }}** switches that on, **{{ op('tks.reset_list_field').bl_label }}** returns one list to the global value and **{{ op('tks.reset_all_list_fields').bl_label }}** all of them.

??? info "Lists you can override one by one"
    Scenes, View Layers, Takes Tree, Scene Groups, View Layer Groups, Takes,
    Objects, Actions, Slots, Swap Materials, Tags, Variants, Prompts,
    Batch Queue, Files, Used by, Process Monitor, Debug Log, Profiler, Preferences Setup.

## :material-table-column: Columns

This tab shows only with [Show Advanced](index.md#show-advanced) on.

Extra columns on the Inspector lists, all **on** at first. The expert icons below them are all **off** at first.

| List | Columns |
|--------|------|
| Objects | Action, Slot |
| Actions | Slot Count, Key Count, Fake User |
| Slots | User Count, Key Count, Action |

Switch on an expert icon only when you need what it tells you:

| Expert icon | What it shows |
|--------|------|
| **{{ pref('show_layer_weight_mark').label }}** | A small mark after a View Layer's name in the takes tree. Hover it to see how slow the layer is to switch to |
| **Source Button** | A small info button at the end of each Inspector Channels row. Hover it to see who holds the value |
| **{{ pref('show_preset_info_icon').label }}** | An info icon on a preset row while animation also controls the preset's values |
| **{{ pref('show_switch_details_button').label }}** | A button beside the Watchlist. It opens the steps and times of the last take switch |

## :material-file-tree: Tree { #tree }

The icon sets, and the look of the takes tree and of every list. For what the switches in the tree title do, see [Tree Display Settings](../interface/navigation_panel.md#tree-display-settings).

### :material-format-list-bulleted: Icon Sets { #tree-icon-sets }

The list holds one row per set. A bright icon in a row is in that list; click it to change that.

{{ ui_view('prefs-ui-tree', 700, marks=[('Used', 'Tree'), ('hidden', 'Animation'), 'tks.tree_icon_set_add', 'tks.tree_icon_set_remove', 'TKS_MT_tree_icon_modes', 'Drop-down']) }}

??? ui-notes "What the numbers mean"
    1. **All** and **Used** are always the first two rows.
    2. **The eye**, when closed, takes a set out of the tree title.
    3. **+** adds a set as a copy of the selected one.
    4. **−** removes the selected set, after asking.
    5. **The ⌄ menu** switches **All** and **Used** on or off.
    6. **{{ pref('tree_icon_sets_as').label }}** picks **Drop-down** or **Buttons** in the tree title.

???+ info "What you can do in the list"
    | Control | What it does |
    |---------|--------------|
    | Icons in a row | Puts a tree icon into the list or takes it out. |
    | {{ ui_mark(2) }} Eye | A closed eye takes a set out of the tree title, and turns it off if it was on. On **All** and **Used** it hides only the button. |
    | {{ ui_mark(3) }} **+** | Adds a set as a copy of the selected one. |
    | {{ ui_mark(4) }} **−** | Removes the selected set, after asking. Ctrl+Z does not bring it back. |
    | {{ ui_mark(5) }} **⌄** menu | Switches **All** and **Used** on or off, and holds **{{ op('tks.tree_icon_set_restore').bl_label }}**. |
    | Arrows | Move the selected set up or down. This is the order in the title. |
    | **Name** | The name of the set. Empty keeps the name of a ready-made set. |
    | **{{ op('tks.tree_icon_set_pick_icon').bl_label }}** | The icon of the set. |
    | {{ ui_mark(6) }} **{{ pref('tree_icon_sets_as').label }}** | **Drop-down** (default) or **Buttons** in the tree title. |
    | **{{ op('tks.tree_icon_set_restore').bl_label }}** | Puts the ready-made sets back as they came, after asking. Ctrl+Z does not take this back. Your own sets, the order and the switches stay. |

    <!-- An icon in a row runs {{ op('tks.tree_icon_set_column').bl_label }}, the **All** and **Used** buttons in the tree title run {{ op('tks.tree_icon_mode').bl_label }}; no button shows these labels. -->
    **All** and **Used** cannot be removed, moved or renamed.

??? info "Where sets and switches are saved"
    Sets and switches belong to you, never to the .blend file. A shared settings file can carry your sets to a team.

    The switches **All**, **Used**, the set that is on and **{{ pref('tree_icon_sets_as').label }}** are kept on each computer. With **Autosave Preferences** off, they go back to the saved state each time a file opens. See [Preference Files](data.md).

### :material-arrow-left-right: Icon Row { #tree-icon-row }

How the icons sit in each row.

<!-- The arrows and the reset button of Order run {{ op('tks.tree_column_move').bl_label }}; they show no label. -->

| Setting | Default | Description |
|---------|---------|-------------|
| **Order** | Built-in | Pick an icon, then move it left or right. The reset button asks first, then puts the built-in order back. **Render** always stays last. The icon pie keeps its own layout. |
| **Spacing** | Tight | Tight, Normal or Wide space between the icons. More space makes the names shorter, and a narrow list folds sooner. |
| **Divider** | On | A thin line between the names and the icons, so a cut name shows where it is cut. |

### :material-palette-outline: Look of the Lists { #list-design }

**All Lists** holds the tree lines. **Takes and Variant Tree** holds the tag colour, the view layer marker and shared actions. A change shows in the tree at once.

| Setting | Default | Description |
|---------|---------|-------------|
| **Tree Line** | On | Draws the thin lines that show the tree levels in every list. |
| **{{ pref('default_tree_line_strength').label }}** | 100 % | How strong the plain lines and the divider read, from 0 to 100 %. |
| **Tag Color** | On | Paints a tag's colour as a line on the row. |
| **{{ pref('default_tree_line_width').label }}** | Medium | Thin, Medium or Wide for the tag line and the shared-action mark. Greyed while **Tag Color** is off. |
| **View Layer Icon** | Box | **Box** or **Socket** for the active View Layer. **Color** tints the Socket only. |
| **{{ pref('default_twin_mark').label }}** | Button | **Off**, **Button** or **Tree Line**: how View Layers that share an action are marked. **Color** (blue) applies to Tree Line only. |

## :material-monitor-dashboard: Viewport Overlay

A status banner drawn directly in the 3D viewport. One coloured pill per active mode, plus a progress row for each running background task.

It keeps a mode — or a busy pause — visible even when the Takes panel is closed.

The tab has three topics. **Banner** holds **Placement** and **Content**. **Diff States** holds its own marks and colours, described on the [Diff State](../features/diff_state.md) page. **Mode Row** stands alone at the bottom.

**Diff States** and **Mode Row** show only with [Show Advanced](index.md#show-advanced) on. Without it, **Banner** shows only **Anchor**, **Scale** and **Show Mode Badges**.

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

The mode row at the top of the Takes panel: which of the eight modes are buttons, and what a plain click does.

| Setting | Default | Description |
|---------|---------|-------------|
| **Pinned** | Rest State, Value Lock, Autokey, Diff State | One toggle per mode. A pinned mode is a button. Pin six at most. An unpinned mode is a line of the **Modes** drop-down. |
| **Show All Modes** | Off | Every mode is a button. The pins turn grey, but you can still change them. |
| **Active Modes as Buttons** | On | A mode that is on shows as a button, even when it is not pinned. |
| **Still Mode** (click) | Last Used | What a plain click switches on: the kind it was in when you switched it off, or always **Still** or **Animation**. |
| **Timeline** (click) | Last Used | Same for the Timeline: last used, or always **Frame Sync**, **Scene Follow** or **Viewport Preview**. |
| **Diff State** (click) | Last Used | Same for Diff State: last used, or always **Drift State**, **Take State**, **Parent State**, **Rest State** or **All**. |

++shift++ + click on any of the three buttons picks the kind instead.

## :material-help-circle-outline: Tooltips

What a tooltip shows when you hover a button.

| Setting | What it does |
|---|---|
| **Show Explanation in Tooltips** | Off drops the sentence that explains the button and keeps what is set. With nothing set, the sentence stays |
| **Show Shortcuts in Tooltips** | Off hides the key list under the text |
| **Value Style** | **Value First** puts what is set at the top, purpose underneath; **Plain** keeps the purpose first |

## :material-translate: Language

Which technical terms stay in English while the rest of the interface is translated. The interface language itself follows Blender's own setting.

The term list and your own terms show only with [Show Advanced](index.md#show-advanced) on.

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
    | **All** | Show every icon of the All list. They fold only in a very narrow panel. Off at first. Found in: Tree |
    | **Delete Tag / Variant Group** | Confirm before deleting a tag or variant group. Found in: Globals |
    | **Diff State Click** | Which kind a plain click on the Diff State button switches on |
    | **Divider** | Draw a thin line between the names and the icons of every row. On at first |
    | **Editor Start Tab** | The tab the Takes editor and the Takes window open with |
    | **Frame Budget** | How much time Auto may spend rebuilding outlines in a single frame. One frame at 60 frames per second is about 17 milliseconds, so half of that leaves the other half for Blender's own drawing |
    | **{{ pref('default_tree_line_strength').label }}** | How strong the plain tree lines and the divider read, in percent. 100 % at first |
    | **{{ pref('default_twin_mark').label }}** | Mark the View Layers that share the active View Layer's action |
    | **{{ pref('show_layer_weight_mark').label }}** | Show how slow a View Layer is to switch to, after its name. Off at first. Found in: Columns |
    | **Marker Moved to a Free Frame** | Confirm when a new camera marker has to land on a later frame because the one asked for is taken. Found in: Camera popover, Multi-Cam |
    | **Order** | The order of the icons in every tree row. Built-in order at first |
    | **{{ pref('show_preset_info_icon').label }}** | Show an info icon on a preset row whose values are also animated. Off at first. Found in: Columns |
    | **Shape Refresh** | How eagerly a marked outline follows a shape that is being deformed, by a shape key or anything else. Auto measures what each object costs and lets the cheap ones keep up while the heavy ones wait for playback to stop |
    | **Shared Action Color** | Color of the bar marking View Layers that share the active action |
    | **Show In Overlays Menu** | Show the Diff State switch in Blender's own Overlays menu |
    | **{{ pref('tree_icon_sets_as').label }}** | Drop-down or buttons for the icon sets in the tree title. Found in: Tree |
    | **Sidebar Start Tab** | The tab the 3D View sidebar opens with |
    | **Source Button** | Show the info button at the end of each Inspector Channels row. Off at first. Found in: Columns |
    | **{{ pref('default_tree_line_width').label }}** | Thin, Medium or Wide for the tag line and the shared-action mark |
    | **Spacing** | Tight, Normal or Wide space between the icons. Tight at first |
    | **Start Batch Render** | Confirm before starting a Batch Render. Found in: Batch Render |
    | **Still Mode Click** | Which kind a plain click on the Still Mode button switches on |
    | **Swap Materials List** | How many rows the Swap List shows for materials |
    | **{{ pref('show_switch_details_button').label }}** | Show the button for the last take switch's steps beside the Watchlist. Off at first. Found in: Columns |
    | **Takes Panels** | Where the Takes panels show: sidebar, own editor or both |
    | **Timeline Click** | Which kind a plain click on the Timeline button switches on |
    | **Tree Line** | Draw the tree indent lines (tag colors have their own switch) |
    | **Used** | Show the icons that hold a value on a row. Found in: Tree |
