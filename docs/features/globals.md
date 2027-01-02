---
icon: material/earth
---

# Globals Panel

The **Globals** panel is the project-wide control centre. It holds the preset library, automation rules, the tag library and the Variant Switch tree — everything not tied to one Scene or View Layer.

## :material-map-marker: Where to Find It

*3D Viewport > Sidebar (++n++) > **Takes** tab > **Globals***.

## :material-shape: Modes

The menu button at the right of the top row lists the modes under **Globals**. Each switches the panel body to a different view:

{{ ui_view('editor-globals-menu-one-take', marks=['Presets', 'Variant', 'Rules', 'Tags', 'Prompts']) }}

??? ui-notes "What the numbers mean"
    1. **Presets** gives an overview of 8 preset categories.
    2. **Variant** shows the Variant Switch tree.
    3. **Rules** shows the automation rules.
    4. **Tags** shows the full tag library.
    5. **Prompts** shows the assistant's saved prompts.

| Mode | Icon | Shows |
|------|------|-------|
| {{ ui_mark(1) }} **Presets** | preset | Overview of 8 preset categories. |
| {{ ui_mark(2) }} **Variant** | UV-sync | The [Variant Switch](variant_switch.md) tree. |
| {{ ui_mark(3) }} **Rules** | gear (system) | Automation [rules](rules.md). |
| {{ ui_mark(4) }} **Tags** | colour mod | The full [tag](tags.md) library. |
| {{ ui_mark(5) }} **Prompts** | text | The assistant's saved [prompts](prompts.md). |

??? question "Looking for the Rest Action?"
    It is not in this panel. ++shift++ + click the **Rest State** button (ghost
    icon) in the top row to open the **Rest Action** picker.
    **Auto-Mirror Keyframes** lives in *Preferences > Workflow*. Full detail on
    [Rest State](rest_state.md).

## :material-palette-swatch: Presets Mode

Eight preset rows, each showing its preset:

Render • Output • File Output • View Layer • Color Management • Camera • World • Material

Click any preset to open its picker. See [Render Presets](render_presets.md).

{{ ui_view('globals-presets-assigned', 460, marks=[('Preview', 'Render'), ('tks.save_preset_menu', 'Output'), ('tks.revert_to_preset', 'File Output'), ('tks.select_preset', 'View Layer')]) }}

??? ui-notes "What the numbers mean"
    1. **The preset** is the one this row shows.
    2. **The red save button** shows when settings differ. Its menu saves the changes.
    3. **The revert button** undoes the settings you changed.
    4. **The X** at the end of a row clears its preset.

??? note "Where's Bookmark?"
    The ninth preset category, **Bookmark**, is deliberately not part of this
    grid — it is a render-config overview, while bookmark save / revert lives
    in the Inspector's **Channels** view.

## :material-swap-horizontal: Variants Mode

Shows the [Variant Switch](variant_switch.md) tree. Each Product holds **States**, **Parts** and **Materials**. Each Materials row has its own pool.

## :material-tag-multiple: Rules & Tags

Dedicated panels for the [Rules](rules.md) and [Tags](tags.md) features.

## :material-alert-outline: Version Warning

Takes needs Blender 5.2 LTS or newer, which is the minimum for slotted actions.

## :material-keyboard: Hotkeys

The Globals panel shares the generic tree hotkeys with every other tree panel.

Full list: [Keyboard Shortcuts](../interface/hotkeys.md)
