---
id: loop-pauses-on-a-number
title: 루프마다 스스로 확인하는 멈춤 숫자를 두고, 손으로 끄는 방법을 따로 둔다
type: pattern
scope: agent-task
tags: [loops, automation, backpressure, safety]
source_note: notes/2026-12-14_jonathannen_loop-engineering.md
source_url: "https://jonathannen.com/principles-of-loop-engineering/#9.-make-sure-you-have-stop-triggers-and-a-kill-switch"
author: Jon Williams (Pyn)
tier: T2
source_date: 2026-12-14
valid_as_of: 2026-12-16
model_context: 글은 모델 이름을 들지 않는다. PR 을 만드는 자동화 루프와 자동 머지를 든다
half_life: medium
review_by: 2027-12-16
status: active
superseded_by:
---
## 원칙

반복해서 도는 에이전트 루프에는 루프가 스스로 확인할 수 있는 숫자와 한도를 둔다. 숫자가 한도에 닿으면 루프는 새 일을 시작하지 않고 멈춘다. 글이 든 숫자는 루프의 열린 PR 수와 머지 충돌 수다. 이 숫자는 루프가 견딜 수 있는 퇴행의 양을 숫자로 적은 것이다. 한도는 루프마다 따로 정한다. 그리고 사람이 손으로 루프를 멈추는 방법을 따로 둔다.

## 언제 쓰나

- `/loop`, `/schedule`, cron, CI 처럼 사람이 매번 시작하지 않는 자동화가 PR, 이슈, 문서 변경을 만들 때 쓴다. 글은 PR 을 만드는 루프만 든다. 나머지 적용 예시는 Claude 의 해석이다.
- 사람이 리뷰하고 머지하는 속도보다 에이전트가 만드는 속도가 빠를 때 쓴다.
- 같은 저장소에 루프를 2개 이상 돌릴 때 쓴다. 충돌 수를 멈춤 숫자로 쓴다.
- Claude 의 해석: PR 이 아닌 결과물(문서 페이지, 데이터 행, 메시지)을 만드는 루프에서는 "검토를 기다리는 결과물 수" 를 같은 자리에 둔다. 이 확장은 이 원천에 없다.

## 프롬프트 문장

```text
이 루프는 실행할 때마다 먼저 아래 숫자를 확인해 줘.
- 이 루프가 만든 열린 PR 수: 한도 <L>개
- 이 루프의 PR 중 머지 충돌이 난 수: 한도 <K>개
둘 중 하나라도 한도에 닿으면 새 작업을 시작하지 말고, 어느 숫자가 얼마였는지 1줄만 남기고 이번 실행을 끝내 줘.
루프를 손으로 끄는 방법(<파일 이름이나 명령>)도 실행 기록 첫 줄에 적어 줘.
<파일 경로> 가 있으면 아무것도 하지 말고 끝내 줘.
```

## 근거

- 글은 큐에 PR 이 500개 쌓여 있으면 PR 을 더 만들 이유가 없고, 어느 깊이를 넘으면 충돌과 정체를 부른다고 적는다. [글](https://jonathannen.com/principles-of-loop-engineering/#1.-backpressure)
- 글의 가장 쉬운 방법: 루프마다 열린 PR 의 한도 L 을 두고, 열린 PR 이 L 에 닿으면 그 루프를 멈춘다. "Every loop has an L of its own." [글](https://jonathannen.com/principles-of-loop-engineering/#1.-backpressure)
- 저자는 버그 수정, 패치, 모니터링, FIXME 자동화를 두면 점심까지 큐를 채운다고 적고, 그래서 각각에 열린 PR 한도를 둔다고 적는다. [글](https://jonathannen.com/principles-of-loop-engineering/#1.-backpressure)
- 저자는 코딩 에이전트의 쓰기 소유권을 보장하기 어려워 머지 충돌 수를 대리 지표로 보고, 임계치에 닿으면 루프를 멈춘다고 적는다. [글](https://jonathannen.com/principles-of-loop-engineering/#2.-avoid-cycles)
- 글은 두 멈춤 트리거를 이렇게 묶는다. "Both are the tolerance for regression from the top of this post, written as a number the loop can check." [글](https://jonathannen.com/principles-of-loop-engineering/#9.-make-sure-you-have-stop-triggers-and-a-kill-switch)
- 글은 킬 스위치를 사람이 손으로 루프를 멈추는 것으로 정의하고, 토요타의 안돈 줄에 비유한다. 저자는 PR 이 잘못되면 라인을 멈추고 도구를 고친 뒤 계속한다. [글](https://jonathannen.com/principles-of-loop-engineering/#9.-make-sure-you-have-stop-triggers-and-a-kill-switch)
- 관련 글에서 저자는 디지털 칸반에서는 WIP 한도가 가장 먼저 꺼지거나 무시된다고 적고, 에이전트가 시작 비용을 프롬프트 1개로 줄여 남아 있던 backpressure 마저 없앴다고 적는다. [관련 글](https://jonathannen.com/the-importance-of-backpressure/)
- 합의: 관련 카드 `name-workflow-shape-and-stop-condition` 은 워크플로우 프롬프트에 멈춤 조건을 적으라고 한다. 이 카드는 한 번 도는 워크플로우가 아니라 계속 도는 루프의 멈춤 조건을 말한다.
- 합의: 관련 카드 `show-real-limits-avoid-undersized-budgets` 는 강제되는 한도를 안전장치로 남기라고 한다.
- 주의: 한도 L 과 충돌 임계치의 구체적 값은 이 원천에 없다. 저자는 루프가 한도에 얼마나 자주 닿는지는 PR 이 얼마나 빨리 처리되는지에 달렸다고 적는다. [글](https://jonathannen.com/principles-of-loop-engineering/#1.-backpressure)
- 주의: 저자는 각주에서 더 정교한 시스템은 점진적 backpressure 를 쓸 수 있지만 자기 경우에는 필요하지 않았다고 적는다. [글 각주 1](https://jonathannen.com/principles-of-loop-engineering/#fn1)
- 주의: 프롬프트 문장의 "파일이 있으면 끝낸다" 는 킬 스위치를 만드는 한 방법으로 Claude 가 고른 것이다. 글은 킬 스위치의 구현을 적지 않는다. 프롬프트 문장으로 거는 멈춤은 강제가 아니다. 스케줄러나 스크립트 쪽에서 확인하면 강제가 된다.
- 주의: 수치와 운영 방식은 저자 1명의 자기 보고다.
