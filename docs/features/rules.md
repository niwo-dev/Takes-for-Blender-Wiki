---
icon: material/auto-fix
---

# Rules

A **Rule** is an automation tag: one named entity that bundles a set of preset assignments. Apply it on any cascade tier and every preset inside it activates together.

If [Tags](tags.md) are the labels, Rules are the *programmable* ones — each carries presets for render, output, camera and world, ready to apply in one click.

Example: an ad for a bottle has two close shots, and both must render in 4K with more samples. Put the two presets into one rule and give the rule to the group of close shots. Every shot in that group then uses both.

## :material-shape: Rule Types

| Type | Drives |
|------|--------|
| **Output** | The Render, Format, Output, View Layer and Color presets. |
| **Camera** | Camera preset, Camera object pick and camera locks. |
| **World** | World preset. |
| **Material** | Material preset (used by Variant Switch). |
| **Prompts** | No presets: the assistant's [prompts](prompts.md). |

## :material-plus-circle: Creating a Rule

1. Open *Globals > **Rules** mode*.
2. Pick a category (**Output**, **Camera**, **World**, **Material**).
3. Click **+** → **Tag**. The new rule appears, and its *Preset Rules for: <name>* box opens below the list.
4. Double-click the name to change it, e.g. *Close-Up Quality*.
5. Fill in any combination of preset slots.

{{ ui_howto('rules-create') }}

??? info "Which slots each category offers"
    | Slot (Output) | What it drives |
    |---------------|----------------|
    | **Render** | Engine, samples. |
    | **Format** | Resolution, frame range, frame rate. |
    | **Output** | File format, color depth, compression, Smart Output paths. |
    | **View Layer** | Active passes, light groups. |
    | **Color** | View transform, look, exposure. |

    | Slot (Camera) | What it drives |
    |---------------|----------------|
    | **Preset** | Lens, sensor, DOF. |
    | **Camera** | Which camera in the file. |
    | **Locks** | Locks the camera's location, rotation or scale. |

    The **World** category has one **World Preset** slot, and **Material** has one **Material Preset** slot.

## :material-link-variant: Assigning a Rule

Give the rule to any row of the Takes Tree, here to the View Layer Group *Details*.

1. Click the **three dots** at the end of the row.
2. Choose **Output Rule**{{ ui_mark(1) }} on the left.
3. Pick the rule in the field{{ ui_mark(2) }}. Its presets show below.

{{ ui_view('overflow-popover-rule', marks=['Output Rule', 'Close-Up Quality']) }}

??? ui-notes "What the numbers mean"
    1. **Output Rule** is the entry to choose on the left.
    2. **The rule field** picks the rule. Its presets show below.

A camera or world rule goes under **Camera** or **World** on the left, in the field **Rule**. On a Scene Group, a View Layer Group or a take, a camera rule is only stored for now. It does not change the camera.

If the row shows a **gear** icon, click the gear instead. **Output Rule** is then not under the three dots.

Every preset in the rule now counts for that row and all rows below it. A row without a rule of its own shows the rule it inherits, greyed inside the field.

Resolution follows the standard cascade: the most specific tier with a value wins, the rest fall back to the parent.

```
Take → View Layer → View Layer Group → Scene → Scene Group → Global
```

Rules are evaluated on every View Layer switch, batch render and cascade sync.

A rule's preset follows the same order as a preset you set yourself: a rule on a nearer tier beats a preset set on a farther tier, in every slot. For a file that came out differently, see [Presets Follow the Value Order](../interface/navigation_panel.md#warnings).

## :material-pencil: Editing a Rule

1. Open *Globals > Rules*.
2. Select the rule{{ ui_mark(1) }}.
3. In the *Preset Rules for: <name>* box, click a preset{{ ui_mark(2) }} and pick another one. The **X**{{ ui_mark(3) }} empties the slot.

{{ ui_view('globals-rules-filled', 460, marks=['Close-Up Quality', 'High Samples', ('tks.unlink_tag_preset', 'Render')]) }}

??? ui-notes "What the numbers mean"
    1. **The rule** in the list: select it to edit its presets.
    2. **A preset** in the rule box: click it to pick another one.
    3. **X** empties the preset slot.

Your change reaches every tier using that rule on the next sync.

## :material-keyboard: Hotkeys

Cascade icons that select a rule accept these clicks:

| Click | Result |
|-------|--------|
| ++alt++ | Clears that tier's value, rule and preset. |
| ++shift+alt++ | Does the same on every tier below, takes included. |
| ++ctrl+shift+alt++ | On an Automation Rule icon, removes the rule's tag from the Tag Library, after a confirm dialog. |

Full list: [Keyboard Shortcuts](../interface/hotkeys.md)
