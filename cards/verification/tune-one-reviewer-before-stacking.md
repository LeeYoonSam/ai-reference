---
id: tune-one-reviewer-before-stacking
title: 리뷰어를 더 쌓기 전에 1차 리뷰어를 조율하고, 라운드는 앞 라운드 위에 쌓는다
type: pattern
scope: agent-task
tags: [verification, review, rules, cost]
source_note: notes/2026-11-16_anthropic_claude-code-verification.md
source_url: "https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/"
author: Addy Osmani (Anthropic)
tier: T1
source_date: 2026-11-16
valid_as_of: 2026-12-11
model_context: 글은 모델 이름을 들지 않는다. Claude Code 의 REVIEW.md 와 Code Review 를 든다
half_life: medium
review_by: 2027-12-11
status: active
superseded_by:
---
## 원칙

리뷰가 버그를 놓치면 리뷰어를 하나 더 붙이기 전에 지금 리뷰어 1개를 조율한다. 글은 리뷰어를 더하는 쪽이 자주 더 나쁜 방법이라고 적는다. 글의 팀은 이 코드에서 무엇을 볼지 적은 지침 파일(REVIEW.md)을 두고, 놓친 사례에서 규칙을 뽑아 그 파일에 넣는다. 조율을 이 파일을 고치는 일로 좁힌 것은 이 카드의 해석이다. 글은 평가로 재현율을 조율하는 것도 적는다. 리뷰와 검증의 다음 라운드는 처음부터 다시 보지 않고 앞 라운드의 결과와 지난 실패를 받아서 본다.

## 언제 쓰나

- 자동 리뷰가 버그를 놓쳐서 리뷰어를 더 붙이려 할 때 먼저 쓴다.
- 같은 PR 이 리뷰와 수정을 여러 번 오가서 라운드 수를 줄이고 싶을 때 쓴다. 라운드 수가 줄었다는 결과는 코드 리뷰 글의 것이고, 이 적용은 이 카드의 해석이다.
- 끝난 결과물 1개를 여러 관점으로 깊게 볼 때는 카드 `adversarial-review-with-judge` 와 비교해서 고른다. 두 카드는 다른 말을 한다. 근거의 "충돌:" 줄을 본다.

## 프롬프트 문장

```text
리뷰어를 더 붙이기 전에 지금 리뷰어 1개를 조율하려고 해. 지침 파일은 <REVIEW.md 경로> 야.
지난 <기간> 에 이 리뷰어가 놓친 버그와 쓸모없던 지적을 <PR 기록 위치> 에서 모아 줘.
놓친 것 중 PR 2개 이상에서 되풀이되고 diff 만 보고 알 수 있는 패턴만 규칙 후보로 적어 줘.
후보마다 근거가 된 PR 과 지침 파일에 넣을 문장 1개를 적어 줘. 파일은 고치지 마.
지침 파일에서 더는 걸리는 일이 없는 규칙도 지울 후보로 따로 적어 줘.
```

## 근거

