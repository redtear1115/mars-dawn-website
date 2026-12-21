# Mac の Markdown（.md）ビューアおすすめ8選：無料と有料で比較

生成AI時代は、README も計画書もレポートも `.md` で届きます。Mac でサクッと中身を確かめたいとき、何を入れればよいでしょうか。答えは、見るだけでよいのか、そのあと直したいのかで変わります。ここでは8本を無料と有料に分けて、価格、向いている人、欠点をまとめました。

## 見るだけなら、まずスペースキー

Mac には、アプリを開かずにファイルを確かめるクイックルック（Quick Look、Finderでスペースキー）があります。`#` や `**` がそのまま並んで読みにくいときは、Markdown に対応したクイックルック機能拡張を入れましょう。手順は[Mac の .md ファイルの開き方](/ja/view-markdown-on-mac/)に3ステップでまとめています。

機能拡張の例として、QLMarkdown と MarsDawn の違いを紹介します。

- **QLMarkdown**：クイックルック用の無料の機能拡張です。CSS で見た目を調整でき、macOS 12 以降で使えます。開発元は、単体のエディタやビューアとしての利用は想定していないと説明しています。
- **MarsDawn**：クイックルックは無料で使えます。気になった箇所は MarsDawn のアプリで開いて直せますが、アプリを使い続けるには、14日間無料トライアルのあと ¥1,500（買い切り）の購入が必要です。macOS 26 以降で使えます。

## 比較表

### 無料

| アプリ | 価格 | クイックルック | Mermaid | 数式 | PDF | 自動再読み込み | 構成 |
|---|---|---|---|---|---|---|---|
| MacDown 3000 | 無料 | あり | あり | MathJax | あり | あり | ネイティブ |
| MarkEdit | 無料 | あり（ソースを装飾して表示） | ポップアップ表示（全体は拡張機能） | ポップアップ表示（全体は拡張機能） | Pandoc を使用 | 記載なし | ネイティブ（Web ビュー） |
| Obsidian | 無料（一部の追加サービスはサブスク） | 記載なし | あり | MathJax | あり | あり | Electron |
| QLMarkdown | 無料 | それ自体 | オプション | MathJax（オプション） | 記載なし | 該当なし | ネイティブ |
| VS Code | 無料 | 記載なし | あり（1.121 以降） | KaTeX | 標準ではなし | 記載なし | Electron |

### 有料（買い切り・サブスク）

| アプリ | 価格 | クイックルック | Mermaid | 数式 | PDF | 自動再読み込み | 構成 |
|---|---|---|---|---|---|---|---|
| Marked 3 | サブスク：月額 ¥500／年額 ¥5,000。買い切り：¥11,000 | 別売りの Marked QL（¥1,500） | あり | MathJax、KaTeX | あり、ページ番号付き | あり | ネイティブ |
| MarsDawn | 買い切り ¥1,500（14日間無料トライアル） | あり（無料） | あり | KaTeX | あり、ハンドブックと配布資料はページ番号付き | あり、取り消し可 | ネイティブ |
| Typora | 買い切り USD 14.99（税別） | 記載なし | あり | MathJax | あり、ページ番号付き | 記載なし | ネイティブ |

MarsDawn の価格は2027年1月13日からのもの、Marked と Typora の価格は2026年12月8日時点のものです。MarsDawn と Marked は App Store 日本の表示価格、Typora は公式ストアの米ドル価格です。Mermaid と数式の列は、各アプリで文書を表示するときの対応です（QLMarkdown はクイックルックの表示）。「記載なし」は、公式の資料で確認できなかった項目です。

## 無料で使えるビューア・エディタ

### MacDown 3000

開発が止まった MacDown の、コミュニティによる後継版です。無料のオープンソース（MIT）のネイティブアプリで、ライブプレビュー、Mermaid、数式、PDF 書き出し、クイックルックに対応し、ファイルが外で変更されると再読み込みします。

