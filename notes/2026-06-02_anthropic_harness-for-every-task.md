---
title: "A harness for every task: 동적 워크플로우의 패턴과 쓰지 않을 때"
doc_id: web-anthropic-harness-for-every-task
doc_type: article-reference
source_url: https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code
channel: Anthropic
speakers: [Thariq Shihipar, Sid Bidasaria]
published: 2026-06-02
related_sources:
  - https://claude.com/blog/introducing-dynamic-workflows-in-claude-code
  - https://code.claude.com/docs/en/workflows
summarized: 2026-12-11
summarizer: Claude
raw:
  dir: raw/2026-06-02_anthropic_harness-for-every-task/
  html_sha256: a1b890774532bfef6f79ab75ab4429b36967cd9a0fb1257a13976bc27e7b52df
tags: [delegation, workflow, multi-agent, verification]
valid_as_of: 2026-12-11
---

# A harness for every task: 동적 워크플로우의 패턴과 쓰지 않을 때

## 한 줄 요약

Claude Code 팀의 두 저자는 동적 워크플로우를 "Claude 가 작업마다 직접 쓰는 하네스" 로 설명한다. 글은 한 컨텍스트가 무너지는 실패 3가지, 워크플로우가 조합하는 패턴 6개, 쓰지 않을 때를 적는다.

## TL;DR

- **워크플로우는 스크립트다.** JavaScript 파일이 `agent()`, `parallel()`, `pipeline()` 으로 서브에이전트를 띄우고 조율한다.
- **쓰는 이유는 실패 3가지다.** 한 컨텍스트에서 길게 일하면 agentic laziness, self-preferential bias, goal drift 가 생긴다.
- **패턴은 6개다.** Classify-and-act, Fan-out-and-synthesize, Adversarial verification, Generate-and-filter, Tournament, Loop until done.
- **모든 작업에 필요하지 않다.** 저자는 보통의 코딩 작업 대부분에 리뷰어 5명 패널이 필요하지 않다고 쓴다.
- **프롬프트가 결과를 정한다.** 저자는 위 기법을 구체적으로 적은 프롬프트가 가장 좋은 결과를 낸다고 쓴다.
- **큰 작업만의 도구가 아니다.** "quick workflow" 를 요청할 수 있고, 토큰 예산을 프롬프트에 적을 수 있다.

## 핵심 원칙

### 한 컨텍스트가 무너지는 실패 3가지

글은 기본 하네스가 계획과 실행을 같은 컨텍스트에서 한다고 적는다. 이 방식은 "long-running, massively parallel, highly structured and/or adversarial tasks" 에서 무너질 수 있다. 글이 든 실패는 3가지다.

- **Agentic laziness.** 여러 부분으로 된 작업을 끝내기 전에 멈추고 끝났다고 말한다. 글의 예는 보안 리뷰 항목 50개 중 35개만 처리한 경우다.
- **Self-preferential bias.** 자기 결과를 더 좋게 본다. 자기 결과를 검증하거나 기준표로 판정할 때 두드러진다.
- **Goal drift.** 턴이 쌓이면 원래 목표에서 멀어진다. 압축 뒤에 심하다. 요약 단계마다 "don't do X" 같은 제약이 빠질 수 있다.

글은 워크플로우가 서브에이전트마다 자기 컨텍스트와 좁은 목표를 줘서 이 실패에 맞선다고 적는다.

### 패턴 6개

글은 Claude 가 워크플로우를 만들 때 아래 패턴을 쓰고 서로 조합할 수 있다고 적는다.

| 패턴 | 하는 일 |
|---|---|
| Classify-and-act | 분류 에이전트가 작업 종류를 정하고 종류마다 다른 에이전트나 동작으로 보낸다. 끝에서 출력을 정하는 데도 쓴다. |
| Fan-out-and-synthesize | 작업을 작은 단계로 나누고 단계마다 에이전트를 돌린 뒤 결과를 합친다. 합치는 단계는 모든 에이전트를 기다린다. |
| Adversarial verification | 에이전트마다 별도 에이전트가 그 출력을 기준에 비춰 적대적으로 검증한다. |
| Generate-and-filter | 아이디어를 여러 개 만들고 기준이나 검증으로 거른다. 중복을 지운다. |
| Tournament | 일을 나누지 않고 경쟁시킨다. 에이전트 N개가 같은 작업을 다른 방법으로 하고, 판정 에이전트가 둘씩 비교한다. |
| Loop until done | 일의 양을 모를 때 쓴다. 정한 횟수 대신 멈춤 조건(새 발견 없음, 로그에 오류 없음)까지 에이전트를 반복해 띄운다. |

### 쓰임새

