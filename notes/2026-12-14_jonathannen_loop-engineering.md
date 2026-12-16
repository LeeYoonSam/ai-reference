---
title: "Principles of Loop Engineering: 에이전트 루프를 만들고 시험할 때의 원칙 9개"
doc_id: web-jonathannen-loop-engineering
doc_type: article-reference
source_url: https://jonathannen.com/principles-of-loop-engineering/
channel: jonathannen.com
speakers: [Jon Williams]
published: 2026-12-14
related_sources:
  - https://jonathannen.com/the-importance-of-backpressure/
  - https://jonathannen.com/missing-parts-of-the-loop/
  - https://jonathannen.com/codebase-is-the-harness/
  - https://jonathannen.com/cold-cases/
  - https://jonathannen.com/start-with-one/
  - https://jonathannen.com/views-of-the-same-thing/
  - https://jonathannen.com/build-your-own-lightsaber/
  - https://jonathannen.com/tunnel-vision/
  - https://jonathannen.com/never-pick-it-up-twice/
  - https://jonathannen.com/one-hundred-and-fifty/
  - https://arxiv.org/abs/2608.21884
summarized: 2026-12-16
summarizer: Claude
raw:
  dir: raw/2026-12-14_jonathannen_loop-engineering/
  html_sha256: 8c7175c5a59e5d9eb0bc58387635aa1e1c50eb8e8a1cdce7f3d2f31a9cda909b
tags: [loops, automation, multi-agent, verification, review]
valid_as_of: 2026-12-16
---

# Principles of Loop Engineering: 에이전트 루프를 만들고 시험할 때의 원칙 9개

## 한 줄 요약

글은 AI 가 스스로 일하고, 결과를 평가하고, 고치는 일을 되풀이하는 루프를 설계하는 일을 loop engineering 이라고 부르고, 루프가 나아지는 쪽으로 계속 가고 그렇지 않을 때 멈추거나 고쳐지게 하는 원칙 9개를 적는다.

## TL;DR

- **전제는 2가지다.** 무엇을 향해 반복하는지에 대한 강한 이해(가능하면 잴 수 있는 목표)와, 어느 정도의 퇴행을 견디는 힘이다. 견디는 힘은 결과를 알고, 잴 수 있고, 시험하고 되돌릴 수 있다는 뜻이다.
- **목표는 완벽이 아니라 meta-stability 다.** 글은 시스템이 한 시점에 정확한 것보다 적응할 수 있는 것이 더 중요하다고 적는다.
- **원칙 9개:** backpressure, 루프 사이의 순환 피하기, 루프 닫기, 루프마다 목적 하나, 코드베이스가 하네스, 빼는 루프, 느린 피드백은 루프를 불안정하게 함, 루프는 자기 지시를 고치지 못함, 멈춤 트리거와 킬 스위치.
- **멈춤 트리거 2개가 퇴행 허용치를 숫자로 쓴 것이다.** 열린 PR 이 한도에 닿으면 멈추고, 머지 충돌이 임계치에 닿으면 멈춘다.
- **사례는 저자의 회사 Pyn 이다.** 하루 100 PR 을 머지한 날 23개가 자동 머지였다. 저자는 하루에 리뷰하는 양을 유지하면서 처리량을 늘리는 것이 목표라고 적고, 200 PR 으로 올린 방법은 리뷰를 늘린 것이 아니라 자동 머지 과정을 개선한 것이라고 적는다.

## 핵심 원칙

### 전제: 목표와 퇴행 허용치

