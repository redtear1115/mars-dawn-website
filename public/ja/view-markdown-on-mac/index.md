# Mac の .md ファイルは、スペースキーでサクッと見る。

生成AI時代は、README も計画書もレポートも `.md` で届きます。中身を確かめたいだけなら、アプリを立ち上げる必要はありません。使うのは macOS のクイックルック（Quick Look、Finderでスペースキー）。ファイルを選んで、キーを1回押すだけです。

`#` や `**` がそのまま並んで読みにくいときは、Markdown に対応したクイックルック機能拡張を入れましょう。無料の QLMarkdown でも MarsDawn でも、整ったページで読めるようになります。ファイルは壊れていません。`.md` はプレーンテキストなので、記号がそのまま見えているだけです。

## スペースキーでプレビューする 3 ステップ

1. **クイックルック機能拡張を入れる。** どちらか一方で大丈夫です。MarsDawn は Mac App Store から入れます（機能拡張はアプリに含まれています。macOS 26 以降）。QLMarkdown は GitHub の配布ページか `brew install --cask qlmarkdown` で入れて、一度アプリを起動します。
2. **Finder で `.md` ファイルを選ぶ。** ダブルクリックはせず、1回クリックするだけです。
3. **スペースキーを押す。** 見出し、太字、表が整った形で表示されます。もう一度スペースキーを押すと閉じます。

## QLMarkdown と MarsDawn の違い

どちらもスペースキーのプレビューを整えてくれます。違いは、見たあとに何をしたいかです。

| 項目 | QLMarkdown | MarsDawn |
|---|---|---|
| クイックルックの料金 | 無料（オープンソース） | 無料（ロックを解除していなくても使えます） |
| アプリの料金 | 無料 | 14日間無料トライアルのあと、¥1,500（買い切り） |
| アプリで読む・直す | 開発元は、単体のエディタやビューアとしての利用は想定していないと説明しています | ソースとライブプレビューを並べて編集できます |
| 見た目の調整 | CSS テーマや表示オプションを細かく設定できます | MarsDawn で選んだテーマがクイックルックにも反映されます |
| 対応する macOS | 12 以降 | 26 以降 |
| iPhone・iPad | なし（Mac 用） | 閲覧用の版があります |

QLMarkdown の内容は、公式の GitHub ページ（バージョン 1.5.7）と Homebrew の情報によるものです（2026年12月8日時点）。

## どちらを選ぶ？

**QLMarkdown が向いている人：** クイックルックの表示だけあれば十分な人。CSS で見た目を作り込みたい人。macOS 26 より前の Mac を使っている人。

**MarsDawn が向いている人：** スペースキーで確認したあと、気になった箇所をアプリで開いて直したい人。ソースと整ったページを見比べながら読みたい人。

## MarsDawn でじっくり読む

MarsDawn は Mac 向けの Markdown エディタで、画面の表示は日本語に対応しています。`.md` ファイルを開くと、ソースの隣のライブプレビューで整ったページを読めます。Finder のプレビューはサクッと確認するため、ライブプレビューは読みながら直すためのものです。

- 入力すると同時にライブプレビューが更新され、2つのペインは一緒にスクロールします。
- ライブプレビューには [Mermaid](/ja/mermaid-preview-mac/) の図が描画され、コードブロックはハイライトされます。
- 直したい箇所は、隣のソースでそのまま編集できます。

Mac App Store から無料でダウンロードできます。14日間無料トライアルのあと、ロック解除は ¥1,500 の買い切りで、サブスクリプションではありません。macOS 26 以降が必要です。閲覧用の iPhone・iPad 版もあります。

