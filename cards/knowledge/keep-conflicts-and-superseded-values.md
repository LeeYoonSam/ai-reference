---
id: keep-conflicts-and-superseded-values
title: 충돌은 충돌로 남기고, 바뀐 값은 지우지 않고 닫는다
type: pattern
scope: both
tags: [knowledge, conflict, history]
source_note: notes/2026-11-06_anthropic_knowledge-wiki.md
source_url: "https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/prompts/organizer_system.md"
author: Anthropic (claude-quickstarts)
tier: T1
source_date: 2026-11-06
valid_as_of: 2026-12-04
model_context: Claude Haiku 5.5, Claude Sonnet 5.5, Managed Agents beta
half_life: medium
review_by: 2027-12-04
status: active
superseded_by:
---
## 원칙

두 출처의 진술이 함께 참일 수 없을 때 Claude 는 2가지 중 하나를 한다.

1. 한쪽이 다른 쪽의 나중 정정인 것이 분명하면, 현재 값을 적고 옛 값을 날짜와 출처와 함께 남긴다. 예: "<날짜> 까지 X 였다, <출처>".
2. 그렇지 않으면 둘 다 남기고 `CONFLICT:` 로 표시한다. 양쪽의 출처와 날짜를 적는다.

Claude 는 어느 쪽이 맞는지 추측하지 않는다. 값을 평균하지도 않는다. 에이전트의 추론은 사람이 기록한 결정을 뒤집지 못한다.

## 언제 쓰나

- 여러 문서를 하나의 정리본으로 합칠 때 쓴다.
- 같은 이름의 지표가 문서마다 다른 기준으로 계산될 때 쓴다.
- 새 자료가 기존 카드나 노트와 다른 말을 할 때 쓴다.
- 답할 때도 쓴다. 충돌 표시가 있는 줄은 양쪽을 함께 보고한다.

## 프롬프트 문장

```text
정리하다가 두 출처의 진술이 함께 참일 수 없으면 한쪽을 고르지 말아 줘.
한쪽이 다른 쪽의 나중 정정인 것이 분명하면, 현재 값을 쓰고 "[날짜] 까지 X 였다, [출처]" 로 옛 값을 남겨 줘.
분명하지 않으면 "CONFLICT: [출처 A, 날짜] 는 … / [출처 B, 날짜] 는 …" 으로 둘 다 남겨 줘.
어느 쪽이 사람이 기록한 결정이고 어느 쪽이 추론인지도 적어 줘.
```

## 근거

- 정리 프롬프트는 함께 참일 수 없는 두 진술의 처리를 정한다. 나중 정정이 분명하면 "keep the current value and record what it replaced, with both dates and sources" 이고, 아니면 "keep both and mark the conflict plainly". [organizer_system.md](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/prompts/organizer_system.md)
- 같은 프롬프트는 이렇게 적는다. "Do not guess which is right, and do not let one session's passing remark or an inference from a search that found nothing overrule a recorded decision." [organizer_system.md](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/prompts/organizer_system.md)
- 추출 프롬프트는 나중 문서가 앞 사실을 바꾸면 "do not delete the old fact - close it with valid_to and add the new one with valid_from" 이라고 적는다. [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- 노트북은 위키가 하는 일의 예를 든다. "A revised price is reported as revised, not averaged." [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- 사례: 합성 메모의 EBITDA 추정 약 2억 5,200만 달러와 회사가 보고한 2억 3,540만 달러를 위키는 각자의 출처와 기준으로 따로 적었다. 44.00달러는 46.50달러로 바뀐 값으로 기록되었다. [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- 답하는 에이전트의 프롬프트는 "report a line marked CONFLICT as a conflict, with both sides" 라고 적는다. [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- 합의: 이 라이브러리의 카드는 폐기된 방식을 지우지 않고 "지난 방식" 섹션에 날짜와 함께 남긴다. 근거 섹션은 "충돌:" 줄을 쓴다.
- 주의: 수치는 Anthropic 의 자기 보고다.
