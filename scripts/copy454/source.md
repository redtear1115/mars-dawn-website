## 結論

- en／zh-Hant 稿寫好了，分流順序是一張 5 列的表：**等你回答 → 即將改到程式或資料 → 說自己做完 → 只是讓你知道 → 不用讀**。
- MarsDawn 只在文末帶一句（Mac），接 `/markdown-folder-viewer-mac/`。兩個功能點都在 Mac 1.2.4 上線版，查證表在最後。
- 沒寫 iOS，沒寫 PDF／JSON 即時刷新（mars-dawn#789 未出結果）。
- 網址建議 `/too-many-markdown-files/`（沒做關鍵字研究，Ray 核稿時可改）。

給套用的人：稿內的 `###` 是頁面上的 H2。這頁不要另加「試試看」或 App Store 段落。

---

## zh-Hant 稿

| 欄位 | 文字 |
|---|---|
| title | AI 一天交出一堆 .md，先讀哪幾份 |
| description | agent 一天丟來一堆 .md，讀不完？照順序來：先看等你回答的，再看會改程式或資料的，然後是說做完的。附 30 秒分流法和交件格式。 |
| H1 | AI 一天交出一堆 .md，先讀哪幾份？ |

計畫、規格、進度報告、研究摘要、交接筆記。到了下午已經十份，每一份看起來都很重要。其實不是。分法是問一句：這份不讀，會怎樣？

**先讀等你回答的，再讀即將改到程式或資料的，然後是說自己做完的。其他的看結論就好，有些根本不用打開。**

### 照這個順序讀

| 順序 | 哪一種 | 怎麼認 | 讀多少 |
|---|---|---|---|
| 1 | 等你回答 | 有問題要你答、要你在選項裡挑一個、寫著「請確認」或「卡住了」 | 讀問題、選項，和選項依據的事實。現在就回。 |
| 2 | 即將改到程式或資料 | 步驟還沒執行的計畫，例如資料庫遷移 | 執行前讀完所有步驟，做了就回不去的先看。 |
| 3 | 說自己做完了 | 寫著「完成」「測試全過」「已修正」，而且你要合併它，或接著往下做 | 讀結論，再挑一個宣稱自己查。 |
| 4 | 只是讓你知道 | 研究、比較、進度更新 | 看結論。用到時再回來讀。 |
| 5 | 已經過期，或本來就不是給你看的 | 計畫的舊版本、agent 的暫存筆記、log | 不讀。 |

一份檔案符合兩列時，算順序在前面的那一列。進度報告最後問一句「要繼續嗎？」，它就是第 1 類。

排到前面的是一份計畫時，怎麼審看〈[五分鐘審完一份 agent 計畫](/zh-hant/reviewing-agent-plans/)〉。

### 每份先花 30 秒

細讀之前，只看四個地方：

1. **標題和小標。** 這是哪一種文件？
2. **結論。** 開頭和結尾都找不到，就請 agent 補上再讀。
3. **有沒有要你回答的問題。** 檔尾也要看。
4. **會動到什麼。** 檔案路徑、指令，以及任何刪除、遷移、部署、寄出、付款的動作。

看完給它一個順序，換下一份。分類的時候先不要開始審。

在終端機裡，三個指令可以把過去 24 小時改過的檔案先掃一遍：

```
# 檔案清單，新的在前
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec ls -t {} +

# 可能在問你事情的行
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec grep -HniE '請確認|決定|同意|approv|confirm|decid|decision|blocked' {} +

# 可能做了就回不去的行
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec grep -HniE '刪除|遷移|部署|寄出|付款|發佈|delete|drop|migrat|force|deploy|publish' {} +
```

關鍵字會漏。沒搜到，不代表這份沒問題。

### 可以不讀，但不能沒讀就放行

- 計畫還沒看，就叫 agent 先停著。你沒回話不等於同意。
- 只看了結論，就是還沒查過。轉給別人時要講清楚。

### 讓下一批好分一點

把這段貼進 agent 會讀的指示檔（Claude Code 是 `CLAUDE.md`，Codex 是 `AGENTS.md`）：

```
寫給我讀的 Markdown 檔：
- 開頭先寫「要你決定的事」：每個問題、選項、你的建議，以及我沒回覆時你會怎麼做。沒有的話寫「沒有要決定的事」。
- 接著寫「結論」，最多三行。
- 再寫「會改到什麼」：檔案、資料、指令。做了就回不去的要標出來，等我同意才執行。
- 寫清楚你查過什麼、沒查什麼。
- 一件事一份檔案。要改就改原本那份，不要另開新檔；真的要換新檔，在舊檔第一行寫「已由 <檔名> 取代」。
```

agent 不一定每次都照做。少了這幾段的，先退回去補，再讀。

### 同事丟來一大份 AI 寫的文件

打開之前先問三件事：

1. 你要我決定什麼？
2. 哪些部分你自己讀過、查過？
3. 我該從哪裡開始看？

第一題答不出來，這份就還不到給人審的時候。

在 Mac 上，MarsDawn 可以把 agent 的工作資料夾打開在側邊欄，檔案能依修改日期排序、新的在前：〈[把 agent 的工作資料夾放在手邊](/zh-hant/markdown-folder-viewer-mac/)〉。

### 接下來

- [五分鐘審完一份 agent 計畫](/zh-hant/reviewing-agent-plans/)
- [讀懂 agent 交回來的 Markdown](/zh-hant/reading-agent-output/)
- [為什麼 AI 寫的東西還是需要人讀過](/zh-hant/reviewing-ai-output/)
- [agent skill](/zh-hant/claude-code-markdown-viewer/)

---

## en 稿

