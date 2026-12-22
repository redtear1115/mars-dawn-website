# プライバシーポリシー

Mac、iPhone、iPad 向け Markdown アプリ、MarsDawn がどのようにあなたの情報を扱うか。

最終更新日：2026-12-20

> **MarsDawn アプリは、デフォルトであなたに関するデータを収集しません**。アカウントも、広告もありません。オプションの利用統計はデフォルトでオフになっており、「共有する」を選ばない限り有効になりません。文書と設定はあなたのデバイス上に残ります。

## このウェブサイト

アプリとこのウェブサイトは別のものです。ウェブサイトのアナリティクス設定はアプリには適用されず、アプリはデフォルトでデータを収集しません（アプリ内のオプションの利用統計については下で説明します）。ウェブサイトの訪問が記録され得るのは、marsdawn.southern-light.dev だけです。

このサイトは**Google タグマネージャー**経由で読み込まれる**Google アナリティクス 4**を使用しています。訪問者は最初、分析が拒否された状態で始まります。Google の同意モードは、バナーで「同意する」を選ぶまで、クッキーを使わず持続的な識別子も含まない通信だけを送ります。「同意しない」を選んだ場合、または何も選ばなかった場合も、この状態が続きます。以前に「同意する」を選んでいた場合でも、あとから「同意しない」に変更すると、分析はすぐに無効になり、下記のクッキーも削除されます。いつでもフッターの「Cookie 設定」リンクから選択を変更できます。この選択はブラウザのローカルストレージにのみ保存され、当サイト独自のクッキーではありません。また、チームメンバーは URL パラメータを使って自身のブラウザのローカルストレージに内部フラグを保存し、当サイトが Google タグマネージャーを読み込まず、分析リクエストも送信しないようにでき、一般の訪問者にはこのフラグがないため影響はありません。

同意すると、Google アナリティクスは自身のクッキー（`_ga` と `_ga_<測定 ID>`）を設定し、次を記録します。

- **ページビューと参照元**。閲覧されたページと、ブラウザが送信した場合の参照元アドレス。
- **おおよその位置情報、デバイス、ブラウザ**。IP アドレスから推定される、市区町村レベル程度までの位置情報、デバイスの種類、OS、ブラウザ。いずれも個人を特定できるものではありません。
- **サイトを離れるクリックとスクロール**。Google アナリティクスの拡張計測機能は、サイトを離れるクリック（Mac App Store へのリンクなど）と、ページをどこまでスクロールしたかを記録します。
- **IP アドレス**。Google アナリティクス 4 は IP アドレスを記録・保存しません。
- **記録しないもの**。アカウントはありません。このサイトにアカウント機能がないためです。文書も、入力した文字も記録しません。サイトをまたいだ広告もなく、あなたのプロフィールも作りません。アプリが `/themes/` 以下のテーマファイルを取りに行くリクエストは対象外で、送られません。`/themes/new/` と `/themes/gallery/` のテーマシミュレーターとギャラリーは完全にブラウザ内で動作し、テーマのデータを Google アナリティクスに送ることもありません。
- **保持期間**。Google はこのデータを14か月保持したあと、削除します。
- **データの処理場所**。Google タグマネージャーと Google アナリティクスは Google が運営しており、データは米国および Google が事業を行うその他の国で処理される場合があります。
- **ホスティング**。サイトは Cloudflare 上にあります。どのホストとも同じく、リクエストに応答する間は IP アドレスを見ます。それはホスト自身のログであり、上のアナリティクスではありません。

## アプリ内のオプションの利用統計

MarsDawn アプリは、デフォルトでは利用データを一切収集しません。オプションの「利用統計」を提供するバージョン（iOS 1.1.0 以降、Mac 1.2.4 以降）では、同意画面で「共有する」を選ぶか、設定で「利用統計を共有」をオンにしない限り、収集はオフのままです。「共有しない」を選ぶ、画面を閉じる、またはそのままにしても、データは収集されず、どの機能にも影響しません。

