---
icon: material/image-multiple
---

# Your First Batch Render

In this lesson you render two View Layers in one click, with files that name themselves. It takes about 15 minutes.

It builds on [Your First Take](first_take.md) — do that lesson first.

## 1. Save your file

Save the file anywhere you like (**File > Save**). Your renders will land in a folder next to it.

![bottom of Blender's Save window: the file name and the Save As button](../assets/shots/getting-started_first-batch-render_save-dialog.png)

## 2. Add a second View Layer

Click the **Scene** row in the tree, then **+**. Choose **View Layer → New**. The new layer **ViewLayer_001** appears and becomes active.

{{ ui_howto('first-batch-layer') }}

## 3. Give the new layer a take

Click **+** again, then choose **{{ menu('TKS_MT_AddTakeSubmenu').bl_label }} → Empty Take**. **Take_001** appears under the new layer, already live.

{{ ui_howto('first-batch-take') }}

## 4. Frame a new angle

Orbit the viewport with the middle mouse button to a view you like.

![viewport orbited to a third angle on the cube](../assets/shots/getting-started_first-batch-render_third-angle.png)

## 5. Create the layer's camera

Click the camera icon on the new layer's row and choose **New Camera**. Each layer now looks through its own camera.

{{ ui_howto('first-batch-camera') }}

## 6. Switch on Smart Output

Open the **Output** panel in Blender's Properties editor. **Smart Output** is already on in a new file. If it is off, turn it on.

## 7. Name the output

Set **Folder**{{ ui_mark(1) }} to `//renders/`. Set **File Name**{{ ui_mark(2) }} to `[scene][sep][view_layer][sep][take][sep]####.[file_format]`. Below the field, the panel previews the real name{{ ui_mark(3) }}.

{{ ui_view('output-lesson', 560, marks=['//renders/', '[scene][sep][view_layer][sep][take][sep]####.[file_format]', 'Scene_ViewLayer_001_Take_001_0001.png']) }}

## 8. Render the batch

Click the render button beside the tree. The mode is already **In Blender — you wait**. Click **This Scene** under **Selected Layers**.

Both layers render because their render toggles — the photo camera icon just left of the **⋮** in each row — are on. The queue shows each layer's progress until both rows say **Done**.

{{ ui_howto('first-batch-render') }}

## Done

Open the `renders` folder next to your saved file. Two images sit there, each named after its scene, layer and take. Next: [Batch Rendering](../workflows/batch_rendering.md) shows background mode, so you keep working while renders run.
