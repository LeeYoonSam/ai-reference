---
id: check-lives-outside-the-change
title: 검사는 판정받는 변경이 고칠 수 없는 곳에 둔다
type: principle
scope: agent-task
tags: [verification, review, rules, safety]
source_note: notes/2026-11-16_anthropic_claude-code-verification.md
source_url: "https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/"
author: Addy Osmani (Anthropic)
tier: T1
source_date: 2026-11-16
valid_as_of: 2026-12-11
model_context: 글은 모델 이름을 들지 않는다. Claude Code 와 Code Review 를 든다
half_life: medium
review_by: 2027-12-11
status: active
superseded_by:
---
## 원칙

변경이 자기를 판정하는 검사를 고칠 수 있으면 그 검사는 믿을 수 없다. 변경을 통과시키는 규칙은 그 변경이 손댈 수 없는 곳에서 읽는다. 글이 든 것은 REVIEW.md 와 변경을 막는 규칙이다. 테스트와 CI 설정까지 넓힌 것은 이 카드의 해석이다. 리뷰 결과는 리뷰한 커밋에 묶는다. 리뷰 중이나 뒤에 push 가 있었으면 그 결과는 지난 커밋의 것이다.

## 언제 쓰나

- 에이전트가 쓴 변경을 자동 리뷰나 자동 검사로 통과시킬 때 쓴다.
- 에이전트에게 "테스트를 통과시켜 줘" 처럼 검사 통과를 목표로 줄 때 쓴다. 글은 통과하는 테스트 묶음을 `/goal` 로 거는 것을 권한다. 그때 이 카드를 함께 쓰는 것은 이 카드의 해석이다.
- 불안정한 테스트를 에이전트가 만났을 때 쓴다.
- Claude 의 해석: 혼자 쓰는 저장소에서는 브랜치 보호 대신 프롬프트에 고치지 않을 경로를 적고, 끝난 뒤 그 경로의 diff 를 확인하는 것으로 줄여 쓴다. 이 줄임에 대한 말은 이 원천에 없다.

## 프롬프트 문장

```text
이 작업에서 아래 경로는 고치지 마. 이 파일들이 작업의 통과 여부를 판정하기 때문이야.
<테스트 폴더, CI 설정, 린트 설정, REVIEW.md 의 경로>
검사가 실패하면 검사가 아니라 코드를 고쳐 줘. 테스트를 건너뛰거나, sleep 을 넣거나, 통과할 때까지 재시도하지 마.
검사 자체가 틀렸다고 판단하면 고치지 말고 멈춰서, 어느 검사가 왜 틀렸는지 알려 줘.
끝나면 위 경로에 변경이 없는지 git diff 로 확인한 결과를 함께 보고해 줘.
```

## 근거

- 글의 문장이다. "If a change can modify the check that judges it, the check is broken." [글](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- 글은 Code Review 가 REVIEW.md 를 base 나 기본 브랜치에서 읽고 PR 의 변경에서는 읽지 않는다고 적는다. "The Claude Code team ensures the rules that gate changes are on a branch that the change can't modify." [글](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- 글은 Claude Code 팀이 리뷰를 커밋에 묶는다고 적는다. 리뷰 중에 누가 push 하면 그 리뷰 결과는 쓸모없다. "A passing review on an out-of-date commit means nothing." [글](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- 글은 놓친 사례를 규칙으로 만드는 절에서 불안정한 테스트를 적는다. "Claude can't skip them, add sleeps or retry until they pass. If it can't find the root cause, it deletes the test and writes down why." [글](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- 글의 맺음말은 검증 계층을 판정받는 변경의 손이 닿지 않는 곳에 두라고 적는다. "Keep it out of reach of the changes they judge". [글](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- 글은 팀의 커밋 게이트를 적는다. 세션에 `/code-review` 나 `/verify` 가 없으면 커밋을 막을 수 있다. 커밋 메시지에 검증하지 않은 이유를 적을 수 있고, 세션 안에서 2번 막히면 다음 커밋은 통과시킨다. [글](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- 합의: 관련 카드 `grade-outside-session` 은 작업한 세션에게 채점을 맡기지 말라고 한다. 관련 카드 `correction-to-deterministic-check` 는 교정을 코드로 강제하는 체크로 바꾸라고 한다. 이 카드는 그 체크가 놓이는 자리를 말한다.
- 합의: Jon Williams 의 글은 루프 설계 원칙으로 같은 분리를 든다. 글의 원칙 목록은 "The loop cannot rewrite its own instructions. Another loop can." 이라고 적고, 8절은 "But a supervisor loop can rewrite subordinate instructions." 라고 적는다. 지시를 바꾸는 루프는 그 지시를 따르는 루프와 다르고, PR 을 리뷰하는 에이전트는 그 PR 을 쓰지 않았다. [Jon Williams 글](https://jonathannen.com/principles-of-loop-engineering/#8.-the-loop-cannot-rewrite-its-own-instructions)
- 주의: 글은 원인을 찾지 못한 불안정한 테스트는 Claude 가 지우고 이유를 적는다고 한다. 이 카드의 프롬프트 문장은 검사를 고치거나 지우지 말고 멈추라고 한다. 사람에게 넘기는 쪽을 고른 것은 이 카드의 해석이다.
- 주의: 글은 Claude Code 팀의 운영 방식을 적은 것이다. 이 방식의 효과를 잰 값은 이 원천에 없다.
- 주의: 프롬프트 문장으로 막는 것은 강제가 아니다. 글의 방법은 브랜치와 게이트로 강제하는 것이다.
