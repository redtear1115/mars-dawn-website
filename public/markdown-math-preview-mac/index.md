# Markdown math, drawn on your Mac.

Write inline math as `$…$` and display math as `$$…$$`. MarsDawn draws it with KaTeX. `\(…\)` and `\[…\]` are **not** drawn as math.

## Write it like this

````markdown
Euler's identity is $e^{i\pi} + 1 = 0$. A circle's area is $A = \pi r^2$.

$$
\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt{\pi}
$$

$$\sum_{k=1}^{n} k = \frac{n(n+1)}{2}$$

$$
\begin{aligned}
(a+b)^2 &= a^2 + 2ab + b^2 \\
(a-b)^2 &= a^2 - 2ab + b^2
\end{aligned}
$$

$$
|x| = \begin{cases} x & \text{if } x \ge 0 \\ -x & \text{if } x < 0 \end{cases}
$$

```math
\bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i
```
````

![MarsDawn on a Mac, Markdown source with dollar-sign math on the left and the drawn formulas on the right.](https://marsdawn.southern-light.dev/assets/screens/math-en-2360.png)

- Inline: no space just inside the `$` signs, and the whole expression on one line.
- Display: a `$$` block that spans several lines needs a blank line before and after it.
- A code block marked `math` is drawn as display math too.
- Math works in table cells and headings.
- A `$` inside code is left alone. To be sure of a literal dollar sign, write `\$`.

## Where it's drawn

- **Mac preview.** Open the file and the formulas sit next to the source (⌘2).
- **Quick Look.** Select the file in Finder and press Space.
- **PDF from the app.** File ▸ Export as PDF… draws the formulas into the page.
- **Command line.** The free `marsdawn export` tool draws them too and doesn't need the app: `marsdawn export notes.md`. It needs macOS 15 or later.
- **iPhone and iPad.** Open the file in MarsDawn and the page you read has the formulas drawn. MarsDawn there reads files; it doesn't edit them.

## If your agent wrote `\(…\)` or `\[…\]`

Some agents write math this way. MarsDawn doesn't draw these two forms, so you see brackets and raw TeX:

| In the file | On screen |
|---|---|
| `\(a^2 + b^2\)` | `(a^2 + b^2)` |
| `\[ \int_0^1 x \, dx \]` | `[ \int_0^1 x , dx ]` |

Support for these two forms is tracked in [mars-dawn-kit#309](https://github.com/redtear1115/mars-dawn-kit/issues/309). It's in the backlog with no date. For now, have your agent rewrite them. Paste this:

```
Rewrite all the math in this Markdown file to use dollar signs:
- \(x\) becomes $x$, with no space just inside the dollar signs, on one line.
- \[x\] becomes a display block: $$ on its own line, the formula, $$ on its own line, with a blank line before and after the block.
- Don't put a multi-line $$ block inside a list item or a quote.
- Inside a block, leave no blank lines, don't start any line with "+ " or "- ", and don't put = on a line by itself.
- Write a dollar sign that means money as \$.
Leave code blocks and everything else unchanged.
```

## Used `$` and still see source?

- Text sits directly above or below a multi-line `$$` block: add a blank line.
- There's a blank line inside the block: remove it.
- A multi-line block is inside a list item or quote: move it out, or write it as one line of `$$…$$`.
- A line in the block starts with "+ " or "- ", or is just `=`: join it to the line above.
- Inline `$…$` is split over two lines, or written `$ x $`: keep it on one line and drop the inner spaces.
- `\begin{align}` has no `$$` around it: wrap it.

## What KaTeX can do here

[KaTeX's support table](https://katex.org/docs/support_table) is the reference, with these differences:

- Chemistry commands `\ce` and `\pu` need an extension that MarsDawn doesn't include.
- Link and image commands inside a formula (`\href`, `\url`, `\includegraphics`) are turned off.
- A macro defined with `\gdef` doesn't carry over to the next formula.

A misspelled command shows in red, and when KaTeX can't parse a formula you see its source in red. In a Markdown file over about 256 KB, formulas stay as source.

## Next

- Handing someone a PDF: [Print & PDF](/pdf/), or from a command, [Markdown to PDF](/markdown-to-pdf/).
- Options for scripts and agents: [Command Line](/cli/).
- Not sure how to open the file? [How to open .md files on Mac](/view-markdown-on-mac/).
- Everything else MarsDawn does: [Features](/features/).

## Try it on your Mac

MarsDawn is free to download. Try everything for 14 days, then unlock it once for USD 9.99. No subscription, no account. It needs macOS 26 or later.

[Download and try it free](https://apps.apple.com/app/id6812925073)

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
- [繁體中文](https://marsdawn.southern-light.dev/zh-hant/markdown-math-preview-mac/index.md): Markdown 裡的數學公式用 $ 和 $$ 寫，MarsDawn 在 Mac 上畫出來。哪些寫法可以、\(…\) 會顯示成什麼，附一段請 agent 改寫的提示詞。
- [简体中文](https://marsdawn.southern-light.dev/zh-hans/markdown-math-preview-mac/index.md): Markdown 里的数学公式用 $ 和 $$ 写，MarsDawn 在 Mac 上画出来。哪些写法可以、\(…\) 会显示成什么，附一段让代理改写的提示词。
- [日本語](https://marsdawn.southern-light.dev/ja/markdown-math-preview-mac/index.md): Markdown の数式を $ と $$ で書くと、Mac の MarsDawn が描画します。使える書き方、\(…\) の表示、エージェントに直してもらうプロンプトも紹介。
- [Deutsch](https://marsdawn.southern-light.dev/de/markdown-math-preview-mac/index.md): Schreib Formeln in Markdown mit $ und $$ und sieh sie auf dem Mac gezeichnet. Was geht, was aus \( \) wird, und ein Prompt für deinen Agenten.
- [Français](https://marsdawn.southern-light.dev/fr/markdown-math-preview-mac/index.md): Écrivez vos formules Markdown avec $ et $$ et voyez-les dessinées sur Mac. Ce qui marche, ce que devient \( \), et un prompt pour votre agent.
- [Español](https://marsdawn.southern-light.dev/es/markdown-math-preview-mac/index.md): Escribe fórmulas en Markdown con $ y $$ y míralas dibujadas en tu Mac. Qué funciona, en qué se convierte \( \) y un prompt para tu agente.
- [한국어](https://marsdawn.southern-light.dev/ko/markdown-math-preview-mac/index.md): Markdown 수식을 $와 $$로 쓰면 Mac의 MarsDawn이 그려 줍니다. 되는 표기와 \(…\)가 보이는 모습, 에이전트에게 고치게 하는 프롬프트까지 담았습니다.
