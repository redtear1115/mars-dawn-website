## 結論

- `#456` 的 en＋zh-Hant 稿好了：title、description、H1、網址、內文、範例公式、給 agent 的提示詞、回連、`llms.txt`、功能查證表。
- 網址建議 `/markdown-math-preview-mac/`（兩語線上 404，repo 沒撞名；沒做關鍵字研究）。
- `\(…\)`、`\[…\]` 寫明現在畫不出來，連到 `mars-dawn-kit#309`，不提時間。
- Mac 預覽、快速查看、App 輸出 PDF、`marsdawn export`、iPhone／iPad 五處分開寫、分開查。
- **派工寫的 iOS 1.0.4 不存在**：商店現行是 iOS 1.1.0（kit 0.7.9，數學式的程式和 0.7.10 相同）。稿照 1.1.0 查。
- 範例公式用 `marsdawn` 0.7.10 匯出過 PNG 和 PDF，都畫得出來。這是 CLI 渲染，**不是 App、快速查看或 iOS 實機**，截圖還要補。

稿內的 `###` 是頁面上的 H2。

## zh-Hant 稿

```text
title: Markdown 數學公式怎麼寫：在 Mac 上用 $ 和 $$ 預覽 KaTeX
description: Markdown 裡的數學公式用 $ 和 $$ 寫，MarsDawn 在 Mac 上畫出來。哪些寫法可以、\(…\) 會顯示成什麼，附一段請 agent 改寫的提示詞。
H1: 在 Mac 上看 Markdown 的數學公式。
```

行內的數學式寫成 `$…$`，獨立一行的寫成 `$$…$$`。MarsDawn 用 KaTeX 把它畫出來。`\(…\)` 和 `\[…\]` 目前**不會**畫成數學式。

### 這樣寫

````markdown
歐拉恆等式是 $e^{i\pi} + 1 = 0$。圓面積是 $A = \pi r^2$。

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

【圖：上面這段在 MarsDawn 打開的並排畫面，核稿後實測補。alt：Mac 上的 MarsDawn，左邊是用錢字號寫數學式的 Markdown 原始碼，右邊是畫好的數學式。】

- 行內：`$` 的內側不要留空格，整個式子寫在同一行。
- 獨立：`$$` 區塊如果分成多行，前後都要空一行。
- 標記為 `math` 的程式碼區塊也會畫成獨立的數學式。
- 表格儲存格和標題裡也可以寫。
- 程式碼裡的 `$` 不會被當成數學式。要確保顯示的是錢字號，寫 `\$`。

### 會畫在哪裡

- **Mac 預覽。** 打開檔案，數學式就在原始碼旁邊（⌘2）。
- **快速查看。** 在 Finder 選取檔案按空白鍵。
- **App 輸出的 PDF。** 「檔案 ▸ 輸出為 PDF⋯」會把數學式畫進頁面。
- **命令列。** 免費的 `marsdawn export` 工具也會畫，不需要 App：`marsdawn export notes.md`。需要 macOS 15 以上。
- **iPhone 和 iPad。** 在 MarsDawn 裡打開檔案，讀到的頁面會畫出數學式。iPhone 和 iPad 版只能讀，不能編輯。

### agent 寫了 `\(…\)` 或 `\[…\]` 的話

有些 agent 會用這兩種寫法。MarsDawn 目前畫不出來，畫面上看到的是括號和原本的 TeX 指令：

| 檔案裡寫的 | 畫面上看到的 |
|---|---|
| `\(a^2 + b^2\)` | `(a^2 + b^2)` |
| `\[ \int_0^1 x \, dx \]` | `[ \int_0^1 x , dx ]` |

