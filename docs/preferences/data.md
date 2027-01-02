---
icon: material/database
---

# Data Tab

*Where presets, safety copies and the add-on's own settings are stored.*

## :material-folder-multiple: Storage

Two folders you can point anywhere — a personal one and a team one.

{{ ui_view('prefs-data-storage-neutral', 700, marks=['presets_local_dir', 'presets_shared_dir', 'tks.toggle_shared_presets_lock']) }}

??? ui-notes "What the numbers mean"
    1. **Local Presets Folder** is your personal preset directory.
    2. **Shared Presets Folder** is the team preset directory.
    3. **Lock Shared Folder** stops the add-on writing into the shared folder.

| Setting | What it does |
|---------|--------------|
| {{ ui_mark(1) }} **Local Presets Folder** | Your personal preset directory. |
| {{ ui_mark(2) }} **Shared Presets Folder** | The team preset directory. |
| {{ ui_mark(3) }} **Lock Shared Folder** | On by default. Stops the add-on writing into the shared folder. |

### :material-folder-search: Asset Locations { #asset-locations }

The folders **Search and Fix** looks in, after the folder of the .blend file. A row holds a folder field and a **Kind** menu. **Any Kind** searches the folder for every file; pick one kind to look there only for that kind. The folder button beside the field picks the folder. The **X** runs **{{ op('tks.remove_asset_folder').bl_label }}**.

