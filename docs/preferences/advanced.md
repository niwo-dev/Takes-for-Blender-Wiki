---
icon: material/incognito
---

# Advanced

*Hidden / side-effect settings, and how to reset preferences back to defaults.*

## :material-eye-off: Hidden Settings

A handful of preferences only surface as side-effects of other operations:

| Setting | Where | Purpose |
|---------|-------|---------|
| **Default Folder** (Smart Output) | Used by **Reset to Default** on the render folder and file name fields. | Default starting path (`//`). |
| **Default File Name** (Smart Output) | Same. | Default file name pattern (`[view_layer]_####.[file_format]`). |
| Override flags (~25) | Internal state | Track which row heights and preset storage tiers you overrode. Auto-managed. |
| Expansion flags (~50) | Internal state | Remember which collapsibles were left open. |

??? note "No longer hidden: Syntax Brackets"
    The token bracket style used to surface only when a new preset was created.
    It is now **Syntax Brackets** in [*Workflow > Render*](workflow.md#render),
    under **Render Output**. It shows with
    [Show Advanced](index.md#show-advanced) on.

## :material-restore: Resetting Preferences

The fastest way back to defaults:

1. Open *Preferences > Data > Add-on*.
2. Untick **Autosave Preferences**.
3. Press **Reset** and confirm.
4. Change one setting after that. Only then does Takes write the reset to its settings file.

Only the file that **Save Mode** points to gets the defaults. Your other config files stay untouched.

??? note "Where preferences live on disk"
    Preferences are stored as JSON in the directory chosen by *Save Mode*.
    By default that is Blender's user scripts folder, in
    `presets/takes_for_blender/config`. The active save mode is shown at the
    top of the [*Data > Add-on*](data.md#add-on) sub-tab.

## :material-cached: Rebuild Cache { #rebuild-cache }

Does the takes tree, a preset or the rest state look stale? **{{ op('tks.rebuild_cache').bl_label }}** clears everything and starts fresh in one step.

The button is in *Preferences > Data > Add-on*, under **Maintenance**.

Use it for a file saved by an older version. Never use it for a file saved by a newer version. Update Takes instead.

??? info "When the panels are held"
    A file saved by an older version can lock the panels until you rebuild, so
    nothing shows you state from stale caches. This happens only with
    **Rebuild Cache on Open** off. The lock card has
    **{{ op('tks.rebuild_cache').bl_label }}** and the tick
    **Rebuild automatically next time**.

    A file from a *newer* version also locks the panels. Rebuilding does not
    help, so update Takes. The card's only button is
    **{{ op('tks.cache_unlock').bl_label }}**. It unlocks the panels, but what
    they show may not match the file. The warning returns each time you open
    the file, until you save it.

It is always available. It only touches the add-on's own caches and the version stamp in the open file. Your scene data is never rewritten.

??? info "What it does, step by step"
    1. Clears every in-memory cache the add-on owns: rest-state, preset files,
       the preset engine, navigation warnings.
    2. Re-stamps the active scene with the current add-on version, so the next
       launch sees a clean stamp.
    3. Disables and re-enables the add-on, rebuilding all per-scene runtime
       state from scratch.

    A plain add-on reload only refreshes the code. **{{ op('tks.rebuild_cache').bl_label }}**
    also flushes cached data and re-stamps the file.

    After editing the add-on's own Python files, a full Blender restart is still
    the most reliable way to load everything fresh.

!!! warning "Reloads the add-on"
    Because this disables and re-enables the add-on, any unsaved add-on UI state
    (expanded panels, transient selections) resets. Your `.blend` data and saved
    preferences are untouched.
