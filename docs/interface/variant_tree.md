---
icon: material/file-tree
---

# Variant Tree

**Location:** *3D Viewport > Sidebar (++n++) > Takes tab > [Globals](../features/globals.md) > **Variants** mode*.

The Variant Tree manages product variants — colour options, finishes or states of one product.

It is one of five modes in the Globals panel. Switch to it with the menu at the top right of the Takes tab: **Globals**, then **Variant**.

## :material-source-branch: Hierarchy

```mermaid
graph TD
    P[Product] --> S[States]
    P --> PT[Parts]
    P --> MT[Materials]
    S --> S1[State A]
    S --> S2[State B]
    PT --> P1[Cap]
    MT --> M1[Body]
    M1 --> MP[Material Pool]
```

Product
:   The top-level container ("Bottle", "Watch"). It has three sections side by side: States, Parts and Materials.

State
:   A named variant of the product ("Gold", "Matte Black"). Each State picks its own Part visibility and material numbers.

Part
:   A component linked to a collection ("Body", "Cap").
    Each State sets its visibility.

Materials
:   A row linked to a collection. It has a material pool with indexed slots.

## :material-cursor-default-click: Usage

The tree swaps materials for you, so one product can ship in many finishes without duplicate objects.

Build the skeleton first: add a Product, then a Materials row per component, and link each row to its collection.

Then add a State per finish and fill the material pools.

### :material-swap-horizontal: Switching Variants
Click the **box icon** on any inactive state to preview that variant. The active state shows as a filled box.

### :material-palette: Material Pool
Each Materials row carries a pool of materials it can swap between.

1. {{ ui_mark(2) }} Assign a material to the first empty slot. A new slot appears automatically.
2. {{ ui_mark(3) }} Set the **pool index** to pick the active material.
3. Switch states — each state pulls the material at its own index.

{{ ui_view('variants-bottle-pool', 460, marks=['Body', 'Material', ('1', 'Body')]) }}

??? ui-notes "What the numbers mean"
    1. **A Materials row** holds a pool of materials to swap between.
    2. **The material slot** takes your material. A new slot then appears automatically.
    3. **The pool index** picks the active material.

### :material-folder-multiple: Collection Assignment
Each Materials row links to one collection. Every object inside it, and inside its children, gets the swap.

## :material-cursor-pointer: Row Controls

The buttons beside the tree edit whatever row you have selected.

{{ ui_view('variants-chair', 460, marks=['tks.vsw_tree_smart_add', 'tks.vsw_tree_delete', 'TRIA_UP', ('tks.vsw_tree_toggle', 'Chair')]) }}

??? ui-notes "What the numbers mean"
    1. **+** adds the same kind as the selected row.
    2. **−** deletes the selected row.
    3. **▲ / ▼** moves the selected row up or down among its siblings.
    4. **The chevron** folds a row open or shut.

| Button | What it does |
|--------|--------------|
| {{ ui_mark(1) }} **+** | Adds the same kind as the selected row: a State on a State, a Part on a Part, Materials on Materials or a Material. On a Product, or with nothing selected, it opens the **Add Variant Item** menu. |
| {{ ui_mark(2) }} **−** | Deletes the selected row. |
| {{ ui_mark(3) }} **▲ / ▼** | Moves the selected row up or down among its siblings. |
| {{ ui_mark(4) }} **chevron** | Folds a row open or shut. |

The **Add Variant Item** menu names each choice outright: **Add Product**, **Add State**, **Add Part**, and **Add Materials**.

### :material-eye: Disable in Viewports { #part-viewport }

In the Parts list, the **eye** icon on a Part row is **Disable in Viewports**. It hides that Part's objects in the viewport for the active variant only.

Each variant keeps its own choice, so one variant can hide a Part that another shows.

??? info "Switching which product a row drives"
    You can point a row of the **Takes tree** at a different Product without
    rebuilding it:

    1. Click the variant icon on the row.
    2. Click the Product's name in the popover. This works on the row that sets the Product, but not on a take row. A gray name comes from a level above.
    3. Pick another Product from the list.

## :material-tag: Variant Tags

Tag states with the **Variant** tag category to organise them. Smart Output resolves that tag through the `{variant_tag}` token.

## :material-keyboard: Hotkeys

++ctrl+n++ adds the right item for your selection, ++f2++ renames it.

Full list: [Keyboard Shortcuts](hotkeys.md)
