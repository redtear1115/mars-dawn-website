# 接手舊專案？先叫 agent 寫導覽，別急著改

接手舊專案，不管是別人留下的，還是自己很久沒碰的，第一件事不是叫 agent 修東西。先叫它寫一份導覽：進入點、主要模組、一條資料怎麼走、哪裡危險、哪裡它不確定，寫成一個 Markdown 檔，附一張 Mermaid 流程圖。然後你拿這份導覽去對原始碼。

## 丟提示詞之前

- 專案裡有 `CLAUDE.md` 或 `AGENTS.md` 的話，先打開看。Claude Code 每次開工都會讀 `CLAUDE.md`，Codex 動手前會讀 `AGENTS.md`；舊的指示可能讓 agent 做出你沒料到的事。
- 專案有用 git 的話，先跑 `git status`，記下哪些本來就改過。

## 1. 先要導覽，不要修改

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

## 拿到的東西大概長這樣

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

![Mac 上的 MarsDawn 打開 TOUR.md，左邊是 Markdown 原始碼，右邊是畫好的下單流程圖。](https://marsdawn.southern-light.dev/assets/screens/tour-zh-hant-2360.png)

畫得出 Mermaid 的工具都能看這份導覽。在 Mac 上，MarsDawn 可以把原始碼和畫好的流程圖並排（⌘2）；圖畫不出來時，預覽會顯示 [Mermaid 的錯誤訊息](/zh-hant/mermaid-preview-mac/)。

圖畫不出來的一種原因，是標籤裡有括號卻沒加引號：`A[createOrder()]` 會失敗，`A["createOrder()"]` 才行。想自己起一張流程圖，可以從[流程圖範本](/zh-hant/templates/flowchart/)開始。

## 2. 拿去對原始碼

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

## 3. 抓出猜的和寫錯的

（讀過）是 agent 自己標的，不是證明，一樣要抽查。看到這些要特別小心：

- 引用的那一行裡，沒有它說的函式。
- 「應該」「可能」「通常」「看起來」這類字眼。
- 說明只是把名字再講一次：「`UserManager` 負責管理使用者」。
- 講得很順，但沒有附行號。
- 透過事件名稱、字串、reflection 或設定檔轉接的呼叫。直接問：「是哪一行呼叫的？」

## 要改之前

導覽對得上了，要改程式之前，先叫 agent 交一份計畫，[花五分鐘審過](/zh-hant/reviewing-agent-plans/)再放行。

## 接下來

- agent 交回來的文件怎麼讀：[讀懂 agent 交回來的 Markdown](/zh-hant/reading-agent-output/)。
- 在 Mac 上用 Claude Code：[讓 agent 寫完，直接打開給你看](/zh-hant/claude-code-markdown-viewer/)。

## 其他頁面

- [MarsDawn](https://marsdawn.southern-light.dev/zh-hant/index.md): 檢查 agent 寫的 Markdown、JSON、YAML：Mac 原生 app，即時預覽、Mermaid、KaTeX、快速查看、PDF。免費試用，之後一次 USD 9.99。
- [功能一覽](https://marsdawn.southern-light.dev/zh-hant/features/index.md): Mac 原生的 Markdown、JSON、YAML 編輯器：即時預覽、Mermaid 與數學式、主題，輸出和列印的頁面可拿去開會或存檔。
- [你寫的內容留在你的 Mac 上](https://marsdawn.southern-light.dev/zh-hant/yours/index.md): MarsDawn 不需要帳號，沒有同步，也沒有雲端。你的 Markdown 文件留在你的 Mac 上，就在你選的檔案和資料夾裡。
- [免費試用，買一次就好](https://marsdawn.southern-light.dev/zh-hant/pay-once/index.md): MarsDawn 免費下載。先免費試用 14 天，之後花 USD 9.99 解鎖一次就好。沒有訂閱，也不需要帳號。
- [列印與 PDF](https://marsdawn.southern-light.dev/zh-hant/pdf/index.md): 在 Mac 上先預覽，再把 Markdown 列印或儲存為 PDF；有文件、手冊、講義三種版面，Mermaid 圖表和程式碼上色都會保留。
- [為 Mac 而做](https://marsdawn.southern-light.dev/zh-hant/native/index.md): 真正的 Mac app：原生視窗與分頁、自動儲存、版本記錄、在 Finder 用快速查看預覽 Markdown，文字編輯器的操作和 Mac 上其他 app 一致。
- [MarsDawn 做不到的事](https://marsdawn.southern-light.dev/zh-hant/limits/index.md): 沒有同步、iPhone 和 iPad 上不能編輯、沒有外掛、不需要帳號；可以換主題，但不能自訂 CSS。購買前先知道。
- [支援](https://marsdawn.southern-light.dev/zh-hant/support/index.md): MarsDawn（macOS Markdown 編輯器）的使用說明與聯絡方式。
- [隱私權政策](https://marsdawn.southern-light.dev/zh-hant/privacy/index.md): MarsDawn 預設不收集任何資料。選用的使用統計在同意前保持關閉，你的文件與設定都留在你的裝置上。
- [Mac 怎麼開 md 檔](https://marsdawn.southern-light.dev/zh-hant/view-markdown-on-mac/index.md): Mac 怎麼開 md 檔：雙擊、設成預設 App、在 Finder 用快速查看。AI agent 寫出來的 .md，也可以用 MarsDawn 打開，讀排好版的頁面。
- [在 Mac 上預覽 Mermaid](https://marsdawn.southern-light.dev/zh-hant/mermaid-preview-mac/index.md): 在 Mac 上預覽 Mermaid 圖表：原始碼旁邊即時畫出來，快速查看和輸出 PDF 也看得到。圖表寫錯時，會顯示錯誤訊息和出錯的那一行。
- [Markdown 數學公式](https://marsdawn.southern-light.dev/zh-hant/markdown-math-preview-mac/index.md): Markdown 裡的數學公式用 $ 和 $$ 寫，MarsDawn 在 Mac 上畫出來。哪些寫法可以、\(…\) 會顯示成什麼，附一段請 agent 改寫的提示詞。
- [Markdown 快速查看](https://marsdawn.southern-light.dev/zh-hant/quicklook/index.md): MarsDawn 的快速查看讓你在 Finder 按空白鍵就看到排版後的 Markdown，Mermaid 圖表、KaTeX 數學式和程式碼上色都在。試用期結束後，快速查看照常可用。
- [拷貝給 AI](https://marsdawn.southern-light.dev/zh-hant/copy-for-ai/index.md): 選取文字，連同檔案路徑和行號一起拷貝，貼進 Claude Code 或任何 agent。在 Mac 上就能做，不用開 IDE，也不用裝外掛。
- [從 HackMD 搬到 Mac](https://marsdawn.southern-light.dev/zh-hant/from-hackmd/index.md): 把 HackMD 筆記下載成 .md，在 Mac 上用 MarsDawn 讀。下載所有筆記、從 GitHub repo 搬，以及圖片怎麼處理。
- [Markdown 轉 PDF](https://marsdawn.southern-light.dev/zh-hant/markdown-to-pdf/index.md): 免費的 Markdown 轉 PDF 工具：在 Mac 上用 marsdawn 命令列，一個指令就把 Markdown 轉成 PDF，表格、數學式、Mermaid 圖表和程式碼上色都在。
- [MarsDawn 比較：VS Code 預覽、Obsidian、QLMarkdown、LynxOffice](https://marsdawn.southern-light.dev/zh-hant/vs/index.md): 寫給正在挑選工具、要在 Mac 上讀 Markdown（常常是 agent 寫的）的人。下表每一格都出自廠商自己的頁面或我們實際的檢查，日期都是 2026 年 10 月 16 日（MarsDawn 的 PDF 格子更新於 2026 年 11 月 7 日）；產品會變，格子也可能過時。MarsDawn 的價格是 2027 年 1 月 13 日起的價格。發現錯誤，請寫信到支援頁上的地址。
- [MacMD Viewer 對比 MarsDawn](https://marsdawn.southern-light.dev/zh-hant/vs/macmd-viewer/index.md): MacMD Viewer 是唯讀的 Markdown 檢視器，USD 19.99。MarsDawn 邊編輯邊預覽，免費試用 14 天，之後 USD 9.99 解鎖一次。逐項比較，附來源。
- [2026 Markdown 閱讀器推薦：只想看、不想改，Mac 和 iPhone 怎麼選](https://marsdawn.southern-light.dev/zh-hant/best-markdown-viewer-mac/index.md): Markdown 閱讀器推薦：只想讀、不想改的話，Mac 和 iPhone 各用哪一款。比較 10 款的價格、iPhone／iPad、唯讀、Mermaid、數學式和 PDF，依情境分組。
- [命令列工具](https://marsdawn.southern-light.dev/zh-hant/cli/index.md): 免費的 marsdawn 命令列工具：在 Mac 上從終端機、腳本或 LLM agent 把 Markdown 輸出成 PDF，並提供 JSON 輸出。用 Homebrew 安裝。
- [給 AI agent 的 marsdawn 參考](https://marsdawn.southern-light.dev/zh-hant/cli/agents/index.md): 給呼叫 marsdawn 把 Markdown 轉成 PDF 的 AI agent 與腳本的參考：指令、JSON 輸出、Schema、離開代碼與系統需求。
- [給 agent 的 skill](https://marsdawn.southern-light.dev/zh-hant/cli/skill/index.md): 一個檔案，讓寫程式的 agent 把自己寫的 Markdown 在 MarsDawn 裡打開給你審閱，也學會安裝 marsdawn、把 Markdown 輸出成 PDF，並讀懂 JSON 結果。
- [MCP 伺服器](https://marsdawn.southern-light.dev/zh-hant/cli/mcp/index.md): marsdawn 沒有自己的 AI 模型，是哪個 agent 寫出 Markdown 都無所謂。可以從 CLI、skill 檔案，或 marsdawn-mcp 這個 MCP 伺服器呼叫，三者最後都執行同一個 export。
- [節省 token 的審閱方式](https://marsdawn.southern-light.dev/zh-hant/token-efficient-review/index.md): 人在 MarsDawn 裡讀排版後的頁面，不會被讀回 agent 的 context。工具呼叫本身回傳的也只是精簡的 JSON，不是排版內容，呼叫本身就很便宜。
- [在別處看 Markdown，對比 MarsDawn](https://marsdawn.southern-light.dev/zh-hant/vs/markdown-preview-tools/index.md): MarsDawn 對比在 VS Code 內建預覽、瀏覽器擴充功能，或 Claude Desktop 檔案預覽裡看 Markdown：各自能排版出什麼，打開一個檔案要花多少功夫。
- [主題](https://marsdawn.southern-light.dev/zh-hant/themes/index.md): 內建四種預覽主題，各有淺色與深色；在 Mac 版 MarsDawn 的設定裡打開主題庫，還能安裝更多。快速查看也會用你選的主題。
- [打造一個主題](https://marsdawn.southern-light.dev/zh-hant/themes/new/index.md): 挑選顏色和幾個樣式選項，即時看它們套用在範例文件上，再把主題送出成一個 GitHub issue。不用安裝，也不用 git。
- [和 agent 一起做主題](https://marsdawn.southern-light.dev/zh-hant/themes/agents/index.md): 給 AI agent 的 MarsDawn 主題製作參考：theme.json 每個欄位的型別與範圍、檢查並渲染的 CLI 流程、交給人的連結，以及怎麼投稿。
- [主題庫](https://marsdawn.southern-light.dev/zh-hant/themes/gallery/index.md): 瀏覽 MarsDawn 的預覽主題，每一個都經過開發者審核；可以依情境篩選，也可以檢舉有問題的主題。在瀏覽器裡打造自己的主題，不用安裝，也不用 git。
- [分享輸出的 PDF](https://marsdawn.southern-light.dev/zh-hant/sharing-exported-pdfs/index.md): 把 agent 寫的 Markdown 輸出成 PDF，交給不寫 Markdown、也不會安裝任何東西的同事。不用懂語法，不用裝 app，也不需要帳號就能打開。
- [為什麼 AI 寫的東西還是需要人讀過](https://marsdawn.southern-light.dev/zh-hant/reviewing-ai-output/index.md): AI 寫的 Markdown 還是得由人來理解，不能因為讀起來通順就直接相信。MarsDawn 把排版後的頁面和原始碼並排，也把 Mermaid 圖表與 KaTeX 數學式畫出來，讓結構一眼就看得懂。
- [讀懂 agent 交回來的 Markdown](https://marsdawn.southern-light.dev/zh-hant/reading-agent-output/index.md): AI agent 把工作成果交成 Markdown：計畫、規格、進度報告。做 agent 的人怎麼談檢查點和失敗、這些產出為什麼難讀，以及五分鐘審完一份計畫的檢查清單。
- [agent 的透明](https://marsdawn.southern-light.dev/zh-hant/agent-transparency/index.md): Anthropic 談打造 agent 的指南要求透明：把規劃步驟攤開來。它說了什麼、沒說什麼，以及為什麼這些步驟最後多半變成一份要有人讀的 Markdown。
- [審 agent 計畫](https://marsdawn.southern-light.dev/zh-hant/reviewing-agent-plans/index.md): agent 交出計畫、還沒開始執行之前，用六個步驟、大約五分鐘把它審完。什麼編輯器都能用，附一份實際的例子。
- [AI 一天交出一堆 .md，先讀哪幾份](https://marsdawn.southern-light.dev/zh-hant/too-many-markdown-files/index.md): agent 一天丟來一堆 .md，讀不完？照順序來：先看等你回答的，再看會改程式或資料的，然後是說做完的。附 30 秒分流法和交件格式。
- [agent 設計模式](https://marsdawn.southern-light.dev/zh-hant/agent-design-patterns/index.md): Andrew Ng 提出的四種 agent 設計模式：reflection、tool use、planning、multi-agent collaboration，以及每一種通常會交回什麼要你讀的文件。
- [我們怎麼測試](https://marsdawn.southern-light.dev/zh-hant/how-we-test/index.md): 同一個測試，在一台 Mac 通過、在另一台失敗。產品沒壞，是測試讀到了螢幕的色彩。我們怎麼一層一層地測試，以及你也能照做的四個習慣。
- [更新紀錄](https://marsdawn.southern-light.dev/zh-hant/changelog/index.md): MarsDawn App 與免費的 marsdawn 命令列工具，每個版本改了什麼。
- [路線圖](https://marsdawn.southern-light.dev/zh-hant/roadmap/index.md): MarsDawn 在 Mac、iPhone 與 iPad 上正在做與接下來要做的功能，依版本列出。不寫日期，未排程的項目另外標明。
- [編者的閱讀筆記](https://marsdawn.southern-light.dev/zh-hant/reading-notes/index.md): 六篇短筆記，談打造 AI agent 的人實際主張了什麼——Anthropic、Chip Huyen、Lilian Weng、Harrison Chase、LangChain 與 Andrew Ng——以及這些主張對「要讀 agent 交回來的東西」的人分別意味著什麼。
- [閱讀筆記：Anthropic](https://marsdawn.southern-light.dev/zh-hant/reading-notes/anthropic-building-effective-agents/index.md): Anthropic 在 2024 年 12 月發表的指南把 workflow 和 agent 分開來看，並描述了五種 workflow 模式，其中一種讓另一次 LLM 呼叫來審查。這對落進你資料夾的東西來說，意味著什麼。
- [閱讀筆記：Chip Huyen](https://marsdawn.southern-light.dev/zh-hant/reading-notes/chip-huyen-agents/index.md): Chip Huyen 在 2025 年 1 月的文章裡，把 agent 的動作分成 read-only 和 write action 兩種。這個分法為什麼是核準計畫前，快速拓出該多看一眼的那一行的好方法。
- [閱讀筆記：Lilian Weng](https://marsdawn.southern-light.dev/zh-hant/reading-notes/lilian-weng-llm-agents/index.md): Lilian Weng 2023 年被廣泛引用的整理，把 LLM agent 描述成大腦加上規劃、記憶、工具使用。每個部件通常會留給你讀什麼，以及她點名的一個限制：計畫遇到意外不太會調整。
- [閱讀筆記：Harrison Chase](https://marsdawn.southern-light.dev/zh-hant/reading-notes/harrison-chase-what-is-an-agent/index.md): Harrison Chase 2024 年對 agent 的定義，以及他自己的 agentic 光譜；他主張系統愉往自主那端走，就愉需要可觀測性——從讀那份檔案的人的角度重新看一遍。
- [閱讀筆記：LangChain（Jess Ou）](https://marsdawn.southern-light.dev/zh-hant/reading-notes/langchain-what-is-an-agent/index.md): LangChain 2026 年由 Jess Ou 撰寫的〈What is an AI agent?〉，定義幾乎和 Harrison Chase 2024 年那篇一樣，並描述了一套自動評測 agent 的流程。這套流程哪裡還留給人，哪裡不留。
- [閱讀筆記：Andrew Ng](https://marsdawn.southern-light.dev/zh-hant/reading-notes/andrew-ng-design-patterns/index.md): 在 The Batch 的五篇文章裡，Andrew Ng 依可靠與可預測的程度，幫 reflection、tool use、planning 和 multi-agent collaboration 排序——這個排序，對你該多仔細檢查哪一種的產出，有什麼提示。
- [範本](https://marsdawn.southern-light.dev/zh-hant/templates/index.md): 給 agent 寫、你來讀的文件用的 Markdown 範本：規格文件、流程圖和會議記錄，每份都附一段給 agent 的提示詞。
- [規格文件範本](https://marsdawn.southern-light.dev/zh-hant/templates/spec/index.md): Markdown 規格文件範本，含需求、Mermaid 流程圖和驗收條件。agent 來填，你在 MarsDawn 裡審閱。
- [流程圖範本](https://marsdawn.southern-light.dev/zh-hant/templates/flowchart/index.md): Markdown 的 Mermaid 流程圖範本，圖的下方把步驟寫出來。在 Mac 上預覽，也能輸出成 PDF。
- [會議記錄範本](https://marsdawn.southern-light.dev/zh-hant/templates/meeting-notes/index.md): Markdown 會議記錄範本，列出決議和行動項目，每項都有負責人。agent 來寫，你在 MarsDawn 裡確認。
- [English](https://marsdawn.southern-light.dev/understand-legacy-codebase/index.md): Before your AI agent touches old code, have it write a tour in Markdown with a Mermaid flowchart. A prompt to copy, a sample, and how to check it.
- [简体中文](https://marsdawn.southern-light.dev/zh-hans/understand-legacy-codebase/index.md): 让代理改旧项目之前，先叫它写一份 Markdown 导览和 Mermaid 流程图。附可直接复制的提示词、范例导览，以及怎么抓出猜的和写错的地方。
- [日本語](https://marsdawn.southern-light.dev/ja/understand-legacy-codebase/index.md): AI エージェントに古いコードを触らせる前に、Mermaid フローチャートつきの案内書を Markdown で書かせる。コピーできるプロンプト、サンプル、確かめ方も。
- [Deutsch](https://marsdawn.southern-light.dev/de/understand-legacy-codebase/index.md): Bevor dein KI-Agent alten Code anfasst, lass ihn eine Tour in Markdown mit Mermaid-Flussdiagramm schreiben. Prompt zum Kopieren, Beispiel und Prüfweg.
- [Français](https://marsdawn.southern-light.dev/fr/understand-legacy-codebase/index.md): Avant que votre agent IA ne touche à l’ancien code, faites-lui écrire une visite guidée en Markdown avec un organigramme Mermaid. Prompt, exemple, vérification.
- [Español](https://marsdawn.southern-light.dev/es/understand-legacy-codebase/index.md): Antes de que tu agente de IA toque código antiguo, pídele un recorrido en Markdown con un diagrama de flujo Mermaid. Prompt, ejemplo y cómo comprobarlo.
- [한국어](https://marsdawn.southern-light.dev/ko/understand-legacy-codebase/index.md): 에이전트가 오래된 코드를 건드리기 전에, Mermaid 순서도를 담은 Markdown 안내서부터 쓰게 하세요. 복사해 쓰는 프롬프트, 예시, 확인하는 방법을 담았습니다.
