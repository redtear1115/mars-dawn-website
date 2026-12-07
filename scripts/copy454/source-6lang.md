## 結論

- 其餘 6 語（`zh-Hans`、`ja`、`ko`、`de`、`fr`、`es`）的整頁文案、5 個既有頁的回連、`llms.txt` 行都在下面，依定稿 issuecomment-7481470626。可以套用，免 `needs-ray`。
- `zh-Hans` 照 zh-Hant 稿；其他五語以 en 稿為主。用語和現有頁一致，連結文字取各頁現有標題。
- MarsDawn 只在文末一句（Mac）：開工作資料夾到側邊欄、能依修改日期新的在前。沒寫 iOS，沒寫 PDF／JSON 即時刷新。

## 套用時注意

- 稿內 `###` 是頁面上的 H2；不要另加「試試看」或 App Store 段落。
- 兩個 `grep` 指令的關鍵字是「當地語言＋英文」，每語不同，整段照抄。
- 程式碼區塊裡的註解刻意不用 `'`（macOS zsh 整段貼上時，`#` 行不算註解，單引號會讓後面幾行被吃掉）；`fr` 用的是 `’`。
- `fr` 內文的 `:` `?` 前和 « » 內側是 U+00A0，請保留；程式碼區塊裡 `à valider` 是一般空格。
- `ko` 全篇沒用斜體。`ko` 的 `/reviewing-agent-plans/`「더 읽어 보기」其他項目句尾沒有句號，回連那條套用時也拿掉句號。

## 順帶發現（定稿 en，我沒改）

- en 第二個指令的 `decide` 搜不到同頁提示詞要 agent 寫的標題 "Needs your decision"（decision 不含 decide）。建議把 `decide` 換成 `decid|decision`；要改請 Ray／Paula 決定。六語的指令都搜得到各自的標題（`de`、`fr`、`es`、`zh-Hans`、`ko`、`ja` 已用測試檔跑過）。

---

## zh-Hans

<details><summary>zh-Hans 整頁稿</summary>

| 字段 | 文字 |
|---|---|
| title | AI 一天交出一堆 .md，先读哪几份 |
| description | 代理一天丢来一堆 .md，读不完？按顺序来：先看等你回答的，再看会改代码或数据的，然后是说做完的。附 30 秒分流法和交件格式。 |
| H1 | AI 一天交出一堆 .md，先读哪几份？ |

计划、规格、进度报告、研究摘要、交接笔记。到下午已经十份，每一份看起来都很重要。其实不是。分法是问一句：这份不读，会怎样？

**先读等你回答的，再读马上要改代码或数据的，然后是说自己做完的。其他的看结论就好，有些根本不用打开。**

### 按这个顺序读

| 顺序 | 哪一种 | 怎么认 | 读多少 |
|---|---|---|---|
| 1 | 等你回答 | 有问题要你答、要你在选项里挑一个、写着“请确认”或“卡住了” | 读问题、选项，以及选项依据的事实。现在就回。 |
| 2 | 马上要改代码或数据 | 步骤还没执行的计划，例如数据库迁移 | 执行前读完所有步骤，做了就回不去的先看。 |
| 3 | 说自己做完了 | 写着“完成”“测试全过”“已修复”，而且你要合并它，或接着往下做 | 读结论，再挑一个说法自己查。 |
| 4 | 只是让你知道 | 研究、比较、进度更新 | 看结论。用到时再回来读。 |
| 5 | 已经过时，或本来就不是给你看的 | 计划的旧版本、代理的临时笔记、日志 | 不读。 |

一份文件符合两行时，按顺序靠前的那一行算。进度报告最后问一句“要继续吗？”，它就是第 1 类。

排在前面的是一份计划时，怎么审看《[五分钟审完一份代理计划](/zh-hans/reviewing-agent-plans/)》。

### 每份先花 30 秒

细读之前，只看四个地方：

1. **标题和小标题。** 这是哪一种文件？
2. **结论。** 开头和结尾都找不到，就让代理补上再读。
3. **有没有要你回答的问题。** 文件末尾也要看。
4. **会动到什么。** 文件路径、命令，以及任何删除、迁移、部署、发送、付款的操作。

看完给它一个顺序，换下一份。分类的时候先别开始审。

在终端里，三条命令可以把过去 24 小时改过的文件先扫一遍：

```
# 文件清单，新的在前
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec ls -t {} +

# 可能在问你事情的行
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec grep -HniE '请确认|决定|同意|approv|confirm|decid|decision|blocked' {} +

# 可能做了就回不去的行
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec grep -HniE '删除|迁移|部署|发送|付款|发布|delete|drop|migrat|force|deploy|publish' {} +
```

关键词会漏。没搜到，不代表这份没问题。

### 可以不读，但不能没读就放行

- 计划还没看，就让代理先停着。你没回话不等于同意。
- 只看了结论，就是还没查过。转给别人时要讲清楚。

### 让下一批好分一点

把这段贴进代理会读的指示文件（Claude Code 是 `CLAUDE.md`，Codex 是 `AGENTS.md`）：

