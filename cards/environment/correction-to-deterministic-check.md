---
id: correction-to-deterministic-check
title: 에이전트를 교정할 때 규칙 문서에 줄을 더하지 말고 결정적 체크로 바꾼다
type: principle
scope: agent-task
tags: [environment, rules, lint, verification]
source_note: notes/2026-11-14_ai-engineer_all-code-is-slop.md
source_url: "https://www.youtube.com/watch?v=O_zcc6Xl12g&t=192s"
author: Lauren Tan (SpaceXSI, Grok Bot)
tier: T1
source_date: 2026-11-14
valid_as_of: 2026-12-04
model_context: Grok Bot, Cursor, 2026-11
half_life: medium
review_by: 2027-12-04
status: active
superseded_by:
---
## 원칙

사용자는 에이전트를 교정할 때마다 그 교정을 코드로 강제할 수 있는지 먼저 묻는다. 먼저 코드 자체를 고친다. 곧 API 설계와 아키텍처다. 그다음은 린트 규칙, 타입, 컴파일러, 테스트다. 산문 규칙(rules, skills, AGENTS.md)은 판단이 필요한 것에만 쓴다. 코드에 있는 체크는 매번 같은 결과를 내므로 더 믿을 수 있다.

## 언제 쓰나

- 사용자가 같은 지적을 에이전트에게 두 번째로 할 때 쓴다.
- CLAUDE.md 나 AGENTS.md 에 "하지 마" 규칙을 더하려는 순간에 쓴다.
- 코드 리뷰에서 같은 종류의 지적이 반복될 때 쓴다.
- 코드가 아닌 저장소에도 쓴다. 문서 형식 규칙은 검사 스크립트와 git hook 으로 강제할 수 있다.

## 프롬프트 문장

```text
방금 내가 한 교정을 규칙 문서에 적기 전에, 코드로 강제할 방법을 먼저 찾아 줘.
이 순서로 검토해 줘: 설계를 바꿔 그 실수를 쓸 수 없게 만들기, 타입, 린트 규칙이나 검사 스크립트, 테스트.
고른 방법이 과거의 실제 실수에서 실패하는지 실행해서 보여 줘.
어느 방법으로도 강제할 수 없고 판단이 필요한 내용일 때만 규칙 문서에 1줄을 더해 줘.
```

## 근거

- Lauren Tan 은 에이전트를 교정할 때 rules 나 agents.md 에 줄을 더하는 대신 결정적 체크로 만들 방법을 생각하라고 말했다. 이유는 코드에 있으면 재현성이 훨씬 높고 더 믿을 수 있기 때문이다. [▶ 03:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=192s)
- 발표자의 역피라미드에서 첫 두 층은 결정적이다. 코드 자체(API 설계, 아키텍처, 리팩터링)와 린트·타입·컴파일러·테스트다. 산문은 마지막 층이고 "things that require judgment" 에 쓴다. [▶ 02:03](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=123s)
- 발표자는 팀의 일반 원칙을 이렇게 말했다. 에이전트를 교정할 때마다 결정적 체크로 바꾸거나, 더 나은 API 설계와 아키텍처로 그 문제를 범주째 없앤다. [▶ 09:10](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=550s)
- 발표자는 이것을 반복하면 코드 리뷰에서 볼 것이 줄고, 에이전트가 대부분의 PR 을 스스로 머지하게 할 수 있다고 말했다. [▶ 09:23](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=563s)
- 합의: Jon Williams 는 PR 을 리뷰하다 AI 가 실수를 되풀이하면 그 실수를 통과시킨 프롬프트, skill, 린트 규칙을 바꾼다고 적는다. [Jon Williams 글](https://jonathannen.com/principles-of-loop-engineering/#8.-the-loop-cannot-rewrite-its-own-instructions) 저자는 버그 수정은 버그 1개를 고치지만 지시의 변경은 그 뒤의 모든 변경에 적용된다고 적는다. [Jon Williams 글](https://jonathannen.com/principles-of-loop-engineering/#5.-the-codebase-is-the-harness) 저자는 린트를 다른 수단보다 앞에 두는 순서는 말하지 않는다.
- 주의: 발표자는 에이전트가 작은 교정 하나를 절대 규칙처럼 과하게 받아들이는 것을 봤다고 말했다. [▶ 07:14](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=434s) 사람이 교정 1번을 영구 린트 규칙으로 올릴 때도 같은 일이 생길 수 있다. 이 문장은 Aside 의 지적이고 발표자의 발언이 아니다. Aside 는 2번 이상 반복된 실수만 체크로 올리라고 제안한다.
- 주의: 발표자는 여기까지 6개월이 걸렸다고 말했다. [▶ 01:40](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=100s) Aside 는 린트가 코드의 형태만 보고, 발표자의 결과는 린트만으로 나온 것이 아니라고 지적한다.
- 주의: 프롬프트 문장의 4단계 순서는 Aside 의 정리다. 발표자는 층 2개의 순서만 말했다. CLAUDE.md 를 산문 규칙으로 보는 것은 이 카드의 확장이다.
- 주의: 자동 생성 자막 기준이다. 수치와 성과는 발표자의 자기 보고다.

## 지난 방식

- 2026-01: Boris Cherny 는 Claude 가 틀릴 때마다 CLAUDE.md 에 규칙을 더하라고 했다. [Boris X 2026-01-02](https://x.com/bcherny/status/2007179832300581177) 이 방식은 판단이 필요한 규칙에는 아직 쓴다. 코드로 강제할 수 있는 규칙은 체크로 옮긴다. 관련 카드는 `feedback-to-rules` 다.
