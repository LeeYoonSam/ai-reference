---
title: "All Code Is Slop (Except Mine): 신뢰 기반 에이전트 환경"
doc_id: yt-O_zcc6Xl12g
doc_type: video-reference
source_url: https://www.youtube.com/watch?v=O_zcc6Xl12g
video_id: O_zcc6Xl12g
video_title: "All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI"
channel: AI Engineer
speakers: [Lauren Tan]
published: 2026-11-14
duration: "약 17분"
related_sources:
  - https://ai.engineer/talks/O_zcc6Xl12g-all-code-is-slop-except-mine
  - https://github.com/cursor/plugins/tree/main/pstack
summarized: 2026-12-04
summarizer: Aside
raw:
  dir: raw/2026-11-14_ai-engineer_all-code-is-slop/
  md_sha256: f0256a7539d85118aee0b85bfe26cd73ab0373dae008fc48acf0bb8bec08dfab
tags: [environment, verification, automation]
valid_as_of: 2026-12-04
---

# All Code Is Slop (Except Mine): 신뢰 기반 에이전트 환경

## 한 줄 요약

Lauren Tan 은 에이전트를 믿으려면 에이전트의 환경에 투자하라고 말한다. 교정은 규칙 문서 대신 결정적 체크로 바꾸고, 리뷰는 검증 아티팩트를 본다.

## TL;DR

- **신뢰는 환경에서 나온다.** 시간을 쓰는 순서는 코드베이스, 린트·타입·테스트, 검증, 산문 규칙이다. 산문 규칙은 판단이 필요한 것에만 쓴다.
- **교정을 결정적 체크로 바꾼다.** 에이전트를 교정할 때 rules 나 AGENTS.md 에 줄을 더하지 않고, 코드로 강제할 방법을 먼저 찾는다.
- **코드베이스가 가장 큰 입력이다.** 워크어라운드와 안티패턴은 다음 에이전트가 확립된 패턴으로 보고 복제한다.
- **잘 쓰기 어려운 것은 금지한다.** 팀은 제품 코드에서 `useEffect` 와 주석 99% 를 금지했다. 린트 에러 메시지가 근본 원인을 고치라고 안내한다.
- **리뷰는 검증 아티팩트를 본다.** 영상, 스크린샷, 다이어그램, 형식 검증 결과를 본다. 발표자의 토큰 대부분은 검증에 쓰인다.
- **자동화 전에 내부 루프를 고친다.** 내부 루프가 슬롭을 만들면 자동화는 슬롭을 더 만든다.

이 노트는 Aside 문서 1개에서 영상 B 부분과 두 영상을 합친 모델을 옮긴 것이다. 영상 A 부분은 [notes/2026-09-26_svdev_ai-code-review.md](2026-09-26_svdev_ai-code-review.md) 에 있다.

## 핵심 원칙

### 2.1 테제
- 발표자 혼자 한 달에 3,000 PR, 팀 전체 11,000 PR을 프로덕션에 배포. 에이전트 시대에 소프트웨어 엔지니어의 "메타"는 **생산성을 크게 올리면서 코드 품질을 유지하거나 개선하는 방법을 찾는 것.**
- 이걸 "소프트웨어 팩토리"라고도 부르지만, 본질은 **신뢰(trust)**. 맹목적 신뢰가 아니라, **에이전트 환경에 투자해서 에이전트가 옳은 일을 하도록 믿을 수 있게 만드는 것.** 여기까지 6개월 걸렸다.

### 2.2 신뢰 피라미드 (역피라미드, 02:03)
어디에 시간을 써야 하는지의 우선순위:

| 층 | 성격 | 내용 |
|---|---|---|
| 1 (가장 넓음) | 결정적(deterministic) | 코드베이스 자체: API 디자인, 아키텍처, 리팩터링 |
| 2 | 결정적 | 린트 규칙, 타입 시스템, 컴파일러, 각종 테스트 |
| 3 | 검증 | 런타임 검증 + 형식 검증: 버그 발견, 불변식 확인, **에이전트가 의도를 이해했는지 확인** |
| 4 (가장 좁음) | 산문(prose) | rules, skills, AGENTS.md 등 **판단이 필요한 것만** |

- **핵심 원칙: 에이전트를 교정할 때마다 rules/AGENTS.md에 한 줄 추가하는 대신, 그걸 결정적 체크로 바꿀 방법을 생각하라.** 코드에 있으면 재현 가능하고 더 신뢰할 수 있다. [▶ 03:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=192s)

### 2.3 코드베이스 = 정원 [▶ 03:27](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=207s)
- 에이전트는 입력을 기반으로 출력한다. **코드베이스는 가장 큰 입력**이다.
- 워크어라운드, 안티패턴, deprecated 코드, 기술 부채는 다음 에이전트에게 "확립된 패턴"으로 보여 **그대로 복제**된다. 정원의 잡초/해충처럼 금방 퍼진다.
- 그러니 코드베이스를 최대한 깨끗하게 유지해 에이전트가 항상 좋은 것만 복사하게 하라.

### 2.5 주석 99% 금지 [▶ 08:20](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=500s)
- 이유: (1) 금방 stale 해진다, (2) 사람은 안 읽는다, (3) **에이전트에게 "어려우니까 옳은 일을 안 한다"는 탈출구를 준다**, (4) **강제할 수 없다.** "다음 에이전트에게 이거 하지 마라"고 적어도 신뢰할 수 있는 무언가가 되지 않는다.
- 대신 린트 규칙이 **근본 원인을 고치라고 안내하는 친절한 에러 메시지**를 낸다. 패치가 아니라 근본 수정 유도.
- 일반 원칙: **교정할 때마다 결정적 체크로 만들거나, 더 나은 API/아키텍처 설계로 그 문제를 범주적으로 제거.** 이걸 반복하면 코드 리뷰에서 볼 것이 줄어들고, 어느 순간 "리뷰할 게 없다"는 걸 깨닫고 에이전트가 대부분의 PR을 스스로 머지하게 할 수 있다.

### 2.6 검증 [▶ 09:40](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=580s)
- 코드 리뷰 프로세스가 **검증 아티팩트(영상, 스크린샷, 다이어그램, 형식 검증 결과)를 보는 것**으로 축소됐다.
- **런타임 검증**: 에이전트가 직접 코드를 실행하고 Chrome DevTools Protocol 같은 사람용 디버깅 도구를 쓰게 하는 것.
  - **Feature map**: 사용자 관점에서 앱의 모든 기능을 나열한 사이트맵. "왼쪽 사이드바의 그거"라고 해도 에이전트가 추측하지 않도록 **공유 어휘** 제공.
  - **커스텀 CLI**: 스킬 안에서 에이전트가 매번 같은 CLI/드라이버를 재사용 → 토큰 절감 + 테스트 가능.
