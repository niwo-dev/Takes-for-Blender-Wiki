---
icon: material/bug
---

# Developer Tab

*Problem reports, logging, per-topic filters, and developer utilities.*

## :material-lifebuoy: Support { #support }

Open the **≡** menu right of the **Search** field and choose **Developer**.

The **Support** sub-tab opens first. Press **Report a Problem…** there, or choose **Help** → **Report a Problem…** in Blender's top bar.

While a report is open, a box under the button says where it opened.

{{ ui_view('prefs-debug-support', 700, marks=['Report a Problem…', 'Something not working? Send a report to the developer.', 'Ask to Report Problems', '30']) }}

??? ui-notes "What the numbers mean"
    1. **Report a Problem…** sends us what happened, step by step.
    2. **The box above the button** lists the steps of the report.
    3. **{{ pref('ask_report_on_trouble').label }}** shows a notice when Takes noticed a problem.
    4. **{{ pref('sent_reports_keep_days').label }}** sets how many days a sent report's copy stays.

Nothing is sent until you press Send in your mail program. Reports go only to support@niwo.eu.

The problem notice in the System warnings has a shorter way: **Send…**. It opens a report with no steps, already filled with what Takes found.

<!-- The notice's button reads "Send…" and runs {{ op('tks.support_report_quick').bl_label }}. -->

??? info "The short report behind Send…"
    It shows what Takes found and the files that go into the email. Tick the agreement, then press **Send by Email**. **Cancel** closes it without sending.

| Setting | What it does |
|---------|--------------|
| **Report a Problem…** | Opens the problem report: three questions, the topic, a recording of the problem, a look for crash logs, the files, then the email. |
| {{ ui_mark(3) }} **{{ pref('ask_report_on_trouble').label }}** | Shows a problem notice in the System warnings when Takes noticed a crash, a Blender that did not close normally, or errors of its own. It asks once. The notice never opens a report by itself. |
| **{{ pref('trouble_pause_days_short').label }}** | How many days the shorter **Don't Ask** pause lasts, in the notice's arrow menu. The default is 3. |
| **{{ pref('trouble_pause_days_long').label }}** | How many days the longer **Don't Ask** pause lasts, in the same menu. The default is 7. |
| {{ ui_mark(4) }} **{{ pref('sent_reports_keep_days').label }}** | How many days a copy of a sent report stays in **Sent Reports**. The default is 30, from 1 to 365. At most 20 reports are kept. |

While you check the files, each one has a tick box beside its name. Untick a file to leave it out of the report. When the problem notice asks you once, **Turn On** shows it from then on and **No Thanks** leaves it off. **{{ pref('ask_report_on_trouble').label }}** changes that later.

??? info "Sent Reports: the list of what you sent"
    - Each line shows the date, the topic and a short text. The folder button, **{{ op('tks.support_sent_open').bl_label }}**, opens the report's folder with the email text and the zip.
    - A report is listed when your mail program opened with it.
    - Tick reports and press **Remove Selected**, or press **Remove All Reports**. **Remove All Reports** always asks first.
    - Removing a report deletes only the copy on your computer. The developer keeps the email.

    <!-- Both remove buttons run {{ op('tks.support_sent_remove').bl_label }}; each carries its own name, so no page text shows that label. -->

??? info "Where the report opens"
    - From Preferences, or anywhere outside a Takes window, it opens in the 3D View sidebar on the Takes tab.
    - Pressed in a Takes window, it opens in that window.
    - If you hide the Takes tab from the sidebar in your preferences, it opens in a Takes window.

??? info "What the report does with logging"
    - The topic you pick decides which parts of Takes log in detail while you record the problem.
    - Your saved log settings below are not changed. When the recording ends, logging is as before.
    - The notice's **Details** fold lists what Takes found. Takes only looks on this computer.

    Every step is on [Getting Help](../getting_started/getting_help.md).

## :material-flask-outline: Experimental { #experimental }

This sub-tab lists features that do not fully work yet. Each one has its own switch, and every switch is off at the start.

A switch only shows or hides the feature. It never changes your saved data or your renders. A flask icon marks a feature you switched on.

