---
id: close-the-loop-with-usage-signal
title: 루프가 내보낸 결과의 사용 신호를 루프로 돌려보낸다. 만들기만 하는 루프는 열린 루프다
type: principle
scope: agent-task
tags: [loops, feedback, production, automation]
source_note: notes/2026-12-14_jonathannen_loop-engineering.md
source_url: "https://jonathannen.com/principles-of-loop-engineering/#3.-close-the-loop"
author: Jon Williams (Pyn)
tier: T2
source_date: 2026-12-14
valid_as_of: 2026-12-16
model_context: 글은 모델 이름을 들지 않는다. PostHog 세션 녹화를 보는 에이전트를 든다
half_life: medium
review_by: 2027-12-16
status: active
superseded_by:
---
## 원칙

루프가 내보낸 기능이나 결과가 실제로 어떻게 쓰이는지 피드백을 받지 못하면 그 루프는 열려 있다. 열린 루프는 꽤 많이 견딜 수 있지만, 어느 지점을 넘으면 완만하게가 아니라 절벽처럼 무너진다. 그래서 루프의 결과를 사용량, 버그, 로그처럼 믿을 수 있는 신호에 묶고, 그 신호를 루프로 돌려보낸다. 매출 같은 먼 지표는 나중에 더한다.

## 언제 쓰나

- 기능, 수정, 문서를 내보내는 루프를 만들 때 쓴다.
- 루프가 PR 을 많이 머지하는데 그 결과가 좋아졌는지 아무도 모를 때 쓴다.
- 루프의 성공 기준을 "머지됨" 이나 "완료" 로 적으려 할 때 쓴다.

## 프롬프트 문장

```text
이 루프가 내보낸 변경이 실제로 쓰였는지 알 수 있는 신호를 먼저 찾아 줘. 후보: 사용량, 에러 로그, 버그 보고, 세션 기록.
신호마다 어디서 읽는지와, 변경 뒤 얼마 만에 신호가 오는지 적어 줘.
루프의 완료 기준은 "머지됨" 이 아니라 그 신호가 기대대로 움직였는지로 적어 줘. 신호를 읽을 수 없으면 지어내지 말고 읽을 수 없다고 적어 줘.
```

## 근거

- 글의 원칙 3: 내보내고 피드백을 받지 않는 기능은 열린 루프다. 시스템은 열린 루프를 꽤 많이 견디지만, 어느 지점을 넘으면 무너진다. "that point is usually a cliff rather than a gradual decline." [글](https://jonathannen.com/principles-of-loop-engineering/#3.-close-the-loop)
- 글은 루프를 도입한 많은 엔지니어가 절반만 만들었다고 적는다. 루프가 기능을 내보내고, 아무도 그 기능이 프로덕션에서 어떻게 쓰이는지 보지 않는다. 저자는 이것이 내보내기에 대한 집착에서 온다고 적는다. [글](https://jonathannen.com/principles-of-loop-engineering/#3.-close-the-loop)
- 글은 루프를 가치나 매출에 묶는 것이 이상이지만 대부분의 경우 멀다고 적는다. 저자는 사용량과 버그처럼 믿는 지표로 시작하고, 피드백이 흐르면 더한다. [글](https://jonathannen.com/principles-of-loop-engineering/#3.-close-the-loop)
- 사례: Pyn 의 에이전트는 PostHog 세션 녹화를 보고 문제를 찾아 고친다. 오래된 데이터를 본 사용자와 에러 메시지가 나오지 않아 로그인에 애먹은 사용자를 찾았고, 리뷰 봇의 도움으로 둘 다 진단하고 고쳤다. [글](https://jonathannen.com/principles-of-loop-engineering/#3.-close-the-loop)
- 글은 고친 뒤 에이전트가 고침이 통했는지 확인하고, 저장소에 있는 지시가 그에 맞게 바뀐다고 적는다. [글](https://jonathannen.com/principles-of-loop-engineering/#5.-the-codebase-is-the-harness)
- 관련 글에서 저자는 기능을 빠르게 내보내며 하루를 지쳐서 끝낸다면 이 경우일 수 있다고 적는다. 관련 글은 루프의 빠진 부분으로 테스트 루프와 함께 기능을 지우는 루프를 든다. [관련 글](https://jonathannen.com/missing-parts-of-the-loop/)
- 합의: 관련 카드 `grade-reviewer-against-real-outcomes` 는 리뷰어를 리뷰 코멘트가 아니라 실제 사고와 revert 로 채점한다. 결과를 실제로 일어난 일로 판정하는 생각이 같다.
- 합의: 관련 카드 `review-verification-artifacts` 는 에이전트가 직접 실행한 증거를 받으라고 한다. 이 카드는 그 증거를 배포 뒤 실제 사용으로 넓힌다. 이 연결은 이 카드의 해석이다.
- 주의: 저자는 신호가 늦게 오면 루프가 불안정해진다고도 적는다. 사용자 루프가 실제로 얼마나 오래 걸리는지 주의하라고 한다. [글](https://jonathannen.com/principles-of-loop-engineering/#7.-slow-feedback-makes-a-loop-unstable)
- 주의: 열린 루프가 무너지는 지점을 잰 값은 이 원천에 없다. 사례는 저자의 자기 보고다.
