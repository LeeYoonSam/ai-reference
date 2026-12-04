---
id: review-verification-artifacts
title: 리뷰에서 코드 대신 검증 아티팩트를 본다. 에이전트가 직접 실행한 증거를 받는다
type: pattern
scope: agent-task
tags: [verification, review, runtime-verification]
source_note: notes/2026-11-14_ai-engineer_all-code-is-slop.md
source_url: "https://www.youtube.com/watch?v=O_zcc6Xl12g&t=590s"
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

사용자는 에이전트에게 결과물을 직접 실행할 수단을 준다. 에이전트는 실행한 증거를 결과물과 함께 낸다. 증거는 영상, 스크린샷, 다이어그램, 형식 검증 결과다. 사용자는 diff 를 한 줄씩 읽는 대신 증거가 기대와 맞는지 본다.

## 언제 쓰나

- 에이전트가 내는 변경의 양이 사람이 읽을 수 있는 양을 넘을 때 쓴다.
- 결과를 실행해서 확인할 수 있는 작업에 쓴다. 예: UI 변경, 스크립트, 데이터 변환.
- 사용자가 같은 조작을 여러 번 검증시킬 때는 그 조작을 CLI 로 고정한다. 에이전트가 같은 CLI 를 다시 쓰면 토큰이 줄고, CLI 를 테스트할 수 있다.

## 프롬프트 문장

```text
작업을 마치면 결과물을 직접 실행해서 확인하고, 확인한 증거를 결과물과 함께 줘.
증거마다 4가지를 적어 줘: 실행한 사용자 경로, 기대한 결과, 실제 결과, 증거 파일의 경로.
직접 실행하지 못한 항목은 "미검증" 으로 따로 적어 줘. 다른 경로로 우회해서 확인한 것을 "검증됨" 으로 쓰지 말아 줘.
```

## 근거

- Lauren Tan 은 팀의 코드 리뷰 과정이 검증 아티팩트를 보는 일로 줄었다고 말했다. 아티팩트는 영상, 스크린샷, 다이어그램, 형식 검증이다. [▶ 09:50](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=590s)
- 발표자는 런타임 검증을 에이전트가 코드를 스스로 실행하고 사람 개발자의 디버깅 도구를 쓰게 하는 것이라고 설명했다. 예는 Chrome DevTools Protocol 이다. [▶ 10:02](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=602s)
- 팀은 검증 skill 안에서 커스텀 CLI 를 쓴다. 에이전트가 같은 CLI 와 드라이버를 매번 다시 써서 토큰 사용이 줄고, CLI 는 테스트할 수 있다. [▶ 10:37](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=637s)
- 발표자는 Cindy 의 트윗을 인용했다. Cindy 는 하루 토큰의 70% 를 검증에 쓴다고 했다. 발표자는 자기 토큰 사용의 대부분도 검증에 간다고 말했다. [▶ 12:11](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=731s)
- 발표자는 이 기법들이 새로운 것이 아니라 예전에는 비용이 너무 커서 못 쓰던 도구라고 말했다. 에이전트가 그 비용을 크게 낮췄다. [▶ 12:22](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=742s)
- 주의: 발표자는 형식 검증이 은총알이 아니고 아직 실험 중이라고 말했다. [▶ 11:16](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=676s)
- 주의: Aside 는 에이전트가 코드, 테스트, 스펙을 모두 쓰면 같은 오해가 세 곳에 복제된다고 지적한다. Aside 는 불변식과 스펙을 사람이 쓰거나 승인하라고 제안한다. 발표자는 이 문제를 말하지 않았다.
- 주의: 프롬프트 문장의 4가지 항목과 "미검증" 표기는 Aside 의 예시를 줄인 것이다.
- 합의: 관련 카드 `grade-outside-session` 은 세션 밖의 신호로 검증하라고 한다. 실행 증거는 그 신호의 한 종류다.
- 주의: 자동 생성 자막 기준이다.
