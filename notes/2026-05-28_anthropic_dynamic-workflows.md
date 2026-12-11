---
title: "동적 워크플로우: 발표 글과 공식 문서"
doc_id: web-claude-code-dynamic-workflows
doc_type: article-reference
source_url: https://claude.com/blog/introducing-dynamic-workflows-in-claude-code
channel: Anthropic
speakers: [Anthropic Claude Code]
published: 2026-05-28
related_sources:
  - https://code.claude.com/docs/en/workflows
  - https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code
summarized: 2026-12-11
summarizer: Claude
raw:
  dir: raw/2026-05-28_anthropic_dynamic-workflows/
  html_sha256: 8487f05679ef3d80786f82d73bf5cdeeb655207d0194021ca273ef6fa57bc221
  workflows_md_sha256: 6fc09521dc1b9eafe48e01caabec33eeba431f93dfa321f526811c0eec11ddbd
tags: [delegation, workflow, multi-agent, cost]
valid_as_of: 2026-12-11
---

# 동적 워크플로우: 발표 글과 공식 문서

## 한 줄 요약

동적 워크플로우는 Claude 가 작업에 맞춰 쓰는 JavaScript 스크립트이고, 런타임이 그 스크립트로 서브에이전트 여럿을 백그라운드에서 돌린다. 문서는 "계획을 누가 쥐는가" 로 서브에이전트, skill, 에이전트 팀과 구분한다.

## TL;DR

- **계획이 코드로 옮겨 간다.** 스크립트가 반복, 분기, 중간 결과를 쥔다. Claude 의 컨텍스트에는 최종 답만 남는다.
- **사용자가 골라야 시작한다.** 프롬프트에 "use a workflow" 나 `ultracode` 를 직접 쓰거나, `/effort ultracode` 를 켠다.
- **실행 중에는 사용자 입력을 받지 않는다.** 단계 사이에 승인이 필요하면 단계마다 워크플로우를 따로 돌린다.
- **비용은 작은 조각으로 먼저 잰다.** 저장소 전체 대신 폴더 1개, 넓은 질문 대신 좁은 질문으로 돌린다.
- **크기 지침의 기본은 `medium` 이다.** 에이전트 10개 미만이다. 지침은 상한이 아니라 조언이다.

## 핵심 원칙

### 계획을 누가 쥐는가

문서의 비교표다.

| | 서브에이전트 | skill | 에이전트 팀 | 워크플로우 |
|---|---|---|---|---|
| 다음에 무엇을 돌릴지 정하는 쪽 | Claude, 턴마다 | Claude, 프롬프트를 따라 | 리드 에이전트, 턴마다 | 스크립트 |
| 중간 결과가 있는 곳 | Claude 의 컨텍스트 | Claude 의 컨텍스트 | 공유 작업 목록 | 스크립트 변수 |
| 규모 | 턴마다 맡긴 작업 몇 개 | 서브에이전트와 같다 | 오래 도는 동료 몇 명 | 실행 1번에 에이전트 수십에서 수백 개 |

문서는 워크플로우를 쓸 때를 2가지로 적는다. 대화 1개가 조율할 수 있는 것보다 에이전트가 더 필요할 때, 조율을 읽고 다시 돌릴 수 있는 스크립트로 남기고 싶을 때다. 문서는 계획을 코드로 옮기면 에이전트 수만 느는 것이 아니라 품질 패턴을 반복해 적용할 수 있다고 적는다. 예는 독립된 에이전트가 서로의 발견을 적대적으로 리뷰하는 것과 여러 각도의 계획 초안을 견주는 것이다.

### 문서가 든 프롬프트 6가지

문서는 워크플로우가 가장 잘 맞는 때를 "the task is larger than one agent can hold in context, or when the same step needs to run across many items" 로 적는다.

| 모양 | 문서의 설명 |
|---|---|
| 많은 파일을 같은 문제로 점검 | 파일마다 에이전트 1개를 펼치고, 발견을 모아 검증한다. |
| 검사가 통과할 때까지 고치기 | 검사를 돌리고, 실패를 고치고, 통과하거나 진전이 없을 때까지 반복한다. |
| 많은 파일을 병렬로 마이그레이션 | 대상 파일을 찾고, 파일마다 격리된 사본에서 바꾸고, 결과를 검증한다. |
| 바뀐 파일을 모두 리뷰하고 요약 1개 | 파일마다 리뷰어를 돌리고, 에이전트 1개가 발견의 순위를 매기고 중복을 지운다. |
| 많은 출처로 조사 | 변경 이력, 이슈, 문서를 읽는 에이전트를 펼치고 종합한다. |
| 목록이 늘지 않을 때까지 찾기 | 여러 라운드로 찾고, 새 라운드가 새것을 못 찾으면 멈춘다. |

### 시작과 승인

