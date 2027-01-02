---
icon: material/magnify-scan
---

# Inspector Panel

**Location:** *3D Viewport > Sidebar (++n++) > Takes tab > Inspector*

The Inspector lists the objects the cascade manages, with their actions, slots and animated parts.

## :material-toggle-switch: Watchlist and Slotted Actions { #watchlist-vs-channels }

The Watchlist stays on top. In this picture, the **Animation** view is open under it.

{{ ui_view('inspector-animation', 600, marks=['Watchlist', 'tks_inspector_content', 'Active Object: Cube', 'Scene: Scene', 'World: World']) }}

??? ui-notes "What the numbers mean"
    1. **Watchlist** shows the managed objects.
    2. **The view buttons** pick **Channels**, **Animation** or **Actions & Slots**.
    3. **Active Object** shows the action and slot of the active object.
    4. **Scene** shows the action and slot of the scene.
    5. **World** shows the action and slot of the world.

??? info "What each view gives you"
    Most of this page covers the Watchlist. Pick a view with the three buttons under it.

    | View | What it shows |
    |------|---------------|
    | **Channels** (default) | A selected part's keyframable values, with a bookmark preset box and **Channel Tools** — see [Part Values](#channels-mode). The Swap List sits here too — see [Swap List](#swap-list). |
    | **Animation** | The Active Object, Scene and World sections, each with its action and slot rows. |
    | **Actions & Slots** | The Actions and Slots lists — see [Actions & Slots](#actions-slots). |

    Above all three, the Watchlist lists managed and pinned objects, each with its animated parts as child rows.

To see how long the last view layer switch took, turn on **{{ pref('show_switch_details_button').label }}** under *Preferences > Interface > [Columns](../preferences/ui.md#columns)*. That page shows with [Show Advanced](../preferences/index.md#show-advanced) on. Then click the hourglass beside the Watchlist.

## :material-pin: Managed vs. Pinned

A **managed** object takes its action from the cascade of the active View Layer.

A **pinned** object keeps its own action instead. To pin one, click the dot at the right end of its row. The dot changes to a **T**. Click the **T** to unpin.

??? warning "Unpinning replaces the action"
    Unpinning gives the object the action of the take at once, with no question.
    Ctrl+Z takes it back.

??? tip "Pinning many objects at once"
    - **Pin Selected** (the **+** button beside the Watchlist) pins every selected object on the **current** View Layer. Pinned
      objects are skipped by cascade action and slot assignment and by auto-rename, so
      you manage their actions by hand. Already-pinned objects are left alone.
    - **{{ op('tks.remove_from_watchlist').bl_label }}** does the reverse: it takes the
      selected objects off the watchlist, deletes their slots from the actions and unpins
      them. A confirmation guards it, toggleable under *Preferences > Interface > Confirmations*.
      ++shift++ + click the minus button for a panel with a reach picker (**This Take**,
      **All Takes**, **And Rest**; **And Rest** is the default) and the switches
      **Keep the Pose**, **Park the Keys** and **Forget the Mode Memory**, then one red
      **Remove** button.

## :material-eye-outline: Watchlist

The watchlist shows every object relevant to the current View Layer.

An object row folds open or closed. Open, it lists its animated parts with their key counts. Closed, it shows their icons. Click an icon on a folded row to manage that datablock.

The menus of the Actions and Slots lists are also greyed out until you select a row.

{{ ui_view('inspector-part', 600, marks=[('Cube', 'Watchlist'), 'tks.inspector_tree_fold', ('Object', '4 / 4'), 'TKS_MT_inspector_tree_row_menu']) }}

??? ui-notes "What the numbers mean"
    1. **The object name** selects that object in the viewport when you click it.
    2. **{{ op('tks.inspector_tree_fold').bl_label }}** is the arrow that folds a row. ++shift++ + click folds every row.
    3. **A part row** shows its values under the list when you click it.
    4. **The row menu** beside the list is greyed out until you select a row.

??? info "The columns"
    | Column | Description |
    |--------|-------------|
    | **Pin** | Toggle managed or pinned state. |
    | **Name** | Object name — click to select it in the viewport. |
    | **Part icons** | On a folded row, one compact icon per animated datablock (material, node tree, data, modifier, object). |
    | **Part rows** | Under an open row, one row per animated part. It shows the part's key count as *shown / all*, and a key diamond that lights while the first number is above zero. |
    | **Selected** checkbox | Shown left of the name while multi-select is on for objects. It marks the row for the bulk action. |

??? tip "Filters"
    Two header buttons narrow the list: **Pinned filter** shows only pinned objects,
    **Unpinned filter** only managed ones. A filter shows only while its count is
    above zero, or while it is on.

    The stats row above the Watchlist, Actions and Slots lists carries a filter button, **{{ op('tks.clear_watchlist_filters').bl_label }}**, that switches every filter of that list off.

### :material-arrow-collapse: Folded Rows { #compact-mode }

A folded object row shows its animated parts as small icons beside the name.

A **bright** icon has an action, a **dimmed** one has none. Click an icon to open its action and slot popover.

## :material-play-box-multiple: Actions & Slots

Pick **Actions & Slots** under the Watchlist. Double-click a name to rename it.

{{ ui_view('inspector-lists', 600, marks=['tks_inspector_content', ('CubeAction', 'Actions'), ('Cube', 'Slots (CubeAction)')]) }}

??? ui-notes "What the numbers mean"
    1. **The view buttons** under the Watchlist switch to **Actions & Slots**.
    2. **Actions** lists every Action in the file.
    3. **Slots** lists the slots inside the active action.

### :material-plus-box: Creating & Removing Actions

**New Action** makes an empty action and names it from your [Smart Naming](../features/smart_output.md) template. Started from an object's popover, it also assigns it.

**{{ op('tks.remove_action').bl_label }}** deletes the Action itself.

??? info "Every create and remove button"
    | Button | What it does |
    | -------- | -------------- |
    | **New Action** | Creates a fresh, empty Action with an automatic [Smart Naming](../features/smart_output.md) name — no dialog. It is fake-user protected, so it survives a save before it has any keyframes. Started from an object's popover, it is assigned to that object too. |
    | **New Action** *(datablock)* | The sub-datablock version. Click a sub-data icon (material, node tree, shape key) to open its popover, then create an Action assigned to *that* datablock instead of the object. Auto-named and protected the same way. |
    | **{{ op('tks.remove_action').bl_label }}** | Permanently deletes the selected Action, or every checkbox-selected Action in multi-select mode. It first clears the Action off every object, scene, world, material and node tree that used it, so nothing dangles. |
    | **{{ op('tks.assign_existing_action').bl_label }}** | When a row has no animation yet, its browse button (▾) opens a searchable popup of **existing** Actions and assigns your pick. Nothing new is created. |
    | **{{ op('tks.duplicate_action').bl_label }}** | Copies the selected Action. Sits as **Duplicate Selected** in the Actions list's add menu and in the object and datablock popovers — handy for branching a variant without touching the original. |

??? note "Removal is permanent"
    **{{ op('tks.remove_action').bl_label }}** deletes the datablock, not just its assignment. A confirmation
    dialog appears first; you can switch it off in *Preferences > Interface > Confirmations*.

### :material-magnify: Find Action & Slot

The magnifier in the watchlist's side column runs **{{ op('tks.find_action_slot').bl_label }}**. It jumps the Actions and Slots lists to the match for whatever the watchlist has selected.

??? info "When several datablocks qualify"
    A small menu lets you pick one. ++shift++ + click searches **Scene & World**
    datablocks instead of Object datablocks — see [Hotkeys](#hotkeys). Whatever
    you pick, the watchlist moves to the matching row as well.

### :material-cursor-default-click: Follow Selection

Turn **Follow Selection** on and you stop pressing the magnifier at all. Pick a
row in the watchlist, or an object in the viewport, and the Actions and Slots
lists jump there on their own.

++alt++-click the magnifier to switch it on or off. The button stays highlighted
while it is on, and its tooltip says so.

??? info "Scene, World, and staying out of the way"
    The **Scene** and **World** rows work like any other row. Picking one clears
    the viewport selection, because the scene itself is what you are looking at
    now. Their animation is found wherever it lives — a world animated on its
    nodes is picked up just the same.

    Following stands down while the add-on is applying a take or view-layer
    switch, so it never fights you for the lists.

    To keep it on for every session, tick **Follow Selection** in
    *Preferences ▸ Workflow ▸ Automations ▸ Inspector*.

## :material-playlist-edit: Slot Management

Every datablock binds to a **slot** inside its action.

The slot controls sit inline on each slot field and in the **Slots** list below.

??? info "Buttons on the slot field"
    Some appear only when their situation applies.

    | Button | What it does |
    | -------- | -------------- |
    | **{{ op('tks.add_slot').bl_label }}** | Creates a fresh slot in the row's Action for this datablock. |
    | **{{ op('tks.rename_slot').bl_label }}** | Appears when the slot's name does not match the [naming template](../features/smart_output.md) — the row turns red. Click to rename it to the expected name; ++alt++ + click renames **all** slots with that name across every Action in one sweep. |
    | **{{ op('tks.unassign_slot').bl_label }}** | Drops the slot binding but **keeps** the Action assigned. The datablock stays animated by the Action without targeting a slot. |
    | **{{ op('tks.reassign_slot').bl_label }}** | The undo for that — shown when the datablock has no slot bound and a matching slot still exists. It finds that slot and re-binds it. |

??? info "Buttons on the Slots list"
    | Control | What it does |
    | --------- | -------------- |
    | **Remove** (−) | Permanently deletes the selected slot, or every checkbox-selected slot in multi-select mode, from its Action. A confirmation appears first, toggleable in *Preferences > Interface > Confirmations*. |
    | **{{ op('tks.slot_users_popup').bl_label }}** | Lists every object that uses the selected slot. |
    | **{{ op('tks.retarget_slot').bl_label }}** | In the settings menu. Moves a slot **and its keyframes** to another Action. A dialog asks for the target Action. If a slot of that name is already there, it asks the same question as **Merge Actions**: **Combine both**, **Keep the one already there** or **Let the moved one win**. |
    | **{{ op('tks.copy_slot_keys').bl_label }}** | In the settings menu. Copies all keyframes from the selected slot to an internal clipboard. |
    | **{{ op('tks.paste_slot_keys').bl_label }}** | In the settings menu. Pastes those keyframes into the selected slot, **replacing** whatever it held. With Copy, this moves animation between slots without touching the Actions. |

??? info "Assigning a slot by hand"
    Click the **▾** button at the start of a slot row to run **Select Slot**. It opens
    a searchable popup of every slot in the target's current Action, filtered to slots
    that match the datablock's type, and assigns the one you pick. With no Action — or
    no compatible slot — the popup says so and assigns nothing.

??? tip "Fixing many mismatched names at once"
    When several slots drift out of naming-template sync, the
    [Navigation Panel](navigation_panel.md#warnings) raises a slot-mismatch warning.
    Its panel offers **{{ op('tks.rename_slot_mismatches').bl_label }}**, the bulk
    version of the per-row rename button.

### :material-content-duplicate: When you duplicate an object

Blender copies an object's action when you duplicate it, which breaks the one-action-per-take model.

The **On Duplicate** preference (*Preferences > Workflow > Automations > Actions*) decides what happens.

??? info "The three modes"
    | Mode | What happens |
    |------|--------------|
    | **Strip Animation** (default) | The duplicate loses the copied animation and starts clean under cascade management. |
    | **Independent Slot** | The duplicate keeps its keys but gets its **own slot**, so it no longer shares animation with the original. |
    | **Off (Blender Default)** | Takes stays out of it. Blender's native duplicate behaviour applies unchanged. |

    **{{ op('tks.split_duplicate_slot').bl_label }}** is the manual escape hatch: it gives
    one object the *Independent Slot* treatment on demand. It has no button — run it from
    the operator search (++f3++).

## :material-swap-horizontal: Swap List { #swap-list }

The Swap List swaps single material slots, with no variant setup. It lives in the Watchlist, as a **Material Swap** part under the object's row.

One row is one material slot on one object, and the material to show there instead. Each take keeps its own rows, so every take can wear its own look.

1. Highlight the object's row in the Watchlist.
2. Open the row menu and pick **Add Material Swap**. A **Material Swap** part appears under the object.
3. Select that part. Every material slot of the object shows as a row under the list.
4. On a row, pick the material to swap to. The left side shows what the slot holds without the swap.

Clear the swap and the slot goes back to the mesh, so a variant owns it again.

??? info "The buttons"
    | Button | What it does |
    |---|---|
    | **Add Material Swap** | In the row menu of an object row that has no swap yet: adds the object to the list. |
    | **{{ op('tks.msw_remove_object').bl_label }}** | In the row menu of the **Material Swap** row: removes the object and all its rows. Every swapped slot goes back to its original material first. |
    | **{{ op('tks.msw_remove_slot').bl_label }}** | Removes the material slot from the object. When more than one take swaps it, they are named first. |

### :material-help-rhombus: Settle Lost Swap & Settle Lost Slot { #settle-lost-swap }

A removed material slot leaves its swaps lost. Answer **Move To Slot** (one Take) or **Move All To Slot** (every Take) to open a dialog. **{{ op('tks.msw_settle_orphan').bl_label }}** moves one Take's swap. **{{ op('tks.msw_settle_slot').bl_label }}** moves the swap for every Take that used the slot.

Each dialog shows the material, or the Take count, and one field, **Slot**. Enter the number of the slot that takes the swap. The other two answers, putting the slot back and letting the swap go, need no dialog. See [the fold below](#swap-list-removed-elsewhere).

<a id="swap-list-removed-elsewhere"></a>

??? info "When a slot was removed elsewhere"
    Remove a slot from Blender's own material list and the swap on it is not
    thrown away. The warnings panel lists it and offers three answers: put the
    slot back, move the swap to another slot, or let it go.

    **{{ op('tks.msw_restore_all').bl_label }}** puts every removed slot back, each with its
    material and its swap. **Drop All Swaps** lets every such swap go.

## :material-call-merge: Reconciling with the Cascade

A managed object whose action differs from the cascade's is **mismatched**. **Merge All into Cascade** fixes every mismatched object at once:

1. Select an object row in the Watchlist.
2. Open the menu beside the Watchlist and pick **Watchlist Settings**.
3. Click **{{ op('tks.bulk_merge_into_cascade').bl_label }}**.

??? info "What the merge does"
    The button is greyed out while no object is mismatched.

    It merges each mismatched object's keyframes into the current View Layer's
    [Cascade Action](../features/cascade.md), writing every object into its matching
    slot. Pinned objects are untouched, and merged objects return to cascade-managed
    state.

??? note "Unpinning does not merge"
    Unpinning does **not** carry an object's keys over. The take's action replaces
    its own, see [Managed vs. Pinned](#managed-vs-pinned).

    **Merge All into Cascade** does not touch pinned objects. To keep a pinned
    object's keys, merge its old Action into the cascade Action first:

    1. Click the old Action in the **Actions** list.
    2. Open the row menu and pick **Merge Actions...**.
    3. Pick **An existing action** and choose the cascade Action.

## :material-broom: Clean Empty

Sessions leave behind slots and actions that hold no animation. Three buttons prune them. Find them in the row menus of the Actions and Slots lists.

??? info "The three cleanup buttons"
    Each shows a preview of what it will remove first, toggleable in
    *Preferences > Interface > Confirmations*.

    | Button | Scope |
    | -------- | ------- |
    | **Clean Empty Slots** | Removes empty, unbound slots in the current filtered view. Slots still assigned to a datablock are kept. |
    | **Clean Empty Actions** | Removes Actions that have no slots left. Fake-user-protected and cascade-bound Actions are skipped. |
    | **Clean Empty Slots + Actions** | The combined sweep: empty slots first, then any Action left with no slots. The one-click tidy-up. |

??? note "Bound data is always safe"
    No cleanup button touches a slot that is still assigned to a datablock, or an Action
    that is fake-user protected or used by a cascade. Only orphaned data goes.

## :material-link-variant-off: Linked Files

An object linked from another file is read-only. Takes cannot animate it until it has a **library override**, which is a local, editable stand-in for the linked object.

When watched objects come from another file, the **Objects** warning icon appears in the [Navigation Panel](navigation_panel.md#warnings). Open its **Linked Objects** warning to get the **Linked Files** card. The card makes the overrides for you; see [Overrides](#overrides).

??? info "What the card shows"
    The card lists one row per library file. Under each name it counts how many objects
    are waiting for an override and how many already have one. A missing file shows in red
    with **Relocate**.

    Each row has three buttons:

    | Button | What it does |
    |--------|--------------|
    | **{{ op('tks.show_linked_file').bl_label }}** (eye) | Opens the watchlist with only that file's waiting objects. |
    | **{{ op('tks.reload_linked_file').bl_label }}** | Loads that file again from disk, to get its latest changes. |
    | **Library Override** (menu) | Makes the overrides for that file's waiting objects. Greyed out when none are waiting. |

    The **Library Override** menu in the card title overrides every waiting object of every file at once. **{{ op('tks.copy_linked_names').bl_label }}**, beside it,
    copies the names of the waiting objects, one per line.

??? info "The chain-link filter"
    While some watched object waits for an override, the stats row above the watchlist
    shows a chain-link filter with their count. Click it to list only those objects.
    It switches the pinned and unpinned filters off, and the other way round.

### :material-layers-plus: Overrides { #overrides }

Open the **Library Override** menu and pick what becomes editable. The choices are the ones in Blender's own *Library Override > Make* menu.

| Choice | What becomes editable |
|--------|-----------------------|
| **Selected** | The object itself. The rest of its hierarchy comes along, but stays locked. |
| **Content** | The objects under it. The object itself stays locked. |
| **Selected & Content** | The object and the objects under it. |

Each override takes the place of its linked object in your collections, and the linked copy leaves the scene. The whole job is one undo step.

??? info "Where else the menu lives"
    - **Watchlist row menu.** The menu beside the watchlist offers **Library Override** for the highlighted row, or the ticked rows in multi-select, and **Library Override All** for every linked object in the watchlist. It shows only while some watched object waits.
    - **{{ op('tks.show_linked_in_outliner').bl_label }}.** In the same menu, when the highlighted object waits: selects it and shows it in every Outliner.

??? note "Locked overrides still wait"
    Blender refuses to edit a locked override. So an object that is only locked still counts as waiting, until you make it editable with one of the choices above.

??? warning "When an override fails"
    A warning says how many objects could not be overridden. The Info editor lists their names.

## :material-rhombus-outline: Part Values { #channels-mode }

Select a part row in the Watchlist (see [Watchlist and Slotted Actions](#watchlist-vs-channels)) and the Inspector becomes a keyframing surface. It lists every animatable **property** of that part.

In the [navigation pie](../features/pie_menus.md#navigation-pie-slot-actions), the **Watchlist** and **Channels** slots open the **Channels** view and **Animation** opens the **Animation** view.

### :material-format-list-text: What the view is made of

Top to bottom: the bookmark preset box, one tool row, then the property groups. The tool row holds the search field, the part filter and the **{{ op('tks.channels_tools').bl_label }}** button (the wrench and screwdriver icon).

??? info "Each band in detail"
    | Element | What it does |
    |---------|--------------|
    | **Bookmark preset box** | Picks and saves sets of bookmarks. |
    | **Search field** | Narrows the property list. A red button clears it. |
    | **Part filter** | A drop-down with one entry per animated part of the object, each with its key count. **All** shows every part. |
    | **{{ op('tks.channels_tools').bl_label }}** | Opens the tools below. The button stays pressed while **Only Keyed on This Frame** is ticked. |
    | **Property groups** | Collapsible sub-panels — Transform, Delta Transform, Visibility, Viewport Display, Light Settings, Lens & Sensor, Modifiers, General Properties — each row showing its live value. |

    A property row that carries no label of its own shows Blender's name for that property.

    Rows of the object, its data, modifiers, shape keys, particles and material can also end in a small info button. It is off at first. Hover it to see which step (File, Rest value, Value Lock, Camera Visibility, Keys and so on) holds the value. Show the button with **Source Button** under [Interface → Columns](../preferences/ui.md#columns).

    Every property row ends in Blender's native **keyframe decorator** (the diamond), so
    keying works exactly as in the Properties editor. Values driven by a driver or the
    NLA are shown disabled with a badge, so you never fight an animation source unaware.

### :material-tools: Channel Tools { #channel-tools }

Press the wrench and screwdriver button in the tool row. A pop-over opens and stays open while you work in it.

{{ ui_view('channel-tools-pop-channels-tools', marks=['1', 'Only Keyed on This Frame', 'Show Bookmarks Without Keys', 'Add Material Swap', 'Delete Keys']) }}

??? ui-notes "What the numbers mean"
    1. **Frame** steps the current frame, with previous and next keyframe arrows.
    2. **Only Keyed on This Frame** shows only channels keyed on your frame.
    3. **Show Bookmarks Without Keys** keeps bookmarked properties listed while they have no keys.
    4. **Add Material Swap** starts a material swap for the selected object.
    5. **{{ op('tks.delete_all_inspector_keys').bl_label }}** deletes keys. Modifier keys widen its reach.

??? info "What the pop-over holds"
    | Control | What it does |
    |---------|--------------|
    | **Frame** | The current frame, with Blender's previous and next keyframe arrows beside it. |
    | **Only Keyed on This Frame** | Ticked, only the channels keyed on the frame you are on show. |
    | **Show Bookmarks Without Keys** | Keeps bookmarked properties in the list while they have no keys. On at first. |
    | **Add Material Swap** | Starts a material swap for the selected object. It shows only where a swap can be added. |
    | **{{ op('tks.delete_all_inspector_keys').bl_label }}** | Deletes keys, see below. |

### :material-delete-sweep: Deleting keys in bulk

**{{ op('tks.delete_all_inspector_keys').bl_label }}** is in **{{ op('tks.channels_tools').bl_label }}**. Modifier keys widen its reach.

??? info "The modifier matrix"
    | Click | Scope |
    |-------|-------|
    | Click | Keys of the **selected part** at the **current frame**. On an object row: every part of that object. |
    | ++alt++ + click | Keys of **every animated object** in the scene, plus Scene and World, at the current frame. |
    | ++shift++ + click | Keys of the selected part or object across the **whole timeline**. |
    | ++shift+alt++ + click | **Everything** — the ++alt++ reach, across the whole timeline. |

    A confirmation dialog guards it. *Preferences > Interface > Confirmations* can switch it off only for one part at the current frame.

### :material-bookmark-multiple: Bookmarks shelf

The bookmark preset box sits at the top of the values. **Show Bookmarks Without Keys**, in **{{ op('tks.channels_tools').bl_label }}**, keeps your bookmarks listed before they have keys.

Bookmarked target types stay switchable even with no keyframes, so your favourites never drop out of the list.

## :material-keyboard: Hotkeys

++del++ deletes in the Actions and Slots lists. Double-click a name to rename it. ++shift++-click **Find Action** to search Scene & World datablocks, and ++alt++-click it to turn **Follow Selection** on or off.

Full list: [Keyboard Shortcuts](hotkeys.md)

## :material-format-list-checks: Every Inspector Switch

Every switch that changes what the Inspector shows.

??? info "Every Inspector switch"
    The checkboxes sit under **Show Columns:** in the row menu of each list. For the Watchlist, pick **Watchlist Settings** there first.

    | Setting | What it does |
    | --- | --- |
    | **Pin** (Watchlist) | Show the dot, **T** or **A** at the right end of each object row |
    | **Slot Count** (Actions list) | Show how many slots each Action has |
    | **Key Count** (Actions list) | Show how many keyframes each Action has |
    | **Fake User** (Actions list) | Show the user count, which you click to set fake user |
    | **Key Count** (Slots list) | Show how many keyframes each slot has |
    | **Action** (Slots list) | Show each slot's Action. Offered only while no Actions list is open |
    | **Action Name** (Slots list) | Show the Action's name beside its icon. Offered only while **Action** is on |