[Mac App Store で MarsDawn を無料でダウンロード](https://apps.apple.com/app/id6812925073)

ターミナルを使う場合は、[Homebrew と mas でインストールする方法](/ja/cli/#mac-app)もあります。

Markdown を PDF にしたいだけなら、無料のコマンドラインツール `marsdawn` が使えます（macOS 15 以降）。`brew tap redtear1115/tap && brew install marsdawn` で入るのはコマンドラインツールだけで、アプリは含まれません。使い方は[Markdown から PDF へ](/ja/markdown-to-pdf/)をご覧ください。

## ダブルクリックで開くアプリを変える

スペースキーで見るだけでなく、アプリで開きたいときは、Finder で開くアプリを指定します。

1. **今回だけ選ぶ。** Control キーを押しながらファイルをクリックし、「このアプリケーションで開く」からアプリを選びます。
2. **いつも同じアプリで開く。** 「ファイル ▸ 情報を見る」（⌘I）を選び、「このアプリケーションで開く:」でアプリを選んで「すべてを変更…」をクリックします。MarsDawn は `.md`、`.markdown`、`.mdown`、`.mkd`、`.mkdn` のファイルを開けます。

## よくある質問

### .md ファイルとは？

`.md` ファイルは、Markdown で書かれたプレーンテキストのファイルです。Markdown は簡単な文字でテキストに印を付ける書き方で、`#` は見出し、`**` で囲むと太字、縦線は表のセルになります。拡張子 `.markdown`、`.mdown`、`.mkd`、`.mkdn` も同じものです。開発者は README やドキュメントに使い、生成AIや AI エージェントも計画やレポートを `.md` ファイルで返してくることがよくあります。

### プレビューで # や ** がそのまま表示されるのはなぜ？

`.md` はプレーンテキストなので、整えて表示する仕組みがないと記号がそのまま見えます。ファイルに問題はありません。Markdown に対応したクイックルック機能拡張を入れるか、Markdown をレンダリングするアプリで開いてください。

### Finder の「プレビュー」と MarsDawn のライブプレビューは何が違う？

Finder の「プレビュー」は、ファイルを選んでスペースキーを押すクイックルックのことで、中身を確認するためのものです。ライブプレビューは MarsDawn のウインドウでソースの隣に表示され、編集するとすぐに更新されます。

### MarsDawn のクイックルックは有料？

いいえ。機能拡張はアプリに含まれていて、無料トライアル中も、終了後も使えます。トライアル後に MarsDawn のアプリで読んだり編集したりするには、一度だけのロック解除（¥1,500）が必要です。

### 開くと文字化けするのはなぜ？

文字化けは、たいていファイルが UTF-8 以外の文字エンコーディングで保存されていて、開いたアプリが推測を誤ったために起こります。対処は、UTF-8 のコピーを保存することです。MarsDawn は UTF-8 ではないプレーンテキストファイルを読み取り専用で開き、ウインドウ上部のバーに読み込んだエンコーディングを表示します。そこにある「UTF-8 で別名保存…」、または「ファイル ▸ 別名で保存…」（⌥⇧⌘S）で、編集できる UTF-8 のコピーを書き出せます。

### .md ファイルを PDF にできる？

できます。MarsDawn で「ファイル ▸ PDF として書き出す…」（⌥⌘E）または「ファイル ▸ プリント…」を選ぶと、ページ分けされ、図が描画され、コードはハイライトされたまま、テーマのライトの配色で出力されます。アプリがなくても、無料の `marsdawn export` コマンドラインツールで同じ PDF を作れます：`marsdawn export notes.md`。[プリントと PDF](/ja/pdf/)と[Markdown から PDF へ](/ja/markdown-to-pdf/)をご覧ください。

### AI エージェントが書いた .md ファイルも開ける？

はい、MarsDawn はそのために作られています。ファイルを開いて、レンダリングされたページをソースの隣で読みます。エージェントが修正したら、もう一度開きます。エージェントが `marsdawn open plan.md` を実行して、MarsDawn でファイルを開いてくれることもできます。[エージェントが返してくるものを読む](/ja/reading-agent-output/)をご覧ください。

## 次に

- クイックルックについて詳しく：[Markdown のクイックルック](/ja/quicklook/)。
- ほかのビューアと比べる：[Mac向けMarkdownビューアのおすすめ8選](/ja/best-markdown-viewer-mac/)。
- エージェントの出力を確認する：[エージェントの計画をレビューする](/ja/reviewing-agent-plans/)、[AI エージェント向け marsdawn](/ja/cli/agents/)。
- コマンドラインツールのすべてのオプション：[コマンドライン](/ja/cli/)。
- MarsDawn ができないこと：[一覧はこちら](/ja/limits/)。
- HackMD に保存しているノート：[HackMD から Mac へ](/ja/from-hackmd/)。
- Markdown ファイルの中の図：[Mac で Mermaid をプレビューする](/ja/mermaid-preview-mac/)。
- ファイルに数式がある場合：[Mac で Markdown の数式を見る](/ja/markdown-math-preview-mac/)。

## その他

- [MarsDawn](https://marsdawn.southern-light.dev/ja/index.md): エージェントが書いた Markdown・JSON・YAML を確かめる Mac ネイティブアプリ。ライブプレビュー、Mermaid、KaTeX、クイックルック、PDF。無料で試せて、一度だけ USD 9.99。
- [機能一覧](https://marsdawn.southern-light.dev/ja/features/index.md): Mac ネイティブの Markdown・JSON・YAML エディタ：リアルタイムプレビュー、Mermaid と数式、テーマ、会議や保管に使える PDF とプリントのページ。
- [あなたの文章は Mac に残ります](https://marsdawn.southern-light.dev/ja/yours/index.md): MarsDawn にはアカウントも同期もクラウドもありません。Markdown 文書はあなたの Mac 上に、選んだファイルとフォルダの中に残ります。
- [無料で試して、一度だけ購入](https://marsdawn.southern-light.dev/ja/pay-once/index.md): MarsDawn は無料でダウンロードできます。14日間すべての機能を試したあと、USD 9.99 の一度だけの購入でロックを解除できます。サブスクリプションもアカウントも不要です。
- [プリントと PDF](https://marsdawn.southern-light.dev/ja/pdf/index.md): Mac でプレビューしてから、Markdown をプリントまたは PDF として保存。書類・ハンドブック・配布資料の3つのレイアウトで、図やコードの色も保たれます。
- [Mac アプリ](https://marsdawn.southern-light.dev/ja/native/index.md): 本物の Mac アプリである Markdown エディタ。ネイティブなウインドウとタブ、自動保存、バージョン履歴、Finder のクイックルック、Mac らしく動くテキストエディタ。
- [MarsDawn ができないこと](https://marsdawn.southern-light.dev/ja/limits/index.md): 同期なし、iPhone・iPad では編集不可、プラグインなし、アカウントなし。テーマは変更できますが、カスタム CSS は使えません。購入前に知っておいてください。
- [サポート](https://marsdawn.southern-light.dev/ja/support/index.md): macOS 向け Markdown エディタ MarsDawn のヘルプ。
- [プライバシーポリシー](https://marsdawn.southern-light.dev/ja/privacy/index.md): MarsDawn はデフォルトでデータを収集しません。オプションの利用統計は同意するまでオフのままで、文書と設定はあなたのデバイス上に残ります。
- [Mac で Mermaid をプレビューする](https://marsdawn.southern-light.dev/ja/mermaid-preview-mac/index.md): Mac で Mermaid の図を Markdown の隣に描画：リアルタイムプレビュー、クイックルック、PDF 書き出し。図に誤りがあると、エラーとその行が表示されます。
- [Mac で Markdown の数式](https://marsdawn.southern-light.dev/ja/markdown-math-preview-mac/index.md): Markdown の数式を $ と $$ で書くと、Mac の MarsDawn が描画します。使える書き方、\(…\) の表示、エージェントに直してもらうプロンプトも紹介。
- [Markdown のクイックルック](https://marsdawn.southern-light.dev/ja/quicklook/index.md): MarsDawn のクイックルックなら、Finder でスペースキーを押すだけで Markdown を描画して表示します。Mermaid 図、KaTeX 数式、ハイライトされたコードにも対応。トライアル終了後も使えます。
- [AI 用にコピー](https://marsdawn.southern-light.dev/ja/copy-for-ai/index.md): 選択したテキストをファイルパスと行番号ごとコピーして、Claude Code やほかのエージェントに貼り付けます。Mac だけで完結し、IDE もプラグインも要りません。
- [HackMD から Mac へ](https://marsdawn.southern-light.dev/ja/from-hackmd/index.md): HackMD のノートを .md でダウンロードして、Mac の MarsDawn で読む方法。全ノートのダウンロード、GitHub リポジトリからの移行、画像の扱いをまとめました。
- [Markdown から PDF へ](https://marsdawn.southern-light.dev/ja/markdown-to-pdf/index.md): 無料の marsdawn コマンドラインツールで、Mac 上の Markdown を PDF に変換します。Homebrew でインストールしてコマンド1つで実行：表、数式、Mermaid、コードに対応。
- [MarsDawn と比較：VS Code プレビュー、Obsidian、QLMarkdown、LynxOffice](https://marsdawn.southern-light.dev/ja/vs/index.md): Mac で Markdown を、多くはエージェントが書いたものを読んで確かめる方法を選ぶ人へ。表の各セルは、各社の公式ページか私たちの確認によるもので、いずれも 2026 年 10 月 16 日時点です（MarsDawn の PDF のセルは 2026 年 11 月 7 日に更新）。製品は変わるので、古くなることがあります。MarsDawn の価格は 2027 年 1 月 13 日からのものです。誤りに気づいたら、サポートのアドレスまでお知らせください。
- [MacMD Viewer と MarsDawn](https://marsdawn.southern-light.dev/ja/vs/macmd-viewer/index.md): MacMD Viewer は読み取り専用の Markdown ビューアで USD 19.99。MarsDawn は編集とプレビューを並べて表示し、14 日間無料、その後 USD 9.99 を一度だけ。項目ごとの比較、出典つき。
- [Mac向けMarkdownビューアのおすすめ8選（2026年）](https://marsdawn.southern-light.dev/ja/best-markdown-viewer-mac/index.md): 生成AIが書いた .md や README を Mac でサクッと確認したい人へ。Markdown ビューア8本を無料と有料（買い切り・サブスク）に分けて、価格、クイックルック、Mermaid、PDF などで比較しました。
- [コマンドライン](https://marsdawn.southern-light.dev/ja/cli/index.md): 無料の marsdawn コマンドラインツールで、Mac のシェル、スクリプト、LLM エージェントから Markdown を PDF に書き出せます。JSON 出力にも対応。Homebrew でインストール。
- [AI エージェント向け marsdawn](https://marsdawn.southern-light.dev/ja/cli/agents/index.md): marsdawn を呼び出して Markdown を PDF に変換する AI エージェントとスクリプトのためのリファレンス：コマンド、JSON 出力、スキーマ、終了コード、必要環境。
- [エージェント用スキル](https://marsdawn.southern-light.dev/ja/cli/skill/index.md): コーディングエージェントが読み込む1つのファイルです。自分が書いた Markdown を MarsDawn で開いてあなたに確認してもらう方法と、marsdawn のインストール、Markdown の PDF への書き出し、JSON の結果の読み取りを教えます。
- [MCP サーバー](https://marsdawn.southern-light.dev/ja/cli/mcp/index.md): marsdawn には自前の AI モデルがないので、どのエージェントが書いた Markdown かは関係ありません。CLI、skill ファイル、marsdawn-mcp という MCP サーバーのいずれからでも呼び出せ、三つとも同じ export を実行します。
- [トークンを抑えたレビュー](https://marsdawn.southern-light.dev/ja/token-efficient-review/index.md): 人が MarsDawn でレンダリングされたページを読みます。それがエージェントの context に読み戻されることはありません。ツール呼び出し自体も、レンダリングされた内容ではなく簡潔な JSON 結果を返すので、呼び出し自体も安上がりです。
- [他のツールで Markdown を見る場合との比較](https://marsdawn.southern-light.dev/ja/vs/markdown-preview-tools/index.md): VS Code の内蔵プレビュー、ブラウザ拡張機能、Claude Desktop のファイルプレビューで Markdown を読む場合と、MarsDawn を比較：それぞれが実際にレンダリングするもの、1つのファイルを開くのにかかる手間。
- [テーマ](https://marsdawn.southern-light.dev/ja/themes/index.md): それぞれライトとダークを備えた4種類の内蔵プレビューテーマに加え、Mac 版 MarsDawn の設定から開ける厳選ギャラリーも。クイックルックにも選んだテーマが反映されます。
- [テーマを作る](https://marsdawn.southern-light.dev/ja/themes/new/index.md): 配色といくつかのスタイルオプションを選ぶと、サンプル文書にその場で反映されます。できあがったテーマは GitHub の issue として送信できます。インストールも git も不要です。
- [エージェントとテーマを作る](https://marsdawn.southern-light.dev/ja/themes/agents/index.md): MarsDawn のテーマを作る AI エージェント向けの参考資料。theme.json の全フィールドの型と範囲、検証とレンダリングの CLI 手順、人に渡すリンク、投稿の方法。
- [テーマギャラリー](https://marsdawn.southern-light.dev/ja/themes/gallery/index.md): 開発者がレビューした MarsDawn のプレビューテーマを閲覧し、シナリオで絞り込み、問題があれば通報できます。ブラウザで自分のテーマを作れます。インストールも git も不要です。
- [書き出した PDF を共有する](https://marsdawn.southern-light.dev/ja/sharing-exported-pdfs/index.md): エージェントの書いた Markdown を PDF に書き出し、Markdown を読まず何もインストールしない同僚に渡します。構文もアプリもアカウントも、開くのに一切不要です。
- [AI の出力を人が確認する理由](https://marsdawn.southern-light.dev/ja/reviewing-ai-output/index.md): AI が書いた Markdown も、結局は人が理解しなければなりません。読みやすいからといって鵜呑みにはできません。MarsDawn はレンダリングされたページとソースを並べ、Mermaid 図と KaTeX 数式を描画するので、構造が一目で分かります。
- [エージェントが返してくるものを読む](https://marsdawn.southern-light.dev/ja/reading-agent-output/index.md): AI エージェントは仕事の成果を Markdown で返します：計画、仕様書、進捗報告。エージェントを作る人たちがチェックポイントや失敗について何を言うか、その出力がなぜ読みづらいのか、そして計画を 5 分でレビューするチェックリスト。
- [エージェントの透明性](https://marsdawn.southern-light.dev/ja/agent-transparency/index.md): Anthropic のエージェント構築ガイドは透明性を求めている：計画のステップを示せと。そこに何が書いてあり、何が書いてないか、そしてそのステップがなぜ結局読む必要のある Markdown ファイルになるのか。
- [エージェントの計画をレビューする](https://marsdawn.southern-light.dev/ja/reviewing-agent-plans/index.md): AI エージェントが実行前に渡してくる計画を、どのエディタでも使える 6 ステップの方法で、実例を交えて約 5 分でレビューする。
- [AI エージェントの .md が多すぎる：どれから読むか](https://marsdawn.southern-light.dev/ja/too-many-markdown-files/index.md): エージェントが 1 日に出す .md を読む順番。あなたの返事を待つもの、コードやデータを変えるもの、完了を告げるもの、そして読まなくていいもの。
- [AI エージェントでレガシーコードを理解する](https://marsdawn.southern-light.dev/ja/understand-legacy-codebase/index.md): AI エージェントに古いコードを触らせる前に、Mermaid フローチャートつきの案内書を Markdown で書かせる。コピーできるプロンプト、サンプル、確かめ方も。
- [エージェント設計パターン](https://marsdawn.southern-light.dev/ja/agent-design-patterns/index.md): Andrew Ng が描いた reflection、tool use、planning、multi-agent collaboration という 4 つの設計パターン、それぞれがどんな文書を返してくる傍向があるか。
- [テストのしかた](https://marsdawn.southern-light.dev/ja/how-we-test/index.md): あるテストが 1 台の Mac では通り、もう 1 台では失敗しました。製品は壊れておらず、テストが画面の色を読んでいたのです。テストを何層にも重ねるやり方と、まねできる 4 つの習慣。
- [更新履歴](https://marsdawn.southern-light.dev/ja/changelog/index.md): MarsDawn アプリと無料の marsdawn コマンドラインツールの、バージョンごとの変更点です。
- [ロードマップ](https://marsdawn.southern-light.dev/ja/roadmap/index.md): Mac、iPhone、iPad 向け MarsDawn で開発中の機能と次に予定している機能を、バージョンごとにまとめました。日付は書かず、未定のものは明記しています。
- [編集者の読書ノート](https://marsdawn.southern-light.dev/ja/reading-notes/index.md): AI エージェントを作っている人たちが実際に何を主張しているかを見る、6 本の短いノート——Anthropic、Chip Huyen、Lilian Weng、Harrison Chase、LangChain、Andrew Ng——それぞれが、エージェントの返してきたものを読む人にとって何を意味するか。
- [読書ノート：Anthropic](https://marsdawn.southern-light.dev/ja/reading-notes/anthropic-building-effective-agents/index.md): 2024 年 12 月に Anthropic が発表したガイドは workflow と agent を分けて考え、5 つの workflow パターンを説明している。そのうち 1 つは、もう一回の LLM 呼び出しがレビューを担う。これは、あなたのフォルダに落ちてくるものにとって何を意味するか。
- [読書ノート：Chip Huyen](https://marsdawn.southern-light.dev/ja/reading-notes/chip-huyen-agents/index.md): Chip Huyen が 2025 年 1 月に書いたエッセイは、エージェントの行動を read-only と write action に分ける。承認する前の 5 分間で、計画のどの行を特に見るべきかを見分ける、手早い方法。
- [読書ノート：Lilian Weng](https://marsdawn.southern-light.dev/ja/reading-notes/lilian-weng-llm-agents/index.md): Lilian Weng が 2023 年に書いた、広く引用されているサーベイは、LLM エージェントを、脳とプランニング、記憶、ツール利用の組み合わせとして描く。各部分が普通あなたに何を読ませることになるか、そして計画が予想外の事態に調整できないという、彼女自身が挙げる限界。
- [読書ノート：Harrison Chase](https://marsdawn.southern-light.dev/ja/reading-notes/harrison-chase-what-is-an-agent/index.md): Harrison Chase による 2024 年のエージェントの定義と、彼自身の agentic なふるまいのスペクトラム。システムがそのスペクトラムを進むほど観測可能性が重要になるという彼の主張を、そのファイルを読む人の側から見直す。
- [読書ノート：LangChain（Jess Ou）](https://marsdawn.southern-light.dev/ja/reading-notes/langchain-what-is-an-agent/index.md): LangChain が 2026 年に Jess Ou 名義で発表した「What is an AI agent?」は、Harrison Chase による 2024 年の定義とほぼ同一で、エージェントを自動評価する一連のパイプラインを説明している。そのパイプラインのどこがまだ人に委ねられ、どこがそうではないか。
- [読書ノート：Andrew Ng](https://marsdawn.southern-light.dev/ja/reading-notes/andrew-ng-design-patterns/index.md): The Batch の 5 本の手紙のなかで、Andrew Ng は reflection、tool use、planning、multi-agent collaboration を、信頼性と予測可能性でランク付けしている。そのランク付けが、どのパターンの出力をどれだけ注意深くチェックすべきかについて、何を示唆しているか。
- [テンプレート](https://marsdawn.southern-light.dev/ja/templates/index.md): エージェントが書き、あなたが読む文書のための Markdown テンプレート。仕様書、フローチャート、議事録。それぞれにエージェントへのプロンプトが付きます。
- [仕様書テンプレート](https://marsdawn.southern-light.dev/ja/templates/spec/index.md): 要件、Mermaid のフロー図、受け入れ基準を含む Markdown の仕様書テンプレート。エージェントが埋め、あなたが MarsDawn で確認します。
- [フローチャートテンプレート](https://marsdawn.southern-light.dev/ja/templates/flowchart/index.md): Markdown で書く Mermaid フローチャートのテンプレート。図の下に各ステップを書き出します。Mac でプレビューし、PDF に書き出せます。
- [議事録テンプレート](https://marsdawn.southern-light.dev/ja/templates/meeting-notes/index.md): 決定事項と、担当者付きのアクションアイテムをまとめる Markdown の議事録テンプレート。エージェントが書き、あなたが MarsDawn で確かめます。
- [English](https://marsdawn.southern-light.dev/view-markdown-on-mac/index.md): How to open a Markdown file: on a Mac, choose File > Open... in MarsDawn, or double-click the .md file. On iPhone, tap Open and pick the file.
- [繁體中文](https://marsdawn.southern-light.dev/zh-hant/view-markdown-on-mac/index.md): Mac 怎麼開 md 檔：雙擊、設成預設 App、在 Finder 用快速查看。AI agent 寫出來的 .md，也可以用 MarsDawn 打開，讀排好版的頁面。
- [简体中文](https://marsdawn.southern-light.dev/zh-hans/view-markdown-on-mac/index.md): Mac 上怎么打开 md 文件：双击、设为默认 App、在访达用快速查看。AI 代理写出来的 .md，也可以用 MarsDawn 打开，读排好版的页面。
- [Deutsch](https://marsdawn.southern-light.dev/de/view-markdown-on-mac/index.md): So öffnest du eine .md-Datei auf dem Mac: Doppelklick, Standard-App, Übersicht im Finder. Von einem KI-Agenten geschriebene .md liest du gerendert in MarsDawn.
- [Français](https://marsdawn.southern-light.dev/fr/view-markdown-on-mac/index.md): Ouvrir un fichier .md sur Mac : double-clic, app par défaut, Coup d’œil dans le Finder. Les .md écrits par un agent IA se lisent mis en forme dans MarsDawn.
- [Español](https://marsdawn.southern-light.dev/es/view-markdown-on-mac/index.md): Cómo abrir un archivo .md en una Mac: doble clic, app predeterminada, Vista Rápida en el Finder. Lee en MarsDawn, ya renderizados, los .md de un agente de IA.
- [한국어](https://marsdawn.southern-light.dev/ko/view-markdown-on-mac/index.md): Mac에서 .md 파일을 여는 방법: 더블 클릭, 기본 앱 지정, Finder 훑어보기. AI 에이전트가 쓴 .md 파일은 MarsDawn에서 렌더링된 모습으로 읽으세요.
