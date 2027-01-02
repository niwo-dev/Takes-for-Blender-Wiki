---
icon: material/movie-open-play
---

# Video Sequencer

*The take of the scene strip under the playhead, applied as you scrub — so an edit shows what it will actually render.*

## :material-lightbulb-outline: Concept

A scene strip points at a scene, and that scene has [takes](takes.md). Only one take is live at a time, so Blender may render the strip with the wrong one.

Takes closes that gap. While a sequencer is open, the take of the strip under the playhead is applied as you scrub or play. The preview is the edit.

??? info "Why the window changes scene"
    A window shows one scene at a time. Applying a strip's take means putting the
    window on that strip's scene.

    That is why the follow comes with the scene switching described below, rather
    than as a silent background effect.

## :material-view-dashboard-outline: The Sequencer Sidebar

Press ++n++ in the sequencer and open the **Takes** tab.

It names the take this frame stands for, and — when they differ — the one you are actually looking at.

{{ ui_view('sequencer-takes-sequencer-cache-kept-off', 300, marks=['Scene Follow', 'Renders', 'Came from: Shot · ViewLayer']) }}

??? ui-notes "What the numbers mean"
    1. **Timeline** is the mode button. Click it to switch the timeline on or off.
    2. **Renders** shows what this frame will render as.
    3. **Came from** returns you to the scene and view layer you left.