```
写给我读的 Markdown 文件：
- 开头先写“要你决定的事”：每个问题、选项、你的建议，以及我没回复时你会怎么做。没有的话写“没有要决定的事”。
- 接着写“结论”，最多三行。
- 再写“会改到什么”：文件、数据、命令。做了就回不去的要标出来，等我同意才执行。
- 写清楚你查过什么、没查什么。
- 一件事一份文件。要改就改原来那份，不要另开新文件；确实要换新文件，在旧文件第一行写“已由 <文件名> 取代”。
```

代理不一定每次都照做。少了这几段的，先退回去补，再读。

### 同事丢来一大份 AI 写的文稿

打开之前先问三件事：

1. 你要我决定什么？
2. 哪些部分你自己读过、查过？
3. 我该从哪里开始看？

第一题答不出来，这份就还不到给人审的时候。

在 Mac 上，MarsDawn 可以在边栏打开代理的工作文件夹，文件能按修改日期排序、新的在前：《[把代理的工作文件夹放在手边](/zh-hans/markdown-folder-viewer-mac/)》。

### 接下来

- [五分钟审完一份代理计划](/zh-hans/reviewing-agent-plans/)
- [读懂代理交回来的 Markdown](/zh-hans/reading-agent-output/)
- [为什么 AI 写的东西还是需要人读过](/zh-hans/reviewing-ai-output/)
- [代理技能](/zh-hans/claude-code-markdown-viewer/)

</details>

---

## ja

<details><summary>ja 整頁稿</summary>

| 項目 | テキスト |
|---|---|
| title | AI エージェントの .md が多すぎる：どれから読むか |
| description | エージェントが 1 日に出す .md を読む順番。あなたの返事を待つもの、コードやデータを変えるもの、完了を告げるもの、そして読まなくていいもの。 |
| H1 | エージェントの .md が多すぎる。まず、どれを読むか。 |

計画、仕様書、進捗報告、調査のまとめ、引き継ぎメモ。午後には 10 件たまり、どれも大事そうに見える。だが、重要度は同じではない。仕分けの問いは 1 つ。これを読まなかったら、何が起きるか。

**最初に読むのは、あなたの返事を待っているもの。次が、これからコードやデータを変えるもの。その次が、終わったと言っているもの。残りは結論だけでよく、開かなくていいファイルもある。**

### この順で読む

| 順番 | どんなファイルか | 見分け方 | どこまで読むか |
|---|---|---|---|
| 1 | 返事を待っている | 質問がある、選択肢から選ぶよう求めている、「確認してください」「止まっています」と書いてある | 質問と選択肢、その根拠になる事実を読む。すぐに返事をする。 |
| 2 | これからコードやデータを変える | まだ実行していないステップがある計画（マイグレーションなど） | 実行前に全ステップを読む。取り消せないものから。 |
| 3 | 終わったと言っている | 「完了」「全テスト合格」「修正済み」とあり、あなたがそれをマージするか、その上に作業を積もうとしている | 結論を読み、主張を 1 つ自分で確かめる。 |
| 4 | 知らせるだけ | 調査、比較、進捗の更新 | 結論を読む。残りは必要になったときに。 |
| 5 | 古くなっている、またはそもそもあなた向けではない | 計画の旧版、エージェントの作業メモ、ログ | 読まない。 |

1 つのファイルが 2 つの行に当てはまるなら、上の行として扱う。「このまま進めますか？」で終わる進捗報告は 1 番だ。

計画が一番上に来たときのレビュー手順はこちら：[エージェントの計画を 5 分でレビューする](/ja/reviewing-agent-plans/)。

### 1 ファイルにつき 30 秒

全文を読む前に、見るのは 4 か所だけ。

1. **タイトルと見出し。** これは何のファイルか。
2. **結論。** 冒頭にも末尾にもなければ、先を読む前にエージェントに書き足させる。
3. **あなたへの質問。** ファイルの末尾も確認する。
4. **何に触れるか。** ファイルのパス、コマンド、そして削除、マイグレーション、デプロイ、送信、支払いをするもの。

順番を決めたら次へ。仕分けの途中でレビューを始めない。

ターミナルなら、3 つのコマンドで、過去 24 時間に変わったファイルをひととおり洗える。

```
# ファイル一覧、新しい順
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec ls -t {} +

# 何かを尋ねているかもしれない行
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec grep -HniE '確認してください|ご確認|判断|決定|承認|approv|confirm|decid|decision|blocked' {} +

# 取り消しにくいかもしれない行
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec grep -HniE '削除|移行|デプロイ|送信|支払|公開|delete|drop|migrat|force|deploy|publish' {} +
```

キーワード検索には漏れがある。何もヒットしないからといって、安全とは限らない。

### 読まないのはいい。読まずに承認するのはだめ。

- 計画をまだ読んでいないなら、エージェントに待つよう伝える。黙っていることは承認ではない。
- 結論しか読んでいないなら、その仕事は確認できていない。人に回すときは、そう伝える。

### 次の分を仕分けやすくする

次の文面を、エージェントが読む指示ファイル（Claude Code なら `CLAUDE.md`、Codex なら `AGENTS.md`）に貼る。

