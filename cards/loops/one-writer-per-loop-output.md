---
id: one-writer-per-loop-output
title: 루프의 출력마다 쓰는 루프를 하나만 둔다. 루프 사이의 흐름이 거꾸로 돌지 않게 한다
type: principle
scope: agent-task
tags: [loops, multi-agent, ownership, automation]
source_note: notes/2026-12-14_jonathannen_loop-engineering.md
source_url: "https://jonathannen.com/principles-of-loop-engineering/#2.-avoid-cycles"
author: Jon Williams (Pyn)
tier: T2
source_date: 2026-12-14
valid_as_of: 2026-12-16
model_context: 글은 모델 이름을 들지 않는다. 여러 에이전트 루프가 한 저장소와 데이터를 쓰는 경우를 든다
half_life: medium
review_by: 2027-12-16
status: active
superseded_by:
---
## 원칙

두 루프가 같은 출력을 쓰면 한 루프가 바꾼 것을 다른 루프가 되돌리는 진동이 생길 수 있다. 진동은 시스템을 불안정하게 하고 토큰을 이득 없이 쓴다. 그래서 루프의 출력마다 쓰는 루프를 하나만 정한다. 다른 루프는 그 출력을 읽기만 하게 한다. 글의 예에서 다른 에이전트는 그 출력을 소비한다. 읽기만 하게 하는 것을 일반 규칙으로 쓴 것은 이 카드의 일반화다. 루프들을 방향 있는 그래프로 그렸을 때 출력이 다음 루프로 흐르고 되돌아오지 않게 한다. 소유권을 나눌 수 없는 코드에서는 머지 충돌 수를 지켜보고 임계치에서 멈춘다.

## 언제 쓰나

- 루프를 2개 이상 같은 저장소, 문서, 데이터에 돌릴 때 쓴다.
- 새 루프를 더하기 전에, 그 루프가 쓰는 곳을 이미 다른 루프가 쓰는지 확인할 때 쓴다.
- 두 자동화가 서로의 변경을 되돌리는 PR 을 번갈아 만들 때 원인을 찾는 데 쓴다.

## 프롬프트 문장

```text
새 루프를 더하기 전에, 지금 도는 루프(<루프 목록이나 설정 파일 경로>)가 각각 쓰는 파일, 폴더, 데이터를 표로 만들어 줘.
새 루프가 쓰려는 곳이 기존 루프가 쓰는 곳과 겹치면 표에 표시하고 멈춰 줘. 겹치는 곳을 어느 루프가 소유할지는 내가 정한다.
새 루프는 다른 루프의 출력을 읽기만 하고 고치지 않게 설계해 줘.
```

## 근거

- 글의 원칙 2: 루프마다 따로 소유하는 출력이 있어야 한다. 두 에이전트가 같은 자산을 소유하면 진동이 생길 수 있다. "Agent A changes X, agent B changes it back, and then they loop." [글](https://jonathannen.com/principles-of-loop-engineering/#2.-avoid-cycles)
- 글은 진동이 시스템을 불안정하게 할 뿐 아니라 토큰을 이득 없이 태운다고 적는다. [글](https://jonathannen.com/principles-of-loop-engineering/#2.-avoid-cycles)
- 글은 피드백 루프가 본래 순환한다고 적고, 피할 순환은 루프 사이의 쓰기 소유권과 의존성에 있는 것이라고 적는다. 루프들을 DAG 로 생각하고 출력이 다음 에이전트로 흐르게 하며 거꾸로 흐르지 않게 하라고 적는다. [글](https://jonathannen.com/principles-of-loop-engineering/#2.-avoid-cycles)
- 사례: 키워드 조사 루프만 키워드 데이터를 쓴다. 다른 에이전트는 그 데이터를 읽어 다음 결과물을 만든다. 글은 이런 독립된 조사 자산이 루프를 시작하기 좋은 곳이라고 적는다. [글](https://jonathannen.com/principles-of-loop-engineering/#2.-avoid-cycles)
- 글은 코딩 에이전트에서는 레인을 나눌 수 있지만 소유권을 보장하기 어렵다고 적는다. 그래서 저자는 머지 충돌 수를 대리 지표로 보고, 임계치에 닿으면 루프를 멈춘다. [글](https://jonathannen.com/principles-of-loop-engineering/#2.-avoid-cycles)
- 합의: 관련 카드 `extract-then-verify-then-organize` 는 병렬 단계가 더하기만 하고 합치기와 이름 바꾸기는 혼자 도는 정돈 단계가 하게 한다. 같은 출력을 고치는 쪽을 하나로 두는 생각이 같다.
- 합의: 관련 카드 `loop-pauses-on-a-number` 는 충돌 수를 멈춤 숫자로 쓴다.
- 주의: 프롬프트 문장의 "표를 만들고 겹치면 멈춘다" 는 Claude 가 원칙을 적용 절차로 바꾼 것이다. 글은 소유권을 확인하는 절차를 적지 않는다.
- 주의: 운영 방식은 저자 1명의 자기 보고다. 진동이 실제로 얼마나 자주 생기는지 잰 값은 이 원천에 없다.