- **마이그레이션과 리팩터.** 작업을 호출 위치, 실패하는 테스트, 모듈 같은 단위로 나눈다. 고침마다 서브에이전트가 worktree 에서 고치고, 다른 에이전트가 적대적으로 리뷰한 뒤 합친다. 글은 병렬 수를 늘리려면 에이전트에게 자원을 많이 쓰는 명령을 쓰지 말라고 하라고 권한다.
- **깊은 조사.** `/deep-research` 는 웹 검색을 펼치고, 출처를 가져오고, 주장을 적대적으로 검증하고, 인용이 붙은 보고서를 만든다.
- **깊은 검증.** 에이전트 1개가 보고서의 사실 주장을 모두 찾고, 주장마다 서브에이전트가 확인한다. 출처의 품질을 보는 검증 에이전트를 더 둘 수 있다.
- **정렬.** 1000줄 이상을 프롬프트 1개로 정렬하면 품질이 떨어지고 컨텍스트에 들어가지 않는다. 글은 둘씩 비교하는 토너먼트를 권하고 "comparative judgment is more reliable than absolute scoring" 이라고 쓴다.
- **규칙 준수.** CLAUDE.md 에 적어도 Claude 가 놓치는 규칙은 규칙마다 검증 에이전트 1개를 둔다. 회의적인 에이전트가 거짓 양성을 거른다. 반대 방향도 된다. 최근 세션에서 반복한 교정을 모아 규칙으로 만든다.
- **원인 조사.** 에이전트마다 서로 겹치지 않는 증거(로그, 파일, 데이터)로 가설을 만든다. 가설마다 검증과 반박을 받는다.
- **대량 분류.** 항목을 분류하고, 이미 있는 것과 중복을 지우고, 행동한다. 글은 격리(quarantine)를 권한다. 믿을 수 없는 공개 글을 읽는 에이전트는 권한이 큰 행동을 하지 못한다. 행동하는 에이전트는 요약만 본다.
- **탐색과 취향.** 해법을 여러 개 탐색하고, 리뷰 에이전트에게 좋은 해법의 기준표를 준다.
- **평가.** 에이전트를 worktree 에 나눠 돌리고 비교 에이전트가 출력을 기준표로 채점한다. 글의 예는 만든 skill 을 기준에 비춰 평가하고 다듬는 것이다.
- **모델 고르기.** 분류 에이전트가 작업을 조사하고 예상 복잡도에 따라 Sonnet 이나 Opus 로 보낸다.

### 쓰지 않을 때

글은 워크플로우가 모든 작업에 필요하지 않고 토큰을 훨씬 더 쓸 수 있다고 적는다. 보통의 코딩 작업에는 "does it really need more compute?" 를 스스로 물으라고 한다. 글의 예는 "most traditional coding tasks do not need a panel of 5 reviewers" 다. 글은 다중 에이전트와 단일 에이전트를 고르는 판단도 같다고 적는다. 병렬과 전문화는 조율 비용만큼의 값을 해야 한다.

### 만드는 요령

- 위 기법을 구체적으로 적은 프롬프트가 가장 좋은 결과를 낸다.
- 워크플로우는 큰 작업만의 것이 아니다. "quick workflow" 를 요청할 수 있다. 글의 예는 가정 1개를 빠르게 적대적으로 리뷰하는 것이다.
- 반복할 수 있는 워크플로우는 `/loop` 와 함께 주기로 돌리고, `/goal` 로 완료 조건을 건다.
- 프롬프트에 "use 10k tokens" 처럼 토큰 예산을 적으면 상한이 된다.
- 워크플로우 메뉴에서 `s` 로 저장한다. skill 로 나눌 때는 skill 폴더에 스크립트를 넣고 SKILL.md 에서 가리킨다. 글은 그 스크립트를 그대로 실행할 것이 아니라 틀(template)로 보게 하라고 권한다.

## 사례·수치

- 보안 리뷰 항목 50개 중 35개만 처리하고 끝났다고 말하는 것이 agentic laziness 의 예다.
- Bun 을 Zig 에서 Rust 로 다시 쓰는 데 워크플로우를 썼다. 이 글에는 수치가 없다. 수치는 발표 글에 있다(`notes/2026-05-28_anthropic_dynamic-workflows.md`).

## 프롬프트 템플릿

글이 든 예시 프롬프트 중 4개다.

```text
This test fails maybe 1 in 50 runs. Set up a workflow to reproduce it. Form competing theories about the race, and don't stop until one theory survives the evidence.
```

```text
Here's a folder of 80 resumes, use a workflow to rank them for the backend role and double-check the top ten. Interview me using the AskUserQuestion tool for a rubric.
```

```text
I need a name for this CLI tool. Use a workflow to brainstorm a bunch of options and run a tournament to pick the top 3.
```

```text
Go through my blog post draft and verify every technical claim against the codebase using a workflow, I don't want to ship anything wrong.
```

## 주의·한계

- Aside 를 거치지 않고 Claude 가 직접 내려받았다. `html2md.py` 변환과 링크 수 비교를 하지 않았다. `text.txt` 는 태그를 지운 글이다.
- 그림 A~H 는 이미지다. 이 노트는 그림의 설명 글만 읽었다.
- 글은 스스로 "best practices are still developing" 이라고 적는다. 글이 이름으로 든 모델은 Claude Opus 4.8 이다. 지금 모델에서 같은 실패가 같은 정도로 생기는지는 이 원천에 없다.
- 실패 3가지와 패턴 6개에 대한 측정값은 이 원천에 없다. 글은 저자의 경험을 적은 것이다.
- 글은 `/goal` 을 언급한다. 이 노트는 그 명령의 문서를 읽지 않았다.

## 출처

- [A harness for every task: dynamic workflows in Claude Code](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
- `raw/2026-06-02_anthropic_harness-for-every-task/text.txt`