支援這兩種寫法記在 [mars-dawn-kit#309](https://github.com/redtear1115/mars-dawn-kit/issues/309)，目前在待辦清單，還沒排時間。現在的做法是請 agent 改寫。把這段貼給它：

```
把這份 Markdown 裡的數學式全部改成錢字號寫法：
- \(x\) 這種寫法改成 $x$：$ 內側不留空格，整個式子寫在同一行。
- \[x\] 這種寫法改成獨立區塊：$$ 單獨一行、式子、$$ 單獨一行，區塊前後各空一行。
- 多行的 $$ 區塊不要放在清單項目或引言裡。
- 區塊裡不要有空行，任何一行都不要用「+ 」或「- 」開頭，也不要有只寫 = 的一行。
- 要顯示金額的錢字號寫成 \$。
程式碼區塊和其他內容不要動。
```

### 寫對了 `$` 卻還是看到原始碼

- 多行 `$$` 區塊的上一行或下一行緊接著文字：空一行。
- 區塊裡面有空行：拿掉。
- 多行區塊放在清單項目或引言裡：移出來，或整個寫成一行 `$$…$$`。
- 區塊裡某一行用「+ 」或「- 」開頭，或只有一個 `=`：把它接到上一行。
- 行內 `$…$` 斷成兩行，或寫成 `$ x $`：寫在同一行，拿掉內側空格。
- `\begin{align}` 外面沒有 `$$`：包起來。

### KaTeX 哪些可以用

指令以 [KaTeX 支援列表](https://katex.org/docs/support_table)為準，但有幾個不同：

- 化學式的 `\ce`、`\pu` 要另外的擴充，MarsDawn 沒有內建。
- 式子裡的連結和圖片指令（`\href`、`\url`、`\includegraphics`）是關掉的。
- 用 `\gdef` 定義的巨集不會帶到下一個式子。

打錯的指令會用紅字顯示；KaTeX 看不懂整個式子時，會用紅字顯示原始碼。超過約 256 KB 的 Markdown 檔，數學式會維持原始碼。

### 接下來

- 要給別人 PDF：[列印與 PDF](/zh-hant/pdf/)；從指令轉檔：[Markdown 轉 PDF](/zh-hant/markdown-to-pdf/)。
- 腳本或 agent 要用的選項：[命令列工具](/zh-hant/cli/)。
- 還不知道怎麼打開 `.md`：[Mac 怎麼開 md 檔](/zh-hant/view-markdown-on-mac/)。
- 其他功能：[功能一覽](/zh-hant/features/)。

### 在你的 Mac 上試試

MarsDawn 可以免費下載。先免費試用 14 天，之後花 USD 4.99 解鎖一次就好。沒有訂閱，也不需要帳號。需要 macOS 26 以上。

[立刻下載試用](https://apps.apple.com/app/id6812925073)

## en 稿

```text
title: Markdown math on a Mac: preview KaTeX written with $ and $$
description: Write math in Markdown with $ and $$ and see it drawn on your Mac. What works, what \( \) turns into, and a prompt to fix your agent's file.
H1: Markdown math, drawn on your Mac.
```

Write inline math as `$…$` and display math as `$$…$$`. MarsDawn draws it with KaTeX. `\(…\)` and `\[…\]` are **not** drawn as math.

### Write it like this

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

[Figure: the block above open in MarsDawn in split view, to be captured after approval. alt: MarsDawn on a Mac, Markdown source with dollar-sign math on the left and the drawn formulas on the right.]

- Inline: no space just inside the `$` signs, and the whole expression on one line.
- Display: a `$$` block that spans several lines needs a blank line before and after it.
- A code block marked `math` is drawn as display math too.
- Math works in table cells and headings.
- A `$` inside code is left alone. To be sure of a literal dollar sign, write `\$`.

### Where it's drawn

- **Mac preview.** Open the file and the formulas sit next to the source (⌘2).
- **Quick Look.** Select the file in Finder and press Space.
- **PDF from the app.** File ▸ Export as PDF… draws the formulas into the page.
- **Command line.** The free `marsdawn export` tool draws them too and doesn't need the app: `marsdawn export notes.md`. It needs macOS 15 or later.
- **iPhone and iPad.** Open the file in MarsDawn and the page you read has the formulas drawn. MarsDawn there reads files; it doesn't edit them.

### If your agent wrote `\(…\)` or `\[…\]`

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

### Used `$` and still see source?

- Text sits directly above or below a multi-line `$$` block: add a blank line.
- There's a blank line inside the block: remove it.
- A multi-line block is inside a list item or quote: move it out, or write it as one line of `$$…$$`.
- A line in the block starts with "+ " or "- ", or is just `=`: join it to the line above.
- Inline `$…$` is split over two lines, or written `$ x $`: keep it on one line and drop the inner spaces.
- `\begin{align}` has no `$$` around it: wrap it.

### What KaTeX can do here

[KaTeX's support table](https://katex.org/docs/support_table) is the reference, with these differences:

- Chemistry commands `\ce` and `\pu` need an extension that MarsDawn doesn't include.
- Link and image commands inside a formula (`\href`, `\url`, `\includegraphics`) are turned off.
- A macro defined with `\gdef` doesn't carry over to the next formula.

A misspelled command shows in red, and when KaTeX can't parse a formula you see its source in red. In a Markdown file over about 256 KB, formulas stay as source.

### Next

- Handing someone a PDF: [Print & PDF](/pdf/), or from a command, [Markdown to PDF](/markdown-to-pdf/).
- Options for scripts and agents: [Command Line](/cli/).
- Not sure how to open the file? [How to open .md files on Mac](/view-markdown-on-mac/).
- Everything else MarsDawn does: [Features](/features/).

### Try it on your Mac

MarsDawn is free to download. Try everything for 14 days, then unlock it once for USD 4.99. No subscription, no account. It needs macOS 26 or later.

[Download and try it free](https://apps.apple.com/app/id6812925073)

## 回連到新頁（en／zh-Hant 才加）

| 頁面 | 加在哪 | en | zh-Hant |
|---|---|---|---|
| `/features/` | 「Math／數學式」節，現有句子下方（原有連結保留） | [Markdown math: what draws and what doesn't](/markdown-math-preview-mac/) | [Markdown 數學公式：哪些寫法畫得出來](/zh-hant/markdown-math-preview-mac/) |
| `/markdown-to-pdf/` | 接下來 | Formulas showing as source? [How to write math in Markdown](/markdown-math-preview-mac/). | 數學式只顯示原始碼？[Markdown 數學公式怎麼寫](/zh-hant/markdown-math-preview-mac/)。 |
| `/cli/` | 「marsdawn export」節末 | Math uses `$…$` and `$$…$$`; `\(…\)` isn't drawn: [Markdown math](/markdown-math-preview-mac/). | 數學式用 `$…$` 和 `$$…$$`，`\(…\)` 畫不出來：[Markdown 數學公式](/zh-hant/markdown-math-preview-mac/)。 |
| `/pdf/` | 「頁面上會有什麼」清單下方 | Math in your file? [Check how it's written](/markdown-math-preview-mac/) before you export. | 文件裡有數學式？輸出前先[確認寫法](/zh-hant/markdown-math-preview-mac/)。 |
| `/view-markdown-on-mac/` | Next／接下來 | File has formulas in it? [Markdown math on a Mac](/markdown-math-preview-mac/). | 檔案裡有數學公式：[在 Mac 上看 Markdown 數學公式](/zh-hant/markdown-math-preview-mac/)。 |

`llms.txt`（en 放 `## Docs`，zh-Hant 放 `## 繁體中文`；另加 sitemap 兩個網址）：

```
- [Markdown math on Mac](https://marsdawn.southern-light.dev/markdown-math-preview-mac/index.md): Write math with $…$ and $$…$$ and see it drawn by KaTeX in MarsDawn. \(…\) and \[…\] aren't drawn; a prompt to have your agent rewrite them.
- [Markdown 數學公式](https://marsdawn.southern-light.dev/zh-hant/markdown-math-preview-mac/index.md): 用 $…$ 和 $$…$$ 寫數學式，MarsDawn 以 KaTeX 畫出來。\(…\) 和 \[…\] 目前畫不出來，附請 agent 改寫的提示詞。
```

## 功能宣稱查證表

版本：Mac `1.2.4`＝`mars-dawn@7a38f76`（kit 固定 `0.7.10`）；iOS `1.1.0` build 10＝`mars-dawn@902bf82`（kit 固定 `0.7.9`，沒有 tag）；kit `0.7.10`＝`mars-dawn-kit@dfec60c`。`0.7.9..0.7.10` 沒有改數學式的程式。

### 五個出現的地方

| 句子 | 狀態 | 來源 |
|---|---|---|
| Mac 預覽：數學式在原始碼旁邊畫出來（⌘2） | 已上線（Mac 1.2.4） | `mars-dawn@7a38f76 MarsDawn/Preview/PreviewViewController.swift` 用 kit 的預覽頁；`MarsDawn/Document/ViewMode.swift:6,30,54`、`MarsDawn/App/MainMenu.swift:225-226`；`mars-dawn-kit@dfec60c Sources/MarsDawnKit/Resources/Preview/preview.js` 約 198–251 行呼叫 KaTeX |
| 快速查看畫得出數學式 | 已上線（Mac 1.2.4） | `mars-dawn@7a38f76 MarsDawnQuickLook/PreviewViewController.swift:7`（和 App 預覽同一套渲染）；官網 `/quicklook/` 現有同樣說法 |
| 「檔案 ▸ 輸出為 PDF⋯」把數學式畫進頁面 | 已上線（Mac 1.2.4） | `mars-dawn@7a38f76 MarsDawn/App/MainMenu.swift:141`、`MarsDawn/Export/MarkdownDocument+Export.swift` 約 95–135 行；kit `Sources/MarsDawnExport/DocumentExporter.swift` 約 461–472 行（等數學式畫完才輸出） |
| `marsdawn export` 會畫、不需要 App、需要 macOS 15 以上 | 已上線（CLI 0.7.10） | 本機 `marsdawn` 0.7.10 匯出範例得到 PDF（A4 兩頁）和 PNG，數學式都畫出；不需要 App 與 macOS 15 沿用 `/markdown-to-pdf/`、`/view-markdown-on-mac/` 現有說法 |
| iPhone／iPad 讀到的頁面畫出數學式 | 已上線（iOS 1.1.0），**只看過程式，沒開實機** | `mars-dawn@902bf82 MarsDawnMobile/DocumentContentLoader.swift` 約 269–278 行、`MarsDawnMobile/PreviewWebViewRepresentable.swift:172,187,223-224`；`/features/` 第 158 行已寫 iPhone 和 iPad 排出數學式；商店版本 `itunes.apple.com/lookup?id=6812925073` 2026-12-07 為 1.1.0 |
| iPhone 和 iPad 只能讀，不能編輯 | 已上線 | `/limits/`、`/view-markdown-on-mac/` 現有說法 |

### 寫法、限制、錯誤行為

程式在 `mars-dawn-kit@dfec60c`；實測都用 `marsdawn export`（0.7.10）。

| 句子 | 狀態 | 來源 |
|---|---|---|
| `$…$`、`$$…$$` 由 KaTeX 畫出；行內同一行、內側不留空格 | 已上線 | `Sources/MarsDawnKit/MathExtractor.swift`；實測 `$ x + y $` 和斷行的行內式都維持原始碼 |
| 多行 `$$` 區塊前後要空一行；裡面不能空行、不能用「+ 」「- 」開頭或單獨一個 `=`；清單或引言裡畫不出來 | 已上線（限制） | 實測逐項維持原始碼或被當成清單／標題；行首 `-x`（沒空格）可畫 |
| 一行的 `$$…$$` 在清單、引言裡可以畫 | 已上線 | 實測 |
| `math` 程式碼區塊畫成獨立數學式 | 已上線 | `MarkdownRenderer.swift` 約 869–871 行；實測 |
| 表格儲存格、標題裡可以寫 | 已上線 | `MathExtractor.swift`；實測 |
| 程式碼裡的 `$` 不處理；`\$` 是一般錢字號 | 已上線 | `MathExtractor.swift`；實測 |
| `\(…\)`、`\[…\]` 不畫，顯示成表格裡的樣子 | 做不到（`mars-dawn-kit#309`，open、`backlog`、沒有 milestone） | 實測 |
| `\begin{align}` 沒有 `$$` 不畫 | 已上線（限制） | 實測 |
| `\ce`、`\pu` 不能用 | 做不到 | kit `Resources` 只收 KaTeX 本體，沒有 mhchem；實測 `\ce`、`\pu` 以紅字顯示指令名 |
| `\href`、`\url`、`\includegraphics` 關掉 | 做不到 | `preview.js` 的 `trust:false`；實測三個都以紅字顯示指令名 |
| `\gdef` 不帶到下一個式子 | 已上線（限制） | `preview.js` 沒有共用 `macros`；實測 |
| 打錯指令紅字；看不懂的式子紅字顯示原始碼 | 已上線 | `preview.js` `throwOnError:false`；實測 `\foo`、`\frac{1}{` |
| 超過約 256 KB 的檔案，數學式維持原始碼 | 已上線（限制） | `MathExtractor.swift` 約 64–71 行 `maxBodyBytes = 256_000`；實測 270,029 bytes |
| 價格、14 天試用、macOS 26 | 沿用現有區塊 | `/mermaid-preview-mac/` 的「在你的 Mac 上試試」逐字 |
| 有些 agent 會用 `\(…\)`（不是 MarsDawn 的功能） | 依票內描述 | 本票「目標讀者」；沒有另外找外部來源 |

**刻意不寫**：PDF／JSON 即時刷新（`mars-dawn#789`）、iOS 輸出 PDF、iOS 快速查看、錯誤訊息跳行、單一式子與整份文件的式子數量上限（沒實測）、KaTeX 版本號（會過期）。

## 複核與核稿時一起看

1. 網址 `/markdown-math-preview-mac/`。
2. 繁中 title／H1 用「數學公式」（搜尋詞，也是本票用詞），內文沿用官網的「數學式」。建議保留。
3. `math` 程式碼區塊本票沒提，但 0.7.10 會畫，所以寫進去。
4. `\(…\)` 那段寫了「目前在待辦清單，還沒排時間」並連到公開的 `kit#309`。
5. 截圖還沒做：範例公式要在 Mac 預覽、快速查看、App 輸出的 PDF、iPhone／iPad 實機各截一次（本票驗收）。iOS 那句在實機看過前，不建議上線。