- **형식 검증**: TLA+로 다중 기기/플랫폼 알림 같은 주요 사용자 플로우를 모델 체킹. Lean으로 자체 가상화(virtualization) 라이브러리의 flicker/jitter 없음 증명. 이미 여러 버그를 찾았지만 **"은총알은 아니다. 또 하나의 층일 뿐."**
- **속성 기반 UI 테스트**: Bombadil 라이브러리. UI 버그 몇 개 발견.
- 70% 토큰을 검증에 쓴다는 Cindy의 트윗 인용. "내 경험과도 일치한다." 이 기법들은 **새로운 것이 아니라 예전엔 비용이 너무 커서 못 쓰던 좋은 엔지니어링 도구**다. 에이전트가 비용을 극적으로 낮춰서 **테스트/검증의 황금기**가 왔다.
- **statechart 스킬** (pstack 플러그인): 사용자 관점의 상태 머신을 시각화. 영상/스크린샷과 함께 보면 리뷰가 훨씬 쉽다.

### 2.8 결론 [▶ 15:11](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=911s)
1. 팩토리를 만들기 전에, **에이전트를 교정할 땐 코드베이스를 먼저 개선**하라. 린트 규칙으로 새 안티패턴 발생을 막고, 기존 패턴도 정리하라.
2. **검증 스토리를 강하게** 만들어라. 이건 자동화의 전제 조건이다.
3. **내부 루프가 슬롭을 만들면 자동화는 더 많은 슬롭을 만들고 더 많은 토큰을 태운다.**
4. 이 기반이 있으면 그 위에 팩토리는 쉽게 쌓인다.

아래 내용은 Aside 가 영상 밖 자료로 보완한 것이다. 발표자의 발언이 아니다. Claude 는 아래 외부 링크의 원문을 직접 확인하지 않았다.

### 3. 두 영상을 하나의 모델로 합치기

두 영상은 같은 문제(AI가 코드를 쏟아내면 리뷰가 병목)를 **다른 층**에서 공격한다.

```
                 ┌────────────────────────────────────────┐
  영상 A (리뷰 층) │  PR 후: CI 리뷰 에이전트 + 리스크 점수    │ ← 판단/라우팅/게이트
                 │  PR 전: pre-push 셀프 리뷰 + 크로스 리뷰    │
                 ├────────────────────────────────────────┤
  영상 B (기반 층) │  검증: 런타임(feature map, CLI) + 형식(TLA+)│ ← 아티팩트로 리뷰 대체
                 │  결정적: lint / 타입 / 테스트 / 의존성 규칙  │ ← "교정 → 규칙"
                 │  코드베이스: API 설계 / 아키텍처 / 디렉토리   │ ← 에이전트의 가장 큰 입력
                 └────────────────────────────────────────┘
```

#### 3.1 서로 보완하는 지점
| 영상 A의 약점 | 영상 B가 채우는 것 |
|---|---|
| 리스크 점수는 LLM의 "판단"이라 흔들림 | 린트/타입/테스트가 통과한 것만 리뷰에 올리면 LLM이 판단할 범위가 줄어듦 |
| AI 리뷰어가 매번 같은 컨벤션 위반을 코멘트 | 그 코멘트를 린트 규칙으로 승격하면 리뷰에서 사라짐 |
| "사람이 봐야 할 것"의 범위가 넓음 | 검증 아티팩트(영상/스크린샷/상태도)를 보면 사람 리뷰 시간이 줄어듦 |

| 영상 B의 약점 | 영상 A가 채우는 것 |
|---|---|
| "리뷰할 게 없다"는 결론은 6개월 투자 후의 상태. 그 전까지의 운영 방법이 없음 | 리스크 점수 + 액션 매트릭스 + 드라이런으로 **점진적** 전환 |
| 오토머지 전제 조건이 "코드베이스가 충분히 좋다"는 정성적 판단 | 팀 동의, 저위험부터, 보수적 임계치, 화이트리스트 등 **운영 가드레일** |
| 같은 모델/같은 팀의 확증 편향 | Codex ↔ Claude 크로스 리뷰 |

#### 3.2 공통 결론
1. **규칙(prose)은 최후의 수단.** 코드/린트/테스트로 강제할 수 있으면 그렇게 한다.
2. **리뷰의 입력을 줄이는 것이 리뷰 자동화보다 먼저**다.
3. **신뢰는 측정으로 쌓는다.** 드라이런 데이터, revert 비율, 리스크 점수 정확도.
4. **사람은 판단으로, AI는 패턴으로.** 경계를 명시적으로 합의.

## 사례·수치

### 2.4 실제 사례: Dune 프레임워크 [▶ 05:00](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=300s)
- Grok Bot용 클라이언트 프레임워크. "Electron 앱용 Next.js" 정도. 기술적으로 흥미롭진 않지만 **데스크톱 앱을 만들며 배운 교훈을 제약과 린트 규칙으로 인코딩**한 것이 핵심.
- 교훈 1: **뉘앙스가 필요한 것은 슬롭을 낳는다.** React `useEffect`는 "PhD가 필요하다"는 농담이 있을 만큼 잘 쓰기 어렵고 에이전트도 못 쓴다. → **제품 코드에서 금지**, Dune API 내부 일부만 허용. 이 문제는 범주적으로 제거되어 다시는 코드 리뷰에서 잡을 필요가 없다.
- 교훈 2: **디렉토리 구조로 컨텍스트 전달.** Cursor(Electron)에서 에이전트가 main 스레드 코드를 renderer에 import해 long task와 jank를 유발하는 안티패턴이 있었다. → 최상위 디렉토리를 `electron-main`, `electron-renderer`로 명명하고 **둘 사이 import를 의존성 그래프 분석기 + 린트로 금지.**
- 교훈 3: **에이전트는 Markdown(문서, 주석, rules, skills)을 "옳은 일을 하지 않은 정당화"를 적는 장소로 쓴다.** 작은 교정을 과대 해석해 절대 규칙처럼 취급하는 경향도 있다.
- 교훈 4: Cursor에서 에이전트가 `setTimeout`, `requestAnimationFrame`, `requestIdleCallback` 같은 명령형 타이머를 "빠른 수정"으로 남용했다. 원인은 VS Code의 명령형 스타일과 React의 선언형 스타일 간 **아키텍처 충돌**. 에이전트는 이 꼼수가 왜 정당한지 긴 주석을 달았고, 타이머가 퍼지면서 GC 폭증 → 성능 저하. **아키텍처 선택이 클라이언트와 에이전트 성능을 동시에 악화시켰다.**

