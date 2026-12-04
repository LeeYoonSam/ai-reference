---
id: harness-guard-is-per-model
title: 하네스의 가드마다 어느 모델의 어떤 실패 때문에 넣었는지 묻고, 제거는 하나씩 잰다
type: principle
scope: agent-task
tags: [context, harness, half-life, verification]
source_note: notes/2026-12-03_anthropic_harness-audit.md
source_url: "https://code.claude.com/docs/en/changelog#2-1-335"
author: Anthropic (Claude Code)
tier: T1
source_date: 2026-12-03
valid_as_of: 2026-12-04
model_context: Claude Code 2.1.335 의 claude-api skill
half_life: medium
review_by: 2027-12-04
status: active
superseded_by:
---
## 원칙

에이전트를 감싼 코드와 규칙(반복 제한, 강제 도구, 리마인더, 리뷰 단계, 상한 값)은 모델마다 다른 산물이다. 구성 요소마다 "어느 모델의 어떤 실패 때문에 넣었고, 그 실패가 지금 모델에서도 재현되는가" 를 묻는다. 어떤 실패와도 이어지지 않는 구성 요소는 의심하고, 은퇴한 모델의 실패와 이어진 구성 요소는 제거 후보로 본다. 이력을 찾아보지 못한 것은 "모름" 으로 따로 둔다. 제거는 결론이 아니라 가설이다. 하나씩 바꾸고 평가로 잰다.

## 언제 쓰나

- 주력 모델을 바꾼 날, 에이전트 하네스나 자동화를 다시 볼 때 쓴다.
- Claude 의 해석: 하네스에 가드를 새로 더할 때도 쓴다. 어느 모델의 어떤 실패 때문인지 주석이나 커밋 메시지에 남긴다. 안내서는 이미 있는 구성 요소를 감사하는 절차이고, 새 가드에 대한 말은 이 원천에 없다.
- 테스트, 검증기, 권한 게이트, 안전이 일인 검사에는 쓰지 않는다. 이들은 남긴다.
- effort, 상한, 타임아웃 같은 값에는 "지운다" 대신 "목표 모델에서 잰 기록이 있는가" 를 묻는다.

## 프롬프트 문장

```text
이 에이전트 하네스의 구성 요소를 나열해 줘. 반복 제한, 도구와 결과 형식, 컨텍스트 관리, 서브에이전트, 주입하는 리마인더, 요청 설정이야.
구성 요소마다 "어느 모델의 어떤 실패 때문에 넣었나" 를 git 이력과 주석에서 찾아 1줄로 적어 줘. 찾지 못하면 "모름" 이라고 적어 줘.
테스트, 검증기, 권한 게이트는 남겨 줘.
제거나 변경은 제안만 해 줘. 고치지 마. 제안마다 무엇으로 재면 확인되는지 적어 줘.
```

## 근거

- Claude Code 2.1.335 가 이 감사를 명령으로 더했다. "Added /claude-api harness-audit to find agent harness code written for older models (loop limits, sub-agents, context management, injected reminders, session-start code) and propose fixes as a diff" [변경 이력 2.1.335](https://code.claude.com/docs/en/changelog#2-1-335)
- 안내서의 첫 원칙이다. "a harness setting is a per-model artifact. A component that is dead weight on one generation may have been load-bearing on the last, and its right value may change again on the next." 이 문장과 아래 인용은 Claude Code 2.1.335 에 든 `shared/harness-audit.md` 에 있다. [변경 이력 2.1.335](https://code.claude.com/docs/en/changelog#2-1-335)
- 안내서 Step 2 의 질문이다. "which failure, on which model, was this added for - and does that failure still reproduce on the target model?" 같은 Step 의 뒤쪽은 이렇게 적는다. "A component nobody can tie to a failure is suspect; one tied to a retired model's failure is a presumptive removal candidate; one tied to a failure that still reproduces stays." [변경 이력 2.1.335](https://code.claude.com/docs/en/changelog#2-1-335)
- 안내서는 제거를 가설로 다룬다. "every removal is a hypothesis to measure (Step 7), not a conclusion." Step 7 은 발견 1개씩 사용자의 평가로 시험하라고 하고, 검사를 지우는 것을 시험하려면 그 검사가 막던 실패를 과제에 먼저 넣으라고 한다. [변경 이력 2.1.335](https://code.claude.com/docs/en/changelog#2-1-335)
- 안내서의 유지 목록은 결정적 검사와 보안 층을 남긴다. "Deterministic checks and security layers stay: tests, validators, schema checks in code, permission gates". 지금 측정으로 이득이 확인된 구성 요소도 남긴다. [변경 이력 2.1.335](https://code.claude.com/docs/en/changelog#2-1-335)
- 안내서는 값을 지우지 않는다. "Effort, `max_tokens`, caps, timeouts, budgets, and compaction thresholds are values for a measurement to set, not guards to remove". 그리고 이렇게 적는다. "An audit that finds nothing should change nothing". [변경 이력 2.1.335](https://code.claude.com/docs/en/changelog#2-1-335)
- 충돌: 안내서는 한 컨텍스트에 들어가는 작업에 정확성을 위해 매 호출이나 단계마다 붙인, 리드 모델과 같거나 낮은 등급의 리뷰어·조언자·전문 에이전트를 제거 후보로 든다. 이유는 "On work that fits one context, one strong model at the right effort does as well alone; a helper adds its full cost" 다. 기본 수정은 "One loop, one model" 이다. 품질 검사는 요청이나 저장소가 유지를 요구할 때만 끝난 결과에 1번 하는 것으로 남긴다. 자체 기준이 없는 재검사는 마지막에 해도 남기지 않는다. 적어 둔 기준을 채웠는지 보는 검사와 안전이 일인 검사는 남긴다. 카드 `adversarial-review-with-judge` 는 한 단계 낮은 모델의 리뷰 스레드도 권하고, `grade-outside-session` 은 외부 지표가 없을 때 다른 세션의 채점을 권한다. 그래서 갈리는 곳은 기준 없이 하는 추가 리뷰를 기본으로 두느냐다. [변경 이력 2.1.335](https://code.claude.com/docs/en/changelog#2-1-335)
- 주의: 안내서 원문은 Claude Code 에 든 파일이고 공개 URL 이 없다. 위 링크는 이 명령을 알린 변경 이력 항목이다. 원문 사본은 `raw/2026-12-03_anthropic_harness-audit/` 에 있다.
- 주의: 안내서는 지침이다. 이 지침을 따랐을 때의 효과 측정값은 이 원천에 없다.
- Claude 의 해석: 안내서의 대상은 API 로 만든 에이전트 하네스 코드다. skill, CLAUDE.md, hook 같은 설정 파일에 같은 질문을 쓰는 것은 이 카드의 확장이다. 관련 카드는 `skill-half-life-try-plain-prompt` 다.