選択はいつでも設定から変更できます（Mac では「MarsDawn › 設定… › プライバシー」、iPhone と iPad ではホーム画面の「設定」ボタン）。「利用統計を共有」をオフにすると、収集はただちに停止し、デバイス上の分析識別子と関連データがリセットされ、再オープン回数の判定のためにデバイス内に保存されていたローカルの閲覧履歴も消去されます。すでに送信されたデータが削除されることはありません。

「利用統計を共有」がオンのとき、MarsDawn は **Google Analytics for Firebase** を使って次を記録します。

- **機能の利用状況と書類の種類**。書類を開く・読む（大まかなアクティブ時間とスクロール深度の区分で記録）、アウトライン・検索・リンクの使用、AI 引き継ぎ操作（操作の種類、選んだ AI アシスタント、行数の区分。本文は含みません）、書き出し、プリント、共有、トライアルや購入の手順、読み込みエラーなどの高レベルなイベントと、書類の種類（`md`、`pdf`、`html`、`json`、`yaml`、`txt`、`image`、`other`）。
- **デバイス上で判定するシグナル**。書類をどこから開いたか（Finder、サイドバー、コマンドラインなど）。以前に開いたことがあるか、その後変更されたか。最後の変更からどれくらい経っているか（区分）。エージェントの出力らしいかどうか（`.claude/plans` フォルダにある、`marsdawn` コマンドで開いた、開く前の1分以内に変更された、または「クリップボードから新規作成」で作った）。開いている間に変更されたか、その変更をあとで見たか。そしてエージェントの出力については、目を通して対応した形跡（たとえば「AI 用にコピー」を使った、アウトラインや検索で移動しながら読み進めた）と、ファイルが書き込まれてからの経過時間（区分）。1回の閲覧で発生したイベントには、その閲覧のために作られたランダムな ID が共通して付きます。いずれにも、ファイル名、パス、内容は含まれません。
- **Firebase の自動イベント**。Firebase が、初回起動、セッションの開始、App や OS のアップデートなどの基本的なイベントを独自に記録することもあります。
- **アプリとデバイスの環境**。App のバージョン、プラットフォーム（`mac` または `ios`）、デバイスのモデル、OS のバージョン。
- **ランダムな App 識別子**。Firebase がランダムに生成するアプリインスタンス識別子。あなたの身元や Apple Account には結び付きません。
- **おおよその地域**。IP アドレスから推定される大まかな地域。Google アナリティクス側で「地域とデバイスに関する詳細なデータの収集」はオフになっています。
- **購入とライセンスの状況**。大まかなライセンス状態（`trial`、`unlocked`、`expired`）と、トライアル、購入、復元のイベント。支払い情報は Apple 側にとどまります。
- **決して収集しないもの**。MarsDawn は、書類の内容、ファイル名、ファイルパス、クリップボードのテキスト、あなたが入力した内容を一切収集しません。広告には使わず、他社アプリをまたいだトラッキングも行いません。
- **保持期間と処理場所**。Google はこのデータを14か月保持したあと削除します。Google Analytics for Firebase は Google が運営しており、データは米国および Google が事業を行うその他の国で処理される場合があります。

**デバイス内の閲覧履歴**。「利用統計を共有」がオンの間、同じファイルを開き直したか、変更されたかを判定するために、MarsDawn は開いたファイル（最大500件）の記録をデバイス内に保持します。内容は、パスのソルト付き SHA-256 ハッシュと、ファイルサイズ、更新日時、最後に開いた日時です。ハッシュ化するのはパスだけです。ソルト、ハッシュ、ファイルサイズ、正確な日時を MarsDawn が送信することはありません。ほかの App 設定と同じように、この記録はデバイスのバックアップに含まれる場合があります。

## ローンチアンケート

2026年10月26日から11月8日まで、MarsDawn は Google フォームで短いアンケートを実施しました。回答するかどうかはあなた次第で、アンケート期間中、アプリ自体はデータを収集しませんでした。

