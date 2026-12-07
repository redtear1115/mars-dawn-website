## 結論

- 其餘 6 語（`zh-Hans`、`ja`、`ko`、`de`、`fr`、`es`）整頁稿好了：title、description、H1、內文、範例公式、改寫提示詞、5 頁回連、`llms.txt`。照 Ray 核准版（issuecomment-7482183592，`456 ok`）翻，`zh-Hans` 照 zh-Hant，其他照 en；功能說法沒有加寬。可以套用，免 `needs-ray`。`ja` 我已把關。
- 檢查：6 語範例公式和 en 逐字相同，用 `marsdawn export`（0.7.10）畫過、`warnings: []`；節數、各節清單數、顯示對照表、連結與 en 一致；GFM 渲染沒有外露的星號或誤刪除線。這是 CLI 渲染，不是 App、快速查看或 iOS 實機。

## 套用時注意

- 稿內 `###` 是頁面上的 H2。`【图…】`／`[Abbildung…]` 那類行是圖片位置，不要照字上頁；alt 等截圖後照實際畫面再對一次。
- 上線條件照 `## 決定`：iOS 實機未確認前不上線，6 語的「iPhone／iPad」那條一樣。
- 6 語的範例公式完全相同（含 `\text{if }`，繁中定稿也保留）。
- `fr`：正文、提示詞、meta、回連、`llms.txt` 行裡 `: ; ? ! »` 前與 `«` 後是 U+00A0（頁面稿加 meta 共 35 個）；code、inline code、LaTeX 不加。從留言原文取字，別手打，也別用 Python `str.strip()` 清。
- `de`：選單名 `Als PDF exportieren …` 的 `…` 前是 U+00A0，和現有頁一致。
- 粗體小標後面的半形空格要保留（`**Mac のプレビュー。** …`），拿掉會露出星號。`ko` 不要另加斜體或 `~`。
- 引號照各語現有頁：zh-Hans／ko “ ”、ja 「」、de „ “、fr／es « »。
- 「試試看」整段逐字取自各語 `/mermaid-preview-mac/`；收尾清單的連結字用站上現有的多數寫法。

## 順帶發現（定稿 en／zh-Hant，我沒改；6 語照原意翻）

1. 會讓多行 `$$` 區塊畫不出來的行首，定稿只列「+ 」「- 」和單獨的 `=`。CLI 0.7.10 實測，行首「* 」「> 」「1. 」「# 」和單獨一行 `---` 也一樣畫不出來。建議提示詞和排錯清單一起補。
2. 提示詞把每個 `\[x\]` 改成多行區塊，又說多行區塊不要放在清單或引言裡，但沒說「原本就在清單或引言裡的」怎麼辦。建議補一句：那種改成一行 `$$x$$`（實測可以畫）。

---

## zh-Hans

<details><summary>zh-Hans 整頁稿</summary>

```text
title: Markdown 数学公式怎么写：在 Mac 上用 $ 和 $$ 预览 KaTeX
description: Markdown 里的数学公式用 $ 和 $$ 写，MarsDawn 在 Mac 上画出来。哪些写法可以、\(…\) 会显示成什么，附一段让代理改写的提示词。
H1: 在 Mac 上看 Markdown 的数学公式。
```

行内公式写成 `$…$`，独立一行的写成 `$$…$$`。MarsDawn 用 KaTeX 把它画出来。`\(…\)` 和 `\[…\]` 目前**不会**画成公式。

### 这样写

````markdown
欧拉恒等式是 $e^{i\pi} + 1 = 0$。圆面积是 $A = \pi r^2$。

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

【图：上面这段在 MarsDawn 打开的并排画面，核稿后实测补。alt：Mac 上的 MarsDawn，左边是用美元符号写公式的 Markdown 源代码，右边是画好的公式。】

- 行内：`$` 的内侧不要留空格，整个公式写在同一行。
- 独立：`$$` 区块如果分成多行，前后都要空一行。
- 标记为 `math` 的代码块也会画成独立公式。
- 表格单元格和标题里也可以写。
- 代码里的 `$` 不会被当成公式。要确保显示的是美元符号，写 `\$`。

### 会画在哪里

- **Mac 预览。** 打开文件，公式就在源代码旁边（⌘2）。
- **快速查看。** 在访达中选中文件按空格键。
- **App 导出的 PDF。** “文件 ▸ 导出为 PDF…”会把公式画进页面。
- **命令行。** 免费的 `marsdawn export` 工具也会画，不需要 App：`marsdawn export notes.md`。需要 macOS 15 以上。
- **iPhone 和 iPad。** 在 MarsDawn 里打开文件，读到的页面会画出公式。iPhone 和 iPad 版只能阅读，不能编辑。

### 代理写了 `\(…\)` 或 `\[…\]` 的话

有些代理会用这两种写法。MarsDawn 目前画不出来，画面上看到的是括号和原本的 TeX 命令：

| 文件里写的 | 画面上看到的 |
|---|---|
| `\(a^2 + b^2\)` | `(a^2 + b^2)` |
| `\[ \int_0^1 x \, dx \]` | `[ \int_0^1 x , dx ]` |

