---
id: extract-then-verify-then-organize
title: 정리는 추출, 원문 재대조, 정돈으로 나눈다. 병렬 단계는 더하기만 한다
type: pattern
scope: both
tags: [knowledge, pipeline, multi-agent]
source_note: notes/2026-11-06_anthropic_knowledge-wiki.md
source_url: "https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/README.md"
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

문서 묶음을 지식 문서로 만드는 일은 3단계로 나눈다.

1. 추출: 문서를 끝까지 읽고 사실을 적는다. 사실의 정확성은 여기서 정해진다. 그래서 규칙을 이 단계에 쓴다.
2. 원문 재대조: 다른 세션이 원문을 다시 읽고, 적힌 주장마다 근거를 찾는다. 틀린 것을 고치고 빠진 것을 더한다.
3. 정돈: 세션 1개가 혼자 중복을 합치고 이름과 색인을 고친다. 사실을 지어내지 않고 사실 줄을 지우지 않는다.

여러 세션이 같은 파일에 동시에 쓰는 단계에서는 더하기만 한다. 합치기, 이름 바꾸기, 파일 비우기는 혼자 도는 정돈 단계에서 한다.

## 언제 쓰나

- 문서 여러 개를 서브에이전트 여러 개로 나눠 읽게 할 때 쓴다.
- 원천을 노트와 카드로 바꾼 뒤에 쓴다. 카드를 쓴 세션이 아닌 세션이 원천과 카드를 대조한다.
- 문서가 적고 질문이 몇 개뿐이면 쓰지 않는다. 원문을 직접 읽는 쪽이 싸다.

## 프롬프트 문장

```text
[문서 폴더] 를 [정리본 폴더] 로 정리하는 일을 3단계로 해 줘.
1단계: 문서를 묶음으로 나누고, 묶음마다 서브에이전트 1개가 끝까지 읽고 사실을 적는다. 기존 파일에는 줄을 더하기만 한다.
2단계: 묶음마다 새 서브에이전트 1개가 원문을 다시 읽고, 정리본의 주장마다 원문의 근거를 확인한다. 틀린 주장은 고치고 빠진 사실은 더한다.
3단계: 서브에이전트 1개가 혼자 중복 파일을 합치고 색인을 완성한다. 사실 줄은 지우지 않는다.
끝나면 묶음마다 1단계와 2단계가 실제로 실행됐는지 표로 보여 줘. 읽지 못한 묶음이 있으면 정리본을 완성본으로 보고하지 말아 줘.
```

## 근거

- README 는 빌드의 순서를 적는다. 추출 에이전트가 배치를 읽고, 해결 에이전트가 빈 곳을 풀고, "analyzers check what was filed against the documents, and an organizer tidies the whole wiki". [README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/README.md)
- 노트북의 설계 규칙 1번이다. "Truth is won at extraction, so spend your rules there." [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- 재대조 프롬프트는 입력을 끝까지 읽으라고 한다. "Read it IN FULL". 원문이 기준이다. "A source document is the source of truth for every fact filed from it." [analyzer_system.md](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/prompts/analyzer_system.md)
- 재대조 프롬프트는 병렬 단계의 규칙을 적는다. "you do not merge, rename or empty a file either — other agents may be writing it at the same moment, and a whole-file rewrite can silently drop their work." [analyzer_system.md](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/prompts/analyzer_system.md)
- 정돈 프롬프트는 이렇게 적는다. "Do not invent facts and do not delete fact lines: you are reorganizing, not re-analyzing." [organizer_system.md](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/prompts/organizer_system.md)
- 리드 에이전트는 문서를 읽지 않고 위키를 직접 고치지 않는다. "You never read the documents and never edit the wiki yourself". [lead_system.md](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/prompts/lead_system.md)
- 수치: 벤치마크 평균 빌드 비용은 약 19달러다. 추출이 4달러, 통합(재대조와 정돈)이 15달러다. [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- 주의: 공유 페이지에 동시에 쓰면 가장 붐비는 페이지에서 줄의 약 5% 가 내용을 잃는다. 저자들은 이것을 받아들였다. [README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/README.md)
- 주의: 원문에는 추출과 재대조 사이에 열린 질문을 푸는 해결 단계가 있다. 이 카드는 그 단계를 뺐다.
- 주의: 손익분기는 질문 약 240개다. 이 값은 벤치마크의 값이다.
- 합의: 관련 카드 `grade-outside-session` 은 만든 세션 밖에서 검증하라고 한다. 재대조 단계가 그 검증이다.