- **収集する内容。** あなたの回答と、入力したメールアドレスだけです。それ以外は収集しません。
- **メールアドレス。** 先着500名の方にコードをお送りするために使います。アップデート通知にチェックを入れなかった場合は、コードの送信後30日以内に削除します。チェックを入れた場合は、MarsDawn のバージョンアップのお知らせを送るためだけに保管し、メールにはワンクリックで配信を停止できるリンクが付きます。配信を停止するまで保管します。
- **回答。** アンケート終了後は、メールアドレスとは別に保管します。匿名化して集計したうえで、公開するまとめに載ることがあります。
- **共有も販売もしません**。ほかの目的にも使いません。
- **保存場所。** 回答は Google フォームを通じて Google に保存され、Google のプライバシーポリシーが適用されます。
- **削除。** 回答やメールアドレスを早めに削除したい場合は、support@southern-light.dev までご連絡ください。

## あなたの Mac に残るもの

- **あなたの文書**。MarsDawn は、あなたが開いた、保存した、または選んだファイルとフォルダだけを読み書きします。App がそれらをどこかにアップロードすることはありません。
- **あなたの設定**。外観、プレビューのテーマ、ウインドウのレイアウト、画像の設定は、あなたの Mac 上にある App 自身の環境設定に保存されます。
- **許可したフォルダへのアクセス**。フォルダ内の画像やページファイルを MarsDawn に表示させたり、メモフォルダを選んだりすると、App はそのフォルダを再び開けるように macOS のブックマークを保持します。サイドバーで開いたフォルダは、ウインドウが開いている間だけでなく、設定で削除するまで MarsDawn から読み書き可能な状態が続きます。フォルダはいつでも MarsDawn › 設定で削除できます。

## MarsDawn がインターネットを使うとき

MarsDawn は完全にオフラインで動作します。インターネットに接続するのは**あなたが選んだときだけ**、ウェブを参照する文書、「URL を開く…」にペーストしたリンク、テーマギャラリー、または利用統計をオンにした場合の統計データの送信に対してです。文書については次のとおりです。

- **Markdown 文書**。ウェブ画像はデフォルトでブロックされています。プレビューで*イメージを読み込む*をクリックするか、*表示 › Web イメージを読み込む*を選ぶか、設定で*リモートイメージを自動的に読み込む*をオンにしたときだけ読み込まれます。画像を文書のフォルダにダウンロードするのは別のコマンドで、後述します。Markdown 文書が参照するそれ以外のものは、ウェブから読み込まれません。
- **HTML 文書**。HTML 文書は静的な状態で開きます。コードは実行されず、ウェブから何も読み込まれません。文書に実行され得るコードが含まれる場合、その文書について*表示 › この書類を実行*を選ぶことができます。すると、その文書のコードは、あなたが停止するか、文書が再読み込みされるか、ウインドウを閉じるまで実行され続けます。この選択が記憶されることはなく、設定項目でもありません。実行中、文書はネットワーク経由でデータを送信でき、自身のフォルダとその中のフォルダにある画像、スタイルシート、フォント、メディアを読み取れます。実行されるコードには、文書が https のサイトからダウンロードするものも含まれることがあります。そのコードはファイルには含まれておらず、いつでも変わる可能性があります。ダウンロード先のサイトには、ほかのウェブサイトと同じようにリクエストが届きます。http のアドレスからのコードは実行されません。

MarsDawn は https 経由でのみウェブコンテンツを読み込みます。http のみのアドレスは、どの設定でも読み込まれることはなく、MarsDawn がそれを https に書き換えることもありません。Markdown 文書では、プレビューにその代わりのプレースホルダーが表示されます。

ウェブコンテンツを読み込むとき、あなたの Mac はそれを配信するサーバーへ直接リクエストを送ります。他のウェブリクエストと同様に、これによってそれらのサーバーはあなたの IP アドレスとリクエストされた内容を知ることができます。MarsDawn の開発者はこれらの情報を一切受け取りません。

プレビュー内でクリックしたリンクは、デフォルトのウェブブラウザで、そのブラウザ自体のプライバシー方針に従って開きます。音声と動画が自動的に再生されることはありません。