```
私が読む Markdown ファイルを書くときは：
- 最初に「判断が必要なこと」を書く。質問ごとに、選択肢、おすすめ、私が返事をしなかった場合にどうするかを添える。何もなければ「判断が必要なことはありません」と書く。
- 次に「結論」を 3 行以内で書く。
- その次に「これで変わるもの」を書く：ファイル、データ、コマンド。取り消せないものには印を付け、私が承認するまで実行しない。
- 何を確認して、何を確認していないかを書く。
- 1 つの作業につきファイルは 1 つ。新しく作らず、同じファイルを更新する。別のファイルに置き換える場合は、古いほうの 1 行目に「<ファイル名> に置き換えました」と書く。
```

エージェントが毎回守るとは限らない。これらが欠けていたら、読む前に差し戻す。

### 同僚から長い文書が届いたら

AI が書いた長い文書が、レビュー依頼で届く。開く前に、3 つ聞こう。

1. 私は何を判断すればいいですか？
2. ご自身で読んで確かめたのはどの部分ですか？
3. どこから読めばいいですか？

1 つ目に答えがないなら、まだレビューに出せる段階ではない。

Mac の MarsDawn なら、エージェントの作業フォルダをサイドバーに開き、ファイルを変更日の新しい順に並べ替えられる：[エージェントの作業フォルダを手元に置く](/ja/markdown-folder-viewer-mac/)。

### 次に

- [エージェントの計画を 5 分でレビューする](/ja/reviewing-agent-plans/)
- [エージェントが返してくるものを読む](/ja/reading-agent-output/)
- [なぜ AI の出力には、今も人の目が必要なのか](/ja/reviewing-ai-output/)
- [エージェントスキル](/ja/claude-code-markdown-viewer/)

</details>

---

## ko

<details><summary>ko 整頁稿</summary>

| 항목 | 문구 |
|---|---|
| title | AI 에이전트의 .md가 너무 많을 때, 무엇부터 읽을까 |
| description | 에이전트가 하루 동안 쏟아낸 .md 파일을 읽는 순서입니다. 내 답을 기다리는 것, 코드나 데이터를 바꾸는 것, 끝났다고 하는 것, 그리고 건너뛰어도 되는 것. |
| H1 | 에이전트가 보낸 .md가 너무 많나요? 이것부터 읽으세요. |

계획, 명세, 진행 보고, 조사 요약, 인수인계 메모. 오후가 되면 열 개가 쌓이고, 전부 중요해 보입니다. 하지만 중요도가 같지는 않습니다. 질문 하나로 나누세요. 이걸 안 읽으면 무슨 일이 생길까?

**먼저 내 답을 기다리는 것, 다음은 코드나 데이터를 곧 바꿀 것, 그다음은 끝났다고 하는 것을 읽으세요. 나머지는 결론이면 충분하고, 열지 않아도 되는 파일도 있습니다.**

### 읽는 순서

| 순서 | 어떤 파일 | 알아보는 법 | 얼마나 읽을까 |
|---|---|---|---|
| 1 | 내 답을 기다림 | 질문이 있거나, 선택지 중에서 고르라고 하거나, “확인해 주세요”, “막혔습니다”라고 적혀 있음 | 질문과 선택지, 그 근거가 되는 사실을 읽습니다. 바로 답하세요. |
| 2 | 코드나 데이터를 곧 바꿈 | 아직 실행하지 않은 단계가 있는 계획(예: 마이그레이션) | 실행 전에 모든 단계를 읽습니다. 되돌릴 수 없는 것부터. |
| 3 | 끝났다고 함 | “완료”, “테스트 모두 통과”, “수정함”이라고 되어 있고, 곧 병합하거나 그 위에서 작업을 이어 갈 참 | 결론을 읽고, 주장 하나를 직접 확인합니다. |
| 4 | 알려 주기만 함 | 조사, 비교, 진행 상황 | 결론만 읽습니다. 나머지는 필요할 때 다시 봅니다. |
| 5 | 오래됐거나, 애초에 나더러 읽으라고 쓴 것이 아님 | 계획의 이전 버전, 에이전트의 임시 메모, 로그 | 읽지 않습니다. |

한 파일이 두 줄에 해당하면 위쪽 줄로 칩니다. “계속 진행할까요?”로 끝나는 진행 보고는 1번입니다.

계획이 맨 위에 올라왔다면 검토 방법은 여기에 있습니다: [에이전트의 계획을 5분 안에 검토하는 법](/ko/reviewing-agent-plans/).

### 파일마다 30초

전부 읽기 전에 네 곳만 보세요.

1. **제목과 소제목.** 어떤 종류의 파일인가요?
2. **결론.** 맨 위에도 맨 아래에도 없으면, 더 읽기 전에 에이전트에게 써 달라고 하세요.
3. **나에게 묻는 질문.** 파일 끝도 확인하세요.
4. **무엇을 건드리는지.** 파일 경로, 명령어, 그리고 삭제, 마이그레이션, 배포, 전송, 결제를 하는 모든 것.

순서를 매기고 다음 파일로 넘어가세요. 분류하는 동안에는 검토를 시작하지 마세요.

