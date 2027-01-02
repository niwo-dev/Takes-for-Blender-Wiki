---
icon: material/file-tree
description: "How Takes organizes Blender scenes, View Layers and shots into one tree — a scene manager built on Blender's own data."
---

# The Takes System

Takes for Blender is a scene manager for your whole project. It turns your Scenes and View Layers into one organized tree of shots.

Every level of that tree can carry its own camera, world, action, compositor and render setup.

This page is the map of the whole system. The deepest level — the review loop itself — has its own page: **[Takes — the Review Loop](vl_versions.md)**.

## :material-lightbulb-outline: Concept

In film, a *take* is one attempt at a shot, repeated until the director is happy.

The addon builds that idea into Blender. One View Layer holds many saved attempts, and each one remembers the feedback it answered.

This page uses one example: an ad for a bottle. The client wants to see the same shot twice, once with a slow turn and once with a fast turn. In Takes that is one View Layer with two takes, not two files.

## :material-file-tree: Organization

Six levels, from project-wide defaults down to a single take.

A deeper level always beats a wider one. That resolution is the [Cascade System](cascade.md).

All six levels live in the Takes Tree. The top one is the **Global** row.

{{ ui_view('context-auto-bottle-project', 600, marks=['Global', 'Bottle Ad', 'Studio', 'Details', 'Close-Up', 'Slow Turn']) }}

??? ui-notes "What the numbers mean"
    1. **Global** holds the defaults of the whole project.
    2. **Scene Group** is a folder for scenes.
    3. **Scene** is a Blender scene.
    4. **View Layer Group** is a folder for View Layers.
    5. **View Layer** is one shot, the unit that renders.
    6. **Take** is one saved attempt at a shot.

???+ info "The six levels, widest first"
    | Level | Purpose | In the bottle ad |
    |-------|---------|------------------|
    | {{ ui_mark(1) }} **Global** | Project-wide defaults | The camera and world of the whole project |
    | {{ ui_mark(2) }} **Scene Group** | A folder for scenes | *Bottle Ad* holds both scenes |
    | {{ ui_mark(3) }} **Scene** | A Blender scene | *Studio*, *Kitchen* |
    | {{ ui_mark(4) }} **View Layer Group** | A folder for View Layers | *Details* holds the two close shots |
    | {{ ui_mark(5) }} **View Layer** | One shot: the unit that renders | *Hero Shot*, *Close-Up*, *Label Detail* |
    | {{ ui_mark(6) }} **Take** | One saved attempt at a shot | *Slow Turn*, *Fast Turn* |

## :material-plus-circle: Building the Tree

### :material-plus-circle: Add a View Layer
The ad also needs a close shot of the bottle.

1. Click **+** beside the tree.
2. Choose **View Layer → New**.
3. Double-click the new name and type your own, e.g. *Close-Up*.

{{ ui_howto('bottle-layer') }}

The new View Layer starts without overrides. It takes its values from the levels above it.

### :material-folder-multiple: Group View Layers
Put the close shots into one group. Then you set their camera, world or rule once, on the group.

1. Select a View Layer in the tree, here *Close-Up*.
2. Click **+** → **View Layer Group**, or press ++ctrl+g++. The new group holds that layer.
3. Double-click the group's name and type your own, e.g. *Details*.

{{ ui_howto('bottle-group') }}

Move other View Layers into the group with **{{ op('tks.global_retarget').bl_label }}** (++ctrl+t++).

### :material-movie-open: Takes
The client asks for a faster turn. Keep the slow one and add a second take.

1. Select the View Layer, here *Hero Shot*, then click **+**.
2. Choose **Take → Empty Take**.
3. Double-click the new name and type your own, e.g. *Fast Turn*.

{{ ui_howto('bottle-take') }}

Each take stores its own camera, world, action and preset overrides, plus a feedback note.

The full loop — notes, **New Take from Here**, comparing rounds — is on [Takes — the Review Loop](vl_versions.md).

## :material-keyboard: Hotkeys

Put your mouse over the Takes Tree, then ++ctrl+n++ adds and ++f2++ renames.

Full list: [Keyboard Shortcuts](../interface/hotkeys.md)
