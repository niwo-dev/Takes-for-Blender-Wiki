---
icon: material/movie-open-plus
---

# Your First Take

In this lesson you build one shot with two takes and flip between two camera angles. It takes about 10 minutes.

New to the panel? Skim [The Six Levels](first_steps.md) first.

## 1. Open a fresh file

In Blender, choose **File → New → General**. You get the default cube, camera and light.

![fresh default scene with the cube](../assets/shots/getting-started_first-take_default-scene.png)

## 2. Open the Takes tab

Press ++n++ in the 3D Viewport and click the **Takes** tab. The sidebar starts on **Inspector**. Open that menu at the top right and pick **Context**.

The tree shows your scene{{ ui_mark(1) }} and its View Layer{{ ui_mark(2) }}. The **+** button{{ ui_mark(3) }} adds new things. The camera icon{{ ui_mark(4) }} gives that row a camera.

{{ ui_view('context-auto-fresh-tree', 600, marks=['Scene', 'ViewLayer', 'TKS_MT_FullAddMenu', ('tks.vl_camera_popover', 'ViewLayer')]) }}

## 3. Add your first take

Click the **ViewLayer** row, then the **+** button beside the tree. Choose **{{ menu('TKS_MT_AddTakeSubmenu').bl_label }} → Empty Take**. **Take_001** appears under the layer, already live.

{{ ui_howto('first-take-add') }}

## 4. Give it the default camera

Click the camera icon on the **Take_001** row and pick **Camera** from the menu. The icon turns bright: the take now has its own camera.

{{ ui_howto('first-take-camera') }}

## 5. Add a second take

Click **+** again, then choose **{{ menu('TKS_MT_AddTakeSubmenu').bl_label }} → Empty Take**. **Take_002** appears and is now the live take.

{{ ui_howto('first-take-second') }}

## 6. Frame a new angle

Orbit the viewport with the middle mouse button until you see the cube from a different side.

![viewport orbited to a new angle on the cube](../assets/shots/getting-started_first-take_new-angle.png)

## 7. Create a camera for this angle

Click the camera icon on the **ViewLayer** row and choose **New Camera**. The icon turns bright, and the view snaps into the new camera. **Take_002** has no camera of its own, so it uses the layer's.

{{ ui_howto('first-take-new-camera') }}

## 8. Flip between your takes

Click the box left of **Take_001** — the viewport jumps to the first framing. Click the box left of **Take_002** — back to the new one.

{{ ui_howto('first-take-flip') }}

## Done

You made one shot with two takes, each showing its own angle. Next: [Switch Between Takes](../workflows/switch_takes.md) — it also shows **{{ op('tks.new_take_from_here').bl_label }}**, which starts your next round as a full copy.
