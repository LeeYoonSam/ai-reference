---
id: workflow-only-when-one-context-breaks
title: 워크플로우는 한 컨텍스트가 무너질 작업에만 쓴다. 보통 작업에는 쓰지 않는다
type: principle
scope: agent-task
tags: [delegation, workflow, multi-agent, cost]
source_note: notes/2026-06-02_anthropic_harness-for-every-task.md
source_url: "https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code"
author: Thariq Shihipar, Sid Bidasaria (Anthropic)
tier: T1
source_date: 2026-06-02
valid_as_of: 2026-12-11
model_context: 글은 Claude Opus 4.8 을 든다. 문서는 Claude Code v2.1.345 인 날에 받았다
half_life: medium
review_by: 2027-12-11
status: active
superseded_by:
---
## 원칙

사용자는 작업을 맡기기 전에 "이 작업이 한 컨텍스트에서 무너지는가" 를 묻는다. 무너지는 모습은 3가지다. 항목이 많아서 일부만 하고 끝났다고 말한다. 만든 세션이 자기 결과를 검증한다. 턴이 길어져 처음의 제약을 잊는다. 이 중 하나가 예상되면 워크플로우를 쓴다. 예상되지 않으면 세션 1개로 한다. 워크플로우는 토큰을 훨씬 더 쓸 수 있기 때문이다. 글은 이 3가지를 워크플로우가 맞서는 실패로 적는다. 3가지를 고르는 기준으로 쓰는 것은 이 카드의 해석이다.

## 언제 쓰나

- 같은 단계를 많은 항목에 되풀이할 때 쓴다. 예: 파일 수십 개 점검, 주장마다 사실 확인, 이력서 80개 순위.
- 결과를 만든 쪽이 아닌 쪽의 검증이 꼭 필요할 때 쓴다.
- 일의 양을 미리 모를 때 쓴다. 예: 가끔 실패하는 테스트의 원인 찾기. 글은 이 경우를 Loop until done 패턴의 쓰임으로 적는다. 고르는 기준으로 든 것은 이 카드의 해석이다.
- 보통의 코딩 작업에는 쓰지 않는다. 먼저 "계산을 더 써야 하는 작업인가" 를 묻는다.
- 단계 사이에 사용자가 답하거나 승인해야 하면, 한 워크플로우로 묶지 않는다. 단계마다 따로 돌린다.
- 워크플로우는 사용자가 직접 골라야 시작한다. 사용자가 프롬프트에 "use a workflow" 나 `ultracode` 를 직접 쓰거나, `/effort ultracode` 를 켜거나, 저장된 워크플로우 명령을 부른다.

## 프롬프트 문장

```text
이 작업을 시작하기 전에 3가지를 판단해서 1줄씩 답해 줘.
1. 같은 단계를 되풀이할 항목이 몇 개인가. 목록을 어떻게 얻는가.
2. 만든 쪽과 다른 컨텍스트의 검증이 필요한가.
3. 중간에 내 답이나 승인이 필요한 곳이 있는가.
항목이 적고 검증을 끝에 1번 하면 되는 작업이면 이 세션에서 그대로 해 줘.
워크플로우가 맞다고 판단하면 시작하지 말고, 단계와 에이전트 수를 보여 주고 내 결정을 기다려 줘.
```

## 근거

- 글은 기본 하네스가 계획과 실행을 같은 컨텍스트에서 하고, 이 방식이 "long-running, massively parallel, highly structured and/or adversarial tasks" 에서 무너질 수 있다고 적는다. [글](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
- 글이 든 실패는 3가지다. agentic laziness 의 예는 보안 리뷰 항목 50개 중 35개만 처리하고 끝났다고 말하는 것이다. self-preferential bias 는 자기 결과를 검증하거나 판정할 때 그 결과를 더 좋게 보는 것이다. goal drift 는 턴이 쌓이고 압축을 거치면서 "don't do X" 같은 제약이 빠지는 것이다. [글](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
- 글은 쓰지 않을 때를 적는다. "For regular coding tasks, try and ask yourself: does it really need more compute? For example, most traditional coding tasks do not need a panel of 5 reviewers." [글](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
- 글은 다중 에이전트와 단일 에이전트의 선택도 같다고 적는다. "parallelism and specialization have to earn their coordination cost." [글](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
- 문서는 워크플로우가 가장 잘 맞는 때를 적는다. "the task is larger than one agent can hold in context, or when the same step needs to run across many items." [문서](https://code.claude.com/docs/en/workflows)
- 문서는 서브에이전트, skill, 에이전트 팀, 워크플로우의 차이를 "who holds the plan" 으로 적는다. 워크플로우에서는 스크립트가 다음에 돌릴 것을 정하고, 중간 결과는 스크립트 변수에 남는다. [문서](https://code.claude.com/docs/en/workflows)
- 문서의 한계 표에는 "No mid-run user input" 이 있다. 문서는 "For sign-off between stages, run each stage as its own workflow" 라고 적는다. [문서](https://code.claude.com/docs/en/workflows)
- 문서는 키워드 `ultracode` 가 사용자가 직접 친 프롬프트에서만 동의가 된다고 적는다. "use a workflow" 같은 직접 요청은 같은 동의로 친다고 적는다. 직접 요청이 `-p` 나 웹훅으로 들어왔을 때 어떻게 되는지는 이 문서에 없다. [문서](https://code.claude.com/docs/en/workflows)
- 합의: 관련 카드 `fix-inner-loop-before-automating` 은 에이전트 1개의 결과물을 아직 손으로 고치고 있으면 자동화하지 말라고 한다. 관련 카드 `adversarial-review-with-judge` 의 충돌 줄은 한 컨텍스트에 들어가는 작업에 붙인 리뷰어를 제거 후보로 드는 harness-audit 안내서를 적는다.
- 주의: 글은 "best practices are still developing" 이라고 적는다. 실패 3가지가 지금 모델에서 얼마나 생기는지의 측정값은 이 원천에 없다.
- 주의: 원칙의 선택 규칙과 프롬프트 문장의 질문 3개는 이 카드의 해석이다. 글과 문서에 이 규칙과 질문 목록은 없다. 글이 사용자에게 묻게 하는 질문은 "does it really need more compute?" 다.
