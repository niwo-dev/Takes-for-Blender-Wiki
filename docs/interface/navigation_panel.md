---
icon: material/compass
---

# Navigation Panel

**Location:** *3D Viewport > Sidebar (++n++) > Takes tab*

This is your main control center. It holds the Takes Tree, the cascade override icons, and batch rendering.

## :material-page-layout-header: Header Controls

One row sits at the top. Its left side holds the modes. Its right side holds warnings and panels.

{{ ui_view('top-strip-warnings-closed', marks=['TKS_MT_EditorModes', 'tks.value_lock_toggle', 'TKS_MT_EditorWarnings', 'Context']) }}

??? ui-notes "What the numbers mean"
    1. **The three-dots drop-down** lists the modes that are not buttons.
    2. **A mode button** switches its mode on or off.
    3. **The red button** appears when something needs your attention.
    4. **The panel drop-down** names your panel. Pick another one there.

??? info "The mode buttons"
    | Control | Description |
    |---------|-------------|
    | **Rest Mode** (ghost) | Temporarily shows every View Layer's rest baseline — see [Rest State](../features/rest_state.md). Click it to switch it on or off. ++shift++ + click opens the Rest Action picker. The ghost is a line with no Rest Action, solid with one, and red when that action is missing. The button dims until you pick one. Takes turns with Value Lock. |
    | **Still Mode** (still camera) | Pins every take's timeline to its still frame — see [Still Mode](../features/still_mode.md). Click it to switch it on or off. ++shift++ + click picks **Still** or **Animation**. Turning it on parks Frame Sync until you switch back. |
    | **Value Lock** (padlock) | Protects the scene's unkeyed values while you work — see [Value Lock](../features/value_lock.md). Mutually exclusive with Autokey. |
    | **Autokey** | Toggles Blender's auto-keying across all scenes at once. Blender 5.2 ships *Only Insert Available* enabled, which makes auto-keying silently skip channels that were never keyed — the state every fresh take starts in. Takes offers to manage that preference for you: enabling Autokey turns it off, disabling Autokey restores it. You are asked once — see [Autokey Is Being Blocked](#autokey-is-being-blocked). |
    | **Timeline Mode** | Chooses what the timeline drives. Click it to switch it on or off. ++shift++ + click picks the mode. ++alt++ + click opens the settings behind it. **Frame Sync** keeps every take on the same frame. **Scene Follow** lets the window move with your mouse between a sequencer and a viewport — see [Sequencer](../features/sequencer.md). **Viewport Preview** plays the shot under the playhead in the 3D viewport — see [Viewport Preview](../features/sequencer.md#viewport-preview). Only Frame Sync is greyed out while Still Mode is on: the two pull the playhead in opposite directions. |
    | **Variant Live** (sync arrows) | Shows the [variant](../features/variant_switch.md) state you are editing live in the viewport. Switching it off restores what the take assigns. ++alt++ + click arms it *and* opens the Variants list. It is a **mode**, listed beside the mode it excludes: arming Live switches Autokey off, and Autokey stays greyed until you switch Live off. Greyed out when the file has no products. |
    | **Diff State** (bounding box) | Colours objects by the state they are in — keyed, or drifted from their rest baseline. Click it to switch it on or off. ++shift++ + click picks the state: **Take State**, **Drift State** or **All** — see [Diff State](../features/diff_state.md). It only looks at the scene, so nothing else ever holds it off. |

    A mode switched back on comes back in the kind you last picked. Change that, or pick which modes are buttons, under *Preferences ▸ Interface ▸ Overlay ▸ Mode Row*. A mode that is on also shows as a button. Every mode is in the [Mode Pie](../features/pie_menus.md#mode-pie) too.

??? info "The right side: warnings, help and settings"
    | Control | Description |
    |---------|-------------|
    | **Warning button** (red) | Shows while a warning family has something to show: **Presets**, **Cascade**, **Cameras**, **Variants**, **Objects**, **System**. Its menu lists those families with their counts. See [Warnings](#warnings). |
    | **Unsaved preference changes** | Raise a warning under **System**. Its **{{ op('tks.save_preferences').bl_label }}** button saves them. |
    | **Help** | In the panel drop-down. **Documentation** opens this wiki. |
    | **Settings** | In the panel drop-down. Opens the add-on's preferences. |
    | **Monitoring** | In the panel drop-down, once **{{ pref('show_monitoring').label }}** is on: [Process Monitor, Debug Console, VL Switch Profiler, Undo Monitor](../features/process_monitor.md). **Restart Processes** sits beside the Process Monitor's list. The Debug Console adds **{{ op('tks.dm_copy').bl_label }}**. The Undo Monitor adds **{{ op('tks.undo_monitor_record').bl_label }}**, **{{ op('tks.undo_monitor_copy').bl_label }}** and **{{ op('tks.um_log_files').bl_label }}**. See [Debug](../preferences/debug.md). |

??? info "What each panel holds"
    <!-- Panel labels are pulled from the addon's manifest so they auto-update if a
         panel's bl_label changes. -->

    | Panel | Shows |
    |-------|-------|
    | **{{ panel('TKS_PT_Globals').bl_label }}** | Project-wide settings, presets, rules, tags, Variant Switch — see [Globals Panel](../features/globals.md). |
    | **{{ panel('TKS_PT_Context').bl_label }}** | The Takes Tree and per–View Layer cascade. |
    | **{{ panel('TKS_PT_Inspector').bl_label }}** | Watchlist of managed and pinned objects with their animated parts and actions, each part showing its keyframable values (see [Part Values](inspector_panel.md#channels-mode)), plus the Animation and Actions & Slots views. |
    | **{{ panel('TKS_PT_BatchRender').bl_label }}** | Render queue and modal/background controls. |

Choose **Window ▸ New Takes Window** to open the Takes panels in a window of their own. It shares the main window's view layer, so picking a take there switches the main viewport. The menu item appears only when **Takes Panels** in [Preferences ▸ Interface](../preferences/ui.md#panels) is **Own Editor** or **Both**.

??? info "The Takes editor header: the panel menu"
    <!-- Every panel row of this menu runs {{ op('tks.show_editor_panel').bl_label }}; the rows carry the panel names, so no page text shows that label. -->
    The same row is the header of a Takes editor or Takes window. The panel drop-down sits at its right end. It shows your panel's icon, and its name when there is room. A click on a panel shows it; in a Takes editor, only that editor changes.

    | Entry | What a click does |
    |-------|-------------------|
    | **Context**, **Inspector**, **Batch Render**, **External Files** | Shows that panel. **External Files** lists the files this file uses from outside — see [External Files](../features/external_files.md). |
    | **Globals** | Opens a sub-menu: **Presets**, **Variant**, **Rules**, **Tags**, **Prompts**. A click shows the Globals panel on that part. |
    | **Monitoring** | Opens a sub-menu: **Process Monitor**, **Debug Console**, **VL Switch Profiler**, **Undo Monitor**. A click shows that monitor — see [Process Monitor](../features/process_monitor.md). |
    | **Help** | Opens a sub-menu: **Documentation**, **Report a Problem…**. |
    | **Settings** | Opens the add-on's preferences. |

    The row of the panel you are on looks pressed. The menu ends with the add-on's version in grey.

    In a Takes editor, the modes and the red warning button show on the **Context** panel only. See [Warnings](#warnings).

## :material-file-tree: The Takes Tree

One list for your whole project. Six tiers live in the tree.

The top one, **Global**, is the first row of the tree. Set its values with the icons on that row.

```
🌐 Global                       ← first row of the tree
└─ 📁 Scene Group
   └─ 🎬 Scene
      └─ 📂 View Layer Group
         └─ 🔲 View Layer
            └─ 📌 Take
```

### :material-format-list-bulleted: Row Elements

Every View Layer row carries a strip of cascade override icons. They show at a glance which properties are overridden at that level. You choose which ones show with [icon sets](#tree-icons).

Here the **Animation** set is on.

{{ ui_view('context-auto-example', 600, marks=['Animation', ('tks.assign_tag_popover', 'Beauty'), ('tks.vl_action_popover', 'Beauty'), ('tks.vl_camera_popover', 'Beauty'), ('tks.cascade_overflow_popover', 'Beauty')]) }}

??? ui-notes "What the numbers mean"
    1. **Animation** is the icon set that is on. You pick it in the tree title.
    2. **Tag** shows the color tag of the row.
    3. **Action** shows the action of the row.
    4. **Camera** shows the camera of the row.
    5. **The ⋯ button** holds the other icons.

??? info "The ten row icons"
    - **Tag** — Assigned color tag
    - **Still / Anim** — whether this row is a still or an animation
    - **Variant** — Active variant switch state
    - **Action** — Cascade action assignment. It turns into a **ghost** when a rest action is in play.
    - **Compositor** — Node tree override
    - **World** — World/environment override
    - **Camera** — Camera assignment
    - **Automation Rule** — Output tag/rule
    - **Prompts** — Assigned prompt
    - **Render** — Render on or off for this row

Double-click a row's icon to fold or unfold that row. Double-clicking the name still renames it.

??? tip "Narrow panels: the overflow ⋯ button"
    Icons that have no place on the row sit behind one **⋯** button.
    Click it to open a popover with those icons in full. See [how rows fold](#row-steps).

    The **⋯** button shows what hides behind it. It is dim while none of those icons holds a value, bright while one does, and red while one has a problem. The Render icon never lights it.

    On a take, the popover has a **Note** place in the Tag slot, so you can write a note while the Tag icon is not on the row. ++alt++ + click on the note keeps it; clear it in its editor.

??? tip "Expand or collapse in bulk"
    The expand chevron on Scene, Group and View Layer rows responds to modifiers.
    Take rows are the end of a branch, so they carry no chevron.

    | Shortcut | Reach |
    |----------|-------|
    | Click | Just this row. |
    | ++ctrl++ + click | This row **and all its nested children**. |
    | ++shift++ + click | **All rows of the same type**, like Blender's Outliner. |
    | ++alt+shift++ + click | **Every row in the tree**, whatever its type. |

### :material-vector-line: Tree Lines

Thin indent lines draw the hierarchy for you. Tag colours can paint a line, so you spot a group fast. You set both under [the look of the lists](#list-design).

In a narrow list the tree levels stay straight and the lines keep their width. While the preview image shows on a View Layer row, the preview takes the place of the View Layer icon.

### :material-filter: Filtering the Tree {: #tag-filter }

The **funnel** icon in the tree's side column filters the tree by tag.

Click it to open **{{ op('tks.tag_filter_popover').bl_label }}**, then pick a tag. Only rows carrying it stay — and a Scene stays visible when any of its View Layers matches.

In the popover, under **Action**, the **Same as Active View Layer** toggle keeps only the rows that share the active View Layer's action.

??? info "Details"
    The popover lists only tags that are actually assigned somewhere, plus a
    **-- Show All --** row that clears the filter.

    While a filter is on, a lit filter button shows in the tree's stats row, so you can see why rows are missing. It is **{{ op('tks.clear_tree_filters').bl_label }}**: it switches every tree filter off at once. The same button clears a list's own search.

    Filtering the *tree* is generous: a parent survives when a child matches.
    Filtering a *render* by tag is strict — the render menu's **Select Tag** scope
    matches a View Layer's own tag only. See [Tag & Filter Takes](../workflows/tag_and_filter.md).

### :material-arrow-up-down: Moving Rows

The **up** and **down** arrows in the column right of the tree move the highlighted row one step.

To move ticked rows, highlight one of them and ++shift++ + click an arrow. The ticked rows of the same kind under the same parent move together. Groups move one at a time. The highlight leads the move, then settles back on the ticked rows, so your selection stays with them.

### :material-checkbox-marked-outline: Ticked Rows { #row-ticks }

The tick box at the left of a row marks it for bulk actions. It is not the highlighted row, which is the one you are working in.

Turn the ticks on with the **☐** icon in a list's stats row. Scene, View Layer, Group and Take rows then show a tick. Variant tree rows do too: see [Variant Tree](variant_tree.md).

Ticked rows are what these actions work on, instead of the highlighted row alone:

- **{{ op('tks.delete_selected_context_items').bl_label }}** with the **−** button.
- ++shift++ + click an up or down arrow, as above.
- Group, ungroup, and paste of View Layer settings.

??? info "Mixed ticks and skipped rows"
    With different kinds of rows ticked, ++ctrl+g++ or ++alt+g++ opens a small dialog that asks what to group (++ctrl+g++) or ungroup (++alt+g++). It lists Scenes, Scene Groups, View Layers and View Layer Groups. View Layers are offered per scene, or as one group per scene.

    Paste, **Push to Selected** and **Push Tag to Selected** use only ticks that count: the list is in multi-select and no type filter hides the row. Their last message ends with how many ticked rows they skipped, for example "Skipped 3 ticked rows that are hidden."

Click a stat icon to filter by type. Only rows of that type then show a tick and count. See [Multi-Select](hotkeys.md#multi-select).

## :material-tune: Tree Display Settings { #tree-display-settings }

The title of the tree holds the switches that pick which icons each row shows. Everything else is on the **Tree** page of the preferences.

To open that page, open the row menu and choose **Tree Settings**. The row menu opens with ++shift+right-button++ on a row, or with the dropdown button under **+** and **−**.

The same menu holds **{{ op('tks.preview_settings').bl_label }}** and the [**Split View**](context_properties.md#split-view) check box.

### :material-eye-outline: Icon Sets { #tree-icons }

An icon set is a name, an icon and a list of tree icons. One set is on at a time, or none. Switch to **Lighting**, and the rows show the icons you light with.

The **Tree** page of the preferences lists the sets.

{{ ui_view('prefs-ui-tree', 700, marks=[('Animation', 'Tree'), ('hidden', 'Animation'), 'Drop-down']) }}

??? ui-notes "What the numbers mean"
    1. **A set** has its own row. The bright icons are its tree icons.
    2. **The eye**, when open, puts the set in the tree title.
    3. **{{ pref('tree_icon_sets_as').label }}** picks a drop-down or buttons in the tree title.

To change the set, open the drop-down in the tree title and pick one, e.g. **Lighting**. Each entry shows how many icons it has. **No Set** turns sets off.

{{ ui_howto('tree-icon-set') }}

You can show the sets as buttons instead. Click the lit button to turn its set off. When the buttons do not fit, the drop-down comes back by itself.

In a narrow panel the drop-down gets smaller. In the end it shows only its icon and arrow, so you can still read the title.

??? info "The ready-made sets"
    | Set | Icons | In the title |
    |-----|-------|--------------|
    | **Animation** | Tag, Action, Camera | Yes |
    | **Look Dev** | Variant, World, Camera | Yes |
    | **Lighting** | Compositor, World, Camera | Yes |
    | **Render** | Still, Camera, Automation Rule, Render | Yes |
    | **Layout** | Still, Action, Camera | No |
    | **Review** | Tag, Variant, Action, Camera | No |
    | **Stills** | Still, Variant, Camera, Render | No |
    | **Compositing** | Compositor, Automation Rule, Render | No |
    | **Prompts** | Still, Camera, Prompts | No |
    | **Turntable** | Action, Camera, Render | No |

    Open a set's eye in the [list of sets](../preferences/ui.md#tree) to put it in the title. There you also change sets and add your own.

### :material-eye-plus-outline: All and Used { #show-all }

Two switches stand left of the sets. Each has its own list, so you decide which icons it may show.

{{ ui_view('context-auto-example', 600, marks=['FULLSCREEN_ENTER', 'CHECKMARK', 'Animation']) }}

??? ui-notes "What the numbers mean"
    1. **All** is the switch that shows every icon.
    2. **Used** (check mark) brings out the icons that hold a value on a row.
    3. **The set** works together with both switches, **All** and **Used**.

???+ info "What a wide row shows"
    | All | Used | Set | The row shows |
    |-----|------|-----|---------------|
    | On | On | On | The **All** icons, the set, and the used icons |
    | On | Off | On | The **All** icons and the set |
    | On | On | Off | The **All** icons and the used icons |
    | On | Off | Off | The **All** icons |
    | Off | On | On | The set, with other used icons left of it |
    | Off | Off | On | The set |
    | Off | On | Off | The used icons |
    | Off | Off | Off | Only **⋯** |

    **Render** has no value to use. With **Used** on, it keeps a fixed place if the **Used** list holds it.

### :material-arrow-collapse-horizontal: Narrow Panels { #row-steps }

The tree shows the widest step that fits the panel, and the whole list takes the same step.

Each step keeps all its icons until the panel is very narrow. The names and the tree levels get narrower first. Then the list takes the next step:

1. Every icon of **All**.
2. The set in fixed places, with used icons left of it.
3. Only the set. Without a set, the used icons.
4. Only **⋯**.

A step is there only while its switch is on. **⋯** is always the last step. A set never loses single icons: all of them go behind **⋯** together.

A switch looks dim when it is on but a narrower step decides what you see. You can still click it.

??? info "What is remembered"
    Sets and switches belong to you, never to the .blend file. A file from someone else opens with your own.

    The switches are remembered on each computer. With **Autosave Preferences** off, they go back to the saved state each time a file opens. See [Preference Files](../preferences/data.md).

??? info "If you update from an older version"
    - You start with **Used** and **Animation** on.
    - Icons you had hidden stay hidden. They are off in **All** and **Used**, and left out of the ready-made sets. A set with no icon left has its eye closed.
    - **{{ op('tks.tree_icon_set_restore').bl_label }}** brings the full sets back. To show an icon in **All** or **Used** again, click it in that row of the list.
    - Your pinned icons and your collapse mode are not taken over. Set them up once as a set.

### :material-palette-outline: List Design { #list-design }

Tree lines, the divider, tag colours and the View Layer icon are set on the **Tree** page. They apply to every tree and split list at once. See [the look of the lists](../preferences/ui.md#list-design).

??? info "What Previews holds"
    Master toggle, viewport-snapshot button, render button, refresh, size,
    background colour, transparent background. See
    [View Layer Preview](../features/vl_preview.md).

**Collection Visibility** and **Isolate** are not settings — they are things you do to a *row*, so they live in the row menu itself. See [Show One Camera at a Time](../workflows/show_one_camera.md).

## :material-alert-outline: Warnings

A red warning button appears only when the add-on finds a problem. A clean file shows none.

Warnings are sorted into six families. The button's menu lists each family with a problem, and its count.

1. Click the red button and point at a family.
2. Pick a warning. Each one shows its count.
3. Its box opens below the row, with its list and fix buttons.

{{ ui_howto('warnings-open') }}

Click the **✕** in the box's title to close it. Picking another warning replaces the box.

A family is open in one place at a time: the 3D View sidebar, one Takes editor or one Takes window. Open it somewhere else and it moves there. While the panels are locked, and for a wrong naming token, it shows in every place.

!!! warning "Panels greyed out?"
    While Takes is waiting on a restore question, the panel locks. The mode buttons grey out, except **Diff State**. The red warning button still works and offers the **System** warnings, which hold the way out. Answer the restore block and the panel unlocks. See [Snapshots & Recovery](../preferences/data.md#snapshots).

??? info "Every family and the warnings inside it"
    | Family | Warning | Trigger | What it surfaces |
    |--------|---------|---------|------------------|
    | **Presets** | Preset Changes | One or more render-related presets are **dirty** (edited live, not saved). | Per-tier list of dirty preset types and Accept / Revert controls. |
    | **Presets** | Presets Follow the Value Order | You opened a file whose presets now resolve differently, because a rule on a nearer level beats a preset on a farther one. | A card that lists each take, slot, old and new preset, and where the answer comes from. **Got it** closes it. **List all takes** lists every take. |
    | **Presets** | Missing Presets | One or more cascade preset references point to a JSON file that no longer exists. | The missing preset names and where they are used, each with a clear button and a preset picker. |
    | **Cascade** | Rest Drift | The Rest Action is drifting from the current values for one or more managed objects. | Rest-drift list with per-property snap controls. |
    | **Cascade** | Slot Names | A slot rename is pending — a slot's name no longer matches its template. | Slot-mismatch list with rename actions. |
    | **System** | Preview Renames | One or more View Layer preview thumbnails have a pending rename after a Scene / VL rename. | Pending-preview-rename list with apply / dismiss controls. |
    | **Cascade** | Cascade Drift | Cascade resolution drifted — a stored cascade value no longer matches the resolver's current output. | Cascade-drift list with re-sync actions. The same panel also carries the **Camera needed** and **World needed** rows: nothing is assigned anywhere in the tree and the scene has no fallback, so each row offers a **▾** menu, the camera row also a **+** button, that write straight to your adopt tier — see [Camera or World Needed](../features/cascade.md#needed-rows). |
    | **Cascade** | Broken Assignments | A cascade assignment points at a datablock that no longer exists — deleted, or renamed outside the addon. | Broken-assignment list grouped by data type, with per-entry clear, a replace-via-picker button, and **Clear All** — see [Broken Assignments](../features/cascade.md#broken-assignments). |
    | **Cameras** | Camera Links | A Global- or Scene-Group-tier camera isn't linked into every scene that tier covers, so takes in those scenes are skipped. | Per-camera list of unreachable scenes with **Link** buttons and a link-into-all footer — see [Cross-Scene Camera Linking](../features/cascade.md#cross-scene-camera-linking). |
    | **Variants** | Variant Conflicts | A [Variant Switch](../features/variant_switch.md) would collapse two materials of one pool onto a single object, or two products drive the same object. | Conflict list naming the products, pools and objects involved, plus a rescan. |
    | **Presets** | Incompatible Presets | One or more preset JSON files on disk were written by an incompatible schema version. | Incompatible-preset list with quarantine / migrate actions — see [Render Presets](../features/render_presets.md). |
    | **Cameras** | Multi-Cam Paused | A take cuts between cameras while it is pinned to one frame, or two cuts sit on the same frame. | The takes involved, with the fix for each. |
    | **Variants** | Lost Swaps | A material swap's slot was removed. | The lost swaps, to move or let go. **Drop All Swaps** lets go of every lost swap at once. |
    | **Objects** | Waiting Objects | An object you set to a take wears no action yet. | The objects, each with an action picker or a way back to the take. |
    | **Objects** | Linked Objects | A watched object comes from another file and has no library override yet, or a linked file is missing. | The **Linked Files** card: each file with buttons to show, reload and override its objects. See [Linked Files](inspector_panel.md#linked-files). |
    | **Objects** | Adopted Objects | The file was made without the Takes add-on and came with its own animation. | The card described [below](#adopted). |
    | **System** | Add-on Changed | The add-on's files changed on disk while Blender runs, so the session still runs the old code. | A red box with **Save File** and **Restart Blender**. **Save File** is greyed when the file was never saved or has nothing to save. **Restart Blender** opens a new Blender on this file and closes this one, and asks first if the file has unsaved changes. |
    | **System** | File Upgrade | You opened a file from an older version, or rows of it found no match. | The card described [below](#file-upgrade). |
    | **System** | Cache Version | The active scene was last saved by a different addon version (a MAJOR.MINOR mismatch), so cached tree data may be stale. | A cache notice with a refresh action. |
    | **System** | Undo Shortcuts | A shortcut of yours, or a switched-off add-on key, stops **{{ pref('undo_gesture_macro').label }}** from working. | The card described [below](#undo-shortcuts). |
    | **System** | View Layer Preload | [View Layer Preload](context_properties.md#view-layer-preload) is enabled and a preload is running, or some layers are still cold ("Not Ready"). | The per-layer preload panel — readiness state for every View Layer, per-section Preload buttons, Cancel and ETA while running. It can open the **System** family **automatically** when an automatic preload starts, if you opt in via the preferences. |

### :material-file-sync: Upgrading an Older File { #file-upgrade }

A file from an older version is upgraded when you open it. Your groups and takes stay as they are. Scenes and view layers get a fixed ID, so a rename or an undo can no longer mix them up.

The **File Upgrade** warning in **System** shows what was updated. Save the file to keep the change. Until then, the file on disk stays as it was. **{{ op('tks.upgrade_result_ok').bl_label }}** closes the message. It also closes after 30 seconds on screen, or when you save.

If the file still waits, the card reads **File from an older version**. Press **{{ op('tks.upgrade_file').bl_label }}**. This happens after an undo, or when a part of the upgrade failed. One ++ctrl+z++ takes the upgrade back.

Some rows may be listed as **Without a match**. Their scene or view layer is gone from the file. Give each row a new place, or remove it.

??? info "The buttons for rows without a match"
    | Button | What it does |
    |--------|--------------|
    | **{{ op('tks.upgrade_match_row').bl_label }}** (magnifier on a row) | Pick the scene or view layer the row goes to, then press **Select Target**. What the target already has stays. |
    | **{{ op('tks.upgrade_drop_row').bl_label }}** (**✕** on a row) | Deletes that row from the file, with its groups, takes and marks. |
    | **Remove All Rows** | Deletes every row without a match. It shows when there is more than one row. |

    - Both remove buttons always ask first and list what goes.
    - Each change is one undo step.
    - With more than five rows, the list folds under **Rows**.
    - A line that starts with **This Take:** names an object that keeps its old marks.

### :material-folder-alert-outline: Output Path Faults { #output-path-faults }

This **System** warning lists every Output path that would go to the wrong place or be refused. Each row has a **{{ op('tks.fix_output_fault').bl_label }}** button. **Fix All** repairs one scene or the whole file.

Each scene has its own box that you can fold. A fault row shows the old path and the new one, with a refresh-icon button (**{{ op('tks.fix_output_fault').bl_label }}**) and a pencil button (**{{ op('tks.edit_output_fault').bl_label }}**) to edit it by hand. The warning lists faults even while the **Output** tab is closed.

### Animation That Came With the File { #adopted }

Open a file made without the add-on and a popup says what was kept: objects with their own animation, and any compositor, world or camera the scenes already had.

It asks one question. **Keep It All** leaves everything as it is. **Decide One by One** opens the card on this panel with every item on its own row.

??? info "The card's buttons"
    | Button | What it does |
    |---|---|
    | **{{ op('tks.adopted_keep').bl_label }}** | Leaves every adopted object in **All Takes**. Closing the card does the same. |
    | **{{ op('tks.adopted_to_one_take').bl_label }}** | Moves every adopted object onto the take you are in. In every other take they follow the take again. |
    | **{{ op('tks.adopted_drop').bl_label }}** | Hands every adopted object, compositor, world and camera back to the takes. It asks first and says how many. |
    | **{{ op('tks.adopted_object_to_take').bl_label }}** | The mode picker on one object's row: **Auto**, **Active Take**, **Every Take**, or a take you choose. |
    | **{{ op('tks.adopted_native_clear').bl_label }}** | On a compositor, world or camera row: the tier record goes and the cascade takes over. The datablock itself is untouched. |
    | **{{ op('tks.actionless_to_auto').bl_label }}** | On an object you took charge of that wears no action: hands it back to the takes. |

??? info "An object that waits for an action"
    A hand-set object can have no action. That is fine: the take let its own action go because it was never yours, and Takes makes an action for the object the moment you animate it. Give it one now, or hand it back to the take.

### Autokey Is Being Blocked

This warning is a member of the **System** family. Pick it under **System** in the red button's menu.

It means Autokey is on, but Blender would silently swallow your keyframes anyway. Pick **Let the Takes Add-on Manage** to hand the setting to the Takes add-on. The warning stays until Autokey keys again or you switch Autokey off.

??? warning "Why your keys vanish, and what each button does"
    Blender's *Only Insert Available* preference skips any channel that has never been
    keyed — which is exactly how every fresh take begins. It is enabled by default from
    Blender 5.2 onward. Without this warning, auto-keying looks active but records nothing.

    | Button | Effect |
    | -------- | -------- |
    | **Let the Takes Add-on Manage** | The Takes add-on borrows the preference: it switches *Only Insert Available* off while Autokey is on, and hands it back when Autokey goes off. Turns on **Manage 'Only Insert Available'** in [Preferences ▸ Workflow](../preferences/workflow.md). |

    The first time you toggle Autokey, a one-time **Autokey Setup** popup asks the same
    question and also offers to keep Blender's setting. If you keep it, the Takes add-on never touches the
    preference, and you can re-enable the automation under
    [Preferences ▸ Workflow](../preferences/workflow.md). The warning here stays until you
    let the Takes add-on manage it. Changing *Only Insert Available* by hand while the Takes add-on is holding it
    withdraws your consent — the Takes add-on stops managing it and the warning returns, so you can
    decide again.

### Undo Shortcuts { #undo-shortcuts }

This **System** warning means **{{ pref('undo_gesture_macro').label }}** cannot work for the shortcuts it lists. A move can then need two ++ctrl+z++ presses, with no action in the tree between them.

The card lists up to four shortcuts, then "and N more". Each one is a shortcut that something else holds first, or an add-on key that was switched off by hand.

??? info "What each button does"
    | Button | What it does |
    |--------|--------------|
    | **{{ op('tks.undo_keys_repair').bl_label }}** | Opens a dialog that lists each shortcut and what changes. Confirm it and the blocking shortcuts are switched off, not deleted, and a switched-off add-on key is switched on again. No other shortcut changes. |
    | **Change Myself** | Opens Blender's keymap preferences, so you change the listed shortcuts yourself. If Blender cannot open them, the button says so and does nothing. |
    | **Keep Mine** | Asks you to confirm, then switches **{{ pref('undo_gesture_macro').label }}** off and leaves your shortcuts as they are. A move can then need two ++ctrl+z++ presses. Switch it on again in the add-on's preferences, see [Debug](../preferences/debug.md). |

## :material-keyboard: Hotkeys

++ctrl+shift+c++ opens the [Navigation Pie Menu](../features/pie_menus.md). The tree takes the usual add, rename, delete and duplicate shortcuts.

Full list: [Keyboard Shortcuts](hotkeys.md)

## :material-format-list-checks: Every Display Switch

Every switch that changes what this panel shows.

??? info "Every display switch"
    | Setting | What it does |
    | --- | --- |
    | **Line Limit** (Debug Console) | Maximum number of log entries to display |
    | **Line Limit** (Undo Monitor) | Maximum number of undo steps to display |
    | **All** | Show every icon of the All list. They fold only in a very narrow panel. Off at first |
    | **Used** | Show the icons that hold a value on a row |
    | **Icon Set** | The set that is on in the tree title |
    | **{{ pref('tree_icon_sets_as').label }}** | Drop-down or buttons for the sets in the title |
    | **Divider** | Draw a thin line between the names and the icons of every row |
    | **Spacing** | Tight, Normal or Wide space between the icons. Tight in new files |
    | **Order** | The order of the icons in every tree row. Render always stays last |
    | **{{ pref('default_tree_line_strength').label }}** | How strong the plain tree lines and the divider read, in percent |
    | **Refresh Interval** | Seconds between auto-refresh reads |
    | **Show Category** (Process Monitor) | Show category column |
    | **Show Category** (Debug Console) | Show category column (e.g. CORE) |
    | **Show Detail** | Show the reason or the state behind each step |
    | **Show Exec Time** | Show execution time column |
    | **Show Heartbeat** | Show heartbeat age column |
    | **Show Kind** | Show handler/timer column |
    | **Show Other Sources** | List undo tape files written by other add-on folders too |
    | **{{ pref('default_tree_line_width').label }}** | Thin, Medium or Wide for the tag line and the shared-action mark |
    | **Show Time** | Show when each step happened |
    | **Show Timestamp** | Show timestamp column |
    | **Show Topic** | Show topic/subtopic column |