- 向いている人：無料のネイティブアプリで、ソースとプレビューを左右に並べたい人。
- 欠点：コマンドラインから行番号を指定して開く方法は記載されていません。
- 価格：無料。

### MarkEdit

軽くて無料のネイティブアプリです（編集部分は Web ビュー内の CodeMirror）。表、数式、Mermaid はポップアップでその場を確かめられます。文書全体のプレビューは、公式拡張機能の MarkEdit-preview で追加します。

- 向いている人：Mac らしく速いプレーンテキストのツールが欲しい人。
- 欠点：文書全体のプレビューには拡張機能が、PDF にするには Pandoc が必要です。
- 価格：無料（MIT）。

### Obsidian

リンクし合う Markdown ファイルの保管庫（Vault）を中心にしたノートアプリで、Mermaid、MathJax、PDF 書き出し、自動再読み込みに対応しています。

- 向いている人：自分のメモで知識ベースを作る人。
- 欠点：Electron アプリで、ファイルは保管庫の中にあるときに最も使いやすくなります。
- 価格：無料。Sync と Publish は有料のサブスクリプションです。

### QLMarkdown

クイックルックの機能拡張です。Finder で `.md` ファイルを選んでスペースキーを押すと、整った形で表示されます。Mermaid と MathJax はオプションで、CSS テーマも設定できます。

- 向いている人：Finder でサクッと見られれば十分な人。
- 欠点：読んだり編集したりするアプリではなく、PDF 書き出しの記載もありません。
- 価格：無料（オープンソース、GPL-3.0）。

### VS Code のプレビュー

標準の Markdown プレビューは、1.121 から Mermaid を内蔵し、KaTeX の数式にも対応しています。

- 向いている人：普段から VS Code で作業している開発者。
- 欠点：Electron アプリで、PDF 書き出しは標準ではありません。
- 価格：無料。

## 有料のアプリ

### Marked

Marked 3 は、ほかのアプリで書いた Markdown を見るためのプレビューアです。ファイルが変わるたびに再読み込みし、Mermaid、MathJax、KaTeX に対応し、ページ番号付きの PDF を作れます。以前の Marked 2 も販売されています。

- 向いている人：自分のエディタを使い続けながら、きれいなプレビューと印刷が欲しい書き手。
- 欠点：クイックルックは別売りの Marked QL（¥1,500）です。
- 価格：Marked 3 は無料でダウンロードでき、サブスクは月額 ¥500 または年額 ¥5,000、買い切りは ¥11,000 です（公式サイトによると、現在は期間限定の導入価格です）。Marked 2 は買い切り ¥2,200。

### MarsDawn

ソースとライブプレビューを左右に並べるネイティブの Mac アプリで、画面の表示は日本語に対応しています。Mermaid の図と KaTeX の数式を内蔵し、クイックルックはトライアル中かどうかに関係なく使えます。自分で選ばない限り、データが Mac の外に出ることはありません。Mac 版のほかに、閲覧用の iPhone・iPad 版もあります。

- 向いている人：生成AIの出力や README を読んで、気になる箇所をすぐ直したい人。
- 欠点：macOS 26 以降が必要です。PDF にページ番号を付けるには、ハンドブックか配布資料のレイアウトを選びます（初期設定の書類レイアウトには付きません）。
- 価格：Mac App Store から無料でダウンロードできます。14日間無料トライアルのあと、¥1,500 の買い切り（App Store 日本、2027年1月13日からの価格）。サブスクリプションではなく、アカウントも不要です。

### Typora

プレビューがそのまま文書になる書き味のエディタで、Mermaid、MathJax、ヘッダやフッタにページ番号を入れられる PDF 書き出しに対応しています。

- 向いている人：仕上がりに近い画面で書きたい人。
- 欠点：ソースとプレビューを左右に並べる表示はありません。
- 価格：買い切り USD 14.99（税別、3台まで）。15日間の試用があります。

## AI エージェントと使う人へ

コーディングエージェントに `.md` を書かせて確認するなら、MarsDawn には次の機能もあります。