- 글의 문장이다. "We don't try to improve reviews by stacking on more reviewers. Adding a second, more expensive, reviewer on top of the primary one is often a worse approach than tuning the primary." [글](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- 글은 그 대신 이 코드에서 리뷰어가 무엇에 주의할지 적은 REVIEW.md 를 둔다고 적는다. [글](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- 글은 리뷰와 검증 라운드가 서로 위에 쌓여야 한다고 적는다. 각 라운드는 처음부터 다시 확인하지 않고 앞 라운드와 지난 실패의 컨텍스트를 가리킨다. 글은 이쪽이 더 싸고 더 많이 찾는다고 적는다. [글](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- 글은 놓친 사례를 규칙으로 만드는 방법을 적는다. 사람의 코드 리뷰 코멘트와 PR revert 에서 패턴을 뽑는다. 패턴은 PR 2개 이상에서 나오고 diff 에서 알아볼 수 있어야 규칙 후보가 된다. 에이전트 3개가 반증을 시도하고 사람이 PR 에서 승인한다. [글](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- 글은 규칙도 정리해야 한다고 적는다. 테스트 묶음, 검증 단계, .md 파일은 두면 늘기만 하므로 주기적으로 정리한다. [글](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- 같은 회사의 코드 리뷰 글은 리뷰어를 고친 내용을 적는다. 패턴에 대해 말하고 사례마다 말하지 않는다. nit 나 이미 있던 문제보다 중요한 문제에 집중한다. 나중 라운드는 새 변경을 보고 닫힌 발견을 다시 열지 않는다. [코드 리뷰 글](https://claude.dev/blog/our-prs-doubled-every-45-days/)
- 코드 리뷰 글의 그림 설명은 머지된 PR 의 리뷰 라운드 95번째 백분위가 8월 24일 주의 16에서 9월 말부터 6~8로 내려갔다고 적는다. [코드 리뷰 글](https://claude.dev/blog/our-prs-doubled-every-45-days/)
- 충돌: 관련 카드 `adversarial-review-with-judge` 는 결과물 1개에 적대적 리뷰 스레드 여러 개를 돌리고 판사가 거르게 한다. 이 카드의 글은 리뷰어를 쌓아 리뷰를 개선하지 않는다고 한다. 갈리는 곳은 리뷰의 질을 리뷰어 수로 올리느냐, 리뷰어 1개의 지침을 고쳐 올리느냐다. 글이 다루는 것은 Claude Code 팀의 코드 리뷰다. `adversarial-review-with-judge` 의 예는 블로그 글 1편이고, 그 카드는 코드도 대상으로 든다. 그래서 대상은 겹친다. 맥락의 차이로 둘을 가르는 것은 이 카드의 해석이다.
- 주의: 관련 카드 `cross-model-review` 는 작성한 모델과 다른 모델에게 리뷰를 맡기라고 한다. 이 카드의 글은 1차 리뷰어 위에 두 번째 리뷰어를 더하는 것이 자주 더 나쁜 방법이라고 한다. 글이 말한 두 번째 리뷰어는 "more expensive" 리뷰어다. 다른 회사의 모델에 대한 말은 이 원천에 없다. 그 카드의 순서는 리뷰어를 더하는 것이 아니라 리뷰어를 다른 모델로 두는 것이어서 이 카드는 충돌로 보지 않는다. 이 판단은 이 카드의 해석이다.
- 합의: 관련 카드 `feedback-to-rules` 는 피드백을 모아 규칙 목록으로 바꾸라고 한다.
- 주의: 관련 카드 `correction-to-deterministic-check` 는 교정을 규칙 문서의 줄이 아니라 코드로 강제하는 체크로 바꾸라고 하고, 산문 규칙은 판단이 필요한 것에만 쓰라고 한다. REVIEW.md 에 규칙을 넣기 전에 체크로 만들 수 있는지 먼저 본다. 이 연결은 이 카드의 해석이다.
- 주의: 관련 카드 `harness-guard-is-per-model` 의 근거는 매 호출이나 단계마다 붙인, 리드 모델과 같거나 낮은 등급의 리뷰어를 제거 후보로 든다. 이 카드의 글이 말한 것은 더 비싼 두 번째 리뷰어다. 대상이 다르다.
- 주의: 글은 같은 글 안에서 에이전트 여러 개를 쓴다. 규칙 후보는 에이전트 3개가 반증하고, 알려진 사고의 PR 에는 버그 탐지기 3개를 다시 돌린다. 글이 피하는 것은 리뷰어를 더 쌓아 리뷰를 개선하는 일이다.
- 주의: "자주 더 나쁜 방법" 을 뒷받침하는 측정값은 이 원천에 없다. 글은 팀의 경험을 적은 것이다.
- 주의: 프롬프트 문장의 "쓸모없던 지적" 을 모으는 것과 지울 후보를 적는 것은 이 카드가 글의 다른 문단에서 묶은 것이다.
