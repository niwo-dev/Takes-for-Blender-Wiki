---
icon: material/arrow-decision
description: "Non-destructive scene states in Blender: set a camera, world or action once and let every shot below inherit it."
---

# Cascade System

The cascade gives every shot a non-destructive scene state. It decides which camera, world, action, compositor and presets a take uses.

You set a value on any level. Deeper levels win over higher ones.

```mermaid
graph LR
    Global[Global] --> SceneGrp[Scene Group]
    SceneGrp --> Scene[Scene]
    Scene --> LayerGroup[View Layer Group]
    LayerGroup --> Layer[View Layer]
    Layer --> Take[Take]

    style Take stroke:#1359de,stroke-width:3px
```

The arrows show who contains whom. Winning runs the other way: a Take beats everything above it.

## :material-stairs: Override Tiers

Six levels, from widest to narrowest.

| Tier | Covers | Typical use |
|------|--------|-------------|
| **Global** | Everything | Default camera and world |
| **Scene Group** | Every scene in the group | Shared exterior lighting |
| **Scene** | Every View Layer in the scene | Scene compositor |
| **View Layer Group** | Every View Layer in the group | Shared camera angle |
| **View Layer** | One View Layer | Per-shot camera, action, world |
| **Take** | One saved review round | Tweaks between review rounds |

??? info "Which properties cascade"
    Two resolvers run side by side over the same six tiers.

    **Single-value properties.** Each gets its own icon on every tree row.

    | Property | Resolves to |
    |----------|-------------|
    | **Camera** | The camera object used for rendering. |
    | **World** | The world environment. |
    | **Compositor** | The node tree that drives compositing. |
    | **Action** | The action pushed onto managed objects on this View Layer. |
    | **Output Rule** | The automation rule driving the five output preset slots. |

    **Preset slots and rules.** Each cascades on its own, so a Scene-level Render
    preset can win while a View Layer Color Management preset overrides it.

    | Slot / rule | Holds |
    |-------------|-------|
    | **Render preset** | Engine, samples, resolution. |
    | **Output preset** | Container, dimensions, frame range. |
    | **File Output preset** | Format, colour depth, compression, Smart Output paths. |
    | **View Layer preset** | Active passes, light groups, holdouts. |
    | **Color Management preset** | View transform, look, exposure. |
    | **Camera preset** | Focal length, sensor, depth of field. |
    | **World preset** | Background, strength, mist. |
    | **Camera Rule** | Tag-based automatic camera choice. |
    | **World Rule** | Tag-based automatic world choice. |

## :material-pencil: Setting Overrides

Click a cascade icon on any tree row. Set a value to override, or clear it to inherit again.

A **bright** icon means the value is set here. A **dimmed** icon means it came from above.

The Context Properties panel shows every override for the active View Layer in one place.

