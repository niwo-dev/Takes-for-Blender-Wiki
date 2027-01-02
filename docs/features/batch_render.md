---
icon: material/play-box-multiple
description: "Batch render every shot and variant in Blender in one go, in the foreground or in the background."
---

# Batch Render

Batch rendering for Blender: render every shot and variant in one go. Each view layer brings its own camera, world, action, presets and variant from the [cascade](cascade.md).

## :material-shape: Render Modes

Pick **Render Mode** at the bottom of the [render menu](#the-render-menu).

**In Blender — you wait** locks Blender while it renders. **In Background — keep working** renders headlessly. Under **Other**, the row **Active Layer Only** renders just the active View Layer.

??? info "What each mode does"
    **In Blender (Foreground).** You see the render window and live progress, but
    Blender is locked. Every scope row except **Active Layer Only** runs
    **{{ op('tks.batch_render').bl_label }}**. Progress shows per View Layer with
    status indicators. Press ++esc++ to cancel. Diff State switches off while it
    runs, and the states that were on come back afterwards.

    **In Background.** The .blend is saved once, one queue file is written, and a
    single headless Blender works through every queued View Layer. There is no
    per-layer startup cost, so large queues finish quicker. The
    [F12 Render Pie](pie_menus.md#f12-render-pie) background scopes route the same way.

    - The tree updates as each View Layer completes.
    - A sound plays when all tasks finish.
    - The sidebar render button greys out and an **X** appears below it (**{{ op('tks.batch_render_bg_cancel').bl_label }}**), so you can cancel without leaving the sidebar. ++alt++-click the **X** to force a reset when a run died and left the panel locked.

    **Active Layer Only.** A row under *Other*, not a mode. It always renders in
    Blender, also with **In Background** picked. Good for a quick spot-check. You can also
    ++ctrl++-click a View Layer's render-toggle icon. The file must be saved first.

### :material-menu-down: The Render Menu

The queue sidebar carries one render button (:material-export:). It opens a menu of scopes — *what* to render — under **Selected Layers**, **All Layers** and **Other**.

Every scope row runs in the selected mode, except two. **Active Layer Only** always renders in Blender. **Calibrate Render Times** always runs in the background. While a render runs, the render button is greyed out. An **X** appears below it to cancel.

{{ ui_view('render-menu-one-take', marks=['SELECTED LAYERS', 'ALL LAYERS', 'OTHER', 'RENDER MODE']) }}

??? ui-notes "What the numbers mean"
    1. **Selected Layers** renders View Layers whose render toggle is on.
    2. **All Layers** renders View Layers whatever their render toggle says.
    3. **Other** holds the active layer, resume, retry and calibrate rows.
    4. **Render Mode** decides whether you wait or keep working.

??? info "Every scope row"
    | Category | Row | What it renders |
    |----------|-----|-----------------|
    | **Selected Layers** | **This Scene** | Every render-toggle-enabled View Layer in the current scene. |
    | | **All Scenes** | Every render-toggle-enabled View Layer across every scene. |
    | | **Select Scene** | Choose a scene (with a *Search scenes…* option) and render its enabled View Layers. |
    | | **Select Tag** | Choose a [tag](tags.md) and render only the View Layers carrying it. Each entry shows how many layers it would render. |
    | **All Layers** | **This Scene** | Every View Layer in the current scene, whatever its render-toggle. |
    | | **All Scenes** | Every View Layer in every scene, whatever its render-toggle. |
    | | **Select Scene** | Choose a scene and force-render all of its View Layers. |
    | | **Select Tag** | Force-render every View Layer carrying the chosen tag. |
    | **Other** | **Active Layer Only** | Just the active View Layer. |
    | | **Resume — Skip Done** | Enabled View Layers across all scenes, skipping ones that already finished. |
    | | **Retry Failed** | Only View Layers whose last attempt failed. |
    | | **{{ op('tks.calibrate_render_times').bl_label }}** | Test-render the queue to get [time estimates](#calibrate-render-times). |

    The same dispatcher powers the [F12 Render Pie](pie_menus.md#f12-render-pie),
    so anything you assign to a pie slot maps to one of these rows.

## :material-format-list-checkbox: Render Queue

The queue lists every View Layer with a status: **Pending**, **Rendering**, **Post**, **Saving**, **Done**, **Failed** or **Cancelled**. Its time estimate stands beside it.

{{ ui_view('batch-render-batch-queue-default', 600, marks=['0/4 Layers  |  ETA: — + 4 unknown', '0.00 %', ('4', '|'), ('Pending', 'Scene  /  ViewLayer'), ('—', 'Scene  /  ViewLayer')]) }}

??? ui-notes "What the numbers mean"
    1. **The header** counts the finished layers and estimates the time.
    2. **The bar** fills as the batch runs.
    3. **The counts** show how many layers have each status.
    4. **The status** says where this View Layer stands in the queue.
    5. **The time estimate** for this View Layer stands beside its status.

Above the list it reports how many view layers it will **skip for a missing camera**. Fix those from the [Camera needed](cascade.md#needed-rows) row first.

??? info "What each status means"
    | Status | Meaning |
    |--------|---------|
    | **Pending** | Waiting to be rendered. |
    | **Rendering** | Being processed right now. |
    | **Post** | Frames are done. Takes is finishing the last steps. |
    | **Saving** | Writing the output file to disk. |
    | **Done** | Finished successfully. |
    | **Failed** | Something went wrong — hover for details. |
    | **Cancelled** | Skipped because the batch was cancelled. |

    A take whose compositor has no output node, or whose output preset fails,
    does not render. Its row shows **Failed**, and hovering it names the step
    (for example "'Name' has no output node").

    A view layer with no camera anywhere in its cascade cannot render. Finding that out
    after a long queue has run is the failure the skip warning heads off.

    A take still waiting with a faulty output path shows **Invalid Path** in red. Click it to open [Output Path Faults](../interface/navigation_panel.md#output-path-faults). A render click that a fault blocks opens the same list, with no pop-up.

### :material-view-column: Queue Columns

Click the arrow button beside the list to open **{{ op('tks.render_queue_settings').bl_label }}**. There you choose which info columns show beside each row.

Each row shows the view layer's **Output Name**: the file name its tokens resolve to. On a faulty path it turns red and keeps the unfilled name.

??? info "The three sub-controls"
    - **Icons** — turn individual columns on or off. At least two must stay
      visible, so the overflow indicator still means something.
    - **Pin Outside Collapse** — pin icons so they always draw, even when the
      queue auto-collapses on a narrow panel.
    - **Collapse** — *Dynamic* collapses below the **Min Width** value,
      *Always* collapses all the time.

### :material-briefcase-outline: Render Jobs

The **Render Jobs** popover tracks render jobs on disk. Press {{ keys('tks.render_jobs_popover') }} to open it. It opens at your mouse pointer, so it appears where you clicked.

{{ ui_view('render-jobs-queue', marks=['tks.render_jobs_rescan', ('FILE_FOLDER', 'ViewLayer'), ('Scene_ViewLayer_0001', 'ViewLayer'), ('—', 'Render Jobs'), '— + 4 unknown', ('RENDER_ANIMATION', 'ViewLayer'), 'tks.show_external_files']) }}

??? ui-notes "What the numbers mean"
    1. **Rescan Disk** finds frames from a render farm, another machine or a resumed batch.
    2. **The folder icon** shows the output folder of this layer when you hover it.
    3. **Output Name** is the resolved file name of this layer.
    4. **Time spent** always stands beside the total bar.
    5. **Time left** always stands there too. Before a batch, hover it for the likely range.
    6. **The type icon** shows the type of each job. Hover it to read it.
    7. **The broken-chain button** opens External Files to find missing files.

Each row has a **View Layer** column. A layer with a faulty output path reads **Invalid Path** in red, and a click opens [Output Path Faults](../interface/navigation_panel.md#output-path-faults).

When no view layer is enabled for rendering, a boxed note says so.

A job that wrote a log shows a text icon in its row. It runs **{{ op('tks.render_job_open_log').bl_label }}** and opens the log file of that job: the settings it rendered with, how it ended and, for a failure, the reason. The **Job Log** setting in [Preferences ▸ Workflow](../preferences/workflow.md) picks which jobs write one: **Off**, **Failed Jobs** (the default) or **All Jobs**. A job whose output path is faulty says so instead of opening a log. When no log exists yet, Takes says that.

The broken-chain button in the header opens [External Files](external_files.md), to find files this project is missing.

??? info "Group by Scene"
    The **Group by Scene** button in the header switches the list. On, the scenes sit on the left and the jobs of the chosen scene on the right. Off, every job of every scene is in one list. **Start View** in Preferences → Workflow → **Render Jobs Popover** picks how the popover opens: **Per Scene** or **All Scenes**.

??? tip "Resizing the popover"
    Blender popups cannot resize while open. So drag the **corner grip** at the
    bottom right, which runs
    **{{ op('tks.render_jobs_drag_resize').bl_label }}**: drag left or right and
    the candidate width appears in the status bar, click to apply and reopen at
    that size, right-click or ++esc++ to cancel. The width is saved in the
    preferences and used every time you open it again.

## :material-timer-cog: Calibrate Render Times

Open the render menu and click **Calibrate Render Times** under **Other**. It measures how long each queued take needs, before you commit to a real batch.

It test-renders in the background, so you keep working. It is quick: nine pictures took about 30 seconds in our test. The queue header counts the seconds of the take it works on. Save your file first.

Click it again or press ++esc++ to stop. The times it found so far stay.

You need it once. After that, the estimate follows a new size, frame range, sample count or noise limit, and learns from every real render. Run it again when the scene itself got much heavier or lighter, or when you open the file on another computer.

??? info "When you open the file on another computer"
    The measured times are saved in your file, and Takes knows which computer they come
    from. Another computer is faster or slower, so its times need a correction.

    - **At first** you see the times of the other computer as they are.
    - **After one calibration or one render on yours**, Takes compares the two computers and
      corrects the takes you have not measured yet.
    - **Back on the first computer** you see its own times again. Nothing is lost.

    The best way is to calibrate the whole queue once. If you measure only one light take,
    a much heavier one can still show half its real time, or less.

    The graphics card and the processor count as two computers. When you switch the Cycles
    device, each keeps its own times.

    In a file from an older version of Takes, the times do not say where they were measured.
    Calibrate it once.

??? info "How the estimate is made"
    1. A second Blender starts in the background — your session stays interactive.
    2. Each queued take is set up as the batch will render it: its settings, camera,
       frames and render preset.
    3. The first two takes are tested in more than one size. Takes learns from them how
       the time grows with the image.
    4. A later take that is like them gets one small test. Its full time is worked out.
    5. An animation with quick frames is tested as one short film, any other animation
       at three places of its range.
    6. The result shows in the take's row as soon as its test is done.

    The first real render of a take also corrects the worked-out times of the takes that
    are like it.

### :material-clock-outline: How Accurate Is the Time Estimate? { #read-the-time-estimate }

Expect a batch to finish within about 10 % of the estimate. In our tests it was about 5 % off on average.

| What we rendered | What Takes knew before | How far off |
|---|---|---|
| **Pictures, Cycles** | | |
| 3 pictures | Calibrated | 5 – 8 % too long |
| 3 pictures | Rendered once before | 0 – 5 % too long |
| 8 pictures | Calibrated, and a similar one rendered | 4 % too long |
| 9 pictures | Rendered once before | 1 % too long |
| 7 pictures | Only 2 of them rendered before | 6 % too long |
| 4 heavy pictures | Calibrated, and a similar one rendered | 10 % too short |
| 5 heavy pictures | Rendered once before | 6 % too short |
| **Pictures, EEVEE** | | |
| 4 pictures | Calibrated, and a similar one rendered | 6 % too long |
| 5 pictures | Rendered once before | 3 % too long |
| **Animation, Cycles** | | |
| 1 shot, 12 frames | Calibrated | 2 % too long |
| 3 shots, 12 frames each | Calibrated, and another one rendered | 6 % too short |
| 4 shots, 12 frames each | Rendered once before | 6 % too short |
| **Animation, EEVEE** | | |
| 1 shot, 29 frames | Rendered once before | 1 % too long |
| **In Blender, you wait** | | |
| 3 pictures | Calibrated | 7 – 10 % too long |
| 3 pictures | Rendered once before | 2 % too long |
| 4 shots, 3 frames each | Calibrated | 3 – 7 % too long |
| 4 shots, 12 frames each | Rendered once before | 0 – 3 % too short |
| 1 shot, 10 frames | Calibrated | 3 % too long |

??? info "When you change a setting after Calibrate"
    The estimate follows the change. No new test is needed.

    | What we changed | How far off |
    |---|---|
    | Sample count | 2 – 5 % |
    | Noise limit | 2 – 8 % |
    | Image size | 2 – 12 % |
    | Frame range or step | 4 % |

    One change needs a new test: when you switch **Noise Threshold** on or off in the
    Cycles settings, the take shows a dash until you calibrate or render it again.

??? info "How we tested"
    Most batches took 10 to 70 seconds, the longest about two minutes. We tested in December 2026 with Blender 5.3
    on Windows 11 and an NVIDIA RTX A5000 laptop graphics card, on a quiet computer.
    Your numbers depend on your computer and your scenes.

    A computer is not always equally fast. The two Cycles shots took 55 seconds in one
    run and 82 seconds in another, with the same settings. No estimate can know that.

??? info "What the time in the queue header means"
    Before a batch you see the best guess and the likely range, for example
    **~20m 50s (15m – 30m)**. A render is never exactly as fast as the last one,
    because other programs use the computer too.

    Takes learns from every finished render, so you often need no calibration at all.
    A take nothing was measured for shows a dash, and the total counts it as
    **unknown**.

??? note "When the time is far off"
    - A new take borrows its time from another take of the scene. If that one is much
      heavier or lighter, the guess is off. Calibrate the queue, or render it once.
    - The estimate already counts the start of a background Blender and its slow first
      render. On a slow computer, or with a very big file, the start takes longer.
    - Other programs that use the computer slow the render down.

    While a batch runs, the time left corrects itself with every finished take, and in
    an animation with every finished frame.

## :material-checkbox-multiple-marked-outline: What Gets Rendered

Every View Layer whose **render-toggle** icon is on. Which row is active or selected does not matter — that drives editing, not rendering.

Click the render icon next to a View Layer row to toggle it.

??? tip "Modifier clicks and render order"
    - ++shift++ + click — toggle the View Layers of the same group at once. On a Scene or group icon, only the rows of that level toggle.
    - Use the **All Layers** rows of the render menu to render every View Layer. Only **Resume — Skip Done** skips finished ones.

    **Render order.** The batch follows the tree order you see, top to bottom —
    not Blender's own scene and View Layer order.

Before a batch or a ++ctrl++-click render starts, Takes warns you about takes that would not render as you expect. A warning never stops the render.

??? info "The warnings before a render"
    - **No world or no compositor.** A line counts the takes that render with no world or no compositor, because nothing sets one.
    - **Preset settings of an earlier take.** A line counts the takes that keep the preset settings an earlier take left in a slot, because nothing sets their own.
    - **Rest Mode.** The render ignores it, and each take renders its own action.
    - **Parent Borrow.** The render ignores it, and each take renders its own action.
    - **Value Lock in Soft mode.** Temporary changes do not render, and each take renders its own values. You see this line only when Value Lock would hold something. Hard mode gets no line.

## :material-export: Output

Output paths come from the [Smart Output](smart_output.md) token system, so every view layer names its own file.

A batch will not start while an output field is red. A prompt names each take, field and reason. If several takes would write to the same file, the batch warns you with an example path and still starts.

The **Folder** and **File Name** rows carry the same ▾ dropdown as the Properties Output panel: **Build Syntax**, an **Insert Token** quick-pick, and **Clear Last Token** or **Clear All**.

### :material-file-refresh: Detect Version From Disk

With **Render Versioning** and **Smart Output** on, the Output panel has a closed **Version** part. Open it to see the **Version** field and its refresh button (:material-file-refresh:). Your path reads it through the `[rev]` token.

Click it to scan the output folder and set **Version** one past the highest found. Your next batch continues the sequence instead of overwriting older renders.

??? info "What the scan looks at"
    It checks versioned folder names *and* versioned file names, and picks the
    highest across both. The token can sit in either place.

    If nothing matches, it leaves the value alone and reports *No existing
    versions found on disk*. Otherwise it reports which version it continues from
    and the highest it saw.

??? tip "When to use it"
    Reach for this after copying a project, pulling renders off a render farm, or
    picking up work where the counter in the file has drifted from what is on
    disk. It only reads the folder — it never deletes or moves renders.

### :material-counter: Versions, Sub-versions & Notes

**Version** and **Sub-version** are the counters your version tokens resolve. The title of the **Version** part shows both numbers, such as **1.0**. Bumping **Version** resets **Sub-version** to zero.

Add a **Note** to record what changed, browse past ones in **Version History**, and **Lock Version as Final** to protect one.

{{ ui_view('version-history-notes', marks=['Noise fixed, final grade', 'v1', ('locked', 'v2')]) }}

??? ui-notes "What the numbers mean"
    1. **Note** is a short line about what changed.
    2. **v1** is an older entry. **Version History** lists every noted version, newest first.
    3. **Lock Version as Final** protects one version from being reused.

??? info "The whole version block"
    - **Version / Sub-version** — compose them freely, for example
      `v[rev:03d].[subrev:02d]` resolves to `v002.03`. Whether the counters live
      per scene or per View Layer is a preference.
    - **Note** — a short line about what changed. Click **Add Note** to
      start one; it then edits inline beside the Version rows. Notes are saved in
      the .blend.
    - **Version History** (:material-history:) — every noted version, newest
      first, each note editable in place, each with a lock toggle.
    - **Lock Version as Final** (:material-lock:) — **Detect Version From Disk**
      never lands on a locked version; it continues past it.
    - **Open Newest Version Folder** (:material-folder:) — opens the highest
      version folder on disk in your file browser.
    - **Archive Other Versions** (in the history popover) — sweeps every version
      on disk except the current one and any locked ones into an `archive/` folder
      beside them. Files are moved, never deleted. A confirmation lists exactly
      what stays and what moves, and nothing already archived is overwritten.

??? info "Preferences"
    **Workflow ▸ Render Output** holds the master **Render Versioning** switch
    (it hides the whole block when off — tokens in existing paths keep resolving),
    the **Render Version Scope** (one counter per scene, or one per View Layer),
    and the **Render Version Padding** a bare version token pads to
    (v001 / v01 / v1).

## :material-keyboard: Hotkeys

The render-toggle icon beside each View Layer takes modifier-clicks. ++esc++ cancels a running batch.

Full list: [Keyboard Shortcuts](../interface/hotkeys.md)

## :material-format-list-checks: Every Batch-Render Setting

Every setting this feature adds.

??? info "Every batch-render setting"
    | Setting | What it does |
    | --- | --- |
    | **Save** | Which files a render writes: the image, the File Output nodes, or both. See [Output Panel Controls](smart_output.md#output-panel-controls) |
    | **Use Tokens** | In the **Metadata > Note** panel of the Output tab. Your template with tokens becomes the note of each render. Blender's own note text comes back afterwards, and your template is never overwritten. Turn on the **Note** checkbox in the panel's title to show it on the render |
