---
icon: material/folder-cog
description: "Name Blender render output from tokens, so every shot and variant lands in the right folder."
---

# Smart Output

Smart Output builds your render paths out of tokens instead of names you type by hand.

You write the pattern once. Every render fills in the current scene, take, camera and frame.

## :material-toggle-switch: Enabling Smart Output

1. Open the **Output** panel in Blender's Properties editor.
2. Turn on **Use Patterns** in the **Smart Output** row.
3. Write your **Folder** and **File Name** patterns using tokens.

Smart Output replaces the standard output path in that panel.

{{ ui_howto('smart-output-enable') }}

## :material-tune: Output Panel Controls

**Save** chooses which files a render writes. It is gray while **Use Patterns** is off. Each pattern field below has its own buttons.

{{ ui_view('output-lesson', 560, until='Scene_ViewLayer_001_Take_001_0001.png', marks=['Use Patterns', 'Standard + Compositor', 'TKS_PT_dir_pattern_actions', 'tks.browse_directory']) }}

??? ui-notes "What the numbers mean"
    1. **Use Patterns** turns Smart Output on. The patterns then name your files.
    2. **Save** picks which files a render writes: the image, the File Output nodes, or both.
    3. **The arrow** opens the actions of this field: build the pattern, insert a token, reset or clear it.
    4. **The folder button** picks the output folder. Hold ++shift++ and click to open it in your file explorer.

??? info "What each choice in Save does"
    | Choice | What a render writes |
    |--------|----------------------|
    | **Standard + Compositor** | The image in the output path, and what the File Output nodes write. |
    | **Standard Only** | Only the image in the output path. The File Output nodes write nothing. |
    | **Compositor Only** | Only what the File Output nodes write. An animation still writes its frames to the output path. |

    **Nothing Saved** shows in red when a preset or a script turned both off. Pick one of the other choices.

??? info "More controls in these rows"
    | Control | What it does |
    |---------|--------------|
    | **▾ per-field dropdown** | Each pattern field's actions in one place: **Build Syntax**, **Make Absolute** / **Make Relative** (directory fields only), an **Insert Token** quick-pick of the field's most-used tokens, **{{ op('tks.reset_directory').bl_label }}**, **Clear Last Token**, and **Clear All**. |
    | **{{ op('tks.sync_brackets').bl_label }}** (red refresh icon) | Appears beside a field only when its tokens use a bracket style other than the current preference; click to convert them. Curly `{...}` tokens do not count. |
    | **Version** | A closed part of the Output panel. Its title shows the number, such as **1.0**. It is the value the `{rev}` token resolves to, kept per scene or per view layer (**{{ pref('smart_output_render_version_scope').label }}** in Preferences). Its refresh button scans the output folder and continues from the highest version found on disk. |

## :material-code-tags: Token Syntax

A token is a name in brackets. Square brackets are the default style.

```
[view_layer]_[camera]_####.[file_format]
```

That resolves to something like `Front_3-4_CamHero_0001.png`.

Blender's own `####` frame padding keeps working. The preview shows the real frame number.

