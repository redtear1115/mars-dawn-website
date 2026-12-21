# Markdown editor exports a blank PDF: what to check.

A blank PDF often comes from one of these: pale text from a dark theme on white paper, a file that is empty or not saved, a text encoding the exporter cannot read, or images and diagrams that had not finished loading.

Here is how to check, and what MarsDawn does when you export a PDF on a Mac.

## Five things to check first

1. **Check whether dark mode made the text white.** Some Markdown editors print your dark editor palette onto white paper, leaving white or pale text on a white page. Switch to a light theme and export again, or press Select All (`⌘A`) in your PDF viewer to see whether invisible text is there.
2. **Make sure the file is saved and not empty.** An unsaved tab or an empty `.md` file can give you a blank export. Open the file in a plain text editor to check that your Markdown is saved on disk.
3. **Check text encoding.** If the `.md` file uses UTF-16 or a legacy encoding instead of UTF-8, some converters fail silently or stop early. Save a UTF-8 copy and try exporting again.
4. **Test without remote images or complex diagrams.** Exporters built on a web view sometimes snapshot the page before web images, math fonts, or Mermaid diagrams finish loading. Export a copy without remote image URLs to see if the rest of the document appears.
5. **Open Print preview before saving.** If the editor shows a print preview sheet first, check whether pages appear there. Blank pages in the preview mean the issue happened before the PDF file was written, not in your PDF viewer.

## What MarsDawn does when you export a PDF on a Mac

MarsDawn is a native Markdown editor for macOS that previews and exports PDFs from the same layout engine.

- **You preview the PDF before saving.** Both File ▸ Export as PDF… (⌥⌘E) and File ▸ Print… (⌘P) open the Print & Export sheet first, showing the rendered pages and page count before you save or print.
- **Exports always use light colors on white paper.** Even when you edit in dark mode, MarsDawn renders print and PDF exports in your theme's light palette on white paper, so dark-mode text never vanishes into the page.
- **The exporter waits for diagrams, math fonts and images.** MarsDawn waits up to 20 seconds for Mermaid diagrams, KaTeX math, fonts and images to settle before laying out pages, and reports an error if that wait times out. If a Mermaid diagram has a syntax error, MarsDawn prints the diagram's source code and flags a warning below the preview rather than dropping the rest of the document.
- **An empty file gives you a blank page.** A file that is empty, or has only front matter or comments, still exports. In the default Document layout you get one blank page.
- **Some files are read-only or refused.** The Mac app opens a text file that is not UTF-8 as read-only, with a Save As UTF-8… bar. The command-line tool stops with an error for it. Export as PDF… and Print… are turned off for plain-text, JSON and YAML files. A file over 16 MiB is refused with an error. If you do not unlock MarsDawn after the 14-day trial, you cannot read, edit, export or print documents in the app. The free `marsdawn` command-line tool still exports them.
- **Web images are blocked unless you allow them.** Remote `https://` images show a placeholder instead of stalling export (pass `--allow-remote-images` in the CLI to include them). Plain `http://` images are never loaded.

## Try it in the app or from the command line

MarsDawn is free to download on the Mac App Store: try everything for 14 days, then unlock it once for USD 9.99. No subscription, no account. It needs macOS 26 or later.

