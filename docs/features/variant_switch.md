---
icon: material/swap-horizontal
description: "Material variants in Blender without duplicate objects. Set up finishes once and switch them per shot."
---

# Variant Switch

Material variants for Blender: show one product in several finishes — Gold, Silver, Matte Black — without rebuilding anything.

Set the looks up once. Takes swaps the materials for you, and every shot can ask for a different one.

## :material-source-branch: Hierarchy

Four words cover the whole system.

| Element | What it is |
|---------|------------|
| **Product** | The whole thing you are showing, such as "Watch". |
| **Part** | One component of it, such as "Strap". Each Part is linked to a collection. |
| **Materials** | A row with its own collection and material pool. |
| **material pool** | The list of materials that a Materials row can wear. |
| **State** | A named look, such as "Gold". Click one to preview it. |

A State remembers one pool entry per Materials row. Picking a State applies all of them at once.

??? note "State and Variant are the same thing"
    The Variant Tree calls each entry a **State** — the
    **{{ op('tks.vsw_add_state').bl_label }}** button creates one.

    Everywhere the cascade is involved, that same entry is called a **Variant**:
    the per-tier popovers, the Set Variant buttons and the `{variant_tag}` token.

    Selecting a State in the tree and assigning a Variant through the cascade
    write the identical value.

## :material-cursor-default-click: Usage

1. Open the **Globals** panel. In the panel menu, choose **Globals → Variant**.
2. Click **+** and choose **Add Product**, or press ++ctrl+n++.
3. Click the collection icon on the Product row and pick its collection.
4. Click the collection icon on the Materials row and pick its collection.
5. Expand the Materials row and drop a material into its empty pool slot.
6. Add a State for each finish you need, such as "Gold".

{{ ui_howto('variants-product') }}

The tree's **+**, **−** and **▲ / ▼** buttons add, delete and reorder rows. The **Add Variant Item** menu holds **Add Product**, **Add State**, **Add Part** and **Add Materials** — see [Variant Tree](../interface/variant_tree.md#row-controls).

??? info "What you get, and what happens as you fill the pool"
    A new Product arrives ready to use: one Part named **base part**, one starter
    State named **default**, and one Materials row with an empty pool slot.

    Assign a material to the last empty slot and a fresh empty slot appears below
    it, so the pool grows as you work. The slot is a material search field. Pick
    an existing material, or clear it with its **X**.

### :material-eye: Previewing Variants

Click the **box** icon on any inactive State to pick that State for editing.

The State that is currently active shows a filled box instead.

The viewport only follows your picks while **Live** is on. With Live off, the take keeps showing its own assigned look.

#### :material-play-circle-outline: Live

**Live** is off until you switch it on. Turn it on and the viewport follows whatever State you pick.

The switch is **Variant Live** in the **Modes** drop-down of the Navigation panel header. Pin it in Preferences to keep it as a button — see [Navigation Panel](../interface/navigation_panel.md).

While Live is on, Takes turns **autokey off** and gives it back when you switch Live off. Switching Live off also puts the take's assigned look back.

| On a Product row | What it means |
| ------------------ | --------------- |
| **LIVE** label | This is the Product the viewport is following. |
| Dimmed arrows icon | Another Product. Click it to hand Live over to that one. |
| **Link** icon with a number | How many places in the Takes tree use this Product. No number means nothing uses it, so there is nothing to snap back to. |

### :material-folder-outline: Linking a Part to a Collection

Each Part has a **collection button**. Click it to choose which collection's objects this Part controls.

Each State shows or hides that collection. Materials rows swap materials on their own collection. ++alt++-click the button to clear the link.

??? info "Picking the collection"
    The Product's own collection must be set first — a Part's collection is chosen
    from inside it. Hover the button to see which collection is linked right now.

## :material-shape: Pool-based Variant Model

There is no mode selector to learn. Every Materials row owns its own ordered pool of materials.

Each Variant stores one pool position per Materials row. Switching applies those positions to every row.

