---
id: drop-patches-for-gaps-model-no-longer-has
title: 옛 모델의 빈틈을 메우던 문장을 프롬프트에서 뺀다. 재확인 의식, 부스터, 추론 지시, 의무 위임이다
type: anti-pattern
scope: both
tags: [context, prompt, harness, half-life, cost]
source_note: notes/2026-12-08_anthropic_unhobbling-agent-harnesses.md
source_url: "https://claude.dev/blog/unhobbling-agent-harnesses/"
author: Lance Martin (Anthropic)
tier: T1
source_date: 2026-12-08
valid_as_of: 2026-12-11
model_context: 글은 Claude Opus 4.5 부터 Claude Opus 5.5, Claude Fable 5.2 까지 여러 모델을 든다. 검증 의식 수치는 Claude Opus 5.5 로 쟀다. 다른 수치의 모델은 이 원천에 없다
half_life: short
review_by: 2027-03-11
status: active
superseded_by:
---
## 원칙

프롬프트, CLAUDE.md, skill 에서 아래 4가지 문장을 뺀다. 글은 이것들을 옛 모델의 빈틈을 메우려고 넣은 구조로 든다. 글이 잰 3가지(재확인, 부스터, 의무 위임)는 비용을 늘렸고 성능 이득은 보고되지 않았다.

1. 한 일을 다시 확인하라는 문장. 예: "double-check your work".
2. IMPORTANT, MUST, CRITICAL 과 "특히 조심해" 같은 부스터.
3. 추론을 글로 써 내라는 문장.
4. 서브에이전트에게 반드시 맡기라는 문장과 미리 정한 역할 나누기.

뺀 자리에는 목표, 이유, 완료 기준을 적는다. 검증은 끝난 결과를 완료 기준으로 검사하는 것으로 한다. 결과가 얕으면 지시를 더하기 전에 effort 를 올려 본다. 남기는 규칙에는 언제 적용되는지와 이유를 적는다.

## 언제 쓰나

- 프롬프트, CLAUDE.md, skill 을 새로 쓰거나 고칠 때 쓴다.
- 주력 모델을 바꾼 뒤 예전 지시문을 다시 볼 때 쓴다.
- 순서나 빠짐없음이 중요한 단계는 빼지 않는다. 글의 지침은 순서나 빠짐없음이 중요하지 않으면 단계를 처방하지 말라는 것이다.
- 필요한 승인, 경계를 강제하는 도구, 안전장치로 둔 강한 한도는 빼지 않는다.
- 하네스 코드의 구성 요소를 하나씩 재는 절차는 카드 `harness-guard-is-per-model` 을 본다.

## 프롬프트 문장

```text
<파일 경로> 의 지시문에서 아래 4가지에 해당하는 문장을 찾아 줘.
1. 한 일을 다시 확인하라는 문장
2. IMPORTANT, MUST, CRITICAL, "특히 조심" 같은 강조
3. 생각을 글로 써 내라는 문장
4. 서브에이전트에게 반드시 맡기라는 문장
문장마다 위치와, 지워도 된다고 보는 이유를 1줄로 적어 줘. 파일은 고치지 마.
순서나 빠짐없음이 중요한 단계, 승인 절차, 권한 경계는 후보에서 빼 줘.
지운 뒤 결과가 달라지는지 무엇으로 확인할지도 문장마다 적어 줘.
```

## 근거

