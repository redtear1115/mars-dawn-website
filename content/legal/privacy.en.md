# Privacy Policy

How MarsDawn, the Markdown app for Mac, iPhone and iPad, handles your information.

Last updated 2026-12-20

> **By default, the MarsDawn app collects no data about you.** There is no account and no advertising. Optional usage statistics stay off until you choose *Share*, and your documents and settings stay on your devices.

## The website

The app and this website are two different things. The website's analytics do not apply to the app, and the app collects nothing by default (optional in-app usage statistics are described below). A website visit can be recorded only here, on marsdawn.southern-light.dev.

This site uses **Google Analytics 4**, loaded through **Google Tag Manager**. Every visitor starts with analytics denied: Google's Consent Mode sends only a cookieless ping with no analytics cookie and no persistent identifier, until you choose *Accept* in the banner. Choosing *Decline*, or making no choice at all, keeps it that way, and choosing *Decline* after a prior *Accept* turns analytics back off immediately and removes the cookies below. Change your choice at any time with the "Cookie settings" link in the footer of every page. The choice itself is stored only in your browser's local storage, never in a cookie of ours. Team members can also store an internal flag in their browser's local storage via a URL parameter so this site does not load Google Tag Manager or send analytics requests; regular visitors do not have this flag and are unaffected.

Once you accept, Google Analytics sets its own cookies (`_ga` and `_ga_<measurement id>`) and records:

- **Page views and referrer.** Which page was viewed, and the referring address when the browser sends one.
- **Approximate location, device and browser.** A coarse location derived from your IP address (city level at most), your device type, operating system and browser — none of it precise enough to identify you.
- **Outbound clicks and scroll depth.** Google Analytics' enhanced measurement records clicks that leave the site, such as the link to the Mac App Store, and how far you scroll down a page.
- **IP addresses.** Google Analytics 4 does not log or store IP addresses.
- **What is not recorded.** No account, because the site has none. No document, and nothing you type. No cross-site advertising, and no profile of you. Requests the app makes for theme files under `/themes/` are skipped, and are not sent on. The theme simulator and gallery on `/themes/new/` and `/themes/gallery/` run entirely in your browser and send no theme data to Google Analytics either.
- **Retention.** Google keeps this data for 14 months, then deletes it.
- **Where it's processed.** Google Tag Manager and Google Analytics are operated by Google; your data may be processed in the United States as well as other countries where Google operates.
- **The host.** Cloudflare hosts the site and, like any host, sees your IP address while it answers the request. That log belongs to the host. It is not the analytics above.

## Optional usage statistics in the app

By default, the MarsDawn app does not collect any usage data. In versions that offer optional **Usage Statistics** (introduced in iOS 1.1.0 and Mac 1.2.4), collection stays off unless you choose *Share* on the consent prompt or turn on *Share usage statistics* in Settings. Choosing *Don't Share*, closing the prompt, or ignoring it leaves collection off and does not affect any feature.

You can change your choice at any time in Settings (*MarsDawn › Settings › Privacy* on Mac, or the Settings button on the home screen on iPhone and iPad). Turning *Share usage statistics* off stops collection immediately, resets the app's analytics identifier and data on your device, and clears the local reading history stored for reopen counts. Data already sent is not deleted.

When *Share usage statistics* is on, MarsDawn uses **Google Analytics for Firebase** to record:

