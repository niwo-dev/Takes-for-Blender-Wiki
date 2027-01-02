---
icon: material/lifebuoy
---

# Getting Help

When something goes wrong and you want to send it to us, with the files that show what happened.

## :material-file-document-alert: Report a Problem from Inside Blender

Open **Help** → **Report a Problem…** in Blender's top bar. A **Problem Report** panel opens in the 3D View sidebar, on the Takes tab. Work down its steps, then press **Send by Email**.

1. **Answer 3 questions**, or press **Skip**.
2. **Topic**: pick what it is about, and say if you can make it happen again.
3. **Show the problem**: press **Start Recording**, repeat it, then press **Stop and Collect**. Your topic decides which parts of Takes write detailed log lines.
4. **Look for crash logs**: Takes finds Blender's last crash file.
5. **Check the files**: untick any file you do not want to send.
6. **External Files for Review**: paste a link to a big file, or press **Skip**.
7. **Send the email**: tick the agreement, press **Send by Email**, then press Send in your mail program.

Nothing leaves your computer until you press Send in your mail program. No .blend file goes into the report.

??? info "The steps in detail"
    - The Takes **Help** menu (the **?** icon) has the same entry.
    - Pressed in a Takes window, the report opens in that window. It also does if you hide the Takes tab from the sidebar in your preferences.
    - **Answer 3 questions**: what you did, what you expected, what happened instead.
    - **Topic**: the dropdown has 12 topics. **Not sure** is the default.
    - If you pick **I cannot, or Blender crashed or froze**, step 3 is left out.
    - **Show the problem**: Takes records what it does, not your screen. It stops by itself after 30 minutes.
    - The topic you pick decides which parts of Takes log in detail while you show the problem. With **Tags**, only the tag parts log. With **Batch rendering**, the batch render parts log.
    - **Not sure** switches on all parts, except the few that write on every redraw and would flush out the start of the problem.
    - Your saved log settings are not changed. When the recording ends, logging is as it was before.
    - **Look for crash logs**: Takes tells you if it was likely the cause. Press **Details** for more, or **Use Another File…** to pick a different file.
    - **Check the files**: each file has a tick box beside its name. Untick a file to leave it out. **Hide my user name in paths** is on by default. Object names and file names stay visible.
    - **Send the email**: tick the agreement first. **Send by Email** opens a new email with the report. Your report number is in the box above it, with a **Copy** button. Copy it to name your report when you ask us to delete it.
    - After you send, the panel shows a reminder and a thank-you. It closes by itself after a short countdown on the **Close** button.
    - Press **Delete Report** to throw a report away.

??? info "Links and files"
    - Only one link that starts with https:// is accepted.
    - Recommended sites: WeTransfer, Google Drive and OneDrive. A link to any other site is marked "not on the list" and may not be reviewed.
    - Takes never opens your link. It only prints it in the email.
    - If your mail program does not attach the zip, a folder opens instead. Drag the zip in from there. **Open Folder**, **Copy Address** and **Copy Text** help you finish by hand.
    - The report goes only to support@niwo.eu. Report files are deleted after 90 days, or sooner if you ask.
    - The developer reads every report and uses it to fix problems. If something is unclear, you may get an email from an address at niwo.eu.

??? info "Reports you already sent"
    - Takes keeps a copy of each report you send. Find the list under **Preferences** → **Developer** → **Support** → **Sent Reports**.
    - If you sent the same problem before, a box above **Send by Email** says so. **Show Sent Report** opens the old one. You can still send again.
    - More about the list: [Support](../preferences/debug.md#support).

??? info "The problem notice"
    - When Takes notices a problem, it can show a notice in the System warnings with **Send…** and **Don't Send**. The problem can be a crash, Blender not closed normally last time, or errors Takes wrote to its log.
    - It asks once if you want this. You can change it later under **Preferences** → **Developer** → **Support** with **Ask to Report Problems**.
    - The notice never opens a report by itself. Its **Details** fold lists what it found: the errors grouped by kind with counts, or the crash file.
    - The one-time question has two buttons: **Turn On** and **No Thanks**.
    - After **Don't Send**, or after you opened the email, Takes does not ask about that problem again. It asks only about new ones.
    - The arrow beside **Don't Send** stops the notice for a while: **Don't Ask This Session** or **Don't Ask Today**.
    - Takes only looks on this computer. Nothing is sent by itself.

## :material-power-plug-off: When Blender Does Not Start

The recording cannot catch a crash during start-up, so collect the files by hand.

1. In **Preferences**, open the Takes add-on.
2. Open the **≡** menu beside the search field, turn on **Show Advanced** and click **Developer**.
3. On **Logging**, turn on **Enable Debug Logging**. Open **Console** and, under **Levels**, turn on **Info**.
4. On **Topics**, tick **SYSTEM (Lifecycle & Background)**. Open it and tick **Init / Reloads**.
5. Start Blender again so it writes the log.
6. Open the Takes logs folder. Press the Windows key and R, paste `%APPDATA%\Blender Foundation\Blender\` and open your Blender version's folder, then `scripts\presets\takes_for_blender\logs`.
7. Find Blender's crash file, the newest file ending in `.crash.txt` in your temp folder. Press the Windows key and R, then type `%TEMP%`.
8. Email both files to support@niwo.eu.

??? info "If you set your own log folder"
    A **Folder** set under **Enable Debug Logging** replaces the default path in step 6.

## :material-forum: Community

Ask other artists on Discord: [Join the Takes Discord](#community "The Discord server opens soon") (opens soon).