터미널에서는 명령 세 개로 지난 24시간 동안 바뀐 파일을 먼저 훑을 수 있습니다.

```
# 파일 목록, 최신 순
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec ls -t {} +

# 나에게 뭔가 묻는 것일 수 있는 줄
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec grep -HniE '확인해|확인 부탁|결정|승인|approv|confirm|decid|decision|blocked' {} +

# 되돌리기 어려울 수 있는 줄
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec grep -HniE '삭제|마이그레이션|배포|전송|발송|결제|게시|delete|drop|migrat|force|deploy|publish' {} +
```

키워드 검색은 놓치는 것이 있습니다. 검색에 걸리지 않았다고 안전한 파일은 아닙니다.

### 건너뛰는 건 괜찮습니다. 읽지 않고 승인하는 건 안 됩니다.

- 계획을 아직 읽지 않았다면 에이전트에게 기다리라고 하세요. 침묵은 승인이 아닙니다.
- 결론만 읽었다면 작업을 확인한 것이 아닙니다. 다른 사람에게 넘길 때 그렇다고 말하세요.

### 다음번에는 분류하기 쉽게

아래 내용을 에이전트가 읽는 지침 파일에 붙여 넣으세요(Claude Code는 `CLAUDE.md`, Codex는 `AGENTS.md`).

```
내가 읽을 Markdown 파일을 쓸 때는:
- 맨 앞에 “결정이 필요한 것”을 쓰세요. 질문마다 선택지, 추천안, 내가 답하지 않으면 어떻게 할지를 적습니다. 없으면 “결정할 것 없음”이라고 쓰세요.
- 그다음에 “결론”을 세 줄 이내로 쓰세요.
- 이어서 “바뀌는 것”을 쓰세요: 파일, 데이터, 명령. 되돌릴 수 없는 것은 표시하고, 내가 승인하기 전에는 실행하지 마세요.
- 무엇을 확인했고 무엇을 확인하지 않았는지 밝히세요.
- 작업 하나에 파일 하나. 새로 만들지 말고 그 파일을 고치세요. 꼭 다른 파일로 바꿔야 한다면 이전 파일 첫 줄에 “대체 파일: <파일명>”이라고 쓰세요.
```

에이전트가 매번 지키지는 않습니다. 이 항목들이 빠져 있으면 읽기 전에 돌려보내세요.

### 동료가 긴 문서를 보내왔다면

AI가 쓴 긴 문서를 검토해 달라고 받았다면, 열기 전에 세 가지를 물어보세요.

1. 제가 무엇을 결정하면 되나요?
2. 직접 읽고 확인하신 부분은 어디인가요?
3. 어디부터 보면 되나요?

첫 번째 질문에 답이 없으면, 아직 검토를 맡길 단계가 아닙니다.

Mac에서 MarsDawn은 에이전트의 작업 폴더를 사이드바에 열 수 있고, 파일을 수정일 기준 최신 순으로 정렬할 수 있습니다: [에이전트의 작업 폴더를 옆에 둡니다](/ko/markdown-folder-viewer-mac/).

### 다음

- [에이전트의 계획을 5분 안에 검토하는 법](/ko/reviewing-agent-plans/)
- [에이전트가 돌려준 결과 읽기](/ko/reading-agent-output/)
- [AI의 결과물에 여전히 사람 독자가 필요한 이유](/ko/reviewing-ai-output/)
- [에이전트 스킬](/ko/claude-code-markdown-viewer/)

</details>

---

## de

<details><summary>de 整頁稿</summary>

| Feld | Text |
|---|---|
| title | Zu viele .md-Dateien vom KI-Agenten? Was du zuerst liest |
| description | Eine Lesereihenfolge für die .md-Dateien eines Agententags: was auf dich wartet, was Code oder Daten ändert, was sich für erledigt erklärt und was du überspringen kannst. |
| H1 | Zu viele .md-Dateien von deinem Agenten? Lies diese zuerst. |

Ein Plan, eine Spezifikation, ein Fortschrittsbericht, eine Recherche-Zusammenfassung, eine Übergabenotiz. Am Nachmittag sind es zehn, und alle sehen wichtig aus. Gleich wichtig sind sie nicht. Sortiere sie mit einer Frage: Was passiert, wenn ich diese Datei nicht lese?

**Lies zuerst, was auf deine Antwort wartet, dann, was gleich Code oder Daten ändert, dann, was sich für erledigt erklärt. Beim Rest reicht das Fazit, und manche Dateien musst du gar nicht öffnen.**

### Die Lesereihenfolge

| Rang | Die Datei | Woran du sie erkennst | Wie viel du liest |
|---|---|---|---|
| 1 | Wartet auf deine Antwort | Eine Frage, eine Wahl zwischen Optionen, „bitte bestätigen“, „blockiert“ | Die Frage, die Optionen und die Fakten dahinter. Antworte jetzt. |
| 2 | Ändert gleich Code oder Daten | Ein Plan mit noch nicht ausgeführten Schritten, etwa eine Migration | Jeden Schritt, bevor er läuft, angefangen bei denen, die sich nicht rückgängig machen lassen. |
| 3 | Erklärt die Arbeit für erledigt | „Fertig“, „alle Tests bestehen“, „behoben“, und du willst es gleich mergen oder darauf aufbauen | Das Fazit, dann prüfst du eine Behauptung selbst. |
| 4 | Informiert dich nur | Recherchen, Vergleiche, Zwischenstände | Das Fazit. Den Rest liest du, wenn du ihn brauchst. |
| 5 | Ist veraltet oder war nie für dich gedacht | Eine alte Fassung eines Plans, Arbeitsnotizen des Agenten, Logs | Nicht lesen. |

