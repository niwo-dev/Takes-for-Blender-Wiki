---
icon: material/cog-play
---

# Workflow Tab

Seven sub-tabs: **Render**, **Automations**, **Syntax**, **Token**, **Hotkeys**, **Pie & Misc**, and **Sync**.

??? tip "Searching the preferences"
    A search field sits above the Preferences tabs and filters all of them.
    Settings that don't match your query dim in place while matches stay
    highlighted. Tabs and sub-tabs with no match gray out.
    See [Search](index.md#search).

## :material-image-multiple: Render

How renders name their files, and what you hear when they finish.

Several of these settings show only with [Show Advanced](index.md#show-advanced) on. So do the **Render Jobs Popover** and **Play Sound For** sections.

| Setting | Default | What it does |
|---------|---------|--------------|
| **{{ pref('smart_output_apply_to_f12').label }}** | Off | Let ++f12++ resolve Smart Output tokens. |
| **Enable Render Completion Sounds** | On | Play a sound when a render finishes. |

??? info "Every Render setting"
    Four collapsible sections hold them: **Render Output**, **Render Jobs
    Popover**, **Completion Sounds**, and **Play Sound For**.

    | Setting | Type | Default | Description |
    |---------|------|---------|-------------|
    | **{{ pref('smart_output_apply_to_f12').label }}** | bool | Off | When off, ++f12++ keeps Blender's native render behaviour: literal filepath, no token resolution. When on, ++f12++ / ++ctrl+f12++ resolve Smart Output tokens and follow the **Save** choice of the Output panel. Batch renders use Smart Output either way. |
    | **{{ pref('smart_output_bracket_style').label }}** | enum | `[token]` | Bracket style for [Smart Output](../features/smart_output.md#bracket-styles) tokens — seven styles, from `[scene]` to `#scene#`. |
    | **{{ pref('smart_output_auto_sync_brackets').label }}** | bool | Off | Changing **Syntax Brackets** converts every output field and the two default names on its own. See [Bracket Styles](../features/smart_output.md#bracket-styles). |
    | **{{ pref('use_render_versioning').label }}** | bool | On | Count up a render version each time you render. |
    | **{{ pref('smart_output_render_version_scope').label }}** | enum | Per Scene | Where the `{rev}` render-version counter is stored: one shared by the whole scene, or one per view layer. |
    | **{{ pref('smart_output_render_version_padding').label }}** | int | 3 | How many digits a bare version gets — `v001`, `v01` or `v1`. |
    | **{{ pref('batch_job_log').label }}** | enum | Failed Jobs | Which batch render jobs write a log file beside their output: **Off**, **Failed Jobs** or **All Jobs**. The log names the settings the job rendered with, how it ended and, for a failure, the reason. A crashed job also keeps the last engine lines and Blender's crash report. **Open Log** in the [Render Jobs](../features/batch_render.md#render-jobs) popover opens it. |
    | **Open Position** | enum | At Cursor | Where the Render Jobs popover opens: at your mouse, top middle, or centre. |
    | **Width** | int | — | How wide that popover opens. You can also drag its corner grip. |
    | **Enable Render Completion Sounds** | bool | On | Plays a notification sound when a render completes. |
    | **Sound Folder** | path | *(empty)* | Your own folder of sound files. Empty falls back to the bundled ones. |
    | **Success Sound** | enum | *(scanned)* | File played on a successful render. |
    | **Failed Sound** | enum | *(scanned)* | File played on a failed or cancelled render. |

    The **play** button beside **Success Sound** and **Failed Sound** runs **{{ op('tks.preview_render_sound').bl_label }}**. It plays that sound, so you can hear it without rendering. It respects the **Enable Render Completion Sounds** switch.

    **Play Sound For** picks which render flows ring. The master switch gates them
    all. Single-image renders (Ctrl+click, active View Layer, native F12) and batch
    renders (foreground, background, preview thumbnails) each have their own toggle.

## :material-auto-fix: Automations

The chores Takes does for you. Turn off anything you would rather do by hand.

Many of these settings show only with [Show Advanced](index.md#show-advanced) on.

??? info "Autokey, Rest State and Actions"
    | Setting | Type | Default | Description |
    |---------|------|---------|-------------|
    | **Manage 'Only Insert Available'** | bool | On | Lets the [Autokey toggle](../interface/navigation_panel.md#autokey-is-being-blocked) manage Blender's *Only Insert Available* preference. Blender 5.2 turns that preference on by default, which makes autokey silently skip channels that were never keyed — and every fresh take starts that way. While managed, enabling Autokey turns the preference off, and disabling Autokey restores it. Takes asks for your consent once; editing the preference by hand withdraws it. |
    | **Auto-create Rest Action** | bool | On | Creates the *Rest State* action when a new scene is created. |
    | **Auto-mirror Keyframes to Rest** | bool | On | Mirrors unkeyed values into the Rest Action on keyframe insert. |
    | **Auto-snap on Keyframe Clear** | bool | On | Snaps unkeyed properties back to their [Rest State](../features/rest_state.md) values when their keyframes are deleted. The snap fires once, on the witnessed deletion. When off, nothing snaps by itself — use the manual *Snap to Rest* tools. |
    | **Auto-assign View Layer Actions** | bool | On | Creates and assigns View Layer actions when a View Layer is added. |
    | **Auto-rename Slots on Target Rename** | bool | On | Keeps slot names in sync with their target object or data. |
    | **Auto Fake User on Actions** | bool | On | Protects actions from auto-purge. |
    | **{{ pref('auto_duplicate_action_mode').label }}** | enum | Strip Animation | What a duplicated object's animation does. **Strip Animation**: the copy arrives with no action, like a fresh object. **Independent Slot**: the copy keeps the action but gets its own slot with its own copy of the keyframes. **Off (Blender Default)**: no interference. |

??? info "Cameras, World, Previews and Presets"
    | Setting | Type | Default | Description |
    |---------|------|---------|-------------|
    | **{{ pref('camera_unassigned_mode').label }}** (Cameras) | enum | Adopt into Scene (Native) | What happens when you pick a camera in the Properties editor or the viewport instead of through the cascade. Adopt it onto your adopt tier, keep it without recording it, or let the addon own the slot outright. |
    | **{{ pref('camera_adopt_tier').label }}** (Cameras) | enum | Scene | Which tier an adopted camera lands on. Also the tier the [Camera needed](../features/cascade.md#needed-rows) chips write to. |
    | **Isolate** (Cameras) | enum | Off | Which cameras stay visible when you switch takes. **Off** changes nothing on its own, **Single Camera** shows only the camera in use and follows the playhead on a Multi-Cam take, **Multi Camera** shows every camera the take uses. Mirrored at the foot of the Takes Tree row menu. See [Show One Camera at a Time](../workflows/show_one_camera.md). |
    | **Show Assigned Camera** (Cameras) | bool | On | Reveals the camera this take uses. |
    | **Affect Containing Collection** (Cameras) | bool | On | Also reveals the collection that camera sits in, so a hidden collection cannot keep it off screen. |
    | **Hide Other Cameras** (Cameras) | bool | Off | Puts every other camera in the scene away. Hidden cameras stay hidden until you say otherwise. |
    | **{{ pref('world_unassigned_mode').label }}** (World) | enum | Adopt into Scene (Native) | What happens when you assign a World in Blender's own Properties editor. **Adopt into Scene (Native)** records it on your adopt tier, so the tree knows about it and take switches keep it — Blender behaves like Blender. **Keep** leaves it alone without recording it, and the [drift reminder](../features/cascade.md#cascade-preset-drift) stays visible. **Auto-clear (Strict)** gives the addon full ownership: with no World assigned anywhere in the tree, the scene's World is cleared. |
    | **{{ pref('world_adopt_tier').label }}** (World) | enum | Scene | Which tier an adopted World lands on — Global, Scene Group, Scene, View Layer Group, View Layer or Take. Scene matches native Blender. Also the tier the [World needed](../features/cascade.md#needed-rows) resolve chips write to. |
    | **{{ pref('preload_viewlayers_mode').label }}** | enum | Off | Pre-builds view-layer dependency graphs quietly in the background, so your first switch to each take is instant. **Off**, **Automatic** (starts shortly after a file opens), or **Manual (button)** (adds a *Preload View Layers* button to the Takes tree sidebar). |
    | **{{ pref('rewarm_viewlayers').label }}** | bool | On | After a switch, re-builds the other Still-mode view layers in the background. See [Re-warm after a switch](../interface/context_properties.md#view-layer-preload). |
    | **{{ pref('rewarm_timing').label }}** | enum | When Idle | **When Idle** builds only after you stop working. **Paced** builds while you work, resting by **Pacing**. |
    | **{{ pref('rewarm_show_progress').label }}** | bool | Off | Draws a thin progress bar in the Navigation panel while layers re-warm. |
    | **{{ pref('preload_auto_open_panel').label }}** | bool | Off | With Automatic preload, opens the View-Layer Preload panel so you can watch progress. It closes itself when every layer is done. |
    | **Auto-rename Thumbnails on Name Change** | bool | On | Renames preview images alongside their source. |
    | **Preset Changes** | enum | Manual | What happens when render, output or camera presets are edited live: **Manual** (warn), **Revert & Re-apply** (discard), **Always Sync** (write back to the preset). |

    With **Isolate** on **Off**, the default, **Show Assigned Camera**,
    **Affect Containing Collection** and **Hide Other Cameras** are greyed out.
    A take switch then leaves camera visibility alone.

## :material-form-textbox: Syntax

The **Syntax** sub-tab shows only with [Show Advanced](index.md#show-advanced) on.

Name templates for everything the addon creates — actions, slots, takes, variants, presets.

They use [Smart Output tokens](../features/smart_output.md). The arrow menu beside every field holds **Build Syntax**, which opens the token builder.

The page groups the templates: **Actions**, slots, **Takes**, **Variants** and **Presets**.

{{ ui_view('prefs-workflow-syntax', 700, marks=[('Actions', 'Syntax'), 'Slots - Global', 'Takes', 'Variants', 'Presets']) }}

??? ui-notes "What the numbers mean"
    1. **Actions** names the action on each cascade tier.
    2. **Slots** names action slots, such as scene, world and object slots.
    3. **Takes** holds the name templates for takes.
    4. **Variants** holds the name templates for variants.
    5. **Presets** holds the name templates for saved presets.

??? info "Editing a template is safe"
    Templates are always editable. Links are identity-based, so changing a
    template cannot break existing slot links. The separator character itself
    lives under [Pie & Misc > Tokens](#tokens).

### :material-play-box-multiple: Action Templates

Names for the action on each cascade tier.

Takes uses these when it creates an action for you, so shot names stay consistent without you typing them.

??? info "Defaults"
    | Slot | Default Template |
    |------|------------------|
    | Scene | `{scenegroup}{sep}{scene}` |
    | View Layer | `{scenegroup}{sep}{scene}{sep}{vlgroup}{sep}{viewlayer}` |
    | Take | `{scenegroup}{sep}{scene}{sep}{vlgroup}{sep}{viewlayer}{sep}{take}` |
    | Scene Group | `{scenegroup}` |
    | View Layer Group | `{scenegroup}{sep}{scene}{sep}{vlgroup}` |

### :material-format-list-bulleted: Action Name Patterns

Up to 20 names of your own for new actions. [New Action](../features/cascade.md#pick-the-actions-name) lists them next to the tier's template.

**Edit Name Patterns…** in the New Action menu opens this section.

The filled radio button marks your standard: the first line of that list. Click it again to make the tier's template the standard. The radio button beside a line runs **{{ op('tks.action_name_pattern_set_standard').bl_label }}**.

??? info "Settings and buttons"
    | Setting | Default | Description |
    |---------|---------|-------------|
    | **Show Names As** | Resolved Name | What each line of the list shows: **Resolved Name** (the name it makes) or **Tokens**. |
    | **Pattern 1** … **Pattern 20** | — | A text field, a **▾** menu and a radio button. The menu holds **Build Syntax**, **Insert Token**, **Reset to Default**, **Clear Last Token**, **Clear All** and **Remove Pattern**. |
    | **Add Pattern** | — | Adds an empty field. It is greyed while an empty field waits. |
    | **Reset to Add-on Patterns** | — | Asks first, then puts back the six starting patterns. |

    The token menus offer only tokens an action name can use.

??? info "The six starting patterns"
    | Pattern |
    |---------|
    | `{take}` |
    | `{viewlayer}{sep}{take}` |
    | `{viewlayer}` |
    | `{vlgroup}{sep}{viewlayer}` |
    | `{scene}{sep}{vlgroup}{sep}{viewlayer}` |
    | `{scenegroup}{sep}{scene}{sep}{vlgroup}{sep}{viewlayer}` |

    A group token with no group drops out of the name, as in the tier
    templates.

### :material-camera: Camera & Compositor Templates

Names for cameras and compositor node trees created per tier.

??? info "Defaults"
    | Slot | Default Template |
    |------|------------------|
    | Scene Camera | `{scene}{sep}Cam` |
    | Scene Compositor | `{scene}{sep}Comp` |
    | View Layer Camera | `{scene}{sep}{viewlayer}{sep}Cam` |
    | View Layer Compositor | `{scene}{sep}{viewlayer}{sep}Comp` |
    | Global Action | `Global{sep}Action` |
    | Global Camera | `Global{sep}Cam` |
    | Global Compositor | `Global{sep}Comp` |

### :material-shape: Slot Type Templates

Names for action slots, one per kind of data.

??? info "Defaults"
    | Type | Default Template |
    |------|------------------|
    | Rest Action | `Rest{sep}State` |
    | Scene / World / Object | `{scene}` / `{world}` / `{object}{sep}{type}` |
    | Mesh / Armature / Light / Camera | `{object}{sep}Mesh` / `Rig` / `Light` / `Cam` |
    | Curve / Lattice / Metaball / Font | `{object}{sep}Curve` / `Lattice` / `Meta` / `Text` |
    | Grease Pencil / Speaker / Empty / Particles | `{object}{sep}GP` / `Audio` / `{object}` / `{object}{sep}Particles` |
    | Shape Key | `{object}{sep}Keys` |
    | Material / Node Tree | `{material}` / `{parent}{sep}Nodes` |
    | Generic fallback | `{object}` |

### :material-palette-swatch: Take / Variant / Preset Templates

Names for takes, variants and saved presets.

??? info "Defaults"
    | Slot | Default Template |
    |------|------------------|
    | Take Name | `Take_{index:03d}` |
    | Variant Group | `{collection}_Variants` |
    | Variant Name | `{material}` |
    | Render / Output / File Output Preset | `{scene}{sep}Render` / `Output` / `FileOutput` |
    | View Layer / Color Management Preset | `{scene}{sep}ViewLayer` / `Color` |
    | Camera / World / Material Preset | `{camera}` / `{world}` / `{material}` |

## :material-code-braces: Token

The token registry. Your [Custom Tokens](../features/custom_tokens.md) live here.

The preset row and **Custom Tokens** show only with [Show Advanced](index.md#show-advanced) on.

{{ ui_view('prefs-workflow-token', 700, marks=['Select', 'Custom Tokens', 'Built-in Tokens (reference)']) }}

??? ui-notes "What the numbers mean"
    1. **The preset row** holds saved sets of your tokens.
    2. **Custom Tokens** holds your own tokens, in categories.
    3. **Built-in Tokens (reference)** lists every shipped token, read-only.

| Area | Holds |
|------|-------|
| {{ ui_mark(1) }} **Preset row** | Saved sets of your tokens. |
| {{ ui_mark(2) }} **Custom Tokens** | Your own tokens, in categories. |
| {{ ui_mark(3) }} **Built-in Tokens (reference)** | Every shipped token, read-only. |

??? info "Working in the registry"
    Presets store your custom tokens across the Project, Local, Shared and Add-on
    storage tiers.

    First select or create a preset in the preset row. Then, in **Custom
    Tokens**, add via **Add › Category**, then **Add › Token**. Edit with the
    pencil, rename a whole category by clicking its title, star ★ favourites,
    hide 👁 tokens from the grids, and delete with a confirmation. Each row shows
    what the token resolves to right now.

    **Built-in Tokens (reference)** lists every shipped token by category, with
    its live value. It is the same registry documented on the
    [Smart Output](../features/smart_output.md) page. ★ and 👁 work there too.

    Sources, path rules, format specs, a tutorial and a 50-token example library
    are all on the [Custom Tokens](../features/custom_tokens.md) page.

    To pick the token preset for files that have not picked one, open
    [*Data > Presets*](data.md#default-presets). Use the **Tokens** row under
    **Default Presets**.

## :material-keyboard: Hotkeys

The add-on's shortcuts, grouped. Click a key field here to change it. The full list is on [Keyboard Shortcuts](../interface/hotkeys.md).

**Restore Default Shortcuts** puts the add-on's global shortcuts back to their defaults.

## :material-dots-circle: Pie & Misc

Six pie menus, plus the Editor Scope, Add Context and Tokens settings.

Most of this page, including all pie slot drop-downs, shows only with [Show Advanced](index.md#show-advanced) on.

??? info "How every pie works"
    Each pie uses a compass grid (NW / N / NE / W / E / SW / S / SE) and has its
    own **Reset** button, so you can restore one pie's defaults on its own.

    The eight slots auto-deduplicate. Assign an action that already sits in
    another slot and the old slot goes blank.

### :material-compass: Navigation Pie

Jump between Takes panels from ++ctrl+shift+c++.

Master toggle **Enable Navigation Pie**, on by default.

??? info "Slot choices"
    Eight dropdowns, each accepting *None*, *Tree View*, *Watchlist*,
    *Animation*, *Rules*, *Variants*, *Tags*, *Batch Render* or *Channels*. Defaults
    are on the [Pie Menus](../features/pie_menus.md#navigation-pie) page.

### :material-image-multiple: F12 Render Pie

Pick a render scope instead of rendering straight away.

Master toggle **Enable F12 Render Pie**, off by default.

??? info "What the toggle and slots do"
    Turning it on registers a ++f12++ keymap entry that replaces Blender's native
    render shortcut. Turning it off unregisters that entry, so native F12 fires
    again.

    Eight dropdowns take any of the 10 render-scope actions, grouped under
    **Selected Layers** / **All Layers** / **Other**: *This Scene* and *All
    Scenes* (per group), *Active Layer Only*, *Resume — Skip Done*, *Retry
    Failed*, *Native F12*, *Open Render Settings*, *Render Jobs*, and *None*. Each action is
    described on the [Pie Menus](../features/pie_menus.md#f12-render-pie) page.

### :material-toggle-switch: Mode Pie

Puts the mode switches — Still, Animation, Rest — on ++shift+alt+q++. Eight slots.

Master toggle **Enable Mode Pie**, off by default. Layout on the [Pie Menus](../features/pie_menus.md#mode-pie) page.

### :material-file-tree: Tree Icon Pie

Opens one cascade property of a tree row from ++ctrl+shift+f++.

Master toggle **Enable Tree Icon Pie**, off by default. Its **Acts On** setting picks the row: **Active View Layer** (the default) or **Tree Selection** (the highlighted row). Slots and layout on the [Pie Menus](../features/pie_menus.md#tree-icon-pie) page.

### :material-key-plus: Keyframe Pie

Replaces Blender's native ++i++ menu with a pie of keyframing actions. Eight slots.

Master toggle **Enable Keyframe Pie**, off by default.

To change its key, turn the pie on. Then open **Pie Shortcuts** on the [Hotkeys](#hotkeys) sub-tab. With Show Advanced on, the field in the middle of the pie grid works too.

### :material-key-minus: Clear Pie

Puts a pie of keyframe-clearing actions on ++alt+i++. Eight slots.

Master toggle **Enable Clear Pie**, off by default.

Change its key the same way as for the [Keyframe Pie](#keyframe-pie).

??? info "Still and Anim sub-pies"
    The Clear Pie can also show opt-in *Still* and *Anim* mode sub-pies. Each one
    has its own set of slots.

### :material-window-restore: Editor Scope

Picks which editors get the keyframe pies.

Turn an editor off to leave its own shortcuts alone. This section only shows while a keyframe pie is enabled.

??? info "The editor list"
    This section only appears while at least one keyframe pie is enabled.

    A checkbox each for 3D Viewport, Properties, Graph Editor, Dope Sheet, NLA,
    Shader, Image, Movie Clip, Sequencer and Outliner. Editors left off keep the
    native ++i++ behaviour.

### :material-plus-box: Add Context

What ++ctrl+n++ creates in the Takes tree.

??? info "The three choices"
    **Add ViewLayer**, **Add Scene** and **Add Take** each pick what ++ctrl+n++
    makes, or *Ask (show menu)* to choose every time. All three start at *Ask*.

### :material-code-braces: Tokens

| Setting | Default | What it does |
|---------|---------|--------------|
| **Separator** | `_` | The character or characters that join name parts. Up to three. |

??? info "Where the separator applies"
    It is used everywhere: [naming templates](#syntax) and
    [Smart Output](../features/smart_output.md#separators) alike. A button beside
    the field copies the token so you can paste it into a template.

## :material-monitor-multiple: Sync

**Viewport Sync** mirrors viewport tool settings across scenes, so switching takes doesn't change your tool setup.

Master toggle **{{ pref('viewport_sync_enabled').label }}**, on by default.

??? info "What can be synced"
    The master toggle gates individual sub-toggles: *Transform Orientation +
    Pivot*, *Snap Settings*, *Proportional Edit*, *Mirror Axes*, *Auto-Merge*,
    *Lock Object Mode*, and *UV Settings*. The sub-toggles show only with
    [Show Advanced](index.md#show-advanced) on.

    The full feature is on the [Viewport Sync](../features/viewport_sync.md) page.

## :material-format-list-checks: Every Workflow Setting

Everything on the Workflow tab that is not covered above.

??? info "Every workflow setting"
    | Setting | What it does |
    | --- | --- |
    | **Font/Text** | Template for Text data slot names. Tokens: {object}, {sep} |
    | **Rebuild Cache on Open** | Rebuild the add-on's cache automatically when you open a file an older version saved. When disabled, you get a warning instead and the panels stay shut until you rebuild |
    | **UV Settings** | Mirror UV-related edit settings across all scenes (Live Unwrap, UV Sync Selection) |
