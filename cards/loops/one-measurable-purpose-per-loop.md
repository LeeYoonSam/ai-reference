---
id: one-measurable-purpose-per-loop
title: 루프마다 잴 수 있는 목적을 하나만 준다. 일을 덧붙인 큰 루프를 만들지 않는다
type: principle
scope: agent-task
tags: [loops, automation, goal, scope]
source_note: notes/2026-12-14_jonathannen_loop-engineering.md
source_url: "https://jonathannen.com/principles-of-loop-engineering/#4.-give-loops-a-purpose"
author: Jon Williams (Pyn)
tier: T2
source_date: 2026-12-14
valid_as_of: 2026-12-16
model_context: 글은 모델 이름을 들지 않는다. 기능 개발 루프와 일정에 따라 도는 문서 루프를 든다
half_life: medium
review_by: 2027-12-16
status: active
superseded_by:
---
## 원칙

루프마다 잴 수 있는 목적을 하나 준다. 찾기, 만들기, 문서화, 측정을 한 루프에 묶으면 끝에 일을 덧붙이게 되고 루프의 목표가 흐려진다. 에이전트는 지금 하는 기능을 세상에서 가장 중요한 것으로 보는 터널 시야가 있다. 그래서 변경과 문서를 함께 만들게 하면 그 기능에 과한 비중을 준다. 문서는 문서 전체를 목표로 하는 별도 루프로 뺀다. 성능도 별도 루프로 두는 편이 나을 수 있다. 별도 루프는 변경을 만든 작업을 보지 않았으므로 그 변경에 이해관계가 없다.

## 언제 쓰나

- 반복해서 도는 자동화를 설계하거나, 이미 도는 루프에 일을 하나 더 붙이려 할 때 쓴다.
- 에이전트가 작은 변경에 긴 주석이나 과한 문서를 붙일 때 원인을 찾는 데 쓴다.
- 문서와 성능처럼 변경마다 보면 시야가 좁아지는 일을 어디에 둘지 정할 때 쓴다. 글은 리팩터링도 별도 루프로 두지만, 그 이유는 시야가 아니라 빼는 루프가 필요해서다(원칙 6).

## 프롬프트 문장

```text
이 루프의 목적을 숫자 1개로 적어 줘. 그 숫자를 어디서 읽는지도 적어 줘.
목적과 직접 관계없는 일(문서 갱신, 성능 확인, 정리)은 이 루프에 넣지 말고, 별도 루프 후보로 목록만 적어 줘.
별도 루프 후보마다, 그 루프가 전체 대상(예: 문서 사이트 전체)을 목표로 할 때의 목적 숫자를 1줄로 적어 줘.
```

## 근거

- 글의 원칙 4: "Give each loop a single, measurable purpose. That's what makes the AI successful." [글](https://jonathannen.com/principles-of-loop-engineering/#4.-give-loops-a-purpose)
- 글은 찾기, 만들기, 문서화, 측정을 한 루프에 묶는 "mega loops" 를 피하라고 적는다. 루프 끝에 일을 덧붙이게 되어 다루기 어려워지고, 루프의 목표가 점점 흐려진다. [글](https://jonathannen.com/principles-of-loop-engineering/#4.-give-loops-a-purpose)
- 글은 에이전트에게 터널 시야가 있다고 적는다. 변경과 지원 문서를 함께 만들면 그 기능에 과한 비중을 주고, 작은 변경에 긴 주석을 단다. [글](https://jonathannen.com/principles-of-loop-engineering/#4.-give-loops-a-purpose)
- 대신 지원 문서는 별도 루프로 둔다. 그 루프의 목표는 특정 기능이 아니라 문서 전체의 완성도다. 저자의 문서 루프는 일정에 따라 돌고, 최근 변경 몇 개를 집어 문서를 고치기 전에 기능 전체를 본다. "It never saw the tasks that made those changes, so it has no stake in any of them." [글](https://jonathannen.com/principles-of-loop-engineering/#4.-give-loops-a-purpose)
- 글은 어떤 루프는 임시이거나 간헐적일 수 있다고 적는다. 성능은 변경마다 보면 보이지 않을 수 있고, 별도 루프로 두는 편이 전체 성능에 나을 수 있다. [글](https://jonathannen.com/principles-of-loop-engineering/#4.-give-loops-a-purpose)
- 글의 전제: 루프가 돌려면 무엇을 향해 반복하는지에 대한 강한 이해가 먼저 있어야 하고, 목표는 가능하면 잴 수 있거나 관찰할 수 있어야 한다. [글](https://jonathannen.com/principles-of-loop-engineering/)
- 합의: 관련 카드 `delegate-goal-not-task` 는 개별 작업 대신 목표를 주라고 한다. 이 카드는 그 목표를 루프마다 하나로 제한하라고 한다.
- 합의: 관련 카드 `grade-outside-session` 은 작업한 세션에게 채점을 맡기지 않는다. 별도 문서 루프가 변경을 만든 작업을 보지 않는다는 점이 같은 생각이다. 이 연결은 이 카드의 해석이다.
- 주의: 운영 방식은 저자 1명의 자기 보고다. 목적을 하나로 줄인 효과를 잰 값은 이 원천에 없다.
