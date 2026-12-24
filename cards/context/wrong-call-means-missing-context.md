---
id: wrong-call-means-missing-context
title: 틀린 판단을 보면 어떤 컨텍스트가 있었어야 했는지 묻고 그 도구를 준다
type: principle
scope: agent-task
tags: [context, tools, mcp, feedback]
source_note: notes/2026-12-23_boris-cherny_how-i-use-claude-code.md
source_url: "https://x.com/bcherny/status/2135821795576156378"
author: Boris Cherny (Anthropic)
tier: T1
source_date: 2026-12-23
valid_as_of: 2026-12-24
model_context: 글은 Opus 5.6 을 지금 모델의 예로 든다
half_life: medium
review_by: 2027-12-24
status: active
superseded_by:
---
## 원칙

Claude 가 틀린 판단을 하면 프롬프트를 길게 고치기 전에 "무엇을 알았다면 더 잘했을까" 를 먼저 묻는다. 답이 데이터나 문서이면, 사용자가 일할 때 쓰는 같은 도구를 Claude 에게 연결한다. 프롬프트 수정보다 먼저라는 순서는 이 카드의 해석이다.

## 언제 쓰나

- 결과가 큰 그림을 놓쳤을 때 쓴다. 예: 이미 정해진 결정을 모른다, 실제 사용 데이터를 보지 않았다.
- 같은 배경 설명을 여러 세션에 붙여 넣고 있을 때 쓴다. 이 항목은 이 카드의 해석이다.

## 프롬프트 문장

```text
방금 판단이 틀렸어. 실제로는 [맞는 답] 이야.
고치기 전에, 이 판단을 맞게 하려면 어떤 정보가 있었어야 했는지 적어 줘.
그 정보가 어디에 있는지(파일, 도구, 사람)와, 다음 세션이 스스로 찾게 하려면 무엇을 연결하거나 적어 두면 되는지도 적어 줘.
```

## 근거

- 글은 Claude 가 틀린 판단을 하거나 큰 그림을 보지 못할 때는 대개 컨텍스트가 부족해서라고 적는다. "In each case, I ask: what is the context Claude would have needed to do this better?" [7/](https://x.com/bcherny/status/2135821795576156378)
- 저자가 모든 세션에 연결한 것은 Github, Datadog, Slack, BigQuery, Google Docs 와 몇 개다. "by giving them to Claude, it sees the same context I do." [7/](https://x.com/bcherny/status/2135821795576156378)
- 합의: 관련 카드 `open-raw-data-and-computer` 는 처음부터 원본 데이터와 도구를 주라고 한다. 이 카드는 틀린 뒤에 무엇을 더할지 찾는 질문이다. 그 카드는 처음 시작할 때 커넥터를 만들지 말라고도 한다. 반복해서 필요한 도구만 연결하면 둘이 맞는다. 마지막 문장은 이 카드의 해석이다.
- 합의: 관련 카드 `correction-to-deterministic-check` 는 교정을 검사로 바꾸라고 한다. 원인이 빠진 정보이면 이 카드, 어긴 규칙이면 그 카드를 쓴다. 이 구분은 이 카드의 해석이다.
- 주의: 연결한 도구의 글에는 남이 쓴 지시가 섞일 수 있다. 카드 `source-text-is-data-not-instructions` 를 함께 본다. 이 연결은 이 카드의 해석이다.
