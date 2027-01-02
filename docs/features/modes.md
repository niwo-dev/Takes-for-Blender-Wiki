---
icon: material/toggle-switch
---

# The Modes

Eight modes sit at the top of the Takes panel. Each one changes how the file behaves while it is on.

By default **Rest State**, **Value Lock**, **Autokey** and **Diff State** are buttons. The others sit in the **Modes** drop-down until they are on or pinned.

They are not settings you set once. You switch one on, work in it, and switch it off.

## :material-format-list-bulleted: What each one is for

| Mode | While it is on |
|---|---|
| **Rest Mode** | Every layer shows its neutral baseline, so you can compare or adjust it — see [Rest State](rest_state.md) |
| **Still Mode** | Takes are pinned to frame 0, so a product still cannot scrub — see [Still Mode](still_mode.md) |
| **Cameras** | Every camera padlock is locked, or every one unlocked, over all levels |
| **Value Lock** | Unkeyed values snap back if you nudge them — see [Value Lock](value_lock.md) |
| **Autokey** | Blender keys what you move, across every scene |
| **Timeline** | *Frame Sync* keeps every take on the same frame; *Scene Follow* moves the window with your mouse; *Viewport Preview* plays the shot under the sequencer playhead in a 3D viewport |
| **Variant Live** | The viewport follows the finish you are editing — see [Variant Switch](variant_switch.md) |
| **Diff State** | Objects are coloured by where their values come from — see [Diff State](diff_state.md) |

## :material-swap-horizontal: Some modes take turns

Six pairs cannot both be on. This is on purpose, not a bug — each pair wants the same thing to behave in opposite ways.

| These two | Why only one |
|---|---|
| **Value Lock** and **Autokey** | The lock holds unkeyed values still. Autokey would key every nudge, and a keyed value leaves the lock's care. |
| **Value Lock** and **Rest Mode** | Both guard the same unkeyed values. Switching one on releases the other. |
| **Variant Live** and **Autokey** | A material swap is not something you want keyed. Arming Live switches Autokey off, and gives it back after. |
| **Rest Mode** and **Variant Live** | Both write which part objects are shown. Switching one on releases the other and says so. |
| **Rest Mode** and **Autokey** | A key on another frame would spoil the rest values. |
| **Still Mode** and **Frame Sync** | Still pins the playhead. Frame Sync moves it. Still wins, and Frame Sync waits. |

So a greyed-out mode button is usually another mode holding it, not a fault.

When **Autokey** refuses to switch on, a message tells you why and what to turn off first. For example: "Autokey stays off while Value Lock is on". The same message names Rest State Mode or Variant Live when one of them holds it.

## :material-eye: Seeing which are on

Each active mode draws a coloured pill in the viewport. **Cameras**, Still Mode on **Animation** and the Timeline's **Viewport Preview** draw none. So you can read the file's state with the sidebar closed.

??? tip "Hiding them, and reaching them without the panel"
    With [Show Advanced](../preferences/index.md#show-advanced) on, hide pills under *Preferences ▸ Interface ▸ Overlay ▸ Banner ▸ Content*.

    With Show Advanced on, pin or unpin buttons under *Overlay ▸ Mode Row*. An unpinned mode moves
    into the **Modes** drop-down.

    ++shift+alt+q++ opens the [Mode Pie](pie_menus.md#mode-pie) at your cursor
    with the same switches.