- 글은 옛 방식이 지금은 안티패턴이 됐다고 적는다. "The patches below now often add cost without adding any performance gains." [글](https://claude.dev/blog/unhobbling-agent-harnesses/)
- 검증 의식: 글은 Opus 5 부터 모델이 시키지 않아도 자기 작업을 확인하기 시작했고, 문서가 이런 지시를 지우라고 권한다고 적는다. 환불이나 에스컬레이션 뒤에 주문을 다시 조회하라는 지시를 Claude Opus 5.5 에 넣자 비용이 약 23% 늘었고 성능 이득은 없었다. [글](https://claude.dev/blog/unhobbling-agent-harnesses/)
- 중간 리뷰: 매 도구 호출을 확인하는 리뷰어는 티켓당 비용을 약 89% 올렸고 정확도를 올리지 않았다. [글](https://claude.dev/blog/unhobbling-agent-harnesses/)
- 부스터: 글은 부스터를 "a secondary, uncalibrated effort signal" 이라고 부른다. "be extra careful on every ticket" 은 환불 티켓에 환불 이력 확인을 더해 비용을 약 11% 올렸다. [글](https://claude.dev/blog/unhobbling-agent-harnesses/)
- 추론 지시: 글은 Claude 4 모델부터 전용 think 도구가 대부분 필요 없어졌다고 적는다. "With Opus 5.5, instructions that ask Claude to write out its reasoning may even cause a request to be declined." [글](https://claude.dev/blog/unhobbling-agent-harnesses/)
- 의무 위임: 사실 확인을 전문 에이전트에게 반드시 보내게 하자 티켓당 비용이 약 55% 늘었다. 비교 대상은 전문 에이전트를 쓸 수 있게만 둔 같은 하네스다. 전문 에이전트가 조회를 했고 Claude 도 같은 주문을 자주 다시 조회했다. [글](https://claude.dev/blog/unhobbling-agent-harnesses/)
- 대신 쓸 것: 글의 지침은 "Give Claude the goal, the reasons behind it, and completion criteria", "Run checks on finished work against clear completion criteria", "If work looks shallow, try higher effort before adding instructions", "For the rules you keep, say when they apply and why" 다. [글](https://claude.dev/blog/unhobbling-agent-harnesses/)
- 남길 것: 글의 지침은 "Avoid prescribing steps unless their order or completeness matters", "keep required approvals", "keep hard limits as backstops", "Keep narrow tools that enforce a boundary or that testing shows are useful" 다. [글](https://claude.dev/blog/unhobbling-agent-harnesses/)
- 글은 Claude Code 가 Claude Opus 5 와 Claude Fable 5 같은 모델에서 시스템 프롬프트의 80% 이상을 지웠고 코딩 평가에서 잴 수 있는 손실이 없었다고 적는다. [글](https://claude.dev/blog/unhobbling-agent-harnesses/)
- 글은 이 지침을 명령으로 담았다고 적는다. Claude Code 지시문은 `/doctor prompt-audit`, 자체 하네스의 프롬프트는 `/claude-api prompt-audit`, 하네스 코드는 `/claude-api harness-audit` 이다. [글](https://claude.dev/blog/unhobbling-agent-harnesses/)
- 합의: 관련 카드 `harness-guard-is-per-model` 은 하네스의 구성 요소가 모델마다 다른 산물이라고 하고 제거를 하나씩 재라고 한다. 관련 카드 `delegate-goal-not-task` 는 개별 작업 대신 목표를 주라고 한다. 관련 카드 `skill-half-life-try-plain-prompt` 는 스킬에 이전 세대 모델에 맞춘 지시가 들어간다고 한다.
- 합의: Jon Williams 는 모델 출시마다 AI 의 실수가 옮겨 가서 지난 분기에 꼭 필요했던 hook 이 이번 분기에는 잡음이라고 적고, 도구를 만드는 만큼 쉽게 지운다고 적는다. [Jon Williams 글](https://jonathannen.com/principles-of-loop-engineering/#6.-a-loop-has-to-be-able-to-subtract) 이 원천은 프롬프트 문장이 아니라 hook 과 도구를 말한다.
- 주의: 수치는 글이 "toy support-desk benchmark" 라고 부르는 벤치마크의 값이다. 다른 작업에서 같은 크기의 비용이 나는지는 이 원천에 없다. 글은 지침이 모든 하네스에 맞지 않을 수 있다고 적고, 적용 전과 후에 평가를 돌려 점수와 비용을 비교하라고 적는다.
- 주의: 글이 피하라고 한 것은 중복된 검증 지시와 중간 품질 리뷰 단계다. 끝난 결과에 대한 검사는 글이 권한다. 그래서 이 카드는 끝난 결과를 다른 세션이 검증하는 카드 `grade-outside-session`, `adversarial-review-with-judge` 와, 검증하는 쪽을 프롬프트에 적으라는 카드 `name-workflow-shape-and-stop-condition` 과 충돌한다고 보지 않는다. 이 판단은 이 카드의 해석이다.
- 주의: 원칙의 "4가지" 묶음과 프롬프트 문장은 이 카드가 글의 안티패턴 중 프롬프트 문장으로 나타나는 것을 골라 정리한 것이다. 글은 좁은 도구, 작은 토큰 예산, 시간 신호 없음도 안티패턴으로 든다. 글의 묶음으로는 부스터가 자원 신호 쪽, 의무 위임이 푸는 방법을 정해 주는 쪽에 있다. 근거 첫 줄의 인용은 글의 첫 묶음(검증 의식, 중간 리뷰, 추론 스캐폴드)에 대한 말이다.

## 지난 방식

- 2026-12-08 글 기준: "double-check your work" 같은 검증 지시, 작업 단계마다 붙인 평가자, `<brainstorm>` 태그와 think 도구, IMPORTANT·MUST·CRITICAL 강조를 하네스에 더하던 방식이다. 글은 이것들이 옛 모델의 한계를 메우려는 구조였다고 적는다.