Passt eine Datei in zwei Zeilen, zählt die obere. Ein Fortschrittsbericht, der mit „Soll ich weitermachen?“ endet, gehört in Zeile 1.

Steht ein Plan ganz oben, prüfst du ihn so: [Einen Agentenplan in fünf Minuten prüfen](/de/reviewing-agent-plans/).

### Dreißig Sekunden pro Datei

Bevor du irgendetwas ganz liest, schau dir vier Dinge an:

1. **Titel und Überschriften.** Was für eine Datei ist das?
2. **Das Fazit.** Steht weder oben noch unten eines, lass den Agenten eines ergänzen, bevor du weiterliest.
3. **Fragen an dich.** Sieh auch am Ende der Datei nach.
4. **Was sie anfasst.** Dateipfade, Befehle und alles, was löscht, migriert, deployt, versendet oder bezahlt.

Gib ihr einen Rang und nimm die nächste. Fang nicht an zu prüfen, solange du noch sortierst.

Im Terminal verschaffen dir drei Befehle einen ersten Überblick über alles, was sich in den letzten 24 Stunden geändert hat:

```
# die Dateien, neueste zuerst
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec ls -t {} +

# Zeilen, die dich vielleicht etwas fragen
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec grep -HniE 'bestätig|entscheid|freigabe|genehmig|blockiert|approv|confirm|decid|decision|blocked' {} +

# Zeilen, die sich vielleicht schwer rückgängig machen lassen
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec grep -HniE 'lösch|migrier|bereitstell|versend|bezahl|zahlung|veröffentlich|delete|drop|migrat|force|deploy|publish' {} +
```

Eine Stichwortsuche übersieht Dinge. Kein Treffer heißt nicht, dass eine Datei unbedenklich ist.

### Überspringen ist okay. Ungelesen freigeben nicht.

- Hast du einen Plan nicht gelesen, sag dem Agenten, er soll warten. Schweigen ist kein Ja.
- Hast du nur das Fazit gelesen, hast du die Arbeit nicht geprüft. Sag das, wenn du sie weitergibst.

### Den nächsten Stapel leichter sortierbar machen

Füge das in die Anweisungsdatei ein, die dein Agent liest (`CLAUDE.md` bei Claude Code, `AGENTS.md` bei Codex):

```
Wenn du eine Markdown-Datei schreibst, die ich lesen soll:
- Beginne mit „Deine Entscheidung ist gefragt“: jede Frage, die Optionen, deine Empfehlung und was du tust, wenn ich nicht antworte. Gibt es nichts, schreib „Nichts zu entscheiden“.
- Dann „Fazit“, höchstens drei Zeilen.
- Dann „Was sich dadurch ändert“: Dateien, Daten und Befehle. Markiere alles, was sich nicht rückgängig machen lässt, und warte auf mein Ja, bevor du es ausführst.
- Sag, was du geprüft hast und was nicht.
- Eine Datei pro Aufgabe. Aktualisiere sie, statt eine neue zu schreiben. Ersetzt du eine Datei doch, schreib „Ersetzt durch <Datei>“ in die erste Zeile der alten.
```

Dein Agent hält sich nicht jedes Mal daran. Fehlen diese Teile, gib die Datei zurück, bevor du sie liest.

### Wenn der Stapel von Kollegen kommt

Jemand schickt dir ein langes, von einer KI geschriebenes Dokument zum Prüfen. Bevor du es öffnest, frag drei Dinge:

1. Was soll ich entscheiden?
2. Welche Teile hast du selbst gelesen und geprüft?
3. Wo soll ich anfangen?

Gibt es auf die erste Frage keine Antwort, ist es noch nicht reif zum Prüfen.

Auf dem Mac kann MarsDawn den Arbeitsordner deines Agenten in einer Seitenleiste öffnen und die Dateien nach Änderungsdatum sortieren, die neuesten zuerst: [Den Arbeitsordner des Agenten neben dir behalten](/de/markdown-folder-viewer-mac/).

### Weiter

- [Einen Agentenplan in fünf Minuten prüfen](/de/reviewing-agent-plans/)
- [Lesen, was dein Agent zurückgibt](/de/reading-agent-output/)
- [Warum KI-Ausgaben immer noch menschliche Leser brauchen](/de/reviewing-ai-output/)
- [Agent-Skill](/de/claude-code-markdown-viewer/)

</details>

---

## fr

<details><summary>fr 整頁稿</summary>

