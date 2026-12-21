# 한 Mac에서 통과한 테스트가 생각하는 것을 테스트하고 있다는 보장은 없습니다.

바이브 코딩(vibe coding)은 나쁜 것이 아니며, MarsDawn도 에이전트와 함께 만듭니다. 하지만 사람들이 오래 의지하는 소프트웨어는 첫 버전 이후 몇 년에 걸친 유지보수와 보안으로 평가받고, 그 출발점은 변경이 아무것도 망가뜨리지 않았는지 확인하는 일입니다.

**한 테스트가 Mac mini에서는 통과하고 MacBook Air에서는 실패했습니다. 제품에는 문제가 없었습니다. 테스트가 화면의 색상 프로파일을 거쳐 색을 읽고 있었고, Mac mini에서 통과한 것은 운이 좋았을 뿐입니다. 두 번째 기기가 찾아낸 것은 코드가 아니라 테스트의 버그였습니다.**

MarsDawn이 어떤 극단적이거나 악의적인 파일로 테스트되는지만 궁금하다면 '[테스트에 던져 넣는 것들](#inputs)'로 바로 가세요.

## MacBook Air에서만 실패한 테스트

내보내기 엔진의 테스트를 GitHub의 macOS 15 러너에서 전부 돌리면 거의 한 시간이 걸립니다. debug 빌드가 약 32분, release 빌드가 약 25분입니다. 이 시간을 줄이려고 macOS 26 쪽을 우리 MacBook Air로 옮겨 보았습니다([kit #240](https://github.com/redtear1115/mars-dawn-kit/pull/240)).

그곳에서 처음 돌렸을 때 테스트 하나가 실패했습니다. 콜아웃(Note, Tip, Warning)이 들어간 PDF를 내보내고, 각 콜아웃 가장자리의 색 막대가 올바른 색인지, 즉 색 차이가 0.16 미만인지 확인하는 테스트입니다. MacBook Air에서 색 차이는 0.1634, 0.1648, 0.1796이었습니다. Mac mini에서는 같은 커밋, 같은 macOS와 Xcode로 테스트가 통과했습니다.

처음에는 내보내기가 망가졌다고 생각했습니다. 아니었습니다. PDF에는 아무 문제가 없었고, 두 기기에서 달랐던 것은 테스트가 그것을 읽는 방식이었습니다.

이 테스트는 PDF의 각 페이지를 이미지로 바꿔 픽셀을 읽는데, macOS는 그 이미지를 주 디스플레이의 색 공간으로 그립니다. Mac mini는 평범한 외장 모니터에 연결되어 있었고, MacBook Air는 내장 디스플레이를 쓰고 있었습니다. 주황색 한 가지로 채운 이미지를 다시 읽어 보니, (0.784, 0.278, 0.106)이 Mac mini에서는 (0.822, 0.335, 0.179), MacBook Air에서는 (0.782, 0.395, 0.221)로 돌아왔습니다.

중요한 건 여기부터입니다. Mac mini에서도 테스트는 올바른 색을 읽지 못하고 있었습니다. 최대 0.128까지 어긋나 있었고, 0.16 한도 안에 겨우 들어왔을 뿐입니다. 통과한 건 모니터 덕분이지, 막대를 제대로 측정해서가 아니었습니다.

수정([kit #242](https://github.com/redtear1115/mars-dawn-kit/pull/242))은 테스트만 바꿉니다. 페이지를 sRGB로 고정한 색 공간의 이미지에 그리기 때문에 화면이 전혀 끼어들지 않습니다. 이제 두 기기 모두 막대 색을 정확하게 읽습니다. 색 차이는 MacBook Air의 내장 디스플레이에서도, Mac mini에서도 0.0입니다. 풀 리퀘스트의 CI가 통과했고([run 40285279080](https://github.com/redtear1115/mars-dawn-kit/actions/runs/40285279080)), 수정이 MacBook Air 러너 브랜치에 들어간 뒤 그 러너에서도 전체 테스트가 통과했습니다([run 40315907904](https://github.com/redtear1115/mars-dawn-kit/actions/runs/40315907904)). 그다음 일부러 실패시켰습니다. 기대하는 색을 모두 파란색으로 바꾸자 콜아웃 다섯 개 모두에서 빨간불이 들어왔습니다.

알려진 빈틈도 아직 있습니다. Note와 Caution은 색 차이가 약 0.119인 두 주황색을 쓰는데, 0.16 한도 안쪽입니다. 그래서 두 색이 서로 바뀌어도 테스트는 아마 알아차리지 못할 것입니다. 테스트가 완벽한 척하지 않고 이 사실을 기록해 두었습니다.

실패할 수 없는 테스트는 아무것도 지켜 주지 못합니다. 화면의 색상 프로파일처럼 엉뚱한 이유로 실패하는 테스트도 마찬가지입니다. 한 기기에서의 초록불은 테스트가 거기서 통과했다는 뜻일 뿐, 이름에 적힌 것을 측정한다는 뜻은 아닙니다.

## 테스트는 여러 겹의 그물입니다

모든 것을 잡아내는 테스트는 없습니다. 겹마다 그물코가 다른 그물이 있고, 한 그물을 빠져나간 실수는 다음 그물에 걸려야 합니다.

- **기준 PDF:** 내보내기 엔진(오픈 소스인 [mars-dawn-kit](https://github.com/redtear1115/mars-dawn-kit), `marsdawn` 명령도 이것으로 돌아갑니다)으로 샘플 문서를 내보내고, 페이지마다 텍스트를 기록해 둔 사본과 비교합니다. 내용이 조용히 사라지거나 페이지 수가 바뀌는 것을 잡아냅니다.
- **다른 시스템과 빌드:** 엔진은 지원하는 가장 오래된 버전인 macOS 15와, 앱이 출시되는 macOS 26에서 각각 debug와 release 빌드로 돌아갑니다. 앱의 전체 테스트는 네 가지 조합으로 돕니다. 서명한 것과 서명하지 않은 것, 각각 페이월을 끈 것과 켠 것입니다. 오래된 시스템에서만, 또는 고객이 실제로 받는 빌드에서만 망가지는 것을 잡아냅니다.
- **실제 하드웨어:** 앱의 CI는 우리 Mac(Mac mini와 MacBook Air 둘 다)에서 돕니다. 엔진 테스트 일체를 그 MacBook Air에서 시험 실행한 것([kit #240](https://github.com/redtear1115/mars-dawn-kit/pull/240), 아직 열린 실험 초안)이 위의 색상 프로파일 버그를 잡아냈습니다. 두 번째 기기는 특정 기기에서 돌았기 때문에 통과했을 뿐인 테스트를 잡아냅니다.
- **빨간불 대조군:** 앱의 CI에는 일부러 망가뜨린 정리 스크립트 사본 22개와 테스트 실행 스크립트 사본 20개가 있고, 사본마다 안전 검사가 하나씩 빠져 있습니다. 테스트는 그 모두에서 실패해야 합니다. 정리 스크립트는 Mac에서 오래된 빌드와 작업 사본을 지우기 때문에, 검사 하나만 빠져도 엉뚱한 것을 지울 수 있습니다. 망가뜨린 사본이 하나라도 통과하면 망가진 것은 테스트입니다.
- **또 하나의 눈:** kit #242처럼, 병합 전에 다른 에이전트에게 변경을 검증하게 하는 것이 우리의 방식입니다. 사용 흐름에 관련된 변경은 먼저 시나리오 리뷰를 거칩니다. 끝났다고 했지만 끝나지 않은 것, 그리고 동작은 하지만 잘못된 상황에 쓰인 코드를 잡아냅니다.
- **병합은 사람이 합니다.** 모든 변경은 MarsDawn 개발자가 직접 검토하고 병합합니다. 에이전트나 봇은 병합하지 않습니다.

## 테스트에 던져 넣는 것들

그물이 얼마나 쓸모 있는지는 무엇을 던져 넣느냐에 달려 있습니다. 엔진 테스트가 넣는 입력 몇 가지와, 각 테스트가 보장하는 것입니다.

- **아주 큰 파일.** 우리 테스트 기기에서 release 빌드로 재면, 2MB 문서는 1.5초 안에 표시되고, 레이아웃하기에 너무 복잡한 5MB 문서도 1초 안에 일반 텍스트로 열립니다. 16MB가 넘는 것은 아예 파싱하지 않고 텍스트로 보여 줍니다.
- **수십만 줄.** 한 줄에 한 단어씩, 약 3MB에 80만 줄 가까운 문서는 도중에 너무 많다고 판단됩니다. 엔진은 거기서 읽기를 멈추고 일반 텍스트로 표시합니다.
- **닫히지 않는 표시.** 닫는 짝이 없는 블록 시작 표시 1MB, 또는 수만 겹으로 쌓인 블록도 같은 1MB 일반 텍스트의 약 두 배보다 오래 걸리면 안 됩니다. 8단계를 넘는 부분은 더 이상 중첩되지 않습니다.
- **수식.** 잘못된 수식은 페이지를 망가뜨리지 않고 그 자리에 오류를 표시합니다. 10,000자가 넘는 수식은 쓴 그대로 두고, 한 번에 문서의 처음 1,000개까지만 그립니다. 수식 안의 내용이 링크나 이미지, 페이지 마크업이 되는 일은 없습니다.
- **Markdown 속에 숨은 악의적인 HTML.** 스크립트는 제거되어 절대 실행되지 않고, 삽입된 프레임도 페이지에 보이기 전에 제거됩니다. 원격 이미지는 허용하지 않는 한 불러오지 않으며, 허용해도 안전한(HTTPS) 이미지만 불러옵니다. 스크립트 필터를 뺀 대조용 사본도 있어서, 테스트는 그 사본에서 실패해야 합니다.
- **악의적인 테마 파일.** 거부되며, 오류 메시지가 파일 속 숨은 제어 문자나 링크를 그대로 되풀이하지도 않습니다. 16KB가 넘는 테마 파일은 아예 읽지 않습니다.

이 모든 것에는 비용이 듭니다. 엔진 한 번 실행의 제한 시간은 30분에서 45분, 50분, 70분, 지금은 90분까지 늘었습니다. macOS 15는 모든 테스트가 통과했는데도 50분 한도에 두 번 걸린 적이 있고, 나중에는 앞선 단계는 모두 통과한 채 마지막 단계에서 70분에 걸린 적이 있습니다.

## 따라 할 수 있는 네 가지 습관

1. **작성하는 에이전트와 확인하는 에이전트를 나누세요.** 확인하는 쪽에는 작성한 에이전트의 설명은 붙이지 말고 변경 자체와 '완료'의 기준만 주고, 테스트를 직접 돌려 확인하지 않은 것을 말해 달라고 하세요. kit #242에서는 검증한 에이전트가 새 테스트를 통과시키기 전에 MacBook Air에서 예전 테스트를 돌려 실패하는 것을 확인했습니다. 드는 비용은 두 번째 세션의 토큰입니다.
2. **모든 테스트가 한 번은 실패하는 것을 보세요.** 초록불은 확인하는 대상이 정말 잘못됐을 때 같은 테스트가 빨간불로 바뀌는 것을 본 적이 있어야 의미가 있습니다. 그러니 초록불을 믿기 전에, 그 테스트가 지키는 것을 망가뜨려 보고(또는 에이전트에게 맡기고) 빨간불을 확인한 뒤, 되돌려 초록불을 확인하세요. 에이전트는 통과하는 테스트를 잘 씁니다. 바로 그래서 실패하는 모습을 봐야 합니다.
3. **테스트를 두 번째 환경에서 돌리세요.** 두 번째 Mac이 없어도 괜찮습니다. OS 버전 두 개, 또는 debug와 release 빌드로 된 CI 매트릭스면 충분한 출발점입니다. 찾는 것은 우연히 통과하는 테스트입니다.
4. **'테스트가 하나도 돌지 않음'을 실패로 처리하세요.** Python 3.9의 `unittest`는 테스트를 하나도 찾지 못해도 성공으로 끝납니다. 그래서 경로에 오타 하나만 있어도 초록불을 받습니다. 우리 CI는 테스트 수를 읽어 0이면 실패시키고, 종료 코드만이 아니라 요약에 "0 failed"라고 적혀 있는지도 확인합니다. 이 검사는 독립 검증이 우리 CI의 이 빈틈을 찾아낸 뒤에 추가했습니다.

## 짧게 말하면

앱이 바이브 코딩으로 만들어졌는지보다, 누군가 계속 테스트하고 유지보수하는지가 더 중요합니다. 소프트웨어를 고를 때 확인해 볼 만합니다. 어떻게 테스트하는지 밝히고 있는지, 마지막 업데이트는 언제였는지.

속도는 에이전트에게 맡기세요. 확인은 올바른 것을 측정하는 테스트와, 결과를 읽는 사람에게 맡기세요.

## 다음

- 에이전트가 쓴 것을 여전히 사람이 읽어야 하는 이유: [AI가 만든 결과물에 여전히 사람의 읽기가 필요한 이유](/ko/reviewing-ai-output/).
- 에이전트가 돌려준 계획과 보고서를 읽는 방법: [에이전트가 돌려준 결과 읽기](/ko/reading-agent-output/).

## 출처

- 실패한 테스트와 원인: [mars-dawn-kit #241](https://github.com/redtear1115/mars-dawn-kit/issues/241).
- 수정과 독립 검증: [mars-dawn-kit #242](https://github.com/redtear1115/mars-dawn-kit/pull/242).
- MacBook Air에서 CI를 시험 실행한 작업(아직 열린 실험 초안)과 실행 시간: [mars-dawn-kit #240](https://github.com/redtear1115/mars-dawn-kit/pull/240).
- 내보내기 엔진의 CI. 제한 시간이 바뀐 내력은 주석에 있습니다: [ci.yml](https://github.com/redtear1115/mars-dawn-kit/blob/main/.github/workflows/ci.yml).
- 앱 저장소는 비공개입니다. 위의 앱 관련 내용은 앱의 CI 워크플로와 테스트 스크립트에서 가져왔습니다.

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
- [AI 에이전트의 .md가 너무 많을 때, 무엇부터 읽을까](https://marsdawn.southern-light.dev/ko/too-many-markdown-files/index.md): 에이전트가 하루 동안 쏟아낸 .md 파일을 읽는 순서입니다. 내 답을 기다리는 것, 코드나 데이터를 바꾸는 것, 끝났다고 하는 것, 그리고 건너뛰어도 되는 것.
- [AI 에이전트로 레거시 코드 파악하기](https://marsdawn.southern-light.dev/ko/understand-legacy-codebase/index.md): 에이전트가 오래된 코드를 건드리기 전에, Mermaid 순서도를 담은 Markdown 안내서부터 쓰게 하세요. 복사해 쓰는 프롬프트, 예시, 확인하는 방법을 담았습니다.
- [에이전트 설계 패턴](https://marsdawn.southern-light.dev/ko/agent-design-patterns/index.md): Andrew Ng이 설명한 리플렉션, 도구 사용, 계획, 멀티 에이전트 협업과, 각 패턴이 보통 읽을거리로 넘기는 것을 정리했습니다.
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
- [English](https://marsdawn.southern-light.dev/how-we-test/index.md): A test passed on one Mac and failed on another. The product was fine; the test was reading the screen's colours. How we layer our tests, and four habits you can copy.
- [繁體中文](https://marsdawn.southern-light.dev/zh-hant/how-we-test/index.md): 同一個測試，在一台 Mac 通過、在另一台失敗。產品沒壞，是測試讀到了螢幕的色彩。我們怎麼一層一層地測試，以及你也能照做的四個習慣。
- [简体中文](https://marsdawn.southern-light.dev/zh-hans/how-we-test/index.md): 同一个测试，在一台 Mac 上通过，在另一台上失败。产品没坏，是测试读到了屏幕的色彩。我们怎么一层一层地测试，以及你也能照做的四个习惯。
- [日本語](https://marsdawn.southern-light.dev/ja/how-we-test/index.md): あるテストが 1 台の Mac では通り、もう 1 台では失敗しました。製品は壊れておらず、テストが画面の色を読んでいたのです。テストを何層にも重ねるやり方と、まねできる 4 つの習慣。
- [Deutsch](https://marsdawn.southern-light.dev/de/how-we-test/index.md): Ein Test bestand auf einem Mac und schlug auf einem anderen fehl. Das Produkt war in Ordnung; der Test las die Farben des Bildschirms. Wie wir Tests schichten, und vier Gewohnheiten zum Nachmachen.
- [Français](https://marsdawn.southern-light.dev/fr/how-we-test/index.md): Un test passait sur un Mac et échouait sur un autre. Le produit allait bien ; le test lisait les couleurs de l’écran. Comment nous superposons nos tests, et quatre habitudes à reprendre.
- [Español](https://marsdawn.southern-light.dev/es/how-we-test/index.md): Una prueba pasaba en un Mac y fallaba en otro. El producto estaba bien; la prueba leía los colores de la pantalla. Cómo apilamos nuestras pruebas, y cuatro hábitos que puedes copiar.
