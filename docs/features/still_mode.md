---
icon: material/camera
---

# Still Mode

**Still Mode** pins a take's timeline to frame 0 — the *still frame* — so product stills always render from one stable frame while animated takes keep their full range.

It is a cascade state like any other override: set it once at the top, then let individual takes opt back into animation.

## :material-map-marker: Where to Find It

- **Navigation header** — open the **Modes** drop-down and click **Still Mode**. It locks the whole project to one kind. To keep it as a button, turn on [Show Advanced](../preferences/index.md#show-advanced) and pin it under *Preferences ▸ Interface ▸ Overlay ▸ Mode Row*. ++shift++ + click picks **Still** or **Animation**. While the lock is on, you cannot change the Still setting of any tree row. Only the active View Layer row shows the Still icon, pressed in. Off means each take decides for itself, and the tree's **Global row** is only the default the tiers below inherit. Switched back on, it comes back in the kind you last used, unless you fixed one with **Still Mode** under **Click Turns On**.
- **Tree rows** — at first, click the three dots at the end of a row and pick **Still**. Once a row has its own setting, its Still icon shows left of the row's other icons. Every cascade level offers **Still**, **Animate**, or **(Clear)** to fall back to the parent tier. Each choice runs **{{ op('tks.still_set').bl_label }}** on that tier.

??? info "Setting it per tier"
    Every level takes a value: Global, Scene Group, Scene, View Layer Group,
    View Layer and Take. The **Global row** sets the project default — every take
    inherits it until a lower tier overrides.

    ++alt++ + click the icon clears straight back to Inherit, matching the other
    cascade icons.

## :material-stairs: How It Resolves

Still follows the same inherit-down rules as the rest of the [cascade](cascade.md). A tier without its own value inherits from above, and the nearest explicit **Still** or **Animate** wins.

A typical setup: Global on Still for a product-shot project, with one "turntable" View Layer on Animate.

??? tip "Start every new file in Still"
    Set the **Global row** to **Still** in an empty file. Then choose **File › Defaults › Save Startup File**.
    Every new file now starts with Global on Still, its timeline pinned to frame 0.
    Files you saved before keep their own setting.

While a scene resolves to Still, its frame range is clamped to the still frame — start, end and playhead all pinned to frame 0.

A take or View Layer set to **Animate** uses its own **Range**, 1 to 250 at first. ++shift++ + click its Still icon to change it. The scene's old range and playhead come back when **(Clear)** leaves nothing set. They also come back when **Animate** comes from a higher level or the header lock.

## :material-key-chain-variant: Scattered Keys { #scattered-keys }

A Still take only shows frame 0, so keys on other frames no longer count and can make the viewport show the wrong state. When a take turns Still and still holds such keys, the **Objects** warning family opens its **Scattered Keys** warning. The warning's button in the family row shows how many objects have scattered keys.

- **{{ op('tks.still_gather_all').bl_label }}** — asks first, then moves every scattered key of this take onto frame 0. The latest key of each property stays; the other keys are removed.
- **Gather** (the icon at the right of a row) — does the same for that one object or property, with no question.
- **{{ op('tks.still_scatter_pick').bl_label }}** — click the frame on a property row to open a menu of its keyed frames; the one you pick is the value the gather keeps, instead of the latest.

Each gather is one undo step, and redo works too.

??? info "What the warning shows"
    Top to bottom:

    1. An info box that says why the keys matter.
    2. The **{{ op('tks.still_gather_all').bl_label }}** button.
    3. A list of every object with keys off frame 0. Click the arrow on an object row to open it. Each property then shows on its own row.

    Object rows count like "5 keys · 3 frames". Property rows show the frame whose value wins, for example "40 (latest)".

    The list covers objects, mesh data, shape keys, materials, lights, cameras and the world.

??? info "When the buttons grey out"
    The gather buttons grey out, and the tooltip says why:

    - Rest State Mode is on. The tooltip says "Leave Rest State Mode first". The warning and its list still show.
    - The take shares its animation with an Animation take. The tooltip names that take.

??? info "Keep an older key: {{ menu('TKS_MT_ScatterPick').bl_label }}"
    By default the latest key wins. To keep another value:

    1. Click the frame text on a property row. The **{{ menu('TKS_MT_ScatterPick').bl_label }}** menu opens.
    2. Choose a frame. The list shows the frames that hold a key, newest first; the first is marked "(latest)".
    3. Press **Gather** on that row, or **{{ op('tks.still_gather_all').bl_label }}**.

    The chosen frame's value lands on frame 0.

## :material-swap-horizontal: Interactions

- **Frame Sync** stands down while a take resolves Still, because syncing the playhead across scenes would fight the frame pin. Only that one mode is held off. The [Timeline](../interface/navigation_panel.md) button greys out on a Still take, but stays clickable while **Scene Follow** or **Viewport Preview** is on, so you can switch them off.
- The viewport mode pills show **Still Mode**, beside Autokey, Value Lock and Rest State, only while the header lock is on **Still**. For a single take, look at its Still icon in the tree.

??? tip "Why frame 0?"
    Keyed *rest* values and still-product states live at frame 0 by convention in
    Takes (see [Rest State](rest_state.md)). Pinning stills to that frame means a
    still take renders exactly the state your rest baseline describes.
