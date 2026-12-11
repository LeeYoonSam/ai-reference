---
id: name-workflow-shape-and-stop-condition
title: 워크플로우를 맡길 때 모양과 멈춤 조건을 프롬프트에 적는다
type: pattern
scope: agent-task
tags: [delegation, workflow, multi-agent, verification]
source_note: notes/2026-06-02_anthropic_harness-for-every-task.md
source_url: "https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code"
author: Thariq Shihipar, Sid Bidasaria (Anthropic)
tier: T1
source_date: 2026-06-02
valid_as_of: 2026-12-11
model_context: 글은 Claude Opus 4.8 을 든다. 문서는 Claude Code v2.1.345 인 날에 받았다
half_life: short
review_by: 2027-03-11
status: active
superseded_by:
---
## 원칙

사용자는 워크플로우를 요청하는 프롬프트에 4가지를 적는다. 나눌 단위, 검증하는 쪽, 멈춤 조건, 쓰기 작업의 격리다. 스크립트는 Claude 가 쓴다. 사용자는 단계별 지시를 쓰지 않고 작업의 모양을 말한다. 모양은 패턴 6개에서 고르고 섞는다.

| 패턴 | 프롬프트에 적는 말 |
|---|---|
| Fan-out-and-synthesize | 무엇마다 에이전트 1개를 돌리고, 누가 결과를 합치는가 |
| Adversarial verification | 발견마다 별도 에이전트가 어떤 기준으로 반박하는가 |
| Generate-and-filter | 몇 개를 만들고 어떤 기준으로 거르는가 |
| Tournament | 같은 작업을 몇 가지 방법으로 시키고 둘씩 비교해 몇 개를 남기는가 |
| Loop until done | 어떤 조건에서 멈추는가 |
| Classify-and-act | 무엇으로 분류하고 분류마다 무엇을 하는가 |

## 언제 쓰나

- 카드 `workflow-only-when-one-context-breaks` 로 워크플로우를 쓰기로 정한 뒤에 쓴다.
- 많은 항목을 질로 정렬할 때는 점수를 매기게 하지 않고 둘씩 비교하게 한다.
- 일의 양을 모르면 횟수 대신 멈춤 조건을 적는다. 예: "두 라운드 연속 새 발견이 없으면 멈춘다".
- 여러 에이전트가 파일을 고치면 에이전트마다 격리된 사본에서 일하게 한다.
- 믿을 수 없는 바깥 글을 읽는 에이전트와 행동하는 에이전트를 나눈다. 행동하는 쪽은 요약만 본다.

## 프롬프트 문장

```text
use a workflow 로 해 줘.
단위: <폴더나 목록> 의 항목마다 에이전트 1개가 <할 일> 을 한다.
검증: 발견마다 다른 에이전트가 <기준> 으로 반박하고, 반박을 견딘 것만 보고한다. 확인하지 못한 것은 틀렸다고 세지 말고 "확인 못 함" 으로 따로 적는다.
멈춤: <검사 명령> 이 통과하거나 두 라운드 연속 진전이 없으면 멈춘다.
쓰기: 파일을 고치는 에이전트는 각자 격리된 사본에서 일한다.
끝나면 기대한 항목 수와 처리한 항목 수를 함께 보고해 줘.
```

## 근거

- 글은 Claude 가 워크플로우를 만들 때 쓰고 조합하는 패턴 6개를 적는다. Classify-and-act, Fan-out-and-synthesize, Adversarial verification, Generate-and-filter, Tournament, Loop until done 이다. [글](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
- 글은 워크플로우가 어떻게 움직이는지 아는 것이 언제 쓰고 프롬프트로 어떻게 이끌지를 아는 데 도움이 된다고 적고, 이어서 패턴을 든다. "Detailed prompting, using the specific techniques we described above, for dynamic workflows creates the best results." [글](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
- 글은 Loop until done 을 일의 양을 모르는 작업에 쓰고, 정한 횟수 대신 멈춤 조건(새 발견 없음, 로그에 오류 없음)까지 반복한다고 적는다. [글](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
- 글은 정렬에 토너먼트를 권한다. "comparative judgment is more reliable than absolute scoring." [글](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
- 글은 마이그레이션에서 고침마다 서브에이전트가 worktree 에서 고치고 다른 에이전트가 적대적으로 리뷰한 뒤 합치라고 적는다. [글](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
- 글은 분류 워크플로우에 격리(quarantine)를 권한다. 믿을 수 없는 공개 글을 읽는 에이전트는 권한이 큰 행동을 하지 못한다. 그림 G 의 설명은 행동하는 에이전트가 요약만 본다고 적는다. [글](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
- 문서의 예시 프롬프트는 모양을 문장 안에 적는다. "adversarially verify each finding before reporting it", "until the type check passes or two rounds in a row make no progress", "working on each file in its own isolated copy". [문서](https://code.claude.com/docs/en/workflows)
- 문서는 `/deep-research` 보고서가 검증 에이전트가 확인하지 못한 주장을 반박된 것으로 세지 않고 unverified 로 적는다고 한다. [문서](https://code.claude.com/docs/en/workflows)
- 합의: 관련 카드 `adversarial-review-with-judge` 는 리뷰 스레드가 결과물이 틀렸다는 것을 증명하게 한다. 관련 카드 `check-what-ran-not-what-was-described` 는 기대한 묶음 수와 처리한 묶음 수를 맞춰 보라고 한다. 관련 카드 `source-text-is-data-not-instructions` 는 질문에 답하는 세션이 정리본을 읽기 전용으로 열게 한다.
- 주의: 관련 카드 `delegate-goal-not-task` 는 작업을 하나씩 집어 주지 말고 목표로 맡기라고 한다. 이 카드는 조율의 모양을 적으라고 한다. 이 카드는 둘을 충돌로 보지 않는다. 모양은 개별 작업의 목록이 아니고 목표는 그대로 주기 때문이다. 이 판단은 이 카드의 해석이다.
- 주의: 원칙의 "4가지" 묶음과 표의 오른쪽 칸은 이 카드가 글과 문서의 예에서 정리한 것이다. 원문에 이 목록은 없다.