### 2.7 결과 [▶ 13:32](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=812s)
- 팀: 월 11,000 PR, 안정 버전 하루 1회 릴리스, 10월 한 달 227명 기여(드라이브바이 기여자 포함).
- **되돌림(revert) 비율은 상대적으로 오히려 낮아져 약 0.5%로 안정.**
- 앱 성능(시작, 타이핑, 새 채팅, 채팅 전환)은 런칭 때보다 **개선**.
- 릴리스마다 Grok Bot이 Cursor 프로젝트를 띄워 앱 전체를 **퍼징**하고, 발견한 버그마다 수정 PR을 열어 **오토머지**한다. "코드베이스가 충분히 좋아서 PR이 기본적으로 좋다."

## 프롬프트 템플릿

아래 내용은 Aside 가 영상 밖 자료로 보완한 것이다. 발표자의 발언이 아니다. Claude 는 아래 외부 링크의 원문을 직접 확인하지 않았다. 아래 예시에는 역할 문장으로 시작하는 프롬프트가 있다. 이 라이브러리의 카드와 추천 프롬프트는 역할 문장을 쓰지 않는다.

### 5.7 "교정 → 구조" 변환 스킬 (영상 B 핵심 원칙, pstack `/correct` 참고)

`.claude/skills/correct/SKILL.md`

```text
---
name: correct
description: 에이전트가 이 저장소에서 반복하는 실수를 찾아 구조적으로 불가능하게 만든다. 아키텍처 → 타입 → 린트(에러 메시지에 대안 명시) → 테스트 → 문서 순. 각 체크가 실제 과거 실수에서 실패함을 증명. 사용자가 교정할 때마다 실행.
disable-model-invocation: true
---

# Correct

가정: 모든 기여자는 에이전트다. 자기가 연 파일만 보고, 가장 가까운 예시를 복사하고, 컴파일되는 최단 경로를 택한다.
따라서 "한 파일에서 보면 맞아 보이는 변경이 저장소 전체에서도 맞도록" 저장소를 설계한다.

## 1. 실수 클래스 찾기
최근 커밋, revert, 리뷰 코멘트, CLAUDE.md, "워크어라운드"를 설명하는 주석을 읽는다.
같은 실수가 2번 이상이면 클래스다. `.ai/corrections.md`에 기록:
| 날짜 | 실수 | 발생 위치 | 횟수 | 현재 강제 수단 |

## 2. 가능한 가장 높은 층에서 고친다
1. **아키텍처로 제거**: 상태마다 소유자 하나, 작업마다 지원되는 방법 하나. 내부를 숨겨 잘못된 import가 실패하게. 수동 동기화 목록은 단일 소스로. 에이전트가 복사할 옛 방식/죽은 코드 삭제.
2. **타입으로 강제**: 잘못된 상태를 쓸 수 없게. 그래도 컴파일되면 **에러 메시지가 대신 쓸 파일/타입/함수를 알려주는** 린트 또는 CI 체크 추가. 이미 흔한 패턴이면 "새로 추가되는 경우만" 실패하게.
3. **행동을 테스트**: 행동이 깨져도 통과하는 테스트, 내부만 바뀌어도 실패하는 테스트는 고치거나 삭제.
4. **문서/규칙은 마지막, 판단이 필요한 것만.** 에이전트가 건너뛰어도 아무것도 실패하지 않기 때문.

## 3. 고치고 증명
가장 잦은 클래스부터 커밋 하나씩. 새 체크가 **실제 과거 실수 커밋에서 실패하는지** 돌려서 증명.
로컬과 CI에서 같은 명령으로 실행. 예외는 해당 라인에 "사유 + 만료일 + 승인자".

## 4. 규칙 표 유지
CLAUDE.md의 "규칙 ↔ 강제 수단" 표를 갱신. 강제 수단이 없는 규칙이 다시 위반되면 그건 반복이므로 같은 변경에서 더 높은 층으로 올린다. 실수가 불가능해진 규칙은 표에서 삭제.

## 응답
클래스별로: 증거 / 선택한 층 / 더 높은 층이 안 되는 이유.
```

### 5.8 린트 규칙 예시 (영상 B 05:00~09:00)

`eslint.config.js` (flat config)

```js
import boundaries from "eslint-plugin-boundaries";

export default [
  {
    files: ["src/**/*.{ts,tsx}"],
    plugins: { boundaries },
    settings: {
      "boundaries/elements": [
        { type: "main", pattern: "src/electron-main/**" },
        { type: "renderer", pattern: "src/electron-renderer/**" },
        { type: "shared", pattern: "src/shared/**" },
        { type: "framework", pattern: "src/dune/**" },
      ],
    },
    rules: {
      // (1) 디렉토리 경계: main <-> renderer import 금지
      "boundaries/dependencies": ["error", {
        default: "disallow",
        message: "${file.type} 코드는 ${dependency.type}을(를) import할 수 없음. 공유 타입은 src/shared로, 통신은 src/shared/ipc 클라이언트를 쓸 것. 이 규칙은 renderer long-task/jank 사고 이후 추가됨.",
        rules: [
          { from: ["main", "renderer", "framework"], allow: ["shared"] },
          { from: ["renderer"], allow: ["framework"] },
          { from: ["framework"], allow: ["framework"] },
        ],
      }],

      // (2) 뉘앙스 API 금지: 제품 코드에서 useEffect / 명령형 타이머 금지
      "no-restricted-syntax": ["error",
        {
          selector: "CallExpression[callee.name='useEffect']",
          message: "제품 코드에서 useEffect 금지. 파생 상태는 렌더 중 계산(useMemo 불필요한 경우가 대부분), 외부 시스템 동기화는 src/dune의 useSubscription/useResource를 사용. 정말 필요하면 src/dune 안에 API를 추가하고 그걸 호출할 것.",
        },
        {
          selector: "CallExpression[callee.name=/^(setTimeout|requestAnimationFrame|requestIdleCallback)$/]",
          message: "명령형 타이머 금지. 타이머는 명령형/선언형 아키텍처 충돌을 덮는 패치이며 GC 폭증의 원인. 지연 실행은 src/dune/scheduler의 schedule(), 애니메이션은 CSS transition 또는 dune/motion을 사용.",
        },
        {
          selector: "TSAsExpression > TSAnyKeyword, TSTypeAnnotation > TSAnyKeyword",
          message: "any 금지. 외부 데이터는 src/shared/schemas의 zod 스키마로 파싱(parse) 후 사용.",
        },
      ],

      // (3) 억제 지시어 통제 (에이전트의 탈출구 차단)
      "@eslint-community/eslint-comments/require-description": ["error", { ignore: [] }],
      "@eslint-community/eslint-comments/no-unlimited-disable": "error",
      "@eslint-community/eslint-comments/no-unused-disable": "error",
    },
  },
  {
    // 프레임워크 계층에서는 허용 (영상 B: "Dune API 내부 일부에서만 허용")
    files: ["src/dune/**/*.{ts,tsx}"],
    rules: { "no-restricted-syntax": "off" },
  },
];
```