| Champ | Texte |
|---|---|
| title | Trop de fichiers .md de votre agent IA ? Que lire d’abord |
| description | Un ordre de lecture pour une journée de fichiers .md d’agent : ce qui attend votre réponse, ce qui touche au code ou aux données, ce qui se dit terminé, et ce qu’on peut sauter. |
| H1 | Trop de fichiers .md de votre agent ? Lisez ceux-ci d’abord. |

Un plan, une spécification, un rapport d’avancement, une synthèse de recherche, une note de passation. L’après-midi, il y en a dix, et tous ont l’air importants. Ils ne le sont pas autant les uns que les autres. Triez-les avec une seule question : que se passe-t-il si je ne lis pas celui-ci ?

**Lisez d’abord ce qui attend votre réponse, puis ce qui va modifier le code ou les données, puis ce qui se dit terminé. Pour le reste, la conclusion suffit, et certains fichiers peuvent rester fermés.**

### L’ordre de lecture

| Ordre | Le fichier | À quoi on le reconnaît | Ce qu’il faut lire |
|---|---|---|---|
| 1 | Attend votre réponse | Une question, un choix entre des options, « merci de confirmer », « bloqué » | La question, les options et les faits sur lesquels elles reposent. Répondez tout de suite. |
| 2 | Va modifier le code ou les données | Un plan dont des étapes ne sont pas encore exécutées, une migration par exemple | Toutes les étapes avant leur exécution, en commençant par les irréversibles. |
| 3 | Dit que le travail est fait | « Terminé », « tous les tests passent », « corrigé », et vous allez le fusionner ou bâtir dessus | La conclusion, puis une affirmation que vous vérifiez vous-même. |
| 4 | Ne fait que vous informer | Recherches, comparatifs, points d’avancement | La conclusion. Revenez au reste quand vous en aurez besoin. |
| 5 | Est périmé, ou n’a jamais été écrit pour vous | Une ancienne version d’un plan, les brouillons de l’agent, les logs | Rien. |

Si un fichier entre dans deux lignes, retenez la plus haute. Un rapport d’avancement qui se termine par « Je continue ? » va à la ligne 1.

Quand un plan arrive en tête, voici comment le relire : [Relire le plan d’un agent en cinq minutes](/fr/reviewing-agent-plans/).

### Trente secondes par fichier

Avant de lire quoi que ce soit en entier, regardez quatre choses :

1. **Le titre et les intertitres.** De quel genre de fichier s’agit-il ?
2. **La conclusion.** S’il n’y en a ni en haut ni en bas, demandez à l’agent d’en ajouter une avant d’aller plus loin.
3. **Les questions qui vous sont posées.** Regardez aussi la fin du fichier.
4. **Ce qu’il touche.** Chemins de fichiers, commandes, et tout ce qui supprime, migre, déploie, envoie ou paie.

Donnez-lui un rang et passez au suivant. Ne commencez pas à relire tant que vous triez.

Dans un terminal, trois commandes donnent un premier aperçu de ce qui a changé ces dernières 24 heures :

```
# les fichiers, les plus récents d’abord
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec ls -t {} +

# les lignes qui vous demandent peut-être quelque chose
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec grep -HniE 'à valider|approuv|décid|décision|bloqu|approv|confirm|decid|decision|blocked' {} +

# les lignes peut-être difficiles à annuler
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec grep -HniE 'supprim|migrer|déplo|envoy|envoi|paiement|publier|delete|drop|migrat|force|deploy|publish' {} +
```

Une recherche par mots-clés laisse passer des choses. Aucun résultat ne veut pas dire qu’un fichier est sans danger.

### Sauter, oui. Approuver sans lire, non.

- Si vous n’avez pas lu un plan, dites à l’agent d’attendre. Le silence ne vaut pas accord.
- Si vous n’avez lu que la conclusion, vous n’avez pas vérifié le travail. Dites-le quand vous le transmettez.

### Rendre le prochain lot plus facile à trier

Collez ceci dans le fichier d’instructions que lit votre agent (`CLAUDE.md` pour Claude Code, `AGENTS.md` pour Codex) :

```
Quand tu écris un fichier Markdown que je dois lire :
- Commence par « Décision attendue de toi » : chaque question, les options, ta recommandation et ce que tu feras si je ne réponds pas. S’il n’y a rien, écris « Rien à décider ».
- Puis « Conclusion », trois lignes au maximum.
- Puis « Ce que ça change » : fichiers, données et commandes. Signale tout ce qui est irréversible, et attends mon accord avant de l’exécuter.
- Dis ce que tu as vérifié et ce que tu n’as pas vérifié.
- Un fichier par tâche. Mets-le à jour au lieu d’en écrire un nouveau. Si tu remplaces quand même un fichier, écris « Remplacé par <fichier> » sur la première ligne de l’ancien.
```

Votre agent ne suivra pas ces consignes à chaque fois. S’il manque ces parties, renvoyez le fichier avant de le lire.

### Quand la pile vient d’un collègue

On vous envoie à relire un long document écrit par une IA. Avant de l’ouvrir, posez trois questions :

1. Qu’est-ce que je dois décider ?
2. Quelles parties avez-vous lues et vérifiées vous-même ?
3. Par où commencer ?

Sans réponse à la première, le document n’est pas prêt à être relu.

