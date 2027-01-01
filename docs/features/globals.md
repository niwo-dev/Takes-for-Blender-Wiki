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

| Mode | Icon | Shows |
|------|------|-------|
| {{ ui_mark(1) }} **Presets** | preset | Overview of 8 preset categories. |
| {{ ui_mark(2) }} **Variant** | UV-sync | The [Variant Switch](variant_switch.md) tree. |
| {{ ui_mark(3) }} **Rules** | gear (system) | Automation [rules](rules.md). |
| {{ ui_mark(4) }} **Tags** | colour mod | The full [tag](tags.md) library. |
| {{ ui_mark(5) }} **Prompts** | text | The assistant's saved [prompts](prompts.md). |

??? question "Looking for the Rest Action?"
    It is not in this panel. The **Rest Action** picker sits in the header of the
    Takes tree, and **Auto-Mirror Keyframes** lives in
    *Preferences > Workflow*. Full detail on [Rest State](rest_state.md).

## :material-palette-swatch: Presets Mode

Eight preset rows, each with its current assignment{{ ui_mark(1) }}, dirty indicator{{ ui_mark(2) }} and revert button{{ ui_mark(3) }}:

Render • Output • File Output • View Layer • Color Management • Camera • World • Material

Click any preset to open its picker. Click the **X**{{ ui_mark(4) }} at the end of a row to clear it. See [Render Presets](render_presets.md).

{{ ui_view('globals-presets-assigned', 460, marks=[('Preview', 'Render'), ('tks.update_render_preset', 'Output'), ('tks.revert_to_preset', 'File Output'), ('tks.select_preset', 'View Layer')]) }}

??? note "Where's Bookmark?"
    The ninth preset category, **Bookmark**, is deliberately not part of this
    grid — it is a render-config overview, while bookmark save / revert lives
    in the Inspector's Watchlist.

## :material-swap-horizontal: Variants Mode

Shows the [Variant Switch](variant_switch.md) tree: Products → States → Parts → Material Pools.

## :material-tag-multiple: Rules & Tags

Dedicated panels for the [Rules](rules.md) and [Tags](tags.md) features.

## :material-alert-outline: Version Warning

Takes needs Blender 5.2 LTS or newer, which is the minimum for slotted actions.

## :material-keyboard: Hotkeys

The Globals panel shares the generic tree hotkeys with every other tree panel.

Full list: [Keyboard Shortcuts](../interface/hotkeys.md)
