---
id: provenance-on-every-fact
title: 모든 사실 줄에 출처와 기준일을 붙인다
type: principle
scope: both
tags: [knowledge, provenance, citation]
source_note: notes/2026-11-06_anthropic_knowledge-wiki.md
source_url: "https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb"
author: Anthropic (claude-quickstarts)
tier: T1
source_date: 2026-11-06
valid_as_of: 2026-12-04
model_context: Claude Haiku 5.5, Claude Sonnet 5.5, Managed Agents beta
half_life: long
review_by: 2027-12-04
status: active
superseded_by:
---
## 원칙

Claude 는 지식 문서에 사실을 적을 때 줄마다 출처와 기준일을 붙인다. 형식은 `[source: <문서> | as-of: <날짜>]` 다. 출처는 파일 맨 아래에 모으지 않고 사실 줄 끝에 둔다. 독자는 필요한 줄만 읽기 때문이다. 답하는 쪽은 사실을 말할 때 이 표시를 그대로 인용한다.

## 언제 쓰나

- 여러 문서를 요약 노트, 위키, 메모리 파일로 정리할 때 쓴다.
- 정리한 문서를 다른 세션이나 다른 사람이 원문 없이 읽을 때 쓴다.
- 값이 시간에 따라 바뀌는 자료에 쓴다. 기준일이 없으면 독자는 어느 값이 최신인지 알 수 없다.

## 프롬프트 문장

```text
[문서 폴더] 의 내용을 정리할 때, 사실 1개를 1줄로 쓰고 줄 끝에 [source: <문서 이름> | as-of: <문서 날짜>] 를 붙여 줘.
출처를 댈 수 없는 문장은 사실 줄로 쓰지 말고 "추정" 이라고 표시해 줘.
나중에 이 정리본으로 답할 때는 사실마다 그 표시를 그대로 인용해 줘.
```

## 근거

- 스키마는 엔티티 파일의 본문 규칙을 이렇게 적는다. "EVERY fact ends with `[source: <doc> | as-of: <date>]`." [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- 추출 프롬프트는 문서마다 맨 위의 출처 머리글을 읽고 "cite its form/slug in every fact you file" 하라고 적는다. [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- 답하는 에이전트의 프롬프트는 이렇게 적는다. "Cite the [source | as-of] provenance the wiki carries on every fact". [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- README 는 이 위키의 성질을 한 문장으로 적는다. "Provenance sits on every fact, conflicts between documents stay conflicts, and superseded figures stay superseded." [README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/README.md)
- 재대조 프롬프트는 사실을 언제 어떻게 검증했는지, 낡을 수 있는지도 적으라고 한다. "note when a fact was verified, how it was verified, or that it may be stale". [analyzer_system.md](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/prompts/analyzer_system.md)
- 주의: 벤치마크 수치는 Anthropic 의 자기 보고다. 질문과 정답은 저장소에 없다.
- 합의: 이 라이브러리의 카드 형식은 근거 줄마다 원문 링크를 달고 frontmatter 에 `valid_as_of` 를 적는다. 같은 원칙이다.