- 開いているファイルをエージェントが保存すると、その変更は1回の「ディスクから更新」としてウインドウに反映されます。変更された箇所にはマークが付き、更新は取り消せます。
- `marsdawn open notes.md:120` で、指定した行を開けます。
- 「AI 用にコピー」と「参照をコピー」で、気になる箇所をエージェントに渡せます。
- エージェント向けの[スキル](/ja/cli/skill/)と [MCP サーバー](/ja/cli/mcp/)があります。

コマンドラインツール `marsdawn` は無料です（macOS 15 以降）。`brew tap redtear1115/tap && brew install marsdawn` でインストールされるのはコマンドラインツールだけで、アプリは含まれません。`marsdawn export` で PDF を作るだけならアプリは不要ですが、`marsdawn open` には MarsDawn アプリが必要です。

## MarsDawn が向かない人

- リンクし合う自分のメモの知識ベースを育てている人。Obsidian はそのために作られています。
- VS Code から離れたくない人。標準のプレビューが無料で使えます。
- Finder でプレビューできれば十分な人。QLMarkdown は無料です。
- macOS 26 より前の Mac を使っている人。MacDown 3000 や QLMarkdown を検討してください。

## よくある質問

### Mac で Markdown を無料で見るには？

Finder でサクッと見るだけなら、QLMarkdown などのクイックルック機能拡張が手軽です。アプリで読むなら、MacDown 3000、Obsidian、VS Code が無料です。MarsDawn も、クイックルックは無料で使えます。

### Mermaid に対応した無料の Mac 向け Markdown ビューアは？

MacDown 3000、Obsidian、VS Code（1.121 以降）が内蔵しています。QLMarkdown はオプションで対応します。MarkEdit は図のポップアップ表示ができ、文書全体のプレビューは拡張機能で追加します。

### 有料のアプリは、買い切りとサブスクのどちら？

MarsDawn（¥1,500）と Typora（USD 14.99）は買い切りです。Marked 3 は、サブスク（月額 ¥500／年額 ¥5,000）と買い切り（¥11,000）から選べます。

### ページ番号付きの PDF を書き出せるのは？

Typora、Marked 3、MarsDawn です。MarsDawn ではハンドブックか配布資料のレイアウトを選びます。初期設定の書類レイアウトにページ番号は付きません。

### Electron ではないアプリは？

Obsidian と VS Code 以外はネイティブです（MarkEdit は編集部分に Web ビューを使っています）。

### コマンドラインから指定行でファイルを開けるのは？

MarsDawn（`marsdawn open notes.md:120`）と VS Code（`code -g file:line`）です。ほかは記載がありません。

