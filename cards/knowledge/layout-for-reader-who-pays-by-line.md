---
id: layout-for-reader-who-pays-by-line
title: 읽는 줄마다 비용을 내는 독자를 위해 배치한다. 색인 맨 위에 지도를, 긴 파일 맨 위에 현재 상태를 둔다
type: pattern
scope: both
tags: [knowledge, layout, context]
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

정리본을 읽는 에이전트는 읽는 줄마다 토큰을 쓴다. 그리고 파일의 첫 부분을 먼저 읽는다. 그래서 Claude 는 정리본을 3가지로 배치한다.

1. 색인 맨 위에 "어디서 시작하나" 지도를 둔다. 주제마다 먼저 열 파일 1~3개와 그 파일이 답하는 것을 1줄로 적는다.
2. 긴 파일 맨 위에 "현재 상태" 를 둔다. 독자가 가장 찾을 사실을 현재 값부터 적는다. 충돌 표시와 바뀐 값도 1줄씩 적는다.
3. 본문은 주제별 머리글 아래에 사실 1개를 1줄로 쓴다. 독자가 낱말을 찾아 그 줄만 읽을 수 있게 한다.

정리본은 정리본만 가진 독자를 위해 쓴다. 독자는 원문도 이 대화도 볼 수 없다.

## 언제 쓰나

- 에이전트가 반복해서 읽는 문서를 만들 때 쓴다. 예: 색인, 메모리 파일, CLAUDE.md 가 가리키는 문서.
- 파일이 길어져 에이전트가 전체를 읽고 있을 때 쓴다.
- 읽는 쪽 프롬프트에도 쓴다. 지도를 먼저 읽고, 파일의 첫 부분을 읽고, 답이 나오면 멈추게 한다.

## 프롬프트 문장

```text
이 정리본을 읽을 에이전트는 원문을 볼 수 없고, 읽는 줄마다 비용을 낸다고 보고 배치해 줘.
색인 맨 위에 40줄 이내의 "어디서 시작하나" 지도를 만들어 줘. 주제마다 먼저 열 파일 1~3개와 그 파일이 답하는 질문을 1줄로 적어 줘.
긴 파일은 맨 위에 30줄 이내의 "현재 상태" 를 두고, 마지막 줄에 나머지 섹션 이름을 적어 줘.
본문은 사실 1개를 1줄로 써 줘.
```

## 근거

- 노트북의 설계 규칙 5번이다. "Lay out the wiki for a reader who pays by the line: a map atop the index, the current picture atop each long page, a digest atop the escalations file." [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- 설계 규칙 2번이다. "Write the wiki for a reader who has only the wiki, because analysts get nothing else." [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- 통합 지시(`STEERING`)는 이유를 적는다. "analysts pay for every line they read, and they read the top of a file before the rest." 지도는 최대 40줄이고, 약 8,000자를 넘는 파일의 "Current picture" 는 최대 30줄이다. [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- 스키마는 본문을 "one fact per line" 으로 쓰라고 한다. 이유: "readers find lines by searching and pay for every whole line they read". [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- 답하는 에이전트의 프롬프트는 `_index.md` 의 첫 60줄과 파일의 첫 60줄을 먼저 읽고 "Stop as soon as the question is answered" 하라고 적는다. [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- 수치: 위키를 읽는 Haiku 의 답 1개 정가는 $0.0056 이고, 원문을 검색하는 Sonnet 은 $0.086 이다. 점수 차이는 0.9점이다. [노트북](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/distill_documents_into_knowledge_wiki.ipynb)
- 주의: 40줄, 30줄, 60줄, 8,000자는 이 예제의 값이다. 다른 자료에서는 다시 정한다.
- 주의: 수치는 Anthropic 의 자기 보고다.
