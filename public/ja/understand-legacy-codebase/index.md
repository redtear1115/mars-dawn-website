# 古いコードを引き継いだら、変更の前にまず地図を。

他人が残したものでも、何年も前に自分で書いたものでも、古いプロジェクトを引き継いだとき、最初にエージェントに頼むのは修正ではない。まず案内書を書かせる。エントリポイント、主なモジュール、データが通る経路を 1 本、危険な箇所、エージェントが確信を持てない点を、Mermaid フローチャートを添えた Markdown ファイル 1 つにまとめてもらう。それから、その案内書をコードと突き合わせる。

## 最初のプロンプトの前に

- プロジェクトに `CLAUDE.md` や `AGENTS.md` があれば、先に開いて読む。Claude Code はセッションを始めるたびに `CLAUDE.md` を読み、Codex は作業を始める前に `AGENTS.md` を読む。古い指示がエージェントを思わぬ方向へ連れていくことがある。
- プロジェクトを git で管理しているなら、`git status` を実行し、すでに変更されているものを控えておく。

## 1. 頼むのは変更ではなく、案内書

```
このプロジェクトを引き継ぎます。ファイルの編集、移動、削除はしないでください。何もインストールしないでください。アプリ、テスト、スクリプトを実行する前に、必ず私に確認してください。書き込んでよいファイルは TOUR.md だけです。

コードを読んで、次の節からなる TOUR.md を書いてください。

1. 何をするものか：3 行以内。
2. エントリポイント：実行が始まるすべての場所（サーバー、CLI コマンド、cron ジョブ、queue worker）。それぞれに場所と関数名を付ける。
3. 主なモジュール：1 モジュールにつき 1 行。パス、役割、呼び出し元。
4. 1 本の経路を最初から最後まで：いちばん重要なエントリポイントを選び、入力から結果の保存まで順に追う。各ステップに場所と関数名を付ける。
5. その経路の Mermaid フローチャート：1 ステップにつき 1 ノード、番号は上の一覧に合わせる。ラベルはすべて半角の二重引用符（"）で囲む。推測したつながりは破線の矢印にする。
6. 危険な箇所：削除、マイグレーション、送信、支払いをするコード。共有されるグローバルな状態。重要なのにテストがない部分。
7. 不確かな点：推測した内容、追いきれなかった呼び出し、読んでいない部分をすべて。

場所はすべて `パス:行番号` の形で、バッククォートで囲んでください。開いて見ていない行は引用しないでください。記述ごとに印を付けてください。コードを開いて確かめたなら（コード確認）、名前、コメント、ドキュメントから推し量ったなら（推測）、分からなければ（不明）です。コメントや README がコードと食い違う場合は、そう書いてください。鍵、パスワード、個人情報はファイルに書き写さないでください。
```

大きなプロジェクトでは、一度に頼むのはフォルダ 1 つか経路 1 本にする。案内書が短ければ、最後まで確かめられる。

## こんなものが返ってくる

架空のショップのバックエンドの例：

````markdown
# 案内：shop-backend

## 何をするものか

ウェブショップの注文を受け、カードに請求し、領収書をメールで送る。

## エントリポイント

- `server.js:12` `start()`：HTTP サーバーを起動する。（コード確認）
- `jobs/receipts.js:8` `run()`：領収書をまだ送っていない注文に、領収書をメールする。（コード確認）

## 主なモジュール

| パス | 役割 | 呼び出し元 |
|---|---|---|
| `routes/orders.js` | リクエストを検査して、決済処理を呼ぶ | `server.js`（コード確認） |
| `services/checkout.js` | 金額を計算し、カードに請求し、注文を保存する | `routes/orders.js`（コード確認） |
| `db/orders.js` | 注文テーブルを読み書きする | 決済処理、領収書ジョブ（コード確認） |

## 1 本の経路：注文する

1. `routes/orders.js:21` `createOrder()` がリクエスト本文を検査する。（コード確認）
2. `services/checkout.js:14` `priceCart()` が合計金額を出す。（コード確認）
3. `services/checkout.js:40` `charge()` が決済サービスを呼ぶ。カードが拒否されると 402 を返す。（コード確認）
4. `db/orders.js:9` `insertOrder()` が注文を保存する。（コード確認）
5. `jobs/receipts.js:8` `run()` があとでその注文を拾い、領収書を送る。（推測：どちらも `receipt_sent` 列を使うが、直接の呼び出しは見つからなかった）

## フローチャート

```mermaid
flowchart TD
    S1["1. createOrder()<br/>routes/orders.js:21"] --> S2["2. priceCart()<br/>services/checkout.js:14"]
    S2 --> S3["3. charge()<br/>services/checkout.js:40"]
    S3 -->|"決済成功"| S4["4. insertOrder()<br/>db/orders.js:9"]
    S3 -->|"カード拒否"| E["402 を返す"]
    S4 -.->|"推測"| S5["5. run()<br/>jobs/receipts.js:8"]
```

## 危険な箇所

- `services/checkout.js:40`：注文を保存する前にカードに請求する。保存に失敗すると、客は支払ったのに注文が残らない。（コード確認）
- `jobs/receipts.js:8`：実際の顧客にメールを送る。（コード確認）
- `services/checkout.js` のテストは見つからなかった。（コード確認）

## 不確かな点

