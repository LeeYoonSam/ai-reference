---
id: workflow-small-slice-and-budget-first
title: 큰 워크플로우는 작은 조각으로 먼저 돌리고 크기와 예산을 프롬프트에 적는다
type: pattern
scope: agent-task
tags: [delegation, workflow, cost, scope]
source_note: notes/2026-05-28_anthropic_dynamic-workflows.md
source_url: "https://code.claude.com/docs/en/workflows"
author: Anthropic (Claude Code 문서)
tier: T1
source_date: 2026-12-11
valid_as_of: 2026-12-11
model_context: Claude Code v2.1.345 인 날에 받은 문서
half_life: short
review_by: 2027-03-11
status: active
superseded_by:
---
## 원칙

사용자는 큰 워크플로우를 돌리기 전에 범위를 좁힌 조각으로 1번 돌린다. 예: 저장소 전체 대신 폴더 1개, 넓은 질문 대신 좁은 질문. 그 실행의 토큰 사용량과 결과를 보고 전체를 돌릴지 정한다. 프롬프트에는 에이전트 수나 토큰 예산을 적는다. 가장 강한 모델이 필요 없는 단계는 더 작은 모델로 돌리라고 적는다.

## 언제 쓰나

- 워크플로우를 처음 쓰는 종류의 작업에 쓴다.
- 큰 작업에 워크플로우를 돌리기 전에 쓴다. 문서는 "large task" 의 크기를 숫자로 정하지 않는다.
- 구독 플랜의 사용량 한도가 걱정될 때 쓴다. 워크플로우의 토큰은 플랜 사용량에 들어간다.
- 작은 확인에도 쓸 수 있다. 가정 1개를 "quick workflow" 로 적대적으로 리뷰하게 한다.

## 프롬프트 문장

```text
먼저 <폴더 1개나 항목 5개> 만 대상으로 워크플로우를 돌려 줘. 에이전트는 5개 미만으로 해 줘.
끝나면 에이전트별 토큰 사용량, 찾은 것, 전체 대상으로 돌릴 때 예상되는 에이전트 수를 알려 줘.
전체 실행은 내가 그 결과를 보고 정한다.
목록을 만들거나 읽기만 하는 단계는 더 작은 모델로 돌려 줘.
```

## 근거

- 문서는 큰 작업 전에 작은 조각으로 먼저 돌리라고 적는다. "run the workflow on a small slice first: one directory instead of the whole repo, or a narrow question instead of a broad one." [문서](https://code.claude.com/docs/en/workflows)
- 문서는 `/workflows` 화면이 에이전트별 토큰 사용량을 보여 주고, 거기서 언제든 실행을 멈출 수 있다고 적는다. [문서](https://code.claude.com/docs/en/workflows)
- 문서는 에이전트가 25개를 넘거나 예상 토큰이 150만을 넘으면 `Large workflow` 경고가 뜬다고 적는다. 경고는 실행을 멈추거나 제한하지 않는다. [문서](https://code.claude.com/docs/en/workflows)
- 문서의 크기 지침은 `small`(5개 미만), `medium`(10개 미만), `large`(50개 미만), `unrestricted` 다. 기본은 `medium` 이고 Pro 플랜은 `small` 이다. 지침은 상한이 아니라 조언이고, 다른 규모를 요구하는 프롬프트가 앞선다. [문서](https://code.claude.com/docs/en/workflows)
- 문서는 모델 비용을 줄이는 방법으로 작업을 설명할 때 가장 강한 모델이 필요 없는 단계에 더 작은 모델을 쓰라고 하는 것을 든다. [문서](https://code.claude.com/docs/en/workflows)
- 발표 글은 워크플로우가 보통 세션보다 토큰을 훨씬 더 쓸 수 있으니 범위를 좁힌 작업으로 시작하라고 권한다. [발표 글](https://claude.com/blog/introducing-dynamic-workflows-in-claude-code)
- Claude Code 팀의 글은 프롬프트에 "use 10k tokens" 처럼 예산을 적으면 상한이 된다고 적는다. 같은 글은 워크플로우가 큰 작업만의 것이 아니고 "quick workflow" 를 요청할 수 있다고 적는다. [글](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
- 합의: 관련 카드 `automerge-starts-as-dry-run` 은 자동화를 작은 범위의 드라이런으로 시작하라고 한다.
- 주의: 문서 쪽에는 게시일이 없다. `source_date` 는 문서를 받은 날이다. 발표 글의 게시일은 2026-05-28 이다.
- 주의: 숫자(25, 150만, 5, 10, 50)는 2026-12-11 에 받은 문서의 값이다. 버전에 따라 바뀔 수 있다.
- 주의: 프롬프트 문장의 "항목 5개" 와 "에이전트 5개 미만" 은 문서의 `small` 지침에서 고른 시작값이다. 문서는 조각의 크기를 숫자로 정하지 않는다.
- 주의: Anthropic 의 하네스 글은 작업에 비해 너무 작은 토큰 예산이 Claude 를 일이 끝나기 전에 멈추게 할 수 있다고 적는다. 예산은 작은 조각을 돌려 본 사용량에서 잡는다. 이 연결은 카드의 해석이다. 카드는 `show-real-limits-avoid-undersized-budgets` 다. [하네스 글](https://claude.dev/blog/unhobbling-agent-harnesses/)
