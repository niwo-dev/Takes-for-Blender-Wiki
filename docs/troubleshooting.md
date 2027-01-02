---
icon: material/lifebuoy
---

# Troubleshooting

Find your symptom below. Each row names the one thing to check first.

## :material-movie-open: Takes and animation

| What you see | Check this |
|---|---|
| An object snapped to a different pose when I switched | Working as intended — it has no keys on this layer, so it went to its [Rest State](features/rest_state.md) |
| Autokey is on but records nothing | *Only Insert Available* — see [Autokey Is Being Blocked](interface/navigation_panel.md#autokey-is-being-blocked) |
| One object should keep its own animation | [Pin it](workflows/keep_an_objects_own_animation.md) |
| I duplicated an object and its animation came too | The **On Duplicate** setting: preferences, *Workflow ▸ Automations ▸ Actions*, with **Show Advanced** on |
| A slot's rename button is red, or a **Slot Names** warning shows | Click the rename button, or **Rename All** in the warning. For a wrong action, click **Re-apply Cascade** there |
| A value I set keeps moving | Turn on [Value Lock](features/value_lock.md) |
| The timeline will not move | [Still Mode](features/still_mode.md) is pinning it to frame 0 |

## :material-arrow-decision: The cascade

| What you see | Check this |
|---|---|
| A cascade icon is dimmed | The value is inherited from a tier above. Bright means set here |
| My camera changed by itself | A tier above assigned one. Open [Context Properties](interface/context_properties.md) to see which |
| A mode button is greyed out | Another mode is holding it — see [The Modes](features/modes.md) |
| The variant swapped the wrong material | A pool conflict. The **Variants** warning names the object and slot |

## :material-image-multiple: Rendering

| What you see | Check this |
|---|---|
| A layer did not render | Its **render toggle** is off. Selection does not decide — see [Batch Render](features/batch_render.md) |
| Nothing rendered at all | Save the `.blend` first. Background mode needs a saved file |
| A view layer was skipped | It has no camera. The queue says so before it starts |
| I cannot find my renders | The pattern is in *Properties ▸ Output* — see [Smart Output](features/smart_output.md) |

## :material-alert-outline: The panel itself

| What you see | Check this |
|---|---|
| The whole panel is locked | It is asking a question, or wants a rebuild — see [Recover Your Take Organisation](workflows/recover_take_organisation.md) |
| My tree went flat | Same page. Your organisation has a safety copy |
| A red warning button | Click it, pick a family and then a warning. The problem and its fix open in the panel — see [Navigation Panel](interface/navigation_panel.md#warnings) |
| Switching layers is slow | Set **View-Layer Preload** to **Automatic** in the preferences — see [View Layer Preload](interface/context_properties.md#view-layer-preload) |

## :material-puzzle: Installing

??? info "Three install problems"
    | What you see | Check this |
    |---|---|
    | The add-on does not appear | Install the `.zip` without extracting it |
    | Crashes when switching layers | Another add-on's handler. Disable others to find it, then report it below |
    | My own shortcuts vanished | Fixed in the current build. Update, then set them again |

??? info "Why the shortcuts vanished"
    An older build wrote its shortcuts into the same place Blender keeps
    yours. Blender rebuilds that place on every restart, and it dropped your
    shortcuts along with the add-on's.

    The current build keeps its own shortcuts separate, so the rebuild leaves
    yours alone. Blender keeps no backup of them, so any that were already
    lost have to be set again.

## :material-bug: Still stuck — send a report

Open **Help** → **Report a Problem…** in Blender's top bar and work down the steps. It records the problem and collects the files for you. See [Getting Help](getting_started/getting_help.md).

??? info "Five steps to a log by hand"
    1. In the add-on preferences, open the **≡** menu beside the search field. Turn on **Show Advanced** and click **Developer**. On **Logging**, turn on **Enable Debug Logging**.
    2. Open **Console** and, under **Levels**, switch on the severities you want. They all start off.
    3. Open **Topics**. ++shift++ + click only the topic named after your symptom, which ticks its subtopics too.
    4. Reproduce the problem.
    5. Click **Export Debug Log**, then email the file to support@niwo.eu.

??? tip "Pick the right topic"
    A topic is named after the symptom you would report. **SWITCH** for take and
    layer switching, **RENDER** for batch render, **VARIANT** for material
    swaps, **REST** for poses, **STORE** for missing organisation.

    Ticking everything buries the lines that matter. Full list on
    [Developer](preferences/debug.md).

??? tip "If it is slow rather than broken"
    The **View Layer Switch Profiler** times each step of one switch. The
    **Process Monitor** shows what is running while the viewport stutters.
    To open them, turn on **Show Advanced**, then **Show Monitoring** under *Interface ▸ Panels*.
    Then open the panel menu at the top right and pick **Monitoring**.
    See [Process Monitor](features/process_monitor.md).
