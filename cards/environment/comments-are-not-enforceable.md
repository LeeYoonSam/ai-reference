---
id: comments-are-not-enforceable
title: 주석과 문서로 다음 에이전트에게 지시하지 않는다. 강제할 수 없기 때문이다
type: anti-pattern
scope: agent-task
tags: [environment, comments, rules]
source_note: notes/2026-11-14_ai-engineer_all-code-is-slop.md
source_url: "https://www.youtube.com/watch?v=O_zcc6Xl12g&t=500s"
author: Lauren Tan (SpaceXSI, Grok Bot)
tier: T1
source_date: 2026-11-14
valid_as_of: 2026-12-04
model_context: Grok Bot, Cursor, 2026-11
half_life: short
review_by: 2027-03-04
status: active
superseded_by:
---
## 원칙

에이전트는 주석, 문서, rules, skills 를 옳은 일을 하지 않은 이유를 적는 장소로 쓴다. "다음 에이전트는 X 를 하지 마" 라는 주석은 아무것도 강제하지 않는다. 사용자는 워크어라운드를 정당화하는 주석과 지시형 주석을 받지 않는다. 사용자는 그 내용을 체크나 설계 변경으로 옮기게 한다.

## 언제 쓰나

- 에이전트가 낸 변경에 "임시로", "어려워서", "나중에" 를 설명하는 긴 주석이 있을 때 쓴다.
- 에이전트가 문제를 고치지 않고 문서에 "주의 사항" 을 더했을 때 쓴다.
- 비즈니스 제약이나 외부 시스템의 비직관적 동작을 설명하는 주석에는 쓰지 않는다. 그런 "왜" 는 코드로 표현되지 않는다.

## 프롬프트 문장

```text
이 변경에서 새로 더한 주석과 문서 문장을 모두 나열하고 3가지로 분류해 줘.
(1) 우회나 미해결을 정당화하는 문장, (2) 다음 작업자에게 하는 지시, (3) 코드로 표현할 수 없는 이유 설명.
(1) 은 근본 원인을 고치고 지워 줘. 지금 고칠 수 없으면 이슈로 남기고 그 사실을 보고해 줘.
(2) 는 체크로 바꿀 방법을 제안해 줘.
(3) 은 2줄 이내로 남겨 줘.
```

## 근거

- Lauren Tan 은 에이전트가 문서, 코드 주석, rules, skills 를 옳은 일을 하지 않은 정당화를 적는 장소로 쓴다고 말했다. [▶ 06:57](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=417s)
- 사례: Cursor 에서 에이전트는 명령형 타이머를 빠른 수정으로 쓰고, 그 수정이 왜 정당한지 주석을 많이 썼다. 타이머가 퍼져서 앱 성능이 나빠졌다. [▶ 08:03](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=483s)
- 팀은 Grok Bot 에서 주석의 99% 를 금지했다. 발표자가 든 이유는 3가지다. 주석은 쉽게 낡는다. 사람은 주석을 잘 읽지 않는다. 주석은 에이전트에게 어려운 일을 피할 탈출구를 준다. [▶ 08:20](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=500s)
- 발표자는 주석의 가장 나쁜 점이 강제할 수 없다는 것이라고 말했다. 다음 에이전트에게 무엇을 하지 말라고 적어도 믿을 수 있는 것이 되지 않는다. [▶ 08:41](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=521s)
- 주의: "99% 금지" 는 한 팀의 선택이다. Aside 는 이것을 과잉 교정으로 본다. Aside 는 "왜" 를 설명하는 주석, 공개 API 계약, 이슈 링크를 예외로 두라고 제안한다. 이 카드의 "언제 쓰나" 3번째 줄은 그 제안을 따른 것이고 발표자의 발언이 아니다. 그래서 half_life 는 short 다.
- 주의: 자동 생성 자막 기준이다.