「編集 › Web イメージを書類フォルダにダウンロード…」を選び（Mac 1.2.4 以降）、ホストが一覧表示されるダイアログで「ダウンロード」をクリックすると、MarsDawn は Markdown 文書にリンクされている https のウェブ画像を、配信しているサイトから直接ダウンロードします。MarsDawn のサーバを経由することはありません。各画像は、文書に書かれているアドレスでリクエストされます。リダイレクトは最大 3 回まで、https のアドレスにだけ従います。リダイレクト先が一覧にないホストになることもあります。このコマンドは、「ダウンロード」をクリックするまで何もダウンロードしません。MarsDawn は、アカウント、クッキー、保存されたパスワード、識別子、その他の文書データをリクエストに加えず、どのサイトにもサインインしません。リクエストには MarsDawn からのものであることが示されます。他のウェブリクエストと同様に、リクエスト先のサーバにはあなたの IP アドレスとリクエストされた内容が伝わります。ダウンロードした画像は文書の隣の `assets` フォルダに保存され、文書内のそのリンクは保存されたファイルを指すように書き換えられます。

「ファイル › URL を開く…」を選び（Mac 1.2.5 以降）、公開されている https リンクをペーストして「開く」をクリックすると、MarsDawn はその Markdown ファイルを、配信しているサイトから直接ダウンロードします。MarsDawn のサーバを経由することはありません。GitHub、Gist、GitLab、Bitbucket、HackMD のファイルまたはノートのページのリンクは、代わりにそのサービスの生テキスト用アドレスにリクエストします。リダイレクトは最大 3 回まで、https のアドレスにだけ従います。「開く」をクリックするまで何もダウンロードされず、MarsDawn がこのリンクを保存することもありません。MarsDawn は、アカウント、クッキー、保存されたパスワード、識別子、文書のデータをリクエストに加えず、どのサイトにもサインインしません。リクエストには MarsDawn からのものであることが示されます。他のウェブリクエストと同様に、リクエスト先のサーバにはあなたの IP アドレスとリクエストされた内容が伝わります。

「設定 › 外観モード › テーマを追加…」を開く、「テーマのアップデートを確認」を選ぶ、またはテーマをインストール・アップデートすると、MarsDawn は marsdawn.southern-light.dev からテーマの一覧、プレビュー、テーマファイルをダウンロードします。テーマが自動的にアップデートされるのは、これらのダウンロード中だけで、バックグラウンドで行われることはありません。このリクエストには、アカウント、識別子、クッキー、文書のデータは含まれません。他のウェブリクエストと同様に、このサイトのホスティングを担う Cloudflare はあなたの IP アドレスと、どのファイルがリクエストされたかを知ることができます。「テーマを報告…」はアプリからリクエストを送らず、ブラウザまたはメール App で GitHub またはメールのリンクを開くだけです。

## Siri、ショートカット、Spotlight

