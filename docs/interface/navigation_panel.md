---
icon: material/compass
---

# Navigation Panel

**Location:** *3D Viewport > Sidebar (++n++) > Takes tab*

This is your main control center. It holds the Takes Tree, the cascade override icons, and batch rendering.

## :material-page-layout-header: Header Controls

The header has two rows. The top row carries the shared mode toggles, the warning icons, and quick buttons.

The bottom row is the panel switcher. Click a tab to show that panel and hide the others.

??? info "Top row — left side: the mode toggles"
    | Control | Description |
    |---------|-------------|
    | **Rest Mode** (ghost) | Temporarily shows every View Layer's rest baseline — see [Rest State](../features/rest_state.md). Click it to switch it on or off. ++shift++ + click opens the Rest Action picker. The ghost is a line with no Rest Action, solid with one, and red when that action is missing. The button dims until you pick one. Takes turns with Value Lock. |
    | **Still Mode** (still camera) | Pins every take's timeline to its still frame — see [Still Mode](../features/still_mode.md). Click it to switch it on or off. ++shift++ + click picks **Still** or **Animation**. Turning it on parks Frame Sync until you switch back. |
    | **Value Lock** (padlock) | Protects the scene's unkeyed values while you work — see [Value Lock](../features/value_lock.md). Mutually exclusive with Autokey. |
    | **Autokey** | Toggles Blender's auto-keying across all scenes at once. Blender 5.2 ships *Only Insert Available* enabled, which makes auto-keying silently skip channels that were never keyed — the state every fresh take starts in. Takes offers to manage that preference for you: enabling Autokey turns it off, disabling Autokey restores it. You are asked once — see [Autokey Is Being Blocked](#autokey-is-being-blocked). |
    | **Timeline Mode** | Chooses what the timeline drives. Click it to switch it on or off. ++shift++ + click picks the mode. ++alt++ + click opens the settings behind it. **Frame Sync** keeps every take on the same frame. **Scene Follow** lets the window move with your mouse between a sequencer and a viewport — see [Sequencer](../features/sequencer.md). **Viewport Preview** plays the shot under the playhead in the 3D viewport — see [Viewport Preview](../features/sequencer.md#viewport-preview). Only Frame Sync is greyed out while Still Mode is on: the two pull the playhead in opposite directions. |
    | **Variant Live** (sync arrows) | Shows the [variant](../features/variant_switch.md) state you are editing live in the viewport. Switching it off restores what the take assigns. ++alt++ + click arms it *and* opens the Variants list. It sits here because it is a **mode**, beside the mode it excludes: arming Live switches Autokey off, and arming Autokey switches Live off. Greyed out when the file has no products. |
    | **Diff State** (bounding box) | Colours objects by the state they are in — keyed, or drifted from their rest baseline. Click it to switch it on or off. ++shift++ + click picks the state: **Take State**, **Drift State** or **All** — see [Diff State](../features/diff_state.md). It only looks at the scene, so nothing else ever holds it off. |

    A mode switched back on comes back in the kind you last picked. Change that, or hide any of these buttons, under *Preferences ▸ Interface ▸ Overlay ▸ Mode Row*. A hidden mode stays in the [Mode Pie](../features/pie_menus.md#mode-pie).

??? info "Top row — right side: warnings, save, help, gear"
    | Control | Description |
    |---------|-------------|
    | **Warning icons** | One small red icon per warning family that has something to show: **Presets**, **Cascade**, **Cameras**, **Variants**, **Objects**, **System**. Hover one to see which warnings are inside and how many. Click it to open that family's panel below the header — see [Warnings](#warnings). |
    | **Save** | Appears in red when there are unsaved preference changes. Click it to save. |
    | **Help** | Opens the documentation (this wiki). |
    | **Settings (gear)** | Click — opens the addon's preferences. **Alt+Click** — toggles the hidden diagnostic panel ([Process Monitor / Debug Console / View Layer Switch Profiler](../features/process_monitor.md)). Its sidebar carries **Restart Processes**, and each view adds its own: **{{ op('tks.dm_copy').bl_label }}** in the Debug Console, and **{{ op('tks.undo_monitor_record').bl_label }}**, **{{ op('tks.undo_monitor_copy').bl_label }}** and **{{ op('tks.um_log_files').bl_label }}** in the Undo Monitor. See [Debug](../preferences/debug.md). |

??? info "Bottom row — the four panel tabs"
    <!-- Tab labels are pulled from the addon's manifest so they auto-update if a
         panel's bl_label changes. -->

    | Tab | Shows |
    |-----|-------|
    | **{{ panel('TKS_PT_Globals').bl_label }}** (world icon, no text label) | Project-wide settings, presets, rules, tags, Variant Switch — see [Globals Panel](../features/globals.md). |
    | **{{ panel('TKS_PT_Context').bl_label }}** | The Takes Tree and per–View Layer cascade. |
    | **{{ panel('TKS_PT_Inspector').bl_label }}** | Watchlist of managed and pinned objects with their animated parts and actions, each part showing its keyframable values (see [Part Values](inspector_panel.md#channels-mode)), plus the Slotted Actions page. |
    | **{{ panel('TKS_PT_BatchRender').bl_label }}** | Render queue and modal/background controls. |

    A **link toggle** (🔗 / 🔓) sits between Context and Inspector. With it on, clicking
    either reveals both at once. With it off, the switcher returns to one-at-a-time mode.

Choose **Window ▸ New Takes Window** to open the Takes panels in a window of their own. It shares the main window's view layer, so picking a take there switches the main viewport. The menu item appears only when **Takes Panels** in [Preferences ▸ Interface](../preferences/ui.md#panels) is **Own Editor** or **Both**.

??? info "The Takes editor header: the panel menu"
    <!-- Every panel row of this menu runs {{ op('tks.show_editor_panel').bl_label }}; the rows carry the panel names, so no page text shows that label. -->
    A Takes editor or Takes window has a menu button at the right edge of its header. It shows the icon of the panel you are on, and its name when the editor is wide enough. Click it to open the panel menu. A click on a panel shows that panel in this editor only.

    | Entry | What a click does |
    |-------|-------------------|
    | **Context**, **Inspector**, **Batch Render**, **External Files** | Shows that panel. **External Files** lists the files this file uses from outside — see [External Files](../features/external_files.md). |
    | **Globals** | Opens a sub-menu: **Presets**, **Variant**, **Rules**, **Tags**, **Prompts**. A click shows the Globals panel on that part. |
    | **Monitoring** | Opens a sub-menu: **Process Monitor**, **Debug Console**, **VL Switch Profiler**, **Undo Monitor**. A click shows that monitor — see [Process Monitor](../features/process_monitor.md). |
    | **Help** | Opens the documentation. |
    | **Settings** | Opens the add-on's preferences. |

    The row of the panel you are on looks pressed. The menu ends with the add-on's version in grey.

    On the **Context** panel, a red warning button sits left of the menu button while a warning family has something to show. Its menu lists one row per family with its count. A click opens that family's box in the Context panel; a click on the open family closes it. See [Warnings](#warnings).

## :material-file-tree: The Takes Tree

One list for your whole project. Five tiers live in the tree.

The sixth, **Global**, is an implicit root you edit from the [Globals](../features/globals.md) panel.

```
🌐 Global                       ← edited in the Globals panel
└─ 📁 Scene Group
   └─ 🎬 Scene
      └─ 📂 View Layer Group
         └─ 🔲 View Layer
            └─ 📌 Take
```

### :material-format-list-bulleted: Row Elements

Every View Layer row carries a strip of cascade override icons. They show at a glance which properties are overridden at that level.

??? info "The nine row icons"
    - **Tag** — Assigned color tag
    - **Still / Anim** — whether this row is a still or an animation
    - **Variant** — Active variant switch state
    - **Action** — Cascade action assignment. It turns into a **ghost** when a rest action is in play.
    - **Compositor** — Node tree override
    - **World** — World/environment override
    - **Camera** — Camera assignment
    - **Output** — Output tag/rule
    - **Render** — Render preset

Double-click a row's icon to fold or unfold that row. Double-clicking the name still renames it.

??? tip "Narrow panels: the overflow ⋯ button"
    When the panel is narrow, the cascade icons collapse into one **⋯** button.
    Click it to open a popover showing all icons in full. The popover also lists the icons you switched off under **Icons**.

    The **⋯** button shows what hides behind it. It is dim while none of those icons holds a value, bright while one does, and red while one has a problem. The Render icon never lights it.

    On a take, the popover has a **Note** place in the Tag slot, so you can write a note while the Tag icon is folded. ++alt++ + click on the note keeps it; clear it in its editor.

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

Thin indent lines draw the hierarchy for you. Tag colours can paint a line, so you spot a group fast. You set both in [List Design](#list-design).

In a narrow list the tree levels stay straight and the lines keep their width. While the preview image shows on a View Layer row, the preview takes the place of the View Layer icon.

### :material-filter: Filtering the Tree {: #tag-filter }

The **funnel** icon in the tree's side column filters the tree by tag.

Click it to open **{{ op('tks.tag_filter_popover').bl_label }}**, then pick a tag. Only rows carrying it stay — and a Scene stays visible when any of its View Layers matches.

At the top of the popover, under **Action**, the **Same as Active View Layer** toggle keeps only the rows that share the active View Layer's action.

??? info "Details"
    The popover lists only tags that are actually assigned somewhere, plus a
    **-- Show All --** row that clears the filter. The funnel stays highlighted
    while any filter is active, so you can see why rows are missing.

    A filter button in the tree's stats row, **{{ op('tks.clear_tree_filters').bl_label }}**, switches every tree filter off at once. The same button clears a list's own search.

    Filtering the *tree* is generous: a parent survives when a child matches.
    Filtering a *render* by tag is strict — the render menu's **Select Tag** scope
    matches a View Layer's own tag only. See [Tag & Filter Takes](../workflows/tag_and_filter.md).

### :material-arrow-up-down: Moving Rows

The **up** and **down** arrows in the column right of the tree move the highlighted row one step.

++shift++ + click an arrow to move **every ticked row** at once. The highlight leads the move, then settles back on the ticked rows, so your selection stays with them.

### :material-checkbox-marked-outline: Ticked Rows { #row-ticks }

The tick box at the left of a row marks it for bulk actions. It is not the highlighted row, which is the one you are working in.

Turn the ticks on with the **☐** icon in a list's stats row. Scene, View Layer, Group and Take rows then show a tick. Variant tree rows do too: see [Variant Tree](variant_tree.md).

Ticked rows are what these actions work on, instead of the highlighted row alone:

- **{{ op('tks.delete_selected_context_items').bl_label }}** with the **−** button.
- ++shift++ + click an up or down arrow, as above.
- Group, ungroup, and paste of View Layer settings.

??? info "Mixed ticks and skipped rows"
    With different kinds of rows ticked, ++ctrl+g++ or ++alt+g++ opens a small dialog: **Several kinds of rows are ticked. Pick what to group.** It lists Scenes, Scene Groups, View Layers and View Layer Groups. View Layers are offered per scene, or as one group per scene.

    Paste, **Push to Selected** and **Push Tag to Selected** use only ticks that count: the list is in multi-select and no type filter hides the row. Their last message ends with how many ticked rows they skipped, for example "Skipped 3 ticked rows that are hidden."

Click a stat icon to filter by type. Only rows of that type then show a tick and count. See [Multi-Select](hotkeys.md#multi-select).

## :material-tune: Tree Display Settings { #tree-display-settings }

Open the tree's **row menu** — ++shift+right-button++ on a row, or the dropdown button under the **+** and **−**. Three entries at the foot open a settings popover each: **{{ op('tks.list_design_settings').bl_label }}**, **{{ op('tks.icon_visibility_settings').bl_label }}** and **{{ op('tks.preview_settings').bl_label }}**.

**{{ op('tks.list_design_settings').bl_label }}** is the look every list shares. **{{ op('tks.icon_visibility_settings').bl_label }}** is what each tree row shows and when its icons fold.

Each of the two has a **{{ op('tks.sync_tree_to_prefs').bl_label }}** button. It saves only its own part into your preferences, and it turns red while that part differs from the saved default.

### :material-palette-outline: List Design { #list-design }

The **{{ op('tks.list_design_settings').bl_label }}** popover is in the row menu of every tree and split list. Its settings apply to all of them at once. The same settings sit in *Preferences > Interface > Lists*; see [List Design](../preferences/ui.md#list-design).

??? info "What List Design holds"
    | Box | Setting | Description |
    |-----|---------|-------------|
    | **All Lists** | **Tree Line** | Draws the thin tree lines. |
    | **All Lists** | **Line Strength** | How strong the plain lines and the divider read, from 0 to 100 %, 100 % at first. Greyed while both lines and divider are off. |
    | **Takes and Variant Tree** | **Tag Color** | Paints a tag's colour as a line on the row. |
    | **Takes and Variant Tree** | **Tag Strip Width** | Thin, Medium or Wide for the tag line and the shared-action mark. Greyed while **Tag Color** is off. |
    | **Takes and Variant Tree** | **View Layer Icon** | **Box** or **Socket** for the active View Layer. **Color** tints the Socket only. |

### :material-eye-outline: Tree Icons { #tree-icons }

The **{{ op('tks.icon_visibility_settings').bl_label }}** popover is where you control what each Takes tree row shows. The same settings sit in *Preferences > Interface > Tree Icons*; see [Tree Icons](../preferences/ui.md#tree).

??? info "What Tree Icons holds"
    | Box | Description |
    |-----|-------------|
    | **Icons** | Per-icon show/hide toggles: Tag, Variant, Action, Compositor, World, Camera, Output Rule, Render. **Divider** draws a thin line between the names and the icons of every row. **Spacing** sets the space between the icons. **Order** sets which icon comes first. |
    | **Pin Outside Collapse** | Force certain icons to always show, skipping the overflow **⋯**. |
    | **Collapse** | **Mode**: Auto (folds when the panel is narrow, with a minimum width), Pinned (only pinned icons show), Show All (nothing folds), or Compact. Compact shows on each row only the icons that hold a value there, side by side; pinned icons keep a fixed place, and **⋯** lists the rest. **Fold When Narrow** and **Show All Button** are here too. |
    | **Marks** | **Mark Shared Actions**: how View Layers that share an action are marked. |

**Spacing** has three steps: Tight, Normal and Wide. Tight is the default and looks as before. More space makes the icon strip wider, so the names get shorter. At Normal or Wide a narrow list folds its icons sooner. In Auto mode, raise **Min Width** to keep the icons showing longer.

**Order** moves the icons around. Pick an icon in the drop-down, then click the left or right arrow to move it one place. Both arrows and the reset button are **{{ op('tks.tree_column_move').bl_label }}** buttons. The reset button asks for a confirmation, then puts the built-in order back. Every tree row follows the order, in the Pinned and Compact modes too, and so does the **⋯** popup. **Render** always stays last. The icon pie keeps its own layout and does not follow the order. **Save as Default** keeps the order for new files.

**Fold When Narrow** is on by default. When a list is too narrow for its rows, every icon folds into **⋯**, so names and tree lines keep their size. It overrules the Collapse mode.

### :material-eye-plus-outline: Show All { #show-all }

The **Show All** button sits beside the tree. It shows every icon column at once, so you can set values right in the rows. The Collapse mode you chose stays as it was.

1. Switch **Show All Button** on in **Collapse**. It is off at first.
2. Click **Show All**. Every icon column you have not switched off shows.
3. Click it again to go back to your Collapse mode.

While **Show All** is on, rows never fold in narrow lists, whatever **Fold When Narrow** says. Switching the button off ends Show All. The button does not show while the Collapse mode is Show All, since nothing folds then.

??? info "What Previews holds"
    Master toggle, viewport-snapshot button, render button, refresh, size,
    background colour, transparent background. See
    [View Layer Preview](../features/vl_preview.md).

**Collection Visibility** and **Isolate** are not in either popover — they are things you do to a *row*, so they live in the row menu itself. See [Show One Camera at a Time](../workflows/show_one_camera.md).

## :material-alert-outline: Warnings

Warning icons appear in the header only when the addon finds a problem. A clean file shows none.

Warnings are sorted into six families. Each family with a problem shows one small red icon. Hover it to see what is inside.

1. Click a family icon. Its panel opens below the header, with the family's name as its title.
2. At the title's right, each warning of the family has a small button with its count. A warning with nothing to fix is greyed out.
3. Click a warning's button. Its list and its fix buttons show below.

Click the family icon again to close the panel. Opening another family closes the first one.

A family is open in one place at a time: the 3D View sidebar, one Takes editor or one Takes window. Open it somewhere else and it moves there. While the panels are locked, and for a wrong naming token, it shows in every place.

!!! warning "Panels greyed out?"
    While Takes is waiting on a restore question, the whole panel locks — badges and mode buttons included. Answer the restore block and it unlocks. See [Snapshots & Recovery](../preferences/data.md#snapshots).

??? info "Every family and the warnings inside it"
    | Family | Warning | Trigger | What it surfaces |
    |--------|---------|---------|------------------|
    | **Presets** | Preset Changes | One or more render-related presets are **dirty** (edited live, not saved). | Per-tier list of dirty preset types and Accept / Revert controls. |
    | **Presets** | Presets Follow the Value Order | You opened a file whose presets now resolve differently, because a rule on a nearer level beats a preset on a farther one. | A card that lists each take, slot, old and new preset, and where the answer comes from. **Got it** closes it. **List all takes** lists every take. |
    | **Presets** | Missing Presets | One or more cascade preset references point to a JSON file that no longer exists. | Missing-preset list with file paths so you can re-import or re-create. |
    | **Cascade** | Rest Drift | The Rest Action is drifting from the current values for one or more managed objects. | Rest-drift list with per-property snap controls. |
    | **Cascade** | Slot Names | A slot rename is pending — a slot's name no longer matches its template. | Slot-mismatch list with rename actions. |
    | **System** | Preview Renames | One or more View Layer preview thumbnails have a pending rename after a Scene / VL rename. | Pending-preview-rename list with apply / dismiss controls. |
    | **Cascade** | Cascade Drift | Cascade resolution drifted — a stored cascade value no longer matches the resolver's current output. | Cascade-drift list with re-sync actions. The same panel also carries the **Camera needed** and **World needed** rows: nothing is assigned anywhere in the tree and the scene has no fallback, so each row offers a **▾** picker and a **+** create button that write straight to your adopt tier — see [Camera or World Needed](../features/cascade.md#needed-rows). |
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

The **File Upgrade** warning in **System** shows what was updated. Save the file to keep the change. Until then, the file on disk stays as it was.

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

This **System** warning lists every Output path that would go to the wrong place or be refused. Each row has a **{{ op('tks.fix_output_fault').bl_label }}** button. **{{ op('tks.fix_output_faults').bl_label }}** repairs a scene or the whole file.

Each scene has its own box that you can fold. A fault row shows the old path and the new one, with a refresh-icon button (**{{ op('tks.fix_output_fault').bl_label }}**) and a pencil button (**{{ op('tks.edit_output_fault').bl_label }}**) to edit it by hand. The warning lists faults even while the **Output** tab is closed.

**{{ op('tks.show_output_settings').bl_label }}** takes you to the scene with the fault. It opens the **Output** tab of the Properties editor, where the red fields are.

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

This warning is a member of the **System** family. Open the System panel to see it.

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
    | **Divider** | Draw a thin line between the names and the icons of every row |
    | **Spacing** | Tight, Normal or Wide space between the icons. Tight in new files |
    | **Order** | The order of the icons in every tree row. Render always stays last |
    | **Fold When Narrow** | Fold every tree icon into the ⋯ button when a list is too narrow for its rows |
    | **Line Strength** | How strong the plain tree lines and the divider read, in percent |
    | **Refresh Interval** | Seconds between auto-refresh reads |
    | **Show Cache Version Warning** | Show details about the cache version mismatch between this file and the running add-on |
    | **Show Category** (Process Monitor) | Show category column |
    | **Show Category** (Debug Console) | Show category column (e.g. CORE) |
    | **Show All Button** | Show the Show All button beside the tree |
    | **Show Detail** | Show the reason or the state behind each step |
    | **Show Exec Time** | Show execution time column |
    | **Show Heartbeat** | Show heartbeat age column |
    | **Show Kind** | Show handler/timer column |
    | **Show Other Sources** | List undo tape files written by other add-on folders too |
    | **Tag Strip Width** | Thin, Medium or Wide for the tag line and the shared-action mark |
    | **Show Time** | Show when each step happened |
    | **Show Timestamp** | Show timestamp column |
    | **Show Topic** | Show topic/subtopic column |
