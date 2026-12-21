# Inherited an old codebase? Get a map before any changes.

Taking over an old project, someone else's or your own from years ago? Don't start by asking your agent to fix things. Ask it for a tour first: entry points, main modules, one path through the data, danger spots and what it isn't sure about, in one Markdown file with a Mermaid flowchart. Then check that tour against the code.

## Before the first prompt

- If the project has a `CLAUDE.md` or `AGENTS.md`, open it first. Claude Code reads `CLAUDE.md` at the start of every session and Codex reads `AGENTS.md` before doing any work, so an old instruction can send your agent somewhere you didn't expect.
- If the project is in git, run `git status` and note what's already changed.

## 1. Ask for a tour, not a change

```
I'm taking over this project. Don't edit, move or delete any file, and don't install anything. Don't run the app, tests or scripts without asking me first. The only file you write is TOUR.md.

Read the code and write TOUR.md with these sections:

1. What it does: three lines at most.
2. Entry points: every place execution starts (servers, CLI commands, cron jobs, queue workers), each with its location and function name.
3. Main modules: one row each: path, what it's for, what calls it.
4. One path, end to end: pick the most important entry point and follow it step by step, from input to stored result. Each step gives its location and function.
5. A Mermaid flowchart of that path: one node per step, numbered like the list above. Put every label in double quotes. Draw inferred links as dashed arrows.
6. Danger spots: code that deletes, migrates, sends or pays; shared global state; anything important with no tests.
7. Not sure: every guess, every call you couldn't follow, and every part you didn't read.

Write every location as `path:line` in backticks. Don't cite a line you haven't opened. Mark each claim (read) if you opened the code, (inferred) if it comes from names, comments or docs, or (unknown). Where comments or the README disagree with the code, say so. Don't copy keys, passwords or personal data into the file.
```

On a big project, ask for one folder or one path at a time. A shorter tour is one you can finish checking.

## What you should get back

A made-up shop backend:

````markdown
# Tour: shop-backend

## What it does

Takes orders from the web shop, charges the card and emails a receipt.

## Entry points

- `server.js:12` `start()`: starts the HTTP server. (read)
- `jobs/receipts.js:8` `run()`: emails receipts for orders that don't have one yet. (read)

## Main modules

| Path | What it's for | Called by |
|---|---|---|
| `routes/orders.js` | Checks the request, then calls checkout | `server.js` (read) |
| `services/checkout.js` | Prices the cart, charges the card, saves the order | `routes/orders.js` (read) |
| `db/orders.js` | Reads and writes the orders table | checkout, receipts job (read) |

## One path: placing an order

1. `routes/orders.js:21` `createOrder()` checks the request body. (read)
2. `services/checkout.js:14` `priceCart()` adds up the total. (read)
3. `services/checkout.js:40` `charge()` calls the payment provider. A declined card gets a 402. (read)
4. `db/orders.js:9` `insertOrder()` saves the order. (read)
5. `jobs/receipts.js:8` `run()` picks it up later and emails the receipt. (inferred: both use the `receipt_sent` column, and I found no direct call)

## Flowchart

```mermaid
flowchart TD
    S1["1. createOrder()<br/>routes/orders.js:21"] --> S2["2. priceCart()<br/>services/checkout.js:14"]
    S2 --> S3["3. charge()<br/>services/checkout.js:40"]
    S3 -->|"paid"| S4["4. insertOrder()<br/>db/orders.js:9"]
    S3 -->|"declined"| E["Return 402"]
    S4 -.->|"inferred"| S5["5. run()<br/>jobs/receipts.js:8"]
```

## Danger spots

- `services/checkout.js:40`: charges the card before the order is saved. If the save fails, the customer has paid and there is no order. (read)
- `jobs/receipts.js:8`: sends email to real customers. (read)
- I found no tests for `services/checkout.js`. (read)

## Not sure

- What runs `jobs/receipts.js`, and how often. There is no crontab in the repo. (unknown)
- I didn't read `admin/`. (unknown)
````

![MarsDawn on a Mac with TOUR.md open, Markdown source on the left and the drawn order flowchart on the right.](https://marsdawn.southern-light.dev/assets/screens/tour-en-2360.png)

Any viewer that draws Mermaid will do. On a Mac, MarsDawn can show the source and the drawn flowchart side by side (⌘2), and when a diagram won't draw, the preview shows [Mermaid's error message](/mermaid-preview-mac/).

