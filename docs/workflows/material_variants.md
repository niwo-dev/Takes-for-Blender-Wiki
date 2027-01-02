---
icon: material/palette
description: "Step by step: render one product in several finishes. A look dev workflow for Blender."
---

# Workflow: Material Variants

When one product has to render in several finishes, using the Variant Switch system.

A look dev workflow: build every finish once, then compare them shot by shot.

## :material-script-text-outline: Scenario

You have a water bottle that ships in three finishes: Matte Black, Brushed Aluminum and Rose Gold.

## :material-cog-outline: Setup

### 1. Create the Product
1. Open the **Globals** panel. In the panel menu, choose **Globals → Variant**.
2. Click **+** and choose **Add Product**. The new Product comes with one Part, one Materials row and one State.
3. Double-click the Product name, or press ++f2++, and type "Bottle".
4. Click the collection button on the Product row and pick the collection that holds the bottle. The pickers further down then offer only collections inside it.

{{ ui_howto('variants-product') }}

### 2. Add the Materials
Each Materials row owns one pool of materials and one target collection. The swap happens on the objects in that collection.

1. {{ ui_mark(1) }} Rename the starter Materials row "Body" and click its collection button to pick the body collection.
2. {{ ui_mark(2) }} Select that row and click **+** to add a second Materials row. Name it "Cap" and give it the cap collection.
3. {{ ui_mark(3) }} Add a third one called "Label" with the label collection.

{{ ui_view('variants-bottle', 460, marks=[('tks.vsw_mat_collection_popover', 'Body'), 'tks.vsw_tree_smart_add', 'Label']) }}

??? ui-notes "What the numbers mean"
    1. **The collection button** on the Body row picks the body collection.
    2. **+** adds a second Materials row, named Cap.
    3. **Label** is the third Materials row, with the label collection.

### 3. Fill the Pools
1. {{ ui_mark(1) }} Expand "Body" to see its pool. The number in front of each slot is its pool index, counted from 0.
2. {{ ui_mark(2) }} Drop the matte black material into slot 0. A new empty slot appears below it.
3. {{ ui_mark(3) }} Drop the aluminum material into slot 1, then the rose gold material into slot 2.
4. Repeat for Cap and Label with their own materials.

{{ ui_view('variants-bottle-pool', 460, marks=[('tks.vsw_tree_toggle', 'Body'), 'Black_Matte', 'Alu_Brushed']) }}

??? ui-notes "What the numbers mean"
    1. **Body** expands to show its pool, counted from 0.
    2. **Slot 0** takes the matte black material.
    3. **Slot 1** takes the aluminum material, before rose gold in slot 2.

### 4. Create States
1. {{ ui_mark(1) }} Rename the starter State "default" to "Matte Black".
2. {{ ui_mark(2) }} Select the State row and click **+** to add a State. Name it "Aluminum", then add "Rose Gold" the same way.
3. {{ ui_mark(3) }} Click the box icon at the start of the "Matte Black" State to edit it. On each Materials row, set the pool index field to 0.
4. {{ ui_mark(4) }} Pick "Aluminum" the same way and set every pool index to 1, then "Rose Gold" with 2.

{{ ui_view('variants-bottle', 460, marks=['Matte Black', 'tks.vsw_tree_smart_add', ('tks.vsw_set_edit_state', 'Matte Black'), ('1', 'Body')]) }}

??? ui-notes "What the numbers mean"
    1. **Matte Black** is the starter State, renamed from "default".
    2. **+** adds a State, such as Aluminum or Rose Gold.
    3. **The box icon** opens the "Matte Black" State for editing.
    4. **The pool index** picks the material: 0, 1 or 2 here.

??? info "What the Parts are for"
    The **Parts** group is not needed for a pure material change. A Part holds a
    collection whose visibility each State can set, with toggles for select, viewport,
    render, holdout and indirect-only. The starter Part is named "base part".

## :material-eye: Previewing

Open the **Modes** drop-down in the Navigation header and switch on **Variant Live**. Then click the box icon at the start of any State to see that variant in the viewport.

## :material-image-multiple: Rendering All Variants

A render uses the State assigned to the View Layer or take. A live preview is switched off when a render starts.

### :material-alpha-a-circle: Option A: Manual
1. Click the three dots at the end of your View Layer row.
2. Click **Variant**.
3. Click **Add Product** and pick the Product.
4. Click the State name in the new row and pick a State.
5. Render with ++f12++.
6. Repeat for the next State. The row now shows a variant icon you can click instead of the dots.

### :material-alpha-b-circle: Option B: Cascade Integration
1. Create a View Layer per variant.
2. Click the three dots at the end of its row.
3. Click **Variant**, then **Add Product**, and pick the Product. Click the State name in the new row and pick the matching State.
4. Batch Render all View Layers in one go.

??? info "Finding the variant cascade icon"
    It is the same UV-sync icon as in the **Variants** header of the Globals
    panel. A row shows it once that row has a State. Until then, use the three
    dots.
    ++alt++-click it to clear that tier's variant. ++shift+alt++ also clears
    every tier below.

### :material-alpha-c-circle: Option C: Combined with Camera Angles

Give every combination of variant and angle its own View Layer. Batch Render then covers all of them, and Smart Output writes the names for you:

```
[variant]_[camera]_####.[file_format]
```

??? info "What the View Layers look like"
    | View Layer | Variant | Camera |
    |------------|---------|--------|
    | Black_Front | Matte Black | Cam_Front |
    | Black_Side | Matte Black | Cam_Side |
    | Alu_Front | Aluminum | Cam_Front |
    | Alu_Side | Aluminum | Cam_Side |
