---
icon: material/link-variant-off
---

# External Files

**External Files** lists every file your .blend file uses from outside: images, movies, sounds, fonts, volumes, caches and linked libraries. It shows which are missing and what uses each one. It can find them, change how their paths are stored, and copy them into the project folder.

## :material-open-in-new: Open the Tab { #open-the-tab }

Open **External Files** from the panel menu in the Takes header (see [Header Controls](../interface/navigation_panel.md#header-controls)). The broken-chain button in the header of the [Render Jobs](batch_render.md#render-jobs) popover runs **{{ op('tks.show_external_files').bl_label }}**: it reads the files and opens the tab.

??? info "From a batch render warning"
    When a batch render starts and files are missing, its warning has **Show all…**. It opens the tab on the missing files only.

## :material-refresh: Read the Files { #read-the-files }

The tab reads nothing until you ask. Until then it says **Not checked yet** and shows **{{ op('tks.external_files_refresh').bl_label }}**.

{{ ui_howto('external-files-read') }}

Press it again after you change paths outside Takes. The other actions ask for it when their rows are out of date.

## :material-file-tree: The Files List { #files-list }

The list groups files by folder. A missing file shows why: **not found**, **unreachable** or **not loaded**.

{{ ui_view('external-files-tab', 560, marks=['//audio', ('2', '//textures/wood'), ('unreachable', 'oak_albedo.png'), ('tks.external_files_fold', 'Z:/Projects/Kitchen_Promo_2027/02_assets/tex')]) }}

??? ui-notes "What the numbers mean"
    1. **The folder** groups the files that are in it.
    2. **The folder count** has a found or missing mark beside it.
    3. **unreachable** says why this file is missing.
    4. **The folder arrow** runs **{{ op('tks.external_files_fold').bl_label }}**. ++shift++ + click opens or closes every folder.

??? info "The stats row and filters"
    - The row above the list counts **Missing files** and **Found files**, then one count per kind: **Images**, **Movies**, **Sounds**, **Fonts**, **Volumes**, **Caches**, **Libraries**, **Other**. A kind with no files is left out.
    - Click a count to show only that status or kind. Click it again to show everything. A status and a kind can be on together.
    - **{{ op('tks.external_files_clear_filters').bl_label }}** turns the switches and the search off. The search field matches file names.
    - A folder or drive that is gone shows a broken-library icon. A missing tiled image lists its missing tile numbers.

## :material-checkbox-marked-outline: Tick Files { #tick-files }

The **☐** icon in the stats row turns on a tick box at the left of every file row. It needs at least two rows. **Search and Fix**, **Path Style** and **Collect** work on the ticked files, else on every file the list shows. A tick on a row that a filter hides is left out, and the message says how many.

{{ ui_howto('external-files-tick') }}

## :material-account-group: Used by { #used-by }

The **Used by** box shows who uses the files you pick: materials with the objects that use the file through them, then worlds, node groups, strips and lights. A tick box at the left of a user row marks it, once the **☐** switch of that box is on.

**{{ op('tks.external_users_select').bl_label }}** selects the objects that use the file. It works on the ticked rows, else the highlighted row, and replaces your selection.

??? info "Folding and skipped objects"
    - The arrow in the box header folds the whole box. The arrow on a material row folds its objects.
    - **Select** needs a material or an object. Objects that are not in this view layer are skipped and counted in the message.

## :material-magnify: Search and Fix { #search-and-fix }

**{{ op('tks.missing_files_fix').bl_label }}** (the magnifier beside the list) looks for the missing files and points them at what it finds. Ctrl+Z takes the new paths back.

{{ ui_view('external-files-ticked', 560, marks=['VIEWZOOM', ('tks_selected', 'oak_albedo.png')]) }}

??? ui-notes "What the numbers mean"
    1. **The magnifier** runs the search for missing files.
    2. **The tick** picks this file. With no missing file ticked, all shown ones are searched.

??? info "Where it looks, and what it leaves alone"
    1. The folder you picked for this search, with the folder button.
    2. The folder of this .blend file.
    3. Your asset folders from [Preferences](../preferences/data.md#asset-locations).
    4. Blender's own texture, sound and font folders from *Preferences ▸ File Paths*.

    Linked libraries are only reported, with where they were found: relink them with Blender's **Relocate**. A file found by its name alone is marked, and the **Result** section says to check the new place. It stops while a render or a collect runs.

## :material-routes: Path Style { #path-style }

**{{ op('tks.external_files_path_style').bl_label }}** stores the paths of the files as relative (starting with //) or as full paths. Pick **Make Relative** or **Make Absolute** in the Files menu. Save the file first. Ctrl+Z takes it back.

{{ ui_view('external-files-tab', 560, marks=['//textures/wood', 'Z:/Projects/Kitchen_Promo_2027/02_assets/tex', 'TKS_MT_ExternalFilesMenu']) }}

??? ui-notes "What the numbers mean"
    1. **A relative path** starts with //, as this folder does.
    2. **A full path** is the other way to store a folder.
    3. **The Files menu** holds **Make Relative** and **Make Absolute**.

??? info "What stays as it is"
    Found and missing files change. Libraries, linked data and files on another drive stay as they are, and the message counts them. A render or a collect that runs stops it.

## :material-package-down: Collect into Project Folder { #collect }

**{{ op('tks.external_files_collect').bl_label }}** copies the found files into the folder of this .blend file and points their paths at the copies. Save the file first. Takes asks first and names how many files and MB it copies. **{{ op('tks.external_files_collect_stop').bl_label }}** in the Files menu stops it after the file being copied. Ctrl+Z puts the paths back. The copied files stay on disk.

??? info "Where the copies go, and what is left out"
    - One subfolder per kind of file, named in [Collect Folders](../preferences/data.md#collect-folders). A file is never renamed.
    - Missing files and libraries are left out. A file already in the project folder is reused.
    - The copy runs in the background and the status bar shows how far it is. After a stop, files already copied are pointed at their copies. The rest stay as they were.

## :material-text-box-check: Result { #result }

After a search or a collect, a **Result** section opens under the lists. It also lists the libraries found, and notes such as files left out.

{{ ui_view('external-files-searched', 560, marks=['Last search: 2 fixed, 2 still missing', 'oak_albedo.png', 'tks.external_files_copy']) }}

??? ui-notes "What the numbers mean"
    1. **The Result title** counts what happened.
    2. **A changed file** is listed here with its new folder.
    3. **{{ op('tks.external_files_copy').bl_label }}** copies the whole result to the clipboard.

## :material-menu: The Files Menu { #files-menu }

The menu button above the list's side column holds **Search in a Folder…**, **Copy Result**, **Make Relative**, **Make Absolute**, **Collect into Project Folder…** and, while a collect runs, **Stop Collect**. **Asset Locations…** opens the folders list in the preferences.

{{ ui_howto('external-files-menu') }}
