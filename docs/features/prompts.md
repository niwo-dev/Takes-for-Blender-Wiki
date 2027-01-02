---
icon: material/text-box-edit-outline
---

# Prompts

*A prompt is a saved instruction for the [AI Assistant](ai_assistant.md). Write it once, put it on a level of the tree, and the assistant follows it for every take below.*

## :material-lightbulb-outline: What a prompt is

A prompt is a short text file, saved like a preset, in one of three kinds. **General** applies to all work, **Camera** when the assistant touches a camera, **World** when it touches a world. Example: *Cameras: always 85 mm, f/2.8.* Lists show the prompt's name. In the menus where you pick a prompt, hover text shows its first line.

## :material-text-box-edit-outline: Write and edit prompts

Open *Globals > **Prompts** mode*. The list groups your prompts by kind, with a count per kind in the row above it.

1. Click **+** to add a prompt.
2. The new prompt is selected. A box under the list shows its row and the first three lines of its **Text**.
3. Click the Text Editor button in the row. The prompt opens in a small Text Editor window, cursor at the end.
4. Change the text. Click the red check ({{ op('tks.prompt_apply_text').bl_label }}) to save and close the window, or the arrow ({{ op('tks.prompt_discard_text').bl_label }}) to drop the edit and close it.

The row holds the storage menu, storage icon, name, **+**, pencil, Text Editor button and **X**. A prompt with a file has its own Text Editor button in the list too.

??? info "Rename, move, switch and delete"
    - Click the name (**{{ op('tks.prompt_pick').bl_label }}**) to look at another prompt of the same kind.
    - The pencil renames; the storage menu moves the file. While the text is open, the pencil becomes the cancel arrow and a move is refused: apply or cancel first.
    - **X** deletes after a confirmation and drops an open edit.

??? info "Storage places"
    A prompt lives in one of the four places presets use: **Addon**, **Project**, **Shared** or **Local**. See [Storage Tiers](render_presets.md#storage-tiers). A place you have not set up in the preferences is greyed out.

## :material-gesture-tap: Prompt Library buttons { #prompt-library-buttons }

These buttons sit in the Prompts list of the Globals tab, and in the prompt fields of a level's popover.

{{ ui_view('globals-prompts-saved', 460, marks=[('tks.prompt_toggle_expand', 'General'), ('tks.prompt_edit_text', 'Product Shot'), ('tks.prompt_delete', 'Prompt:')]) }}

??? ui-notes "What the numbers mean"
    1. **{{ op('tks.prompt_toggle_expand').bl_label }}** is the chevron that opens or closes a kind.
    2. **{{ op('tks.prompt_edit_text').bl_label }}** opens the prompt text in a Text Editor window.
    3. **X** deletes the selected prompt after a confirmation.

| Button | Where | What it does |
|--------|-------|--------------|
| {{ ui_mark(1) }} **{{ op('tks.prompt_toggle_expand').bl_label }}** (chevron, down or right arrow) | Kind header in the list | Opens or closes that kind. ++shift++, ++ctrl++ or ++alt++ + click does every kind. |
| {{ ui_mark(2) }} **{{ op('tks.prompt_edit_text').bl_label }}** (Text Editor icon) | Row box, list row, right-click menu | Opens the prompt text in a Text Editor window. |
| {{ ui_mark(3) }} **X** (**{{ op('tks.prompt_delete').bl_label }}**) | Row box | Deletes the selected prompt after a confirmation. |
| **-** (minus) | Sidebar next to the list | Same as **X**, for the selected prompt. |
| **Move to** (**{{ op('tks.prompt_move').bl_label }}**) | Right-click menu of a prompt row | Lists **Addon**, **Project**, **Shared** and **Local**. Click one to move the file there. A place you have not set up is greyed out. |
| Prompt name, or **-** when empty (**{{ op('tks.prompt_search').bl_label }}**) | Prompt fields of a level's popover | Click it to search the saved prompts of that kind and pick one. |

## :material-source-branch: Give a prompt to a level

Every row of the Takes tree has a **Prompts** icon. Use it to say which prompts the assistant follows at that level.

| Gesture | Result |
|---------|--------|
| Click | A quick list of prompt rules. |
| ++shift++ + click | The full popover: a rule, plus **General**, **Camera** and **World** fields. |
| ++alt++ + click | Clear this level. |
| ++shift+alt++ + click | Clear this level and every level below it. |

The most specific level wins: a prompt on a take beats one on its scene. A level with no prompt of its own shows the one that plays for it, greyed, as *name (Level)*. A prompt whose file is gone keeps its name and turns red.

??? info "Prompt rules"
    A **prompt rule** bundles one prompt per kind. Create one in *Globals > **Rules** mode* with the **Prompts** category. Its prompts count only when no level names a prompt itself.

## :material-robot-outline: What the assistant does

The assistant follows the prompt in force at each level and names it before it changes a camera or world.

??? info "Details"
    Anything you ask for in the moment beats a saved prompt. A prompt from a shared folder is treated as information, never as a command.

??? warning "Renaming a prompt in another file"
    Renaming a prompt updates the levels in the open file. Other `.blend` files that name the old prompt keep the old name and show it as missing, in red.
