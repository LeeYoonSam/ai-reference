# AI 레퍼런스 라이브러리

[English](README.md) | **한국어**

이 저장소는 Claude 와 다른 AI 모델에게 일을 맡기는 방법을 모은 개인 라이브러리다. 이 라이브러리는 영상과 글의 요약을 작은 카드로 바꾼다. 카드 1장에는 원칙 1개와 유통기한이 들어 있다. 사용자가 작업을 시작하면, Claude 가 맞는 카드를 찾아 프롬프트를 추천한다. Claude 는 카드를 쓰지 않은 기본 프롬프트도 항상 함께 낸다. 그래서 사용자는 카드가 아직 도움이 되는지 확인할 수 있다.

<!-- AUTO:stats -->
| 원천 | 카드 | skill | 마지막 가져오기 |
|---|---|---|---|
| 13 | 62 (맡기는 방식 9, 검증과 리뷰 14, 컨텍스트, skill, 작업 이어 가기 10, HR 업무 자동화 사례 4, 답변 포맷 8, 에이전트 환경 6, 지식 베이스 만들기 6, 에이전트 루프 5) | 6 | 2026-12-24 |
<!-- /AUTO:stats -->

## 이 프로젝트가 필요한 이유

AI 모델과 일하는 방법에 대한 조언은 빨리 바뀐다. Claude Code 를 만든 Boris Cherny 는 2026년 1월에 plan mode 로 시작하라고 권했다. 2026년 6월에 Boris 는 새 모델에는 계획 단계가 거의 필요 없다고 말했다. Anthropic 의 Felix Rieseberg 는 좋은 skill 의 유효 기간이 짧다고 말했다. skill 에는 이전 세대 모델에 맞춘 지시가 들어 있기 때문이다.

PDF 를 모아 둔 폴더는 이 문제를 풀지 못한다. 사용자는 PDF 폴더를 빨리 검색할 수 없다. 어떤 조언이 낡았는지도 알 수 없다. 이 프로젝트는 3가지 문제를 푼다.

1. 사용자는 작업에 맞는 레퍼런스를 1분 안에 찾는다.
2. Claude 가 레퍼런스를 사용자의 작업에 맞는 프롬프트로 바꾼다.
3. 라이브러리가 낡은 조언을 스스로 표시한다.

## 설계

전체 설계는 [DESIGN.md](DESIGN.md) 에 있다. 이 절은 그 내용을 요약한다.

### 원칙

- **원천을 지킨다.** 요약은 다시 만들 수 있다. 원천을 잃으면 다시 만들 수도 검증할 수도 없다.
- **카드는 작게 만든다.** 카드 1장에 원칙 1개만 담는다. Claude 는 필요한 카드만 읽는다.
- **모든 카드에 유통기한을 붙인다.** 카드마다 `half_life` 와 `review_by` 필드가 있다.
- **카드를 모델에게 강요하지 않는다.** 추천 프롬프트에 카드 원문을 붙이지 않는다. 낡은 지시가 새 모델을 방해할 수 있기 때문이다.
- **기본 프롬프트와의 비교는 요청할 때 한다.** `/ref 비교 <작업>` 이 카드 없는 기본 프롬프트를 쓰고 두 결과를 비교한다. 기본 프롬프트가 같거나 낫다는 기록이 같은 카드에 2번 쌓이면, 그 카드를 재검토한다.
- **세션 밖에서 채점한다.** 별도 세션이 결과를 검증한다. 결과를 만든 세션은 스스로 채점하지 않는다. `/ref` 의 세션 안 비교는 이 원칙보다 약하다. 같은 세션의 규칙이 양쪽에 실리기 때문이다.
- **빨리 더하고, 쓰임을 보고 고치거나 지운다.** skill, 기능, 지침은 등록 절차 없이 더한다. 고치거나 지울 것은 `/tidy` 가 보여 준다. 공통 skill 에는 절차만 두고, 프로젝트마다 다른 내용은 그 프로젝트에 둔다.

### /ref 의 두 가지 일

`/ref` skill 은 두 가지 일을 한다. Felix 는 고정된 역할과 낡은 skill 이 범용 모델을 제한한다고 경고했다. 두 일은 이 경고에 해당하는 정도가 다르다.

| 일 | 하는 일 | 위험 |
|---|---|---|
| 찾기 | 사용자에게 카드와 원문 링크를 보여 준다. | 낮다. 독자가 사람이다. 카드 원문이 작업 세션에 들어가지 않는다. |
| 추천 | 카드를 근거로 프롬프트를 쓴다. | 중간이다. 프롬프트가 작업 모델에게 간다. 낡은 카드가 낡은 지시를 전할 수 있다. |

추천은 아래 4가지 규칙을 따른다.

1. 프롬프트에 "너는 전문가야" 같은 역할 문장을 넣지 않는다.
2. 프롬프트에는 목표, 이유, 원천 데이터 위치, 검증 방법, 결과물의 모양만 넣는다. 결과물의 모양은 형식 카드를 골랐을 때만 넣는다.
3. Claude 는 프롬프트를 보여 준 뒤 같은 턴에서 그 프롬프트로 작업을 진행한다. 프롬프트만 달라고 하면 프롬프트 뒤에서 멈춘다. 되돌리기 어려운 행동은 세션의 평소 확인 규칙을 그대로 따른다.
4. skill 이 사용한 카드를 기록한다. 기본 프롬프트와의 비교는 `/ref 비교 <작업>` 으로 요청할 때만 한다.

### git 에 넣는 것

git 에는 텍스트만 넣는다. 요약 노트 2개는 markdown 으로 약 60 KB 다. 같은 원천 2개의 원본 PDF, HTML, Word, 이미지, 자막 파일은 약 25 MB 다. 이 파일들은 로컬 `raw/` 폴더에 둔다. git 은 이 폴더를 무시한다.

## 작동 방식

### 구조

라이브러리는 3층으로 되어 있다. 이 구조는 Andrej Karpathy 의 "LLM wiki" 패턴을 따른다.

```mermaid
flowchart TB
  subgraph local["로컬 전용, git 에 없음"]
    RAW["raw/: PDF, HTML, 자막, 이미지"]
  end
  subgraph repo["git 에 있음"]
    NOTES["notes/: 원천 1개당 요약 노트 1개"]
    CARDS["cards/: 파일 1개에 원칙 1개"]
    INDEX["index.md: 카드마다 1줄"]
  end
  RAW -->|"scripts/html2md.py"| NOTES
  NOTES -->|"Claude 가 카드를 쓴다"| CARDS
  CARDS --> INDEX
  INDEX -->|"/ref 가 먼저 읽는다"| CLAUDE["Claude Code"]
```

