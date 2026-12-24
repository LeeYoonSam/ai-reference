---
id: verify-skill-in-each-repo
title: 저장소마다 끝까지 실행해 보는 방법을 verify skill 로 적어 둔다
type: pattern
scope: agent-task
tags: [verification, runtime-verification, skill]
source_note: notes/2026-12-23_boris-cherny_how-i-use-claude-code.md
source_url: "https://x.com/bcherny/status/2135821789733499201"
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

Claude 가 자기 결과를 끝에서 끝까지 확인할 방법을 저장소에 둔다. 방법은 `.claude/skills/verify/SKILL.md` 다. 내용은 짧다. 어디서 실행하나, 어떻게 빌드하나, 무엇으로 깨뜨려 보나, 무엇을 보고하나를 적는다. 절차가 저장소마다 다르므로 공통 skill 1개로 합치지 않는다. 마지막 문장은 이 카드의 해석이다.

## 언제 쓰나

- 세션마다 앱을 띄우는 명령을 다시 알아내고 있을 때 쓴다. 공식 문서가 드는 이유와 같다. [문서](https://code.claude.com/docs/en/skills)
- 테스트와 타입 검사는 통과했는데 화면이나 동작이 틀린 일이 반복될 때 쓴다. 이 항목은 이 카드의 해석이다.
- 최적화나 예약 작업을 맡기기 전에 쓴다. 확인할 방법이 없으면 Claude 가 목표에 닿았는지 알 수 없다. 글이 확인 방법과 연결한 것은 최적화다. 예약 작업은 이 카드의 해석이다.

## 프롬프트 문장

```text
이 저장소에 .claude/skills/verify/SKILL.md 를 만들어 줘.
먼저 실제로 빌드하고 실행해 보고, 성공한 명령만 적어 줘.
담을 것: 실행 위치, 빌드, 변경을 깨뜨려 볼 방법(이상한 입력, 큰 입력, 중간 취소, 같은 일 두 번), 끝나고 보고할 것.
빌드나 실행이 안 되면 고친 척하지 말고 오류를 그대로 보고하라는 줄을 넣어 줘.
```

## 근거

- 글은 확인할 방법을 주는 것이 1년 전과 똑같이 유효한 유일한 팁일 수 있다고 적는다. "Your results will be way better if Claude can verify its work." [4/](https://x.com/bcherny/status/2135821789733499201)
- 글은 가장 좋은 방법이 "verify" 라는 skill 을 만들어 해당 `.claude/skills/` 폴더에 두는 것이라고 적는다. 여러 개를 둘 수 있고 중첩할 수 있다. [4/](https://x.com/bcherny/status/2135821789733499201)
- 첨부 이미지의 예시는 실행 위치 1줄과 단계 3개다. 마지막 단계는 "Say what you ran and what it showed. If it didn't build or start, give the error." 다. [4/](https://x.com/bcherny/status/2135821789733499201)
- 글은 최적화를 맡길 때 이 방법과 함께 쓰는 것이 특히 중요하다고 적는다. [10/](https://x.com/bcherny/status/2135821801209184764)
- 공식 문서: 기본 `/verify` 는 기록된 방법이 없으면 알아낸 방법을 이 파일에 쓴다. 저장소 루트의 이 파일은 기본 `/verify` 를 대신한다. [문서](https://code.claude.com/docs/en/skills)
- 주의: 같은 이름이면 개인 skill 이 프로젝트 skill 보다 먼저다. 개인 폴더에 `verify` 를 두면 저장소 루트의 `verify` 가 가려진다. 하위 폴더에 중첩한 skill 은 함께 남는다. [문서](https://code.claude.com/docs/en/skills)
- 주의: 이 이름의 skill 이 있으면 Claude 는 커밋 직전에 실행하라는 지침을 받는다. 문서나 테스트만 바꾼 커밋은 빠진다. 팀 저장소에 넣으면 팀원의 세션에도 적용된다. 마지막 문장은 이 카드의 해석이다. [문서](https://code.claude.com/docs/en/skills)
- 합의: 관련 카드 `review-verification-artifacts` 는 에이전트가 직접 실행한 증거를 받으라고 한다. 이 카드는 그 실행 방법을 저장소에 두라고 한다.
- 주의: 효과를 잰 수치는 이 원천에 없다.