支持这两种写法记录在 [mars-dawn-kit#309](https://github.com/redtear1115/mars-dawn-kit/issues/309)，目前在待办列表里，还没排时间。现在的办法是让代理改写。把这段贴给它：

```
把这份 Markdown 里的数学公式全部改成美元符号写法：
- \(x\) 这种写法改成 $x$：$ 内侧不留空格，整个公式写在同一行。
- \[x\] 这种写法改成独立区块：$$ 单独一行、公式、$$ 单独一行，区块前后各空一行。
- 多行的 $$ 区块不要放在列表项或引用里。
- 区块里不要有空行，任何一行都不要用“+ ”或“- ”开头，也不要有只写 = 的一行。
- 表示金额的美元符号写成 \$。
代码块和其他内容不要动。
```

### 写对了 `$` 却还是看到源代码

- 多行 `$$` 区块的上一行或下一行紧挨着文字：空一行。
- 区块里面有空行：删掉。
- 多行区块放在列表项或引用里：移出来，或整个写成一行 `$$…$$`。
- 区块里某一行用“+ ”或“- ”开头，或只有一个 `=`：把它接到上一行。
- 行内 `$…$` 断成两行，或写成 `$ x $`：写在同一行，去掉内侧空格。
- `\begin{align}` 外面没有 `$$`：包起来。

### KaTeX 哪些可以用

命令以 [KaTeX 支持列表](https://katex.org/docs/support_table)为准，但有几处不同：

- 化学式的 `\ce`、`\pu` 需要另外的扩展，MarsDawn 没有内置。
- 公式里的链接和图片命令（`\href`、`\url`、`\includegraphics`）是关闭的。
- 用 `\gdef` 定义的宏不会带到下一个公式。

打错的命令会用红字显示；KaTeX 看不懂整个公式时，会用红字显示源代码。超过约 256 KB 的 Markdown 文件，公式会保持源代码。

### 接下来

- 要给别人 PDF：[打印与 PDF](/zh-hans/pdf/)；用命令转换：[Markdown 转 PDF](/zh-hans/markdown-to-pdf/)。
- 脚本或代理要用的选项：[命令行工具](/zh-hans/cli/)。
- 还不知道怎么打开 `.md`：[Mac 上怎么打开 md 文件](/zh-hans/view-markdown-on-mac/)。
- 其他功能：[功能一览](/zh-hans/features/)。

### 在你的 Mac 上试试

MarsDawn 可以免费下载。先免费试用 14 天，之后花 USD 4.99 解锁一次就好。没有订阅，也不需要账户。需要 macOS 26 以上。

[立即下载试用](https://apps.apple.com/app/id6812925073)

</details>

## ja

<details><summary>ja 整頁稿</summary>

```text
title: Markdown の数式を Mac でプレビュー：$ と $$ で書く KaTeX
description: Markdown の数式を $ と $$ で書くと、Mac の MarsDawn が描画します。使える書き方、\(…\) の表示、エージェントに直してもらうプロンプトも紹介。
H1: Markdown の数式を、Mac で描画。
```

インラインの数式は `$…$`、独立した行に置くディスプレイ数式は `$$…$$` で書きます。MarsDawn はそれを KaTeX で描画します。`\(…\)` と `\[…\]` は数式として**描画されません**。

### 書き方

````markdown
オイラーの等式は $e^{i\pi} + 1 = 0$ です。円の面積は $A = \pi r^2$ です。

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

【図：上の内容を MarsDawn で開き、ソースとプレビューを並べた画面（承認後に撮影）。alt：Mac の MarsDawn。左にドル記号で数式を書いた Markdown のソース、右に描画された数式。】

- インライン：`$` のすぐ内側に空白を入れず、式全体を 1 行に書きます。
- ディスプレイ：複数行にわたる `$$` ブロックは、前後に空行が必要です。
- `math` を指定したコードブロックも、ディスプレイ数式として描画されます。
- 表のセルや見出しの中でも数式を使えます。
- コード内の `$` は数式になりません。確実にドル記号として表示したいときは `\$` と書きます。

### 描画される場所

- **Mac のプレビュー。** ファイルを開くと、数式がソースの隣に表示されます（⌘2）。
- **クイックルック。** Finder でファイルを選んでスペースキーを押します。
- **アプリから書き出す PDF。** 「ファイル ▸ PDF として書き出す…」で、数式がページに描き込まれます。
- **コマンドライン。** 無料の `marsdawn export` ツールでも描画でき、アプリは不要です：`marsdawn export notes.md`。macOS 15 以降が必要です。
- **iPhone と iPad。** MarsDawn でファイルを開くと、表示されるページに数式が描画されます。iPhone と iPad の MarsDawn は閲覧専用で、編集はできません。

### エージェントが `\(…\)` や `\[…\]` で書いてきたら

この書き方を使うエージェントもあります。MarsDawn はこの 2 つを描画しないため、かっこと TeX のコマンドがそのまま見えます。

| ファイル内の記述 | 画面の表示 |
|---|---|
| `\(a^2 + b^2\)` | `(a^2 + b^2)` |
| `\[ \int_0^1 x \, dx \]` | `[ \int_0^1 x , dx ]` |

この 2 つの書き方への対応は [mars-dawn-kit#309](https://github.com/redtear1115/mars-dawn-kit/issues/309) で管理しています。現在はバックログにあり、時期は未定です。今のところは、エージェントに書き直してもらってください。次の文を貼り付けます。

```
この Markdown ファイルの数式を、すべてドル記号を使う書き方に直してください。
- \(x\) は $x$ にする。ドル記号のすぐ内側に空白を入れず、1 行に書く。
- \[x\] はディスプレイ数式のブロックにする。$$ だけの行、数式、$$ だけの行の順に書き、ブロックの前後に空行を 1 つずつ入れる。
- 複数行の $$ ブロックを、リスト項目や引用の中に置かない。
- ブロック内に空行を入れない。どの行も「+ 」や「- 」で始めない。= だけの行を作らない。
- 金額を表すドル記号は \$ と書く。
コードブロックなど、ほかの部分は変更しないでください。
```

### `$` で書いたのにソースのままのとき

- 複数行の `$$` ブロックのすぐ上か下に本文がある：空行を入れます。
- ブロックの中に空行がある：削除します。
- 複数行のブロックがリスト項目や引用の中にある：外に出すか、`$$…$$` を 1 行で書きます。
- ブロック内に「+ 」や「- 」で始まる行や、`=` だけの行がある：前の行につなげます。
- インラインの `$…$` が 2 行に分かれている、または `$ x $` と書いている：1 行にまとめ、内側の空白を取ります。
- `\begin{align}` が `$$` で囲まれていない：`$$` で囲みます。

### 使える KaTeX の範囲

基本は [KaTeX の対応表](https://katex.org/docs/support_table)のとおりですが、次の点が異なります。

- 化学式の `\ce`、`\pu` には拡張機能が必要で、MarsDawn には含まれていません。
- 数式内のリンクや画像のコマンド（`\href`、`\url`、`\includegraphics`）は無効です。
- `\gdef` で定義したマクロは、次の数式には引き継がれません。

つづりを間違えたコマンドは赤字で表示され、KaTeX が数式を解析できないときは、そのソースが赤字で表示されます。約 256 KB を超える Markdown ファイルでは、数式はソースのままになります。

### 次に

- PDF を人に渡す：[プリントと PDF](/ja/pdf/)。コマンドで変換するなら [Markdown から PDF へ](/ja/markdown-to-pdf/)。
- スクリプトやエージェント向けのオプション：[コマンドライン](/ja/cli/)。
- ファイルの開き方がわからない？[Mac で .md ファイルを開く方法](/ja/view-markdown-on-mac/)をご覧ください。
- MarsDawn のそのほかの機能：[機能一覧](/ja/features/)。

### Mac で試す

MarsDawn は無料でダウンロードできます。14 日間すべての機能を試したあと、USD 4.99 の一度きりの購入でロックを解除できます。サブスクリプションもアカウントもありません。macOS 26 以降が必要です。

[今すぐダウンロードして試す](https://apps.apple.com/app/id6812925073)

</details>

## ko

<details><summary>ko 整頁稿</summary>

```text
title: Mac에서 Markdown 수식 보기: $와 $$로 쓰는 KaTeX 미리보기
description: Markdown 수식을 $와 $$로 쓰면 Mac의 MarsDawn이 그려 줍니다. 되는 표기와 \(…\)가 보이는 모습, 에이전트에게 고치게 하는 프롬프트까지 담았습니다.
H1: Markdown 수식을 Mac에서 그려서 보세요.
```

인라인 수식은 `$…$`로, 별도 줄에 두는 디스플레이 수식은 `$$…$$`로 씁니다. MarsDawn은 이를 KaTeX로 그립니다. `\(…\)`와 `\[…\]`는 수식으로 **그려지지 않습니다**.

### 이렇게 쓰세요

````markdown
오일러 항등식은 $e^{i\pi} + 1 = 0$입니다. 원의 넓이는 $A = \pi r^2$입니다.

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

【그림: 위 내용을 MarsDawn에서 열어 소스와 미리보기를 나란히 놓은 화면(승인 후 촬영). alt: Mac의 MarsDawn. 왼쪽에는 달러 기호로 수식을 쓴 Markdown 소스, 오른쪽에는 그려진 수식.】

- 인라인: `$` 바로 안쪽에 공백을 두지 말고, 식 전체를 한 줄에 씁니다.
- 디스플레이: 여러 줄에 걸친 `$$` 블록은 앞뒤에 빈 줄이 하나씩 필요합니다.
- `math`로 표시한 코드 블록도 디스플레이 수식으로 그려집니다.
- 표의 셀과 제목 안에서도 수식을 쓸 수 있습니다.
- 코드 안의 `$`는 수식으로 처리하지 않습니다. 확실히 달러 기호로 보이게 하려면 `\$`라고 씁니다.

### 수식이 그려지는 곳

- **Mac 미리보기.** 파일을 열면 수식이 소스 옆에 나타납니다(⌘2).
- **훑어보기.** Finder에서 파일을 선택하고 스페이스 바를 누릅니다.
- **앱에서 내보낸 PDF.** “파일 ▸ PDF로 내보내기…”는 수식을 페이지에 그려 넣습니다.
- **명령줄.** 무료 `marsdawn export` 도구도 수식을 그리며 앱은 필요 없습니다: `marsdawn export notes.md`. macOS 15 이상이 필요합니다.
- **iPhone과 iPad.** MarsDawn에서 파일을 열면 읽는 페이지에 수식이 그려져 있습니다. iPhone과 iPad의 MarsDawn은 읽기 전용이라 편집할 수 없습니다.

### 에이전트가 `\(…\)`나 `\[…\]`로 썼다면

수식을 이렇게 쓰는 에이전트도 있습니다. MarsDawn은 이 두 표기를 그리지 않으므로 괄호와 TeX 명령이 그대로 보입니다.

| 파일에 쓴 것 | 화면에 보이는 것 |
|---|---|
| `\(a^2 + b^2\)` | `(a^2 + b^2)` |
| `\[ \int_0^1 x \, dx \]` | `[ \int_0^1 x , dx ]` |

두 표기의 지원은 [mars-dawn-kit#309](https://github.com/redtear1115/mars-dawn-kit/issues/309)에서 관리합니다. 백로그에 있고 일정은 정해지지 않았습니다. 지금은 에이전트에게 고쳐 쓰게 하세요. 아래 내용을 붙여 넣으면 됩니다.

```
이 Markdown 파일의 수식을 모두 달러 기호 표기로 바꿔 주세요.
- \(x\)는 $x$로 바꿉니다. 달러 기호 바로 안쪽에 공백을 두지 않고 한 줄에 씁니다.
- \[x\]는 디스플레이 블록으로 바꿉니다. $$ 한 줄, 수식, $$ 한 줄 순서로 쓰고, 블록 앞뒤에 빈 줄을 하나씩 둡니다.
- 여러 줄짜리 $$ 블록은 목록 항목이나 인용문 안에 넣지 않습니다.
- 블록 안에는 빈 줄을 두지 않고, 어떤 줄도 “+ ”나 “- ”로 시작하지 않으며, =만 있는 줄을 만들지 않습니다.
- 금액을 뜻하는 달러 기호는 \$로 씁니다.
코드 블록과 나머지 내용은 그대로 두세요.
```

### `$`로 썼는데도 소스가 보이나요?

- 여러 줄 `$$` 블록 바로 위나 아래에 글이 붙어 있음: 빈 줄을 넣으세요.
- 블록 안에 빈 줄이 있음: 지우세요.
- 여러 줄 블록이 목록 항목이나 인용문 안에 있음: 밖으로 빼거나 `$$…$$` 한 줄로 쓰세요.
- 블록 안의 어떤 줄이 “+ ”나 “- ”로 시작하거나 `=`만 있음: 윗줄에 붙이세요.
- 인라인 `$…$`가 두 줄로 나뉘었거나 `$ x $`처럼 씀: 한 줄에 쓰고 안쪽 공백을 지우세요.
- `\begin{align}`을 `$$`로 감싸지 않음: 감싸 주세요.

### 여기서 쓸 수 있는 KaTeX

[KaTeX 지원 표](https://katex.org/docs/support_table)가 기준이며, 다음 점이 다릅니다.

- 화학식 명령 `\ce`와 `\pu`는 확장 기능이 필요한데, MarsDawn에는 들어 있지 않습니다.
- 수식 안의 링크와 이미지 명령(`\href`, `\url`, `\includegraphics`)은 꺼져 있습니다.
- `\gdef`로 정의한 매크로는 다음 수식으로 이어지지 않습니다.

철자가 틀린 명령은 빨간색으로 표시되고, KaTeX가 수식을 해석하지 못하면 소스가 빨간색으로 보입니다. 약 256 KB가 넘는 Markdown 파일에서는 수식이 소스 그대로 남습니다.

### 다음

- PDF를 누군가에게 건네야 한다면: [프린트 및 PDF](/ko/pdf/). 명령으로 변환하려면 [Markdown을 PDF로](/ko/markdown-to-pdf/).
- 스크립트와 에이전트를 위한 옵션: [명령줄](/ko/cli/).
- 파일을 어떻게 여는지 모르겠다면? [Mac에서 .md 파일 여는 방법](/ko/view-markdown-on-mac/).
- MarsDawn의 다른 기능: [기능 한눈에 보기](/ko/features/).

### Mac에서 사용해 보세요

MarsDawn은 무료로 다운로드할 수 있습니다. 14일 동안 모든 기능을 체험한 뒤 USD 4.99에 한 번만 잠금 해제하세요. 구독도, 계정도 없습니다. macOS 26 이상이 필요합니다.

[지금 다운로드하고 체험하기](https://apps.apple.com/app/id6812925073)

</details>

## de

<details><summary>de 整頁稿</summary>

```text
title: Markdown-Formeln auf dem Mac: KaTeX mit $ und $$ in der Vorschau
description: Schreib Formeln in Markdown mit $ und $$ und sieh sie auf dem Mac gezeichnet. Was geht, was aus \( \) wird, und ein Prompt für deinen Agenten.
H1: Markdown-Formeln, auf deinem Mac gezeichnet.
```

Formeln im Fließtext schreibst du als `$…$`, abgesetzte Formeln als `$$…$$`. MarsDawn zeichnet sie mit KaTeX. `\(…\)` und `\[…\]` werden **nicht** als Formeln gezeichnet.

### So schreibst du sie

````markdown
Die eulersche Identität lautet $e^{i\pi} + 1 = 0$. Die Fläche eines Kreises ist $A = \pi r^2$.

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

[Abbildung: der Block oben in MarsDawn geöffnet, Quelltext und Vorschau nebeneinander; wird nach der Freigabe aufgenommen. alt: MarsDawn auf einem Mac, links Markdown-Quelltext mit Formeln in Dollarzeichen, rechts die gezeichneten Formeln.]

- Im Fließtext: kein Leerzeichen direkt innerhalb der `$`-Zeichen, und der ganze Ausdruck steht in einer Zeile.
- Abgesetzt: Ein `$$`-Block über mehrere Zeilen braucht davor und danach eine Leerzeile.
- Auch ein Codeblock mit der Kennzeichnung `math` wird als abgesetzte Formel gezeichnet.
- Formeln funktionieren auch in Tabellenzellen und Überschriften.
- Ein `$` in Code bleibt unangetastet. Für ein sicheres Dollarzeichen schreibst du `\$`.

### Wo die Formeln gezeichnet werden

- **In der Mac-Vorschau.** Öffne die Datei, und die Formeln stehen neben dem Quelltext (⌘2).
- **In der Übersicht.** Wähle die Datei im Finder aus und drücke die Leertaste.
- **Im PDF aus der App.** „Ablage ▸ Als PDF exportieren …“ zeichnet die Formeln in die Seite.
- **Von der Befehlszeile.** Auch das kostenlose Werkzeug `marsdawn export` zeichnet sie und braucht die App nicht: `marsdawn export notes.md`. Es braucht macOS 15 oder neuer.
- **Auf iPhone und iPad.** Öffne die Datei in MarsDawn, und auf der Seite, die du liest, sind die Formeln gezeichnet. Dort liest MarsDawn Dateien nur, bearbeiten kannst du sie nicht.

### Wenn dein Agent `\(…\)` oder `\[…\]` geschrieben hat

Manche Agenten schreiben Formeln so. MarsDawn zeichnet diese beiden Formen nicht, du siehst also Klammern und rohes TeX:

| In der Datei | Auf dem Bildschirm |
|---|---|
| `\(a^2 + b^2\)` | `(a^2 + b^2)` |
| `\[ \int_0^1 x \, dx \]` | `[ \int_0^1 x , dx ]` |

Die Unterstützung für diese beiden Formen wird in [mars-dawn-kit#309](https://github.com/redtear1115/mars-dawn-kit/issues/309) verfolgt. Sie steht im Backlog, ohne Termin. Lass deinen Agenten die Formeln vorerst umschreiben. Füge das ein:

```
Schreib alle Formeln in dieser Markdown-Datei auf Dollarzeichen um:
- Aus \(x\) wird $x$, ohne Leerzeichen direkt innerhalb der Dollarzeichen, in einer Zeile.
- Aus \[x\] wird ein abgesetzter Block: $$ in einer eigenen Zeile, die Formel, $$ in einer eigenen Zeile, mit einer Leerzeile vor und nach dem Block.
- Setz keinen mehrzeiligen $$-Block in einen Listenpunkt oder ein Zitat.
- Im Block keine Leerzeilen, keine Zeile mit „+“ oder „-“ und folgendem Leerzeichen beginnen und kein = allein in eine Zeile setzen.
- Ein Dollarzeichen, das Geld meint, schreibst du als \$.
Codeblöcke und alles andere bleiben unverändert.
```

### `$` verwendet und trotzdem nur Quelltext?

- Direkt über oder unter einem mehrzeiligen `$$`-Block steht Text: Füge eine Leerzeile ein.
- Im Block ist eine Leerzeile: Entferne sie.
- Ein mehrzeiliger Block steht in einem Listenpunkt oder Zitat: Zieh ihn heraus oder schreib ihn als einzeiliges `$$…$$`.
- Eine Zeile im Block beginnt mit „+“ oder „-“ und folgendem Leerzeichen oder besteht nur aus `=`: Häng sie an die Zeile darüber.
- Ein `$…$` im Fließtext ist auf zwei Zeilen verteilt oder als `$ x $` geschrieben: Schreib es in eine Zeile und lösch die inneren Leerzeichen.
- Um `\begin{align}` fehlt das `$$`: Setz es drumherum.

### Was KaTeX hier kann

Maßgeblich ist die [Funktionstabelle von KaTeX](https://katex.org/docs/support_table), mit diesen Unterschieden:

- Die Chemiebefehle `\ce` und `\pu` brauchen eine Erweiterung, die MarsDawn nicht mitbringt.
- Link- und Bildbefehle in einer Formel (`\href`, `\url`, `\includegraphics`) sind abgeschaltet.
- Ein mit `\gdef` definiertes Makro gilt nicht mehr in der nächsten Formel.

Ein falsch geschriebener Befehl erscheint in Rot, und wenn KaTeX eine Formel nicht lesen kann, siehst du ihren Quelltext in Rot. In einer Markdown-Datei über etwa 256 KB bleiben Formeln Quelltext.

### Weiter

- Du willst jemandem ein PDF geben: [Drucken und PDF](/de/pdf/), oder per Befehl [Markdown in PDF](/de/markdown-to-pdf/).
- Optionen für Skripte und Agenten: [Befehlszeile](/de/cli/).
- Unsicher, wie du die Datei öffnest? [So öffnest du .md-Dateien auf dem Mac](/de/view-markdown-on-mac/).
- Alles andere, was MarsDawn kann: [Funktionen](/de/features/).

### Probiere es auf deinem Mac aus

MarsDawn ist kostenlos erhältlich. Teste alles 14 Tage lang und schalte es dann einmalig für 4,99 USD frei. Kein Abo, kein Konto. Es braucht macOS 26 oder neuer.

[Jetzt laden und testen](https://apps.apple.com/app/id6812925073)

</details>

## fr

<details><summary>fr 整頁稿</summary>

```text
title: Formules en Markdown sur Mac : aperçu KaTeX avec $ et $$
description: Écrivez vos formules Markdown avec $ et $$ et voyez-les dessinées sur Mac. Ce qui marche, ce que devient \( \), et un prompt pour votre agent.
H1: Les formules Markdown, dessinées sur votre Mac.
```

Écrivez les formules en ligne avec `$…$` et les formules en bloc avec `$$…$$`. MarsDawn les dessine avec KaTeX. `\(…\)` et `\[…\]` ne sont **pas** dessinés comme des formules.

### Écrivez-les ainsi

````markdown
L’identité d’Euler s’écrit $e^{i\pi} + 1 = 0$. L’aire d’un disque est $A = \pi r^2$.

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

[Figure : le bloc ci-dessus ouvert dans MarsDawn, source et aperçu côte à côte ; capture à faire après validation. alt : MarsDawn sur un Mac, à gauche la source Markdown avec des formules entre signes dollar, à droite les formules dessinées.]

- En ligne : pas d’espace juste à l’intérieur des signes `$`, et toute l’expression sur une seule ligne.
- En bloc : un bloc `$$` de plusieurs lignes a besoin d’une ligne vide avant et après.
- Un bloc de code marqué `math` est lui aussi dessiné comme une formule en bloc.
- Les formules fonctionnent dans les cellules de tableau et les titres.
- Un `$` dans du code reste tel quel. Pour être sûr d’obtenir un signe dollar, écrivez `\$`.

### Où elles sont dessinées

- **Dans l’aperçu sur Mac.** Ouvrez le fichier et les formules apparaissent à côté de la source (⌘2).
- **Dans Coup d’œil.** Sélectionnez le fichier dans le Finder et appuyez sur la barre d’espace.
- **Dans le PDF de l’app.** « Fichier ▸ Exporter au format PDF… » dessine les formules dans la page.
- **En ligne de commande.** L’outil gratuit `marsdawn export` les dessine aussi, sans avoir besoin de l’app : `marsdawn export notes.md`. Il nécessite macOS 15 ou version ultérieure.
- **Sur iPhone et iPad.** Ouvrez le fichier dans MarsDawn : sur la page que vous lisez, les formules sont dessinées. Sur ces appareils, MarsDawn lit les fichiers sans les modifier.

### Si votre agent a écrit `\(…\)` ou `\[…\]`

Certains agents écrivent les formules ainsi. MarsDawn ne dessine pas ces deux formes : vous voyez donc des parenthèses ou des crochets, et du TeX brut.

| Dans le fichier | À l’écran |
|---|---|
| `\(a^2 + b^2\)` | `(a^2 + b^2)` |
| `\[ \int_0^1 x \, dx \]` | `[ \int_0^1 x , dx ]` |

La prise en charge de ces deux formes est suivie dans [mars-dawn-kit#309](https://github.com/redtear1115/mars-dawn-kit/issues/309). Elle est dans le backlog, sans date. En attendant, faites réécrire les formules par votre agent. Collez ceci :

```
Réécris toutes les formules de ce fichier Markdown avec des signes dollar :
- \(x\) devient $x$, sans espace juste à l’intérieur des signes dollar, sur une seule ligne.
- \[x\] devient un bloc : $$ seul sur sa ligne, la formule, $$ seul sur sa ligne, avec une ligne vide avant et après le bloc.
- Ne place pas de bloc $$ de plusieurs lignes dans un élément de liste ou une citation.
- Dans un bloc : aucune ligne vide, aucune ligne commençant par « + » ou « - » suivi d’une espace, et pas de = seul sur une ligne.
- Un signe dollar qui désigne de l’argent s’écrit \$.
Ne change rien aux blocs de code ni au reste.
```

### Vous avez utilisé `$` et vous voyez toujours la source ?

- Du texte touche le dessus ou le dessous d’un bloc `$$` de plusieurs lignes : ajoutez une ligne vide.
- Le bloc contient une ligne vide : supprimez-la.
- Un bloc de plusieurs lignes se trouve dans un élément de liste ou une citation : sortez-le, ou écrivez-le en un `$$…$$` d’une seule ligne.
- Une ligne du bloc commence par « + » ou « - » suivi d’une espace, ou se réduit à `=` : rattachez-la à la ligne du dessus.
- Un `$…$` en ligne est coupé sur deux lignes, ou écrit `$ x $` : gardez-le sur une ligne et retirez les espaces intérieures.
- `\begin{align}` n’est pas entouré de `$$` : ajoutez-les.

### Ce que KaTeX sait faire ici

La référence est le [tableau des fonctions de KaTeX](https://katex.org/docs/support_table), avec ces différences :

- Les commandes de chimie `\ce` et `\pu` demandent une extension que MarsDawn n’inclut pas.
- Les commandes de lien et d’image dans une formule (`\href`, `\url`, `\includegraphics`) sont désactivées.
- Une macro définie avec `\gdef` n’est pas conservée pour la formule suivante.

Une commande mal orthographiée s’affiche en rouge, et quand KaTeX ne peut pas analyser une formule, vous voyez sa source en rouge. Dans un fichier Markdown de plus de 256 Ko environ, les formules restent à l’état de source.

### Pour aller plus loin

- Vous remettez un PDF à quelqu’un : [Imprimer et PDF](/fr/pdf/), ou depuis une commande, [Markdown en PDF](/fr/markdown-to-pdf/).
- Les options pour les scripts et les agents : [Ligne de commande](/fr/cli/).
- Vous ne savez pas comment ouvrir le fichier ? [Ouvrir un fichier .md sur Mac](/fr/view-markdown-on-mac/).
- Tout ce que MarsDawn fait d’autre : [Fonctionnalités](/fr/features/).

### Essayez-le sur votre Mac

MarsDawn se télécharge gratuitement. Essayez tout pendant 14 jours, puis déverrouillez-le une fois pour 4,99 USD. Sans abonnement, sans compte. macOS 26 ou version ultérieure est requis.

[Télécharger et essayer](https://apps.apple.com/app/id6812925073)

</details>

## es

<details><summary>es 整頁稿</summary>

```text
title: Fórmulas en Markdown en Mac: vista previa de KaTeX con $ y $$
description: Escribe fórmulas en Markdown con $ y $$ y míralas dibujadas en tu Mac. Qué funciona, en qué se convierte \( \) y un prompt para tu agente.
H1: Fórmulas de Markdown, dibujadas en tu Mac.
```

Escribe las fórmulas en línea como `$…$` y las fórmulas en bloque como `$$…$$`. MarsDawn las dibuja con KaTeX. `\(…\)` y `\[…\]` **no** se dibujan como fórmulas.

### Escríbelas así

````markdown
La identidad de Euler es $e^{i\pi} + 1 = 0$. El área de un círculo es $A = \pi r^2$.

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

[Figura: el bloque anterior abierto en MarsDawn, con el código y la vista previa lado a lado; se capturará tras la aprobación. alt: MarsDawn en un Mac, a la izquierda el código Markdown con fórmulas entre signos de dólar y a la derecha las fórmulas dibujadas.]

- En línea: sin espacio justo por dentro de los signos `$`, y toda la expresión en una sola línea.
- En bloque: un bloque `$$` de varias líneas necesita una línea en blanco antes y otra después.
- Un bloque de código marcado como `math` también se dibuja como fórmula en bloque.
- Las fórmulas funcionan en celdas de tabla y en encabezados.
- Un `$` dentro de código se deja tal cual. Para asegurarte de que salga un signo de dólar, escribe `\$`.

### Dónde se dibujan

- **En la vista previa del Mac.** Abre el archivo y las fórmulas aparecen junto al código fuente (⌘2).
- **En Vista Rápida.** Selecciona el archivo en el Finder y pulsa la barra espaciadora.
- **En el PDF de la app.** «Archivo ▸ Exportar como PDF…» dibuja las fórmulas en la página.
- **Desde la línea de comandos.** La herramienta gratuita `marsdawn export` también las dibuja y no necesita la app: `marsdawn export notes.md`. Requiere macOS 15 o posterior.
- **En iPhone y iPad.** Abre el archivo en MarsDawn y verás las fórmulas dibujadas en la página que lees. Allí MarsDawn lee archivos, pero no los edita.

### Si tu agente escribió `\(…\)` o `\[…\]`

Algunos agentes escriben así las fórmulas. MarsDawn no dibuja estas dos formas, así que ves paréntesis o corchetes y TeX sin procesar:

| En el archivo | En pantalla |
|---|---|
| `\(a^2 + b^2\)` | `(a^2 + b^2)` |
| `\[ \int_0^1 x \, dx \]` | `[ \int_0^1 x , dx ]` |

La compatibilidad con estas dos formas se sigue en [mars-dawn-kit#309](https://github.com/redtear1115/mars-dawn-kit/issues/309). Está en el backlog, sin fecha. Por ahora, pide a tu agente que las reescriba. Pega esto:

```
Reescribe todas las fórmulas de este archivo Markdown con signos de dólar:
- \(x\) pasa a ser $x$, sin espacio justo por dentro de los signos de dólar y en una sola línea.
- \[x\] pasa a ser un bloque: $$ solo en una línea, la fórmula, $$ solo en una línea, con una línea en blanco antes y después del bloque.
- No metas un bloque $$ de varias líneas dentro de un elemento de lista ni de una cita.
- Dentro de un bloque no dejes líneas en blanco, no empieces ninguna línea con «+» o «-» seguido de un espacio y no pongas = solo en una línea.
- Un signo de dólar que signifique dinero se escribe \$.
No cambies los bloques de código ni nada más.
```

### ¿Usaste `$` y sigues viendo el código?

- Hay texto pegado justo encima o debajo de un bloque `$$` de varias líneas: añade una línea en blanco.
- Hay una línea en blanco dentro del bloque: quítala.
- Un bloque de varias líneas está dentro de un elemento de lista o de una cita: sácalo, o escríbelo como `$$…$$` en una sola línea.
- Una línea del bloque empieza con «+» o «-» seguido de un espacio, o es solo `=`: únela a la línea de arriba.
- Un `$…$` en línea está partido en dos líneas o escrito como `$ x $`: déjalo en una línea y quita los espacios interiores.
- `\begin{align}` no tiene `$$` alrededor: envuélvelo.

### Lo que KaTeX puede hacer aquí

La referencia es la [tabla de funciones de KaTeX](https://katex.org/docs/support_table), con estas diferencias:

- Los comandos de química `\ce` y `\pu` necesitan una extensión que MarsDawn no incluye.
- Los comandos de enlace e imagen dentro de una fórmula (`\href`, `\url`, `\includegraphics`) están desactivados.
- Una macro definida con `\gdef` no pasa a la fórmula siguiente.

Un comando mal escrito aparece en rojo, y cuando KaTeX no puede interpretar una fórmula, ves su código en rojo. En un archivo Markdown de más de unos 256 KB, las fórmulas se quedan como código.

### Siguiente

- Si vas a entregar un PDF: [Imprimir y PDF](/es/pdf/), o desde un comando, [Markdown a PDF](/es/markdown-to-pdf/).
- Opciones para scripts y agentes: [Línea de comandos](/es/cli/).
- ¿No sabes cómo abrir el archivo? [Cómo abrir archivos .md en Mac](/es/view-markdown-on-mac/).
- Todo lo demás que hace MarsDawn: [Funciones](/es/features/).

### Pruébalo en tu Mac

MarsDawn se descarga gratis. Prueba todo durante 14 días y desbloquéalo una sola vez por 4,99 USD. Sin suscripción y sin cuenta. Requiere macOS 26 o posterior.

[Descárgala y pruébala](https://apps.apple.com/app/id6812925073)

</details>

## 回連新頁（6 語）

**`/features/`**：「数学公式／数式／수식／Formeln／Formules／Fórmulas」小節，現有句子下方（原有連結保留）。

| 語系 | 文字 |
|---|---|
| zh-Hans | [Markdown 数学公式：哪些写法画得出来](/zh-hans/markdown-math-preview-mac/) |
| ja | [Markdown の数式：描画できる書き方とできない書き方](/ja/markdown-math-preview-mac/) |
| ko | [Markdown 수식: 그려지는 표기와 그려지지 않는 표기](/ko/markdown-math-preview-mac/) |
| de | [Markdown-Formeln: was gezeichnet wird und was nicht](/de/markdown-math-preview-mac/) |
| fr | [Formules Markdown : ce qui est dessiné et ce qui ne l’est pas](/fr/markdown-math-preview-mac/) |
| es | [Fórmulas en Markdown: qué se dibuja y qué no](/es/markdown-math-preview-mac/) |

**`/markdown-to-pdf/`**：收尾清單（接下来／次に／다음／Weiter／Pour aller plus loin／Siguiente）。

| 語系 | 文字 |
|---|---|
| zh-Hans | 公式只显示源代码？[Markdown 数学公式怎么写](/zh-hans/markdown-math-preview-mac/)。 |
| ja | 数式がソースのまま表示される？[Markdown で数式を書く方法](/ja/markdown-math-preview-mac/)。 |
| ko | 수식이 소스 그대로 보이나요? [Markdown에서 수식 쓰는 법](/ko/markdown-math-preview-mac/). |
| de | Formeln erscheinen als Quelltext? [So schreibst du Formeln in Markdown](/de/markdown-math-preview-mac/). |
| fr | Les formules s’affichent en source ? [Écrire des formules en Markdown](/fr/markdown-math-preview-mac/). |
| es | ¿Las fórmulas salen como código? [Cómo escribir fórmulas en Markdown](/es/markdown-math-preview-mac/). |

**`/cli/`**：「marsdawn export」節末。

| 語系 | 文字 |
|---|---|
| zh-Hans | 数学公式用 `$…$` 和 `$$…$$`，`\(…\)` 画不出来：[Markdown 数学公式](/zh-hans/markdown-math-preview-mac/)。 |
| ja | 数式は `$…$` と `$$…$$` で書きます。`\(…\)` は描画されません：[Markdown の数式](/ja/markdown-math-preview-mac/)。 |
| ko | 수식은 `$…$`와 `$$…$$`를 씁니다. `\(…\)`는 그려지지 않습니다: [Markdown 수식](/ko/markdown-math-preview-mac/). |
| de | Formeln stehen in `$…$` und `$$…$$`; `\(…\)` wird nicht gezeichnet: [Markdown-Formeln](/de/markdown-math-preview-mac/). |
| fr | Les formules s’écrivent avec `$…$` et `$$…$$` ; `\(…\)` n’est pas dessiné : [Formules en Markdown](/fr/markdown-math-preview-mac/). |
| es | Las fórmulas van con `$…$` y `$$…$$`; `\(…\)` no se dibuja: [Fórmulas en Markdown](/es/markdown-math-preview-mac/). |

**`/pdf/`**：「页面上会有什么／ページに載るもの／페이지에 담기는 것／Was auf der Seite landet／Ce qui se retrouve sur la page／Qué queda en la página」清單下方。

| 語系 | 文字 |
|---|---|
| zh-Hans | 文稿里有公式？导出前先[确认写法](/zh-hans/markdown-math-preview-mac/)。 |
| ja | 書類に数式がある？書き出す前に[書き方を確認](/ja/markdown-math-preview-mac/)してください。 |
| ko | 문서에 수식이 있나요? 내보내기 전에 [표기를 확인](/ko/markdown-math-preview-mac/)하세요. |
| de | Formeln in deiner Datei? [Prüf die Schreibweise](/de/markdown-math-preview-mac/), bevor du exportierst. |
| fr | Des formules dans votre fichier ? [Vérifiez leur écriture](/fr/markdown-math-preview-mac/) avant d’exporter. |
| es | ¿Tu archivo tiene fórmulas? [Revisa cómo están escritas](/es/markdown-math-preview-mac/) antes de exportar. |

**`/view-markdown-on-mac/`**：收尾清單（接下来／次に／다음／Weiter／Pour aller plus loin／Siguiente）。

| 語系 | 文字 |
|---|---|
| zh-Hans | 文件里有数学公式：[在 Mac 上看 Markdown 数学公式](/zh-hans/markdown-math-preview-mac/)。 |
| ja | ファイルに数式がある場合：[Mac で Markdown の数式を見る](/ja/markdown-math-preview-mac/)。 |
| ko | 파일에 수식이 있다면: [Mac에서 Markdown 수식 보기](/ko/markdown-math-preview-mac/). |
| de | Formeln in der Datei? [Markdown-Formeln auf dem Mac](/de/markdown-math-preview-mac/). |
| fr | Le fichier contient des formules ? [Formules Markdown sur Mac](/fr/markdown-math-preview-mac/). |
| es | ¿El archivo tiene fórmulas? [Fórmulas de Markdown en Mac](/es/markdown-math-preview-mac/). |

## llms.txt（另加 sitemap）

各行放到自己語言那一節（`## 简体中文`、`## 日本語`、`## 한국어`、`## Deutsch`、`## Français`、`## Español`）；sitemap 加 6 個網址。

```
- [Markdown 数学公式](https://marsdawn.southern-light.dev/zh-hans/markdown-math-preview-mac/index.md): 用 $…$ 和 $$…$$ 写数学公式，MarsDawn 以 KaTeX 画出来。\(…\) 和 \[…\] 目前画不出来，附让代理改写的提示词。
- [Mac で Markdown の数式](https://marsdawn.southern-light.dev/ja/markdown-math-preview-mac/index.md): $…$ と $$…$$ で書いた数式を MarsDawn が KaTeX で描画。\(…\) と \[…\] は描画されません。エージェントに書き直してもらうプロンプトつき。
- [Mac에서 Markdown 수식](https://marsdawn.southern-light.dev/ko/markdown-math-preview-mac/index.md): $…$와 $$…$$로 수식을 쓰면 MarsDawn이 KaTeX로 그립니다. \(…\)와 \[…\]는 그려지지 않으며, 에이전트에게 고치게 하는 프롬프트가 있습니다.
- [Markdown-Formeln auf dem Mac](https://marsdawn.southern-light.dev/de/markdown-math-preview-mac/index.md): Formeln mit $…$ und $$…$$ schreiben und in MarsDawn von KaTeX zeichnen lassen. \(…\) und \[…\] werden nicht gezeichnet; mit Prompt zum Umschreiben.
- [Formules Markdown sur Mac](https://marsdawn.southern-light.dev/fr/markdown-math-preview-mac/index.md): Écrivez vos formules avec $…$ et $$…$$ ; MarsDawn les dessine avec KaTeX. \(…\) et \[…\] ne sont pas dessinés ; un prompt pour les faire réécrire.
- [Fórmulas de Markdown en Mac](https://marsdawn.southern-light.dev/es/markdown-math-preview-mac/index.md): Escribe fórmulas con $…$ y $$…$$ y MarsDawn las dibuja con KaTeX. \(…\) y \[…\] no se dibujan; incluye un prompt para que tu agente las reescriba.
```

