---
id: fix-inner-loop-before-automating
title: 자동화하기 전에 내부 루프를 고친다. 슬롭을 자동화하면 슬롭이 늘어난다
type: principle
scope: agent-task
tags: [environment, automation, verification]
source_note: notes/2026-11-14_ai-engineer_all-code-is-slop.md
source_url: "https://www.youtube.com/watch?v=O_zcc6Xl12g&t=911s"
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

이 카드에서 내부 루프는 에이전트 1개가 작업 1개를 하는 과정을 뜻한다. 발표자는 이 말을 정의하지 않았다. 사용자는 에이전트 여러 개를 돌리는 자동화를 만들기 전에 내부 루프의 결과물을 먼저 본다. 결과물을 매번 고쳐야 하면, 자동화는 고칠 것을 더 많이 만들고 토큰을 더 쓴다. 순서는 저장소 개선, 검증 수단 확보, 자동화다.

## 언제 쓰나

- 예약 실행, 다중 에이전트, 자동 머지를 만들려고 할 때 쓴다.
- 에이전트 1개의 결과물을 사용자가 아직 매번 손으로 고치고 있을 때 쓴다.

## 프롬프트 문장

```text
[자동화하려는 작업] 을 자동화하기 전에, 이 작업을 지금 1번 실행해 줘.
내가 결과물을 검토하고 고친 내용을 줄 테니, 고친 항목마다 원인을 3가지로 분류해 줘: 저장소의 나쁜 예시, 빠진 체크, 빠진 검증 수단.
분류별로 먼저 고칠 것을 제안해 줘. 자동화는 내가 고칠 것이 없는 실행이 연속으로 나온 뒤에 만든다.
```

## 근거

- Lauren Tan 은 소프트웨어 팩토리를 만들어 모든 것을 자동화하기 전에, 에이전트를 교정할 때 코드베이스를 먼저 개선하라고 말했다. [▶ 15:11](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=911s)
- 발표자는 검증을 탄탄하게 만들라고 말했다. 이 작업은 자동화의 전제 조건이다. [▶ 15:28](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=928s)
- 발표자는 내부 코딩 루프가 슬롭을 만들면 그 루프의 자동화는 슬롭을 더 만들고, 토큰을 점점 더 써야 한다고 말했다. [▶ 15:35](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=935s)
- 발표자는 코드베이스, 정적 분석, 런타임 검증과 형식 검증에 투자한 뒤에는 그 위에 팩토리를 쉽게 만들 수 있다고 말했다. [▶ 15:49](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=949s)
- 사례: 릴리스마다 Grok Bot 이 앱 전체를 퍼징하고, 찾은 버그마다 수정 PR 을 열어 자동 머지한다. 발표자는 코드베이스가 충분히 좋아서 PR 이 기본적으로 좋다고 말했다. [▶ 16:21](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=981s)
- 주의: 발표자는 여기까지 6개월이 걸렸다고 말했다. [▶ 01:40](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=100s) 수치와 사례는 자기 보고이고, 발표 끝에 자사 제품 소개가 붙는다.
- 주의: Aside 는 AI 가 버그를 찾고 고치고 머지하는 루프에 사람이 없으면 오판이 쌓일 수 있다고 지적한다. 발표자는 이 문제를 말하지 않았다.
- 주의: 자동 생성 자막 기준이다.