MarsDawn は Siri、ショートカット App、Spotlight 向けに、文書の作成やメモの追加などのアクションを提供します。これらを使用すると、入力したテキストはあなたの Mac 上の MarsDawn に渡され、そのアクションが指定する場所（新規文書、または選んだメモフォルダ内の `Inbox.md`）にのみ保存されます。Siri に話した音声は、[Apple のプライバシーポリシー](https://www.apple.com/legal/privacy/)のもとで Apple が処理します。

## 書き出しとプリント

PDF の書き出しとプリントは、あなたの Mac 上で行われます。PDF は選んだ場所に保存されます。プリントは macOS を通じて選んだプリンタに送られます。

## marsdawn コマンドラインツール

別途配布される、使うかどうかを選べる `marsdawn` コマンドラインツールも、完全にあなたの Mac 上で動作します。指定した Markdown ファイルを読み込み、要求された PDF を書き出します。`--allow-remote-images` を指定したときだけウェブ画像を読み込みます。

## 子ども

MarsDawn アプリは、子どもを含め、誰からもデフォルトではデータを収集しません。オプションの利用統計をオンにした場合でも、アプリはアカウント、氏名、個人プロファイルを収集せず、上記で説明した利用データだけを記録します。ウェブサイトに記録される訪問はアカウントではなく、誰かを識別するためにも使いません。

## 購入

MarsDawn は App Store（Mac、iPhone、iPad）を通じて販売されます。購入は Apple 自身の規約のもとで処理され、開発者があなたの支払い情報を受け取ることはありません。

## このポリシーの変更

MarsDawn がデータの扱い方を変える場合、そのバージョンがリリースされる前にこのページが更新され、冒頭の日付も変わります。

## お問い合わせ

プライバシーに関するご質問：[support@southern-light.dev](mailto:support@southern-light.dev)

## その他

- [MarsDawn](https://marsdawn.southern-light.dev/ja/index.md): エージェントが書いた Markdown・JSON・YAML を確かめる Mac ネイティブアプリ。ライブプレビュー、Mermaid、KaTeX、クイックルック、PDF。無料で試せて、一度だけ USD 4.99。
- [機能一覧](https://marsdawn.southern-light.dev/ja/features/index.md): Mac ネイティブの Markdown・JSON・YAML エディタ：リアルタイムプレビュー、Mermaid と数式、テーマ、会議や保管に使える PDF とプリントのページ。
- [あなたの文章は Mac に残ります](https://marsdawn.southern-light.dev/ja/yours/index.md): MarsDawn にはアカウントも同期もクラウドもありません。Markdown 文書はあなたの Mac 上に、選んだファイルとフォルダの中に残ります。
- [無料で試して、一度だけ購入](https://marsdawn.southern-light.dev/ja/pay-once/index.md): MarsDawn は無料でダウンロードできます。14日間すべての機能を試したあと、USD 4.99 の一度だけの購入でロックを解除できます。サブスクリプションもアカウントも不要です。
- [プリントと PDF](https://marsdawn.southern-light.dev/ja/pdf/index.md): Mac でプレビューしてから、Markdown をプリントまたは PDF として保存。書類・ハンドブック・配布資料の3つのレイアウトで、図やコードの色も保たれます。
- [Mac アプリ](https://marsdawn.southern-light.dev/ja/native/index.md): 本物の Mac アプリである Markdown エディタ。ネイティブなウインドウとタブ、自動保存、バージョン履歴、Finder のクイックルック、Mac らしく動くテキストエディタ。
- [MarsDawn ができないこと](https://marsdawn.southern-light.dev/ja/limits/index.md): 同期なし、iPhone・iPad では編集不可、プラグインなし、アカウントなし。テーマは変更できますが、カスタム CSS は使えません。購入前に知っておいてください。
- [サポート](https://marsdawn.southern-light.dev/ja/support/index.md): macOS 向け Markdown エディタ MarsDawn のヘルプ。
- [Mac で .md ファイルを開く方法](https://marsdawn.southern-light.dev/ja/view-markdown-on-mac/index.md): 生成AIが書いた .md をサクッと確認するなら、クイックルック（Quick Look、Finderでスペースキー）。Mac で Markdown をプレビューする 3 ステップと、QLMarkdown（無料）と MarsDawn の使い分けを紹介します。
- [Mac で Mermaid をプレビューする](https://marsdawn.southern-light.dev/ja/mermaid-preview-mac/index.md): Mac で Mermaid の図を Markdown の隣に描画：リアルタイムプレビュー、クイックルック、PDF 書き出し。図に誤りがあると、その図のソースとエラーメッセージが表示されます。
- [Mac で Markdown の数式](https://marsdawn.southern-light.dev/ja/markdown-math-preview-mac/index.md): Markdown の数式を $ と $$ で書くと、Mac の MarsDawn が描画します。使える書き方、\(…\) の表示、エージェントに直してもらうプロンプトも紹介。
- [Markdown のクイックルック](https://marsdawn.southern-light.dev/ja/quicklook/index.md): MarsDawn のクイックルックなら、Finder でスペースキーを押すだけで Markdown を描画して表示します。Mermaid 図、KaTeX 数式、ハイライトされたコードにも対応。トライアル終了後も使えます。
- [AI 用にコピー](https://marsdawn.southern-light.dev/ja/copy-for-ai/index.md): 選択したテキストをファイルパスと行番号ごとコピーして、Claude Code やほかのエージェントに貼り付けます。Mac だけで完結し、IDE もプラグインも要りません。
- [HackMD から Mac へ](https://marsdawn.southern-light.dev/ja/from-hackmd/index.md): HackMD のノートを .md でダウンロードして、Mac の MarsDawn で読む方法。全ノートのダウンロード、GitHub リポジトリからの移行、画像の扱いをまとめました。
- [Markdown から PDF へ](https://marsdawn.southern-light.dev/ja/markdown-to-pdf/index.md): 無料の marsdawn コマンドラインツールで、Mac 上の Markdown を PDF に変換します。Homebrew でインストールしてコマンド1つで実行：表、数式、Mermaid、コードに対応。
- [MarsDawn と比較：VS Code プレビュー、Obsidian、QLMarkdown、LynxOffice](https://marsdawn.southern-light.dev/ja/vs/index.md): Mac で Markdown を、多くはエージェントが書いたものを読んで確かめる方法を選ぶ人へ。表の各セルは、各社の公式ページか私たちの確認によるもので、いずれも 2026 年 10 月 16 日時点です（MarsDawn の PDF のセルは 2026 年 11 月 7 日に更新）。製品は変わるので、古くなることがあります。誤りに気づいたら、サポートのアドレスまでお知らせください。
- [MacMD Viewer と MarsDawn](https://marsdawn.southern-light.dev/ja/vs/macmd-viewer/index.md): MacMD Viewer は読み取り専用の Markdown ビューアで USD 19.99。MarsDawn は編集とプレビューを並べて表示し、14 日間無料、その後 USD 4.99 を一度だけ。項目ごとの比較、出典つき。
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
- [エージェント設計パターン](https://marsdawn.southern-light.dev/ja/agent-design-patterns/index.md): Andrew Ng が描いた reflection、tool use、planning、multi-agent collaboration という 4 つの設計パターン、それぞれがどんな文書を返してくる傾向があるか。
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
- [English](https://marsdawn.southern-light.dev/privacy/index.md): MarsDawn collects no data by default. Optional usage statistics stay off until you consent, and your documents and settings stay on your devices.
- [繁體中文](https://marsdawn.southern-light.dev/zh-hant/privacy/index.md): MarsDawn 預設不收集任何資料。選用的使用統計在同意前保持關閉，你的文件與設定都留在你的裝置上。
- [简体中文](https://marsdawn.southern-light.dev/zh-hans/privacy/index.md): MarsDawn 默认不收集任何数据。可选的使用统计在同意前保持关闭，你的文稿与设置都留在你的设备上。
- [Deutsch](https://marsdawn.southern-light.dev/de/privacy/index.md): MarsDawn erhebt standardmäßig keine Daten. Optionale Nutzungsstatistiken bleiben deaktiviert, bis du zustimmst, und deine Dokumente und Einstellungen bleiben auf deinen Geräten.
- [Français](https://marsdawn.southern-light.dev/fr/privacy/index.md): MarsDawn ne collecte aucune donnée par défaut. Les statistiques d’utilisation facultatives restent désactivées tant que vous n’y consentez pas, et vos documents et vos réglages restent sur vos appareils.
- [Español](https://marsdawn.southern-light.dev/es/privacy/index.md): MarsDawn no recopila datos por omisión. Las estadísticas de uso opcionales permanecen desactivadas hasta que des tu consentimiento, y tus documentos y tus ajustes se quedan en tus dispositivos.
- [한국어](https://marsdawn.southern-light.dev/ko/privacy/index.md): MarsDawn은 기본적으로 데이터를 수집하지 않습니다. 선택적 사용 통계는 동의하기 전까지 꺼져 있으며, 문서와 설정은 사용자의 기기에 남습니다.
