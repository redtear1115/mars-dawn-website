## zh-Hant 稿

| 欄位 | 文字 |
|---|---|
| title | 用 AI agent 接手舊專案：先寫導覽，再動程式 |
| description | 讓 agent 改舊專案之前，先叫它寫一份 Markdown 導覽和 Mermaid 流程圖。附可直接複製的提示詞、範例導覽，以及怎麼抓出猜的和寫錯的地方。 |
| H1 | 接手舊專案？先叫 agent 寫導覽，別急著改 |

接手舊專案，不管是別人留下的，還是自己很久沒碰的，第一件事不是叫 agent 修東西。先叫它寫一份導覽：進入點、主要模組、一條資料怎麼走、哪裡危險、哪裡它不確定，寫成一個 Markdown 檔，附一張 Mermaid 流程圖。然後你拿這份導覽去對原始碼。

### 丟提示詞之前

- 專案裡有 `CLAUDE.md` 或 `AGENTS.md` 的話，先打開看。Claude Code 每次開工都會讀 `CLAUDE.md`，Codex 動手前會讀 `AGENTS.md`；舊的指示可能讓 agent 做出你沒料到的事。
- 專案有用 git 的話，先跑 `git status`，記下哪些本來就改過。

### 1. 先要導覽，不要修改

```
我要接手這個專案。不要修改、搬移或刪除任何檔案，不要安裝任何東西。要執行 app、測試或腳本之前，先問我。你只能寫一個檔案：TOUR.md。

讀完程式後寫 TOUR.md，分這幾節：

1. 這是做什麼的：最多三行。
2. 進入點：程式從哪些地方開始跑（伺服器、命令列指令、cron、queue worker），每個附位置和函式名稱。
3. 主要模組：一個模組一列：路徑、用途、誰呼叫它。
4. 一條路徑走到底：挑最重要的進入點，從輸入一步一步追到資料存下來。每一步附位置和函式名稱。
5. 這條路徑的 Mermaid 流程圖：一步一個節點，編號和上面一樣。所有標籤都用雙引號包起來。推測的連線畫虛線。
6. 危險的地方：會刪資料、做 migration、寄東西、付款的程式；共用的全域狀態；重要但沒有測試的部分。
7. 不確定：所有猜的地方、追不下去的呼叫、沒讀的部分。

位置一律寫成 `路徑:行號`，用反引號包起來。沒打開過的行號不要引用。每個說法都要標：打開程式看過的寫（讀過），從名稱、註解或文件猜的寫（推測），查不出來的寫（不知道）。註解或 README 和程式對不上時，直接寫出來。不要把金鑰、密碼或個資抄進檔案。
```

專案很大的話，一次只要一個資料夾或一條路徑。導覽短一點，你才查得完。

### 拿到的東西大概長這樣

虛構的商店後端：

````markdown
# 導覽：shop-backend

## 這是做什麼的

接收網路商店的訂單、刷卡扣款、寄收據。

## 進入點

- `server.js:12` `start()`：啟動 HTTP 伺服器。（讀過）
- `jobs/receipts.js:8` `run()`：幫還沒收到收據的訂單寄收據。（讀過）

## 主要模組

| 路徑 | 用途 | 誰呼叫它 |
|---|---|---|
| `routes/orders.js` | 檢查請求，再呼叫結帳 | `server.js`（讀過） |
| `services/checkout.js` | 算金額、扣款、存訂單 | `routes/orders.js`（讀過） |
| `db/orders.js` | 讀寫訂單資料表 | 結帳、收據排程（讀過） |

## 一條路徑：下訂單

1. `routes/orders.js:21` `createOrder()` 檢查請求內容。（讀過）
2. `services/checkout.js:14` `priceCart()` 加總金額。（讀過）
3. `services/checkout.js:40` `charge()` 呼叫金流服務。刷卡被拒就回 402。（讀過）
4. `db/orders.js:9` `insertOrder()` 存訂單。（讀過）
5. `jobs/receipts.js:8` `run()` 之後撿到這筆訂單，寄出收據。（推測：兩邊都用 `receipt_sent` 欄位，沒找到直接呼叫）

## 流程圖

