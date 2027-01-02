---
icon: material/bookmark-plus
---

# Bookmark a Property

When the one value you keep tweaking is buried five panels deep.

1. Right-click that property, anywhere in Blender's UI.
2. Choose **{{ op('tks.bookmark_property').bl_label }}**.
3. Open the **Inspector** panel and pick the **Channels** view.
4. In the **Watchlist**, click the object's row.
5. Open the row and click the part that holds the value.
6. Edit or keyframe the bookmarked value below.

Your bookmarked values now show under their object in the **Channels** view.

Object not in the list? It has no animation yet. Select it and click **+** (**{{ op('tks.add_to_watchlist').bl_label }}**). It then [keeps its own animation](keep_an_objects_own_animation.md).

??? info "Details and edge cases"
    - Any animatable property works: transforms, modifier values, shader and world
      inputs, shape keys, custom properties.
    - To remove one, right-click it and choose
      **{{ op('tks.unbookmark_property').bl_label }}**. That works on the original
      control and on the **Channels** row alike — the rows are the real properties, so
      they carry no separate remove button.
    - Bookmarks are one set per Scene, saved in the .blend file. A row shows up
      when you click a matching part in the **Watchlist**.
    - Bookmarked target types stay switchable even with no keyframes, so your
      favourites never drop out of the list.
    - Save a layout as a **Bookmark preset** to reuse it in other scenes or hand it
      to a collaborator — see [Render Presets](../features/render_presets.md).

Full reference: [Bookmarks](../features/bookmarks.md)
