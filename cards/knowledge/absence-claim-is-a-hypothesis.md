---
id: absence-claim-is-a-hypothesis
title: "없다" 는 주장은 가설이다. "이 문서에 없다" 까지만 쓴다
type: principle
scope: both
tags: [knowledge, absence, verification]
source_note: notes/2026-11-06_anthropic_knowledge-wiki.md
source_url: "https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb"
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

Claude 는 자료를 읽고 "그런 내용은 없다" 고 쓰지 않는다. Claude 가 확인한 범위는 읽은 문서뿐이다. 그래서 "이 문서에 없다" 까지만 쓰고, 답하지 못한 질문은 열린 질문으로 남긴다. 답할 때도 같다. 자료가 답하지 못하면 "자료에 없다" 를 먼저 말하고, 어떤 문서가 있어야 답할 수 있는지 말한다. 추측하지 않는다.

## 언제 쓰나

- 문서를 요약하거나 정리본을 만들 때 쓴다.
- 정리본만 보고 질문에 답할 때 쓴다.
- 검색 결과가 0건일 때 쓴다. 0건은 "없다" 의 증거가 아니라 다시 확인할 가설이다.
- 결과를 채점할 때도 쓴다. 정답지의 "공개되지 않음" 도 틀릴 수 있다.

## 프롬프트 문장

```text
자료에서 찾지 못한 내용은 "없다" 고 쓰지 말고 "[읽은 문서 이름] 에 없다" 로 범위를 밝혀 줘.
찾지 못한 질문은 열린 질문 목록에 모아 줘. 질문마다 어떤 문서가 있으면 답할 수 있는지 적어 줘.
검색이 0건이면 낱말을 바꿔 1번 더 찾고, 그래도 없으면 찾은 방법과 함께 보고해 줘.
```

## 근거

- 노트북의 설계 규칙 3번이다. "Treat absence claims as hypotheses. In our testing, extraction, query answers, judging and even our own answer keys made false "not disclosed" claims at times." [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- 추출 프롬프트는 이렇게 적는다. "Never record a global absence claim; only "not in this document"." 답하지 못한 질문은 열린 질문 파일에 적는다. [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- 답하는 에이전트의 프롬프트는 이렇게 적는다. "If the wiki does not answer the question, say plainly "Not in the wiki" first and name what document would be needed - never guess." [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- 노트북은 이 답도 다시 확인하라고 적는다. 답하는 에이전트가 위키나 문서에 있는 사실을 놓칠 수 있기 때문이다. [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- 재대조 프롬프트는 입력에 근거가 없는 주장을 지우지 말라고 한다. "leave it (a different input may support it)". [analyzer_system.md](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/prompts/analyzer_system.md)
- 리드 에이전트는 추출하지 못한 배치가 있으면 빌드를 끝낸다. 이유: "a wiki built from part of the corpus answers as if the missing documents said nothing". [lead_system.md](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/prompts/lead_system.md)
- 주의: 설계 규칙 3번의 근거는 저자들의 테스트 경험이다. 오류의 빈도는 공개되지 않았다.