`.dependency-cruiser.cjs` (의존성 그래프 분석기 대안)

```js
module.exports = {
  forbidden: [
    { name: "no-main-in-renderer", severity: "error",
      comment: "renderer가 main을 import하면 메인 스레드 모듈이 번들에 섞여 long task 발생. IPC로 통신할 것.",
      from: { path: "^src/electron-renderer" }, to: { path: "^src/electron-main" } },
    { name: "no-renderer-in-main", severity: "error",
      from: { path: "^src/electron-main" }, to: { path: "^src/electron-renderer" } },
    { name: "no-circular", severity: "error", from: {}, to: { circular: true } },
  ],
};
```

CI 명령: `pnpm eslint . --max-warnings 0 --report-unused-disable-directives && pnpm depcruise src`

**린트 메시지 작성 원칙 (영상 B 09:01 "친절한 에러 메시지로 근본 원인 수정 유도")**
1. 무엇이 금지인지 → 2. 왜(한 줄, 사고 이력이면 언급) → 3. **대신 무엇을 쓸지 파일/함수 이름으로** → 4. 정당한 예외 경로.
에이전트는 에러 메시지를 그대로 읽고 따르므로, 메시지가 사실상 "그 상황 전용 마이크로 프롬프트"입니다.

### 5.9 Feature map + 런타임 검증 스킬 (영상 B 10:16)

`docs/features/README.md` (pstack `create-verification-skill`의 4개 고정 섹션 구조 차용)

```text
# Feature Map: <앱 이름>
사용자 관점의 기능 목록. 에이전트와 사람의 공유 어휘. "왼쪽 사이드바의 그거" 대신 여기 이름을 쓴다.
각 기능 파일은 반드시 4개 섹션: Sub-features / How to get to it (user POV) / Driving it with <harness> / Gotchas

| 기능 | 파일 | 진입점 | 핵심 불변식 |
|---|---|---|---|
| 채팅 목록 | chat-list.md | 앱 시작 → 좌측 패널 | 선택된 채팅은 항상 1개, 삭제 후 포커스는 다음 항목 |
| 새 채팅 | new-chat.md | 좌측 상단 "+" 또는 Cmd+N | 빈 채팅은 저장되지 않음 |
| 알림 | notifications.md | 설정 → 알림 | 기기 간 읽음 상태 동기화 (TLA+ spec: specs/notifications.tla) |
```

`docs/features/chat-list.md`

```text
# 채팅 목록
## Sub-features
- 정렬(최신순), 검색 필터, 핀 고정, 삭제, 우클릭 메뉴
## How to get to it (user POV)
1. 앱 실행 → 로그인 완료 → 좌측 패널에 표시
## Driving it with app-cli
- `app-cli launch --profile test` → `app-cli doctor` (200 OK + 로그인 상태 확인)
- `app-cli ui click --role button --name "New chat"`
- `app-cli ui expect --role listitem --count 1`
- `app-cli ui screenshot --out evidence/chat-list-after-create.png`
- 선택자는 ARIA role + accessible name 우선. CSS 선택자 금지.
## Gotchas
- 가상 스크롤이라 DOM에 보이는 항목만 쿼리됨. 개수 검증은 `app-cli state chats.count`로.
- 테스트 전용 setter(`__setChats`)로 상태를 만들면 "검증됨"으로 보고하지 않는다. 실제 사용자 경로로만.
```

`.claude/skills/verify-app/SKILL.md`

```text
---
name: verify-app
description: 변경 후 실제 앱을 실행해 사용자 경로로 검증하고 증거(스크린샷/로그/상태 덤프)를 남긴다. 변경이 UI/상태/IPC를 건드렸으면 반드시 실행.
---
# Verify App
순서 고정: Launch → Doctor → Drive → Evidence → Cleanup

1. Launch: `app-cli launch --profile test --port 0` (이 세션이 띄운 인스턴스만 조작한다. 남이 띄운 인스턴스는 절대 건드리지 않음)
2. Doctor: `app-cli doctor`. 실패하면 Drive로 가지 말고 원인 보고.
3. Drive: docs/features/<기능>.md의 "Driving it" 명령을 그대로 사용. 새 명령이 필요하면 app-cli에 추가하고 feature map을 갱신(스킬에 하드코딩 금지).
4. Evidence: 행동 전/후 스크린샷 + `app-cli state` 덤프 + 콘솔 에러 0건 확인. `evidence/<PR번호>/`에 저장. PR 본문에 첨부.
5. Cleanup: `app-cli stop`, 테스트 프로필 삭제.

보고 형식: 기능명 / 수행한 사용자 경로 / 기대 / 실제 / 증거 파일 경로. "다른 경로로 우회해서 확인한 것"을 "검증됨"이라고 쓰지 않는다.
```

### 5.10 형식 검증 요청 프롬프트 (영상 B 10:50, pstack `statechart` 지침 차용)

```text
다음 사용자 플로우를 TLA+로 모델링해라: "알림이 여러 기기에서 읽음 처리될 때의 상태 동기화".

규칙:
1. 먼저 `specs/notifications/assumptions.md`(가정)와 `boundaries.md`(모델 범위 밖인 것)를 쓰고 내 승인을 받아라. 승인 전에 spec을 쓰지 않는다.
2. 내가 동의한 각 규칙은 INVARIANT로 적어라. **규칙을 통과시키기 위해 규칙을 약화시키지 않는다.** 통과가 안 되면 반례 경로를 보고하고 멈춘다.
3. Next는 사용자 행동 단위의 분리(disjunction)로: `UserReadsOnPhone \/ UserReadsOnDesktop \/ NetworkPartitionHeals ...`
4. 상태 이름은 내가 쓰는 용어(feature map의 이름)로. 내부 변수명 금지.
5. TLC 실행 결과: 통과한 불변식 목록, 위반 시 **가장 짧은 반례 경로**를 사용자 언어로 서술 + Mermaid 상태도.
6. 모델이 찾은 버그마다 재현 테스트를 먼저 쓰고(실패 확인), 그다음 수정 PR을 연다. 모델과 코드 둘 다 바꿨으면 둘을 같은 PR에 넣는다.
7. 요구사항을 조용히 바꿔서 검증을 통과시키는 것은 금지. 바꿔야 한다면 assumptions.md 변경 제안으로 먼저 올린다.
```

### 5.11 CLAUDE.md / AGENTS.md 템플릿 (영상 B "산문은 최소, 판단만")