One thing that stops a chart from drawing is parentheses in an unquoted label: `A[createOrder()]` fails, `A["createOrder()"]` works. To start a flowchart of your own, use the [flowchart template](/templates/flowchart/).

## 2. Check it against the code

1. In git: run `git status` again. The only new thing should be `TOUR.md`.
2. Read "Not sure" first. That's where the map is blank.
3. Print every line the tour cites (from the project root, in a Unix shell):

   ```sh
   grep -oE '`[^` ]+:[0-9]+`' TOUR.md | tr -d '`' | sort -u | while IFS=: read -r f n; do printf '%s:%s  %s\n' "$f" "$n" "$(sed -n "${n}p" "$f")"; done
   ```

   A missing file, a blank line or a line that doesn't match the claim means that section is unchecked. Have the agent redo it.
4. Walk the one path in the source, in order. Does each step really lead to the next? Are branches or error returns missing? Search for other callers: `grep -rn "priceCart" .`
5. Look at the flowchart. For every solid arrow, you should be able to point to the line that makes that step happen next. If you can't, treat it as a guess.
6. Once this path holds up, move to the next entry point. When you find a mistake, have the agent fix `TOUR.md`, so the copy you keep is the corrected one.

## 3. Spot the guesses

"(read)" is the agent's own label, not proof, so spot-check those too. Look harder when you see:

- A cited line that doesn't contain the function it names.
- Words like "probably", "likely", "typically" or "should".
- A description that only repeats the name: "`UserManager` manages users."
- A tidy explanation with no line number.
- Calls routed through event names, strings, reflection or config. Ask: "Which line makes this call?"

## Before you change anything

Once the tour matches the code, ask for a plan before any edit, and [review the plan](/reviewing-agent-plans/) before it runs.

## Next

- How to read what your agent writes: [Reading what your agent hands back](/reading-agent-output/).
- Using Claude Code on a Mac: [Let the agent open what it wrote](/claude-code-markdown-viewer/).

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
- [Which .md files to read first](https://marsdawn.southern-light.dev/too-many-markdown-files/index.md): A reading order for a day's worth of agent .md files: what waits on you, what changes code or data, what says it's done, and what you can skip.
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
- [繁體中文](https://marsdawn.southern-light.dev/zh-hant/understand-legacy-codebase/index.md): 讓 agent 改舊專案之前，先叫它寫一份 Markdown 導覽和 Mermaid 流程圖。附可直接複製的提示詞、範例導覽，以及怎麼抓出猜的和寫錯的地方。
- [简体中文](https://marsdawn.southern-light.dev/zh-hans/understand-legacy-codebase/index.md): 让代理改旧项目之前，先叫它写一份 Markdown 导览和 Mermaid 流程图。附可直接复制的提示词、范例导览，以及怎么抓出猜的和写错的地方。
- [日本語](https://marsdawn.southern-light.dev/ja/understand-legacy-codebase/index.md): AI エージェントに古いコードを触らせる前に、Mermaid フローチャートつきの案内書を Markdown で書かせる。コピーできるプロンプト、サンプル、確かめ方も。
- [Deutsch](https://marsdawn.southern-light.dev/de/understand-legacy-codebase/index.md): Bevor dein KI-Agent alten Code anfasst, lass ihn eine Tour in Markdown mit Mermaid-Flussdiagramm schreiben. Prompt zum Kopieren, Beispiel und Prüfweg.
- [Français](https://marsdawn.southern-light.dev/fr/understand-legacy-codebase/index.md): Avant que votre agent IA ne touche à l’ancien code, faites-lui écrire une visite guidée en Markdown avec un organigramme Mermaid. Prompt, exemple, vérification.
- [Español](https://marsdawn.southern-light.dev/es/understand-legacy-codebase/index.md): Antes de que tu agente de IA toque código antiguo, pídele un recorrido en Markdown con un diagrama de flujo Mermaid. Prompt, ejemplo y cómo comprobarlo.
- [한국어](https://marsdawn.southern-light.dev/ko/understand-legacy-codebase/index.md): 에이전트가 오래된 코드를 건드리기 전에, Mermaid 순서도를 담은 Markdown 안내서부터 쓰게 하세요. 복사해 쓰는 프롬프트, 예시, 확인하는 방법을 담았습니다.
