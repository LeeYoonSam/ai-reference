---
id: self-review-before-pr-then-ci-review
title: PR 전 셀프 리뷰가 기본적인 것을 잡고, PR 후 리뷰는 무거운 분석만 한다
type: pattern
scope: agent-task
tags: [verification, review, git-hook, ci]
source_note: notes/2026-09-26_svdev_ai-code-review.md
source_url: "https://www.youtube.com/watch?v=Be5b6D1IoLI&t=250s"
author: 실밸개발자 (Meta 시니어 엔지니어)
tier: T2
source_date: 2026-09-26
valid_as_of: 2026-12-04
model_context: Claude Code (Opus), Codex (GPT-5.5), 2026-09
half_life: medium
review_by: 2027-12-04
status: active
superseded_by:
---
## 원칙

AI 리뷰는 두 시점에서 돈다. 첫 번째는 PR 을 만들기 전이다. 작성자의 로컬에서 git pre-push 훅이 셀프 리뷰를 실행하고, 문제가 있으면 push 를 막는다. 두 번째는 PR 을 만든 뒤다. CI 의 에이전트가 PR 에 코멘트를 단다. 앞 단계가 명백한 실수를 잡아야 뒷 단계가 더 무거운 분석에 집중한다.

## 언제 쓰나

- 팀의 PR 리뷰가 컨벤션 위반과 깨진 테스트 지적으로 채워질 때 쓴다.
- 셀프 리뷰를 사람의 기억에 맡기고 있을 때 쓴다. 훅으로 강제한다.
- 훅은 커밋이 아니라 push 에 건다. 커밋마다 리뷰하면 토큰을 많이 쓰고 작업이 느려진다.

## 프롬프트 문장

```text
이 저장소에 git pre-push 훅을 만들어 줘.
훅은 기준 브랜치와의 diff 를 리뷰하고, 막아야 할 문제가 있으면 push 를 중단한다.
막을 것은 이것만이다: 명백한 런타임 오류, 깨지거나 건너뛴 테스트, 하드코딩된 비밀 값, 디버그 잔재.
스타일과 개선 제안은 push 를 막지 않고 출력만 한다.
훅을 만든 뒤 일부러 버그 2개를 넣은 커밋으로 훅이 push 를 막는지 확인해 줘. 확인이 끝나면 그 커밋을 지워 줘.
```

## 근거

- 발표자는 코드 리뷰 에이전트가 PR 생성 전과 PR 생성 후 두 곳에서 돌아야 한다고 말했다. [▶ 04:10](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=250s)
- 발표자는 셀프 리뷰를 훅으로 강제하라고 말했다. PR 전에 잡을 것은 명백한 실수, 깨진 테스트, 컨벤션 위반이다. 목적은 동료의 시간을 아끼고 PR 의 신뢰도를 올리는 것이다. [▶ 05:00](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=300s)
- 발표자는 두 시점이 누적된다고 말했다. PR 전에 잡은 것은 PR 후에 잡을 필요가 없어서, PR 후 리뷰는 더 무거운 분석에 집중한다. [▶ 06:12](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=372s)
- 발표자는 리뷰가 문제를 찾으면 흐름을 막아야 한다고 말했다. 리뷰를 하고 그냥 커밋하면 리뷰의 의미가 없다. [▶ 19:12](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=1152s)
- 발표자는 Claude Code 훅 대신 git 훅을 골랐다. 이유는 Claude 가 없던 때부터 git 훅을 써 왔고 git 과 더 잘 연동된다는 것이다. [▶ 18:34](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=1114s)
- 발표자는 실습에서 훅의 시점을 커밋 전에서 PR 생성 전으로 바꿨다. 이유는 커밋마다 리뷰하면 토큰 소비가 크고 생산성이 떨어지기 때문이다. [▶ 21:00](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=1260s) PR 생성은 git 이벤트가 아니어서 에이전트가 pre-push 훅을 제안했고 발표자가 받아들였다. [▶ 21:44](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=1304s)
- 주의: 실습에서 만든 pre-push 훅의 요약 화면은 한계를 적는다. `git push --no-verify` 로 우회할 수 있다. `claude` CLI 가 없거나 실행이 오류로 끝나면 리뷰를 건너뛰고 push 를 허용한다(Fail-open). 리뷰는 `bypassPermissions` 로 돈다. Aside 는 이 훅이 팀에 리뷰를 강제하는 수단으로는 부족할 수 있다고 적는다. [▶ 23:55](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=1435s)
- 주의: Aside 는 push 마다 1~3분과 토큰 비용이 들면 `git push --no-verify` 우회가 습관이 된다고 지적한다. 이 화면에서 자동 자막은 "그래서 트레이드 5회" 뿐이다. 우회를 설명하는 말은 자막에 없다. [▶ 24:07](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=1447s)
- 주의: 프롬프트 문장의 "막을 것" 목록은 발표자의 발언과 Aside 의 예시를 합친 것이다. 버그 2개로 확인하는 절차는 발표자의 실습이다. Aside 는 실습 구간을 16:09~36:03 으로 적는다.
- 주의: 자동 생성 자막 기준이다.
