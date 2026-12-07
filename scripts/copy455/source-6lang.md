## zh-Hans

<details><summary>zh-Hans 整頁稿</summary>

| 字段 | 文字 |
|---|---|
| title | 用 AI 代理接手旧项目：先写导览，再动代码 |
| description | 让代理改旧项目之前，先叫它写一份 Markdown 导览和 Mermaid 流程图。附可直接复制的提示词、范例导览，以及怎么抓出猜的和写错的地方。 |
| H1 | 接手旧项目？先叫代理写导览，别急着改 |

接手旧项目，不管是别人留下的，还是自己很久没碰的，第一件事不是叫代理修东西。先叫它写一份导览：入口点、主要模块、一条数据怎么走、哪里危险、哪里它不确定，写成一个 Markdown 文件，附一张 Mermaid 流程图。然后你拿这份导览去对源代码。

### 发提示词之前

- 项目里有 `CLAUDE.md` 或 `AGENTS.md` 的话，先打开看。Claude Code 每次开工都会读 `CLAUDE.md`，Codex 动手前会读 `AGENTS.md`；旧的指示可能让代理做出你没料到的事。
- 项目用了 git 的话，先运行 `git status`，记下哪些本来就改过。

### 1. 先要导览，不要修改

```
我要接手这个项目。不要修改、移动或删除任何文件，不要安装任何东西。要运行应用、测试或脚本之前，先问我。你只能写一个文件：TOUR.md。

读完代码后写 TOUR.md，分这几节：

1. 这是做什么的：最多三行。
2. 入口点：程序从哪些地方开始运行（服务器、命令行命令、cron、queue worker），每个附位置和函数名。
3. 主要模块：一个模块一行：路径、用途、谁调用它。
4. 一条路径走到底：挑最重要的入口点，从输入一步一步追到数据存下来。每一步附位置和函数名。
5. 这条路径的 Mermaid 流程图：一步一个节点，编号和上面一样。所有标签都用英文双引号（"）括起来。推测的连线画虚线。
6. 危险的地方：会删数据、做 migration、对外发送、付款的代码；共享的全局状态；重要但没有测试的部分。
7. 不确定：所有猜的地方、追不下去的调用、没读的部分。

位置一律写成 `路径:行号`，用反引号括起来。没打开过的行号不要引用。每个说法都要标：打开代码看过的写（读过），从名称、注释或文档猜的写（推测），查不出来的写（不知道）。注释或 README 和代码对不上时，直接写出来。不要把密钥、密码或个人信息抄进文件。
```

项目很大的话，一次只要一个文件夹或一条路径。导览短一点，你才查得完。

### 拿到的东西大概长这样

虚构的商店后端：

````markdown
# 导览：shop-backend

## 这是做什么的

接收网店订单、刷卡扣款、发收据。

## 入口点

- `server.js:12` `start()`：启动 HTTP 服务器。（读过）
- `jobs/receipts.js:8` `run()`：给还没收到收据的订单发收据。（读过）

## 主要模块

| 路径 | 用途 | 谁调用它 |
|---|---|---|
| `routes/orders.js` | 检查请求，再调用结账 | `server.js`（读过） |
| `services/checkout.js` | 算金额、扣款、保存订单 | `routes/orders.js`（读过） |
| `db/orders.js` | 读写订单表 | 结账、收据任务（读过） |

## 一条路径：下订单

1. `routes/orders.js:21` `createOrder()` 检查请求内容。（读过）
2. `services/checkout.js:14` `priceCart()` 合计金额。（读过）
3. `services/checkout.js:40` `charge()` 调用支付服务。刷卡被拒就返回 402。（读过）
4. `db/orders.js:9` `insertOrder()` 保存订单。（读过）
5. `jobs/receipts.js:8` `run()` 之后捡到这笔订单，发出收据。（推测：两边都用 `receipt_sent` 字段，没找到直接调用）

## 流程图

```mermaid
flowchart TD
    S1["1. createOrder()<br/>routes/orders.js:21"] --> S2["2. priceCart()<br/>services/checkout.js:14"]
    S2 --> S3["3. charge()<br/>services/checkout.js:40"]
    S3 -->|"扣款成功"| S4["4. insertOrder()<br/>db/orders.js:9"]
    S3 -->|"刷卡被拒"| E["返回 402"]
    S4 -.->|"推测"| S5["5. run()<br/>jobs/receipts.js:8"]
```

## 危险的地方

- `services/checkout.js:40`：先扣款才保存订单。保存失败的话，客户付了钱却没有订单。（读过）
- `jobs/receipts.js:8`：会给真实客户发邮件。（读过）
- 没找到 `services/checkout.js` 的测试。（读过）

## 不确定

- 谁在运行 `jobs/receipts.js`、多久一次。项目里没有 crontab。（不知道）
- `admin/` 没有读。（不知道）
````

【图：范例导览在 MarsDawn 打开的画面。alt：Mac 上的 MarsDawn 打开 TOUR.md，左边是 Markdown 源代码，右边是画好的下单流程图。】

能画 Mermaid 的工具都能看这份导览。在 Mac 上，MarsDawn 可以把源代码和画好的流程图并排显示（⌘2）；图画不出来时，预览会显示 [Mermaid 的错误信息](/zh-hans/mermaid-preview-mac/)。

图画不出来的一种原因，是标签里有括号却没加引号：`A[createOrder()]` 会失败，`A["createOrder()"]` 才行。想自己起一张流程图，可以从[流程图模板](/zh-hans/templates/flowchart/)开始。

### 2. 拿去对源代码