[今すぐダウンロードして試す](https://apps.apple.com/app/id6812925073)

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
- [Mac で .md ファイルを開く方法](https://marsdawn.southern-light.dev/ja/view-markdown-on-mac/index.md): 生成AIが書いた .md をサクッと確認するなら、クイックルック（Quick Look、Finderでスペースキー）。Mac で Markdown をプレビューする 3 ステップと、QLMarkdown（無料）と MarsDawn の使い分けを紹介します。
- [Mac で Mermaid をプレビューする](https://marsdawn.southern-light.dev/ja/mermaid-preview-mac/index.md): Mac で Mermaid の図を Markdown の隣に描画：リアルタイムプレビュー、クイックルック、PDF 書き出し。図に誤りがあると、エラーとその行が表示されます。
- [Mac で Markdown の数式](https://marsdawn.southern-light.dev/ja/markdown-math-preview-mac/index.md): Markdown の数式を $ と $$ で書くと、Mac の MarsDawn が描画します。使える書き方、\(…\) の表示、エージェントに直してもらうプロンプトも紹介。
- [Markdown のクイックルック](https://marsdawn.southern-light.dev/ja/quicklook/index.md): MarsDawn のクイックルックなら、Finder でスペースキーを押すだけで Markdown を描画して表示します。Mermaid 図、KaTeX 数式、ハイライトされたコードにも対応。トライアル終了後も使えます。
- [AI 用にコピー](https://marsdawn.southern-light.dev/ja/copy-for-ai/index.md): 選択したテキストをファイルパスと行番号ごとコピーして、Claude Code やほかのエージェントに貼り付けます。Mac だけで完結し、IDE もプラグインも要りません。
- [HackMD から Mac へ](https://marsdawn.southern-light.dev/ja/from-hackmd/index.md): HackMD のノートを .md でダウンロードして、Mac の MarsDawn で読む方法。全ノートのダウンロード、GitHub リポジトリからの移行、画像の扱いをまとめました。
- [Markdown から PDF へ](https://marsdawn.southern-light.dev/ja/markdown-to-pdf/index.md): 無料の marsdawn コマンドラインツールで、Mac 上の Markdown を PDF に変換します。Homebrew でインストールしてコマンド1つで実行：表、数式、Mermaid、コードに対応。
- [MarsDawn と比較：VS Code プレビュー、Obsidian、QLMarkdown、LynxOffice](https://marsdawn.southern-light.dev/ja/vs/index.md): Mac で Markdown を、多くはエージェントが書いたものを読んで確かめる方法を選ぶ人へ。表の各セルは、各社の公式ページか私たちの確認によるもので、いずれも 2026 年 10 月 16 日時点です（MarsDawn の PDF のセルは 2026 年 11 月 7 日に更新）。製品は変わるので、古くなることがあります。MarsDawn の価格は 2027 年 1 月 13 日からのものです。誤りに気づいたら、サポートのアドレスまでお知らせください。
- [MacMD Viewer と MarsDawn](https://marsdawn.southern-light.dev/ja/vs/macmd-viewer/index.md): MacMD Viewer は読み取り専用の Markdown ビューアで USD 19.99。MarsDawn は編集とプレビューを並べて表示し、14 日間無料、その後 USD 9.99 を一度だけ。項目ごとの比較、出典つき。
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
- [English](https://marsdawn.southern-light.dev/best-markdown-viewer-mac/index.md): Eight Markdown viewers for Mac compared by price, Mermaid, math, PDF, live reload, Quick Look and native vs Electron, with who each one suits.
- [繁體中文](https://marsdawn.southern-light.dev/zh-hant/best-markdown-viewer-mac/index.md): Markdown 閱讀器推薦：只想讀、不想改的話，Mac 和 iPhone 各用哪一款。比較 10 款的價格、iPhone／iPad、唯讀、Mermaid、數學式和 PDF，依情境分組。
- [简体中文](https://marsdawn.southern-light.dev/zh-hans/best-markdown-viewer-mac/index.md): 比较 8 款 Mac Markdown 查看器的价格、Mermaid、数学公式、PDF、自动重新载入、快速查看与原生／Electron，并说明各自适合谁。
- [Deutsch](https://marsdawn.southern-light.dev/de/best-markdown-viewer-mac/index.md): Acht Markdown-Viewer für den Mac im Vergleich: Preis, Mermaid, Formeln, PDF, Live-Neuladen, Übersicht, nativ oder Electron, und für wen sich jeder eignet.
- [Français](https://marsdawn.southern-light.dev/fr/best-markdown-viewer-mac/index.md): Huit lecteurs Markdown pour Mac comparés : prix, Mermaid, maths, PDF, rechargement en direct, Coup d’œil, natif ou Electron, et à qui chacun convient.
- [Español](https://marsdawn.southern-light.dev/es/best-markdown-viewer-mac/index.md): Ocho visores de Markdown para Mac comparados por precio, Mermaid, fórmulas, PDF, recarga en vivo, Vista Rápida y nativo o Electron, y para quién es cada uno.
- [한국어](https://marsdawn.southern-light.dev/ko/best-markdown-viewer-mac/index.md): Mac용 Markdown 뷰어 8종을 가격, Mermaid, 수식, PDF, 자동 새로 고침, 훑어보기, 네이티브/Electron으로 비교하고 각각 누구에게 맞는지 정리했습니다.