- **Feature usage and document types.** High-level events such as opening or reading a document (using broad active-time and scroll-depth ranges), using the outline, search or links, AI handoff actions (the kind of action, the assistant you picked and the number of lines as a range, never the text), exporting, printing, sharing, trial or purchase steps, and open errors, together with the document type (`md`, `pdf`, `html`, `json`, `yaml`, `txt`, `image` or `other`).
- **Signals worked out on your device.** How a document was opened (for example from Finder, the sidebar or the command line); whether you had opened it before and whether it has changed since; how long ago it was last modified, as a range; whether it looks like agent output (it is in a `.claude/plans` folder, was opened with the `marsdawn` command, was modified less than a minute before, or was made with *New from Clipboard*); whether it changed while open and whether you then viewed the change; and, for agent output, a sign that you worked through it (for example you used *Copy for AI*, or jumped around it with the outline or search and kept reading), with the time since it was written as a range. Events from one reading share a random ID made for that reading. None of these includes the file's name, path or contents.
- **Firebase's own events.** Firebase may also record some basic events by itself, such as first open, session start, and app or operating system updates.
- **App and device context.** The app version, platform (`mac` or `ios`), device model and operating system version.
- **Random app identifier.** A randomly generated Firebase app-instance identifier. It is not linked to your identity or Apple Account.
- **Approximate region.** A coarse region inferred from your IP address. Granular location and device data collection is turned off in Google Analytics.
- **Purchase and license status.** Your general license state (`trial`, `unlocked` or `expired`) and trial, purchase or restore events. Payment details stay with Apple.
- **What is never collected.** MarsDawn never collects document contents, file names, file paths, clipboard text, or anything you type. It is not used for advertising, and there is no cross-app tracking.
- **Retention and processing.** Google keeps this data for 14 months, then deletes it. Google Analytics for Firebase is operated by Google; data may be processed in the United States and other countries where Google operates.

**Reading history on your device.** While *Share usage statistics* is on, MarsDawn keeps a record for up to 500 files you open, so it can tell whether you reopened a file or whether it changed: a salted SHA-256 hash of the file's path, plus the file's size, its modification time and the time you last opened it. Only the path is hashed. MarsDawn does not send the salt, the hashes, the sizes or the exact times. Like other app settings, this record may be included in your device backups.

## Launch survey

From 26 October to 8 November 2026, MarsDawn ran a short survey on Google Forms. Filling it in was up to you, and during the survey the app itself collected nothing.

- **What it collects.** Your answers and the email address you type. Nothing else.
- **The email.** It's used to send a code to the first 500 respondents. If you don't tick the update box, it's deleted within 30 days after the codes are sent. If you tick it, it's kept only to send MarsDawn version-update emails, each with a one-click unsubscribe, until you unsubscribe.
- **The answers.** After the survey closes they're kept without the email, and they may appear anonymised and aggregated in a published summary.
- **Never shared or sold,** and never used for anything else.
- **Where it's stored.** Google Forms stores the responses with Google, under Google's privacy policy.
- **Deletion.** To have your response or email deleted sooner, write to support@southern-light.dev.

## What stays on your Mac

- **Your documents.** MarsDawn reads and writes only the files and folders you open, save or choose. They are never uploaded anywhere by the app.
- **Your settings.** Appearance, preview theme, window layout and the image preference are stored in the app's own preferences on your Mac.
- **Folder access you grant.** When you let MarsDawn show images or page files from a folder, or choose a notes folder, the app keeps a macOS bookmark so it can open that folder again. A folder you open in the sidebar stays readable and writable by MarsDawn until you remove it in Settings, not just while its window is open. You can remove folders at any time in MarsDawn › Settings.

## When MarsDawn uses the internet

MarsDawn works fully offline. It connects to the internet only **when you choose to**: for a document that refers to the web, for a link you paste into *Open URL…*, for the theme gallery, or to send usage statistics if you turned them on. For documents:

- **Markdown documents.** Web images are blocked by default. They load only after you click *Load Images* in the preview or choose *View › Load Web Images*, or if you turn on *Load remote images automatically* in Settings. Downloading them to the document's folder is a separate command, described below. Nothing else a Markdown document refers to is loaded from the web.
- **HTML documents.** An HTML document opens static: its code doesn't run and nothing is loaded from the web. If a document contains code that could run, you can choose *View › Run This Document* for that document. Its code then runs until you stop it, the document reloads or you close the window. That choice is never remembered, and it isn't a setting. While it runs, the document can send data over the network, and read images, style sheets, fonts and media in its folder and the folders inside it. The code that runs can include code the document downloads from https sites. That code isn't in the file and can change at any time. Those sites see the request, as any website does. Code from plain http addresses doesn't run.