```mermaid
flowchart TD
    S1["1. createOrder()<br/>routes/orders.js:21"] --> S2["2. priceCart()<br/>services/checkout.js:14"]
    S2 --> S3["3. charge()<br/>services/checkout.js:40"]
    S3 -->|"扣款成功"| S4["4. insertOrder()<br/>db/orders.js:9"]
    S3 -->|"刷卡被拒"| E["回傳 402"]
    S4 -.->|"推測"| S5["5. run()<br/>jobs/receipts.js:8"]
```

## 危險的地方

- `services/checkout.js:40`：先扣款才存訂單。存檔失敗的話，客人付了錢卻沒有訂單。（讀過）
- `jobs/receipts.js:8`：會寄信給真的客人。（讀過）
- 沒找到 `services/checkout.js` 的測試。（讀過）

## 不確定

- 誰在執行 `jobs/receipts.js`、多久一次。專案裡沒有 crontab。（不知道）
- `admin/` 沒有讀。（不知道）
````

【圖：範例導覽在 MarsDawn 打開的畫面，核稿後實測補。alt：Mac 上的 MarsDawn 打開 TOUR.md，左邊是 Markdown 原始碼，右邊是畫好的下單流程圖。】

畫得出 Mermaid 的工具都能看這份導覽。在 Mac 上，MarsDawn 可以把原始碼和畫好的流程圖並排（⌘2）；圖畫不出來時，預覽會顯示 [Mermaid 的錯誤訊息](/zh-hant/mermaid-preview-mac/)。

圖畫不出來的一種原因，是標籤裡有括號卻沒加引號：`A[createOrder()]` 會失敗，`A["createOrder()"]` 才行。想自己起一張流程圖，可以從[流程圖範本](/zh-hant/templates/flowchart/)開始。

### 2. 拿去對原始碼

1. 有用 git：再跑一次 `git status`。比起剛才，只該多一個 `TOUR.md`。
2. 先讀「不確定」那一節。那是地圖上空白的地方。
3. 把導覽引用的每一行印出來（在專案根目錄的 Unix shell 裡跑）：

   ```sh
   grep -oE '`[^` ]+:[0-9]+`' TOUR.md | tr -d '`' | sort -u | while IFS=: read -r f n; do printf '%s:%s  %s\n' "$f" "$n" "$(sed -n "${n}p" "$f")"; done
   ```

   檔案不存在、那行是空的，或內容和導覽說的對不上，那一節就當作沒查過，叫 agent 重做。
4. 在原始碼裡照順序走那一條路徑。每一步真的會走到下一步嗎？有沒有漏掉分支或錯誤回傳？還有誰在呼叫同一個函式，用搜尋找：`grep -rn "priceCart" .`
5. 看流程圖。每一條實線箭頭，你都要指得出是哪一行讓它走到下一步。指不出來的，當作猜的。
6. 這條走通了，再換下一個進入點。發現錯的地方叫 agent 改 `TOUR.md`，留下來的才是改對的版本。

### 3. 抓出猜的和寫錯的

（讀過）是 agent 自己標的，不是證明，一樣要抽查。看到這些要特別小心：

- 引用的那一行裡，沒有它說的函式。
- 「應該」「可能」「通常」「看起來」這類字眼。
- 說明只是把名字再講一次：「`UserManager` 負責管理使用者」。
- 講得很順，但沒有附行號。
- 透過事件名稱、字串、reflection 或設定檔轉接的呼叫。直接問：「是哪一行呼叫的？」

### 要改之前

導覽對得上了，要改程式之前，先叫 agent 交一份計畫，[花五分鐘審過](/zh-hant/reviewing-agent-plans/)再放行。

### 接下來

- agent 交回來的文件怎麼讀：[讀懂 agent 交回來的 Markdown](/zh-hant/reading-agent-output/)。
- 在 Mac 上用 Claude Code：[讓 agent 寫完，直接打開給你看](/zh-hant/claude-code-markdown-viewer/)。

## en 稿

| Field | Text |
|---|---|
| title | Understand a legacy codebase with an AI agent: map it first |
| description | Before your AI agent touches old code, have it write a tour in Markdown with a Mermaid flowchart. A prompt to copy, a sample, and how to check it. |
| H1 | Inherited an old codebase? Get a map before any changes. |

Taking over an old project, someone else's or your own from years ago? Don't start by asking your agent to fix things. Ask it for a tour first: entry points, main modules, one path through the data, danger spots and what it isn't sure about, in one Markdown file with a Mermaid flowchart. Then check that tour against the code.

### Before the first prompt

- If the project has a `CLAUDE.md` or `AGENTS.md`, open it first. Claude Code reads `CLAUDE.md` at the start of every session and Codex reads `AGENTS.md` before doing any work, so an old instruction can send your agent somewhere you didn't expect.
- If the project is in git, run `git status` and note what's already changed.

### 1. Ask for a tour, not a change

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

### What you should get back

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

[Figure: the sample tour open in MarsDawn, to be captured after approval. alt: MarsDawn on a Mac with TOUR.md open, Markdown source on the left and the drawn order flowchart on the right.]

Any viewer that draws Mermaid will do. On a Mac, MarsDawn can show the source and the drawn flowchart side by side (⌘2), and when a diagram won't draw, the preview shows [Mermaid's error message](/mermaid-preview-mac/).

