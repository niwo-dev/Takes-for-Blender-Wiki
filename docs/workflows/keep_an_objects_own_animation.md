---
icon: material/pin
---

# Keep an Object's Own Animation

When one object should hold onto its own action instead of taking the cascade's.

1. Open the **Inspector** panel in the **Takes** tab (++n++).
2. Find the **Watchlist** at the top of the panel.
3. Find the object's row in the list.
4. Click the dot at the right end of that row. It turns into a **T**: the object is pinned on this View Layer.
5. Assign the action you want by hand in the **Actions & Slots** section.

You now have an object that keeps its own action while everything else follows the View Layer.

??? info "Details and edge cases"
    A **managed** object takes its action from the cascade of the active View Layer.
    A **pinned** object keeps yours. Pinned objects are also skipped by cascade slot
    assignment and by auto-rename, so their names and slots are yours to manage.

    Click the **T** again to hand the object back to the cascade. There is no
    question first: the cascade action replaces yours at once. Ctrl+Z undoes it.

    **{{ op('tks.add_to_watchlist').bl_label }}** pins every selected object on the
    current View Layer at once. Objects that are already pinned are left alone.

    **{{ op('tks.remove_from_watchlist').bl_label }}** works on the ticked rows, or
    else the highlighted row. It clears their slots and animation data.

    Two header buttons filter the list: one shows only pinned objects, the other only
    managed ones.

    From the cascade side, **Pin Action** does the same job for the object's current
    action — see [Cascade](../features/cascade.md).

Full reference: [Inspector Panel](../interface/inspector_panel.md)
