# Too many .md files from your agent? Read these first.

A plan, a spec, a progress report, a research summary, a handoff note. By the afternoon there are ten, and they all look important. They aren't equally so. Sort them with one question: what happens if I don't read this one?

**Read what's waiting for your answer first, then what's about to change code or data, then what says it's done. For the rest, the conclusion is enough, and some files you can leave unopened.**

## The reading order

| Order | The file | How you spot it | How much to read |
|---|---|---|---|
| 1 | Waits for your answer | A question, a choice between options, "please confirm", "blocked" | The question, the options and the facts they rest on. Answer it now. |
| 2 | Is about to change code or data | A plan with steps not yet run, such as a migration | Every step before it runs, starting with the ones you can't undo. |
| 3 | Says the work is done | "Done", "all tests pass", "fixed", and you're about to merge it or build on it | The conclusion, then check one claim yourself. |
| 4 | Only tells you something | Research, comparisons, progress updates | The conclusion. Come back for the rest when you need it. |
| 5 | Is out of date, or was never meant for you | An old version of a plan, the agent's scratch notes, logs | Don't read it. |

If a file fits two rows, treat it as the higher one. A progress report that ends with "Should I go ahead?" belongs in row 1.

When a plan comes out on top, here's how to review it: [Reviewing an agent plan in five minutes](/reviewing-agent-plans/).

## Thirty seconds per file

Before you read anything in full, look at four things:

1. **The title and headings.** What kind of file is this?
2. **The conclusion.** If there's none at the top or the bottom, ask the agent to add one before you read on.
3. **Questions for you.** Check the end of the file too.
4. **What it touches.** File paths, commands, and anything that deletes, migrates, deploys, sends or pays.

Give it a row and move to the next one. Don't start reviewing while you're still sorting.

In a terminal, three commands give you a first pass over what changed in the last 24 hours:

```
# the files, newest first
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec ls -t {} +

# lines that may be asking you something
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec grep -HniE 'approv|confirm|decid|decision|blocked' {} +

# lines that may be hard to undo
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec grep -HniE 'delete|drop|migrat|force|deploy|publish' {} +
```

Keyword searches miss things. No match doesn't mean a file is safe.

## Skipping is fine. Approving unread isn't.

- If you haven't read a plan, tell the agent to hold it. Silence isn't a yes.
- If you only read the conclusion, you haven't checked the work. Say so when you pass it on.

## Make the next batch easier to sort

Paste this into the instruction file your agent reads (`CLAUDE.md` for Claude Code, `AGENTS.md` for Codex):

```
When you write a Markdown file for me to read:
- Start with "Needs your decision": each question, the options, your recommendation, and what you'll do if I don't answer. If there is nothing, write "Nothing to decide".
- Then "Conclusion", three lines at most.
- Then "What this changes": files, data and commands. Mark anything that can't be undone, and wait for my yes before you run it.
- Say what you checked and what you didn't.
- One file per task. Update it instead of writing a new one. If you do replace a file, write "Superseded by <file>" on the first line of the old one.
```

Your agent won't follow this every time. When these parts are missing, send the file back before you read it.

## When the pile comes from a colleague

Someone sends you a long AI-written document to review. Before you open it, ask three things:

1. What do you want me to decide?
2. Which parts have you read and checked yourself?
3. Where should I start?

If there's no answer to the first one, it isn't ready for review.

On a Mac, MarsDawn can open your agent's working folder in a sidebar and sort its files by date modified, newest first: [Keep the agent's working folder beside you](/markdown-folder-viewer-mac/).

## Next

- [Reviewing an agent plan in five minutes](/reviewing-agent-plans/)
- [Reading what your agent hands back](/reading-agent-output/)
- [Why AI output still needs a human reader](/reviewing-ai-output/)
- [Agent skill](/claude-code-markdown-viewer/)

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
- [Markdown editor exports a blank PDF: what to check](https://marsdawn.southern-light.dev/markdown-blank-pdf/index.md): Why a Markdown editor can export a blank PDF and how to check it: pale dark-theme text, an empty file, the wrong text encoding, or images still loading.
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
- [繁體中文](https://marsdawn.southern-light.dev/zh-hant/too-many-markdown-files/index.md): agent 一天丟來一堆 .md，讀不完？照順序來：先看等你回答的，再看會改程式或資料的，然後是說做完的。附 30 秒分流法和交件格式。
- [简体中文](https://marsdawn.southern-light.dev/zh-hans/too-many-markdown-files/index.md): 代理一天丢来一堆 .md，读不完？按顺序来：先看等你回答的，再看会改代码或数据的，然后是说做完的。附 30 秒分流法和交件格式。
- [日本語](https://marsdawn.southern-light.dev/ja/too-many-markdown-files/index.md): エージェントが 1 日に出す .md を読む順番。あなたの返事を待つもの、コードやデータを変えるもの、完了を告げるもの、そして読まなくていいもの。
- [Deutsch](https://marsdawn.southern-light.dev/de/too-many-markdown-files/index.md): Eine Lesereihenfolge für die .md-Dateien eines Agententags: was auf dich wartet, was Code oder Daten ändert, was sich für erledigt erklärt und was du überspringen kannst.
- [Français](https://marsdawn.southern-light.dev/fr/too-many-markdown-files/index.md): Un ordre de lecture pour une journée de fichiers .md d’agent : ce qui attend votre réponse, ce qui touche au code ou aux données, ce qui se dit terminé, et ce qu’on peut sauter.
- [Español](https://marsdawn.southern-light.dev/es/too-many-markdown-files/index.md): Un orden de lectura para los archivos .md que deja un agente en un día: lo que espera tu respuesta, lo que cambia código o datos, lo que se da por terminado y lo que puedes saltarte.
- [한국어](https://marsdawn.southern-light.dev/ko/too-many-markdown-files/index.md): 에이전트가 하루 동안 쏟아낸 .md 파일을 읽는 순서입니다. 내 답을 기다리는 것, 코드나 데이터를 바꾸는 것, 끝났다고 하는 것, 그리고 건너뛰어도 되는 것.