Sur un Mac, MarsDawn peut ouvrir le dossier de travail de votre agent dans une barre latérale et trier ses fichiers par date de modification, les plus récents d’abord : [Gardez le dossier de travail de l’agent à côté de vous](/fr/markdown-folder-viewer-mac/).

### Pour aller plus loin

- [Relire le plan d’un agent en cinq minutes](/fr/reviewing-agent-plans/)
- [Lire ce que votre agent vous rend](/fr/reading-agent-output/)
- [Pourquoi ce que produit l’IA a toujours besoin d’un lecteur humain](/fr/reviewing-ai-output/)
- [Skill d’agent](/fr/claude-code-markdown-viewer/)

</details>

---

## es

<details><summary>es 整頁稿</summary>

| Campo | Texto |
|---|---|
| title | ¿Demasiados .md de tu agente de IA? Qué leer primero |
| description | Un orden de lectura para los archivos .md que deja un agente en un día: lo que espera tu respuesta, lo que cambia código o datos, lo que se da por terminado y lo que puedes saltarte. |
| H1 | ¿Demasiados archivos .md de tu agente? Lee estos primero. |

Un plan, una especificación, un informe de avance, un resumen de investigación, una nota de traspaso. Por la tarde ya son diez, y todos parecen importantes. No lo son por igual. Ordénalos con una sola pregunta: ¿qué pasa si no leo este?

**Lee primero lo que espera tu respuesta, luego lo que está a punto de cambiar código o datos, y después lo que dice estar terminado. Del resto basta con la conclusión, y algunos archivos ni hace falta abrirlos.**

### El orden de lectura

| Orden | El archivo | Cómo reconocerlo | Cuánto leer |
|---|---|---|---|
| 1 | Espera tu respuesta | Una pregunta, una elección entre opciones, «confirma, por favor», «bloqueado» | La pregunta, las opciones y los datos en que se basan. Responde ya. |
| 2 | Está a punto de cambiar código o datos | Un plan con pasos aún sin ejecutar, como una migración | Todos los pasos antes de que se ejecuten, empezando por los que no se pueden deshacer. |
| 3 | Dice que el trabajo está hecho | «Listo», «todas las pruebas pasan», «corregido», y vas a fusionarlo o a construir encima | La conclusión; después, comprueba tú una afirmación. |
| 4 | Solo te informa | Investigaciones, comparativas, avances | La conclusión. Vuelve al resto cuando lo necesites. |
| 5 | Está desactualizado, o nunca fue para ti | Una versión vieja de un plan, las notas temporales del agente, los logs | Nada. |

Si un archivo encaja en dos filas, cuenta la de más arriba. Un informe de avance que termina con «¿Sigo?» va en la fila 1.

Cuando lo primero de la lista es un plan, así se revisa: [Revisar el plan de un agente en cinco minutos](/es/reviewing-agent-plans/).

### Treinta segundos por archivo

Antes de leer nada completo, mira cuatro cosas:

1. **El título y los encabezados.** ¿Qué tipo de archivo es?
2. **La conclusión.** Si no está ni al principio ni al final, pide al agente que la añada antes de seguir leyendo.
3. **Las preguntas para ti.** Revisa también el final del archivo.
4. **Lo que toca.** Rutas de archivos, comandos y todo lo que borre, migre, despliegue, envíe o pague.

Ponle un número y pasa al siguiente. No empieces a revisar mientras sigues clasificando.

En una terminal, tres comandos te dan una primera pasada por lo que cambió en las últimas 24 horas:

```
# los archivos, los más recientes primero
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec ls -t {} +

# líneas que quizá te estén preguntando algo
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec grep -HniE 'confirma|aprob|aprueb|decid|decisión|bloquead|approv|confirm|decid|decision|blocked' {} +

# líneas quizá difíciles de deshacer
find . -name '*.md' -mtime -1 -not -path '*/node_modules/*' -exec grep -HniE 'elimin|borr|migra|despleg|desplieg|envi|enví|pagar|pago|publicar|delete|drop|migrat|force|deploy|publish' {} +
```

Buscar por palabras clave deja cosas fuera. Que no haya coincidencias no significa que un archivo sea seguro.

### Saltarte archivos está bien. Aprobar sin leer, no.

- Si no has leído un plan, dile al agente que espere. El silencio no es un sí.
- Si solo leíste la conclusión, no has comprobado el trabajo. Dilo cuando lo pases a otra persona.

### Haz que la próxima tanda sea más fácil de clasificar

Pega esto en el archivo de instrucciones que lee tu agente (`CLAUDE.md` en Claude Code, `AGENTS.md` en Codex):

```
Cuando escribas un archivo Markdown para que yo lo lea:
- Empieza por «Necesita tu decisión»: cada pregunta, las opciones, tu recomendación y qué harás si no respondo. Si no hay nada, escribe «Nada que decidir».
- Después, «Conclusión», tres líneas como máximo.
- Después, «Qué cambia con esto»: archivos, datos y comandos. Marca todo lo que no se pueda deshacer y espera mi sí antes de ejecutarlo.
- Di qué comprobaste y qué no.
- Un archivo por tarea. Actualízalo en vez de escribir otro. Si de todos modos reemplazas un archivo, escribe «Reemplazado por <archivo>» en la primera línea del antiguo.
```