[Download MarsDawn free on the Mac App Store](https://apps.apple.com/app/id6812925073)

Prefer Terminal, a script, or an agent check? Install the free `marsdawn` command-line tool (macOS 15 or later; needs no app installed):

```
brew install redtear1115/tap/marsdawn
marsdawn export notes.md --json
```

With `--json`, `marsdawn export` returns `ok`, `output`, `pages` and `diagramErrors` on success. On failure it returns an `error` (such as `input_too_large` or `export_failed`) and a non-zero exit code. An empty file is not an error, so it still reports `ok`.

## Next

- Exporting Markdown with tables and code highlighting: [Exporting Markdown tables and highlighted code to PDF](/markdown-tables-code-pdf/).
- Three PDF layouts (Document, Handbook and Handout): [Print & PDF](/pdf/).
- Command-line export with tables, Mermaid diagrams and KaTeX math: [Markdown to PDF](/markdown-to-pdf/).
- What MarsDawn does not do (including trial and file-type limits): [What MarsDawn doesn't do](/limits/).

## More

- [MarsDawn](https://marsdawn.southern-light.dev/index.md): Read and review your agent's Markdown, JSON and YAML natively on Mac: live preview, Mermaid, KaTeX, Quick Look, PDF export. Free to try, USD 9.99 once.
- [Features](https://marsdawn.southern-light.dev/features/index.md): A native Mac editor for Markdown, JSON and YAML: live preview, Mermaid and math, themes, plus clean PDF and print pages for meetings and records.
- [Your writing stays on your Mac](https://marsdawn.southern-light.dev/yours/index.md): MarsDawn has no account, no sync and no cloud. Your Markdown documents stay on your Mac, in the files and folders you choose.
- [Try free, pay once](https://marsdawn.southern-light.dev/pay-once/index.md): MarsDawn is free to download. Try everything for 14 days, then unlock it once for USD 9.99. No subscription, no account.
- [Print & PDF](https://marsdawn.southern-light.dev/pdf/index.md): Preview your Markdown, then print it or save it as a PDF on your Mac, in Document, Handbook or Handout layout, with diagrams and code colors intact.
- [A Mac app](https://marsdawn.southern-light.dev/native/index.md): A Markdown editor that is a real Mac app: native windows and tabs, autosave, version history, Quick Look in Finder and a text editor that behaves like a Mac.
- [What MarsDawn doesn't do](https://marsdawn.southern-light.dev/limits/index.md): No sync, no editing on iPhone or iPad, no plugins, no accounts. Themes, but no custom CSS. Know before you buy.
- [Support](https://marsdawn.southern-light.dev/support/index.md): Get help with MarsDawn, the Markdown editor for macOS.
- [Privacy Policy](https://marsdawn.southern-light.dev/privacy/index.md): MarsDawn collects no data by default. Optional usage statistics stay off until you consent, and your documents and settings stay on your devices.
- [How to open .md files on Mac](https://marsdawn.southern-light.dev/view-markdown-on-mac/index.md): How to open a Markdown file: on a Mac, choose File > Open... in MarsDawn, or double-click the .md file. On iPhone, tap Open and pick the file.
- [Mermaid preview on Mac](https://marsdawn.southern-light.dev/mermaid-preview-mac/index.md): See Mermaid diagrams drawn next to your Markdown on a Mac: live preview, Quick Look and PDF export. A broken diagram shows its error and the line.
- [Markdown math on Mac](https://marsdawn.southern-light.dev/markdown-math-preview-mac/index.md): Write math in Markdown with $ and $$ and see it drawn on your Mac. What works, what \( \) turns into, and a prompt to fix your agent's file.
- [Quick Look for Markdown](https://marsdawn.southern-light.dev/quicklook/index.md): MarsDawn's Quick Look renders Markdown in Finder when you press Space, with Mermaid, KaTeX and highlighted code. It keeps working after the trial ends.
- [Copy for AI](https://marsdawn.southern-light.dev/copy-for-ai/index.md): Copy selected text with its file path and line numbers, then paste it into Claude Code or any agent. MarsDawn does this on your Mac, with no IDE or plugin.
- [Move from HackMD to your Mac](https://marsdawn.southern-light.dev/from-hackmd/index.md): Download your HackMD notes as .md files and read them in MarsDawn on your Mac. How to download every note, use a GitHub repo, and keep your images working.
- [Markdown to PDF](https://marsdawn.southern-light.dev/markdown-to-pdf/index.md): Convert Markdown to PDF on a Mac with the free marsdawn command-line tool. Install it with Homebrew and run one command: tables, math, Mermaid and code.
- [Exporting Markdown tables and highlighted code to PDF](https://marsdawn.southern-light.dev/markdown-tables-code-pdf/index.md): Export Markdown tables and highlighted code to PDF with MarsDawn or the free marsdawn command line: light syntax colors, wrapped long lines, and limits for big tables.
- [MarsDawn compared: VS Code preview, Obsidian, QLMarkdown, LynxOffice](https://marsdawn.southern-light.dev/vs/index.md): For anyone choosing how to read and review Markdown on a Mac, often what an agent wrote. Every cell below comes from the vendor's own pages or our own check, all on 16 October 2026, except MarsDawn's PDF cell, updated on 7 November 2026; products change, so a cell can go stale. MarsDawn's price is the one that applies from 13 January 2027. If you spot a mistake, write to the address on Support.
- [MacMD Viewer vs. MarsDawn](https://marsdawn.southern-light.dev/vs/macmd-viewer/index.md): MacMD Viewer is a read-only Markdown viewer for USD 19.99. MarsDawn edits and previews side by side: free for 14 days, then USD 9.99 once.
- [Best Markdown viewer for Mac (2026)](https://marsdawn.southern-light.dev/best-markdown-viewer-mac/index.md): Eight Markdown viewers for Mac compared by price, Mermaid, math, PDF, live reload, Quick Look and native vs Electron, with who each one suits.
- [Command Line](https://marsdawn.southern-light.dev/cli/index.md): The free marsdawn command-line tool for Mac: export Markdown to PDF from a shell, a script or an LLM agent, with JSON output. Install it with Homebrew.
- [marsdawn for agents](https://marsdawn.southern-light.dev/cli/agents/index.md): A reference for AI agents and scripts that call marsdawn to turn Markdown into PDF: commands, JSON output, schemas, exit codes and requirements.
- [Agent skill](https://marsdawn.southern-light.dev/cli/skill/index.md): One file your coding agent loads to open Markdown it wrote in MarsDawn for your review, and to install marsdawn, export Markdown to PDF and read the JSON result.
- [MCP server](https://marsdawn.southern-light.dev/cli/mcp/index.md): marsdawn has no AI model of its own, so it doesn't matter which agent wrote the Markdown. Call it from the CLI, a skill file, or the marsdawn-mcp MCP server: all three run the same export.
- [Token-efficient review](https://marsdawn.southern-light.dev/token-efficient-review/index.md): A person reviews the rendered page in MarsDawn, never read back into the agent's context. The tool call itself returns a compact JSON result, not the rendered content, so calling it is cheap too.
- [Viewing Markdown elsewhere vs. MarsDawn](https://marsdawn.southern-light.dev/vs/markdown-preview-tools/index.md): How MarsDawn compares to reading Markdown in VS Code's built-in preview, a browser extension, or Claude Desktop's file preview: what each renders, and what it takes to open one file.
- [Themes](https://marsdawn.southern-light.dev/themes/index.md): Four built-in preview themes, each light and dark, plus a curated gallery you open from Settings in MarsDawn for Mac. Quick Look uses your theme.
- [Build a theme](https://marsdawn.southern-light.dev/themes/new/index.md): Pick colours and a handful of style options, see them applied to a sample document live, and submit your theme as a GitHub issue. No install, no git.
- [Make a theme with your agent](https://marsdawn.southern-light.dev/themes/agents/index.md): MarsDawn theme reference for AI agents: each theme.json field with type and range, the CLI loop that checks and renders it, a hand-off link, and how to submit.
- [Theme gallery](https://marsdawn.southern-light.dev/themes/gallery/index.md): Browse preview themes for MarsDawn, each reviewed by the developer, filter them by scenario, and report a problem with one. Build your own in the browser.
- [Sharing exported PDFs](https://marsdawn.southern-light.dev/sharing-exported-pdfs/index.md): Export an agent's Markdown to PDF and hand it to a colleague who doesn't read Markdown and won't install anything. No syntax, no app and no account needed to open it.
- [Why AI output still needs a human reader](https://marsdawn.southern-light.dev/reviewing-ai-output/index.md): AI-written Markdown still has to be understood by a person, not trusted on sight. MarsDawn pairs the rendered page with the source, and draws Mermaid diagrams and KaTeX math, so structure is legible at a glance.
- [Reading what your agent hands back](https://marsdawn.southern-light.dev/reading-agent-output/index.md): AI agents hand back their work as Markdown: plans, specs, progress reports. What people who build agents say about checkpoints and failures, why that output is hard to read, and a five-minute checklist for reviewing a plan.
- [Agent transparency](https://marsdawn.southern-light.dev/agent-transparency/index.md): Anthropic's guide to building agents asks for transparency: show the planning steps. What it says, what it doesn't, and why the steps usually end up as a Markdown file someone has to read.
- [Reviewing an agent plan](https://marsdawn.southern-light.dev/reviewing-agent-plans/index.md): A six-step way to review the plan an AI agent hands you before it runs, in about five minutes and in any editor, with a worked example.
- [Which .md files to read first](https://marsdawn.southern-light.dev/too-many-markdown-files/index.md): A reading order for a day's worth of agent .md files: what waits on you, what changes code or data, what says it's done, and what you can skip.
- [Understand a legacy codebase with an AI agent](https://marsdawn.southern-light.dev/understand-legacy-codebase/index.md): Before your AI agent touches old code, have it write a tour in Markdown with a Mermaid flowchart. A prompt to copy, a sample, and how to check it.
- [Agent design patterns](https://marsdawn.southern-light.dev/agent-design-patterns/index.md): Reflection, tool use, planning and multi-agent collaboration, as Andrew Ng described them, and what each tends to hand back for you to read.
- [How we test](https://marsdawn.southern-light.dev/how-we-test/index.md): A test passed on one Mac and failed on another. The product was fine; the test was reading the screen's colours. How we layer our tests, and four habits you can copy.
- [Changelog](https://marsdawn.southern-light.dev/changelog/index.md): What changed in each version of the MarsDawn app and the free marsdawn CLI.
- [Roadmap](https://marsdawn.southern-light.dev/roadmap/index.md): What's in progress and what's next for MarsDawn on Mac, iPhone and iPad, by version. No dates, and unscheduled ideas are marked.
- [Editor's reading notes](https://marsdawn.southern-light.dev/reading-notes/index.md): Six short notes on what the people building AI agents actually argue — Anthropic, Chip Huyen, Lilian Weng, Harrison Chase, LangChain and Andrew Ng — and what each one means for the person who has to read what such an agent hands back.
- [Reading notes: Anthropic](https://marsdawn.southern-light.dev/reading-notes/anthropic-building-effective-agents/index.md): Anthropic's December 2024 guide for people building agents separates workflows from agents and describes five workflow patterns, including one where a second LLM call reviews the first. What that means for what lands in your folder.
- [Reading notes: Chip Huyen](https://marsdawn.southern-light.dev/reading-notes/chip-huyen-agents/index.md): Chip Huyen's January 2025 essay on agents splits their actions into read-only and write actions. Why that split is a fast way to spot the line in a plan worth a closer look before you approve it.
- [Reading notes: Lilian Weng](https://marsdawn.southern-light.dev/reading-notes/lilian-weng-llm-agents/index.md): Lilian Weng's widely cited 2023 survey describes an LLM agent as a brain plus planning, memory and tool use. What each part tends to leave behind for you to read, and the limitation she names in plans that don't adjust to surprises.
- [Reading notes: Harrison Chase](https://marsdawn.southern-light.dev/reading-notes/harrison-chase-what-is-an-agent/index.md): Harrison Chase's 2024 definition of an agent and his spectrum of agentic behavior, and his case for observability as a system moves along it — read from the side of whoever reads the file it hands back.
- [Reading notes: LangChain (Jess Ou)](https://marsdawn.southern-light.dev/reading-notes/langchain-what-is-an-agent/index.md): LangChain's 2026 “What is an AI agent?” by Jess Ou echoes Harrison Chase's 2024 definition and describes a pipeline for evaluating agents automatically. Where that pipeline still hands a step to a person, and where it doesn't.
- [Reading notes: Andrew Ng](https://marsdawn.southern-light.dev/reading-notes/andrew-ng-design-patterns/index.md): Across five letters in The Batch, Andrew Ng ranks reflection, tool use, planning and multi-agent collaboration by how reliable and predictable he finds each one — and what that ranking suggests about how closely to check each one's output.
- [Templates](https://marsdawn.southern-light.dev/templates/index.md): Markdown templates for the documents an agent writes and you read: a spec, a flowchart and meeting notes, each with a prompt for your agent.
- [Spec template](https://marsdawn.southern-light.dev/templates/spec/index.md): A Markdown spec template with requirements, a Mermaid flow diagram and acceptance criteria. Your agent fills it in; you review it in MarsDawn.
- [Flowchart template](https://marsdawn.southern-light.dev/templates/flowchart/index.md): A Mermaid flowchart template in Markdown, with the steps written out below it. Preview it on a Mac and export it to PDF.
- [Meeting notes template](https://marsdawn.southern-light.dev/templates/meeting-notes/index.md): A Markdown meeting notes template with decisions and action items, each with an owner. Your agent writes it up; you check it in MarsDawn.