| Row | Meaning |
|-----|---------|
| {{ ui_mark(1) }} **Timeline** | The same mode button the [navigation header](../interface/navigation_panel.md) carries, so you can reach it without leaving the sequencer. Click it to switch the timeline on or off, ++shift++ + click it to pick a mode, ++alt++ + click it for the settings behind them. |
| {{ ui_mark(2) }} **Renders** | The take the strip under the playhead represents: what this frame will render as. |
| **Showing** | The take applied right now. It appears only when it differs from **Renders**. |
| {{ ui_mark(3) }} **Came from** | Returns you to the scene and view layer you were taken from — see [Going back](#going-back). |

??? info "When there is nothing to follow"
    The panel says so: *"Playhead following is off"*, *"No scene strip under the
    playhead"*, or *"This scene has no strips"*.

    That last state keeps the panel — and its
    **{{ op('tks.sequencer_focus_switch').bl_label }}** button — visible on an
    ordinary shot scene. Which is precisely when you want a way over to the edit
    timeline.

## :material-movie-open-star: A Strip's Own Take {: #strips-own-take }

A scene strip can pick one take of its view layer. Two looks of one view layer can then be cut back to back.

1. Select a scene strip and open the **Takes** tab.
2. In the **Strip** box, fill the **Take** field.

Leave **Take** empty and the strip uses the view layer's active take. The playhead applies the strip's take without making it active, so the take list does not change and scrubbing makes no undo steps.

??? info "More on the Strip box"
    - **View Layer** is Blender's own strip field, shown here too. Pick it to cut in a view layer that has no takes.
    - If the strip's take does not exist on the picked view layer, the strip keeps the name and shows it in red: *"Take not found - the active take applies"*.
    - Tick **Overlay** on a strip laid over the shots, like a vignette or a frame. The playhead skips it and applies the strip under it. Without it, the topmost scene strip wins.
    - Renaming a take keeps every strip that picked it.
    - A camera or world you set by hand while a strip's own take is on screen is stored in that take, when your adopt tier is **Take**.

## :material-cursor-default-click: Getting to the Timeline

Using a sequencer takes the window to the scene that owns the strips, because the playhead needs a timeline to follow.

This is the **Scene Follow** mode on the **Timeline** button. Pick it with ++shift++ + click on that button, in the sequencer sidebar or in the [navigation header](../interface/navigation_panel.md).

Which gestures do the switching is yours to choose. ++alt++ + click the **Timeline** button, or open [Preferences ▸ Workflow ▸ Automations](../preferences/workflow.md). Both show the same settings.

??? info "The five gestures"
    | Rung | Fires on |
    |------|----------|
    | **Hover** | The mouse entering a sequencer. The most eager — it acts before you press anything, which is what makes dragging the scrub bar work straight away. |
    | **Click** | Clicking inside a sequencer. The most deliberate. |
    | **Play** | Pressing play with the mouse over a sequencer. |
    | **Playhead** | Clicking or dragging the playhead itself. |
    | **Arrows** | Stepping the frame with the arrow keys over a sequencer. |

    **They are a ladder, not five separate doors.** Hover fires before any press,
    so the rungs below it only get a turn when it is switched off. If you want
    clicking to be the trigger, turn Hover off.

**{{ op('tks.sequencer_focus_switch').bl_label }}** makes the same trip by hand, for when every automatic rung is off.

## :material-television-play: Viewport Preview {: #viewport-preview }

**Viewport Preview** is the third mode on the **Timeline** button. The sequencer keeps the edit and plays its sound. The largest 3D viewport shows the shot under the playhead, in camera view, with its scene, view layer and take.

The viewport runs at the shot's own frame and cuts on the edit's frames. Pick the mode with ++shift++ + click on the **Timeline** button, or in the **Mode** pie. To make it the plain click, turn on [Show Advanced](../preferences/index.md#show-advanced). Then set **Timeline** under **Click Turns On** in *Preferences ▸ Interface ▸ Overlay ▸ Mode Row*.

While it runs, the sequencer's own preview and the 3D viewport's overlays are off. Stopping the mode puts the window, the sequencer and the 3D view back.

??? info "What it needs and what it cannot do"
    - An edit with scene strips, and a 3D viewport in the window. Without them the mode refuses and changes nothing. The message asks you to show the scene with the Scene strips first, or says it needs a 3D viewport in this window.
    - A strip with speed changes (retiming) is not moved by the preview.
    - A gap between strips holds the last shot.
    - It leaves the sequencer's timeline in place and takes away only the picture above it.
    - A plain click on the **Timeline** button stops the mode.

## :material-keyboard-return: Going back {: #going-back }

The **Came from** button in the sidebar returns the window to the scene *and view layer* it was taken from. So you land on the take you left.

The return can also happen by itself, but it is **off by default**.

??? info "Turning the automatic return on"
    Tick **Back To The Viewport**. It sits with the other Scene Follow settings:
    ++alt++ + click the **Timeline** button, or open
    [Preferences ▸ Workflow ▸ Automations](../preferences/workflow.md).

    With both halves on, the window follows your mouse between the two editors —
    sequencer, viewport, sequencer — and every crossing runs a full cascade. On two
    monitors that may be exactly right; it is not something handed to you unasked.

    Its own ladder has only two rungs, **Hover** and **Click**. A viewport has no
    playhead, so Play and Playhead have no meaning on the way back.

## :material-database-off: The Frame Cache

The sequencer caches rendered frames. A stored frame keeps the take it was rendered *with*, so it can show an old camera, animation or material — which looks exactly like the follow being broken.

**{{ op('tks.sequencer_cache_off').bl_label }}** turns the cache off for that timeline and invalidates what is already stored. A preference does it for you automatically.

??? warning "If you leave the cache on"
    The sidebar warns you instead that a strip can show an old camera,
    animation or material briefly.

## :material-cog: Preferences

All of these live in [Preferences ▸ Workflow ▸ Automations](../preferences/workflow.md).

??? info "The settings"
    | Setting | Default | What it does |
    |---------|---------|--------------|
    | **{{ pref('sequencer_follow_enabled').label }}** | On | Apply the take of the strip under the playhead while a sequencer is open. |
    | **To The Sequencer** | On | Let using a sequencer move the window to the scene that owns the strips. |
    | **{{ pref('sequencer_autoswitch_hover').label }}**, **{{ pref('sequencer_autoswitch_click').label }}**, **{{ pref('sequencer_autoswitch_scrub').label }}**, **{{ pref('sequencer_autoswitch_play').label }}**, **{{ pref('sequencer_autoswitch_arrows').label }}** | all on | Which gestures do that — the ladder above. |
    | **Back To The Viewport** | Off | Return to the previous scene by itself when the mouse enters a 3D viewport. |
    | **{{ pref('sequencer_back_hover').label }}**, **{{ pref('sequencer_back_click').label }}** | Hover on | Which gestures bring you back. |
    | **{{ pref('sequencer_cache_off').label }}** | On | Keep the frame cache off on a timeline the follow drives. |

??? note "A scene with no strips is not an edit timeline"
    Opening a sequencer on a shot scene that holds no strips does not make it one.
    The follow stays quiet, and the sidebar offers the way over to the real
    timeline instead.