MarsDawn loads web content over https only. A plain http address is never loaded, in any setting, and MarsDawn does not rewrite it to https. In a Markdown document, the preview shows a placeholder in its place.

When web content loads, your Mac requests it directly from the servers that host it. Like any web request, this lets those servers see your IP address and what was requested. MarsDawn's developer receives none of this information.

Links you click in the preview open in your default web browser, under that browser's own privacy practices. Audio and video never play by themselves.

If you choose *Edit › Download Web Images to Document Folder…* (on Mac, from version 1.2.4) and click *Download* in the dialog that lists the hosts, MarsDawn downloads https web images linked in your Markdown document directly from the sites that host them, not through any MarsDawn server. It requests each image at the address written in the document. It follows up to three redirects, to https addresses only; a redirect can lead to a host that wasn't listed. This command downloads nothing until you click *Download*. MarsDawn adds no account, cookie, saved password, identifier or other document data to the request, and does not sign in to any site. The request identifies the app as MarsDawn; like any web request, the servers it reaches see your IP address and what was requested. Downloaded images are saved in an `assets` folder next to the document, and their links in the document are changed to point to those files.

If you choose *File › Open URL…* (on Mac, from version 1.2.5), paste a public https link and click *Open*, MarsDawn downloads that Markdown file directly from the site that hosts it, not through any MarsDawn server. For file and note pages on GitHub, Gist, GitLab, Bitbucket and HackMD, it requests the service's raw-text address instead. It follows up to three redirects, to https addresses only. Nothing is downloaded until you click *Open*, and MarsDawn does not save the link. MarsDawn adds no account, cookie, saved password, identifier or document data to the request, and does not sign in to any site. The request identifies the app as MarsDawn; like any web request, the servers it reaches see your IP address and what was requested.

If you open *Settings › Appearance › Get More Themes…*, choose *Check for Theme Updates*, or install or update a theme, MarsDawn downloads the theme list, previews and theme files from marsdawn.southern-light.dev. Themes update automatically only during these downloads, never in the background. The request carries no account, identifier, cookie or document data; like any web request, our host Cloudflare sees your IP address and which files were requested. *Report Theme…* makes no request from the app: it only opens a GitHub or email link in your browser or mail app.

## Siri, Shortcuts and Spotlight

MarsDawn offers actions for Siri, the Shortcuts app and Spotlight, such as creating a document or adding a note. When you use them, the text you provide is passed to MarsDawn on your Mac and saved only where the action says (a new document, or the `Inbox.md` file in the notes folder you chose). Speech you dictate to Siri is handled by Apple under [Apple's Privacy Policy](https://www.apple.com/legal/privacy/).

## Exporting and printing

PDF export and printing happen on your Mac. The PDF is saved where you choose. Printing goes through macOS to the printer you pick.

## The marsdawn command-line tool

The optional `marsdawn` command-line tool, distributed separately, also runs entirely on your Mac. It reads the Markdown file you name and writes the PDF you ask for. It loads web images only when you pass `--allow-remote-images`.

## Children

By default, the MarsDawn app does not collect data from anyone, including children. Even when optional usage statistics are turned on, the app collects no account, name or personal profile, and only records the usage data described above. A visit recorded on the website is not an account, and it is not used to identify anyone.

## Purchases

MarsDawn is sold through the App Store, for Mac, iPhone and iPad. Apple processes the purchase under its own terms, and the developer never receives your payment details.

## Changes to this policy

If MarsDawn ever starts handling data differently, this page will be updated before that version is released, and the date at the top will change.

## Contact

Questions about privacy: [support@southern-light.dev](mailto:support@southern-light.dev)