| Field | Text |
|---|---|
| title | Too many .md files from your AI agent? What to read first |
| description | A reading order for a day's worth of agent .md files: what waits on you, what changes code or data, what says it's done, and what you can skip. |
| H1 | Too many .md files from your agent? Read these first. |

A plan, a spec, a progress report, a research summary, a handoff note. By the afternoon there are ten, and they all look important. They aren't equally so. Sort them with one question: what happens if I don't read this one?

**Read what's waiting for your answer first, then what's about to change code or data, then what says it's done. For the rest, the conclusion is enough, and some files you can leave unopened.**

### The reading order

| Order | The file | How you spot it | How much to read |
|---|---|---|---|
| 1 | Waits for your answer | A question, a choice between options, "please confirm", "blocked" | The question, the options and the facts they rest on. Answer it now. |
| 2 | Is about to change code or data | A plan with steps not yet run, such as a migration | Every step before it runs, starting with the ones you can't undo. |
| 3 | Says the work is done | "Done", "all tests pass", "fixed", and you're about to merge it or build on it | The conclusion, then check one claim yourself. |
| 4 | Only tells you something | Research, comparisons, progress updates | The conclusion. Come back for the rest when you need it. |
| 5 | Is out of date, or was never meant for you | An old version of a plan, the agent's scratch notes, logs | Don't read it. |

If a file fits two rows, treat it as the higher one. A progress report that ends with "Should I go ahead?" belongs in row 1.

When a plan comes out on top, here's how to review it: [Reviewing an agent plan in five minutes](/reviewing-agent-plans/).

### Thirty seconds per file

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

### Skipping is fine. Approving unread isn't.

- If you haven't read a plan, tell the agent to hold it. Silence isn't a yes.
- If you only read the conclusion, you haven't checked the work. Say so when you pass it on.

### Make the next batch easier to sort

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

### When the pile comes from a colleague

Someone sends you a long AI-written document to review. Before you open it, ask three things:

1. What do you want me to decide?
2. Which parts have you read and checked yourself?
3. Where should I start?

If there's no answer to the first one, it isn't ready for review.

On a Mac, MarsDawn can open your agent's working folder in a sidebar and sort its files by date modified, newest first: [Keep the agent's working folder beside you](/markdown-folder-viewer-mac/).

### Next

- [Reviewing an agent plan in five minutes](/reviewing-agent-plans/)
- [Reading what your agent hands back](/reading-agent-output/)
- [Why AI output still needs a human reader](/reviewing-ai-output/)
- [Agent skill](/claude-code-markdown-viewer/)

---

## 連回新頁（en／zh-Hant 才加）

| 加在哪頁的「Next／接下來」 | en | zh-Hant |
|---|---|---|
| `/reading-agent-output/`、`/reviewing-agent-plans/`、`/reviewing-ai-output/` | More files than you can read: [which .md files to read first](/too-many-markdown-files/). | 檔案多到讀不完：[先讀哪幾份](/zh-hant/too-many-markdown-files/)。 |
| `/markdown-folder-viewer-mac/`、`/claude-code-markdown-viewer/` | [Which .md files to read first](/too-many-markdown-files/) | [一堆 .md，先讀哪幾份](/zh-hant/too-many-markdown-files/) |

llms.txt（另加 sitemap）：

- en：`[Which .md files to read first](https://marsdawn.southern-light.dev/too-many-markdown-files/index.md): A reading order for a day's worth of agent .md files: what waits on you, what changes code or data, what says it's done, and what you can skip.`
- zh-Hant：`[AI 一天交出一堆 .md，先讀哪幾份](https://marsdawn.southern-light.dev/zh-hant/too-many-markdown-files/index.md): agent 一天丟來一堆 .md，讀不完？照順序來：先看等你回答的，再看會改程式或資料的，然後是說做完的。附 30 秒分流法和交件格式。`

---

## 功能宣稱查證表

查證時間 2026-12-07。App Store 頁面顯示 Mac 現行版 1.2.4；程式碼看 `mars-dawn` tag `1.2.4`（`7a38f76`）。

| 句子 | 狀態 | 來源 |
|---|---|---|
| Mac：「MarsDawn 可以把 agent 的工作資料夾打開在側邊欄」／"MarsDawn can open your agent's working folder in a sidebar" | 已上線（Mac 1.2.4） | `MarsDawn/App/MainMenu.swift:114`（Open Folder…，⇧⌘O）；線上 `/markdown-folder-viewer-mac/` |
| Mac：「檔案能依修改日期排序、新的在前」／"sort its files by date modified, newest first" | 已上線（Mac 1.2.4） | `MarsDawn/Sidebar/FileTreeViewController.swift:1365`（排序方式：名稱／修改日期）；`FileTreeScanner.swift:7-8、139-151`（新的在前） |
| iOS／iPadOS | 稿內沒有任何宣稱 | — |

排序的兩個限制：預設是依名稱（`AppSettings.swift:325`），所以句子寫「能／can」；子資料夾永遠排在檔案前面，逐層排序，不是把整棵樹混在一起排，所以沒寫「今天的檔案全在最上面」。

不是 MarsDawn、但稿內有講到的事實：

| 句子 | 來源 |
|---|---|
| Claude Code 讀 `CLAUDE.md` | https://code.claude.com/docs/en/memory |
| Codex 讀 `AGENTS.md` | https://learn.chatgpt.com/docs/agent-configuration/agents-md |
| 三個終端機指令 | 在 macOS 用 `/usr/bin/find` 對測試資料夾跑過（中英合併版的關鍵字）；沒在 Linux 上跑 |

## 待核稿時一起看

- 「同事丟來一大份 AI 寫的文件」這段不在票上的四個問題裡，是為了接 X 那則關聯最強的貼文加的。不要可整段刪，其他段落不受影響。
- 網址 `/too-many-markdown-files/` 目前線上是 404，沒有撞頁。