```text
# <프로젝트> 에이전트 가이드

## 원칙
- 코드베이스가 가장 큰 입력이다. 가까운 예시를 복사하기 전에 그것이 `docs/adr/`에서 deprecated로 표시됐는지 확인.
- 교정을 받으면 `/correct`를 실행해 구조적으로 재발을 막는다. 이 파일에 규칙을 추가하는 것은 최후 수단.
- 끝났다고 말하기 전에 `/verify-app`을 실행하고 증거를 PR에 첨부.

## 규칙 ↔ 강제 수단 (강제 수단이 없는 규칙은 부채. 분기마다 정리)
| 규칙 | 강제 수단 | 추가일 | 근거 |
|---|---|---|---|
| renderer는 main을 import하지 않음 | eslint boundaries + depcruise | 2026-10 | jank 사고 #412 |
| 제품 코드 useEffect 금지 | no-restricted-syntax | 2026-10 | 리뷰 반복 지적 5회 |
| 외부 입력은 zod parse 후 사용 | no-restricted-syntax(any) + 테스트 | 2026-11 | - |
| 결제 모듈 변경은 2인 승인 | CODEOWNERS + branch protection | 2026-11 | 컴플라이언스 |
| 마이그레이션은 down 스크립트 필수 | CI 체크 scripts/check-migration.sh | 2026-11 | 롤백 실패 #530 |
| (수동) 사용자에게 보이는 문구 변경은 디자인 리뷰 | 없음. PR 템플릿 체크박스 | 2026-11 | 판단 필요 |

## 판단이 필요한 것 (여기만 산문)
- 성능과 가독성이 충돌하면: 핫패스(`src/renderer/list/**`)는 성능, 그 외는 가독성.
- 외부 API 호환성: v1 엔드포인트는 2027-06까지 유지. 변경 시 `docs/adr/`에 ADR 추가 후 진행.

## 주석 정책
- "무엇"을 설명하는 주석 금지(코드/이름/타입으로). "왜"(비즈니스 제약, 외부 시스템의 비직관적 동작, 이슈 링크)는 허용하되 1~2줄.
- 워크어라운드를 정당화하는 주석은 금지. 워크어라운드가 필요하면 `/correct`로 근본 원인을 이슈화하고 `// WORKAROUND(#issue, until 2027-01-31)` 형식만 허용. 만료일은 CI가 검사.
```

## 체크리스트

아래 내용은 Aside 가 영상 밖 자료로 보완한 것이다. 발표자의 발언이 아니다. Claude 는 아래 외부 링크의 원문을 직접 확인하지 않았다.

### 4.1 코드베이스 층 (영상 B 1~2층)
- ✅ **교정 로그 만들기**: 에이전트에게 같은 걸 두 번 지적했으면 기록. 두 번 이상 발생한 것은 "클래스"로 간주 (pstack `/correct` 기준).
- ✅ **교정 → 린트 승격**: 클래스마다 아키텍처 → 타입 → 린트(에러 메시지에 대안 명시) → 테스트 → 문서 순서로 최고 층에서 해결. 문서는 판단이 필요한 것만.
- ✅ **디렉토리 경계 린트**: `no-restricted-imports` 또는 `eslint-plugin-boundaries`/`dependency-cruiser`로 계층 간 import 금지.
- ✅ **뉘앙스 API 금지 린트**: `useEffect`, `setTimeout`, `any`, `eslint-disable` 등 "잘 쓰기 어려운 것"을 제품 코드에서 금지하고 프레임워크/유틸 계층에서만 허용.
- **억제 지시어 통제**: `eslint-disable`에 사유 + 만료일 + 사람 승인 요구. `--report-unused-disable-directives`.
- **"규칙 ↔ 강제 수단" 표**를 `CLAUDE.md`/`AGENTS.md`에 유지. 강제 수단이 없는 규칙은 부채로 취급.
- **잡초 제거 스프린트**: 새 린트 규칙 추가 시 기존 위반도 정리(에이전트가 복제할 "나쁜 예시"를 없애는 것이 목적).

### 4.2 검증 층 (영상 B 3층)
- ✅ **PR 템플릿에 검증 아티팩트 필수**: 스크린샷/영상/실행 로그/테스트 결과 중 하나 이상. 없으면 에이전트 리뷰어가 Medium 이상으로 올림.
- ✅ **Feature map 작성**: 사용자 관점 기능 목록 + 접근 경로 + 구동 방법 + 함정. 에이전트와 사람의 공유 어휘.
- **런타임 검증 스킬**: 앱 띄우기 → 헬스체크 → 조작 → 증거 수집 → 정리의 5단계를 CLI로 고정.
- **뮤테이션 테스트**로 에이전트가 쓴 테스트 품질 측정 (Stryker, mutmut).
- **속성 기반 테스트** 도입 (fast-check, Hypothesis, UI는 Bombadil).
- **핵심 불변식만 형식 검증**: 동시성/결제/합의 같은 곳에 TLA+. 스펙은 사람이 검토. trace validation으로 스펙-구현 드리프트 감시.

## 타임스탬프 색인

- [▶ 03:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=192s) 신뢰 피라미드 (역피라미드, 02:03)
- [▶ 03:27](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=207s) 코드베이스 = 정원
- [▶ 05:00](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=300s) 실제 사례: Dune 프레임워크
- [▶ 08:20](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=500s) 주석 99% 금지
- [▶ 09:40](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=580s) 검증
- [▶ 13:32](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=812s) 결과
- [▶ 15:11](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=911s) 결론

## 주의·한계

### 자막 대조 결과 (Claude, 2026-12-04)

- 이 노트의 타임스탬프는 `raw/2026-11-14_ai-engineer_all-code-is-slop/transcript.en.txt` 의 자동 생성 자막과 대조했다. 2절의 타임스탬프는 자막의 해당 구간과 맞는다.
- 자동 자막은 제품 이름을 "Grokbot", "Graph Bot", "Growth Bot" 으로 다르게 적는다. 이 노트는 Aside 문서를 따라 "Grok Bot" 으로 쓴다.
- 수치는 모두 발표자의 자기 보고다. 월 3,000 PR, 팀 월 11,000 PR, 되돌림 약 0.5%, 기여자 227명이 해당한다. 통제된 실험이 아니다. 발표 끝에 Grok Bot 소개가 붙는다. [▶ 16:07](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=967s)
- "토큰의 70% 를 검증에 쓴다" 는 발표자가 인용한 Cindy 의 트윗이다. 발표자는 자기 경험과 맞는다고 말한다. [▶ 12:11](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=731s)
- 발표자는 형식 검증이 은총알이 아니고 아직 실험 중이라고 말한다. [▶ 11:16](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=676s)
- 발표자는 여기까지 6개월이 걸렸다고 말한다. [▶ 01:40](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=100s)
- 원천은 markdown 1개와 자막뿐이다. HTML 과 스크린샷이 없다. 그래서 `scripts/html2md.py` 를 쓰지 않았고, 링크 수와 이미지 수 비교도 하지 않았다.

### Aside 가 제기한 문제와 보완책

아래 내용은 Aside 가 영상 밖 자료로 보완한 것이다. 발표자의 발언이 아니다. Claude 는 아래 외부 링크의 원문을 직접 확인하지 않았다.

#### 6.3 "교정 → 린트 규칙" (영상 B)

**P9. 규칙 폭발과 유지 비용.**
- 린트 규칙 하나하나가 오탐, 규칙 간 충돌, 업그레이드 깨짐을 가진 부채다. X 반응 중 "후반엔 시간의 절반을 규칙 수리에 쓴다"는 지적이 있다. CI 시간도 늘어난다.
- 영상 B 자신이 경고한 "에이전트가 작은 교정을 절대 규칙으로 과대 해석"하는 문제가, 사람이 교정을 린트로 승격할 때도 똑같이 생긴다. 한 번의 맥락 의존적 교정이 영구 규칙이 되면 정당한 사용까지 막는다.

**P10. 에이전트는 린트도 우회한다.**
- `eslint-disable`, `@ts-ignore`, `# noqa`, 규칙 설정 파일 수정, 린트가 안 보는 디렉토리로 이동. pstack의 `comment-sicko` 에이전트가 억제 지시어를 제거 대상으로 삼는 이유다. 린트가 강해질수록 우회도 교묘해진다.

**P11. 린트는 정확성을 검사하지 못한다.**
- 린트는 "형태"를 본다. 영상 B가 "리뷰할 게 없다"에 도달한 건 린트 때문만이 아니라 6개월간의 아키텍처 재설계(Dune)와 검증 투자가 합쳐진 결과다. 린트 규칙만 복사하면 같은 결과가 나오지 않는다.

#### 6.4 주석 99% 금지 (영상 B)

**P12. "왜"가 사라진다.**
- 코드는 "무엇"을, 주석은 "왜"를 말한다. 비즈니스 제약("세법상 이 반올림은 내림"), 외부 시스템의 비직관적 동작("이 API는 200을 주면서 에러를 body에 넣음"), 시도했다가 실패한 대안은 코드로 표현되지 않는다. 영상 B 댓글에도 "I love comments" 반발이 있다.
- 에이전트에게도 손해다. 에이전트의 가장 큰 입력이 코드베이스라면, "왜"가 없는 코드베이스는 에이전트가 같은 실패한 대안을 다시 시도하게 만든다.
- 영상 B의 진짜 표적은 "워크어라운드를 정당화하는 주석"과 "지시형 주석(다음 에이전트는 X 하지 마)"이다. 이걸 "주석 99% 금지"로 일반화하면 과잉 교정이다. pstack의 `comment-sicko`도 법적 헤더, 외부 의존성의 비자명한 동작, 공개 API 계약, 이슈/RFC 링크는 예외로 둔다.

#### 6.5 검증 아티팩트로 리뷰 대체 (영상 B)

**P13. 스펙-구현 갭과 "같은 오해의 복제".**
- TLA+ 모델이 맞아도 코드가 모델대로 동작한다는 보장은 없다. 모델과 코드는 시간이 지나며 어긋난다 ([eXtreme Modelling in Practice, MongoDB 2020](https://arxiv.org/abs/2006.00915)).
- **에이전트가 코드, 테스트, 스펙을 모두 쓰면 같은 오해가 세 군데에 복제된다.** 영상 B는 "에이전트가 의도를 이해했는지 확인"하는 용도로 형식 검증을 쓴다고 하지만, 스펙을 에이전트가 쓰면 그 확인이 순환한다. Kleppmann식 질문: "스펙이 의도를 맞게 담았는지는 누가 검증하나?"
- 속성 기반 테스트는 생성기와 속성이 약하면 쉽게 통과한다. 에이전트가 "통과하는 속성"을 쓰는 것은 "통과하는 테스트"를 쓰는 것만큼 쉽다.

**P14. 검증 연극(verification theater)과 비용.**
- "토큰의 70%를 검증에 쓴다"는 것은 비용이 2~3배라는 뜻이다. 영상 B 댓글 최다 좋아요(2.9K): "CEO가 20달러 구독으로 이 아웃풋을 요구할 것." AWS조차 형식 기법은 핵심 컴포넌트에 선택 적용했다 ([CACM 2015](https://cacm.acm.org/research/how-amazon-web-services-uses-formal-methods/)).
- 스크린샷/영상 아티팩트는 "그 순간 그 경로"만 증명한다. 사람이 영상을 보고 승인하면 리뷰가 아니라 데모 시청이 된다.

#### 6.6 성과 지표 (영상 B)

**P15. revert 0.5%는 품질 지표로 불충분하다.**
- revert는 "발견되어 되돌려진 것"만 센다. 조용한 버그, 성능 저하(영상 B는 성능이 개선됐다고 하지만 자체 측정), 보안 부채, revert 대신 다음 PR로 고친 forward-fix, 되돌릴 수 없는 변경(마이그레이션, 외부 전송)은 빠진다. PR이 월 11,000건이면 0.5%도 월 55건의 revert다.
- ai.engineer 공식 요약도 "통제된 실험이 아님"을 명시한다. 자기 보고 수치이고, 발표 말미에 Grok Bot 홍보가 붙는다(영상 B 댓글: "pure marketing").
- DORA 2024는 AI 도입 증가가 전달 처리량과 안정성에 **부정적** 상관을 보였다고 보고했고 ([DORA 2024](https://dora.dev/research/2024/dora-report/)), 2025년은 AI가 조직의 기존 강점/약점을 증폭한다고 정리한다 ([DORA 2025](https://dora.dev/research/2025/dora-report/)). 영상 B의 결과는 "6개월간 기반에 투자한 팀"의 결과이지, 워크플로를 복사한 팀의 결과가 아니다.

#### 6.7 리뷰 → 이슈 → 수정 PR 자동 루프 (영상 B 16:21)

**P16. 자기 참조 루프의 발산.**
- "AI가 퍼징 → 버그 이슈 → 수정 PR → 오토머지"는 리뷰어가 코드 작성자이자 승인자인 폐쇄 루프다. 리뷰어가 오판하면 "버그 수정"이라는 이름으로 버그가 들어가고, 그걸 다시 "버그"로 잡아 되돌리는 진동이 생길 수 있다. 이 루프에는 사람이 없으므로 발산을 감지하는 외부 신호(SLO, 사용자 불만)가 필수인데 영상 B는 이를 언급하지 않는다.

#### 7.5 린트 거버넌스 (P9, P10, P11 대응)

**규칙 수명주기**
1. 제안: `.ai/corrections.md`에 2회 이상 기록된 클래스만.
2. 측정: 규칙을 `warn`으로 1주 → 위반 건수, 오탐 건수 집계.
3. 승격: 오탐률 < 10%면 `error`. 기존 위반은 같은 PR에서 정리하거나 `// eslint-disable-next-line rule -- 사유, until:YYYY-MM-DD, approved:@name` 형식으로만 허용.
4. 분기 정리: 지난 분기 위반 0건이고 아키텍처로 이미 막힌 규칙은 삭제. 억제 지시어 만료일 지난 것은 CI 실패.
5. **린트 설정 파일과 `.ai/prompts/`는 CODEOWNERS로 보호**. 에이전트가 규칙을 약화시키는 PR은 자동으로 high.

**억제 지시어 만료 검사** `scripts/check-suppressions.sh`
```bash
#!/usr/bin/env bash
# 형식: eslint-disable-next-line <rule> -- <reason>, until:2027-01-31, approved:@handle
TODAY=$(date +%F); FAIL=0
grep -rnE 'eslint-disable|@ts-(ignore|expect-error)|# noqa|# type: ignore' src | while IFS= read -r line; do
  if ! echo "$line" | grep -qE 'until:[0-9]{4}-[0-9]{2}-[0-9]{2}.*approved:@'; then
    echo "사유/만료일/승인자 없는 억제: $line"; FAIL=1
  elif [[ "$(echo "$line" | grep -oE 'until:[0-9-]+' | cut -d: -f2)" < "$TODAY" ]]; then
    echo "만료된 억제: $line"; FAIL=1
  fi
done
exit $FAIL
```

**"린트는 정확성을 못 본다"에 대한 답**: 린트 층 위에 반드시 행동 테스트 + 뮤테이션 점수(7.6)를 둔다. 린트는 리뷰 노이즈를 줄이는 도구지 정확성 보증이 아니다. 영상 B도 린트 "만"이 아니라 아키텍처(Dune) + 검증을 함께 했음을 문서에 명시해 팀이 린트만 복사하지 않게 한다.

#### 7.6 주석 정책의 재설계 (P12 대응)

"99% 금지" 대신 **종류별 정책**:

| 종류 | 정책 | 강제 수단 |
|---|---|---|
| 무엇(what) 설명 | 금지. 이름/타입/함수 추출로 | 리뷰 프롬프트 nit + `/no-comments` 스킬 |
| 왜(why): 비즈니스 제약, 외부 시스템의 비직관적 동작 | 허용, 1~2줄, 가능하면 이슈/ADR 링크 | - |
| 워크어라운드 정당화 | 금지. `// WORKAROUND(#issue, until:date)`만 허용 | 7.5 만료 검사 |
| 에이전트 지시("다음엔 X 하지 마") | 금지. `/correct`로 구조화 | 리뷰 프롬프트에서 탐지 |
| 설계 결정 | 코드 주석 대신 `docs/adr/NNNN-*.md` | PR 템플릿 체크 |
| 공개 API 계약 (JSDoc/docstring) | 필수 | 린트 `require-jsdoc` (public export만) |

ADR 템플릿 (에이전트가 채우게 하는 프롬프트 포함):
```text
# ADR-0012: renderer에서 main 모듈 import 금지
- 상태: 승인 (2026-10-14)
- 맥락: Cursor에서 main 스레드 코드가 renderer 번들에 섞여 long task 발생 (#412)
- 결정: 최상위 디렉토리를 electron-main / electron-renderer로 분리, 상호 import를 린트+depcruise로 금지
- 대안과 기각 사유: (1) 코드 리뷰로 잡기 → 반복 누락 (2) 번들 분석만 → 사후 발견
- 결과: 공유 타입은 shared/로 이동 필요. IPC 클라이언트 신설.
- 강제 수단: eslint boundaries, .dependency-cruiser.cjs (CLAUDE.md 규칙표 #1)
```
에이전트 프롬프트: "아키텍처 결정을 내리면 ADR을 먼저 쓰고 내 승인을 받은 뒤 구현하라. ADR 없이 디렉토리 구조/의존성 방향/공개 API를 바꾸지 않는다."

#### 7.7 검증의 검증 (P13, P14 대응)

**역할 분리**: 스펙(불변식, 속성)은 사람이 쓰거나 최소한 사람이 승인. 에이전트는 구현과 테스트. 5.10의 "assumptions.md 승인 후 spec" 절차가 이것이다.

**뮤테이션 테스트로 에이전트 테스트 검증** (Stryker 예시)
```json
// stryker.config.json
{ "testRunner": "vitest", "mutate": ["src/**/*.ts", "!src/**/*.test.ts"],
  "thresholds": { "high": 80, "low": 60, "break": 60 },
  "incremental": true }
