---
id: error-message-points-to-root-cause
title: 체크의 에러 메시지에 근본 원인을 고치는 방법을 적는다
type: pattern
scope: agent-task
tags: [environment, lint, error-message]
source_note: notes/2026-11-14_ai-engineer_all-code-is-slop.md
source_url: "https://www.youtube.com/watch?v=O_zcc6Xl12g&t=535s"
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

에이전트는 체크가 실패하면 에러 메시지를 읽고 다음 행동을 정한다. 메시지가 "금지" 만 말하면, 에이전트는 체크를 피해 가는 패치를 만든다. 사용자는 메시지에 대신 할 일을 적는다. 그러면 에이전트는 근본 원인을 고친다.

## 언제 쓰나

- 린트 규칙, 검사 스크립트, git hook, CI 체크를 새로 만들 때 쓴다.
- 에이전트가 체크 실패를 억제 지시어나 우회 코드로 넘길 때 쓴다.

## 프롬프트 문장

```text
이 체크가 실패할 때 나오는 에러 메시지를 다시 써 줘.
메시지에 3가지를 넣어 줘: 무엇이 금지인지, 왜 금지인지 1문장, 대신 쓸 파일이나 함수의 이름.
메시지만 읽은 사람이 저장소의 다른 문서를 열지 않고 고칠 수 있어야 한다.
```

## 근거

- Lauren Tan 은 팀의 린트 규칙이 에이전트에게 근본 원인을 고치라고 알려 주는 도움이 되는 에러 메시지를 낸다고 말했다. 목적은 에이전트가 문제를 패치로 덮지 않게 하는 것이다. [▶ 08:55](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=535s)
- 배경: 발표자는 주석으로 다음 에이전트에게 지시하는 방법을 믿을 수 없다고 말했다. 주석은 강제할 수 없기 때문이다. [▶ 08:41](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=521s)
- 합의: Jon Williams 는 파일을 쓸 때마다 PostToolUse hook 이 린트를 돌리고, 에러 메시지를 프롬프트로 써 두어 에이전트가 같은 흐름에서 고친다고 적는다. 저자는 이것을 PR 전에 도는 가장 짧은 피드백 루프라고 부른다. 메시지에 근본 원인을 고치는 방법을 적는지는 이 원천에 없다. [Jon Williams 글](https://jonathannen.com/principles-of-loop-engineering/#7.-slow-feedback-makes-a-loop-unstable)
- 메시지에 넣을 3가지 항목은 Aside 가 정리한 것이다. 발표자는 메시지의 구성을 말하지 않았다. 원칙의 2번째 문장은 이 카드의 추론이다.
- 주의: 자동 생성 자막 기준이다.