To pick tokens from a list, open [Build Syntax](#build-syntax-token-builder) from the ▾ dropdown beside a pattern field.

!!! note "Why this wiki writes `{take}` and your fields show `[take]`"

    The rest of the wiki writes tokens with curly braces, because that is what the
    naming templates use and it reads cleanly next to Blender's `####`. In your
    output fields, type the style you picked below — square by default. Blender
    reads curly braces there as its own path templates.
    So **{{ op('tks.sync_brackets').bl_label }}** does not convert `{curly}` tokens.

### :material-code-brackets: Bracket Styles

Choose the style you like with **{{ pref('smart_output_bracket_style').label }}**, under *Preferences > Workflow > Render > Render Output*.

After you change it, the status bar says for a few seconds how many output fields still use the old brackets. Those fields turn red. **{{ op('tks.sync_brackets').bl_label }}** converts them.

With **{{ pref('smart_output_auto_sync_brackets').label }}** on, the change converts them for you: every output field of every scene in the open file, and the add-on's two default names. A field that holds a `{token}` in curly brackets is left alone and counted, because Blender's own path templates use them. The setting is off by default.

??? info "All seven styles"
    | Style | Syntax | Example |
    |-------|--------|---------|
    | Square | `[token]` | `[view_layer]_####` |
    | Curly | `{token}` | `{view_layer}_####` |
    | Angle | `<token>` | `<view_layer>_####` |
    | Parens | `(token)` | `(view_layer)_####` |
    | Percent | `%token%` | `%view_layer%_####` |
    | Dollar | `$token$` | `$view_layer$_####` |
    | Hash | `#token#` | `#view_layer#_####` |

## :material-format-list-bulleted: Available Tokens

These few cover most jobs:

| Token | Resolves to |
|-------|-------------|
| `{scene}` | Active scene name |
| `{view_layer}` | Active View Layer name |
| `{take}` | Active Take name |
| `{camera}` | Active camera name |
| `{rev}` | Render version number |
| `{frame}` | Current frame, four digits |
| `{engine}` | Render engine |
| `{file_format}` | Output file format |
| `{date}` | `YYYY-MM-DD` |


??? info "The complete token list"
    **Context**

    | Token | Resolves To |
    |-------|-------------|
    | `{scene}` | Active scene name |
    | `{view_layer}` / `{viewlayer}` | Active View Layer name |
    | `{take}` | Active Take name (the old spelling `{version}` keeps working) |
    | `{take_number}` | Running take number — the active take's position in its list; pad explicitly like `{take_number:02d}` |
    | `{scenegroup}` | Scene Group name |
    | `{viewlayer_group}` | View Layer Group name (`{vlgroup}` still resolves as a legacy alias) |
    | `{group}` | Node group / parent name |
    | `{camera}` | Active camera name |
    | `{marker}` | Current timeline marker |

    **Object / Material Context**

    | Token | Resolves To |
    |-------|-------------|
    | `{object}` | Target object name |
    | `{type}` | Object type (`MESH`, `ARMATURE`, …) |
    | `{material}` | Material name |
    | `{collection}` | Collection name (use `{collection:N}` for indexed product collections) |
    | `{world}` | World name |
    | `{parent}` | Parent name (for node trees) |
    | `{action}` | Action name |

    **Render**

    | Token | Resolves To |
    |-------|-------------|
    | `{engine}` | Render engine (`CYCLES`, `BLENDER_EEVEE` …) |
    | `{preset}` | Active render preset name |
    | `{samples}` | Render samples count |
    | `{render_type}` | `still` or `animation`, from the take's Still & Animation Mode |
    | `{resolution_x}` | Resolution X as set on the scene, before the percentage |
    | `{resolution_y}` | Resolution Y as set on the scene, before the percentage |
    | `{resolution_x_scaled}` | Width in pixels of the image you actually get, after the percentage (`{res_x}` still resolves to this) |
    | `{resolution_y_scaled}` | Height in pixels of the image you actually get, after the percentage (`{res_y}` still resolves to this) |
    | `{resolution_percentage}` | Resolution percentage (`{res_pct}` still resolves) |
    | `{region_width}` | Render region width in pixels, before the percentage — the full width when no region is set |
    | `{region_height}` | Render region height in pixels, before the percentage — the full height when no region is set |
    | `{region_width_scaled}` | Render region width in pixels, after the percentage |
    | `{region_height_scaled}` | Render region height in pixels, after the percentage |
    | `{rev}` | Render version number, per scene or per view layer; a bare `{rev}` pads per the preference, `{rev:03d}` overrides |
    | `{subrev}` | Render sub-version for small iterations (`v{rev:03d}.{subrev:02d}` → `v002.03`); resets to 0 when the version bumps |
    | `{frame}` | Current frame, 4-digit zero-padded |
    | `{file_format}` | Output file format (`png`, `exr` …) |
    | `{color_depth}` | Color bit depth |
    | `{compression}` | Compression setting |

    **Camera**

    | Token | Resolves To |
    |-------|-------------|
    | `{focal_length}` | Lens length in mm |
    | `{fstop}` | F-stop label (`f2.8`, `f16` …) |

    **Animation**

    | Token | Resolves To |
    |-------|-------------|
    | `{frame_start}` | Scene start frame |
    | `{frame_end}` | Scene end frame |
    | `{frame_step}` | Frame step — how many frames the range skips per rendered frame |
    | `{frame_range}` | `start-end` |
    | `{fps}` | Frames per second |
    | `{duration}` | Duration in seconds |
    | `{slot}` | Active action slot name (Blender 5.1+) |
    | `{motion_blur}` | Motion blur status |
    | `{shutter}` | Shutter speed |

    **Variant**

    | Token | Resolves To |
    |-------|-------------|
    | `{product}` | Product name (use `{product:N}` for index N) |
    | `{state}` | Active state (alias for `{variant}`) |
    | `{part}` | Part name (use `{part:N}`) |
    | `{variant}` | Active variant (use `{variant:N}`) |
    | `{variant_tag}` | Active variant tag (use `{variant_tag:N}`) |
    | `{variant_index}` | Numerical index of active variant |

    **Date / Time**

    | Token | Resolves To |
    |-------|-------------|
    | `{timestamp}` | `YYYYMMDD_HHMMSS` |
    | `{date}` | `YYYY-MM-DD` — or your own format: `{date:%Y%m%d}` → `20260705` |
    | `{time}` | `HH-MM-SS` — or your own format: `{time:%H%M}` → `1432` |
    | `{Y}` `{M}` `{D}` | Year / month / day (zero-padded) |
    | `{h}` `{m}` `{s}` | Hour / minute / second (zero-padded) |

    **File / System**

    | Token | Resolves To |
    |-------|-------------|
    | `{blend_name}` | `.blend` filename without extension (`{blend}` still resolves) |
    | `{blend_dir}` | Folder containing the `.blend` (`{blend_folder}` still resolves) |
    | `{blend_name_lib}` / `{blend_dir_lib}` | Library-blend variants of the two above |
    | `{user}` | OS username |
    | `{hostname}` | Computer name |
    | `{workspace}` | Active workspace name |

    **Cascade Overrides**

    | Token | Resolves To |
    |-------|-------------|
    | `{tks_action}` | Cascade-resolved action override |
    | `{tks_camera}` | Cascade-resolved camera override |

    **Index**

    Only for names, such as take, variant, action and marker names. Not for render paths.

    | Token | Resolves To |
    |-------|-------------|
    | `{index}` | Auto-incrementing number |
    | `{index:03d}` | Same, zero-padded to N digits |

    **Node Context** (for File Output / Compositor sockets)

    | Token | Resolves To |
    |-------|-------------|
    | `{node_name}` | Node name (`{node}` still resolves) |
    | `{label}` | Node label (or name if blank) |
    | `{input}` | Input socket name |
    | `{socket}` | Socket name |

??? tip "Make your own"
    Anything the built-ins don't cover, you can add yourself: **[Custom Tokens](custom_tokens.md)** read live values from the Scene, View Layer, Render settings or Camera (or hold fixed text) — defined in Preferences → Workflow → Token, no scripting involved. That page includes a tutorial and a 50-token example library.

## :material-gesture-tap-button: Build Syntax (Token Builder)

**Build Syntax** assembles a pattern by clicking instead of typing. Open it from the ▾ dropdown beside a pattern field. File Output slots and the stamp note have a pencil button instead.

The pattern appears twice, and a searchable token table fills the rest.

{{ ui_view('token-builder', marks=['//renders/[scene]', '[scene]', 'Object', '[world]']) }}

??? ui-notes "What the numbers mean"
    1. **The editable field** on top holds the pattern. You can type into it.
    2. **The movable chips** below show the same pattern piece by piece.
    3. **The token groups** sit on the left. Click one to see its tokens.
    4. **A token row** shows the token with its result and description.

Your edits stay in a draft. Nothing reaches the real field until you click the red **Apply** checkmark.

??? info "Working in the popover"
    Every token-capable field carries it — the Smart Output **Folder** / **File Name** rows, the naming-template fields in Preferences, and File Output node fields (a File Output node's per-slot rows use an inline pencil ✏️ launcher instead).

    **The editable field on top.** Type into it directly. The red **Apply** checkmark appears beside the pattern field as soon as the draft differs from the field's live value; only clicking that checkmark writes the pattern back. For a directory pattern the field carries the same absolute/relative badge and browse-folder button as the Output panel row. Beside it, a ▾ dropdown holds **Copy**, **Make Absolute** / **Make Relative** (directory patterns only), **Reset to Default**, **Clear Last Token** and **Clear All**. Below the field, the resolved result is previewed live — or a red *Invalid Syntax* message with the reason (see [Path Validation](#path-validation)).

    **The movable chips below.** One chip per token or literal, each showing its current resolved value underneath. Click a chip to select it (click again to deselect), then step it left or right with ◀ / ▶, send it to the start or end with the far arrows, or delete it with ✕. A leading `//` root is pinned to the far left — it can't be moved, and no chip can slide in front of it.

    **The token table.** The list on the left holds the token groups, each with its token count. Click a group to see its tokens as rows: the token, what it resolves to right now (**Result**), and a **Description**. Clicking a token appends it to the end of the pattern in your configured bracket style. Tokens with nothing to resolve in the current context are dimmed as a hint.

    **Search.** Type three letters or more. The group list then shows only the groups with a match, each with its number of matches, and the table lists the matching tokens.

    **Favourites Only.** With the star on and no token starred, a boxed note says to star a token in Preferences. With tokens starred, the table lists only those: Blender's own tokens and separators too.

??? info "The header toggles"
    | Toggle | What it does |
    |--------|--------------|
    | **Blender tokens** (Blender logo) | Render-path fields only — marks the tokens Blender resolves natively. |
    | **Favourites Only** (star) | Render-path fields only — lists only the tokens you starred. |
    | **Source** (dropdown) | Render-path fields only — shows **All** tokens, only the **Built-in** ones, or only your **Custom** ones. |
    | **Chips** | Hides the movable chip row for a compact, field-only layout. |

??? note "Move and Remove need a selection"
    The move arrows and ✕ stay greyed out until a chip is selected — they only
    ever act on the currently selected chip, never the whole pattern.

??? info "Blender's own filepath tokens"
    On render-path fields — the Output panel rows and File Output node fields, not naming templates — the grid also offers Blender's native filepath tokens alongside the addon's. `####` (frame number, one `#` per digit), `//` (blend-relative root) and `../` (up one folder) appear as their own cells and are inserted verbatim, never rewritten to your bracket style.

    With the Blender-logo toggle on, tokens whose name matches a Blender filepath token — `{scene}`, `{camera}`, `{fps}`, `{resolution_x}`, `{blend_name}`, `{node_name}`, … — are marked with the Blender logo in the grid.

## :material-alert-circle-check: Path Validation

Patterns are checked as you type. A bad field turns red and the preview line names the reason.

A render directory must start with `//` (blend-relative) or an absolute path. An empty Folder or File Name turns red as well.

No render starts while a field is red: Batch Render names each take, field and reason in a prompt, and a render of a single take refuses too. Blender's own ++f12++ cannot be stopped, so it warns and you press ++esc++. A token that does not exist, or brackets that do not match, also turn the field red.

A field with a token that does not exist also gets a red ✖ button. It opens **{{ op('tks.repair_missing_tokens').bl_label }}**, which lists the unknown tokens and every field that uses them. Pick **Strip** to remove them in one undo step. **Close gaps the strip leaves** also removes the separator each token left behind. **Also strip the default names** includes the default names in the settings; ++ctrl+z++ does not undo those.

When Takes can repair the field, a red wrench button appears beside it. It fills an empty field with its default, puts `//` in front of a folder with no root, and closes brackets that were left open. Hover it to see what it will write.

??? info "The three checks"
    - **Writable root** — a render directory must start with `//` or an absolute path (`C:/`, a POSIX `/` root, a UNC share). Anything else, including an empty directory, would render to an unpredictable location.
    - **Absolute / relative badge** — the directory field's icon shows an `A` (absolute) or `R` (blend-relative) letter badge. It is a read-only indicator; switching is done with **Make Absolute** / **Make Relative** in the field's ▾ dropdown, which stays grayed out until the `.blend` file has been saved.
    - **Separator syntax** — a separator only makes sense *between* two values, so a pattern that starts with a separator token, ends with one, or puts two in a row is flagged as invalid syntax.

    Validation runs everywhere: the Output panel rows, File Output nodes, and inside the Build Syntax popover.

## :material-vector-link: File Output Nodes

A File Output node's **Directory** and **File Name** fields carry the same ▾ dropdown, validation and badges as the Output panel rows.

Select the node in the Compositor to edit its fields in the node editor's **Smart Output** sidebar panel, with a live preview per field.

??? info "What the dropdown holds here"
    **Build Syntax**, **Make Absolute** / **Make Relative** (directory only), the **Insert Token** quick-picks, **Reset to Default**, and **Clear Last Token** / **Clear All** — plus the same writable-root validation and absolute/relative badge on the directory field. Multi-slot nodes get a Build Syntax launcher per output slot.

## :material-rename-box: Rename Timeline Markers { #rename-timeline-markers }

**{{ op('tks.rename_markers').bl_label }}** sits at the foot of the Marker menu in the animation editors. It renames the markers with a Smart Output pattern, so shot markers carry the same tokens as your files.

## :material-minus: Separators

Separator tokens give you stable spacing without hardcoding characters.

Use `{sep}` for the configurable, project-wide character. Use `{sep1}`–`{sep5}` for fixed delimiters — folders versus fields versus versions.

??? info "What each separator produces"
    | Token | Default Character |
    |-------|-------------------|
    | `{sep}` | Main separator (configurable in *Preferences > Workflow > Pie & Misc > Tokens*; default `_`) |
    | `{sep1}` | `-` |
    | `{sep2}` | `.` |
    | `{sep3}` | (space) |
    | `{sep4}` | `/` (path) |
    | `{sep5}` | `__` (double underscore) |