- 글은 루프가 돌려면 먼저 "a strong understanding of what you are iterating towards" 가 있어야 한다고 적는다. 목표는 가능하면 직접이든 간접이든 잴 수 있거나 관찰할 수 있어야 한다. [글](https://jonathannen.com/principles-of-loop-engineering/)
- 글은 목표가 완벽을 향한 느린 행진일 수 없다고 적는다. 소프트웨어는 복잡하고 사용자는 변덕스럽고 세상은 바뀐다. 시스템이 국소 최대에 머무르는 것도 원하지 않는다. "The goal isn't absolute, it's meta-stability." [글](https://jonathannen.com/principles-of-loop-engineering/)
- 그래서 두 번째 전제는 "tolerance for a level of regression" 이다. 결과를 이해하고 잴 수 있으며, 변경을 시험하고 통제하고 되돌릴 수 있어야 한다. 되돌리기는 앞으로만 고치는 것이나 실제 revert 다. [글](https://jonathannen.com/principles-of-loop-engineering/)

### 1. Backpressure

- 큐에 PR 이 500개 쌓여 있으면 PR 을 더 만들 이유가 없다. 쌓인 양이 어느 깊이를 넘으면 충돌과 정체를 부른다. [글](https://jonathannen.com/principles-of-loop-engineering/#1.-backpressure)
- Backpressure 는 느린 쪽이 빠른 쪽에게 기다리라고 알리는 것이다. 여기서 느린 쪽은 리뷰하고 머지하는 저자 자신이다. [글](https://jonathannen.com/principles-of-loop-engineering/#1.-backpressure)
- 가장 쉬운 방법은 루프마다 열린 PR 의 한도 L 을 두는 것이다. 열린 PR 이 L 에 닿으면 그 루프는 멈춘다. 루프마다 L 이 다르다. 버그 수정, 패치, 모니터링, FIXME 자동화는 두면 점심까지 큐를 채운다. [글](https://jonathannen.com/principles-of-loop-engineering/#1.-backpressure)
- 처리량 식: T = C / (1 − A). C 는 엔지니어가 한 기간에 리뷰할 수 있는 양, A 는 자동 머지 비율이다. A 가 100% 에 가까워지면 리뷰 용량은 더는 한계가 아니고, CI/CD 속도와 사용자가 변경을 받아들이는 능력 같은 다른 병목이 지배한다. [글](https://jonathannen.com/principles-of-loop-engineering/#1.-backpressure)
- 저자는 자동 머지가 목표지만 절대적이지 않다고 적는다. 모든 것이 자동 머지되면 안 된다. [글](https://jonathannen.com/principles-of-loop-engineering/#1.-backpressure)
- 관련 글은 사람 쪽 backpressure 도 적는다. 열린 PR 한도를 정하고 한도에 닿으면 새 일을 시작하지 않고 리뷰, 수정, 머지, 닫기를 한다. 자동 에이전트에게는 따로 한도를 준다. 뽀모도로로 시간을 제한하고 타이머가 울리면 큐를 비운다. [관련 글](https://jonathannen.com/the-importance-of-backpressure/)

### 2. 루프 사이의 순환을 피한다

- 루프마다 따로 소유하는 출력이 있어야 한다. 두 에이전트가 같은 자산을 소유하면 진동이 생길 수 있다. A 가 X 를 바꾸고 B 가 되돌리고, 그것이 반복된다. 시스템이 불안정해지고 토큰을 이득 없이 쓴다. [글](https://jonathannen.com/principles-of-loop-engineering/#2.-avoid-cycles)
- 피드백 루프는 본래 순환한다. 피할 순환은 루프 사이의 쓰기 소유권과 의존성에 있는 순환이다. 에이전트 루프들을 DAG 로 생각하고 출력이 다음 에이전트로 흐르게 하며 되돌아오지 않게 한다. [글](https://jonathannen.com/principles-of-loop-engineering/#2.-avoid-cycles)
- 예: 키워드 조사 루프만 키워드 데이터를 쓴다. 다른 에이전트는 그 데이터를 소비해 다음 결과물을 만든다. 글은 이런 독립된 "research" 자산이 루프를 시작하기 좋은 곳이라고 적는다. [글](https://jonathannen.com/principles-of-loop-engineering/#2.-avoid-cycles)
- 코딩 에이전트는 소유권을 보장하기 어렵다. 저자는 머지 충돌 수를 대리 지표로 보고, 임계치에 닿으면 루프를 멈춘다. [글](https://jonathannen.com/principles-of-loop-engineering/#2.-avoid-cycles)

### 3. 루프를 닫는다

- 내보내고 피드백을 받지 않는 기능은 열린 루프다. 시스템은 열린 루프를 꽤 많이 견디지만, 어느 지점을 넘으면 무너진다. 그 지점은 보통 완만한 하락이 아니라 절벽이다. [글](https://jonathannen.com/principles-of-loop-engineering/#3.-close-the-loop)
- 루프를 도입한 많은 엔지니어가 절반만 만들었다. 루프가 기능을 내보내고, 아무도 그 기능이 프로덕션에서 어떻게 쓰이는지 보지 않는다. [글](https://jonathannen.com/principles-of-loop-engineering/#3.-close-the-loop)
- 이상은 루프를 가치나 매출에 묶는 것이지만 대부분의 경우 멀다. 저자는 사용량과 버그처럼 믿는 지표로 시작하고, 피드백이 흐르면 더한다. [글](https://jonathannen.com/principles-of-loop-engineering/#3.-close-the-loop)
- 사례: Pyn 의 에이전트는 PostHog 세션 녹화를 보고 문제를 찾아 고친다. 한 사용자가 들어가서 무언가를 바꾸고 돌아가 오래된 데이터를 본 것, 다른 사용자가 에러 메시지가 나오지 않아 로그인에 애먹은 것을 찾았다. 리뷰 봇의 도움을 받아 둘 다 진단하고 고쳤다. [글](https://jonathannen.com/principles-of-loop-engineering/#3.-close-the-loop)

### 4. 루프마다 목적 하나

- 루프마다 잴 수 있는 목적을 하나 준다. 찾기, 만들기, 문서화, 측정을 한 루프에 묶은 "mega loop" 를 피한다. 끝에 일을 덧붙이게 되고 루프의 목표가 흐려진다. [글](https://jonathannen.com/principles-of-loop-engineering/#4.-give-loops-a-purpose)
- 에이전트는 tunnel vision 이 있다. 변경과 지원 문서를 함께 만들면 그 기능에 과한 비중을 준다. 작은 변경에 긴 주석을 다는 것이 그 예다. [글](https://jonathannen.com/principles-of-loop-engineering/#4.-give-loops-a-purpose)
- 대신 지원 문서는 별도 루프로 둔다. 그 루프의 목표는 특정 기능이 아니라 문서 전체의 완성도다. 저자의 문서 루프는 일정에 따라 돌고, 최근 변경 몇 개를 집어 문서를 고치기 전에 기능 전체를 본다. 그 변경을 만든 작업을 보지 않았으므로 어느 쪽에도 이해관계가 없다. [글](https://jonathannen.com/principles-of-loop-engineering/#4.-give-loops-a-purpose)
- 어떤 루프는 임시이거나 간헐적일 수 있다. 성능은 변경마다 보지 않고 별도 루프로 두는 편이 전체 성능에 나을 수 있다. [글](https://jonathannen.com/principles-of-loop-engineering/#4.-give-loops-a-purpose)

### 5. 코드베이스가 하네스다

- 하네스를 코드베이스 안에 두면 하네스가 코드베이스와 함께 나아진다. Pyn 의 봇은 각자의 markdown 파일, 데이터베이스, MCP 를 갖고, 모두 제품과 같은 모노레포에 있다. 코드 리뷰도 그 안에 있다. 제품을 바꾸는 에이전트가 같은 방식으로 하네스를 바꿀 수 있다. [글](https://jonathannen.com/principles-of-loop-engineering/#5.-the-codebase-is-the-harness)
- 고친 뒤 에이전트가 고침이 통했는지 확인하고, 지시가 그에 맞게 바뀐다. 지시는 코드 옆 저장소에 있어서, 비슷한 문제를 찾아 나서고 새 코드에 들어오지 않게 바꿀 수 있다. [글](https://jonathannen.com/principles-of-loop-engineering/#5.-the-codebase-is-the-harness)
- "A bug fix fixes one bug. A change to the instructions applies to every change after it". [글](https://jonathannen.com/principles-of-loop-engineering/#5.-the-codebase-is-the-harness)
- 처음에는 손으로 한다. 저자는 하루의 절반을 하네스에 쓴다. 처음엔 느리고, 그 뒤 갚아 주며 모델 출시마다 더 갚아 준다. [글](https://jonathannen.com/principles-of-loop-engineering/#5.-the-codebase-is-the-harness)
- 스스로 나아지는 부분은 아직 일부다. 지원 문서, 패치, 고객이 보고한 버그는 저자 없이 돈다. 큰 방향은 여전히 사람이 정한다. [글](https://jonathannen.com/principles-of-loop-engineering/#5.-the-codebase-is-the-harness)

### 6. 루프는 뺄 수 있어야 한다

- 어느 루프든 코드를 지울 수 있는가? 기능을 폐기하고, 리팩터링하고, TODO 를 지우는가? 그런 루프가 없으면 루프는 불완전하다. [글](https://jonathannen.com/principles-of-loop-engineering/#6.-a-loop-has-to-be-able-to-subtract)
- 저자는 리팩터링부터 시작하라고 적는다. 공유 유틸리티와 전역 스타일은 병렬성을 해친다. 그래서 DRY 보다 오래 코드 반복을 허용하고 나중에 리팩터링을 한 번 돈다. 그 리팩터링이 하나의 루프가 될 수 있다. [글](https://jonathannen.com/principles-of-loop-engineering/#6.-a-loop-has-to-be-able-to-subtract)
- 오래된 백로그도 같다. 몇 년 동안 여러 번 집었다 내려놓은 버그는 "stale inventory" 다. 시스템이 치우게 한다. [글](https://jonathannen.com/principles-of-loop-engineering/#6.-a-loop-has-to-be-able-to-subtract)
- 하네스도 빼야 한다. 모델 출시마다 AI 의 실수가 옮겨 가서, 지난 분기에 꼭 필요했던 hook 이 이번 분기에는 잡음이다. 저자는 도구를 만드는 만큼 쉽게 지운다. [글](https://jonathannen.com/principles-of-loop-engineering/#6.-a-loop-has-to-be-able-to-subtract)

### 7. 느린 피드백은 루프를 불안정하게 한다

- 피드백을 늦게 받는 루프는 아직 재지 않은 퇴행 위에 계속 쌓는다. 측정이 올 때쯤 되돌릴 것이 더 많다. 제어 이론에서 지연된 피드백은 불안정 위험을 키운다. 불안정 여부는 이득(교정 하나의 크기와 빈도)에도 달렸다. [글](https://jonathannen.com/principles-of-loop-engineering/#7.-slow-feedback-makes-a-loop-unstable)
- 가장 짧은 루프는 PR 전에 돈다. 파일을 쓸 때마다 PostToolUse hook 이 린트를 돌리고, 에러 메시지는 프롬프트로 쓰여 있다. 에이전트가 읽고 같은 흐름에서 고친다. [글](https://jonathannen.com/principles-of-loop-engineering/#7.-slow-feedback-makes-a-loop-unstable)
- 다음은 빌드다. 하루 100 PR 에서 1월의 CI 는 빌드 13시간이 넘었다. 몇 주 만에 빌드를 10분에서 90초로 줄였다. 더 큰 이득은 경합이 줄어든 것이다. [글](https://jonathannen.com/principles-of-loop-engineering/#7.-slow-feedback-makes-a-loop-unstable)
- 빌드 뒤에는 cold read 가 있다. PR 설명을 보지 않은 에이전트가 diff 만으로 변경을 설명하고, 판사가 둘이 얼마나 맞는지 등급을 매긴다. PR 이 막힐 때마다 그 경로를 고쳤다. [글](https://jonathannen.com/principles-of-loop-engineering/#7.-slow-feedback-makes-a-loop-unstable)
- 롤백과 테스트도 피드백이지만, 사용자 루프가 실제로 얼마나 오래 걸리는지 주의하라고 적는다. [글](https://jonathannen.com/principles-of-loop-engineering/#7.-slow-feedback-makes-a-loop-unstable)

### 8. 루프는 자기 지시를 고치지 못한다

- 상위 감독 루프는 하위 루프의 지시를 고칠 수 있다. 지시를 바꾸는 루프는 그 지시를 따르는 루프와 다른 루프다. [글](https://jonathannen.com/principles-of-loop-engineering/#8.-the-loop-cannot-rewrite-its-own-instructions)
- 같은 분리를 다른 곳에도 둔다. PR 을 리뷰하는 에이전트는 그 PR 을 쓰지 않았고, 리뷰는 다른 모델로 돈다. cold read 는 diff 와 코드베이스만으로 일한다. 문서 루프도 같은 경우다. [글](https://jonathannen.com/principles-of-loop-engineering/#8.-the-loop-cannot-rewrite-its-own-instructions)
- 저자도 지시를 고친다. PR 을 리뷰하다 AI 가 실수를 되풀이하면, 그 실수를 통과시킨 프롬프트, skill, 린트 규칙을 바꾼다. [글](https://jonathannen.com/principles-of-loop-engineering/#8.-the-loop-cannot-rewrite-its-own-instructions)

### 9. 멈춤 트리거와 킬 스위치

- 멈춤 트리거 2개: 열린 PR 이 한도에 닿으면 멈춘다. 머지 충돌이 임계치에 닿으면 멈춘다. "Both are the tolerance for regression from the top of this post, written as a number the loop can check." [글](https://jonathannen.com/principles-of-loop-engineering/#9.-make-sure-you-have-stop-triggers-and-a-kill-switch)
- 자동 머지에도 트리거가 있다. 평가자가 PR 마다 몇 명이 봐야 하는지 정한다. 아키텍처, 보안, 인터페이스 변경은 거기서 멈추고 저자를 기다린다. cold read 등급이 A 아래인 PR 은 자동 머지되지 않는다. [글](https://jonathannen.com/principles-of-loop-engineering/#9.-make-sure-you-have-stop-triggers-and-a-kill-switch)
- 킬 스위치는 사람이 손으로 루프를 멈추는 것이다. 토요타의 안돈 줄처럼, 저자는 PR 이 잘못되면 라인을 멈추고 도구를 고친 뒤 계속한다. [글](https://jonathannen.com/principles-of-loop-engineering/#9.-make-sure-you-have-stop-triggers-and-a-kill-switch)
- 이미 내보낸 것에 대해서는 배포가 싸고 롤백이 쉬워야 한다. 그래야 더 세게 밀 자신이 생긴다. [글](https://jonathannen.com/principles-of-loop-engineering/#9.-make-sure-you-have-stop-triggers-and-a-kill-switch)

## 사례·수치

| 항목 | 값 | 출처 |
|---|---|---|
| 하루 100 PR 머지한 날 | 23개 자동 머지, 77개 손 머지. 77 / (1 − 0.23) = 100 | [글](https://jonathannen.com/principles-of-loop-engineering/#1.-backpressure) |
| 하루 200 PR 으로 올린 방법 | 리뷰를 늘리지 않고 자동 머지 과정을 개선. 리뷰는 오히려 줄었다 | [글](https://jonathannen.com/principles-of-loop-engineering/#1.-backpressure) |
| 자동 머지 60% 일 때 | 같은 77건 리뷰로 하루 약 190 PR (각주 2) | [글](https://jonathannen.com/principles-of-loop-engineering/) |
| 저자의 리뷰 목표 | 하루 10건의 자세한 리뷰 (각주 3) | [글](https://jonathannen.com/principles-of-loop-engineering/) |
| 1월 CI | 하루 100 PR 에서 빌드 13시간 초과 | [글](https://jonathannen.com/principles-of-loop-engineering/#7.-slow-feedback-makes-a-loop-unstable) |
| 빌드 시간 | 몇 주 만에 10분에서 90초. 그중 1/3 은 에이전트가 push 전에 돌린 검사를 git trailer 에 적고 PR 빌드가 그 검사를 건너뛴 덕이다. main 은 다시 모두 돌린다 (각주 4) | [글](https://jonathannen.com/principles-of-loop-engineering/#7.-slow-feedback-makes-a-loop-unstable) |
| cold read 등급 C 이하 비율 | 9월 33%, 10월 15%, 11월 8%. 같은 기간 PR 중앙값이 106줄에서 37줄로 줄었다. 크기 구성을 고정하면 28%, 13%, 10% (각주 5) | [글](https://jonathannen.com/principles-of-loop-engineering/#7.-slow-feedback-makes-a-loop-unstable) |
| cold read 전체 | PR 1,894개 중 A 73.5%, B 11.4%, C 14.3%, D 13건, F 3건. 의미 있는 불일치는 설명에 없는 diff 동작 242, 모순 97, diff 에 근거 없는 주장 21 | [관련 글](https://jonathannen.com/cold-cases/) |
| 첫 자동 머지 | 마이너 패치 버전 올림 1건. 믿는 단위 테스트, 싼 배포, 쉬운 롤백, 충분한 관찰이 전제였다 | [관련 글](https://jonathannen.com/start-with-one/) |

## 프롬프트 템플릿

아래는 Claude 가 이 노트의 원칙을 루프 설계 요청으로 묶은 것이다. 글에 있는 문장이 아니다.

```text
이 루프를 만들기 전에 아래 표를 먼저 채워서 보여 줘. 내가 확인한 뒤에 만든다.

1. 목적: 이 루프가 올리려는 숫자 1개와 그 숫자를 어디서 읽는지.
2. 쓰는 출력: 이 루프만 쓰는 파일, 폴더, 데이터. 다른 루프나 사람이 같은 곳을 쓰는지 확인한 결과.
3. 피드백: 루프의 결과가 실제로 쓰였는지 무엇으로 아는지. 그 신호가 결과 뒤 얼마 만에 오는지.
4. 멈춤 트리거: 루프가 스스로 확인할 숫자와 한도. 예: 열린 PR 수, 머지 충돌 수, 실패한 실행 수.
5. 킬 스위치: 내가 손으로 멈추는 방법 1줄.
6. 되돌리기: 이 루프의 결과를 되돌리는 방법.
7. 지시 파일: 이 루프의 지시가 있는 경로. 이 루프는 그 파일을 고치지 않는다.

채울 수 없는 칸이 있으면 지어내지 말고 비워 두고 이유를 적어 줘.
```

## 체크리스트

아래는 Claude 가 원칙 9개를 점검 질문으로 바꾼 것이다. 글에 있는 목록이 아니다.


- 루프마다 잴 수 있는 목적이 1개인가.
- 루프가 쓰는 출력마다 쓰는 루프가 1개인가. 루프의 흐름이 거꾸로 돌아오지 않는가.
- 루프가 내보낸 결과의 사용량이나 버그 신호가 루프로 돌아오는가.
- 코드나 기능을 지우는 루프가 하나라도 있는가. 하네스의 낡은 hook 과 도구를 지우는가.
- 가장 짧은 피드백(파일 쓰기 뒤 린트)부터 빌드, 리뷰, 사용자까지 피드백이 얼마나 늦게 오는지 아는가.
- 루프의 지시를 고치는 쪽이 그 지시를 따르는 루프가 아닌가.
- 루프가 스스로 확인하는 멈춤 숫자와 사람이 손으로 멈추는 방법이 있는가.
- 배포가 싸고 롤백이 쉬운가.

## 주의·한계

- 글은 저자 1명과 회사 1곳(Pyn)의 운영 경험이다. 수치는 저자의 자기 보고다. 비교 실험은 이 원천에 없다.
- cold read 의 C 이하 비율 하락은 같은 기간 PR 크기가 줄어든 효과와 섞여 있다. 저자도 크기 구성을 고정한 값(28%, 13%, 10%)을 함께 적는다.
- 글은 모델 이름을 들지 않는다. 리뷰를 "a different model" 로 돌린다고만 적는다.
- 원칙 9의 "Both are the tolerance for regression ... written as a number" 는 원칙 1, 2 의 멈춤 조건을 가리킨다. 한도 L 이나 충돌 임계치의 구체적 값은 이 원천에 없다.
- 본문에는 게시일이 보이지 않는다. 게시일 2026-12-14 는 페이지 메타데이터(JSON-LD datePublished)와 썸네일 파일 이름에서 읽었다.
- 용어의 맥락: arXiv 논문 "Loop Engineering: Building Blocks, Adoption, and Impact" (v1 2026-08-22, 저장한 페이지는 2026-10-22 의 v3) 는 실무자들이 2026년 6월에 이 용어를 쓰기 시작했다고 적는다. 논문의 회색 문헌 검토는 잘 설계된 루프의 공통 요소로 일정이나 저장소 이벤트로 시작, 기계가 확인하는 멈춤 조건, 영속 상태 파일, 검증 서브에이전트, 토큰 예산, 사람에게 넘기는 지점을 든다. 논문은 이 자료들이 주장된 이득의 체계적 증거를 주지 않는다고 적는다. 이 내용은 초록만 읽은 것이다. [arXiv](https://arxiv.org/abs/2608.21884)

## 출처

- 원문: Jon Williams, "Principles of Loop Engineering", 2026-12-14. https://jonathannen.com/principles-of-loop-engineering/
- 저자: Culture Amp 와 Pyn 의 공동창업자다. [about](https://jonathannen.com/about/)
- 같은 저자의 관련 글(원문이 근거로 링크): [The Importance of Backpressure](https://jonathannen.com/the-importance-of-backpressure/), [Many loop engineers are missing the most important parts of the loop](https://jonathannen.com/missing-parts-of-the-loop/), [The Codebase Is the Harness](https://jonathannen.com/codebase-is-the-harness/), [How effective are Cold Reads for Agentic Review?](https://jonathannen.com/cold-cases/), [Start With One](https://jonathannen.com/start-with-one/), [Views of the Same Thing](https://jonathannen.com/views-of-the-same-thing/), [Build Your Own Lightsaber](https://jonathannen.com/build-your-own-lightsaber/)
- 용어 맥락: Lulla 외, "Loop Engineering: Building Blocks, Adoption, and Impact", arXiv 2608.21884, v1 2026-08-22, v3 2026-10-22.
