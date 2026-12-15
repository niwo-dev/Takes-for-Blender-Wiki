---
icon: material/lifebuoy
---

# Getting Help

When something goes wrong and you want to send it to us, with the files that show what happened.

## :material-file-document-alert: Report a Problem from Inside Blender

Open **Help** → **Report a Problem…** in Blender's top bar. The Takes **Help** menu (the **?** icon) has the same entry. A **Problem Report** panel opens in the Takes tab. Work down its six steps:

1. **Topic**: pick what it is about, and say whether you can make it happen again.
2. **Answer 3 questions**: what you did, what you expected, what happened instead. You can skip them.
3. **Show the problem**: Takes records what it does, not your screen. Repeat the problem, then press **Finish**.
4. **Check the files**: untick any file you do not want to send.
5. **External Files for Review**: paste a link to a big video or image, or press **Skip**.
6. **Send the email**: press **Send by Email**. Your mail program opens with one zip attached. Press Send there.

Nothing leaves your computer until you send that email yourself. No .blend file goes into the report.

??? info "Links and files"
    - Only one link that starts with https:// is accepted.
    - Recommended sites: WeTransfer, Google Drive and OneDrive. A link to any other site is marked "not on the list" and may not be reviewed.
    - Takes never opens your link. It only prints it in the email.
    - If your mail program does not attach the zip, drag it in from the folder that opens (**Open Folder**).
    - Object names and file names stay visible. **Hide my user name in paths** is on by default.
    - The report goes only to contact@niwo.eu.

## :material-power-plug-off: When Blender Does Not Start

The recording cannot catch a crash during start-up, so collect the files by hand.

1. In **Preferences**, open the Takes add-on, go to the **Developer** tab and turn on **Enable Debug Logging**. Under **SYSTEM (Lifecycle & Background)**, tick **Init / Reloads**.
2. Start Blender again so it writes the log.
3. Open the Takes logs folder. Press the Windows key and R, paste `%APPDATA%\Blender Foundation\Blender\` and open your Blender version's folder, then `scripts\presets\takes_for_blender\logs`.
4. Find Blender's crash file, the newest file ending in `.crash.txt` in your temp folder. Press the Windows key and R, then type `%TEMP%`.
5. Email both files to contact@niwo.eu.

??? info "If you set your own log folder"
    A **Folder** set under **Enable Debug Logging** replaces the default path in step 3.

## :material-forum: Community

Ask other artists on Discord: [Join the Takes Discord](#community "The Discord server opens soon") (opens soon).