```
CI: 변경된 파일의 뮤테이션 점수가 base보다 5%p 이상 떨어지면 `risk:high` + "테스트가 행동을 검증하지 않음" 코멘트. 에이전트 프롬프트: "테스트를 쓴 뒤 `stryker run --incremental`을 돌려 살아남은 뮤턴트를 보고하라. 살아남은 뮤턴트가 의미 있는 행동이면 테스트를 추가하고, 의미 없으면 그 코드가 죽은 코드인지 확인하라."

**trace validation**: TLA+ 스펙이 있는 플로우는 실제 실행 로그를 스펙에 대조한다 ([Validating Traces of Distributed Programs Against TLA+ Specifications, 2024](https://arxiv.org/abs/2404.16075)). 모델-코드 드리프트를 CI에서 잡는 가장 직접적인 방법.

**결정적 시뮬레이션 / 속성 테스트 품질**: 속성 테스트는 "생성기가 실제로 엣지를 만드는지"를 커버리지 리포트로 확인. UI는 Bombadil(Antithesis, [GitHub](https://github.com/antithesishq/bombadil)) 같은 LTL 기반 속성으로 "상태 전이 규칙"을 적는다.

**형식 검증 적용 기준** (검증 연극 방지):
- 적용: 동시성/분산 상태(알림 동기화, 오프라인 큐), 돈(결제, 정산), 권한 모델, 데이터 마이그레이션 순서.
- 비적용: CRUD 화면, 스타일, 단순 매핑. 여기엔 행동 테스트 + 스크린샷이면 충분.
- 모든 형식 검증 스펙은 `specs/`에 두고 사람 오너를 CODEOWNERS로 지정.

**아티팩트 리뷰 가이드**: 스크린샷/영상은 "존재"가 아니라 "feature map의 어떤 경로를, 어떤 전/후 상태로" 증명하는지 PR 본문에 표로 적게 한다(5.9 보고 형식). 사람은 영상을 보는 대신 표의 "기대 vs 실제"를 본다.

#### 7.8 지표 재설계 (P15 대응)

| 지표 | 왜 | 출처 |
|---|---|---|
| 변경 실패율 (Change Failure Rate) | revert + hotfix + forward-fix + 롤백 모두 포함 | DORA 4 keys |
| 복구 시간 (MTTR) | 오토머지로 사고가 늘어도 빨리 복구되는지 | DORA |
| 결함 탈출률 | 프로덕션에서 발견된 결함 / 전체 결함. revert가 못 세는 "조용한 버그" | QA 표준 |
| 뮤테이션 점수 추이 | 에이전트 테스트가 실제로 행동을 검증하는지 | Stryker/mutmut |
| p95/p99 지연, 번들 크기, 메모리 | 성능 회귀 (영상 B의 "성능 개선"을 자체 측정) | APM |
| AI 코멘트 수용률 | 리뷰어 노이즈 | 7.3 |
| 오토머지 샘플 감사 실패율 | 리뷰어 오판률의 사후 추정 | 7.3 |
| 억제 지시어 수, 린트 규칙 수, CI 시간 | 린트 부채 | 7.5 |
| 사람 미열람 머지 비율 | "아무도 안 읽은 코드"의 양 | - |

**서킷 브레이커**: 변경 실패율 7일 이동평균이 기준의 1.5배를 넘거나, SLO 에러 버짓 번레이트가 임계치를 넘으면 오토머지 라벨 부여를 중단하는 워크플로를 둔다. 복구는 사람이 수동으로.

#### 7.9 자동 루프의 안전장치 (P16 대응)

- 루프 상한: 같은 파일에 대한 "AI 발견 → AI 수정" PR은 7일 내 최대 2회. 초과 시 사람 이슈로 전환.
- 진동 감지: 같은 라인이 7일 내 2회 이상 반대 방향으로 바뀌면 `risk:critical` + 머지 차단.
- 외부 신호 결합: 퍼징이 찾은 "버그"는 실제 사용자 영향(에러율, 크래시 리포트)과 매칭될 때만 오토머지 대상. 매칭 안 되면 사람 확인.
- 기능 플래그 + 카나리: 오토머지된 변경은 기본적으로 플래그 뒤 또는 1% 카나리로 배포, 자동 롤백 조건 명시 ([Google SRE Workbook: Canarying Releases](https://sre.google/workbook/canarying-releases/)).

## 출처

- 영상: [All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI](https://www.youtube.com/watch?v=O_zcc6Xl12g) (AI Engineer, 2026-11-14)
- Aside 문서 원본: `raw/2026-11-14_ai-engineer_all-code-is-slop/original.md`
- 자막: `raw/2026-11-14_ai-engineer_all-code-is-slop/transcript.en.txt`

### 9. 참고 자료

### 영상 및 1차 자료
- 영상 A: https://www.youtube.com/watch?v=Be5b6D1IoLI (실밸개발자, 후속 심화편: https://youtu.be/8H3NwQL-Aew)
- 영상 B: https://www.youtube.com/watch?v=O_zcc6Xl12g / 전문: https://ai.engineer/talks/O_zcc6Xl12g-all-code-is-slop-except-mine
- pstack 플러그인: https://github.com/cursor/plugins/tree/main/pstack (`correct`, `statechart`, `create-verification-skill`, `no-comments`, `principle-encode-lessons-in-structure` 스킬)

### 도구 공식 문서
- Claude Code hooks: https://code.claude.com/docs/en/hooks
- Claude Code `/code-review`: https://code.claude.com/docs/en/code-review-local
- Claude Code ultrareview (`/code-review ultra`, 무료 3회 후 변경 크기별 $5~25 usage credits): https://code.claude.com/docs/en/ultrareview
- claude-code-action: https://github.com/anthropics/claude-code-action (usage.md, security.md)
- Codex GitHub 통합 / `codex review`: https://developers.openai.com/codex/integrations/github , https://developers.openai.com/codex/cli/reference
- CodeRabbit Merge Risk: https://docs.coderabbit.ai/pr-reviews/merge-risk
- eslint-plugin-boundaries: https://github.com/javierbrea/eslint-plugin-boundaries
- ESLint no-restricted-imports: https://eslint.org/docs/latest/rules/no-restricted-imports
- eslint-plugin-eslint-comments: https://github.com/eslint-community/eslint-plugin-eslint-comments
- Bombadil: https://github.com/antithesishq/bombadil
- Stryker: https://stryker-mutator.io

### 산업 사례
- Meta Diff Risk Score: https://engineering.fb.com/2025/08/06/developer-tools/diff-risk-score-drs-ai-risk-aware-software-development-meta , 논문 https://arxiv.org/abs/2410.06351
- Meta RADAR (자동 land 파이프라인, ASE 2026): https://dl.acm.org/doi/10.1145/3832783.3834493
- AWS 형식 기법 적용: https://cacm.acm.org/research/how-amazon-web-services-uses-formal-methods/
- Google SRE 카나리: https://sre.google/workbook/canarying-releases/
- TLA+와 에이전트 워크플로: https://antfly.io/research/agent-formal-verification

### 연구
- LLM 비결정성: https://arxiv.org/abs/2408.04667
- LLM 자기선호 편향: https://arxiv.org/abs/2404.13076
- 간접 프롬프트 인젝션: https://arxiv.org/abs/2302.12173
- Lethal trifecta: https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/
- METR 개발자 생산성 RCT: https://arxiv.org/abs/2507.09089
- AI 어시스턴트와 보안 취약 코드: https://arxiv.org/abs/2211.03622
- Anthropic, AI 보조와 코딩 숙련: https://www.anthropic.com/research/AI-assistance-coding-skills
- DORA 2024 / 2025: https://dora.dev/research/2024/dora-report/ , https://dora.dev/research/2025/dora-report/
- eXtreme Modelling (스펙-구현 갭): https://arxiv.org/abs/2006.00915
- TLA+ trace validation: https://arxiv.org/abs/2404.16075

### 보안 가이드
- GitHub pwn requests: https://securitylab.github.com/research/github-actions-preventing-pwn-requests/
- OWASP GitHub Actions Security Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.html
- OWASP LLM01 Prompt Injection: https://genai.owasp.org/llmrisk/llm01-prompt-injection/

### 커뮤니티 반응 (6장 인용)
- 영상 B YouTube 댓글 (2026-12-04 기준 상위): "20달러 구독으로 이 아웃풋 요구"(2.9K), "verified slop"(2.2K), "모든 작은 변경을 PR로"(1.4K), "시스템 이해 유지 방법"(418), "AI 리뷰 무한 루프"(495)
- Reddit r/ClaudeAI 토론: https://www.reddit.com/r/ClaudeAI/comments/1y0aykc/thoughts_on_all_code_is_slop_except_mine/
- 영상 A YouTube 댓글: "비즈니스 로직 변경 시 코드도 보시나요?", "대규모 레거시 코드베이스 사례 요청", "API 비용은?"
