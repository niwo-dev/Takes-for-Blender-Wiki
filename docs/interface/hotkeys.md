---
icon: material/keyboard
---

# Keyboard Shortcuts

Takes shortcuts work inside the **3D Viewport sidebar**. Press ++n++ to open it. The pies open over the 3D Viewport itself.

Keys shared by several lists are focus-aware: only the active list reacts.

---

## :material-dots-circle: Pie Menu

| Shortcut | Action |
|----------|--------|
| ++ctrl+shift+c++ | **Navigation Pie Menu** — eight slots, all reassignable. |
| ++f12++ | **F12 Render Pie** — pick a render scope before rendering. Off by default. |
| ++i++ | **Keyframe Pie** — replaces Blender's native insert menu. Off by default. |
| ++alt+i++ | **Clear Pie** — a pie of keyframe-clearing actions. Off by default. |
| ++shift+alt+q++ | **[Mode Pie](../features/pie_menus.md#mode-pie)** — the Navigation Panel's mode toggles at your cursor. Off by default. |
| ++ctrl+shift+f++ | **Tree Icon Pie** — the cascade properties of one row. Off by default. |

??? info "Default slots, and how to change them"
    West **Tree View**, East **Watchlist**, South **Animation**, North **Rules**,
    NW **Variants**, NE **Tags**, SW **Batch Render**, SE **Channels**.

    Reassign any slot in *Preferences > Workflow > Pie & Misc*. The optional pies
    have their master toggles there too.

    **Acts On** (Tree Icon Pie) picks the row the pie works on: the **Active View
    Layer** Blender shows, or the **Tree Selection**, the highlighted row in the
    Takes tree.

---

## :material-file-tree: Tree Edits

*These keys hit the list that has focus: Takes Tree, Tag Library, or Variant Tree.*

<!-- The shortcut column is generated from the addon's keymap manifest.
     If a binding changes in the addon source, this table updates on the
     next deploy. -->

| Shortcut | Action | Notes |
|----------|--------|-------|
| {{ keys('tks.global_delete') }} | **Delete** | Asks first. Removes the whole multi-selection. |
| {{ keys('tks.global_rename') }} | **Rename** | Opens the rename dialog. |
| {{ keys('tks.global_new') }} | **New (smart)** | Adds what fits the selected row. On a View Layer: a Take. |
| {{ keys('tks.global_new_menu') }} | **New (menu)** | Always opens the add menu instead. Takes Tree only. |
| {{ keys('tks.global_add_menu') }} | **Add Menu** | Opens the full add menu. |
| {{ keys('tks.global_group') }} | **Group** | Wraps the selection in a group. Takes Tree and Tag Library only. |
| {{ keys('tks.global_ungroup') }} | **Ungroup** | Takes the selection out of its group. Takes Tree and Tag Library only. |
| {{ keys('tks.global_retarget') }} | **Retarget** | Moves the selected item to another parent. Takes Tree, Tag Library and Inspector slots. |
| {{ keys('tks.global_duplicate') }} | **Duplicate** | Two bindings: full copy and linked copy. |
| ++shift++ + right-click | **Row menu** | Opens the right-click menu of the highlighted Takes row. Not on empty tree space. |

*The expand chevron on Scene, Group and View Layer rows answers to modifiers. Take rows are the end of a branch, so they carry no chevron. A double-click on a row's icon folds or unfolds that row in every list with sub-items. A double-click on the name still renames.*

| Shortcut | Reach |
|----------|-------|
| Click | Just this row. |
| ++ctrl++ + click | This row **and all its nested children**. |
| ++shift++ + click | **All rows of the same type**, like Blender's Outliner. |
| ++alt+shift++ + click | **Every row in the tree**, whatever its type. |

??? info "Delete and New, in detail"
    Switch the delete confirmation off in *Preferences > Interface > Confirmations*.

    Deleting a Scene's only View Layer deletes the Scene as well — see
    [Deleting a Scene's last View Layer](context_properties.md#deleting-a-scenes-last-view-layer).

    On Scene and Group rows, **New (smart)** either creates straight away or opens
    a menu. You pick which in *Preferences > Workflow > Pie & Misc > Add Context*.

---

## :material-camera: Cameras

| Shortcut | Action | Notes |
|----------|--------|-------|
| ++shift+alt+h++ | **Isolate Active Camera** | Shows this take's camera and puts the others away. Works even while **Isolate** is set to **Off**. |

*The same button sits at the foot of the Takes Tree row menu. It is greyed out
only while both **Show Assigned Camera** and **Hide Other Cameras** are off. See
[Show One Camera at a Time](../workflows/show_one_camera.md).*

---

## :material-checkbox-multiple-marked-outline: Multi-Select

*Turn it on with the **☐** icon in a list's stats row.*

| Shortcut | Action |
|----------|--------|
| ++shift++ + click the toggle | **Select All** visible items. Active type filters still apply. |
| ++alt++ + click the toggle | **Invert** the selection. |
| ++ctrl+i++ | **Invert** — the same, from the keyboard. |
| Click a stat icon | **Type Filter**: show only that type. Click again to clear. |

---

## :material-magnify-scan: Inspector

*With the Inspector focused.*

| Shortcut | Action |
|----------|--------|
| Double-click the name | **Rename** the action or slot. |
| ++del++ / ++x++ | **Delete** an action, slot or watchlist entry. Asks first. |
| ++ctrl+i++ | **Invert** the multi-selection. |
| ++shift+d++ | **Duplicate** the selected action. Always a full copy. |
| ++ctrl+t++ | **Retarget** the selected slot to another action. |

*The **{{ op('tks.delete_all_inspector_keys').bl_label }}** button in [Channel Tools](inspector_panel.md#channel-tools) widens with modifiers.*

| Shortcut | Scope |
|----------|-------|
| Click | Keys of the **selected target type** at the **current frame**. |
| ++alt++ + click | Keys of **all target types** at the current frame. |
| ++shift++ + click | Keys of the selected target type across the **whole timeline**. |
| ++shift+alt++ + click | **Everything** — all target types, whole timeline. |

---

## :material-swap-horizontal: Variant Tree

The Variant Tree takes the [Tree Edits](#tree-edits) keys, except **Group**, **Ungroup**, **Retarget** and **New (menu)**. **Delete** always keeps one State and one Part per Product.

*On the variant cascade icons in the **Takes tree**:*

| Shortcut | Action |
|----------|--------|
| Click | Open the variant popover. |
| ++alt++ + click | Clear the variant override at this tier. |
| ++alt+shift++ + click | Clear it here **and** on every tier beneath it. |

*On **State** and **Part** rows in the Variant Tree:*

| Shortcut | Action |
|----------|--------|
| Click | Open the row's popover. |
| ++alt++ + click | Clear this row's collection. |

---

## :material-arrow-decision: Cascade Icons

*Modifier-clicks on the cascade icons beside a tree row.*

| Shortcut | Action |
|----------|--------|
| Click | Open the quick list and pick a value. |
| ++shift++ + click | Open the full popover, with **+**, rename and inherited value. |
| ++alt++ + click | Clear the override at this tier, so it inherits again. |
| ++shift+alt++ + click | Clear this tier **and** every tier below it. |
| ++ctrl+shift+alt++ + click | Delete the datablock from the file. |

---

## :material-image-multiple: Render Queue

*Modifier-clicks on the render toggle beside a View Layer.*

| Shortcut | Action |
|----------|--------|
| Click | Turn this View Layer on or off in the queue. |
| ++alt++ + click | **{{ op('tks.show_rendered_image').bl_label }}** — open the image already rendered and saved for this View Layer, in the Render Result. Needs a finished render. |
| ++ctrl++ + click | **Render & save** it through the queue. |
| ++shift++ + click | Toggle the View Layers of its own group, or the scene's ungrouped View Layers when it has none. On a Scene or group icon it reaches only the rows of that level: the Scenes of its Scene Group, or the sibling groups. |
| Click **Viewport** or **Render** in the **Previews** popover | Preview the View Layers that are on. The popover is in the tree's row menu. |

---

## :material-progress-clock: Batch Render

| Shortcut | Action |
|----------|--------|
| {{ keys('tks.render_jobs_popover') }} | **Render Jobs** — the overview of every job the batch would render. |
| ++esc++ | Cancel the running batch render. |
| Pick a row under **All Layers** in the render menu | Render every View Layer of that scene, or of all scenes, also those that are off. |
| ++alt++ + click the **X** button under the **Render** button | Force-reset a stuck background render. |

---

## :material-database-eye: Datablock Pickers

*Action, Camera, World and Compositor pickers.*

| Shortcut | Action |
|----------|--------|
| Click | Open the picker. |
| ++alt++ + click | Clear the assigned datablock at this tier. |
| ++shift++ + click **Find Action** | Show Scene and World datablocks instead of Object ones. |
| ++alt++ + click **Find Action** | Turn **Follow Selection** on or off. |

---

## :material-palette-swatch: Preset Rows

*Preset selectors on cascade rows and in the Globals panel.*

| Shortcut | Action |
|----------|--------|
| Click the preset field | Search and assign a preset. |
| ++alt++ + click the preset icon | Clear the assignment at this tier. |
| ++alt++ + click **Accept** | Save the dirty preset **and** push it to every scene using it. |
| ++alt++ + click the clear **X** | Delete the preset file, after a confirmation. |

---

## :material-bug: Logging Topics

*Modifier-clicks in Preferences > Developer > Topics.*

| Shortcut | Action |
|----------|--------|
| Click | Toggle the parent topic. |
| ++shift++ + click | Enable every subtopic in this category. |
| ++alt++ + click | Invert the subtopic selection. |

---

## :material-rename-box: Rename Dialogs

*Blender's standard text entry.*

| Shortcut | Action |
|----------|--------|
| ++enter++ | Confirm the rename. |
| ++esc++ | Cancel. |
| ++tab++ | Jump to the next field. |

---

## :material-link-variant: Blender-Native Keys

*Blender's own keys that Takes reacts to, without binding them.*

| Shortcut | What it does |
|----------|--------------|
| ++i++ | Insert keyframe. Rest State mirrors the unkeyed value for you. |
| ++alt+i++ | Delete keyframe. The property snaps back to its Rest value. |
| ++n++ | Toggle the sidebar, where the **Takes** tab lives. |
| ++f3++ | Operator search. A few housekeeping tools live only there. |

??? info "Changing a shortcut"
    Every binding here is a normal Blender keymap entry. To change a key,
    open *Edit > Preferences > Keymap*, search for the operator id (e.g.
    `tks.global_rename`), and edit it like any other shortcut.