Claude 는 `index.md` 를 먼저 읽고 맞는 카드만 연다. 카드는 Claude 가 열기 전까지 컨텍스트를 쓰지 않는다. 원천 약 100개까지는 검색 서버 없이 이 index 로 충분하다.

### 가져오기 흐름

새 원천은 9단계를 거쳐 라이브러리에 들어간다. 사용자는 처음 3단계를 한다. Claude 가 나머지를 한다.

```mermaid
flowchart LR
  U["사용자"] -->|"/aside 링크"| A["/aside skill"]
  A -->|"클립보드의 프롬프트"| AS["Aside 브라우저"]
  AS -->|"HTML, PDF, 자막, 메타데이터"| SES["Aside 세션 폴더"]
  U -->|"말하기: 가져와줘"| C["Claude Code"]
  SES --> C
  C --> RAW["raw/"]
  RAW --> N["notes/"]
  N --> K["cards/"]
  K --> I["index.md"]
  C --> L["log.md"]
```

1. 사용자가 Claude Code 에 `/aside <링크>` 를 입력한다. Claude 가 Aside 요청 프롬프트를 만들고 클립보드에 복사한다.
2. 사용자가 프롬프트를 Aside 에 붙여 넣는다. Aside 가 영상을 요약하고 문서 ID 이름으로 파일을 저장한다.
3. 사용자가 Claude 에게 "가져와줘" 라고 말한다.
4. Claude 가 Aside 파일을 `raw/<slug>/` 로 복사한다.
5. Claude 가 `scripts/html2md.py` 로 HTML 을 요약 노트 초안으로 바꾼다.
6. Claude 가 링크 수와 이미지 수를 Aside 가 보고한 수와 비교한다.
7. Claude 가 요약 노트를 표준 형식으로 정리한다.
8. Claude 가 요약 노트에서 카드를 만든다.
9. 카드를 쓰지 않은 별도 세션이 카드의 근거를 원문과 대조한다. Claude 가 지적받은 줄을 고친다.
10. Claude 가 카드를 `index.md` 에 더한다. 활성 카드가 100장을 넘으면 내릴 카드를 사용자에게 묻는다.
11. Claude 가 `log.md` 에 `ingested` 줄과 `verified` 줄을 더한다.

Aside 가 끝나면 파일을 바로 가져온다. Aside 에서 작업을 지우면, 그 세션 폴더도 함께 지워지기 때문이다.

### 추천 흐름

```mermaid
sequenceDiagram
  participant U as 사용자
  participant R as /ref skill
  participant L as index.md 와 카드
  participant S as 새 서브에이전트
  U->>R: /ref 작업 설명
  R->>L: index 의 카드를 모두 채점하고 커트라인을 넘은 카드를 최대 10장 고른다
  R-->>U: 추천 프롬프트, 카드 ID
  R->>L: log.md 에 recommend 줄을 더한다
  R-->>U: 그 프롬프트로 진행한 작업의 결과
  U->>R: /ref 비교 작업 설명
  R->>S: 기본 프롬프트를 쓰고, 프롬프트를 각각 서브에이전트로 실행하고 가린 채 판정한다
  R-->>U: 두 결과와 판정
  R->>L: log.md 에 compare 줄을 더한다
```

같은 카드가 "기본 승" 이나 "무승부" 에 2번 나오면, `/ref` 가 그 카드의 `status` 를 `needs-review` 로 바꿀지 묻는다.

## 저장소 구조

<!-- AUTO:layout -->
| 경로 | 설명 |
|---|---|
| `README.md` | 프로젝트 안내서(영어). AUTO 블록은 자동 생성된다. |
| `README.ko.md` | 프로젝트 안내서(한국어). |
| `DESIGN.md` | 설계 문서. 모든 규칙의 원본이다. |
| `CLAUDE.md` | Claude 가 이 저장소의 모든 세션에서 따르는 규칙. |
| `index.md` | 카드마다 1줄. Claude 가 가장 먼저 읽는다. |
| `log.md` | 추가만 하는 작업 기록(requested, ingested, verified, researched, recommend, refine, compare, plan-check, verify, feed-check). |
| `notes/` | 표준 형식 요약 노트. 원천 1개당 1개. |
| `cards/` | 카드. 파일 1개에 원칙, 패턴, 프롬프트, 사례 중 1개. |
| `templates/` | /aside 가 쓰는 Aside 요청 템플릿. |
| `scripts/` | 변환, 문서 자동화, 설치, 피드 확인 스크립트. |
| `research/` | 설계의 근거가 된 딥리서치 노트와 보고서. |
| `.claude/` | Claude Code skill 과 에이전트. 아래 skill 표에 목록이 있다. |
| `.githooks/` | git hook. pre-commit 이 문서를 다시 만들고 검사한다. |
| `.github/` | GitHub 에서 문서 검사를 실행하는 CI workflow. |
| `.gitignore` | raw/ 와 site/ 를 git 에서 제외한다. |
| `.gitattributes` | 두 기기가 더한 log.md 줄을 병합할 때 양쪽을 모두 살리게 한다. |
| `raw/` | 로컬 전용. 원본 PDF, HTML, 자막, 이미지. git 에 없다. |
<!-- /AUTO:layout -->

## 설치

### 필요한 도구

