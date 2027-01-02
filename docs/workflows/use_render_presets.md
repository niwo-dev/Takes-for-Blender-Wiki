---
icon: material/content-save-cog
---

# Use Render Presets

When several shots should render with the same settings, saved once and reused.

1. Dial in your render settings in Blender's Properties editor.
2. Find the preset row at the top of the **Render** tab, and click **+**.
3. Click **New Preset...** and give it a name.
4. Go to the row you want it on: Scene, View Layer or Take.
5. Click its gear icon to open the **Automation Rule** pop-up. No gear yet? Click the three dots, then **Automation Rule**.
6. Click the preset field and pick your preset from **{{ op('tks.search_render_preset').bl_label }}**.

You now have one saved look on that tier. Every row below inherits it, unless it sets its own.

??? info "Details and edge cases"
    Presets ride the cascade, so set one at any tier from **Global** down to
    **Take**. A deeper tier always beats a wider one. In the pop-up, the **↺**
    beside the field clears the assignment; the preset file stays on disk. ++alt++-click a tier's
    icon to clear its value, rule and preset in one go. ++shift+alt++ also clears
    every tier below it, takes included.

    Nine kinds of settings save this way — **Render**, **Output**, **Camera**,
    **World** and more. Seven of them cascade, each on its own (not **Material**
    and **Bookmark**).

    Change a setting afterwards and the preset goes *dirty*. In the preset row,
    the disk button saves your change into the preset. **↺** puts the stored
    value back. Pending changes also collect in the Navigation panel's
    **Preset Changes** warning. There the buttons are **Accept** and **Revert**.

Full reference: [Render Presets](../features/render_presets.md)