**{{ op('tks.add_asset_folder').bl_label }}** adds a row. It waits while a row is still empty, and the list holds 20 folders at most. The search order is on [External Files](../features/external_files.md#search-and-fix).

### :material-package-down: Collect Folders { #collect-folders }

The subfolder each kind of file goes to when you run **Collect into Project Folder**. The defaults are `textures`, `movies`, `sounds`, `fonts`, `volumes` and `caches`. A name that is not one plain folder name shows in red, and the default is used instead.

**Separate Same-Name Files** is on by default. It keeps two different files with the same name apart, in a subfolder named after the folder they came from. Off, the second file is skipped. See [External Files](../features/external_files.md#collect).

## :material-backup-restore: Snapshots & Recovery {: #snapshots }

Your takes, groups, tags, rules and variants ride on a World inside the `.blend`. That keeps them with the file. But delete or purge that World and the whole organisation goes too — the tree rebuilds itself flat.

So Takes keeps a safety copy on disk, refreshed as you work. If the storage goes missing, it puts the copy back on its own and tells you afterwards.

| Setting | What it does |
|---------|--------------|
| **Confirm Restore** | Off by default, so recovery just happens. Turn it on to approve each restore yourself. |
| **Snapshots** | Read-only path to the copies. The folder button beside it runs **{{ op('tks.open_snapshots_folder').bl_label }}**. |

!!! warning "Keep at least one World in the file"
    A script that clears `bpy.data.worlds`, or a purge that removes the last
    World, takes your take organisation with it. Your view layers
    survive — it is the grouping you must recover.

??? info "When Takes asks you first"
    Sometimes it cannot decide alone — the conservative single-take case, or when
    **Confirm Restore** is on. Then a block appears at the top of the
    Navigation panel with two buttons. Until you answer, the tree on screen is a
    rebuild, so **organising takes before restoring means your changes get replaced**.

    | Button | What it does |
    | -------- | -------------- |
    | **{{ op('tks.restore_store_snapshot').bl_label }}** | Puts the organisation back from the most recent matching copy, and reports how many stores it recovered. If several copies match this file, the block says so first. |
    | **Keep Current State** | You meant to lose it. Accepts the thinner state as intended, so the safety copy starts tracking that from now on. |

    An AI assistant driving Takes gets the same two choices, and every other
    action refuses while the offer stands — for exactly the reason above.

## :material-palette-swatch: Presets

Pick where *new* presets are saved. Each of the nine preset types can have its own tier, set on its row.

{{ ui_view('prefs-data-presets', 700, marks=['Master Default', ('tks.toggle_preset_override', 'Render'), 'Default Presets']) }}

??? ui-notes "What the numbers mean"
    1. **Master Default** sets the tier that new presets are saved to.
    2. **The chain button** lets one preset type override the **Master Default**.
    3. **Default Presets** holds what a file starts with when it picked none.

| Tier | Where it writes |
|------|-----------------|
| **Add-on** | The bundled add-on folder. |
| **Project** | Next to the `.blend`. |
| **Shared** | The Shared Presets Folder above. |
| **Local** | The Local Presets Folder above. |

The nine types: Render, Output, File Output, View Layer, Color Management, Camera, World, Material, Bookmark. The **Default Presets** section [has its own text below](#default-presets).

??? info "The storage buttons"
    **{{ op('tks.toggle_preset_override').bl_label }}** gives one preset type its own tier. **{{ op('tks.reset_preset_field').bl_label }}** sends it back to the Master Default, **{{ op('tks.reset_all_preset_fields').bl_label }}** does that for all nine.

## :material-star-outline: Default Presets

A default preset is the one a file starts with when it has not picked one of its own. Under **Presets**, the **Default Presets** section has a **Tokens** row and one row for each of the seven cascade kinds, from **Render** to **World**. See [Render Presets](../features/render_presets.md#default-presets).

??? info "How a default applies"
    The file's own choice always wins. The seven kinds apply when you switch to a View Layer that has no preset set anywhere. **Tokens** applies when a file opens. A default whose preset has gone missing shows in red and applies nothing. The **X** beside a row clears it.

## :material-broom: Tools

The **Tools** sub-tab cleans a file of the add-on's data. To see it, switch on [Show Advanced](index.md#show-advanced) in the **≡** menu. **Clear Add-on Data (tks_*)** removes every Takes property from the file, so use it before you uninstall. **Clear All Custom Properties** and **Clear by Pattern...** do the same for custom properties. The **Property Scanner** lists the patterns it finds, and **Clear** removes the ones you select. All of these reach every kind of data in the file.

### :material-filter: Filter the Pattern List { #pattern-filter }

Two controls in the filter row of the **Property Scanner** list narrow the patterns it shows. Use them to find a pattern before you clear it.

| Control | What it does |
|---------|--------------|
| **Filter** | The search field. Type part of a pattern name to show only the matches. |
| **Source Filter** | Pick **All**, **Blender** or **Add-ons**. The last two show only Blender's own or only add-on properties. |

## :material-puzzle: Add-on

Where the add-on keeps its own settings.

| Setting | What it does |
|---------|--------------|
| **Save Mode** | Which tier the settings file goes to: **Add-on**, **Project**, **Shared** or **Local**. |
| **File Name** | Which settings file to load, for **Project**, **Shared** and **Local**. **Add-on** always uses `user_preferences.json`. Shows with [Show Advanced](index.md#show-advanced) on. |
| **Autosave Preferences** | On. Saves half a second after your last change, and at once when you save the file or quit. Only the settings you changed are written. |

When you change **Save Mode**, the folder or the file, the new place may already hold a settings file. A note then asks what to do. Your settings stay where they were until you answer.

<!-- All three answers run {{ op('tks.answer_settings_question').bl_label }}; each button carries its own name, so no page text shows that label. -->

| Answer | What it does |
|--------|--------------|
| **Load that file** | Uses the settings in that file from now on. |
| **Write mine over it** | Puts your settings into that file. A dated copy of the old file stays beside it. Greyed while the Shared folder is locked. |
| **X** | Keeps your current settings file and closes the note. |

If the file there cannot be read, only the last two answers show.

A settings file that cannot be read is kept unchanged as a dated backup, and a popup tells you once. A save swaps the whole file in at once, so a crash mid-save never leaves half a file.

After a file could not be read, nothing is saved automatically. To start saving again:

1. Untick **Autosave Preferences**.
2. Press **Save** to start a fresh file, or **Load** to read the file again.
3. Tick **Autosave Preferences** again.

Settings files carry a format number. A file from a newer version loads as far as this version understands it, and a popup tells you. The settings it does not know stay in the file.

## :material-format-list-checks: Every Storage Setting

Where each kind of preset is saved when you make a new one. Each row can be overridden per preset as you save it.

??? info "Every storage setting"
    | Setting | What it does |
    | --- | --- |
    | **Bookmark Preset Storage** | Where a new bookmark preset is saved unless you pick another tier: the add-on, this project, a shared folder, or local |
    | **Camera Preset Storage** | Where a new camera preset is saved unless you pick another tier: the add-on, this project, a shared folder, or local |
    | **Color Management Preset Storage** | Where a new color management preset is saved unless you pick another tier: the add-on, this project, a shared folder, or local |
    | **File Output Preset Storage** | Where a new file output preset is saved unless you pick another tier: the add-on, this project, a shared folder, or local |
    | **Material Preset Storage** | Where a new material preset is saved unless you pick another tier: the add-on, this project, a shared folder, or local |
    | **Output Preset Storage** | Where a new output preset is saved unless you pick another tier: the add-on, this project, a shared folder, or local |
    | **Render Preset Storage** | Where a new render preset is saved unless you pick another tier: the add-on, this project, a shared folder, or local |
    | **View Layer Preset Storage** | Where a new view layer preset is saved unless you pick another tier: the add-on, this project, a shared folder, or local |
    | **World Preset Storage** | Where a new world preset is saved unless you pick another tier: the add-on, this project, a shared folder, or local |