- 키워드 `ultracode` 는 사용자가 직접 친 프롬프트에서만 동의로 친다. `-p` 로 넘긴 프롬프트, 예약 작업의 프롬프트, 웹훅이나 PR 코멘트로 들어온 글의 키워드는 워크플로우를 시작하지 못한다. 문서는 "use a workflow" 같은 직접 요청을 같은 동의로 친다고 적는다. 직접 요청이 다른 경로로 들어왔을 때의 동작은 이 문서에 없다.
- `/effort ultracode` 는 세션 동안 Claude 가 작업마다 워크플로우를 쓸지 정하게 한다. 요청 1개가 워크플로우 여러 개(이해, 변경, 검증)로 이어질 수 있다. 켜면 큰 실행 경고가 뜨지 않는다.
- 권한 모드가 auto 이면 첫 실행에만 묻는다. manual 이면 실행마다 묻는다. 그 워크플로우에 "don't ask again" 을 골랐으면 묻지 않는다.

### 한계

- 실행 중에는 사용자 입력을 받지 않는다. 문서는 "For sign-off between stages, run each stage as its own workflow" 라고 적는다.
- 스크립트는 파일과 셸에 직접 닿지 못한다. 에이전트가 읽고 쓰고 실행한다.
- 동시 에이전트는 기본 16개다. 실행 1번의 `agent()` 호출은 1,000번까지다. `parallel()` 이나 `pipeline()` 호출 1번의 항목은 4,096개까지다.
- 멈추거나 실패한 실행은 같은 세션에서 이어 갈 수 있다.

### 비용

- 문서는 큰 작업 전에 작은 조각으로 먼저 돌리라고 적는다. "one directory instead of the whole repo, or a narrow question instead of a broad one."
- 에이전트가 25개를 넘거나 예상 토큰이 150만을 넘으면 `Large workflow` 경고가 뜬다. 경고는 실행을 멈추지 않는다.
- 크기 지침은 `small`(5개 미만), `medium`(10개 미만), `large`(50개 미만), `unrestricted` 다. 기본은 `medium` 이고 Pro 플랜은 `small` 이다. 다른 규모를 요구하는 프롬프트는 지침보다 앞선다.
- 모델 비용은 2가지로 줄인다. 큰 실행 전에 `/model` 을 확인한다. 작업을 설명할 때 가장 강한 모델이 필요 없는 단계에 더 작은 모델을 쓰라고 한다.

## 사례·수치

- 발표 글: Jarred Sumner 가 Bun 을 Zig 에서 Rust 로 옮겼다. 기존 테스트의 99.8% 가 통과했고, Rust 약 750,000줄이고, 첫 커밋에서 머지까지 11일이다. 글은 "While not yet in production" 이라고 적는다.
- 발표 글: 그 작업은 워크플로우 여러 개였다. 하나가 모든 구조체 필드의 lifetime 을 정했다. 다음이 파일마다 리뷰어 2명을 두고 `.rs` 파일을 썼다. 고침 루프가 빌드와 테스트가 깨끗할 때까지 돌았다.
- 발표 글은 워크플로우가 보통 세션보다 토큰을 훨씬 더 쓸 수 있으니 범위를 좁힌 작업으로 시작하라고 권한다.

## 프롬프트 템플릿

문서의 예시 프롬프트 3개다.

```text
use a workflow to audit every route handler under src/routes/ for missing authentication checks, and adversarially verify each finding before reporting it
```

```text
use a workflow to run tsc --noEmit and keep fixing the reported errors until the type check passes or two rounds in a row make no progress
```

```text
use a workflow to migrate every component under src/components/ from JavaScript to TypeScript, working on each file in its own isolated copy
```

## 주의·한계

- 이 노트는 원천 2개를 묶었다. 발표 글(2026-05-28)과 공식 문서 쪽이다. 문서 쪽에는 게시일이 없다. 노트는 2026-12-11 에 받은 판을 읽었고, 그날 설치된 Claude Code 는 2.1.345 다.
- Aside 를 거치지 않고 Claude 가 직접 내려받았다. `html2md.py` 변환과 링크 수 비교를 하지 않았다.
- 발표 글의 Bun 수치는 Anthropic 이 전한 값이다. 이 노트는 Jarred Sumner 의 글을 읽지 않았다.
- 문서는 기능 설명이다. 워크플로우를 쓴 결과와 쓰지 않은 결과를 비교한 측정값은 이 원천에 없다.
- 숫자(16, 25, 150만, 1,000, 4,096, 크기 지침의 값)는 버전에 따라 바뀔 수 있다.

## 출처

- [Introducing dynamic workflows in Claude Code](https://claude.com/blog/introducing-dynamic-workflows-in-claude-code)
- [Orchestrate subagents at scale with dynamic workflows](https://code.claude.com/docs/en/workflows)
- `raw/2026-05-28_anthropic_dynamic-workflows/announcement.txt`, `raw/2026-05-28_anthropic_dynamic-workflows/workflows.md`
