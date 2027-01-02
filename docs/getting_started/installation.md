---
icon: material/download
description: "Install Takes for Blender, the shot and scene management add-on for Blender 5.2 LTS or newer."
---

# Installation

## :material-check-circle-outline: Requirements

- **Blender 5.2 LTS** or newer. On Blender 5.0 or 5.1, stay on the last Takes release that supports your version.
- Windows, macOS, or Linux

## :material-download: Download

Sign in to your account on [niwo.eu](https://niwo.eu/) and open **Downloads**. The latest version of Takes is there as a ZIP.

!!! warning "Do Not Unzip"
    Blender installs addons directly from the `.zip` file. Do **not** extract it before installing.

## :material-puzzle-plus: Install in Blender

1. Open Blender and go to **Edit > Preferences > Add-ons**.
2. Click **Install from Disk...** (top-right dropdown).
3. Navigate to the downloaded `.zip` file and select it.
4. Enable the addon by checking the box next to **Takes for Blender**.

## :material-check-all: Verify Installation

After activation, a new **Takes** tab appears in the **3D Viewport sidebar** — press ++n++ in the 3D Viewport to toggle the sidebar if hidden, then click the **Takes** tab.

You see the Takes panel with its mode buttons at the top. Pick **Context** in the panel menu at the top right to see the **Takes Tree**. It shows your scenes and View Layers.

!!! tip "First Launch"
    On first launch with default settings, the addon automatically enables
    **Auto-Assign** for cascade actions.
    This means animation data is managed per-View Layer out of the box.

## :material-update: Updating

To update to a newer version:

1. Go to **Edit > Preferences > Add-ons**.
2. Find **Takes for Blender** and click the dropdown arrow.
3. Click **Remove**.
4. Restart Blender.
5. Follow the installation steps above with the new `.zip`.

!!! note "Settings Persistence"
    Your addon preferences are saved to a JSON file and persist across updates
    as long as **Autosave Preferences** is enabled (default).

!!! tip "Files changed under a running Blender"
    If the add-on's files change while Blender runs, a red **Add-on Changed** warning appears in the Takes panel. Save your file and click **Restart Blender** there. See [Warnings](../interface/navigation_panel.md#warnings).
