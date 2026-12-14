---
id: show-real-limits-avoid-undersized-budgets
title: 실제 시간과 토큰 한도를 보여 주고 빨리 끝낼지 다 쓸지 말한다. 너무 작은 예산은 일을 일찍 멈추게 할 수 있다
type: pattern
scope: both
tags: [context, prompt, harness, cost, budget]
source_note: notes/2026-12-08_anthropic_unhobbling-agent-harnesses.md
source_url: "https://claude.dev/blog/unhobbling-agent-harnesses/"
author: Lance Martin (Anthropic)
tier: T1
source_date: 2026-12-08
valid_as_of: 2026-12-11
model_context: 글은 시간 신호에 대해 Claude Opus 5.5 를 든다. 예산 실험의 모델은 이 원천에 없다
half_life: short
review_by: 2027-03-11
status: active
superseded_by:
---
## 원칙

작업에 시간이나 토큰 한도가 있으면 그 실제 값을 Claude 에게 보여 준다. 그리고 빨리 끝내는 쪽인지 주어진 자원을 쓰는 쪽인지 말한다. 작업에 비해 너무 작은 한도는 Claude 가 일을 끝내기 전에 멈추게 할 수 있다. 강제되는 한도(hard limit)는 안전장치로 따로 남긴다. 한도를 지금 모델의 사용량에 맞춰 잡으라는 것은 이 카드의 해석이다. 글은 한 모델에 맞춘 예산이 다른 모델에는 작을 수 있다고 적는다.

## 언제 쓰나

- 긴 작업을 맡길 때 쓴다.
- 프롬프트나 하네스에 토큰 예산, 타임아웃, 횟수 제한을 적을 때 쓴다.
- 모델을 바꾼 뒤 예전에 잡은 예산을 다시 볼 때 쓴다.
- Claude 가 일을 남기고 일찍 멈출 때 쓴다. 피할 멈춤의 종류를 이름으로 들고, 필요한 승인은 남긴다.

## 프롬프트 문장

```text
이 작업의 한도는 <시간> 과 <토큰이나 비용> 이야. 실제로 적용되는 값이야.
한도 안에서 <빨리 끝내는 것 / 주어진 자원을 써서 꼼꼼히 하는 것> 을 우선해 줘.
한도가 남아 있으면 "나머지는 다음에 이어서 한다" 는 메모를 쓰고 멈추지 마. 이어받을 세션이 없어.
<승인이 필요한 행동> 앞에서는 멈추고 내 승인을 기다려 줘.
```

## 근거

- 글은 Claude 가 문제를 어떻게 풀지 정할 때 시간이 얼마나 있는지, 얼마나 쓸 수 있는지, 얼마나 열심히 할지를 아는 것이 자주 도움이 된다고 적는다. 하네스가 이 신호를 숨기거나 왜곡할 수 있다. [글](https://claude.dev/blog/unhobbling-agent-harnesses/)
- 글의 지침이다. "Show Claude the real time and token limits it should plan around." "Say whether to finish quickly or use the resources available." "Avoid resource limits that are too small for the task, but keep hard limits as backstops." [글](https://claude.dev/blog/unhobbling-agent-harnesses/)
- 글은 토큰 사용량이 모델마다 다르다고 적는다. "Token use varies by model and a budget sized for one model may be too small for another." 글의 예는 thinking 이다. Claude Opus 4.8 과 그 전의 Opus 모델에서는 기본으로 꺼져 있었고 Opus 5.5 에서는 항상 켜져 있다. [글](https://claude.dev/blog/unhobbling-agent-harnesses/)
- 글의 실험이다. 티켓 12개 교대에 6,000 토큰 예산을 주고 카운트다운을 보여 줬다. 한도를 강제하는 것은 없었다. 카운트다운이 줄자 Claude 가 멈추고 아무도 받지 않는 인계 메모를 썼다. 각 교대의 마지막 5개 티켓 중 41% 만 해결했다. 40,000 토큰 예산에서는 100% 였다. [글](https://claude.dev/blog/unhobbling-agent-harnesses/)
- 글은 시간에 대해 적는다. 한도에 대한 경과 시간을 보여 주는 시계가 없으면 Claude 가 일한 시간을 잘못 짐작할 수 있다. 끝낼 수 없는 일을 시작하거나, 확인할 시간이 남았는데 멈출 수 있다. [글](https://claude.dev/blog/unhobbling-agent-harnesses/)
- 글은 Opus 5.5 가 하네스가 보여 주는 경과 시간에 잘 반응한다고 적는다. 시간 예산이 있으면 Claude 가 일의 속도를 조절하고 서브에이전트를 더 많이 병렬로 돌려 더 빨리 끝낼 수 있다. [글](https://claude.dev/blog/unhobbling-agent-harnesses/)
- 글은 일찍 멈추는 문제에 대해 적는다. 피할 멈춤의 종류를 이름으로 들되 필요한 승인은 남긴다. [글](https://claude.dev/blog/unhobbling-agent-harnesses/)
- 주의: 관련 카드 `workflow-small-slice-and-budget-first` 는 프롬프트에 에이전트 수나 토큰 예산을 적으라고 한다. 이 카드의 글은 너무 작은 예산이 일을 일찍 멈추게 할 수 있다고 한다. 두 카드를 함께 쓰면, 예산은 작은 조각을 돌려 본 사용량에서 잡는다. 이 판단은 이 카드의 해석이다.
- 합의: 관련 카드 `harness-guard-is-per-model` 의 근거는 상한, 타임아웃, 예산을 지울 가드가 아니라 측정으로 정할 값으로 본다.
- 주의: 수치는 글이 "toy support-desk benchmark" 라고 부르는 벤치마크의 값이다. 18개 교대의 마지막 5개 티켓 90개 중 37개를 해결한 것이 41% 다.
- 주의: 프롬프트 문장의 "이어받을 세션이 없어" 는 글의 실험에서 인계 메모를 아무도 받지 않았다는 점에서 가져온 것이다. 이어받는 세션이 실제로 있으면 그 줄을 뺀다. 이 문장은 이 카드가 만든 것이다.
