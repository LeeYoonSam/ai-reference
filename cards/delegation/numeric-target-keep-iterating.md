---
id: numeric-target-keep-iterating
title: 최적화는 목표 숫자를 주고 닿을 때까지 재고 고치게 한다
type: prompt
scope: agent-task
tags: [delegation, optimization, goal, verification]
source_note: notes/2026-12-23_boris-cherny_how-i-use-claude-code.md
source_url: "https://x.com/bcherny/status/2135821801209184764"
author: Boris Cherny (Anthropic)
tier: T1
source_date: 2026-12-23
valid_as_of: 2026-12-24
model_context: 글은 Opus 5.6 을 지금 모델의 예로 든다
half_life: short
review_by: 2027-03-24
status: active
superseded_by:
---
## 원칙

최적화를 맡길 때 방법 대신 숫자와 멈출 때를 준다. Claude 가 스스로 프로파일하고, 고치고, 다시 잰다. 잴 방법이 없으면 이 방식은 돌지 않는다. 마지막 문장은 이 카드의 해석이다.

## 언제 쓰나

- 빌드 시간, CI 시간, 번들 크기, 화면이 뜨는 시간처럼 숫자로 잴 수 있을 때 쓴다.
- 숫자를 재는 명령이 아직 없으면 그 명령부터 만들게 한다. 이 항목은 이 카드의 해석이다.

## 프롬프트 문장

```text
[화면이나 작업] 이 [목표 숫자. 예: 500ms] 안에 끝나게 해 줘.
먼저 지금 값을 재고, 재는 명령을 알려 줘. 목표에 닿을 때까지 고치고 다시 재기를 반복해 줘.
기존 동작이 바뀌지 않았는지도 매번 확인해 줘.
목표에 닿지 못하면 가장 좋았던 값과 남은 병목을 보고해 줘.
```

## 근거

- 글은 Opus 4.8 부터 Claude 가 최적화를 아주 잘한다고 적는다. CI 시간, 번들 크기, 제품 성능에 쓴다. [10/](https://x.com/bcherny/status/2135821801209184764)
- 글의 예: "make it so when I click the blue button the page loads in <500ms. keep iterating and testing till you hit that". [10/](https://x.com/bcherny/status/2135821801209184764)
- 글은 확인할 방법을 주는 팁과 함께 쓰는 것이 특히 중요하다고 적는다. Claude 가 끝에서 끝까지 프로파일하고 시험할 수 있기 때문이다. [10/](https://x.com/bcherny/status/2135821801209184764)
- 충돌: 관련 카드 `set-absurd-goal` 은 필요한 값보다 훨씬 높은 목표를 주라고 한다. 이 원천의 예는 필요한 값을 그대로 준다. 뒤 문장은 이 카드의 해석이다.