??? tip "Modifier clicks on a cascade icon"
    | Shortcut | Action |
    |----------|--------|
    | Click | Open the quick list and pick a value. |
    | ++shift++ + click | Open the full popover, with **+**, rename and inherited value. |
    | ++alt++ + click | Clear the override at this tier. |
    | ++shift+alt++ + click | Clear this tier **and** every tier below it. |
    | ++ctrl+shift+alt++ + click | Delete the datablock — see [Deleting Assigned Data](#deleting-assigned-data). |

    Hover any icon to see which tier the current value came from.
    Datablock pickers follow the same rules. Full list on
    [Keyboard Shortcuts](../interface/hotkeys.md).

### :material-plus-box: Creating Datablocks per Tier

The Action, World, Camera and Compositor popovers each have a **+** button.

It makes a new datablock, names it from your [Smart Output](smart_output.md) template, protects it from cleanup, and assigns it here — in one click.

For an Action, the **+** first opens a list of names. See [Pick the Action's Name](#pick-the-actions-name).

??? info "Which tiers offer a + button"
    | Button | Creates and assigns to |
    | -------- | ------------------------ |
    | **New Action** | A new Action on the **Global**, **Scene Group**, **View Layer Group**, **Scene**, **View Layer** or **Take** tier. |
    | **{{ op('tks.global_world_new').bl_label }}** | A new World on the **Global** tier. |
    | **New World** | A new World on a **Scene Group**, **View Layer Group**, or **Take**. |
    | **New World** | A new World on the **Scene** tier. |
    | **New World** | A new World on the **View Layer** tier. |
    | **{{ op('tks.global_camera_new').bl_label }}** | A new Camera on the **Global** tier. |
    | **New Camera** | A new Camera on a **Scene Group** or **View Layer Group**. |
    | **New Camera** | A new Camera on the **Scene** tier. |
    | **New Camera** | A new Camera on the **View Layer** tier. |
    | **{{ op('tks.global_compositor_new').bl_label }}** | A new compositor node tree on the **Global** tier. |
    | **New Compositor** | A new node tree on a **Scene Group**, **View Layer Group**, or **Take**. |
    | **New Compositor** | A new node tree on the **Scene** tier. |
    | **New Compositor** | A new node tree on the **View Layer** tier. |
    | **New Rest Action** | A new Action set as the **Rest Action**. |

    **New Rest Action** sits on the Rest State popover, not on a cascade tier. The
    Rest Action is what *unkeyed* properties fall back to. Creating one here gives
    you an empty action to pose into as your neutral baseline.

### :material-form-textbox: Pick the Action's Name

**New Action** opens a list of names for the new action. Click a name to create the action and assign it to the row.

You find the list in two places:

- Click a row's action icon in the Takes tree, then point at **New Action**.
- ++shift++ + click the action icon, then click the **+** in the popover.

The action is named after the row you clicked, not after the active View Layer.

???+ info "The lines in the list"
    | Line | What it does |
    | --- | --- |
    | Your standard (filled dot) | Always first. Pick it in [Action Name Patterns](../preferences/workflow.md#action-name-patterns). |
    | The tier's template | The tier's own [Action Template](../preferences/workflow.md#action-templates). |
    | Your name patterns | One line per pattern you keep in Preferences. |
    | **Custom Name…** | Opens a small box with a name field, already filled in. Type a name, then click **Create** or **Cancel**. |
    | **Edit Name Patterns…** | Opens *Preferences ▸ Workflow ▸ Syntax* with **Action Name Patterns** open. |

??? info "Greyed lines"
    A greyed line cannot name this row. Point at it to see why. Example:
    a pattern with `{take}` on a View Layer row.

    If your standard cannot name the row, the tier's template moves to the top
    and gets the filled dot instead.

### :material-pencil: Renaming Without Breaking Anything

Assignments are stored by name. Renaming in Blender's own UI would orphan them.

So rename it with Takes: click the cascade icon on the level that holds it and pick **Rename '&lt;name&gt;'**. It renames the datablock *and* fixes every reference to it, everywhere, in one step. Many popovers also have a pencil button for this.

### :material-delete-forever: Deleting Assigned Data

++ctrl+shift+alt++-click any cascade icon to delete that datablock from the file.

The three-key chord stops accidents. A dialog lists the full blast radius first.

??? warning "What the dialog tells you"
    It names every cascade slot the datablock is assigned to, how many users it has
    in the file, and whether fake-user protection will be overridden. For a camera
    it notes that only the object is deleted — the camera data stays.

    Confirming unassigns it everywhere, then deletes it.

## :material-account-multiple-check: Managing the Cascade Action

The Action cascade is special. It does not just point at an action — it pushes that action onto every watched object on the View Layer.

Three buttons keep it in sync.

| Button | What it does |
| -------- | -------------- |
| **Re-apply Cascade Action** | Puts the resolved action back on every watched object. Use it after hand-editing an object's animation. The **Slot Names** warning has it at the top, as **Re-apply Cascade**. |
| **Pin Action** | Remembers the object's current action as its own. Takes uses it when the cascade finds nothing to give. It is a fallback, not a block — to keep the cascade off an object for good, pin the object in the [Inspector](../interface/inspector_panel.md). |
| **Push to Selected** | Copies the value of the tier you press it on to every selected View Layer. Every cascade popover below Global has it, group and Take popovers too. Appears only during a multi-selection. |

??? info "Two more, from operator search only"
    | Action | What it does |
    | -------- | -------------- |
    | **{{ op('tks.update_action_name').bl_label }}** | Renames the assigned cascade action to match the current naming template. Useful when names go stale after renaming a scene or View Layer. |
    | **{{ op('tks.scene_action_unlink').bl_label }}** | Clears the scene's Scene-tier action assignment. The action itself stays in the file. The popover's ++alt++-click is the everyday route. |

    **Bulk tip.** Select several View Layers, set the value once, then
    **Push to Selected** to fan it out. Handy for giving a batch of shots the same
    camera or world.

## :material-account-arrow-down: Borrow a Parent's Action { #parent-borrow }

A take can hold its own action while a tier above it holds another. Parent Borrow lets you reach that one from the row you are standing in.

1. Open the take row's action popover.
2. Click the chain icon on the parent's row.
3. Adjust and key it. The parent's action is the live one now.
4. Click the back-arrow icon on that row to let it go.

Switching view layer ends the borrow, and so does turning on Rest State Mode. A file you open always starts with nothing borrowed.

??? info "Solo or Cascade"
    While a parent is borrowed, a **View** row appears in the popover. **Solo** shows that parent alone. **Cascade** shows it with the tiers above it still applying.
    The borrowing row wears a chain-link icon on its action button in the tree.

??? info "What to know before you borrow"
    - Each parent row lists the action of one tier above this row. A tier that holds no action has no row.
    - You can borrow only on the take you are standing in. From another take the button is greyed out, and a click there asks you to switch to that take first.
    - The row's own action is silenced and its assignment is locked until you release the parent or switch take.
    - Only one parent is borrowed at a time. The other rows dim while one is borrowed.

## :material-camera-switch: Cross-Scene Camera Linking

A camera set at **Global** or **Scene Group** must exist in every scene that tier covers.

If it does not, those takes are quietly skipped. Picking still assigns — the gap is flagged afterwards, not blocked by a dialog.

You will see it in three places: a red camera flag on the tree row, the **Camera Links** warning in the Navigation panel, and the camera picker itself.

??? info "Fixing it"
    All three run the same repair, which links the camera into the missing scenes.
    Nothing is duplicated — it stays one camera object.

    | Button | Where | Scope |
    |--------|-------|-------|
    | The chain icon | A scene row in the Camera Links warning | That one scene. |
    | **Link into all missing scenes** | Footer of a camera's entry | Every scene the tier covers. Scenes that already have it are skipped. |
    | **Link '&lt;camera&gt;' into this scene** | The cascade camera picker | The scene you are in. |

    The warning clears once every covered scene can resolve the camera.

    **Three camera problems, three warnings.** Camera Links means the camera exists
    but cannot reach some scenes. A [broken assignment](#broken-assignments) means the
    camera is gone. [Drift](#cascade-preset-drift) means the live one no longer matches the cascade.

## :material-vector-difference: Take Variants {: #version-variants }

A [take](#override-tiers) can choose which **variant** of a product shows.

This is the top tier of the [Variant Switch](variant_switch.md) cascade, so it beats everything below.

In the take row's **Variant** popover, click the variant to pin it. A product that no level has set lists all its variants. Click **X** to let the product inherit again. Both apply live if the take is active.

## :material-link-off: Broken Assignments

An assignment **breaks** when the thing behind it is gone — deleted, or renamed outside the [rename tool](#renaming-without-breaking-anything).

A warning in the Navigation panel lists every broken reference, and repairs them.

??? info "The repair buttons"
    - **X** empties the stale reference to that one datablock. A type row's
      **Empty all** clears every broken reference of that type.
    - The **magnifier** reopens that tier's popover so you can pick a replacement
      instead of clearing.
    - **Clear All** empties every broken assignment in the file at once.

    Clearing only empties the stored reference — nothing is deleted. The warning
    goes away once everything resolves again.

## :material-alert-circle-outline: Camera or World Needed {: #needed-rows }

This is the other half of a broken assignment: nothing is assigned *anywhere*, and the scene has no camera or world to fall back on.

The Navigation panel says so, in a warning row. Its **▾** menu fixes it on the spot. The camera row also has a **+** button.

The world row is off by default. To see it, switch on **{{ pref('world_needed_warning').label }}** under *Preferences ▸ Workflow ▸ Automations ▸ World*, with [Show Advanced](../preferences/index.md#show-advanced) on.

The camera row's menu has three ways to fix a missing camera.

{{ ui_view('camera-needed-menu-one-take', marks=['Reapply Inherited Camera', 'Select Existing Camera...', 'New Camera']) }}

??? ui-notes "What the numbers mean"
    1. **Reapply Inherited Camera** puts back the camera it had. Greyed when there is none.
    2. **Select Existing Camera…** opens the *Assign Camera* search. Your pick goes to the adopt tier.
    3. **New Camera** creates one, assigns it and aligns it to your view. **+** does the same.

The world row's menu offers the same three for worlds: **Reapply Inherited World**, **Select Existing World…** and **New World**.

??? info "Which tier the chips write to"
    Not fixed. It follows the **Adopt To** setting for cameras and worlds under
    *Preferences ▸ Workflow ▸ Automations* (see [Globals](globals.md)). A studio that manages everything on the Scene tier
    and one that works per View Layer both get a button that lands in the right place.

    When the row appears because a camera was *removed* rather than never assigned,
    it also names what was removed, so you can put the same one back.

## :material-compare-horizontal: Cascade & Preset Drift

**Drift** is the opposite problem. The assignment is fine, but the live value no longer matches it.

By default, a camera, world or compositor you pick in Blender goes into the cascade at once. No drift row shows. Takes writes it on the Scene level, or on a deeper level that already sets one.

A drift row shows when:

- You pick one in Blender and **When Unassigned** is set to **Keep**.
- You edit settings owned by a preset slot.

It can also show when you remove a camera or world in Blender.

Each mismatch gets a ✓ / ↩ pair. **✓** keeps your change and writes it into the cascade. **↩** throws it away and re-applies the cascade value.

For a camera or world you picked, **✓** opens a menu. It asks which tier should keep the value.

??? tip "Which one to click"
    **✓** when the change was deliberate and should stick to this shot.
    **↩** when it was an accidental edit in the wrong panel.

    Don't confuse drift with a preset's *dirty state*. Drift is about *which*
    preset or datablock is assigned. Dirty state is about edited values *inside*
    an assigned preset — see [Render Presets](render_presets.md#dirty-state).

## :material-dots-horizontal-circle: Overflow Icon

On a narrow panel the row icons collapse behind one **overflow** dot.

Click it to open the editor for a property.

++alt++-click an icon in the list to clear **everything** for that property at that tier — the value, its rule, and its preset slot together.

{{ ui_view('overflow-popover-example', marks=['View Layer: Detail', 'Action', "Camera Override for 'Detail'", ('tks.overflow_icon_click', 'World')]) }}

??? ui-notes "What the numbers mean"
    1. **The title** names the row you clicked.
    2. **The list** holds the properties. A bright one is set at this tier.
    3. **The editor** of the picked property stands on the right.
    4. **An icon in the list** takes ++alt++-click to clear everything for its property.
