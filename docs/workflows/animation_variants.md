---
icon: material/animation-play
description: "Step by step: several animation variations in one .blend file, each with its own camera. A Blender 5.0 animation workflow."
---

# Workflow: Animation Variants

Animation variations in one file: when every animation needs its own View Layer and camera. This workflow uses Blender 5.0's action slots. For example: a product that spins, tilts and explodes.

## :material-cog-outline: Setup

### 1. Create View Layers
Create one View Layer per animation state:

1. Open the Takes Tree.
2. For each animation, click **+** → **View Layer → New**.
3. Name them descriptively: "Spin", "Tilt", "Explode".

{{ ui_howto('first-batch-layer') }}

### 2. Group Them
1. Select the first View Layer.
2. Click **+** → **View Layer Group**, or press ++ctrl+g++.
3. Click the **New Group** row.
4. Press ++f2++ and type "Animations".
5. Move the other View Layers into this group with **{{ op('tks.global_retarget').bl_label }}** (++ctrl+t++).

{{ ui_howto('layers-group') }}

### 3. Assign Cameras
Each animation usually needs its own angle:

1. Click the camera icon on a View Layer row.
2. Pick the camera for that animation.
3. Repeat for the other View Layers.

{{ ui_howto('layers-camera') }}

## :material-animation: Animating

### 4. Animate Per View Layer
1. Click the marker at the left of the "Spin" row to switch to it.
2. Animate your objects. The cascade gives this View Layer its own action, and your keyframes go into it.
3. Click the marker of the "Tilt" row. The objects snap back to their Rest State.
4. Animate a different motion here.

??? tip "Rest State"
    Rest State returns objects to their default pose when you switch away from
    an animated View Layer. It happens on its own — nothing to set up.

### 5. Render All Animations
1. Click the render button beside the tree.
2. Under **All Layers**, click **This Scene**.

Every View Layer of the scene renders. You do not need to select anything first.

{{ ui_howto('layers-render') }}

Smart Output names each file after its View Layer.

To leave one animation out, switch off the photo camera icon in its row. Then click **This Scene** under **Selected Layers** instead.

## :material-check-circle: Result

Each View Layer has:

- Its own camera angle
- Its own animation action
- Its own output file name
- All managed from one unified tree
