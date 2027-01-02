---
icon: material/cog
---

# Preferences

Open them under *Edit > Preferences > Add-ons > Takes for Blender*.

Four tabs hold every setting: **Workflow**, **Interface**, **Data** and **Developer**. Each splits into sub-tabs. **Developer** opens from the **≡** menu beside the search field.

Can't find a setting? It may be an advanced one: switch on [Show Advanced](#show-advanced).

Your changes save themselves as you make them. [Save Mode](data.md#add-on) decides where they land.

Wherever a setting carries a small **ⓘ** badge, **{{ op('tks.pref_help').bl_label }}** opens a one-line explanation of it.

<div class="grid cards" markdown>

-   :material-cog-play:{ .lg .middle } **Workflow**

    ---

    Render behaviour, automations, naming templates, pie menu slots, hotkeys.

    [:octicons-arrow-right-24: Workflow Tab](workflow.md)

-   :material-view-dashboard:{ .lg .middle } **Interface**

    ---

    Confirmation dialogs, list row heights, column visibility, tree appearance.

    [:octicons-arrow-right-24: Interface Tab](ui.md)

    Also home to the **Tooltips** and **Language** tabs - **Add Term**, **Remove Term** and **Reset Terms** live there - and to the Diff State marks, where **Use Own Marks** and **Follow Master Default** decide each object kind.

-   :material-database:{ .lg .middle } **Data**

    ---

    Preset storage tiers, shared / project / local folder paths, and where your settings file lives.

    [:octicons-arrow-right-24: Data Tab](data.md)

-   :material-bug:{ .lg .middle } **Developer**

    ---

    Logging controls, per-topic filters, and the Icon Sheet for browsing Blender's icons.

    [:octicons-arrow-right-24: Developer Tab](debug.md)

-   :material-incognito:{ .lg .middle } **Advanced**

    ---

    Hidden side-effect settings, and how to reset everything back to defaults.

    [:octicons-arrow-right-24: Advanced](advanced.md)

</div>

## :material-magnify: Search { #search }

The **{{ pref('prefs_search').label }}** field in the header row filters every setting as you type. Settings that don't match go dim and matches stay highlighted.

Tabs and sub-tabs with no match go dim too, so you see at a glance where a setting lives. Empty the field to bring everything back.

??? info "More detail"
    Closing Preferences does not empty the field. It is not saved in your settings file.

## :material-star-outline: Show Advanced { #show-advanced }

Preferences open with the main settings only. To see every setting, open the **≡** menu right of the **Search** field and switch on **{{ pref('show_advanced').label }}**.

A star behind a name marks an advanced setting, for example **Syntax \***.

Hidden settings keep their values and still work. The search always finds them, even while they are hidden.

??? info "Sub-tabs that need Show Advanced"
    | Tab | Advanced sub-tabs |
    | --- | ----------------- |
    | **Workflow** | **Syntax** |
    | **Interface** | **Columns** |
    | **Data** | **Tools** |
    | **Developer** | **Logging**, **Topics**, **Undo-Redo** and **Utilities** |

    Other sub-tabs hide only some of their sections and rows.

## :material-unfold-less-horizontal: Solo Accordions { #solo-accordions }

The **{{ pref('accordion_solo_mode').label }}** toggle sits in the **≡** menu right of the **Search** field. It decides how sections open and close.

Off (the default), each section opens and closes on its own. On, opening a section closes the others in its menu.

??? info "Overrule solo mode"
    Hold ++shift++ while you click a section arrow to open or close every section in that menu. This works in either mode.

## :material-folder-cog: Preference Configurations

Your settings live in a config file. *Save Mode* on [*Data > Add-on*](data.md#add-on) picks the folder.

Choose **Project**, **Shared** or **Local** as *Save Mode*, and switch on [Show Advanced](#show-advanced). The buttons by **File Name** then manage the file.

??? info "Every configuration button"
    | Button | What it does |
    | -------- | -------------- |
    | **{{ op('tks.new_preference_config').bl_label }}** | Asks for a filename, then writes a fresh config full of default values into the current *Save Mode* folder (Project, Shared or Local) and switches to it. It refuses to overwrite an existing file. |
    | **Initialize Project Preferences** | One-click project setup. Save the `.blend` and set *Save Mode* to Project first. The button shows while the project has no settings file. It creates a **presets** folder beside the `.blend`, links it through the scene's World and writes your current settings there. |
    | **{{ op('tks.open_config_folder').bl_label }}** | The folder button in the **Configuration Inspector**, which needs [Show Advanced](#show-advanced). It opens the folder of the active settings file. |
    | **{{ op('tks.duplicate_preference_config').bl_label }}** | Copies the active config to a new file, with an editable name pre-filled, then switches to the copy. It refuses to overwrite an existing file. |
    | **{{ op('tks.delete_preference_config').bl_label }}** | Deletes the active config file after a confirmation, gated by the *Reset Preferences / Delete Settings File* setting. It then switches to the next config in that folder, if there is one. |
    | **{{ op('tks.rename_project_prefs_file').bl_label }}** | Renames the current project preferences file on disk, in Project save mode. |

    **Project preferences travel with the .blend.** Because the folder is linked
    through the scene's World, anyone who opens that file loads the same settings —
    as long as their *Save Mode* points at Project. Handy for shared shot files.

### :material-content-save: Manual Save / Load / Reset

With *Autosave Preferences* on — the default — you never touch these. The three buttons stay greyed until you switch autosave off.

??? info "What the three buttons do"
    | Button | What it does |
    | -------- | -------------- |
    | **Save** | Writes the portable settings to the active config file. Machine-specific values, like folder paths and save mode, go to a separate file that shared configs never overwrite. |
    | **Load** | Re-reads the active config file from disk and replaces your current settings. |
    | **Reset** | Puts every saveable preference back to its default, after a confirmation gated by the *Reset Preferences / Delete Settings File* setting. |

### :material-map-legend: Storage Legend

The **Configuration Inspector** sits below the Add-on section on *Data > Add-on*. Switch on [Show Advanced](#show-advanced) to see it. It lists every preference with a small icon.

That icon tells you where the value is stored. Open the inspector's *Legend* to read them, or hover an entry for the full explanation.

??? info "What the four icons mean"
    | Icon | Legend entry | Meaning |
    |------|--------------|---------|
    | :material-check: | **{{ op('tks.legend_portable').bl_label }}** | Saved into the active config file — identical on every machine that shares it. |
    | :material-lock: | **{{ op('tks.legend_machine').bl_label }}** | Tied to this Blender installation, like folder paths. Loading a shared config never overwrites it. |
    | :material-eye: | **{{ op('tks.legend_temp').bl_label }}** | Panel expansion toggles and other short-lived flags. They reset every time Blender restarts. |
    | :material-alert-circle: | **{{ op('tks.legend_internal').bl_label }}** | Blender's own settings, outside the add-on's configuration. |

## :material-format-text: Naming-Template Repair

The [naming templates](workflow.md#syntax) on *Workflow > Syntax* only accept tokens in `{curly}` braces. That sub-tab needs [Show Advanced](#show-advanced). Each template also accepts only its own tokens.

When a field holds a bad token, a red fix button appears on its row, next to **▾**.

??? info "The two repair buttons"
    | Button | What it does |
    | -------- | -------------- |
    | **Fix Token Format** | Converts wrong-format tokens, such as `[scene]`, into the `{scene}` curly-brace style. It works on one field, or on every template when you target none. |
    | **Remove Invalid Tokens** | Strips any token that template doesn't accept. It then tidies the leftovers, collapsing doubled underscores or spaces and trimming the ends. |

    **The tooltips name the culprit.** When a field really holds a problem, the
    button tooltip names the exact offending tokens. So you see what will change
    before you click.

## :material-wrench: Maintenance

Housekeeping buttons, each living on the tab it belongs to.

They scan custom properties, tidy stale presets, and open the folders the add-on writes into.

The first six buttons below are under *Data > Tools*. Switch on [Show Advanced](#show-advanced) to see that sub-tab.

??? info "Every maintenance button"
    | Button | What it does |
    | -------- | -------------- |
    | **Scan** | Scans your `.blend` for every custom-property key on objects, bones, scenes and the rest. It tags each as Blender-native or added by the add-on, then fills the cleanup list with counts and sample values. Run it before clearing anything. |
    | **Select** | Ticks the keys in the cleanup list. ++shift++ ticks all, ++alt++ inverts, ++ctrl++ clears the ticks. |
    | **Clear** | Removes the ticked keys from the file. |
    | **Clear by Pattern...** | Removes every key that matches a pattern you type. |
    | **Clear All Custom Properties** | Removes every custom property from the whole file. |
    | **Clear Add-on Data (tks_*)** | Removes all data this add-on stored in the file. Use it before uninstalling. |
    | **{{ op('tks.cleanup_incompatible_presets').bl_label }}** | Quarantines render presets whose format no longer matches this add-on version, so they stop cluttering your preset lists — see [Render Presets](../features/render_presets.md). |
    | **{{ op('tks.open_addon_presets_folder').bl_label }}** / **{{ op('tks.open_project_presets_folder').bl_label }}** | Open the add-on-wide or per-project render-preset folder in your file browser. These are the two tiers under *Data > Storage*. |
    | **{{ op('tks.open_snapshots_folder').bl_label }}** | Opens the folder holding the safety copies of your take data. It sits beside the read-only path under *Data > Snapshots & Recovery* — see [Snapshots & Recovery](data.md#snapshots). |
    | **{{ op('tks.rebuild_cache').bl_label }}** | Clears the add-on's caches and restarts it. The Navigation panel offers it when the cache looks stale. |
    | **Hide these notice boxes** | The ✕ on a tip or warning box. It hides every box of that kind across the whole add-on at once. Bring them back under *Preferences > Interface > Confirmations*. |

## :material-lifebuoy: Support & Developer { #support-developer }

Open the **≡** menu right of the **Search** field and choose **Developer**. The tab opens on **Support** the first time, then on the sub-tab you used last. **Support** shows a short note on how a problem report works and the **Report a Problem…** button.

**Report a Problem…** opens the step-by-step problem report in the 3D View sidebar, on the Takes tab. Nothing is sent until you press Send in your mail program.

Below it, **Ask to Report Problems** decides if Takes shows a problem notice when it notices a crash or errors of its own.

The **Experimental** sub-tab holds the switches for [features that do not fully work yet](debug.md#experimental).

The other sub-tabs are **Logging**, **Topics**, **Undo-Redo** and **Utilities**. They need [Show Advanced](#show-advanced). All six are on the [Developer Tab](debug.md) page.

??? info "Where the related buttons are"
    - The play button for the render-completion sounds is in the *Workflow* tab, see [render sounds](workflow.md#render).
    - **{{ op('tks.rebuild_cache').bl_label }}**, in *Data > Add-on > Maintenance*, clears the caches and restarts the add-on, see [Rebuild Cache](advanced.md#rebuild-cache).
    - Every step of the report is on [Getting Help](../getting_started/getting_help.md).
