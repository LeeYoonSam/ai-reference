---
id: ban-what-needs-nuance
title: 잘 쓰기 어려운 것은 금지하고 허용 구역을 좁힌다
type: pattern
scope: agent-task
tags: [environment, lint, architecture]
source_note: notes/2026-11-14_ai-engineer_all-code-is-slop.md
source_url: "https://www.youtube.com/watch?v=O_zcc6Xl12g&t=326s"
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

잘 쓰려면 뉘앙스가 필요한 기능은 에이전트가 자주 잘못 쓴다. 사용자는 그 기능을 리뷰에서 매번 잡지 않는다. 사용자는 그 기능을 제품 코드에서 금지하고, 좁은 구역 안에서만 허용한다. 구역의 경계는 폴더 이름으로 드러내고 린트로 강제한다. 이렇게 하면 그 문제는 범주째 사라지고 리뷰 항목에서 빠진다.

## 언제 쓰나

- 리뷰에서 같은 기능의 오용을 반복해서 지적할 때 쓴다.
- 에이전트가 계층 경계를 넘는 import 를 만들 때 쓴다.
- 금지한 기능을 대신할 API 가 이미 있거나 만들 수 있을 때 쓴다. 대안이 없으면 금지는 우회만 낳는다.

## 프롬프트 문장

```text
최근 리뷰 코멘트와 되돌린 커밋에서, 잘못 쓰인 사례가 2번 이상 나온 기능이나 API 를 찾아 줘.
기능마다 3가지를 제안해 줘: 금지할 범위, 허용할 폴더, 대신 쓸 API.
금지는 린트 규칙이나 의존성 검사로 만들어 줘. 기존 위반 목록도 같이 보여 줘.
```

## 근거

- Lauren Tan 은 잘 쓰려면 뉘앙스가 필요한 것은 슬롭으로 이어진다고 말했다. 예는 React 의 `useEffect` 다. [▶ 05:26](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=326s)
- 팀은 `useEffect` 를 제품 코드에서 금지했다. Dune API 안의 일부 위치에서만 허용한다. 발표자는 이 문제가 범주째 제거되어 코드 리뷰에서 다시 잡을 필요가 없다고 말했다. [▶ 05:52](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=352s)
- 사례: 에이전트가 main 스레드 코드를 renderer 스레드로 import 해서 long task 와 jank 가 생겼다. 팀은 최상위 폴더 이름을 `electron-renderer` 와 `electron-main` 으로 정했다. 두 폴더 사이의 import 는 의존성 그래프 분석기와 린트 규칙이 막는다. [▶ 06:10](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=370s)
- 발표자는 이 린트 규칙이 만들기 쉽고, 리뷰에서 생각할 것을 하나 줄인다고 말했다. [▶ 06:46](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=406s)
- 주의: 이 카드는 발표자의 두 사례(`useEffect` 금지, 폴더 경계)를 한 패턴으로 묶었다. "대안이 없으면 금지는 우회만 낳는다" 는 이 카드의 판단이고 발표자의 발언이 아니다.
- 주의: Aside 는 에이전트가 `eslint-disable` 같은 억제 지시어로 린트를 우회할 수 있다고 지적한다. 발표자는 이 문제를 말하지 않았다.
- 주의: 자동 생성 자막 기준이다. 사례는 발표자의 자기 보고다.