- `jobs/receipts.js` を何が、どのくらいの頻度で実行するのか。リポジトリに crontab はない。（不明）
- `admin/` は読んでいない。（不明）
````

![Mac の MarsDawn で TOUR.md を開いた画面。左に Markdown のソース、右に描画された注文のフローチャート。](https://marsdawn.southern-light.dev/assets/screens/tour-en-2360.png)

Mermaid を描画できるビューアなら、どれでも読める。Mac の MarsDawn なら、ソースと描画されたフローチャートを左右に並べて表示でき（⌘2）、図が描画できないときは、プレビューに [Mermaid のエラーメッセージ](/ja/mermaid-preview-mac/)が表示される。

図が描画できない原因のひとつは、引用符で囲んでいないラベル内の丸かっこだ。`A[createOrder()]` は失敗し、`A["createOrder()"]` なら通る。自分でフローチャートを書き始めるなら、[フローチャートテンプレート](/ja/templates/flowchart/)が使える。

## 2. コードと突き合わせる

1. git の場合：もう一度 `git status` を実行する。増えているのは `TOUR.md` だけのはずだ。
2. 最初に「不確かな点」を読む。そこが地図の空白だ。
3. 案内書が引用している行をすべて出力する（プロジェクトのルートで、Unix シェルから）：

   ```sh
   grep -oE '`[^` ]+:[0-9]+`' TOUR.md | tr -d '`' | sort -u | while IFS=: read -r f n; do printf '%s:%s  %s\n' "$f" "$n" "$(sed -n "${n}p" "$f")"; done
   ```

   ファイルがない、行が空、行の中身が説明と合わない。そういう節は未確認とみなし、エージェントに書き直させる。
4. その 1 本の経路を、ソース上で順にたどる。各ステップは本当に次へつながっているか。分岐やエラー時の戻りが抜けていないか。ほかの呼び出し元は検索して探す：`grep -rn "priceCart" .`
5. フローチャートを見る。実線の矢印はどれも、次のステップを実際に起こしている行を指せるはずだ。指せないものは推測として扱う。
6. この経路が確かめられたら、次のエントリポイントへ。間違いを見つけたら、エージェントに `TOUR.md` を直させる。そうすれば、手元に残るのは訂正済みの版になる。

## 3. 推測と誤りを見抜く

（コード確認）はエージェントが自分で付けた印で、証拠ではない。そこも抜き取りで確かめる。次のようなものには特に注意する：

- 引用された行に、挙げられた関数がない。
- 「おそらく」「たぶん」「一般的には」「はずだ」といった言葉。
- 名前を言い換えただけの説明：「`UserManager` はユーザーを管理する」。
- 筋は通っているのに、行番号がない説明。
- イベント名、文字列、リフレクション、設定を経由する呼び出し。こう聞く：「この呼び出しをしているのはどの行ですか？」

## 何かを変える前に

案内書がコードと合ったら、編集の前に計画を出してもらい、実行させる前に[計画をレビューする](/ja/reviewing-agent-plans/)。

## 次に

- エージェントが書いたものの読み方：[エージェントが返してくるものを読む](/ja/reading-agent-output/)。
- Mac で Claude Code を使うなら：[エージェントが書いたものを、変わった行で開く](/ja/claude-code-markdown-viewer/)。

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
- [English](https://marsdawn.southern-light.dev/understand-legacy-codebase/index.md): Before your AI agent touches old code, have it write a tour in Markdown with a Mermaid flowchart. A prompt to copy, a sample, and how to check it.
- [繁體中文](https://marsdawn.southern-light.dev/zh-hant/understand-legacy-codebase/index.md): 讓 agent 改舊專案之前，先叫它寫一份 Markdown 導覽和 Mermaid 流程圖。附可直接複製的提示詞、範例導覽，以及怎麼抓出猜的和寫錯的地方。
- [简体中文](https://marsdawn.southern-light.dev/zh-hans/understand-legacy-codebase/index.md): 让代理改旧项目之前，先叫它写一份 Markdown 导览和 Mermaid 流程图。附可直接复制的提示词、范例导览，以及怎么抓出猜的和写错的地方。
- [Deutsch](https://marsdawn.southern-light.dev/de/understand-legacy-codebase/index.md): Bevor dein KI-Agent alten Code anfasst, lass ihn eine Tour in Markdown mit Mermaid-Flussdiagramm schreiben. Prompt zum Kopieren, Beispiel und Prüfweg.
- [Français](https://marsdawn.southern-light.dev/fr/understand-legacy-codebase/index.md): Avant que votre agent IA ne touche à l’ancien code, faites-lui écrire une visite guidée en Markdown avec un organigramme Mermaid. Prompt, exemple, vérification.
- [Español](https://marsdawn.southern-light.dev/es/understand-legacy-codebase/index.md): Antes de que tu agente de IA toque código antiguo, pídele un recorrido en Markdown con un diagrama de flujo Mermaid. Prompt, ejemplo y cómo comprobarlo.
- [한국어](https://marsdawn.southern-light.dev/ko/understand-legacy-codebase/index.md): 에이전트가 오래된 코드를 건드리기 전에, Mermaid 순서도를 담은 Markdown 안내서부터 쓰게 하세요. 복사해 쓰는 프롬프트, 예시, 확인하는 방법을 담았습니다.