Tu agente no siempre lo cumplirá. Si faltan estas partes, devuelve el archivo antes de leerlo.

### Cuando la pila viene de un colega

Alguien te manda un documento largo escrito por una IA para que lo revises. Antes de abrirlo, pregunta tres cosas:

1. ¿Qué quieres que decida?
2. ¿Qué partes has leído y comprobado tú?
3. ¿Por dónde empiezo?

Si la primera no tiene respuesta, todavía no está listo para revisión.

En un Mac, MarsDawn puede abrir la carpeta de trabajo de tu agente en una barra lateral y ordenar sus archivos por fecha de modificación, los más recientes primero: [Ten la carpeta de trabajo del agente a tu lado](/es/markdown-folder-viewer-mac/).

### Siguiente

- [Revisar el plan de un agente en cinco minutos](/es/reviewing-agent-plans/)
- [Leer lo que te devuelve tu agente](/es/reading-agent-output/)
- [Por qué lo que genera la IA todavía necesita un lector humano](/es/reviewing-ai-output/)
- [Skill de agente](/es/claude-code-markdown-viewer/)

</details>

---

## 回連新頁（6 語）

**A**：加在 `/reading-agent-output/`、`/reviewing-agent-plans/`、`/reviewing-ai-output/` 的「Next」。

| 語系 | 文字 |
|---|---|
| zh-Hans | 文件多到读不完：[先读哪几份](/zh-hans/too-many-markdown-files/)。 |
| ja | ファイルが多くて読みきれないときは：[どの .md から読むか](/ja/too-many-markdown-files/)。 |
| ko | 읽을 파일이 너무 많다면: [어떤 .md부터 읽을까](/ko/too-many-markdown-files/). |
| de | Mehr Dateien, als du lesen kannst: [welche .md-Dateien du zuerst liest](/de/too-many-markdown-files/). |
| fr | Plus de fichiers que vous ne pouvez en lire : [quels fichiers .md lire d’abord](/fr/too-many-markdown-files/). |
| es | Más archivos de los que puedes leer: [qué archivos .md leer primero](/es/too-many-markdown-files/). |

**B**：加在 `/markdown-folder-viewer-mac/`、`/claude-code-markdown-viewer/` 的「Next」。

| 語系 | 文字 |
|---|---|
| zh-Hans | [一堆 .md，先读哪几份](/zh-hans/too-many-markdown-files/) |
| ja | [どの .md から先に読むか](/ja/too-many-markdown-files/) |
| ko | [어떤 .md 파일부터 읽을까](/ko/too-many-markdown-files/) |
| de | [Welche .md-Dateien du zuerst liest](/de/too-many-markdown-files/) |
| fr | [Quels fichiers .md lire d’abord](/fr/too-many-markdown-files/) |
| es | [Qué archivos .md leer primero](/es/too-many-markdown-files/) |

## llms.txt（另加 sitemap）

```
[AI 一天交出一堆 .md，先读哪几份](https://marsdawn.southern-light.dev/zh-hans/too-many-markdown-files/index.md): 代理一天丢来一堆 .md，读不完？按顺序来：先看等你回答的，再看会改代码或数据的，然后是说做完的。附 30 秒分流法和交件格式。
[AI エージェントの .md が多すぎる：どれから読むか](https://marsdawn.southern-light.dev/ja/too-many-markdown-files/index.md): エージェントが 1 日に出す .md を読む順番。あなたの返事を待つもの、コードやデータを変えるもの、完了を告げるもの、そして読まなくていいもの。
[AI 에이전트의 .md가 너무 많을 때, 무엇부터 읽을까](https://marsdawn.southern-light.dev/ko/too-many-markdown-files/index.md): 에이전트가 하루 동안 쏟아낸 .md 파일을 읽는 순서입니다. 내 답을 기다리는 것, 코드나 데이터를 바꾸는 것, 끝났다고 하는 것, 그리고 건너뛰어도 되는 것.
[Zu viele .md-Dateien vom KI-Agenten? Was du zuerst liest](https://marsdawn.southern-light.dev/de/too-many-markdown-files/index.md): Eine Lesereihenfolge für die .md-Dateien eines Agententags: was auf dich wartet, was Code oder Daten ändert, was sich für erledigt erklärt und was du überspringen kannst.
[Trop de fichiers .md de votre agent IA ? Que lire d’abord](https://marsdawn.southern-light.dev/fr/too-many-markdown-files/index.md): Un ordre de lecture pour une journée de fichiers .md d’agent : ce qui attend votre réponse, ce qui touche au code ou aux données, ce qui se dit terminé, et ce qu’on peut sauter.
[¿Demasiados .md de tu agente de IA? Qué leer primero](https://marsdawn.southern-light.dev/es/too-many-markdown-files/index.md): Un orden de lectura para los archivos .md que deja un agente en un día: lo que espera tu respuesta, lo que cambia código o datos, lo que se da por terminado y lo que puedes saltarte.
```

