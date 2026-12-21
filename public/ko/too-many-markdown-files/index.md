# 에이전트가 보낸 .md가 너무 많나요? 이것부터 읽으세요.

계획, 명세, 진행 보고, 조사 요약, 인수인계 메모. 오후가 되면 열 개가 쌓이고, 전부 중요해 보입니다. 하지만 중요도가 같지는 않습니다. 질문 하나로 나누세요. 이걸 안 읽으면 무슨 일이 생길까?

**먼저 내 답을 기다리는 것, 다음은 코드나 데이터를 곧 바꿀 것, 그다음은 끝났다고 하는 것을 읽으세요. 나머지는 결론이면 충분하고, 열지 않아도 되는 파일도 있습니다.**

## 읽는 순서

| 순서 | 어떤 파일 | 알아보는 법 | 얼마나 읽을까 |
|---|---|---|---|
| 1 | 내 답을 기다림 | 질문이 있거나, 선택지 중에서 고르라고 하거나, “확인해 주세요”, “막혔습니다”라고 적혀 있음 | 질문과 선택지, 그 근거가 되는 사실을 읽습니다. 바로 답하세요. |
| 2 | 코드나 데이터를 곧 바꿈 | 아직 실행하지 않은 단계가 있는 계획(예: 마이그레이션) | 실행 전에 모든 단계를 읽습니다. 되돌릴 수 없는 것부터. |
| 3 | 끝났다고 함 | “완료”, “테스트 모두 통과”, “수정함”이라고 되어 있고, 곧 병합하거나 그 위에서 작업을 이어 갈 참 | 결론을 읽고, 주장 하나를 직접 확인합니다. |
| 4 | 알려 주기만 함 | 조사, 비교, 진행 상황 | 결론만 읽습니다. 나머지는 필요할 때 다시 봅니다. |
| 5 | 오래됐거나, 애초에 나더러 읽으라고 쓴 것이 아님 | 계획의 이전 버전, 에이전트의 임시 메모, 로그 | 읽지 않습니다. |

한 파일이 두 줄에 해당하면 위쪽 줄로 칩니다. “계속 진행할까요?”로 끝나는 진행 보고는 1번입니다.

계획이 맨 위에 올라왔다면 검토 방법은 여기에 있습니다: [에이전트의 계획을 5분 안에 검토하는 법](/ko/reviewing-agent-plans/).

## 파일마다 30초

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

## 건너뛰는 건 괜찮습니다. 읽지 않고 승인하는 건 안 됩니다.

- 계획을 아직 읽지 않았다면 에이전트에게 기다리라고 하세요. 침묵은 승인이 아닙니다.
- 결론만 읽었다면 작업을 확인한 것이 아닙니다. 다른 사람에게 넘길 때 그렇다고 말하세요.

## 다음번에는 분류하기 쉽게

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

## 동료가 긴 문서를 보내왔다면

AI가 쓴 긴 문서를 검토해 달라고 받았다면, 열기 전에 세 가지를 물어보세요.

1. 제가 무엇을 결정하면 되나요?
2. 직접 읽고 확인하신 부분은 어디인가요?
3. 어디부터 보면 되나요?

첫 번째 질문에 답이 없으면, 아직 검토를 맡길 단계가 아닙니다.

Mac에서 MarsDawn은 에이전트의 작업 폴더를 사이드바에 열 수 있고, 파일을 수정일 기준 최신 순으로 정렬할 수 있습니다: [에이전트의 작업 폴더를 옆에 둡니다](/ko/markdown-folder-viewer-mac/).

## 다음

- [에이전트의 계획을 5분 안에 검토하는 법](/ko/reviewing-agent-plans/)
- [에이전트가 돌려준 결과 읽기](/ko/reading-agent-output/)
- [AI의 결과물에 여전히 사람 독자가 필요한 이유](/ko/reviewing-ai-output/)
- [에이전트 스킬](/ko/claude-code-markdown-viewer/)

## 더 보기

