---
icon: material/monitor-dashboard
---

# Process Monitor

The **Process Monitor** shows what the addon's background processes are doing, live.

Open it when the viewport stutters, a switch feels slow, or a problem report needs a log.

## :material-map-marker: Where to Find It

Monitoring is hidden by default, and so is its setting. To show it:

1. Open **Preferences → Add-ons → Takes for Blender**.
2. Open the **≡** menu right of the **Search** field.
3. Switch on **{{ pref('show_advanced').label }}**.
4. Switch on **{{ pref('show_monitoring').label }}** under **Interface → Panels**.

Then open the panel drop-down, point at **Monitoring** and pick a view. Switch **{{ pref('show_monitoring').label }}** off to hide it again.

**Settings** in the same drop-down opens the add-on preferences.

??? info "The four views"
    | View | Icon | Shows |
    |------|------|-------|
    | **Process Monitor** | F-curve | The live process tree — this page. |
    | **Debug Console** | Console | Recent log lines, filtered by *Preferences > Developer > Topics*. |
    | **VL Switch Profiler** | Time | Per-step timing for the most recent View Layer switch. |
    | **Undo Monitor** | Recover | Every step the add-on takes around a Ctrl+Z, in order. See [Undo-Redo](../preferences/debug.md#undo-redo). |

    The **View Layer Switch Profiler** splits Blender's own recalculation after the switch into **Per Object** and **Per Modifier** groups, with a row for the layer build and count rows for the objects updated. A **Re-warm** group reports the last background re-warm: the layers warmed, the time per layer, and how the run ended.

    One **Monitoring** panel draws all four views. Pick another one in the panel
    drop-down, and it replaces the open view.

    **Which one you want.** Viewport stuttering during scrub: the Process Monitor.
    A slow View Layer switch: the Profiler. A log by hand: turn on
    *Preferences > Developer > Logging > Enable Debug Logging*, reproduce the problem, then copy lines
    from the Debug Console. To send a report, use **Help** → **Report a Problem…**
    instead, see [Getting Help](../getting_started/getting_help.md).

## :material-file-tree: Process Tree Hierarchy

Processes sit in thirteen feature groups. Each group has a master toggle and a chevron to expand it.

The status dot tells you the state: green alive, amber slow, red overheating, grey dead, blue idle. A switched-off process is dimmed.

Click the eye icon on a row to switch that one process off. It stops running until you switch it back on.

??? info "What each group tracks"
    | Group | Tracks |
    |-------|--------|
    | **Core** | View Layer switch, load, undo and redo handlers, cache checks, viewport tool sync. |
    | **UI Sync** | Tree drawing, list syncing, panel redraws. |
    | **Rest State** | View Layer switch hook, autokey mirror, action restore, rest cache, and **Rest Action Watch**, which skips undo and redo. |
    | **Still Mode** | The Still frame lock. |
    | **Cameras** | Camera playhead follow and reset. |
    | **Diff State** | Geometry watch, frame watch, load reset. |
    | **Variant Switch** | Variant defaults, View Layer switch hook. |
    | **Value Lock** | The Value Lock process. |
    | **Batch Render** | Foreground and background render monitoring. |
    | **External Files** | Watching the external files. |
    | **Render Presets** | Forgetting unsaved preset edits on file load. |
    | **Sequencer** | Sequencer frame follow. |
    | **Parent Borrow** | Forgetting borrowed parent state on file load. |

## :material-toggle-switch: Master Toggles

Each group has one master switch. It suspends every process in that group at once, where that is safe.

Use it to silence a whole subsystem without restarting Blender. Switch it back on to restore normal behaviour.

## :material-gesture-tap-button: Row & Group Actions

Every click flips live state — no restart needed.

Click the eye icon on a row{{ ui_mark(1) }} for one process, a group's master switch{{ ui_mark(2) }} for the whole group, or a chevron{{ ui_mark(3) }} to fold a group.

{{ ui_view('monitoring-process', 600, marks=['Adoption Card Stand-Down', ('tks.pm_toggle_feature', 'Core'), ('tks.pm_toggle_group_expand', 'Core'), 'tks.clear_pycache']) }}

??? tip "Modifier clicks"
    | Shortcut | Action |
    |----------|--------|
    | Click a process's eye icon | Toggle that one process on or off. |
    | ++shift++ + click an eye icon | Range-toggle, from the last eye icon you clicked to this one. |
    | ++alt++ + click an eye icon | Invert all — every listed process flips its state. |
    | Click a group master switch | Flip every process in that group together. |
    | ++shift++ + click a chevron | Expand or collapse **all** groups at once. |

    Full list on [Keyboard Shortcuts](../interface/hotkeys.md).

**{{ op('tks.clear_monitor_filters').bl_label }}** switches a monitor's bucket filter and search off. The sidebar next to the list has a trash button{{ ui_mark(4) }}, **{{ op('tks.clear_pycache').bl_label }}**, that deletes the add-on's cached bytecode folders.

??? tip "Bisecting viewport lag"
    Switch groups off one at a time, scrub the timeline after each, and watch the
    heartbeat and exec-time columns. When the stutter disappears, the group you just
    switched off is the culprit. Then click single eye icons to find the exact process.

## :material-cog: Process Monitor Settings { #process-monitor-settings }

Click the small arrow button in the sidebar next to the list. A popup opens with the display options.

**Show Columns** has four checkboxes: **Category**, **Kind**, **Heartbeat** and **Exec Time**. Tick one to show that column.

Select a timer row and the popup adds its name and an **Interval (s)** field. It sets how often the process should tick, from 0 to 60 seconds. The Heartbeat column judges the row's last beat against it. Select a group row and the popup shows the group's name and process count.

## :material-restart: Restart Processes

The **Auto-Restart Watchdog** is on by default. While it is on, dead processes come back on their own, and a plain click on **Restart Processes** does nothing.

To restart by hand, when a row that should be ticking shows no heartbeat:

1. ++alt++-click **Restart Processes** to turn the watchdog off.
2. Click **Restart Processes**. It restarts the timers and tells you how many.
3. ++alt++-click it again to turn the watchdog back on.

While some processes are dead, a red **Restart N Dead** button also appears under the list. It works the same way.

## :material-restore: Undo Monitor

The **Undo Monitor** writes down everything the add-on does around one Ctrl+Z, in order, so you can read a press instead of guessing at it.

Pick **Undo Monitor** under **Monitoring** in the panel drop-down. Press **{{ op('tks.undo_monitor_record').bl_label }}**, then do the undo you want to look at. The header counts the steps on the tape{{ ui_mark(1) }}.

Beside the list stand **{{ op('tks.um_settings_popover').bl_label }}**{{ ui_mark(2) }}, the record button{{ ui_mark(3) }}, the copy button{{ ui_mark(4) }} and the tape file button{{ ui_mark(5) }}.

{{ ui_view('monitoring-undo', 600, marks=['Undo Monitor  (0 steps)', 'tks.um_settings_popover', 'tks.undo_monitor_record', 'tks.undo_monitor_copy', 'tks.um_log_files']) }}

??? info "The step kinds"
    Each row has an icon for its kind. Click the icon, or a button in the bar above the list, to show only that kind. Click it again to show everything.

    | Kind | What the row says |
    |------|-------------------|
    | **Press** | Your keypress reached the add-on. |
    | **Step** | An undo or redo really went out. |
    | **Handler** | A Blender event fired. |
    | **Write** | The add-on changed data. |
    | **Seal** | The add-on closed, or refused to close, an undo step. A refused one is drawn in red. |
    | **Orphan** | A change that never made it into an undo step, so no Ctrl+Z can take it back. Drawn in red. |
    | **State** | A snapshot of what you can see. |

    Writes that still wait for their step are counted in a note beside the bar. The **Detail** column holds the reason behind a step: hover its info icon.

??? info "Buttons beside the list"
    | Button | What it does |
    |--------|--------------|
    | **Undo Monitor Settings** | Sets how many steps to show (25, 50, 75, 100 or all) and whether the Timestamp and Detail columns appear. |
    | **{{ op('tks.undo_monitor_record').bl_label }}** | Starts or stops recording. ++alt++ + click forgets the steps held in memory; the tape file keeps them. |
    | **{{ op('tks.undo_monitor_copy').bl_label }}** | Copies the steps of the open tape to the clipboard, ready for a problem report. |
    | **{{ op('tks.um_log_files').bl_label }}** | Picks the tape file and the session. ++shift++ + click opens the folder. |

    Every step goes into a tape file on disk, so a recording survives a restart. A new recording is added below the last one.