1. 用了 git 的话：再运行一次 `git status`。和刚才比，只该多一个 `TOUR.md`。
2. 先读“不确定”那一节。那是地图上空白的地方。
3. 把导览引用的每一行打印出来（在项目根目录的 Unix shell 里运行）：

   ```sh
   grep -oE '`[^` ]+:[0-9]+`' TOUR.md | tr -d '`' | sort -u | while IFS=: read -r f n; do printf '%s:%s  %s\n' "$f" "$n" "$(sed -n "${n}p" "$f")"; done
   ```

   文件不存在、那一行是空的，或内容和导览说的对不上，那一节就当作没查过，叫代理重做。
4. 在源代码里照顺序走那一条路径。每一步真的会走到下一步吗？有没有漏掉分支或错误返回？还有谁在调用同一个函数，用搜索找：`grep -rn "priceCart" .`
5. 看流程图。每一条实线箭头，你都要指得出是哪一行让它走到下一步。指不出来的，当作猜的。
6. 这条走通了，再换下一个入口点。发现错的地方叫代理改 `TOUR.md`，留下来的才是改对的版本。

### 3. 抓出猜的和写错的

（读过）是代理自己标的，不是证明，一样要抽查。看到这些要特别小心：

- 引用的那一行里，没有它说的函数。
- “应该”“可能”“通常”“看起来”这类字眼。
- 说明只是把名字再讲一遍：“`UserManager` 负责管理用户”。
- 讲得很顺，但没有附行号。
- 通过事件名、字符串、反射或配置文件转接的调用。直接问：“是哪一行调用的？”

### 要改之前

导览对得上了，要改代码之前，先叫代理交一份计划，[花五分钟审完](/zh-hans/reviewing-agent-plans/)再放行。

### 接下来

- 代理交回来的文档怎么读：[读懂代理交回来的 Markdown](/zh-hans/reading-agent-output/)。
- 在 Mac 上用 Claude Code：[让代理写完，直接打开给你看](/zh-hans/claude-code-markdown-viewer/)。

</details>

## ja

<details><summary>ja 整頁稿</summary>

| 項目 | テキスト |
|---|---|
| title | AI エージェントでレガシーコードを理解する：まず地図を作る |
| description | AI エージェントに古いコードを触らせる前に、Mermaid フローチャートつきの案内書を Markdown で書かせる。コピーできるプロンプト、サンプル、確かめ方も。 |
| H1 | 古いコードを引き継いだら、変更の前にまず地図を。 |

他人が残したものでも、何年も前に自分で書いたものでも、古いプロジェクトを引き継いだとき、最初にエージェントに頼むのは修正ではない。まず案内書を書かせる。エントリポイント、主なモジュール、データが通る経路を 1 本、危険な箇所、エージェントが確信を持てない点を、Mermaid フローチャートを添えた Markdown ファイル 1 つにまとめてもらう。それから、その案内書をコードと突き合わせる。

### 最初のプロンプトの前に

- プロジェクトに `CLAUDE.md` や `AGENTS.md` があれば、先に開いて読む。Claude Code はセッションを始めるたびに `CLAUDE.md` を読み、Codex は作業を始める前に `AGENTS.md` を読む。古い指示がエージェントを思わぬ方向へ連れていくことがある。
- プロジェクトを git で管理しているなら、`git status` を実行し、すでに変更されているものを控えておく。

### 1. 頼むのは変更ではなく、案内書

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

### こんなものが返ってくる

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

【図：サンプルの案内書を MarsDawn で開いた画面。alt：Mac の MarsDawn で TOUR.md を開いた画面。左に Markdown のソース、右に描画された注文のフローチャート。】

Mermaid を描画できるビューアなら、どれでも読める。Mac の MarsDawn なら、ソースと描画されたフローチャートを左右に並べて表示でき（⌘2）、図が描画できないときは、プレビューに [Mermaid のエラーメッセージ](/ja/mermaid-preview-mac/)が表示される。

図が描画できない原因のひとつは、引用符で囲んでいないラベル内の丸かっこだ。`A[createOrder()]` は失敗し、`A["createOrder()"]` なら通る。自分でフローチャートを書き始めるなら、[フローチャートテンプレート](/ja/templates/flowchart/)が使える。

### 2. コードと突き合わせる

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

### 3. 推測と誤りを見抜く

（コード確認）はエージェントが自分で付けた印で、証拠ではない。そこも抜き取りで確かめる。次のようなものには特に注意する：

- 引用された行に、挙げられた関数がない。
- 「おそらく」「たぶん」「一般的には」「はずだ」といった言葉。
- 名前を言い換えただけの説明：「`UserManager` はユーザーを管理する」。
- 筋は通っているのに、行番号がない説明。
- イベント名、文字列、リフレクション、設定を経由する呼び出し。こう聞く：「この呼び出しをしているのはどの行ですか？」

### 何かを変える前に

案内書がコードと合ったら、編集の前に計画を出してもらい、実行させる前に[計画をレビューする](/ja/reviewing-agent-plans/)。

### 次に

- エージェントが書いたものの読み方：[エージェントが返してくるものを読む](/ja/reading-agent-output/)。
- Mac で Claude Code を使うなら：[エージェントが書いたものを、変わった行で開く](/ja/claude-code-markdown-viewer/)。

</details>

## ko

<details><summary>ko 整頁稿</summary>

| 항목 | 문구 |
|---|---|
| title | AI 에이전트로 레거시 코드 파악하기: 지도부터 만들기 |
| description | 에이전트가 오래된 코드를 건드리기 전에, Mermaid 순서도를 담은 Markdown 안내서부터 쓰게 하세요. 복사해 쓰는 프롬프트, 예시, 확인하는 방법을 담았습니다. |
| H1 | 오래된 코드를 넘겨받았나요? 고치기 전에 지도부터. |

남이 남긴 것이든 몇 년 전에 직접 만든 것이든, 오래된 프로젝트를 넘겨받았다면 에이전트에게 고쳐 달라는 말부터 하지 마세요. 먼저 안내서를 써 달라고 하세요. 진입점, 주요 모듈, 데이터가 지나가는 경로 하나, 위험한 곳, 에이전트가 확신하지 못하는 부분을 Mermaid 순서도와 함께 Markdown 파일 하나에 담게 합니다. 그런 다음 그 안내서를 코드와 대조하세요.

### 첫 프롬프트를 보내기 전에

- 프로젝트에 `CLAUDE.md`나 `AGENTS.md`가 있으면 먼저 열어 보세요. Claude Code는 세션을 시작할 때마다 `CLAUDE.md`를 읽고, Codex는 작업을 시작하기 전에 `AGENTS.md`를 읽습니다. 오래된 지시 때문에 에이전트가 예상 밖의 일을 할 수 있습니다.
- git을 쓰는 프로젝트라면 `git status`를 실행해, 이미 바뀌어 있는 것을 적어 두세요.

### 1. 수정이 아니라 안내서를 요청하기

```
이 프로젝트를 넘겨받았습니다. 어떤 파일도 수정, 이동, 삭제하지 말고, 아무것도 설치하지 마세요. 앱, 테스트, 스크립트는 실행하기 전에 먼저 저에게 물어보세요. 작성해도 되는 파일은 TOUR.md 하나뿐입니다.

코드를 읽고 다음 절로 구성된 TOUR.md를 써 주세요.

1. 무엇을 하는 프로젝트인지: 세 줄 이내.
2. 진입점: 실행이 시작되는 모든 곳(서버, CLI 명령, cron 작업, queue worker). 각각 위치와 함수 이름을 적습니다.
3. 주요 모듈: 모듈마다 한 행씩. 경로, 용도, 호출하는 곳.
4. 경로 하나를 끝까지: 가장 중요한 진입점을 골라 입력부터 결과 저장까지 단계별로 따라갑니다. 단계마다 위치와 함수를 적습니다.
5. 그 경로의 Mermaid 순서도: 단계마다 노드 하나, 번호는 위 목록과 맞춥니다. 모든 레이블은 큰따옴표(")로 감쌉니다. 추정한 연결은 점선 화살표로 그립니다.
6. 위험한 곳: 삭제, 마이그레이션, 전송, 결제를 하는 코드. 공유하는 전역 상태. 중요한데 테스트가 없는 부분.
7. 확실하지 않은 것: 모든 추측, 끝까지 따라가지 못한 호출, 읽지 않은 부분.

모든 위치는 `경로:줄번호` 형식으로 백틱 안에 적어 주세요. 열어 보지 않은 줄은 인용하지 마세요. 설명마다 표시를 붙여 주세요. 코드를 열어 확인했으면 (코드 확인), 이름이나 주석, 문서를 보고 짐작했으면 (추정), 알 수 없으면 (알 수 없음)입니다. 주석이나 README가 코드와 다르면 그렇다고 적어 주세요. 키, 비밀번호, 개인정보는 파일에 옮겨 적지 마세요.
```

프로젝트가 크다면 한 번에 폴더 하나나 경로 하나만 요청하세요. 안내서가 짧아야 끝까지 확인할 수 있습니다.

### 이런 결과를 받게 됩니다

가상의 쇼핑몰 백엔드입니다.

````markdown
# 안내서: shop-backend

## 무엇을 하는 프로젝트인지

웹 쇼핑몰의 주문을 받아 카드를 결제하고 영수증을 이메일로 보냅니다.

## 진입점

- `server.js:12` `start()`: HTTP 서버를 시작합니다. (코드 확인)
- `jobs/receipts.js:8` `run()`: 아직 영수증을 받지 못한 주문에 영수증을 이메일로 보냅니다. (코드 확인)

## 주요 모듈

| 경로 | 용도 | 호출하는 곳 |
|---|---|---|
| `routes/orders.js` | 요청을 검사한 뒤 결제 처리를 호출 | `server.js` (코드 확인) |
| `services/checkout.js` | 금액 계산, 카드 결제, 주문 저장 | `routes/orders.js` (코드 확인) |
| `db/orders.js` | 주문 테이블 읽기와 쓰기 | 결제 처리, 영수증 작업 (코드 확인) |

## 경로 하나: 주문하기

1. `routes/orders.js:21` `createOrder()`가 요청 본문을 검사합니다. (코드 확인)
2. `services/checkout.js:14` `priceCart()`가 합계를 계산합니다. (코드 확인)
3. `services/checkout.js:40` `charge()`가 결제 서비스를 호출합니다. 카드가 거절되면 402를 반환합니다. (코드 확인)
4. `db/orders.js:9` `insertOrder()`가 주문을 저장합니다. (코드 확인)
5. `jobs/receipts.js:8` `run()`이 나중에 그 주문을 가져가 영수증을 보냅니다. (추정: 둘 다 `receipt_sent` 열을 쓰지만, 직접 호출하는 곳은 찾지 못했습니다)

## 순서도

```mermaid
flowchart TD
    S1["1. createOrder()<br/>routes/orders.js:21"] --> S2["2. priceCart()<br/>services/checkout.js:14"]
    S2 --> S3["3. charge()<br/>services/checkout.js:40"]
    S3 -->|"결제 성공"| S4["4. insertOrder()<br/>db/orders.js:9"]
    S3 -->|"카드 거절"| E["402 반환"]
    S4 -.->|"추정"| S5["5. run()<br/>jobs/receipts.js:8"]
```

## 위험한 곳

- `services/checkout.js:40`: 주문을 저장하기 전에 카드를 결제합니다. 저장에 실패하면 고객은 돈을 냈는데 주문이 없게 됩니다. (코드 확인)
- `jobs/receipts.js:8`: 실제 고객에게 이메일을 보냅니다. (코드 확인)
- `services/checkout.js`의 테스트는 찾지 못했습니다. (코드 확인)

## 확실하지 않은 것

- 무엇이 `jobs/receipts.js`를 얼마나 자주 실행하는지 모릅니다. 저장소에 crontab이 없습니다. (알 수 없음)
- `admin/`은 읽지 않았습니다. (알 수 없음)
````

【그림: 예시 안내서를 MarsDawn에서 연 화면. alt: Mac의 MarsDawn에서 TOUR.md를 연 화면. 왼쪽에는 Markdown 소스, 오른쪽에는 그려진 주문 순서도.】

Mermaid를 그리는 뷰어라면 무엇이든 괜찮습니다. Mac에서 MarsDawn은 소스와 그려진 순서도를 나란히 보여 줄 수 있고(⌘2), 다이어그램이 그려지지 않으면 미리보기에 [Mermaid의 오류 메시지](/ko/mermaid-preview-mac/)가 표시됩니다.

순서도가 그려지지 않는 원인 중 하나는 따옴표 없는 레이블 안의 괄호입니다. `A[createOrder()]`는 실패하고 `A["createOrder()"]`는 됩니다. 직접 순서도를 만들어 보려면 [순서도 템플릿](/ko/templates/flowchart/)에서 시작하세요.

### 2. 코드와 대조하기

1. git을 쓴다면: `git status`를 다시 실행하세요. 새로 생긴 것은 `TOUR.md` 하나여야 합니다.
2. “확실하지 않은 것”부터 읽으세요. 지도에서 비어 있는 곳입니다.
3. 안내서가 인용한 줄을 모두 출력하세요(프로젝트 루트에서, Unix 셸로 실행).

   ```sh
   grep -oE '`[^` ]+:[0-9]+`' TOUR.md | tr -d '`' | sort -u | while IFS=: read -r f n; do printf '%s:%s  %s\n' "$f" "$n" "$(sed -n "${n}p" "$f")"; done
   ```

   파일이 없거나, 빈 줄이거나, 줄 내용이 설명과 다르면 그 절은 확인되지 않은 것입니다. 에이전트에게 다시 쓰게 하세요.
4. 소스에서 그 경로 하나를 순서대로 따라가세요. 각 단계가 정말 다음 단계로 이어지나요? 빠진 분기나 오류 반환은 없나요? 다른 호출부는 검색으로 찾으세요: `grep -rn "priceCart" .`
5. 순서도를 보세요. 실선 화살표마다, 다음 단계를 실제로 일어나게 하는 줄을 짚을 수 있어야 합니다. 짚을 수 없으면 추측으로 간주하세요.
6. 이 경로가 확인되면 다음 진입점으로 넘어가세요. 틀린 곳을 찾으면 에이전트에게 `TOUR.md`를 고치게 해서, 남는 파일이 바로잡은 버전이 되도록 하세요.

### 3. 추측 찾아내기

“(코드 확인)”은 에이전트가 스스로 붙인 표시일 뿐 증거가 아니니, 그것도 몇 개 골라 확인하세요. 다음이 보이면 더 꼼꼼히 보세요.

- 인용한 줄에, 말한 함수가 없습니다.
- “아마”, “일 것이다”, “보통”, “보인다” 같은 표현이 있습니다.
- 설명이 이름을 되풀이할 뿐입니다: “`UserManager`는 사용자를 관리합니다.”
- 말은 매끄러운데 줄 번호가 없습니다.
- 이벤트 이름, 문자열, 리플렉션, 설정 파일을 거치는 호출입니다. 이렇게 물으세요: “이 호출은 어느 줄에서 하나요?”

### 무엇이든 바꾸기 전에

안내서가 코드와 맞으면, 수정하기 전에 먼저 계획을 받고, 실행되기 전에 [계획을 검토하세요](/ko/reviewing-agent-plans/).

### 다음

- 에이전트가 써 온 글 읽는 법: [에이전트가 돌려준 결과 읽기](/ko/reading-agent-output/).
- Mac에서 Claude Code를 쓴다면: [에이전트가 쓴 것을, 바뀐 줄에서 엽니다](/ko/claude-code-markdown-viewer/).

</details>

## de

<details><summary>de 整頁稿</summary>

| Feld | Text |
|---|---|
| title | Legacy-Code mit einem KI-Agenten verstehen: erst die Karte |
| description | Bevor dein KI-Agent alten Code anfasst, lass ihn eine Tour in Markdown mit Mermaid-Flussdiagramm schreiben. Prompt zum Kopieren, Beispiel und Prüfweg. |
| H1 | Alten Code geerbt? Erst die Karte, dann die Änderungen. |

Du übernimmst ein altes Projekt, von jemand anderem oder von dir selbst vor Jahren? Bitte deinen Agenten nicht als Erstes, etwas zu reparieren. Bitte ihn zuerst um eine Tour durch den Code: Einstiegspunkte, wichtigste Module, einen Weg durch die Daten, Gefahrenstellen und alles, wobei er unsicher ist, in einer Markdown-Datei mit einem Mermaid-Flussdiagramm. Dann prüfe diese Tour am Code.

### Vor dem ersten Prompt

- Hat das Projekt eine `CLAUDE.md` oder `AGENTS.md`, öffne sie zuerst. Claude Code liest `CLAUDE.md` zu Beginn jeder Sitzung, und Codex liest `AGENTS.md`, bevor es mit der Arbeit anfängt. Eine alte Anweisung kann deinen Agenten also in eine Richtung schicken, mit der du nicht gerechnet hast.
- Liegt das Projekt in git, führe `git status` aus und notiere, was schon geändert ist.

### 1. Um eine Tour bitten, nicht um Änderungen

```
Ich übernehme dieses Projekt. Bearbeite, verschiebe oder lösche keine Datei und installiere nichts. Starte weder die App noch Tests oder Skripte, ohne mich vorher zu fragen. Die einzige Datei, die du schreibst, ist TOUR.md.

Lies den Code und schreibe TOUR.md mit diesen Abschnitten:

1. Was es macht: höchstens drei Zeilen.
2. Einstiegspunkte: jede Stelle, an der die Ausführung beginnt (Server, CLI-Befehle, Cronjobs, Queue-Worker), jeweils mit Fundstelle und Funktionsname.
3. Wichtigste Module: je eine Zeile: Pfad, wofür es da ist, wer es aufruft.
4. Ein Weg von Anfang bis Ende: Nimm den wichtigsten Einstiegspunkt und folge ihm Schritt für Schritt, von der Eingabe bis zum gespeicherten Ergebnis. Jeder Schritt nennt Fundstelle und Funktion.
5. Ein Mermaid-Flussdiagramm dieses Weges: ein Knoten pro Schritt, nummeriert wie in der Liste oben. Setze jede Beschriftung in gerade doppelte Anführungszeichen ("). Zeichne vermutete Verbindungen als gestrichelte Pfeile.
6. Gefahrenstellen: Code, der löscht, migriert, versendet oder bezahlt; gemeinsamer globaler Zustand; alles Wichtige ohne Tests.
7. Unsicher: jede Vermutung, jeder Aufruf, dem du nicht folgen konntest, und jeder Teil, den du nicht gelesen hast.

Schreibe jede Fundstelle als `Pfad:Zeile` in Backticks. Zitiere keine Zeile, die du nicht geöffnet hast. Markiere jede Aussage mit (gelesen), wenn du den Code geöffnet hast, mit (vermutet), wenn sie aus Namen, Kommentaren oder Dokumentation stammt, oder mit (unbekannt). Wo Kommentare oder die README dem Code widersprechen, sag es. Kopiere keine Schlüssel, Passwörter oder personenbezogenen Daten in die Datei.
```

Bei einem großen Projekt bitte immer nur um einen Ordner oder einen Weg. Eine kürzere Tour kannst du auch zu Ende prüfen.

### Was du zurückbekommen solltest

Ein erfundenes Shop-Backend:

````markdown
# Tour: shop-backend

## Was es macht

Nimmt Bestellungen aus dem Webshop an, belastet die Karte und mailt einen Beleg.

## Einstiegspunkte

- `server.js:12` `start()`: startet den HTTP-Server. (gelesen)
- `jobs/receipts.js:8` `run()`: mailt Belege für Bestellungen, die noch keinen haben. (gelesen)

## Wichtigste Module

| Pfad | Wofür es da ist | Aufgerufen von |
|---|---|---|
| `routes/orders.js` | Prüft die Anfrage und ruft dann den Checkout auf | `server.js` (gelesen) |
| `services/checkout.js` | Berechnet den Warenkorb, belastet die Karte, speichert die Bestellung | `routes/orders.js` (gelesen) |
| `db/orders.js` | Liest und schreibt die Bestelltabelle | Checkout, Beleg-Job (gelesen) |

## Ein Weg: eine Bestellung aufgeben

1. `routes/orders.js:21` `createOrder()` prüft den Inhalt der Anfrage. (gelesen)
2. `services/checkout.js:14` `priceCart()` rechnet die Summe aus. (gelesen)
3. `services/checkout.js:40` `charge()` ruft den Zahlungsanbieter auf. Eine abgelehnte Karte ergibt 402. (gelesen)
4. `db/orders.js:9` `insertOrder()` speichert die Bestellung. (gelesen)
5. `jobs/receipts.js:8` `run()` greift sie später auf und mailt den Beleg. (vermutet: Beide nutzen die Spalte `receipt_sent`, einen direkten Aufruf habe ich nicht gefunden)

## Flussdiagramm

```mermaid
flowchart TD
    S1["1. createOrder()<br/>routes/orders.js:21"] --> S2["2. priceCart()<br/>services/checkout.js:14"]
    S2 --> S3["3. charge()<br/>services/checkout.js:40"]
    S3 -->|"bezahlt"| S4["4. insertOrder()<br/>db/orders.js:9"]
    S3 -->|"abgelehnt"| E["402 zurückgeben"]
    S4 -.->|"vermutet"| S5["5. run()<br/>jobs/receipts.js:8"]
```

## Gefahrenstellen

- `services/checkout.js:40`: belastet die Karte, bevor die Bestellung gespeichert ist. Schlägt das Speichern fehl, ist das Geld abgebucht, aber es gibt keine Bestellung. (gelesen)
- `jobs/receipts.js:8`: schickt E-Mails an echte Kunden. (gelesen)
- Für `services/checkout.js` habe ich keine Tests gefunden. (gelesen)

## Unsicher

- Was `jobs/receipts.js` ausführt, und wie oft. Im Repository gibt es keine Crontab. (unbekannt)
- `admin/` habe ich nicht gelesen. (unbekannt)
````

[Abbildung: die Beispiel-Tour in MarsDawn geöffnet. alt: MarsDawn auf einem Mac mit geöffneter TOUR.md: links der Markdown-Quelltext, rechts das gezeichnete Flussdiagramm der Bestellung.]

Jeder Viewer, der Mermaid zeichnet, reicht aus. Auf dem Mac kann MarsDawn den Quelltext und das gezeichnete Flussdiagramm nebeneinander zeigen (⌘2), und wenn sich ein Diagramm nicht zeichnen lässt, zeigt die Vorschau [die Fehlermeldung von Mermaid](/de/mermaid-preview-mac/).

Ein möglicher Grund, warum ein Diagramm nicht gezeichnet wird, sind Klammern in einer Beschriftung ohne Anführungszeichen: `A[createOrder()]` schlägt fehl, `A["createOrder()"]` funktioniert. Für ein eigenes Flussdiagramm fang mit der [Flussdiagramm-Vorlage](/de/templates/flowchart/) an.

### 2. Am Code prüfen

1. Mit git: Führe `git status` noch einmal aus. Neu sein sollte nur `TOUR.md`.
2. Lies zuerst „Unsicher“. Dort ist die Karte noch leer.
3. Gib jede Zeile aus, die die Tour zitiert (vom Projektstamm aus, in einer Unix-Shell):

   ```sh
   grep -oE '`[^` ]+:[0-9]+`' TOUR.md | tr -d '`' | sort -u | while IFS=: read -r f n; do printf '%s:%s  %s\n' "$f" "$n" "$(sed -n "${n}p" "$f")"; done
   ```

   Eine fehlende Datei, eine leere Zeile oder eine Zeile, die nicht zur Aussage passt, bedeutet: Der Abschnitt ist ungeprüft. Lass ihn vom Agenten neu schreiben.
4. Geh den einen Weg im Quelltext der Reihe nach durch. Führt jeder Schritt wirklich zum nächsten? Fehlen Verzweigungen oder Fehlerrückgaben? Such nach weiteren Aufrufern: `grep -rn "priceCart" .`
5. Sieh dir das Flussdiagramm an. Bei jedem durchgezogenen Pfeil solltest du auf die Zeile zeigen können, die den nächsten Schritt auslöst. Geht das nicht, behandle ihn als Vermutung.
6. Hält dieser Weg der Prüfung stand, nimm den nächsten Einstiegspunkt. Findest du einen Fehler, lass den Agenten `TOUR.md` korrigieren, damit du am Ende die berichtigte Fassung behältst.

### 3. Vermutungen erkennen

„(gelesen)“ ist die Markierung des Agenten selbst, kein Beweis. Prüf also auch davon Stichproben. Schau genauer hin, wenn du Folgendes siehst:

- Eine zitierte Zeile, in der die genannte Funktion gar nicht vorkommt.
- Wörter wie „wahrscheinlich“, „vermutlich“, „typischerweise“ oder „sollte“.
- Eine Beschreibung, die nur den Namen wiederholt: „`UserManager` verwaltet Benutzer.“
- Eine runde Erklärung ohne Zeilennummer.
- Aufrufe, die über Ereignisnamen, Strings, Reflection oder Konfiguration laufen. Frag: „Welche Zeile macht diesen Aufruf?“

### Bevor du etwas änderst

Wenn die Tour zum Code passt, lass dir vor jeder Änderung einen Plan geben und [prüfe den Plan](/de/reviewing-agent-plans/), bevor er läuft.

### Weiter

- Wie du liest, was dein Agent schreibt: [Lesen, was dein Agent zurückgibt](/de/reading-agent-output/).
- Claude Code auf dem Mac: [Lass den Agenten öffnen, was er geschrieben hat](/de/claude-code-markdown-viewer/).

</details>

## fr

<details><summary>fr 整頁稿</summary>

| Champ | Texte |
|---|---|
| title | Comprendre un code hérité avec un agent IA : la carte d’abord |
| description | Avant que votre agent IA ne touche à l’ancien code, faites-lui écrire une visite guidée en Markdown avec un organigramme Mermaid. Prompt, exemple, vérification. |
| H1 | Vous héritez d’un vieux code ? La carte avant les changements. |

Vous reprenez un ancien projet, celui de quelqu’un d’autre ou le vôtre d’il y a des années ? Ne commencez pas par demander à votre agent de réparer quoi que ce soit. Demandez-lui d’abord une visite guidée : les points d’entrée, les principaux modules, un chemin à travers les données, les zones dangereuses et ce dont il n’est pas sûr, dans un seul fichier Markdown avec un organigramme Mermaid. Puis vérifiez cette visite dans le code.

### Avant le premier prompt

- Si le projet a un `CLAUDE.md` ou un `AGENTS.md`, ouvrez-le d’abord. Claude Code lit `CLAUDE.md` au début de chaque session et Codex lit `AGENTS.md` avant de commencer à travailler : une vieille consigne peut envoyer votre agent là où vous ne l’attendiez pas.
- Si le projet est sous git, lancez `git status` et notez ce qui est déjà modifié.

### 1. Demander une visite guidée, pas une modification

```
Je reprends ce projet. Ne modifie, ne déplace et ne supprime aucun fichier, et n’installe rien. Ne lance ni l’application, ni les tests, ni des scripts sans me le demander d’abord. Le seul fichier que tu écris est TOUR.md.

Lis le code et écris TOUR.md avec ces sections :

1. Ce que ça fait : trois lignes au maximum.
2. Points d’entrée : tous les endroits où l’exécution commence (serveurs, commandes CLI, tâches cron, workers de file d’attente), chacun avec son emplacement et le nom de la fonction.
3. Modules principaux : une ligne chacun : chemin, à quoi il sert, qui l’appelle.
4. Un chemin de bout en bout : choisis le point d’entrée le plus important et suis-le pas à pas, de la donnée reçue au résultat enregistré. Chaque étape donne son emplacement et sa fonction.
5. Un organigramme Mermaid de ce chemin : un nœud par étape, numéroté comme dans la liste ci-dessus. Mets chaque libellé entre guillemets droits ("). Trace les liens déduits en flèches pointillées.
6. Zones dangereuses : le code qui supprime, migre, envoie ou paie ; l’état global partagé ; tout ce qui est important et sans tests.
7. Incertitudes : chaque supposition, chaque appel que tu n’as pas pu suivre et chaque partie que tu n’as pas lue.

Écris chaque emplacement sous la forme `chemin:ligne`, entre backticks. Ne cite pas une ligne que tu n’as pas ouverte. Marque chaque affirmation (lu) si tu as ouvert le code, (déduit) si elle vient des noms, des commentaires ou de la documentation, ou (inconnu). Quand les commentaires ou le README contredisent le code, dis-le. Ne recopie ni clés, ni mots de passe, ni données personnelles dans le fichier.
```

Sur un gros projet, demandez un dossier ou un chemin à la fois. Une visite plus courte, c’est une visite que vous pouvez vérifier jusqu’au bout.

### Ce que vous devriez obtenir

Un backend de boutique inventé :

````markdown
# Visite guidée : shop-backend

## Ce que ça fait

Reçoit les commandes de la boutique en ligne, débite la carte et envoie un reçu par e-mail.

## Points d’entrée

- `server.js:12` `start()` : démarre le serveur HTTP. (lu)
- `jobs/receipts.js:8` `run()` : envoie par e-mail les reçus des commandes qui n’en ont pas encore. (lu)

## Modules principaux

| Chemin | À quoi il sert | Appelé par |
|---|---|---|
| `routes/orders.js` | Vérifie la requête, puis appelle le paiement | `server.js` (lu) |
| `services/checkout.js` | Calcule le panier, débite la carte, enregistre la commande | `routes/orders.js` (lu) |
| `db/orders.js` | Lit et écrit la table des commandes | paiement, tâche des reçus (lu) |

## Un chemin : passer une commande

1. `routes/orders.js:21` `createOrder()` vérifie le corps de la requête. (lu)
2. `services/checkout.js:14` `priceCart()` additionne le total. (lu)
3. `services/checkout.js:40` `charge()` appelle le prestataire de paiement. Une carte refusée donne un 402. (lu)
4. `db/orders.js:9` `insertOrder()` enregistre la commande. (lu)
5. `jobs/receipts.js:8` `run()` la récupère plus tard et envoie le reçu. (déduit : les deux utilisent la colonne `receipt_sent`, et je n’ai trouvé aucun appel direct)

## Organigramme

```mermaid
flowchart TD
    S1["1. createOrder()<br/>routes/orders.js:21"] --> S2["2. priceCart()<br/>services/checkout.js:14"]
    S2 --> S3["3. charge()<br/>services/checkout.js:40"]
    S3 -->|"payé"| S4["4. insertOrder()<br/>db/orders.js:9"]
    S3 -->|"refusé"| E["Renvoyer 402"]
    S4 -.->|"déduit"| S5["5. run()<br/>jobs/receipts.js:8"]
```

## Zones dangereuses

- `services/checkout.js:40` : débite la carte avant que la commande soit enregistrée. Si l’enregistrement échoue, le client a payé et il n’y a pas de commande. (lu)
- `jobs/receipts.js:8` : envoie des e-mails à de vrais clients. (lu)
- Je n’ai trouvé aucun test pour `services/checkout.js`. (lu)

## Incertitudes

- Ce qui lance `jobs/receipts.js`, et à quelle fréquence. Il n’y a pas de crontab dans le dépôt. (inconnu)
- Je n’ai pas lu `admin/`. (inconnu)
````

[Figure : la visite guidée d’exemple ouverte dans MarsDawn. alt : MarsDawn sur un Mac avec TOUR.md ouvert : la source Markdown à gauche, l’organigramme de la commande dessiné à droite.]

N’importe quelle visionneuse qui dessine Mermaid fera l’affaire. Sur Mac, MarsDawn peut afficher la source et l’organigramme dessiné côte à côte (⌘2), et quand un diagramme ne se dessine pas, l’aperçu affiche [le message d’erreur de Mermaid](/fr/mermaid-preview-mac/).

L’une des causes qui empêchent un organigramme de se dessiner : des parenthèses dans un libellé sans guillemets. `A[createOrder()]` échoue, `A["createOrder()"]` fonctionne. Pour écrire votre propre organigramme, partez du [modèle d’organigramme](/fr/templates/flowchart/).

### 2. Vérifier dans le code

1. Sous git : relancez `git status`. La seule nouveauté devrait être `TOUR.md`.
2. Lisez d’abord « Incertitudes ». C’est là que la carte est blanche.
3. Affichez chaque ligne que la visite cite (depuis la racine du projet, dans un shell Unix) :

   ```sh
   grep -oE '`[^` ]+:[0-9]+`' TOUR.md | tr -d '`' | sort -u | while IFS=: read -r f n; do printf '%s:%s  %s\n' "$f" "$n" "$(sed -n "${n}p" "$f")"; done
   ```

   Un fichier introuvable, une ligne vide ou une ligne qui ne correspond pas à l’affirmation : la section n’est pas vérifiée. Faites-la refaire par l’agent.
4. Parcourez ce chemin dans le code source, dans l’ordre. Chaque étape mène-t-elle vraiment à la suivante ? Manque-t-il des branches ou des retours d’erreur ? Cherchez les autres appelants : `grep -rn "priceCart" .`
5. Regardez l’organigramme. Pour chaque flèche pleine, vous devez pouvoir montrer la ligne qui déclenche l’étape suivante. Sinon, considérez que c’est une supposition.
6. Une fois ce chemin validé, passez au point d’entrée suivant. Quand vous trouvez une erreur, faites corriger `TOUR.md` par l’agent, pour que la version conservée soit la bonne.

### 3. Repérer les suppositions

« (lu) » est une étiquette posée par l’agent lui-même, pas une preuve : vérifiez-en aussi quelques-unes. Redoublez d’attention devant :

- Une ligne citée qui ne contient pas la fonction annoncée.
- Des mots comme « probablement », « sans doute », « généralement » ou « devrait ».
- Une description qui ne fait que répéter le nom : « `UserManager` gère les utilisateurs. »
- Une explication bien tournée, mais sans numéro de ligne.
- Des appels qui passent par des noms d’événements, des chaînes, la réflexion ou la configuration. Demandez : « Quelle ligne fait cet appel ? »

### Avant de changer quoi que ce soit

Quand la visite correspond au code, demandez un plan avant toute modification, et [relisez le plan](/fr/reviewing-agent-plans/) avant son exécution.

### Pour aller plus loin

- Comment lire ce qu’écrit votre agent : [Lire ce que votre agent vous rend](/fr/reading-agent-output/).
- Claude Code sur Mac : [Laissez l’agent ouvrir ce qu’il a écrit](/fr/claude-code-markdown-viewer/).

</details>

## es

<details><summary>es 整頁稿</summary>

| Campo | Texto |
|---|---|
| title | Entender código heredado con un agente de IA: primero el mapa |
| description | Antes de que tu agente de IA toque código antiguo, pídele un recorrido en Markdown con un diagrama de flujo Mermaid. Prompt, ejemplo y cómo comprobarlo. |
| H1 | ¿Heredaste código antiguo? Primero el mapa, luego los cambios. |

¿Te toca un proyecto antiguo, de otra persona o tuyo de hace años? No empieces pidiéndole a tu agente que arregle cosas. Pídele primero un recorrido: puntos de entrada, módulos principales, un camino a través de los datos, zonas de peligro y lo que no tiene claro, en un solo archivo Markdown con un diagrama de flujo Mermaid. Después, comprueba ese recorrido contra el código.

### Antes del primer prompt

- Si el proyecto tiene un `CLAUDE.md` o un `AGENTS.md`, ábrelo primero. Claude Code lee `CLAUDE.md` al comienzo de cada sesión y Codex lee `AGENTS.md` antes de empezar a trabajar, así que una instrucción vieja puede llevar a tu agente adonde no esperabas.
- Si el proyecto está en git, ejecuta `git status` y anota lo que ya está modificado.

### 1. Pide un recorrido, no un cambio

```
Voy a hacerme cargo de este proyecto. No edites, muevas ni borres ningún archivo, y no instales nada. No ejecutes la aplicación, las pruebas ni scripts sin preguntarme antes. El único archivo que escribes es TOUR.md.

Lee el código y escribe TOUR.md con estas secciones:

1. Qué hace: tres líneas como máximo.
2. Puntos de entrada: todos los lugares donde empieza la ejecución (servidores, comandos de CLI, tareas cron, workers de colas), cada uno con su ubicación y el nombre de la función.
3. Módulos principales: una fila para cada uno: ruta, para qué sirve, quién lo llama.
4. Un camino de principio a fin: elige el punto de entrada más importante y síguelo paso a paso, desde los datos que entran hasta el resultado guardado. Cada paso indica su ubicación y su función.
5. Un diagrama de flujo Mermaid de ese camino: un nodo por paso, numerado como la lista de arriba. Pon cada etiqueta entre comillas dobles rectas ("). Dibuja los enlaces deducidos con flechas discontinuas.
6. Zonas de peligro: código que borra, migra, envía o paga; estado global compartido; todo lo importante que no tiene pruebas.
7. Dudas: cada suposición, cada llamada que no pudiste seguir y cada parte que no leíste.

Escribe cada ubicación como `ruta:línea`, entre acentos graves. No cites una línea que no hayas abierto. Marca cada afirmación con (leído) si abriste el código, (deducido) si sale de nombres, comentarios o documentación, o (desconocido). Cuando los comentarios o el README contradigan el código, dilo. No copies claves, contraseñas ni datos personales en el archivo.
```

En un proyecto grande, pide una carpeta o un camino cada vez. Un recorrido más corto es uno que puedes terminar de comprobar.

### Lo que deberías recibir

El backend de una tienda inventada:

````markdown
# Recorrido: shop-backend

## Qué hace

Recibe los pedidos de la tienda web, cobra en la tarjeta y envía el recibo por correo.

## Puntos de entrada

- `server.js:12` `start()`: arranca el servidor HTTP. (leído)
- `jobs/receipts.js:8` `run()`: envía por correo los recibos de los pedidos que aún no lo tienen. (leído)

## Módulos principales

| Ruta | Para qué sirve | Quién lo llama |
|---|---|---|
| `routes/orders.js` | Revisa la solicitud y llama al cobro | `server.js` (leído) |
| `services/checkout.js` | Calcula el carrito, cobra en la tarjeta, guarda el pedido | `routes/orders.js` (leído) |
| `db/orders.js` | Lee y escribe la tabla de pedidos | cobro, tarea de recibos (leído) |

## Un camino: hacer un pedido

1. `routes/orders.js:21` `createOrder()` revisa el cuerpo de la solicitud. (leído)
2. `services/checkout.js:14` `priceCart()` suma el total. (leído)
3. `services/checkout.js:40` `charge()` llama al proveedor de pagos. Una tarjeta rechazada recibe un 402. (leído)
4. `db/orders.js:9` `insertOrder()` guarda el pedido. (leído)
5. `jobs/receipts.js:8` `run()` lo recoge más tarde y envía el recibo. (deducido: ambos usan la columna `receipt_sent`, y no encontré ninguna llamada directa)

## Diagrama de flujo

```mermaid
flowchart TD
    S1["1. createOrder()<br/>routes/orders.js:21"] --> S2["2. priceCart()<br/>services/checkout.js:14"]
    S2 --> S3["3. charge()<br/>services/checkout.js:40"]
    S3 -->|"cobrado"| S4["4. insertOrder()<br/>db/orders.js:9"]
    S3 -->|"rechazado"| E["Devolver 402"]
    S4 -.->|"deducido"| S5["5. run()<br/>jobs/receipts.js:8"]
```

## Zonas de peligro

- `services/checkout.js:40`: cobra en la tarjeta antes de guardar el pedido. Si falla el guardado, el cliente ya pagó y no hay pedido. (leído)
- `jobs/receipts.js:8`: envía correos a clientes reales. (leído)
- No encontré pruebas de `services/checkout.js`. (leído)

## Dudas

- Qué ejecuta `jobs/receipts.js`, y cada cuánto. No hay crontab en el repositorio. (desconocido)
- No leí `admin/`. (desconocido)
````

[Figura: el recorrido de ejemplo abierto en MarsDawn. alt: MarsDawn en una Mac con TOUR.md abierto: el código Markdown a la izquierda y el diagrama de flujo del pedido dibujado a la derecha.]

Sirve cualquier visor que dibuje Mermaid. En la Mac, MarsDawn puede mostrar el código fuente y el diagrama de flujo dibujado lado a lado (⌘2), y cuando un diagrama no se puede dibujar, la vista previa muestra [el mensaje de error de Mermaid](/es/mermaid-preview-mac/).

Una de las cosas que impiden dibujar un diagrama son los paréntesis en una etiqueta sin comillas: `A[createOrder()]` falla, `A["createOrder()"]` funciona. Para empezar tu propio diagrama de flujo, usa la [plantilla de diagrama de flujo](/es/templates/flowchart/).

### 2. Compruébalo contra el código

1. Con git: ejecuta `git status` otra vez. Lo único nuevo debería ser `TOUR.md`.
2. Lee primero «Dudas». Ahí es donde el mapa está en blanco.
3. Imprime cada línea que cita el recorrido (desde la raíz del proyecto, en una shell de Unix):

   ```sh
   grep -oE '`[^` ]+:[0-9]+`' TOUR.md | tr -d '`' | sort -u | while IFS=: read -r f n; do printf '%s:%s  %s\n' "$f" "$n" "$(sed -n "${n}p" "$f")"; done
   ```

   Un archivo que no existe, una línea en blanco o una línea que no cuadra con la afirmación significan que esa sección está sin comprobar. Haz que el agente la rehaga.
4. Recorre ese camino en el código, en orden. ¿Cada paso lleva de verdad al siguiente? ¿Faltan ramas o retornos de error? Busca quién más llama a la misma función: `grep -rn "priceCart" .`
5. Mira el diagrama de flujo. En cada flecha continua deberías poder señalar la línea que hace que ocurra el paso siguiente. Si no puedes, trátala como una suposición.
6. Cuando este camino se sostenga, pasa al siguiente punto de entrada. Cuando encuentres un error, haz que el agente corrija `TOUR.md`, para que la copia que conserves sea la corregida.

### 3. Detecta las suposiciones

«(leído)» es la etiqueta que pone el propio agente, no una prueba, así que revisa algunas de esas también. Mira con más cuidado cuando veas:

- Una línea citada que no contiene la función que nombra.
- Palabras como «probablemente», «seguramente», «normalmente» o «debería».
- Una descripción que solo repite el nombre: «`UserManager` gestiona usuarios».
- Una explicación muy redonda, pero sin número de línea.
- Llamadas que pasan por nombres de eventos, cadenas, reflexión o configuración. Pregunta: «¿Qué línea hace esta llamada?».

### Antes de cambiar nada

Cuando el recorrido coincida con el código, pide un plan antes de cualquier edición y [revisa el plan](/es/reviewing-agent-plans/) antes de que se ejecute.

### Siguiente

- Cómo leer lo que escribe tu agente: [Leer lo que te devuelve tu agente](/es/reading-agent-output/).
- Claude Code en la Mac: [Deja que el agente abra lo que escribió](/es/claude-code-markdown-viewer/).

</details>

## 回連新頁（6 語）

**`/reviewing-agent-plans/`**：收尾清單（接下来／次に／더 읽어 보기／Weiter／Pour aller plus loin／Para seguir leyendo），接在 `#454` 那行後面。

| 語系 | 文字 |
|---|---|
| zh-Hans | 计划要改的是你还不熟的旧代码：[接手旧项目，先叫代理写导览](/zh-hans/understand-legacy-codebase/)。 |
| ja | 計画が、まだよく知らないコードに手を入れるなら：[まず地図を作る](/ja/understand-legacy-codebase/)。 |
| ko | 계획이 아직 잘 모르는 코드를 건드린다면: [코드 지도부터 만들기](/ko/understand-legacy-codebase/) |
| de | Der Plan fasst Code an, den du noch nicht kennst? [Erst die Codebasis kartieren](/de/understand-legacy-codebase/). |
| fr | Le plan touche du code que vous ne connaissez pas encore ? [Commencez par cartographier la base de code](/fr/understand-legacy-codebase/). |
| es | ¿El plan toca código que aún no conoces? [Primero haz el mapa del código](/es/understand-legacy-codebase/). |

**`/reading-agent-output/`**：收尾清單（接下来／次に／다음／Weiter／Pour aller plus loin／Siguiente），接在 `#454` 那行後面。

| 語系 | 文字 |
|---|---|
| zh-Hans | 要读的是整个旧项目：[先叫代理写导览](/zh-hans/understand-legacy-codebase/)。 |
| ja | 相手がファイル 1 つではなくコードベース全体なら：[まずエージェントに案内書を書かせる](/ja/understand-legacy-codebase/)。 |
| ko | 파일 하나가 아니라 코드베이스 전체를 읽어야 한다면: [에이전트에게 안내서부터 쓰게 하기](/ko/understand-legacy-codebase/). |
| de | Eine ganze Codebasis statt einer Datei vor dir: [Lass den Agenten zuerst eine Tour schreiben](/de/understand-legacy-codebase/). |
| fr | Devant vous, toute une base de code et non un seul fichier : [faites d’abord écrire une visite guidée par l’agent](/fr/understand-legacy-codebase/). |
| es | Si tienes delante todo un proyecto y no un solo archivo: [haz que el agente escriba primero un recorrido](/es/understand-legacy-codebase/). |

**`/claude-code-markdown-viewer/`**：收尾清單（接下来／次に読む／다음으로／Weiter／Pour aller plus loin／Siguiente），接在 `#454` 那行後面；只放連結。

| 語系 | 文字 |
|---|---|
| zh-Hans | [接手旧项目，先写导览](/zh-hans/understand-legacy-codebase/) |
| ja | [古いコードは、まず地図づくりから](/ja/understand-legacy-codebase/) |
| ko | [오래된 코드는 지도부터](/ko/understand-legacy-codebase/) |
| de | [Erst den alten Code kartieren](/de/understand-legacy-codebase/) |
| fr | [D’abord, cartographier l’ancien code](/fr/understand-legacy-codebase/) |
| es | [Primero, el mapa del código antiguo](/es/understand-legacy-codebase/) |

**`/mermaid-preview-mac/`**：收尾清單（接下来／次に／다음／Weiter／Pour aller plus loin／Siguiente）。

| 語系 | 文字 |
|---|---|
| zh-Hans | 用流程图看懂旧代码：[叫代理写一份导览](/zh-hans/understand-legacy-codebase/)。 |
| ja | 古いコードを読む助けになるフローチャート：[エージェントにコードの地図を作らせる](/ja/understand-legacy-codebase/)。 |
| ko | 오래된 코드를 읽는 데 도움이 되는 순서도: [에이전트에게 코드 지도를 그리게 하기](/ko/understand-legacy-codebase/). |
| de | Ein Flussdiagramm, das beim Lesen von altem Code hilft: [Lass deinen Agenten die Codebasis kartieren](/de/understand-legacy-codebase/). |
| fr | Un organigramme qui aide à lire du vieux code : [faites cartographier la base de code par votre agent](/fr/understand-legacy-codebase/). |
| es | Un diagrama de flujo que ayuda a leer código antiguo: [haz que tu agente trace el mapa del código](/es/understand-legacy-codebase/). |

**`/templates/flowchart/`**：「交给代理／エージェントに頼む／에이전트에게 맡기기／Frag deinen Agenten／Demandez à votre agent／Pídeselo a tu agente」節末。

| 語系 | 文字 |
|---|---|
| zh-Hans | 要画的是别人写的旧代码？[先叫代理写一份导览](/zh-hans/understand-legacy-codebase/)。 |
| ja | 描きたいのが、自分で書いていないコードなら：[まずエージェントに案内書を書かせる](/ja/understand-legacy-codebase/)。 |
| ko | 직접 쓰지 않은 코드를 그려야 하나요? [에이전트에게 안내서부터 쓰게 하세요](/ko/understand-legacy-codebase/). |
| de | Du zeichnest Code, den du nicht geschrieben hast? [Lass den Agenten zuerst eine Tour schreiben](/de/understand-legacy-codebase/). |
| fr | Vous dessinez du code que vous n’avez pas écrit ? [Faites d’abord écrire une visite guidée par l’agent](/fr/understand-legacy-codebase/). |
| es | ¿Vas a diagramar código que no escribiste? [Haz que el agente escriba primero un recorrido](/es/understand-legacy-codebase/). |

## llms.txt（另加 sitemap）

各行放到自己語言那一節（`## 简体中文`、`## 日本語`、`## 한국어`、`## Deutsch`、`## Français`、`## Español`）；sitemap 加 6 個網址。

```
- [用 AI 代理接手旧项目](https://marsdawn.southern-light.dev/zh-hans/understand-legacy-codebase/index.md): 让代理改旧代码之前，先叫它写一份 Markdown 导览和 Mermaid 流程图。附提示词、范例和查证方法。
- [AI エージェントでレガシーコードを理解する](https://marsdawn.southern-light.dev/ja/understand-legacy-codebase/index.md): エージェントが古いコードを編集する前に、Mermaid フローチャートつきの Markdown の案内書を書かせる。コピーできるプロンプト、サンプル、確かめ方。
- [AI 에이전트로 레거시 코드 파악하기](https://marsdawn.southern-light.dev/ko/understand-legacy-codebase/index.md): 에이전트가 오래된 코드를 고치기 전에 Mermaid 순서도를 담은 Markdown 안내서를 쓰게 하세요. 복사해 쓰는 프롬프트, 예시, 확인 방법.
- [Legacy-Code mit einem KI-Agenten verstehen](https://marsdawn.southern-light.dev/de/understand-legacy-codebase/index.md): Bevor dein Agent alten Code ändert, lass ihn eine Markdown-Tour mit Mermaid-Flussdiagramm schreiben. Prompt zum Kopieren, Beispiel und Prüfweg.
- [Comprendre un code hérité avec un agent IA](https://marsdawn.southern-light.dev/fr/understand-legacy-codebase/index.md): Avant que votre agent ne modifie l’ancien code, faites-lui écrire une visite guidée en Markdown avec un organigramme Mermaid. Prompt, exemple et vérification.
- [Entender código heredado con un agente de IA](https://marsdawn.southern-light.dev/es/understand-legacy-codebase/index.md): Antes de que tu agente edite código antiguo, pídele un recorrido en Markdown con un diagrama de flujo Mermaid. Prompt para copiar, ejemplo y cómo comprobarlo.
```

