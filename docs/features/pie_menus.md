---
icon: material/dots-circle
---

# Pie Menus

A pie menu opens under your cursor. You flick in a direction instead of hunting for a button.

Takes gives you six, each with eight slots you fill yourself.

Only the **Navigation Pie** is on out of the box. Switch the others on in *Preferences ▸ Workflow ▸ Pie & Misc*.

??? info "What all six pies share"
    - Eight compass directions per pie: N, NE, E, SE, S, SW, W, NW.
    - Assigning an action that already lives in another slot blanks that other slot. Every direction stays unique.
    - All six are configured in the same place: *Workflow > Pie & Misc*.

    Five of them hold **actions**. The sixth, the [Tree Icon Pie](#tree-icon-pie),
    holds **cascade properties** instead.

## :material-compass: Navigation Pie

Switch between the addon's side-panel views without taking your hand off the mouse.

Press ++ctrl+shift+c++ in the 3D Viewport. This pie is on by default.

Flick in a direction to show or hide that view.

{{ ui_view('pie-navigation-one-take', marks=['Tree View', 'Watchlist', 'Rules', 'Animation']) }}

??? ui-notes "What the numbers mean"
    1. **Tree View**: flick left. It toggles the Takes Tree panel.
    2. **Watchlist**: flick right. It toggles the Inspector's Watchlist page.
    3. **Rules**: flick up. It toggles the Rules mode in Globals.
    4. **Animation**: flick down. It toggles the Inspector's Animation view.

??? info "Default layout"
    Each cell shows the direction and the action assigned to it. The cursor icon
    in the centre is where the pie opens.

    |   |   |   |
    |:-:|:-:|:-:|
    | **NW**<br>Variants     | **N**<br>Rules        | **NE**<br>Tags      |
    | **W**<br>Tree View     | :material-cursor-default-click:{ .lg .middle } | **E**<br>Watchlist  |
    | **SW**<br>Batch Render | **S**<br>Animation    | **SE**<br>Channels  |

### :material-format-list-bulleted: Navigation Pie — Slot Actions

Every slot can hold any one of nine actions.

??? info "The nine actions"
    | Action | What it toggles |
    |--------|-----------------|
    | **Tree View** | Context panel (Takes Tree). |
    | **Watchlist** | Inspector, Watchlist page. |
    | **Animation** | Inspector, Animation view. |
    | **Rules** | Globals → Rules mode. |
    | **Variants** | Globals → Variants (Variant Switch). |
    | **Tags** | Globals → Tags mode. |
    | **Batch Render** | Batch Render panel. |
    | **Channels** | Inspector, Watchlist page again: the Channels view is part of the Watchlist now. |
    | **None** | Empty slot. |

## :material-image-multiple: F12 Render Pie

Pick **what** to render — this layer, this scene, every scene, only the failed ones — and the pie starts that batch.

{{ ui_view('pie-render-scope-one-take', marks=['Active Layer Only', 'Selected Layers · This Scene', 'Selected Layers · All Scenes', 'Retry Failed']) }}

??? ui-notes "What the numbers mean"
    1. **Active Layer Only** renders just the active View Layer.
    2. **Selected Layers · This Scene** renders this scene's View Layers whose render icon is on.
    3. **Selected Layers · All Scenes** renders every scene's View Layers whose render icon is on.
    4. **Retry Failed** renders again only the View Layers that failed or were cancelled.

It takes over ++f12++, so it ships off. Switch on **Enable F12 Render Pie** in *Workflow > Pie & Misc*.

The same scopes also sit in the render menu behind the queue sidebar's render button — see [Batch Render](batch_render.md#the-render-menu).

??? info "Default layout"
    Every slot is reassignable.

    |   |   |   |
    |:-:|:-:|:-:|
    | **NW**<br>All Layers · This Scene | **N**<br>Resume — Skip Done           | **NE**<br>Retry Failed            |
    | **W**<br>Active Layer Only      | :material-cursor-default-click:{ .lg .middle } | **E**<br>Selected Layers · This Scene |
    | **SW**<br>All Layers · All Scenes | **S**<br>Selected Layers · All Scenes | **SE**<br>Render Jobs     |

### :material-format-list-bulleted: F12 Pie — Slot Actions

Ten actions, grouped in the dropdowns as **Selected Layers**, **All Layers** and **Other**.

??? info "What each action renders"
    **Selected Layers** means View Layers whose render icon is on. **All Layers**
    ignores the render icon. Inside the pie each scope action carries its group in
    the label, for example *Selected Layers · This Scene*.

    | Action | What it renders |
    |--------|-----------------|
    | **Selected Layers · This Scene** | Every render-icon-enabled View Layer in the current scene only. |
    | **Selected Layers · All Scenes** | Every render-icon-enabled View Layer across every scene. |
    | **All Layers · This Scene** | Every View Layer in the current scene, regardless of render-icon state. |
    | **All Layers · All Scenes** | Every View Layer in every scene, regardless of render-icon state. |
    | **Active Layer Only** | Just the active View Layer. |
    | **Resume — Skip Done** | Resume a batch — skips View Layers already marked done. |
    | **Retry Failed** | Re-render only the View Layers whose previous attempt failed or cancelled. |
    | **Native F12** | Fall back to Blender's built-in render. |
    | **Open Render Settings** | Switch the active Properties editor to the Output context. |
    | **Render Jobs** | Open the Render Jobs overview popover. |
    | **None** | Empty slot. |

    The render menu follows its **Render Mode** choice. With **In Background —
    keep working**, it renders through **Background Batch Render**, the fast
    background renderer. **Active Layer Only** always renders inside Blender.
    The F12 pie always renders in the foreground.
    The menu's *Other* category also offers
    **Calibrate Render Times** to seed the queue's time estimates.

??? tip "Search Scenes — find one scene in a crowded file"
    The per-scene scope submenus list every scene as its own row, which gets
    unwieldy fast. So each submenu opens with a **Search Scenes** entry (shown as
    *Search scenes…*) at the top.

    Pick it to get Blender's type-to-filter popup. Find the scene by name and it
    renders immediately — no scrolling.

    It respects the popover's current **Foreground / Background** choice. It also
    mirrors the submenu it came from: the plain variant renders that scene's
    render-toggle-enabled View Layers, the *force* variant renders every View Layer
    in the scene.

## :material-toggle-switch: Mode Pie {: #mode-pie }

++shift+alt+q++ brings the Navigation Panel's mode toggles to your cursor. They are Rest State, Still Mode, Value Lock, Autokey, Timeline, Variant Live, Diff State and the Cameras lock.

A mode you cannot switch right now leaves its slot empty.

{{ ui_view('pie-modes-one-take', marks=['Still Mode', 'Value Lock', 'Autokey', 'Diff State', 'Frame Sync', 'Animation']) }}

??? ui-notes "What the numbers mean"
    1. **Still Mode** pins every take to its still frame.
    2. **Value Lock** makes unkeyed values snap back if you nudge them.
    3. **Autokey** inserts keyframes automatically, across all scenes.
    4. **Diff State** turns the Diff State overlay on or off.
    5. **Frame Sync** is the pie's Timeline slot. It keeps every take on one frame.
    6. **Animation** sits beside Still Mode and makes every take animate.

It ships off. Switch on **Enable Mode Pie** in *Workflow > Pie & Misc* to reveal its eight dropdowns.

??? info "Slot actions and the default layout"
    | Action | What it toggles |
    |--------|-----------------|
    | **None** | Empty slot. |
    | **Rest State** | [Rest State](rest_state.md) mode. |
    | **Still Mode** | Pin every take to its still frame. |
    | **Animation** | Make every take animate. |
    | **Value Lock** | The [Value Lock](value_lock.md). |
    | **Autokey** | Automatic keyframe insertion across all scenes. |
    | **Frame Sync** | Keep every take on the same frame. |
    | **Scene Follow** | Let the window follow you between a sequencer and a viewport. |
    | **Viewport Preview** | Play the shot under the playhead in a 3D viewport. |
    | **Lock Cameras** | Lock every camera padlock, over every level. |
    | **Unlock Cameras** | Unlock every camera padlock, over every level. |
    | **Variant Live** | [Live apply](variant_switch.md) for the edited variant state. |
    | **Diff State** | Turn the [Diff State](diff_state.md) overlay on or off. |
    | **Drift State** | Show only the Drift State mark. |
    | **Take State** | Show only the Take State mark. |
    | **Diff State: All** | Show both Diff State marks. |

    Still's two kinds, the Timeline's three modes and Diff State's three
    choices each get their own slice instead of one cycling button. In a pie
    every destination should be a direction, not a number of presses. There
    is no Off slice: click the slice of the kind that is on, and it goes off.

    While a cache lock holds the panels shut, the pie leaves its mode slots
    empty, as the navigation header does. The four Diff State slots stay. A mode
    you hide from the header's mode row stays in the pie.

    **Defaults:** North *Frame Sync*, North-East *Value Lock*, East *Variant
    Live*, South-East *Animation*, South *Still Mode*, South-West *Diff State*,
    West *Autokey*, North-West *Rest State*.

??? note "Why ++shift+alt+q++"
    Not a `Ctrl+Alt` chord: on German layouts `AltGr` sends Ctrl+Alt, so such a
    binding fires while you type. Plain `Alt+Q` is Blender's own Quick Favourites.
    ++shift+alt+q++ is free in the factory keymap.

## :material-file-tree: Tree Icon Pie {: #tree-icon-pie }

++ctrl+shift+f++ opens a cascade property of one tree row, without hunting for its icon.

Each direction stands for one property of the row.

{{ ui_view('pie-tree-icons-one-take', marks=['Variant', 'World', 'Action', 'Camera']) }}

??? ui-notes "What the numbers mean"
    1. **Variant**: flick up to open the row's variant editor.
    2. **World**: flick right to open the row's world editor.
    3. **Action**: flick down to open the row's action editor.
    4. **Camera**: flick left to open the row's camera editor.

Every slice opens that property's full editor — rules and presets included. It ships off. Switch on **Enable Tree Icon Pie** in *Workflow > Pie & Misc*.

??? info "What the slices hold, and which row they act on"
    The slots take **cascade properties**, not actions: *Tag*, *Variant*,
    *Action*, *Compositor*, *World*, *Camera*, *Output Rule*, *Still Mode* and
    *Prompts*. A slice for a property the row cannot hold stays empty.

    **Defaults:** North *Variant*, North-East *Output Rule*, East *World*,
    South-East *Still Mode*, South *Action*, South-West *Tag*, West *Camera*,
    North-West *Compositor*.

    **Acts On** decides which row. *Active View Layer* — the layer Blender is
    showing — is the default, so the pie works with the sidebar closed.
    *Tree Selection* uses the highlighted row instead, which reaches all six
    tiers.

??? note "Why Render has no slice"
    Every slice here *opens* an editor. The render toggle does not open
    anything — it flips. The tree row already offers it inline.

## :material-key: Keyframe & Clear Pies

These two replace ++i++ and ++alt+i++ in the editors you choose. They put the [Rest State](rest_state.md) actions on the keying gesture you already use.

Both ship off. Switch on **Enable Keyframe Pie** and **Enable Clear Pie** in *Workflow > Pie & Misc*.

### :material-format-list-bulleted: Keyframe Pie (I) — Slot Actions

The picture shows the default layout. The four corner slots ship empty.

{{ ui_view('pie-keyframe-one-take', marks=['Set as Rest Default', 'Insert Keyframe (Native)', 'Snap Active to Rest', 'Snap All to Rest']) }}

??? ui-notes "What the numbers mean"
    1. **Set as Rest Default** (N) puts the current value into Rest State at frame 0.
    2. **Insert Keyframe (Native)** (E) is Blender's own keyframe insert for the editor.
    3. **Snap Active to Rest** (S) snaps the active object's moved values back, without keyframes.
    4. **Snap All to Rest** (W) snaps every drifted property in the scene back to rest.

??? info "Every action you can assign"
    | Action | What it does |
    |--------|--------------|
    | **Set as Rest Default** | Insert the current value into the Rest State action at frame 0. |
    | **Snap Active to Rest** | Snap what the active object has moved off its rest value or its own keys back — no keyframe inserted. |
    | **Snap All to Rest** | Snap every drifted property in the scene to its rest value. |
    | **Insert Keyframe (Native)** | Blender's native keyframe insert for the current editor. |
    | **Open Still** / **Open Animation** | Open the matching sub-pie (offered only while that sub-pie is enabled). |
    | **None** | Empty slot. |

### :material-format-list-bulleted: Clear Pie (Alt+I) — Slot Actions

The picture shows the default layout.

{{ ui_view('pie-keyframe-clear-one-take', marks=['Clear Current Keyframe', 'Unset Rest Key (Channel)', 'Unset Entire Rest Slot', 'Clear All Keyframes (Object)', 'Clear All Rest Keys (View Layer)']) }}

??? ui-notes "What the numbers mean"
    1. **Clear Current Keyframe** (N) removes the keyframe under the cursor.
    2. **Unset Rest Key (Channel)** (E) removes the active property's channel from Rest State.
    3. **Unset Entire Rest Slot** (S) removes the active object's slot from Rest State.
    4. **Clear All Keyframes (Object)** (W) clears all keyframes on the active object.
    5. **Clear All Rest Keys (View Layer)** (NW) clears rest keys of the View Layer's objects.

??? info "Every action you can assign"
    | Action | What it does |
    |--------|--------------|
    | **Clear Current Keyframe** | Remove the keyframe under the cursor. |
    | **Unset Rest Key (Channel)** | Remove the active property's channel from the Rest State action. |
    | **Unset Entire Rest Slot** | Remove the active object's slot from the Rest State action. |
    | **Clear All Keyframes (Object)** | Clear all keyframes on the active object. |
    | **Clear All Rest Keys (View Layer)** | Clear all rest keys for objects in the current View Layer. |
    | **Open Still** / **Open Animation** | Open the matching Clear sub-pie (offered only while that sub-pie is enabled). |
    | **None** | Empty slot. |

??? info "Slots that adapt to what you hover"
    A slot never fires an action that would silently do the wrong thing.

    **Hover-dependent actions** — Set as Rest Default, Snap Active to Rest, the
    native insert and clear, Unset Rest Key — need a keyframable value under the
    cursor. Outside the 3D Viewport they vanish from the pie when nothing is
    hovered. The slot renders as a gap rather than shifting its neighbours, so the
    remaining directions keep their positions.

    **Snap Active to Rest** greys out when a Rest State action exists but the
    active object has no slot in it. There is nothing to snap back to.

??? info "Still and Animation sub-pies"
    Each main pie can grow two optional sub-pies: **Still** for rest-state actions
    and **Animation** for keyframe actions.

    Tick the *Still* or *Animation* checkbox inside the pie's configurator section.
    That reveals the sub-pie's own eight-slot grid, and adds an *Open Still* /
    *Open Animation* entry to the main pie's slot actions so you can flick into the
    sub-pie mid-gesture.

    Sub-pie slots offer scope variants of the core actions — active object,
    selected objects, or all. For example *Rest Default · Sel*, *Clear · All*,
    *Delete Slot · Sel*.

??? info "Which editors the pies take over"
    Once either pie is enabled, an **Editor Scope** section appears in
    *Workflow > Pie & Misc*. Both pies share the same list. Editors left off keep
    their native ++i++ / ++alt+i++ behaviour.

    On by default: 3D Viewport, Shader Editor, Image Editor, Movie Clip Editor,
    Video Sequencer, Outliner. Off by default: Properties, Graph Editor, Dope Sheet,
    NLA Editor.

    In hover-driven editors like the Shader Editor the pie only opens when the
    cursor sits over a keyframable node value.

## :material-pencil: Reassigning Slots

Open *Edit > Preferences > Add-ons > Takes for Blender > Workflow > Pie & Misc*. Each pie gets its own section with eight dropdowns in a compass grid.

Pick a new action for any direction. **Reset to default** at the foot of each grid restores that pie's stock layout.

## :material-keyboard-settings: Changing the Keybinding

Click the chord in the centre of a pie's grid, then press the combination you want. The reset arrow beside it restores the built-in default.

**Workflow > Hotkeys > Pie Shortcuts** lists the keys of the Navigation, F12, Keyframe and Clear pies. You can also disable them there. Change the Mode Pie and Tree Icon Pie keys in their grid under **Pie & Misc**, with [Show Advanced](../preferences/index.md#show-advanced) on.

??? warning "What survives an addon update"
    Keyframe and Clear pie rebinds are stored in the addon preferences and survive
    restarts and updates. Navigation and F12 rebinds currently live only in the
    keymap, so an addon reload or update can reset them.

    Switching the F12 pie off deactivates its key, so native F12 takes over again.
    A key you changed is kept.

??? info "Advanced: Blender's own keymap editor"
    The pies are also normal entries in Blender's keymap editor
    (*Edit > Preferences > Keymap*): search for `wm.call_menu_pie` and look for the
    menu names `TKS_MT_PIE_Navigation` (navigation) or `TKS_MT_PIE_RenderScope`
    (F12 render). The Keyframe and Clear pies bind through the wrapper operator
    `tks.invoke_keyframe_pie` instead — the plain-++i++ and ++alt+i++ entries
    belong to the Keyframe and Clear pie respectively.