| Setting | What it does |
|---------|--------------|
| **{{ pref('experimental_camera_rule').label }}** | Shows the **Rule** field in the camera popover of a take, a scene group and a view layer group. The rule is only saved there. It does not change the camera or its preset yet. |

??? info "A Rule field shows although the switch is off"
    That take or group already holds a rule. The field stays, so you can see the rule and clear it.

<!-- Alias anchor. Ten Developer-tab controls in the add-on wire their
     right-click Online Manual at `preferences/debug/#settings`, but this
     section is called Logging, which is the better name and stays. The
     alias makes those ten links land here instead of the page top. Remove
     it once wire_assignments.json points at #logging. -->
<a id="settings"></a>

## :material-tune: Logging

**Logging**, **Topics**, **Undo-Redo** and **Utilities** are hidden at first. To see them, switch on [Show Advanced](index.md#show-advanced) in the **≡** menu.

Everything here starts off. Turn on **Enable Debug Logging** first — the groups below appear only then.

Errors are the exception: they are always written to the log, even with logging off. Under **Enable Debug Logging** a red line counts them ("3 errors since start"). It stays hidden at zero. An error that repeats from the same place is written once every 2 seconds.

| Setting | What it does |
|---------|--------------|
| **Enable Debug Logging** | The master switch. |
| *File* → **Folder**, **File Name** | Where the log goes. Leave both empty and the panel prints the default path. A day's log stops at 20 MB per file and goes on in a numbered part; the five newest parts stay. |
| *Console* → **Print to Console** | Echo the same lines into Blender's System Console. |
| *Console* → **Levels** | Which severities reach the log: **Debug**, **Info**, **Warning**. Errors always do. |
| *Tools* → **Export Debug Log** | Saves a copy of the log to send on. A problem report collects the log for you. |

## :material-format-list-checkbox: Topics

A **topic** is one debugging session, named after the symptom you would report — take switching, batch render, variant switch. A **subtopic** is one stage inside it.

Turn on only the topics you are chasing. Logging everything buries the lines that matter. A problem report picks its own topics while it records, so you do not need this tab for it.

Expand a topic's chevron to reach its subtopics. **All Topics** and **All Subtopics** at the top flip the whole list at once.

??? info "All thirteen topics, and the modifier clicks"
    | Topic | Subtopics |
    |-------|-----------|
    | **SWITCH** (Take & Cascade) | Take Switch, Cascade Overrides, Group Processing, List Sync, Preload |
    | **ANIM** (Actions & Slots) | Slot Processing, Action Assignment |
    | **REST** (Rest & Still) | Rest State, Still / Animation Mode |
    | **VARIANT** (Variant Switch) | Variant Switch, Material Swap |
    | **RENDER** (Batch Render) | Background Process, Path Logic, Write Logic, Progress & ETA, Render Versions |
    | **PRESET** (Render Presets) | Cascade, Cascade Sync, Clear Rule, Resolve, Rule Changed, Rule Switch, Tier Write, Color Management, Preset Engine |
    | **NAMING** (Names & Tokens) | Smart Renaming, Datablock Renames, Token Engine |
    | **TAGS** (Tag Library) | Move Operations, Group Processing, Tag Integration |
    | **STORE** (Take Data & Snapshots) | Snapshot, Pointer Healing, Bookmarks |
    | **UI** (Interface) | Tree Drawing, Tree Syncing, Panel Drawing, Popovers Logic, Inspector, Hotkeys / Keymaps, Watchlist |
    | **OPS** (Operator Trace) | Operator Runs, Groups |
    | **CAMERA** (Cameras) | Camera Locks |
    | **SYSTEM** (Lifecycle & Background) | Init / Reloads, Add-on Preferences, Undo Handlers, Process Monitor, AI Facade, Event Bus, Providers, Cache Registry, Viewport Sync |

    | Shortcut | Action |
    |----------|--------|
    | ++shift++ + click a topic checkbox | Turn on every subtopic in that topic. |
    | ++alt++ + click a topic checkbox | Invert that topic's subtopics. |
    | ++shift++ + click a chevron | Expand or collapse every topic. |

## :material-text-box-search: Debug-Log Monitor

**Debug Console**, under **Monitoring** in the panel drop-down ([Process Monitor](../features/process_monitor.md)), shows a live monitor. It reads the log into a scrollable list, so you can watch events without leaving Blender.

**Monitoring** is hidden at first. Switch on [Show Advanced](index.md#show-advanced), then **{{ pref('show_monitoring').label }}** under *Preferences > Interface > Panels*.

| Button | What it does |
| -------- | -------------- |
| **Refresh Log** | Reloads the latest entries, up to the *Show Lines* limit. ++alt++ + click starts auto-refresh, which re-reads on a timer. With logging off it only reports *"Enable debug logging first"*. |
| **Log Files** | Picks which log file to show. ++shift++ + click opens the log folder in your file browser instead. |
| **{{ op('tks.dm_copy').bl_label }}** | Copies the shown log lines to the clipboard, including the ones the panel is too short to show. |

## :material-undo-variant: Undo-Redo

This sub-tab lists the strategies that keep take switching, the cascade and Rest State consistent across undo and redo.

Each has its own toggle. Leave them on unless you are debugging the recovery system itself.

??? warning "What they do, and why seven are locked"
    One example: they suppress phantom *Takes Auto-Merge* steps, so one gesture
    costs one undo.

    The seven **Required** core strategies sit behind an unlock toggle.
    Switching them off causes known
    bugs: phantom auto-merge steps on every undo, the cascade clearing actions
    mid-undo, or rest-state snaps overwriting the transforms Blender just restored.

**One Keyframe, One Ctrl+Z** runs the take's share of a keyframe inside Blender's own move, rotate, scale and keying keys. So one keyframe costs one undo.

??? info "The keymap entries"
    In the Keymap editor they appear as **{{ op('tks.key_move').bl_label }}**, **{{ op('tks.key_rotate').bl_label }}**, **{{ op('tks.key_scale').bl_label }}**, **{{ op('tks.key_insert').bl_label }}**, **{{ op('tks.key_insert_button').bl_label }}**, **{{ op('tks.key_insert_dopesheet').bl_label }}**, **{{ op('tks.key_insert_graph').bl_label }}**, **{{ op('tks.key_delete').bl_label }}**, **{{ op('tks.key_delete_button').bl_label }}**, **{{ op('tks.key_delete_dopesheet').bl_label }}**, **{{ op('tks.key_delete_graph').bl_label }}**, **{{ op('tks.key_clear_button').bl_label }}**, **{{ op('tks.catch_rest').bl_label }}**, **{{ op('tks.settle_gesture').bl_label }}**.
    Switch the switch off and Blender's own keys take over again.

Each strategy row carries an **[i]** icon. Hover it and the tooltip, **{{ op('tks.pref_help').bl_label }}**, shows that setting's own description.

??? info "Undo Monitor"
    The Undo Monitor lists one undo press as a tape of steps, so a press can
    be read instead of guessed at. Pick it under **Monitoring** in the panel
    drop-down ([Process Monitor](../features/process_monitor.md)).

    **Monitoring** is hidden at first. Switch on
    [Show Advanced](index.md#show-advanced), then
    **{{ pref('show_monitoring').label }}** under
    *Preferences > Interface > Panels*.

    | Button | What it does |
    |---|---|
    | **{{ op('tks.undo_monitor_record').bl_label }}** | Starts and stops recording. Every step goes to a tape file on disk, so a recording survives a restart. ++alt++ + click clears the steps in the list; the tape file keeps them. |
    | **{{ op('tks.undo_monitor_copy').bl_label }}** | Copies the whole tape to the clipboard, including the steps the panel is too short to show. |
    | **{{ op('tks.um_log_files').bl_label }}** | Picks which tape file and which session to show. ++shift++ + click opens the folder in your file browser. |

## :material-toy-brick: Utilities

Developer helpers on their own sub-tab — right now, the Icon Sheet.

### :material-emoticon-outline: Icon Sheet

**Open Icon Sheet** shows every built-in Blender icon. Browse by category, or type in the **search** field and matches highlight in place. Click an icon to copy its name. A **Recent** tab keeps your last picks.

??? tip "Binding a shortcut, and the second way in"
    The Icon Sheet opens on ++ctrl+shift+alt+i++ out of the box. Rebind it with the
    rebind widget next to the button on this sub-tab.

    The same sheet backs the custom-token **category icon picker**. Opened that
    way it starts on the tab of the icon the category already uses, and its
    *Current* row gets a copy button.

## :material-format-list-checks: Every Developer Switch

Everything on the Developer tab, in one place. These are diagnostic switches: leave them alone unless you are chasing a problem.

??? info "Every developer switch"
    | Setting | What it does |
    | --- | --- |
    | **ANIM (Actions & Slots)** | Actions and slots: what gets assigned, and to whom |
    | **{{ pref('ask_report_on_trouble').label }}** | Show the problem notice in the System warnings when Takes noticed a problem. Takes only looks on this computer; nothing is sent by itself |
    | **{{ pref('experimental_camera_rule').label }}** | Show the Rule field for cameras on takes and groups. The rule is only saved there; it does not change the camera or its preset yet |
    | **CAMERA (Cameras)** | Camera locks |
    | **Cascade-Token Boundary Refire** | Re-fire the unified View Layer switch snap path when undo/redo crosses a forward cascade boundary (tracked via `scene[{scenegroup}]`). Disabling this leaves the state after an undo that crosses view layers at stale rest-cache values |
    | **Data-block Renames** | Only the renames: which data-block was renamed, and to what |
    | **{{ pref('sent_reports_keep_days').label }}** | How many days a copy of a sent report stays in Sent Reports |
    | **Mutation Queue Recovery Windows** | Gate `bpy.ops.ed.undo_push('Takes Auto-Merge')` from the mutation queue during post-undo, View Layer switch, and autokey settling periods. Disabling this re-introduces phantom 'Takes Auto-Merge' undo steps — every Ctrl+Z forces 5–8 extra presses to walk past the cascade chain reactions |
    | **NAMING (Names & Tokens)** | Smart names and the tokens they resolve from |
    | **One Keyframe, One Ctrl+Z** | Run the take's share of a keyframe inside your own G and I, so one keyframe costs one Ctrl+Z. Off: the add-on does its part a moment later in a step of its own, and a keyframe can cost two presses. Switch off if another add-on needs G or I for itself |
    | **OPS (Operator Trace)** | A trace line for each operator as it runs |
    | **PRESET (Render Presets)** | Render presets: which tier answered, and what it wrote |
    | **REST (Rest & Still)** | Rest State and Still Mode |
    | **Rest-State Snap Suppression** | Block rest-state snap-back during the 1 s post-undo grace window. Disabling this lets the snap path overwrite Blender's restored unkeyed transforms during the cascade settling period |
    | **Skip ACTION in Post-Undo Cascade** | Pass `skip_action=True` to `apply_overrides` in the post-undo deferred cascade. Disabling this lets the cascade read the empty cascade tier at Blender's intermediate snapshot and clear the action that was just restored — the watched object loses its action on every Ctrl+Z |
    | **Skip Camera-Clear in Post-Undo Cascade** | After an undo, keep the scene's camera even if the tree has none assigned, including one you picked yourself outside the tree |
    | **Skip Compositor Clear After Undo** | Pass `skip_compositor_clear=True` to `apply_overrides` in the post-undo deferred cascade. Without it, undoing back to a state where no compositor is assigned in the cascade tree wipes the scene's node group — even if the user had assigned it outside the tree. Independent of `compositor_unassigned_mode`, which governs normal (non-undo) cascade runs |
    | **Skip World-Clear in Post-Undo Cascade** | After an undo, keep the scene's World even if the tree has none assigned, including one you assigned yourself outside the tree |
    | **STORE (Take Data & Snapshots)** | Take data, snapshots and bookmarks |
    | **SWITCH (Take & Cascade)** | Take switching and the cascade that follows it |
    | **SYSTEM (Lifecycle & Background)** | Startup, preferences, undo handlers and background work |
    | **TAGS (Tag Library)** | The tag library: grouping and moves |
    | **Unlock Advanced Undo Overrides** | Unlock the seven required core strategies for editing. Disabling any of them causes known bugs (phantom undo steps, cascade tier loss, snap overwriting undo). Use only for diagnosing conflicts with other add-ons or recovering from an undo-related crash |
    | **VARIANT (Variant Switch)** | Variant switching and material swaps |