One thing that stops a chart from drawing is parentheses in an unquoted label: `A[createOrder()]` fails, `A["createOrder()"]` works. To start a flowchart of your own, use the [flowchart template](/templates/flowchart/).

### 2. Check it against the code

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

### 3. Spot the guesses

"(read)" is the agent's own label, not proof, so spot-check those too. Look harder when you see:

- A cited line that doesn't contain the function it names.
- Words like "probably", "likely", "typically" or "should".
- A description that only repeats the name: "`UserManager` manages users."
- A tidy explanation with no line number.
- Calls routed through event names, strings, reflection or config. Ask: "Which line makes this call?"

### Before you change anything

Once the tour matches the code, ask for a plan before any edit, and [review the plan](/reviewing-agent-plans/) before it runs.

### Next

- How to read what your agent writes: [Reading what your agent hands back](/reading-agent-output/).
- Using Claude Code on a Mac: [Let the agent open what it wrote](/claude-code-markdown-viewer/).

## 連回新頁（en／zh-Hant 才加）

| 頁面 | 加在哪 | en | zh-Hant |
|---|---|---|---|
| `/reviewing-agent-plans/` | Next／接下來 | Plan touches code you don't know yet? [Map the codebase first](/understand-legacy-codebase/). | 計畫要動的是你還不熟的舊程式：[接手舊專案，先叫 agent 寫導覽](/zh-hant/understand-legacy-codebase/)。 |
| `/reading-agent-output/` | Next／接下來 | Facing a whole codebase, not one file: [have the agent write a tour first](/understand-legacy-codebase/). | 要讀的是整個舊專案：[先叫 agent 寫導覽](/zh-hant/understand-legacy-codebase/)。 |
| `/claude-code-markdown-viewer/` | Next／接下來 | [Map an old codebase first](/understand-legacy-codebase/) | [接手舊專案，先寫導覽](/zh-hant/understand-legacy-codebase/) |
| `/mermaid-preview-mac/` | Next／接下來 | A flowchart that helps you read old code: [have your agent map the codebase](/understand-legacy-codebase/). | 用流程圖看懂舊程式：[叫 agent 寫一份導覽](/zh-hant/understand-legacy-codebase/)。 |
| `/templates/flowchart/` | 「Ask your agent／交給 agent」節末 | Charting code you didn't write? [Have the agent write a tour first](/understand-legacy-codebase/). | 要畫的是別人寫的舊程式？[先叫 agent 寫一份導覽](/zh-hant/understand-legacy-codebase/)。 |

`#454` 也在其中三頁的同一份清單加行，套用時接在它後面。

`llms.txt`（en 放 `## Docs`，zh-Hant 放 `## 繁體中文`；另加 sitemap 兩個網址）：

```
- [Understand a legacy codebase with an AI agent](https://marsdawn.southern-light.dev/understand-legacy-codebase/index.md): Before your agent edits old code, have it write a Markdown tour with a Mermaid flowchart. A prompt to copy, a sample and how to check it.
- [用 AI agent 接手舊專案](https://marsdawn.southern-light.dev/zh-hant/understand-legacy-codebase/index.md): 讓 agent 改舊程式之前，先叫它寫一份 Markdown 導覽和 Mermaid 流程圖。附提示詞、範例和查證方法。
```