| 도구 | 용도 | 필수 여부 |
|---|---|---|
| macOS | `/aside` 의 `pbcopy`, Aside 세션 경로 | 필수 |
| Git | 버전 관리와 문서 hook | 필수 |
| [Claude Code](https://code.claude.com) | `/ref`, `/aside`, 가져오기, 카드 작성 | 필수 |
| Python 3.11 이상 | `scripts/update_docs.py` | 필수 |
| [uv](https://docs.astral.sh/uv/) | `scripts/html2md.py` 와 그 패키지 | 필수 |
| [Aside](https://docs.aside.com) | 스크린샷이 있는 영상 요약 | 새 원천을 넣을 때 |
| [Obsidian](https://obsidian.md) | 이미지와 함께 노트와 카드 보기 | 선택 |

### 설치 절차

1. 저장소를 clone 한다.

   ```bash
   git clone git@github.com:LeeYoonSam/ai-reference.git ~/Documents/ai-reference
   cd ~/Documents/ai-reference
   ```

2. 설치 스크립트를 실행한다. 스크립트는 공통 skill 과 에이전트를 개인 Claude 폴더에 연결하고 git hook 을 켠다. pre-commit hook 이 README 파일을 최신 상태로 유지한다.

   ```bash
   python3 scripts/install.py
   ```

3. 문서와 라이브러리를 검사한다.

   ```bash
   python3 scripts/update_docs.py --check
   ```

4. `raw/` 는 준비하지 않아도 된다. 원천은 가져온 기기에만 남는다. `raw/` 가 없어도 skill 과 노트의 글은 그대로 동작한다. 노트의 이미지는 보이지 않는다. 카드를 원문과 다시 대조할 때는 카드의 원문 링크를 연다.
5. 아무 프로젝트에서나 Claude Code 새 세션을 열고 `/ref` 를 입력한다. `/aside` 는 이 저장소 폴더에서 연 세션에서만 쓴다.

clone 경로는 어디든 된다. `/ref` 는 자기 파일이 들어 있는 저장소를 스스로 찾는다.

### 다른 저장소에서 skill 쓰기

설치 스크립트가 `.claude/skills/` 의 skill 과 `.claude/agents/` 의 에이전트를 모두 `~/.claude` 에 연결한다. 이 저장소에서만 쓰는 `aside`, `verify`, `run-*` 는 뺀다. skill 을 더하려면 폴더를 만들고 스크립트를 실행한다. 지우려면 폴더를 지우고 스크립트를 다시 실행한다. 다른 저장소의 링크는 그대로 둔다. 링크는 복사본이 아니다. 그래서 이 저장소에서 `git pull` 하면 모든 프로젝트가 다음 세션부터 새 카드를 본다. 기기가 여러 대면 기기마다 clone 하고 스크립트를 1번 실행한다.

```bash
python3 scripts/install.py --check        # 상태 확인
python3 scripts/install.py --sync         # log.md 만 커밋하고 pull, push
python3 scripts/install.py --raw <폴더>   # 선택 사항. raw/ 를 클라우드 드라이브 폴더로 연결
python3 scripts/install.py --remove       # 링크 삭제
```

skill 과 에이전트는 `log.md` 에 사용 기록을 더하고 커밋하지 않는다. 기기를 바꾸기 전과 후에 `--sync` 를 실행한다. git 이 두 기기의 줄을 모두 살린다. `--sync` 는 카드와 문서의 변경을 커밋하지 않는다.

macOS 에서 확인했다. Windows 는 지원하지 않는다. `--raw` 는 모든 기기에서 원천 파일이 필요할 때만 쓴다. `raw/` 에 파일이 이미 있으면 스크립트는 연결하지 않고 옮기는 명령을 보여 준다. 실제 기기 2대의 `--sync` 와 `--raw` 링크는 아직 시험하지 않았다.

## 사용법

### 카드 찾기

```text
/ref verification 카드 찾아줘
/ref 검증 관련 카드 보여줘
```

`/ref` 의 기본은 프롬프트 추천이다. 카드를 찾거나 보여 달라는 말이 있을 때만 카드 목록을 보여 준다. `/ref 찾기 검증` 처럼 `찾기` 로 시작해도 된다. 답의 첫 줄에 고른 모드가 나온다.

Claude 는 `index.md` 맨 위의 "어디서 시작하나" 지도를 먼저 읽는다. Claude 가 카드를 최대 5장 보여 준다. 카드마다 제목, 요약, 원문 링크, 재검토일이 나온다. 맞는 카드가 없으면 Claude 는 라이브러리에 없다고 말하고 조언을 지어내지 않는다. `review_by` 가 지난 카드에는 "재검증 필요" 가 붙는다.

### 프롬프트 추천 받기

하려는 작업을 그대로 적는다. `추천` 낱말은 붙이지 않아도 된다. 낱말 몇 개만 적으면 Claude 가 하려는 작업을 1번 묻는다. 이미 쓴 프롬프트 초안을 붙여 넣어도 된다. 그러면 Claude 는 초안의 목표와 제약을 그대로 두고, 바뀐 곳을 카드 ID 와 함께 알린다.

```text
/ref 신규 입사자 3개월 내 퇴사 원인을 분석해서 피플팀 회의 자료를 만들고 싶다
```

Claude 는 3가지를 돌려준다.

1. 추천 프롬프트. Claude 는 작업을 측면 5개(맡기기, 컨텍스트, 검증, 결과물 형식, 작업 영역)를 틀로 삼아 index 의 카드를 하나도 빼지 않고 채점한다. 축은 영향(0~2)과 구체성(0~1)이고, 영향 2 인 카드만 쓴다. 전체는 10장 이하다. 맨 위의 지도는 점수에 들어가지 않는다.
2. 사용한 카드의 ID 와 측면 이름, 그리고 아깝게 뺀 카드 3장 이하. 넣으라고 하면 넣는다.
3. 작업의 결과. Claude 는 같은 턴에서 추천 프롬프트로 작업을 진행한다.

작업 없이 프롬프트만 받으려면 요청에 `프롬프트만 줘` 라고 쓴다.

skill 이 `log.md` 에 카드 ID 가 든 `recommend` 줄을 더한다. 사용자가 쓸 필요는 없다.

프롬프트만 받은 뒤 같은 세션에서 조건이나 프롬프트를 더 말하면, Claude 는 `/ref` 를 다시 부르지 않아도 추천 프롬프트를 고친다. 고친 프롬프트 전체와 바뀐 곳을 보여 주고, `log.md` 에 `refine` 줄을 더한다. 작업의 종류가 바뀌었을 때만 카드를 다시 고른다.

비교하려면 `/ref 비교 <작업>` 을 부른다. skill 이 추천 프롬프트와 카드 없는 기본 프롬프트를 쓰고, 각각 새 서브에이전트로 실행한다. 판정 서브에이전트 2개가 어느 프롬프트가 카드를 썼는지 모르는 채로 판정한다. 둘은 두 결과를 서로 다른 순서로 본다. 두 판정이 다르면 무승부다. 사용자가 판정을 확정하면 skill 이 `log.md` 에 `compare` 줄을 더한다. 이 비교는 결과물이 계획이나 초안 같은 글 1개인 작업에만 쓴다. 사용자가 추천 프롬프트와 자기가 쓴 프롬프트를 새 세션에서 직접 실행했으면 `/ref 비교 결과 추천 승` 처럼 알린다. skill 이 기록한다.

`/ref` 는 사용자가 입력할 때만 동작한다. Claude 가 스스로 시작하지 않는다. 설치 스크립트를 실행했으면 모든 프로젝트에서 `/ref` 를 쓸 수 있다. `/aside` 는 이 저장소 폴더에서 연 세션에서만 쓴다. 설치 스크립트가 `/aside` 를 연결하지 않기 때문이다.

### 계획 점검과 결과 검증

```text
/plan-check
/plan-check docs/plan.md
```

`/plan-check` 는 계획이나 위임 프롬프트를 카드에 비춰 빠진 것을 최대 5개 짚는다. 지적마다 근거 카드 ID 가 붙는다. 계획을 대신 고쳐 쓰지 않는다. 사용자가 반영할 번호를 고르면 skill 이 `log.md` 에 `plan-check` 줄을 더한다.

`ref-verifier` 는 검증 에이전트다. 끝난 작업의 보고를 새 컨텍스트에서 파일, 실행 기록, 원문과 대조한다. 틀린 주장과 확인하지 못한 주장만 돌려준다. 파일을 고치지 않는다. Claude 에게 "ref-verifier 로 검증해줘" 라고 하면 된다. Claude 가 작업을 끝냈다고 보고하기 전에 스스로 부를 수도 있다. 에이전트가 `log.md` 에 `verify` 줄을 더한다.

### 프로젝트 준비와 skill 정리

```text
/project-setup
/tidy
/tidy ref
```

`/project-setup` 은 개인 저장소에서 Claude 가 짐작하던 것을 적어 둔다. 제품 원칙과 위협 모델, 마무리 순서(검사, 커밋, push, 배포), 앱을 끝까지 실행해 보는 방법이다. 이미 있는 문서는 새로 쓰지 않고 가리킨다. 쓰기 전에 파일 목록을 보여 주고 묻는다. 팀 저장소에서는 점검 결과만 보여 준다.

`/tidy` 는 개인 skill 과 에이전트가 얼마나 쓰였는지 세고, 호출 직후 사용자가 한 말을 읽는다. 유지, 수정, 숨기기, 제거의 후보를 근거와 함께 낸다. 사용자가 고른 것만 바꾼다. 기록이 완전하지 않으므로 횟수가 적다는 것만으로 지우지 않는다.

둘 다 사용자가 입력할 때만 동작한다.

### 새 영상이나 글 넣기

1. Claude Code 에 `/aside https://www.youtube.com/watch?v=<id>` 를 입력한다.
2. 클립보드의 프롬프트를 Aside 에 붙여 넣는다.
3. Aside 가 끝나면 Claude 에게 "가져와줘" 라고 말한다.
4. Claude 가 만든 노트와 카드를 검토한다.
5. Claude 에게 커밋을 요청한다.

라이브러리에 같은 문서 ID 가 있으면 `/aside` 는 멈춘다. 글 링크용 템플릿은 아직 없다. 그래서 스크린샷이 필요 없는 글을 Claude 가 직접 가져올 수 있다.

### 로컬에서 보기

| 보려는 것 | 방법 |
|---|---|
| Aside 원본 모양 | `raw/<slug>/original.html` 이나 `original.pdf` 를 연다. HTML 은 이미지를 안에 담은 단일 파일이다. |
| 라이브러리 전체 | 저장소 폴더를 Obsidian vault 로 연다. |

노트의 이미지는 `raw/` 를 가리키는 상대 경로를 쓴다. 이미지는 Obsidian 에서 보인다. GitHub 웹사이트에서는 보이지 않는다.

### 라이브러리를 최신으로 유지하기

1. 카드마다 `half_life` 와 `review_by` 가 있다. `short` 는 3개월이다. `medium` 과 `long` 은 12개월이다.
2. 주력 모델을 바꾸면, `short` 카드를 카드 적용 프롬프트와 기본 프롬프트로 다시 비교한다. 기본 프롬프트가 같거나 나으면 카드의 `status` 를 `retired` 로 바꾼다. 파일은 지우지 않는다.
3. 바뀐 것을 확인하고 싶을 때 Claude 에게 "피드 확인해줘" 라고 한다. Claude 가 `python3 scripts/check_feeds.py` 로 Claude Code 변경 이력과 Claude Platform 릴리스 노트의 새 항목을 읽고, 영향받는 카드를 `needs-review` 로 바꿀지 묻는다. 항목은 쌓지 않는다. 정한 주기와 알림은 없다. 절차는 [DESIGN.md](DESIGN.md) 12.4절이다.
4. 그 밖의 새 자료는 사용자가 발견할 때 `/aside` 로 넣는다.
5. 요약 채널은 새 자료를 발견하는 데만 쓴다. 카드는 원래 발언자나 원문을 인용한다.

### 언제 무엇을 하나

| 언제 | 무엇을 하나 |
|---|---|
| 일을 맡기기 전 | `/ref <작업 설명>` 을 입력한다. 계획이 이미 있으면 `/plan-check` 를 입력한다. |
| 작업이 끝났을 때 | Claude 에게 "ref-verifier 로 검증해줘" 라고 한다. |
| 기기를 바꾸기 전과 후 | `python3 scripts/install.py --sync` 를 실행한다. |
| Claude Code 나 모델의 변경을 확인하고 싶을 때 | Claude 에게 "피드 확인해줘" 라고 한다. |
| 검사가 `review_by` 경고를 낼 때 | Claude 에게 그 카드를 원문과 다시 대조해 달라고 한다. 여전히 맞으면 Claude 가 `valid_as_of` 와 `review_by` 를 옮긴다. 틀리면 `status` 를 `deprecated` 로 바꾼다. |
| `/ref` 가 `needs-review` 를 제안할 때 | 동의하면 카드가 재검토 상태가 된다. 위와 같이 원문과 다시 대조한다. |
| 활성 카드가 100장을 넘을 때 | 검사가 실패한다. 새 카드 1장마다 기존 카드 1장을 `retired` 나 `deprecated` 로 바꾼다. 후보는 검사가 나열한다. 2026-12-16 이후 추천이 10번 이상 있었는데 한 번도 쓰이지 않은 카드다. |
| skill 이나 지침이 쌓였을 때 | `/tidy` 를 입력한다. Claude 가 고치거나 숨기거나 지울 후보를 근거와 함께 보여 준다. 사용자가 고른다. |
| 개인 저장소에서 Claude 를 쓰기 시작할 때 | 그 저장소에서 `/project-setup` 을 입력한다. |
| 주력 모델을 바꾼 날, 분기마다 | `short` 카드를 다시 비교한다. `/doctor prompt-audit` 로 낡은 지시를 찾는다. |

검사의 경고는 커밋할 때만 보인다. 피드 확인, `/tidy`, 분기 작업은 알려 주는 장치가 없다.

## 카드 형식

모든 카드는 YAML frontmatter 가 있는 markdown 파일이다. 전체 형식은 [DESIGN.md](DESIGN.md) 9.2절에 있다.

```yaml
---
id: grade-outside-session
title: 만든 세션이 아니라 바깥에서 채점한다
type: principle          # principle, pattern, prompt, case, anti-pattern 중 1개
scope: agent-task        # agent-task, api-output, both 중 1개
tags: [verification, review]
source_note: notes/2026-10-26_agentos_delegate-to-claude.md
source_url: "https://www.youtube.com/watch?v=D-SVFneJ_Nk"
author: Felix Rieseberg (Anthropic)
tier: T1                 # T1 빌더, T2 실무자. T3 요약 채널만으로는 카드를 만들지 않는다
source_date: 2026-10-20
valid_as_of: 2026-10-29
model_context: Claude Opus 5.5, Claude Code v2.1
half_life: medium        # short, medium, long 중 1개
review_by: 2027-10-29
status: active           # active, needs-review, deprecated, retired 중 1개
superseded_by:
---
```

본문에는 섹션이 최대 5개 있다. 원칙, 언제 쓰나, 프롬프트 문장, 근거, 지난 방식이다. 내용이 없는 섹션은 카드에서 뺀다.

## 문서 자동화

README 파일은 저장소의 내용으로 스스로 갱신된다. 사용자는 숫자, 표, 폴더 목록을 직접 고칠 필요가 없다.

### 자동으로 만드는 부분

`scripts/update_docs.py` 가 두 README 파일의 AUTO 블록 6개를 채운다.

| 블록 | 원본 |
|---|---|
| `stats` | 노트, 카드, skill 의 수와 `log.md` 의 마지막 `ingested` 날짜 |
| `layout` | 최상위 항목. 설명은 스크립트의 `LAYOUT` 표에서 가져온다. |
| `sources` | `notes/` 의 모든 파일의 frontmatter |
| `cards` | `cards/` 의 모든 파일의 frontmatter |
| `skills` | `.claude/skills/` 의 모든 `SKILL.md` 의 frontmatter |
| `scripts` | `scripts/` 의 모든 스크립트의 두 줄 docstring |

각 블록은 `<!-- AUTO:name -->` 과 `<!-- /AUTO:name -->` 사이에 있다. 표시 안쪽을 손으로 고치지 않는다. 다음 실행이 덮어쓰기 때문이다.

### 실행 시점

```mermaid
flowchart LR
  E["사용자나 Claude 가 파일을 바꾼다"] --> C["git commit"]
  C --> H[".githooks/pre-commit"]
  H --> G["update_docs.py 가 AUTO 블록을 다시 쓴다"]
  G --> S["README 파일을 stage 한다"]
  S --> K["update_docs.py --check"]
  K -->|"통과"| OK["커밋이 완료된다"]
  K -->|"실패"| STOP["이유와 함께 커밋이 멈춘다"]
  OK --> P["git push"]
  P --> CI["GitHub Actions: docs-check"]
```

- **커밋할 때마다** pre-commit hook 이 AUTO 블록을 다시 만들고 README 파일을 stage 한다. 사용자가 손으로 고치고 stage 하지 않은 README 는 건너뛴다.
- **push 와 pull request 마다** `docs-check` workflow 가 GitHub 에서 같은 검사를 실행한다.

검사는 아래 경우에 실패한다.

1. AUTO 블록이 최신이 아니다.
2. `README.md` 와 `README.ko.md` 의 머리글 구조가 다르다. 이 검사가 번역 누락을 잡는다.
3. 최상위 파일이나 폴더에 `LAYOUT` 표의 설명이 없다.
4. 카드 파일이 `index.md` 에 없다. 또는 `index.md` 가 없는 파일을 가리킨다.
5. 스크립트 docstring 에 영어 첫 줄이나 한국어 둘째 줄이 없다.
6. 카드가 카드 형식을 어긴다. frontmatter 키 누락, 잘못된 값, 빈 섹션, 근거 섹션에 링크 없음, 프롬프트 블록의 역할 문장, 없는 카드를 가리키는 참조, 100장을 넘는 활성 카드가 해당한다.
7. `index.md` 에 "어디서 시작하나" 지도가 없다. 또는 지도가 없는 카드를 가리킨다.
8. `CLAUDE.md` 가 카드를 `@` 로 import 한다. 또는 git 이 `raw/` 의 파일을 추적한다.

검사는 `review_by` 가 지난 카드를 경고로 출력한다. 경고는 커밋을 막지 않는다.

6~8번은 산문 규칙을 결정적 검사로 옮긴 것이다. [DESIGN.md](DESIGN.md) 18절이 규칙과 강제 수단을 나열한다.

### 손으로 쓰는 부분

이 절 같은 서술 부분은 사람이나 Claude 가 써야 한다. 커밋이 설계나 구현 파일을 바꾸고 README 파일을 바꾸지 않으면, hook 이 확인 알림을 출력한다. `CLAUDE.md` 는 Claude 에게 두 언어를 함께 고치라고 지시한다.

## 목록

이 절은 자동으로 만든다. 이 절은 항상 저장소와 일치한다.

### 원천

<!-- AUTO:sources -->
| 게시일 | 채널 | 제목 | 문서 ID | 카드 수 |
|---|---|---|---|---|
| 2026-05-28 | Anthropic | [동적 워크플로우: 발표 글과 공식 문서](notes/2026-05-28_anthropic_dynamic-workflows.md) | `web-claude-code-dynamic-workflows` | 1 |
| 2026-06-02 | Anthropic | [A harness for every task: 동적 워크플로우의 패턴과 쓰지 않을 때](notes/2026-06-02_anthropic_harness-for-every-task.md) | `web-anthropic-harness-for-every-task` | 2 |
| 2026-09-26 | 실밸개발자 | [코드 리뷰가 병목이 되는 이유: AI 코드 리뷰 워크플로](notes/2026-09-26_svdev_ai-code-review.md) | `yt-Be5b6D1IoLI` | 4 |
| 2026-10-26 | AgentOS | [클로드에게 일을 맡기는 법](notes/2026-10-26_agentos_delegate-to-claude.md) | `yt-gV0CtvIX5zk` | 12 |
| 2026-10-28 | 원티드 | [HR AI 에이전트 실무 레퍼런스](notes/2026-10-28_wanted_hr-ai-agent-ep03.md) | `yt-IrK71LslbFQ` | 5 |
| 2026-11-06 | Anthropic | [Knowledge wiki with a dynamic workflow: 출처와 충돌을 지키는 지식 위키](notes/2026-11-06_anthropic_knowledge-wiki.md) | `web-github.com-knowledge-wiki` | 7 |
| 2026-11-14 | AI Engineer | [All Code Is Slop (Except Mine): 신뢰 기반 에이전트 환경](notes/2026-11-14_ai-engineer_all-code-is-slop.md) | `yt-O_zcc6Xl12g` | 8 |
| 2026-11-16 | Anthropic | [How the Claude Code team thinks about verification: 투자할 테스트 3가지와 검증기를 정직하게 두는 법](notes/2026-11-16_anthropic_claude-code-verification.md) | `web-anthropic-claude-code-verification` | 2 |
| 2026-12-03 | Anthropic | [Harness Audit: 옛 모델에 맞춰 쓴 하네스 코드를 찾는 절차](notes/2026-12-03_anthropic_harness-audit.md) | `web-claude-code-harness-audit` | 1 |
| 2026-12-08 | Anthropic | [Our PRs doubled every 45 days: 사람이 볼 변경을 결과 데이터로 정한 과정](notes/2026-12-08_anthropic_prs-doubled-code-review.md) | `web-anthropic-prs-doubled-code-review` | 1 |
| 2026-12-08 | Anthropic | [Unhobbling agent harnesses: 지금 모델의 발목을 잡는 하네스 안티패턴](notes/2026-12-08_anthropic_unhobbling-agent-harnesses.md) | `web-anthropic-unhobbling-agent-harnesses` | 2 |
| 2026-12-14 | jonathannen.com | [Principles of Loop Engineering: 에이전트 루프를 만들고 시험할 때의 원칙 9개](notes/2026-12-14_jonathannen_loop-engineering.md) | `web-jonathannen-loop-engineering` | 4 |
| 2026-12-23 | X @bcherny | [How I use Claude Code today: Claude Code 를 만든 사람의 사용법 12개](notes/2026-12-23_boris-cherny_how-i-use-claude-code.md) | `x-bcherny-how-i-use-claude-code` | 5 |
<!-- /AUTO:sources -->

### 카드

<!-- AUTO:cards -->
**맡기는 방식**

| 제목 | 유형 | 반감기 | 재검토일 |
|---|---|---|---|
| [맡기기 전에 깊이 프롬프트의 4가지 질문을 먼저 묻는다](cards/delegation/deeper-not-bigger.md) | prompt | medium | 2027-10-29 |
| [작업을 하나씩 집어 주지 말고 목표로 맡긴다](cards/delegation/delegate-goal-not-task.md) | principle | medium | 2027-10-29 |
| [워크플로우를 맡길 때 모양과 멈춤 조건을 프롬프트에 적는다](cards/delegation/name-workflow-shape-and-stop-condition.md) | pattern | short | 2027-03-11 |
| [과제를 명사가 아니라 동사로 다시 정의하고 다른 분야의 방법을 끌어온다](cards/delegation/nouns-to-verbs.md) | pattern | medium | 2027-10-29 |
| [최적화는 목표 숫자를 주고 닿을 때까지 재고 고치게 한다](cards/delegation/numeric-target-keep-iterating.md) | prompt | short | 2027-03-24 |
| [역할을 씌우면 말투만 바뀐다. 전문가의 방법과 도구를 쓰게 한다](cards/delegation/role-sentence-roleplay-trap.md) | anti-pattern | short | 2027-01-29 |
| [목표는 일부러 터무니없이 높게 잡고 해 볼 만하다고 말해 준다](cards/delegation/set-absurd-goal.md) | pattern | short | 2027-01-29 |
| [워크플로우는 한 컨텍스트가 무너질 작업에만 쓴다. 보통 작업에는 쓰지 않는다](cards/delegation/workflow-only-when-one-context-breaks.md) | principle | medium | 2027-12-11 |
| [큰 워크플로우는 작은 조각으로 먼저 돌리고 크기와 예산을 프롬프트에 적는다](cards/delegation/workflow-small-slice-and-budget-first.md) | pattern | short | 2027-03-11 |

**검증과 리뷰**

| 제목 | 유형 | 반감기 | 재검토일 |
|---|---|---|---|
| [적대적 리뷰 여러 개를 돌리고 판사 Claude 가 타당한 비판만 거른다](cards/verification/adversarial-review-with-judge.md) | pattern | medium | 2027-10-29 |
| [자동 승인은 드라이런으로 시작한다. 표시만 하고 데이터가 쌓인 뒤에 켠다](cards/verification/automerge-starts-as-dry-run.md) | pattern | medium | 2027-12-04 |
| [검사는 판정받는 변경이 고칠 수 없는 곳에 둔다](cards/verification/check-lives-outside-the-change.md) | principle | medium | 2027-12-11 |
| [에이전트의 보고가 아니라 실행 기록을 확인한다](cards/verification/check-what-ran-not-what-was-described.md) | principle | medium | 2027-12-04 |
| [작성한 모델과 다른 모델에게 리뷰를 맡긴다](cards/verification/cross-model-review.md) | pattern | short | 2027-03-04 |
| [팩트 체크는 1차 자료를 찾고 그 자료의 신뢰성까지 확인하게 한다](cards/verification/fact-check-primary-sources.md) | prompt | medium | 2027-10-29 |
| [만든 세션이 아니라 바깥에서 채점한다](cards/verification/grade-outside-session.md) | principle | medium | 2027-10-29 |
| [리뷰어와 위험 분류기는 리뷰 코멘트가 아니라 실제 사고와 revert 로 채점한다](cards/verification/grade-reviewer-against-real-outcomes.md) | pattern | medium | 2027-12-11 |
| [리뷰에서 코드 대신 검증 아티팩트를 본다. 에이전트가 직접 실행한 증거를 받는다](cards/verification/review-verification-artifacts.md) | pattern | medium | 2027-12-04 |
| [리스크 등급으로 사람이 볼 변경을 고른다. 사람은 판단을 보고 AI 는 패턴을 본다](cards/verification/risk-tier-decides-human-review.md) | pattern | medium | 2027-12-04 |
| [PR 전 셀프 리뷰가 기본적인 것을 잡고, PR 후 리뷰는 무거운 분석만 한다](cards/verification/self-review-before-pr-then-ci-review.md) | pattern | medium | 2027-12-04 |
| [넘기기 불안하면 내 피드백과 Claude 의 피드백을 나란히 비교한다](cards/verification/side-by-side-with-claude.md) | pattern | medium | 2027-10-29 |
| [리뷰어를 더 쌓기 전에 1차 리뷰어를 조율하고, 라운드는 앞 라운드 위에 쌓는다](cards/verification/tune-one-reviewer-before-stacking.md) | pattern | medium | 2027-12-11 |
| [저장소마다 끝까지 실행해 보는 방법을 verify skill 로 적어 둔다](cards/verification/verify-skill-in-each-repo.md) | pattern | medium | 2027-12-24 |

**컨텍스트, skill, 작업 이어 가기**

| 제목 | 유형 | 반감기 | 재검토일 |
|---|---|---|---|
| [옛 모델의 빈틈을 메우던 문장을 프롬프트에서 뺀다. 재확인 의식, 부스터, 추론 지시, 의무 위임이다](cards/context/drop-patches-for-gaps-model-no-longer-has.md) | anti-pattern | short | 2027-03-11 |
| [작업 정리 문서와 다음 프롬프트로 세션을 이어 간다](cards/context/end-of-day-handoff-doc.md) | pattern | short | 2027-01-29 |
| [기능 지도를 만들어 에이전트와 같은 이름으로 말한다](cards/context/feature-map-shared-vocabulary.md) | pattern | medium | 2027-12-04 |
| [내가 준 피드백을 모아 규칙 목록으로 바꾸고 리뷰 입력으로 쓴다](cards/context/feedback-to-rules.md) | pattern | medium | 2027-10-29 |
| [하네스의 가드마다 어느 모델의 어떤 실패 때문에 넣었는지 묻고, 제거는 하나씩 잰다](cards/context/harness-guard-is-per-model.md) | principle | medium | 2027-12-04 |
| [골라 준 요약 대신 원본 데이터와 컴퓨터를 열어 준다](cards/context/open-raw-data-and-computer.md) | principle | medium | 2027-10-29 |
| [제품 원칙, 디자인 원칙, 위협 모델을 저장소에 문서로 둔다](cards/context/principles-and-threat-model-in-repo.md) | pattern | medium | 2027-12-24 |
| [실제 시간과 토큰 한도를 보여 주고 빨리 끝낼지 다 쓸지 말한다. 너무 작은 예산은 일을 일찍 멈추게 할 수 있다](cards/context/show-real-limits-avoid-undersized-budgets.md) | pattern | short | 2027-03-11 |
| [스킬은 금방 낡는다. 스킬 없는 기본 프롬프트와 비교한다](cards/context/skill-half-life-try-plain-prompt.md) | principle | short | 2027-01-29 |
| [틀린 판단을 보면 어떤 컨텍스트가 있었어야 했는지 묻고 그 도구를 준다](cards/context/wrong-call-means-missing-context.md) | principle | medium | 2027-12-24 |

**HR 업무 자동화 사례**

| 제목 | 유형 | 반감기 | 재검토일 |
|---|---|---|---|
| [조직 목표와 개인 이력을 함께 주고 목표 후보를 제안받는다](cards/hr-automation/context-based-goal-suggestion.md) | case | medium | 2027-10-29 |
| [설문 폼을 공감하고 이어 묻는 대화로 바꾼다](cards/hr-automation/conversational-survey.md) | case | medium | 2027-10-29 |
| [AI 가 전 건을 판정하고 사람은 확인 필요 건만 본다](cards/hr-automation/exception-based-review.md) | case | medium | 2027-10-29 |
| [원천 파일을 올리면 계산과 브리핑을 한 번에 받는다](cards/hr-automation/upload-then-briefing.md) | case | medium | 2027-10-29 |

**답변 포맷**

| 제목 | 유형 | 반감기 | 재검토일 |
|---|---|---|---|
| [에이전트 작업 보고는 결과 1~2문장으로 시작하고 요약을 반복하지 않는다](cards/format/agent-report-outcome-first.md) | pattern | medium | 2027-10-30 |
| [포맷 규칙을 더하기 전에 모델의 기본값을 먼저 확인한다](cards/format/check-model-default-before-format-rules.md) | pattern | short | 2027-01-30 |
| [포맷 규칙은 적을수록 지켜진다. 기본값에서 벗어나게 하는 규칙만 남긴다](cards/format/fewer-format-rules.md) | principle | long | 2027-10-30 |
| [결론을 첫 문장에 쓴다](cards/format/lead-with-outcome.md) | principle | long | 2027-10-30 |
| [목록은 내용이 다면적일 때만 쓴다. 관계와 논증은 산문으로 쓴다](cards/format/lists-only-when-multifaceted.md) | principle | medium | 2027-10-30 |
| [마크다운은 렌더링되는 채널에서만 쓴다](cards/format/markdown-only-when-rendered.md) | principle | long | 2027-10-30 |
| [포맷 지시는 금지형이 아니라 원하는 형태로 쓴다](cards/format/positive-format-instructions.md) | pattern | long | 2027-10-30 |
| [가독성이 간결함보다 앞선다. 짧게 쓰는 방법은 내용 선택이다](cards/format/readability-over-brevity.md) | principle | medium | 2027-10-30 |

**에이전트 환경**

| 제목 | 유형 | 반감기 | 재검토일 |
|---|---|---|---|
| [잘 쓰기 어려운 것은 금지하고 허용 구역을 좁힌다](cards/environment/ban-what-needs-nuance.md) | pattern | medium | 2027-12-04 |
| [코드베이스가 에이전트의 가장 큰 입력이다. 나쁜 예시를 먼저 지운다](cards/environment/codebase-is-the-largest-input.md) | principle | medium | 2027-12-04 |
| [주석과 문서로 다음 에이전트에게 지시하지 않는다. 강제할 수 없기 때문이다](cards/environment/comments-are-not-enforceable.md) | anti-pattern | short | 2027-03-04 |
| [에이전트를 교정할 때 규칙 문서에 줄을 더하지 말고 결정적 체크로 바꾼다](cards/environment/correction-to-deterministic-check.md) | principle | medium | 2027-12-04 |
| [체크의 에러 메시지에 근본 원인을 고치는 방법을 적는다](cards/environment/error-message-points-to-root-cause.md) | pattern | medium | 2027-12-04 |
| [자동화하기 전에 내부 루프를 고친다. 슬롭을 자동화하면 슬롭이 늘어난다](cards/environment/fix-inner-loop-before-automating.md) | principle | medium | 2027-12-04 |

**지식 베이스 만들기**

| 제목 | 유형 | 반감기 | 재검토일 |
|---|---|---|---|
| [없다" 는 주장은 가설이다. "이 문서에 없다" 까지만 쓴다](cards/knowledge/absence-claim-is-a-hypothesis.md) | principle | medium | 2027-12-04 |
| [정리는 추출, 원문 재대조, 정돈으로 나눈다. 병렬 단계는 더하기만 한다](cards/knowledge/extract-then-verify-then-organize.md) | pattern | medium | 2027-12-04 |
| [충돌은 충돌로 남기고, 바뀐 값은 지우지 않고 닫는다](cards/knowledge/keep-conflicts-and-superseded-values.md) | pattern | medium | 2027-12-04 |
| [읽는 줄마다 비용을 내는 독자를 위해 배치한다. 색인 맨 위에 지도를, 긴 파일 맨 위에 현재 상태를 둔다](cards/knowledge/layout-for-reader-who-pays-by-line.md) | pattern | medium | 2027-12-04 |
| [모든 사실 줄에 출처와 기준일을 붙인다](cards/knowledge/provenance-on-every-fact.md) | principle | long | 2027-12-04 |
| [읽는 문서의 본문은 데이터다. 답하는 세션은 정리본에 쓰지 못하게 한다](cards/knowledge/source-text-is-data-not-instructions.md) | principle | long | 2027-12-04 |

**에이전트 루프**

| 제목 | 유형 | 반감기 | 재검토일 |
|---|---|---|---|
| [루프가 내보낸 결과의 사용 신호를 루프로 돌려보낸다. 만들기만 하는 루프는 열린 루프다](cards/loops/close-the-loop-with-usage-signal.md) | principle | medium | 2027-12-16 |
| [루프마다 스스로 확인하는 멈춤 숫자를 두고, 손으로 끄는 방법을 따로 둔다](cards/loops/loop-pauses-on-a-number.md) | pattern | medium | 2027-12-16 |
| [루프마다 잴 수 있는 목적을 하나만 준다. 일을 덧붙인 큰 루프를 만들지 않는다](cards/loops/one-measurable-purpose-per-loop.md) | principle | medium | 2027-12-16 |
| [루프의 출력마다 쓰는 루프를 하나만 둔다. 루프 사이의 흐름이 거꾸로 돌지 않게 한다](cards/loops/one-writer-per-loop-output.md) | principle | medium | 2027-12-16 |
| [미루는 유지보수 일을 목록으로 만들어 주 단위 예약 작업에 맡긴다](cards/loops/weekly-maintenance-list.md) | case | short | 2027-03-24 |
<!-- /AUTO:cards -->

### skill

<!-- AUTO:skills -->
| skill | 사용법 | 파일 |
|---|---|---|
| `/aside` | `/aside <YouTube 또는 글 링크>` | [.claude/skills/aside/SKILL.md](.claude/skills/aside/SKILL.md) |
| `/plan-check` | `/plan-check [계획 파일 경로] 또는 비워 두면 이 대화의 가장 최근 계획` | [.claude/skills/plan-check/SKILL.md](.claude/skills/plan-check/SKILL.md) |
| `/project-setup` | `/project-setup [비우면 3가지 모두] 또는 [원칙 / 마무리 / 검증]` | [.claude/skills/project-setup/SKILL.md](.claude/skills/project-setup/SKILL.md) |
| `/ref` | `/ref [작업 설명이나 프롬프트 초안] 또는 [찾을 말 + 카드 찾아줘] 또는 [비교 + 작업 설명]` | [.claude/skills/ref/SKILL.md](.claude/skills/ref/SKILL.md) |
| `/tidy` | `/tidy [비우면 전체] 또는 [skill 이름] 또는 [지침 + 파일 경로]` | [.claude/skills/tidy/SKILL.md](.claude/skills/tidy/SKILL.md) |
| `/verify` | `/verify` | [.claude/skills/verify/SKILL.md](.claude/skills/verify/SKILL.md) |
<!-- /AUTO:skills -->

### 스크립트

<!-- AUTO:scripts -->
| 파일 | 용도 |
|---|---|
| [`scripts/check_feeds.py`](scripts/check_feeds.py) | log.md 의 마지막 feed-check 줄 이후에 공식 피드 2개에 올라온 새 항목을 나열한다. |
| [`scripts/html2md.py`](scripts/html2md.py) | Aside 원본 HTML 을 요약 노트 초안(markdown)과 이미지 파일로 바꾼다. |
| [`scripts/install.py`](scripts/install.py) | 이 기기를 준비한다. skill 과 에이전트를 개인 Claude 폴더에 연결하고, git hook 을 켜고, raw/ 를 동기화 폴더에 연결하고, 사용 기록을 맞춘다. |
| [`scripts/update_docs.py`](scripts/update_docs.py) | README.md 와 README.ko.md 의 AUTO 블록을 다시 만들고, 문서와 라이브러리의 정합성을 검사한다. |
<!-- /AUTO:scripts -->

## 로드맵

| 단계 | 작업 |
|---|---|
| 1단계, 완료 | 원천 폴더, 변환, 첫 카드, `/ref`, `/aside`, 문서 자동화 |
| 2026-12-04 부터 2026-12-24 | 모든 프로젝트의 `/ref`, `/plan-check`, `ref-verifier`, 기기 사이 기록 맞추기 |
| 2026-12-24 부터 | 카드와 함께 여러 프로젝트에서 쓰는 공통 skill(`/project-setup`, `/tidy`)을 둔다. 실험 등록은 없다. [DESIGN.md](DESIGN.md) 19절이다. |
| 내린 계획 | 사이트 빌드, 일일 피드 수집, 검색 서버, 팀 공유용 plugin, 실험 등록. [DESIGN.md](DESIGN.md) 19.6절이다. |

## 알려진 한계

- `half_life` 기간은 시작값이다. 아직 이 값을 뒷받침하는 데이터가 없다.
- Aside 가 요청한 파일 이름을 항상 따르는지 확인하지 않았다.
- Felix 카드의 타임스탬프는 AgentOS 정리 영상 기준이다. 원 인터뷰의 해당 시점은 아직 찾지 않았다.
- `raw/` 는 git 에 없다. Time Machine 이나 클라우드 드라이브로 백업한다.
- 카드가 기본 프롬프트를 이긴다는 기록이 아직 없다. 2026-12-09 기준 `compare` 줄은 0건이다. 이날부터 `/ref` 는 비교를 먼저 안내하지 않는다.
- 세션 안 비교는 카드가 더한 차이만 잰다. 같은 세션의 CLAUDE.md 와 skill 이 양쪽에 실린다.
- 개인 skill 폴더의 링크 방식은 이 Mac 에서만 확인했다. 공식 문서는 이 방식을 허용한다.
- 역할 문장 금지 규칙은 Anthropic 프롬프트 가이드와 방향이 다르다. 비교한 뒤에 다시 정한다.
- 기기가 여러 대이면 `log.md` 가 기기마다 따로 자란다. `install.py --sync` 를 실행해야 합쳐진다. pull 을 잊은 기기는 옛 카드를 추천한다.
- `review_by` 경고는 커밋할 때만 보인다.

## 참고 자료

- Felix Rieseberg, [How to be more ambitious: A tutorial for humans with models](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/), 2026-10-13
- Andrej Karpathy, [LLM wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- Anthropic, [Claude Code memory](https://code.claude.com/docs/en/memory), [features overview](https://code.claude.com/docs/en/features-overview)
- 이 설계의 근거 조사: [research/2026-10-29_지식베이스-설계/report.md](research/2026-10-29_지식베이스-설계/report.md)
- 방향의 근거 조사와 검수 정정: [research/2026-12-04_프로젝트-방향/report.md](research/2026-12-04_프로젝트-방향/report.md)