- [MarsDawn](https://marsdawn.southern-light.dev/ko/index.md): 에이전트가 쓴 Markdown, JSON, YAML을 검토하는 Mac 네이티브 앱. 실시간 미리보기, Mermaid, KaTeX, 훑어보기, PDF 내보내기. 무료 체험 후 한 번만 USD 9.99.
- [기능 한눈에 보기](https://marsdawn.southern-light.dev/ko/features/index.md): Mac 네이티브 Markdown, JSON, YAML 편집기: 실시간 미리보기, Mermaid와 수식, 테마, 회의와 기록에 쓸 수 있는 깔끔한 PDF와 프린트 페이지.
- [내 글은 내 Mac에](https://marsdawn.southern-light.dev/ko/yours/index.md): MarsDawn에는 계정도, 동기화도, 클라우드도 없습니다. Markdown 문서는 직접 고른 파일과 폴더에 담겨 Mac에 남습니다.
- [무료로 체험하고, 한 번만 구입](https://marsdawn.southern-light.dev/ko/pay-once/index.md): MarsDawn은 무료로 다운로드할 수 있습니다. 14일 동안 모든 기능을 체험한 뒤 USD 9.99에 한 번만 잠금 해제하세요. 구독도, 계정도 없습니다.
- [프린트 및 PDF](https://marsdawn.southern-light.dev/ko/pdf/index.md): Mac에서 미리 본 뒤 Markdown을 프린트하거나 PDF로 저장하세요. 문서·설명서·프린트물 레이아웃을 지원하고 다이어그램과 코드 색도 그대로 남습니다.
- [Mac 앱](https://marsdawn.southern-light.dev/ko/native/index.md): 진짜 Mac 앱인 Markdown 편집기. 네이티브 윈도우와 탭, 자동 저장, 버전 기록, Finder의 훑어보기, 그리고 Mac답게 동작하는 텍스트 편집기를 갖췄습니다.
- [MarsDawn이 하지 않는 일](https://marsdawn.southern-light.dev/ko/limits/index.md): 동기화도, iPhone·iPad에서의 편집도, 플러그인도, 계정도 없습니다. 테마는 바꿀 수 있지만 사용자 지정 CSS는 없습니다. 구입 전에 알아 두세요.
- [지원](https://marsdawn.southern-light.dev/ko/support/index.md): macOS용 Markdown 편집기 MarsDawn에 관한 도움말입니다.
- [개인정보 처리방침](https://marsdawn.southern-light.dev/ko/privacy/index.md): MarsDawn은 기본적으로 데이터를 수집하지 않습니다. 선택적 사용 통계는 동의하기 전까지 꺼져 있으며, 문서와 설정은 사용자의 기기에 남습니다.
- [Mac에서 .md 파일 여는 방법](https://marsdawn.southern-light.dev/ko/view-markdown-on-mac/index.md): Mac에서 .md 파일을 여는 방법: 더블 클릭, 기본 앱 지정, Finder 훑어보기. AI 에이전트가 쓴 .md 파일은 MarsDawn에서 렌더링된 모습으로 읽으세요.
- [Mac에서 Mermaid 미리보기](https://marsdawn.southern-light.dev/ko/mermaid-preview-mac/index.md): Mac에서 Mermaid 다이어그램을 Markdown 옆에 그려서 보세요: 실시간 미리보기, 훑어보기, PDF 내보내기. 다이어그램에 오류가 있으면 오류와 해당 줄이 표시됩니다.
- [Mac에서 Markdown 수식](https://marsdawn.southern-light.dev/ko/markdown-math-preview-mac/index.md): Markdown 수식을 $와 $$로 쓰면 Mac의 MarsDawn이 그려 줍니다. 되는 표기와 \(…\)가 보이는 모습, 에이전트에게 고치게 하는 프롬프트까지 담았습니다.
- [Markdown 훑어보기](https://marsdawn.southern-light.dev/ko/quicklook/index.md): MarsDawn의 훑어보기로 Finder에서 스페이스 바를 누르면 Markdown이 렌더링되어 보입니다. Mermaid, KaTeX, 강조된 코드도 표시됩니다. 체험이 끝난 뒤에도 계속 작동합니다.
- [AI용으로 복사](https://marsdawn.southern-light.dev/ko/copy-for-ai/index.md): 선택한 텍스트를 파일 경로, 줄 번호와 함께 복사해 Claude Code나 다른 에이전트에 붙여 넣습니다. Mac에서 바로 되며, IDE도 플러그인도 필요 없습니다.
- [HackMD에서 Mac으로](https://marsdawn.southern-light.dev/ko/from-hackmd/index.md): HackMD 노트를 .md로 내려받아 Mac의 MarsDawn에서 읽는 방법입니다. 모든 노트 다운로드, GitHub 저장소에서 옮기기, 이미지 처리 방법을 정리했습니다.
- [Markdown을 PDF로](https://marsdawn.southern-light.dev/ko/markdown-to-pdf/index.md): 무료 marsdawn 명령줄 도구로 Mac에서 Markdown을 PDF로 변환하세요. Homebrew로 설치하고 명령 하나만 실행하면 됩니다. 표, 수식, Mermaid, 코드까지 지원합니다.
- [MarsDawn 비교: VS Code 미리보기, Obsidian, QLMarkdown, LynxOffice](https://marsdawn.southern-light.dev/ko/vs/index.md): Mac에서 Markdown을, 대개는 에이전트가 쓴 글을 읽고 검토할 방법을 고르는 분을 위한 페이지입니다. 아래 표의 각 칸은 각 회사의 공식 페이지나 저희가 직접 확인한 내용이며, 모두 2026년 10월 16일 기준입니다(MarsDawn의 PDF 칸은 2026년 11월 7일에 업데이트). 제품은 바뀌므로 내용이 오래될 수 있습니다. MarsDawn 가격은 2027년 1월 13일부터 적용되는 가격입니다. 틀린 내용을 발견하면 지원 페이지의 주소로 알려 주세요.
- [MacMD Viewer와 MarsDawn 비교](https://marsdawn.southern-light.dev/ko/vs/macmd-viewer/index.md): MacMD Viewer는 읽기 전용 Markdown 뷰어로 USD 19.99입니다. MarsDawn은 편집과 미리보기를 나란히 보여 주며, 14일 무료 체험 후 USD 9.99를 한 번만 내면 됩니다. 항목별 비교, 출처 포함.
- [Mac용 Markdown 뷰어 추천 (2026)](https://marsdawn.southern-light.dev/ko/best-markdown-viewer-mac/index.md): Mac용 Markdown 뷰어 8종을 가격, Mermaid, 수식, PDF, 자동 새로 고침, 훑어보기, 네이티브/Electron으로 비교하고 각각 누구에게 맞는지 정리했습니다.
- [명령줄](https://marsdawn.southern-light.dev/ko/cli/index.md): Mac용 무료 marsdawn 명령줄 도구. 셸, 스크립트, LLM 에이전트에서 Markdown을 PDF로 내보내고 JSON으로 결과를 받으세요. Homebrew로 설치합니다.
- [에이전트를 위한 marsdawn](https://marsdawn.southern-light.dev/ko/cli/agents/index.md): marsdawn을 호출해 Markdown을 PDF로 바꾸는 AI 에이전트와 스크립트를 위한 레퍼런스입니다. 명령, JSON 출력, 스키마, 종료 코드, 요구 사항을 다룹니다.
- [에이전트 스킬](https://marsdawn.southern-light.dev/ko/cli/skill/index.md): 코딩 에이전트가 불러오는 파일 하나로, 에이전트가 쓴 Markdown을 MarsDawn에서 열어 검토하게 하고, marsdawn을 설치해 Markdown을 PDF로 내보내고 JSON 결과를 읽게 합니다.
- [MCP 서버](https://marsdawn.southern-light.dev/ko/cli/mcp/index.md): marsdawn에는 자체 AI 모델이 없으므로 어떤 에이전트가 Markdown을 썼는지는 상관없습니다. CLI, 스킬 파일, MCP 서버 marsdawn-mcp 중 어디서 호출하든 세 가지 모두 같은 내보내기를 실행합니다.
- [토큰을 아끼는 검토](https://marsdawn.southern-light.dev/ko/token-efficient-review/index.md): 렌더링된 페이지는 사람이 MarsDawn에서 검토하며, 에이전트의 컨텍스트로 다시 읽어 들이지 않습니다. 도구 호출은 렌더링된 내용이 아니라 간결한 JSON 결과를 돌려주므로 호출 자체도 부담이 적습니다.
- [다른 도구로 Markdown 보기와 MarsDawn 비교](https://marsdawn.southern-light.dev/ko/vs/markdown-preview-tools/index.md): VS Code의 기본 미리보기, 브라우저 확장 프로그램, Claude Desktop의 파일 미리보기에서 Markdown을 읽는 것과 MarsDawn을 비교합니다. 각각 무엇을 렌더링하는지, 파일 하나를 여는 데 무엇이 필요한지 살펴보세요.
- [테마](https://marsdawn.southern-light.dev/ko/themes/index.md): 라이트와 다크를 각각 갖춘 기본 미리보기 테마 네 가지와, Mac용 MarsDawn 설정에서 여는 엄선된 테마 갤러리. 훑어보기도 고른 테마를 씁니다.
- [테마 만들기](https://marsdawn.southern-light.dev/ko/themes/new/index.md): 색과 몇 가지 스타일 옵션을 고르면 샘플 문서에 바로 반영됩니다. 만든 테마는 GitHub 이슈로 제출할 수 있습니다. 설치도 git도 필요 없습니다.
- [에이전트와 함께 테마 만들기](https://marsdawn.southern-light.dev/ko/themes/agents/index.md): MarsDawn 테마를 만드는 AI 에이전트를 위한 참고 자료입니다. theme.json의 모든 필드와 타입, 범위, CLI 검사·렌더링 절차, 넘겨줄 링크, 제출 방법을 담았습니다.
- [테마 갤러리](https://marsdawn.southern-light.dev/ko/themes/gallery/index.md): 개발자가 검토한 MarsDawn 미리보기 테마를 둘러보고, 용도로 걸러 보고, 문제가 있으면 신고하세요. 브라우저에서 직접 만들 수 있습니다. 설치도 git도 필요 없습니다.
- [내보낸 PDF 공유하기](https://marsdawn.southern-light.dev/ko/sharing-exported-pdfs/index.md): 에이전트가 쓴 Markdown을 PDF로 내보내, Markdown을 읽지 않고 아무것도 설치하지 않을 동료에게 전달하세요. 문법도, 앱도, 계정도 없이 열립니다.
- [AI가 만든 결과물에 여전히 사람의 읽기가 필요한 이유](https://marsdawn.southern-light.dev/ko/reviewing-ai-output/index.md): AI가 쓴 Markdown은 보자마자 믿을 것이 아니라 사람이 이해해야 합니다. MarsDawn은 렌더링된 페이지를 원본 옆에 두고 Mermaid 다이어그램과 KaTeX 수식을 그려 주어, 구조를 한눈에 읽을 수 있게 합니다.
- [에이전트가 돌려준 결과 읽기](https://marsdawn.southern-light.dev/ko/reading-agent-output/index.md): AI 에이전트는 계획, 사양서, 진행 보고서 같은 결과를 Markdown으로 돌려줍니다. 에이전트를 만드는 사람들이 체크포인트와 실패에 대해 하는 말, 그 결과물이 읽기 어려운 이유, 그리고 계획을 5분 만에 검토하는 체크리스트를 소개합니다.
- [에이전트의 투명성](https://marsdawn.southern-light.dev/ko/agent-transparency/index.md): Anthropic의 에이전트 구축 가이드는 투명성, 즉 계획 단계를 보여 줄 것을 요구합니다. 가이드가 말하는 것과 말하지 않는 것, 그리고 그 단계들이 왜 대개 누군가 읽어야 하는 Markdown 파일로 끝나는지 살펴봅니다.
- [에이전트의 계획 검토하기](https://marsdawn.southern-light.dev/ko/reviewing-agent-plans/index.md): AI 에이전트가 넘긴 계획을 실행 전에 약 5분 동안, 어떤 에디터에서든 검토하는 6단계 방법을 예시와 함께 소개합니다.
- [AI 에이전트로 레거시 코드 파악하기](https://marsdawn.southern-light.dev/ko/understand-legacy-codebase/index.md): 에이전트가 오래된 코드를 건드리기 전에, Mermaid 순서도를 담은 Markdown 안내서부터 쓰게 하세요. 복사해 쓰는 프롬프트, 예시, 확인하는 방법을 담았습니다.
- [에이전트 설계 패턴](https://marsdawn.southern-light.dev/ko/agent-design-patterns/index.md): Andrew Ng이 설명한 리플렉션, 도구 사용, 계획, 멀티 에이전트 협업과, 각 패턴이 보통 읽을거리로 넘기는 것을 정리했습니다.
- [테스트하는 방법](https://marsdawn.southern-light.dev/ko/how-we-test/index.md): 한 Mac에서 통과한 테스트가 다른 Mac에서는 실패했습니다. 제품은 멀쩡했고, 테스트가 화면의 색을 읽고 있었습니다. 테스트를 여러 겹으로 쌓는 방법과 따라 할 수 있는 네 가지 습관.
- [변경 내역](https://marsdawn.southern-light.dev/ko/changelog/index.md): MarsDawn 앱과 무료 marsdawn 명령줄 도구의 버전별 변경 사항입니다.
- [로드맵](https://marsdawn.southern-light.dev/ko/roadmap/index.md): Mac, iPhone, iPad용 MarsDawn에서 개발 중인 기능과 다음에 나올 기능을 버전별로 정리했습니다. 날짜는 적지 않고, 일정이 없는 항목은 따로 표시합니다.
- [편집자의 독서 노트](https://marsdawn.southern-light.dev/ko/reading-notes/index.md): AI 에이전트를 만드는 사람들이 실제로 무엇을 주장하는지 살피는 짧은 노트 여섯 편 — Anthropic, Chip Huyen, Lilian Weng, Harrison Chase, LangChain, Andrew Ng — 그리고 각각이 그런 에이전트가 돌려준 것을 읽어야 하는 사람에게 무엇을 의미하는지.
- [독서 노트: Anthropic](https://marsdawn.southern-light.dev/ko/reading-notes/anthropic-building-effective-agents/index.md): 2024년 12월 Anthropic이 에이전트를 만드는 사람을 위해 낸 가이드는 workflow와 agent를 나누고, 그중 하나가 두 번째 LLM 호출로 첫 번째를 검토하는 다섯 가지 workflow 패턴을 설명합니다. 그게 폴더에 떨어지는 파일에 무엇을 뜻하는지.
- [독서 노트: Chip Huyen](https://marsdawn.southern-light.dev/ko/reading-notes/chip-huyen-agents/index.md): Chip Huyen의 2025년 1월 에세이 «Agents»는 에이전트 행동을 read-only와 write로 나눕니다. 그 구분이 계획에서 승인 전에 더 자세히 볼 줄을 빠르게 짚는 방법이 되는 이유.
- [독서 노트: Lilian Weng](https://marsdawn.southern-light.dev/ko/reading-notes/lilian-weng-llm-agents/index.md): Lilian Weng의 널리 인용되는 2023년 서베이는 LLM 에이전트를 뇌와 계획·기억·도구 사용으로 그립니다. 각 부분이 당신에게 남기기 쉬운 파일, 그리고 예상치 못한 일에 조정되지 않는 계획에서 그녀가 짚는 한계.
- [독서 노트: Harrison Chase](https://marsdawn.southern-light.dev/ko/reading-notes/harrison-chase-what-is-an-agent/index.md): Harrison Chase의 2024년 에이전트 정의와 agentic 행동의 스펙트럼, 그리고 시스템이 그 위를 따라갈수록 관측 가능성이 필요하다는 주장 — 에이전트가 돌려준 파일을 읽는 쪽에서의 읽기.
- [독서 노트: LangChain(Jess Ou)](https://marsdawn.southern-light.dev/ko/reading-notes/langchain-what-is-an-agent/index.md): LangChain의 2026년 «What is an AI agent?»(Jess Ou)는 Harrison Chase의 2024년 정의를 이어받고, 에이전트를 자동으로 평가하는 파이프라인을 그립니다. 그 파이프라인이 아직 사람에게 넘기는 단계, 그리고 넘기지 않는 단계.
- [독서 노트: Andrew Ng](https://marsdawn.southern-light.dev/ko/reading-notes/andrew-ng-design-patterns/index.md): The Batch의 편지 다섯 편에서 Andrew Ng은 성찰, 도구 사용, 계획, 다중 에이전트 협업을 각각 얼마나 믿을 만하고 예측 가능한지로 순위를 매깁니다 — 그리고 그 순위가 각 패턴의 출력을 얼마나 자세히 볼지에 대해 시사하는 바.
- [템플릿](https://marsdawn.southern-light.dev/ko/templates/index.md): 에이전트가 쓰고 여러분이 읽는 문서를 위한 Markdown 템플릿입니다. 명세서, 순서도, 회의록이 있으며, 각각 에이전트에게 줄 프롬프트가 함께 제공됩니다.
- [명세서 템플릿](https://marsdawn.southern-light.dev/ko/templates/spec/index.md): 요구 사항, Mermaid 흐름도, 인수 기준이 들어 있는 Markdown 명세서 템플릿입니다. 에이전트가 채우고, 여러분은 MarsDawn에서 검토하세요.
- [순서도 템플릿](https://marsdawn.southern-light.dev/ko/templates/flowchart/index.md): Markdown으로 쓰는 Mermaid 순서도 템플릿으로, 다이어그램 아래에 단계를 풀어 씁니다. Mac에서 미리 보고 PDF로 내보내세요.
- [회의록 템플릿](https://marsdawn.southern-light.dev/ko/templates/meeting-notes/index.md): 결정 사항과 담당자가 정해진 실행 항목을 정리하는 Markdown 회의록 템플릿입니다. 에이전트가 쓰고, 여러분은 MarsDawn에서 확인하세요.
- [English](https://marsdawn.southern-light.dev/too-many-markdown-files/index.md): A reading order for a day's worth of agent .md files: what waits on you, what changes code or data, what says it's done, and what you can skip.
- [繁體中文](https://marsdawn.southern-light.dev/zh-hant/too-many-markdown-files/index.md): agent 一天丟來一堆 .md，讀不完？照順序來：先看等你回答的，再看會改程式或資料的，然後是說做完的。附 30 秒分流法和交件格式。
- [简体中文](https://marsdawn.southern-light.dev/zh-hans/too-many-markdown-files/index.md): 代理一天丢来一堆 .md，读不完？按顺序来：先看等你回答的，再看会改代码或数据的，然后是说做完的。附 30 秒分流法和交件格式。
- [日本語](https://marsdawn.southern-light.dev/ja/too-many-markdown-files/index.md): エージェントが 1 日に出す .md を読む順番。あなたの返事を待つもの、コードやデータを変えるもの、完了を告げるもの、そして読まなくていいもの。
- [Deutsch](https://marsdawn.southern-light.dev/de/too-many-markdown-files/index.md): Eine Lesereihenfolge für die .md-Dateien eines Agententags: was auf dich wartet, was Code oder Daten ändert, was sich für erledigt erklärt und was du überspringen kannst.
- [Français](https://marsdawn.southern-light.dev/fr/too-many-markdown-files/index.md): Un ordre de lecture pour une journée de fichiers .md d’agent : ce qui attend votre réponse, ce qui touche au code ou aux données, ce qui se dit terminé, et ce qu’on peut sauter.
- [Español](https://marsdawn.southern-light.dev/es/too-many-markdown-files/index.md): Un orden de lectura para los archivos .md que deja un agente en un día: lo que espera tu respuesta, lo que cambia código o datos, lo que se da por terminado y lo que puedes saltarte.