??? info "How pools behave"
    - A new Variant starts on the first material in every pool.
    - Assigning a material into the last empty slot creates the next one.
    - Removing all materials shrinks the pool again, and existing Variants are
      pulled back to a position that still exists.
    - Pools may be different lengths on different Materials rows of the same Product.

## :material-content-duplicate: Duplicating a Product

**{{ op('tks.vsw_duplicate_product').bl_label }}** copies every Part, pool and State of a Product, but no collection links. Link the new collections before you switch.

To build a near-identical product, duplicate it, link its collections and swap only the materials that differ.

The copy of `Chair` is named `Chair Copy`, the next one `Chair Copy 2`.

## :material-alert-decagram: Conflicts {: #conflicts }

A switch writes real material slots, so two Products can quietly disagree about the same object.

Takes warns you *before* that happens, through the **Variants** [warning icon](../interface/navigation_panel.md#warnings) in the Navigation panel.

??? info "The two kinds of conflict"
    | Conflict | What it means |
    |----------|---------------|
    | **Flattened Surfaces** | One object carries **two or more different materials from the same pool**. A switch has only one pool position to apply, so both slots end up on one material and the difference is lost. The warning names the object, the slot, the material being replaced and the one replacing it. |
    | **Shared Objects** | One object is reachable from **two different Products**, through their root collections, Part collections or pool collections. Whichever Product switches last wins, so the result depends on the order you clicked in. |

    | Button | Where it sits | What it does |
    | -------- | --------------- | -------------- |
    | **Rescan** | Under the explanation box. | Re-scans every pool and Product. Use it after changing material slots outside the addon. |
    | **{{ op('tks.vsw_reveal_pool').bl_label }}** (magnifier icon) | On each **Flattened Surfaces** entry. | Selects the offending pool in the Variants tree, so you land on the exact pool that needs fixing. |

    **Shared Objects** entries carry no button. Fix those by taking the object out of one of the two Products.

??? note "Detection is scoped, not a file sweep"
    Reach is worked out from the Product's own collections only — never a sweep
    over every object in the file — so the scan stays cheap enough to run as you work.

## :material-arrow-decision: Variants in the Cascade

Variants resolve through the [cascade](cascade.md), so a scene, a shot or a single take can each demand a different look.

Click the three dots at the end of a tree row and pick a State under **Variant**. Once a row has its own variant, its variant icon shows on that row. The same six tiers apply, and the deeper one wins.

??? info "Set and clear, tier by tier"
    Every tier from Global to View Layer is set and cleared from its row's variant picker.
    ++alt++-click a variant icon to clear that tier's variant; ++shift+alt++-click also clears the tiers below it.
    A Take also has **{{ op('tks.take_set_variant').bl_label }}** / **{{ op('tks.take_clear_variant').bl_label }}** — see [Take Variants](cascade.md#version-variants).

??? info "Inside a variant popover"
    Every popover looks the same. Each assigned Product gets a row of
    `[Product ▼] [Variant ▼] [✕]`.

    The left picker exchanges the Product while keeping the row
    (**{{ op('tks.vsw_swap_cascade_product').bl_label }}**), the right one pins the
    variant (**{{ op('tks.vsw_set_cascade_variant').bl_label }}**), and **✕** removes
    that Product's override at this tier
    (**{{ op('tks.vsw_delete_cascade_product').bl_label }}**).

    Rows inherited from a higher tier are greyed and carry a link icon — pick a
    variant to override them here. **Add Product** appends another row, so one tier
    can pin variants for several Products at once. **Push to Selected** appears
    during a multi-selection and fans the tier's value out to every selected View Layer.

??? tip "Variant Tags"
    Give States tags from the **Variant** category to keep them organised and to
    fill the `{variant_tag}` token in [Smart Output](smart_output.md).

## :material-keyboard: Hotkeys

With the Variant Tree focused, ++ctrl+n++ adds the right thing for your selection. ++f2++ renames a Product, State or Part. Double-click the name of a Materials row to rename it.

Full list: [Keyboard Shortcuts](../interface/hotkeys.md)
