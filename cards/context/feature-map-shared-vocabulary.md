---
id: feature-map-shared-vocabulary
title: 기능 지도를 만들어 에이전트와 같은 이름으로 말한다
type: pattern
scope: agent-task
tags: [context, vocabulary, runtime-verification]
source_note: notes/2026-11-14_ai-engineer_all-code-is-slop.md
source_url: "https://www.youtube.com/watch?v=O_zcc6Xl12g&t=616s"
author: Lauren Tan (SpaceXSI, Grok Bot)
tier: T1
source_date: 2026-11-14
valid_as_of: 2026-12-04
model_context: Grok Bot, Cursor, 2026-11
half_life: medium
review_by: 2027-12-04
status: active
superseded_by:
---
## 원칙

기능 지도(feature map)는 앱의 모든 기능을 사용자 관점에서 나열한 문서다. 사이트맵과 비슷하다. 사용자가 "왼쪽 사이드바의 그거" 라고 말하면 에이전트는 추측한다. 기능 지도가 있으면 사용자와 에이전트가 같은 이름을 쓴다.

## 언제 쓰나

- 에이전트가 사용자가 가리킨 화면이나 기능을 자주 잘못 짚을 때 쓴다.
- 에이전트에게 앱을 직접 실행해서 검증하게 할 때 쓴다. 관련 카드는 `review-verification-artifacts` 다.
- 기능 이름이 사람마다 다른 팀에서 쓴다.

## 프롬프트 문장

```text
이 앱의 기능 지도를 만들어 줘. 코드 구조가 아니라 사용자가 보는 기능 단위로 나열해 줘.
기능마다 4가지를 적어 줘: 기능 이름, 하위 기능, 사용자가 그 기능에 가는 경로, 검증할 때 조심할 점.
기능 이름은 화면에 보이는 문구를 그대로 써 줘. 화면에 문구가 없으면 나에게 이름을 물어 줘.
앞으로 내가 기능을 가리키면 이 지도의 이름으로 다시 확인해 줘.
```

## 근거

- Lauren Tan 은 런타임 검증 skill 안에 feature map 이 있다고 말했다. feature map 은 앱의 모든 기능을 사용자 관점에서 나열한 사이트맵 같은 것이다. [▶ 10:16](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=616s)
- 발표자는 feature map 이 있으면 "the thingy in the left sidebar" 라고 말해도 에이전트가 추측하지 않는다고 말했다. feature map 은 공유 어휘를 준다. [▶ 10:29](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=629s)
- 프롬프트 문장의 4가지 항목은 Aside 가 pstack 플러그인의 구조를 인용해 정리한 것이다. 발표자는 feature map 의 항목을 말하지 않았다. Claude 는 pstack 원문을 확인하지 않았다.
- 주의: 자동 생성 자막 기준이다.
