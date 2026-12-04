---
id: risk-tier-decides-human-review
title: 리스크 등급으로 사람이 볼 변경을 고른다. 사람은 판단을 보고 AI 는 패턴을 본다
type: pattern
scope: agent-task
tags: [verification, review, risk, human-in-the-loop]
source_note: notes/2026-09-26_svdev_ai-code-review.md
source_url: "https://www.youtube.com/watch?v=Be5b6D1IoLI&t=512s"
author: 실밸개발자 (Meta 시니어 엔지니어)
tier: T2
source_date: 2026-09-26
valid_as_of: 2026-12-04
model_context: Claude Code (Opus), Codex (GPT-5.5), 2026-09
half_life: medium
review_by: 2027-12-04
status: active
superseded_by:
---
## 원칙

사람이 모든 변경을 같은 깊이로 보면 리뷰가 병목이 된다. AI 리뷰어는 변경마다 리스크 등급을 매긴다. 등급이 사람 리뷰의 양을 정한다. 사람은 아키텍처 결정, 보안 모델, 트레이드오프, 비즈니스 로직 적합성을 본다. AI 는 규칙, 패턴, 일관성, 누락을 본다. 팀은 이 경계를 미리 합의한다.

발표자의 등급별 행동은 4가지다.

1. Low: AI 가 코멘트를 단다. 사람 1명이 승인하면 바로 머지할 수 있다.
2. Medium: AI 가 코멘트를 단다. 사람 1명의 리뷰가 필수다. 자동 머지는 없다.
3. High: AI 가 추가 리뷰어를 부른다.
4. Critical: 머지를 막고 사람이 본다.

## 언제 쓰나

- 에이전트가 만드는 변경의 수가 사람이 다 볼 수 있는 수를 넘을 때 쓴다.
- 처음에는 모든 변경을 Medium 으로 분류한다. 데이터가 쌓이면 임계치를 고친다.
- 코드가 아닌 검토에도 쓴다. 관련 카드는 `exception-based-review` 다.

## 프롬프트 문장

```text
이 변경의 리스크를 low, medium, high, critical 중 하나로 판정해 줘.
판정 기준은 이 축들이다: 보안(인증, 권한, 의존성), 변경 크기, 깨지는 변경(API 시그니처, DB 스키마, 환경 변수), 테스트 유무, 마이그레이션.
축마다 근거가 되는 줄을 인용해 줘. 가장 위험한 축이 전체 등급을 정한다.
사람이 판단해야 할 질문을 3개 이내로 따로 적어 줘. 예: 설계 선택, 비즈니스 로직이 맞는지, 트레이드오프.
```

## 근거

- 발표자는 PR 마다 0~100 의 위험 점수를 루브릭으로 매긴다. 축은 보안, 스코프, 브레이킹 체인지, 테스트 커버리지, 마이그레이션이다. 발표자는 보안에 30점을 배정했다. [▶ 08:32](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=512s)
- 발표자는 90점이면 사람이 반드시 리뷰해야 하고, 10점이면 그 순간에는 사람이 검토하지 않아도 된다고 말했다. [▶ 09:40](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=580s)
- 발표자는 등급별 행동을 설명했다. "오토머지 후보" 는 자동으로 머지한다는 뜻이 아니다. 사람 1명이 승인하면 바로 머지할 수 있다는 뜻이다. [▶ 11:25](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=685s) [▶ 12:00](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=720s)
- 발표자는 자신은 Low 등급을 그냥 자동 머지한다고 덧붙였다. [▶ 11:35](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=695s)
- 발표자는 모든 PR 을 먼저 Medium 으로 분류해 사람이 반드시 보게 하고, 데이터가 쌓이면 임계치를 조정하라고 권했다. [▶ 12:15](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=735s)
- 발표자는 사람이 볼 것과 AI 에게 맡길 것을 나누고, 이 경계를 회사 안에서 합의해 두라고 말했다. [▶ 12:38](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=758s)
- 주의: 발표자는 이 루브릭이 절대적인 점수표가 아니라고 말했다. 발표자가 웹 검색을 하고 직접 만든 것이다. [▶ 08:40](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=520s)
- 주의: 발표자는 사람 검토를 생략하는 전제가 "리스크 스코어링이 정말 잘 되어 있다" 는 것이라고 말했다. [▶ 10:10](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=610s)
- 주의: 프롬프트 문장의 "가장 위험한 축이 전체 등급을 정한다" 는 Aside 의 보완이다. 발표자는 축의 점수를 합산한다. Aside 는 합산하면 큰 문제 1개가 작은 점수들에 묻힌다고 지적한다. Aside 는 LLM 의 판정이 실행마다 달라질 수 있다는 점도 지적한다.
- 주의: 자동 자막에서 PR 크기 축의 점수 방향이 불분명하다. 자막은 "너무 크다. 그러면 점수를 낮게 줍니다" 이고 Aside 는 "높게" 로 적었다. [▶ 09:00](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=540s)
