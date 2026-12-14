---
id: cross-model-review
title: 작성한 모델과 다른 모델에게 리뷰를 맡긴다
type: pattern
scope: agent-task
tags: [verification, review, cross-model]
source_note: notes/2026-09-26_svdev_ai-code-review.md
source_url: "https://www.youtube.com/watch?v=Be5b6D1IoLI&t=820s"
author: 실밸개발자 (Meta 시니어 엔지니어)
tier: T2
source_date: 2026-09-26
valid_as_of: 2026-12-04
model_context: Claude Code (Opus), Codex (GPT-5.5), 2026-09
half_life: short
review_by: 2027-03-04
status: active
superseded_by:
---
## 원칙

작업한 세션은 자기 작업을 리뷰할 때 확증 편향을 보인다. 발표자는 새 세션을 열어도 같은 모델이면 놓치는 것이 남는다고 말한다. 그래서 사용자는 리뷰를 다른 회사의 모델에게 맡긴다. 리뷰어에게는 변경 내용과 테스트만 주고, 작성자의 설명은 나중에 준다.

## 언제 쓰나

- 머지 전에 사람이 볼 시간이 없는 변경에 쓴다.
- 같은 모델의 새 세션 리뷰가 "문제 없음" 만 반복할 때 쓴다.
- 두 번째 모델을 쓸 수 없으면, 같은 모델의 새 세션을 쓴다. 관련 카드는 `grade-outside-session` 이다.

## 프롬프트 문장

```text
이 변경은 다른 모델이 작성했다. 작성자의 설명은 아직 주지 않는다.
[diff 를 얻는 명령] 의 결과와 테스트만 읽고, 이 변경이 무엇을 하는지 5줄 이내로 적어 줘.
그다음 이 변경을 깨뜨릴 입력이나 실행 순서를 3개 이상 만들고, 실행할 수 있으면 실행해서 결과를 붙여 줘.
마지막으로 내가 작성자의 설명을 주면, 네가 적은 내용과 다른 점을 알려 줘.
스타일은 지적하지 말아 줘. 재현했거나 코드 경로를 줄 번호로 보일 수 있는 문제만 보고해 줘.
```

## 근거

- 발표자는 자기가 한 작업의 리뷰를 같은 세션에 시키면 확증 편향이 생겨 리뷰를 잘 못 한다고 말했다. 새 세션을 열어도 같은 모델이면 놓치는 것이 있다고 말했다. [▶ 13:40](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=820s)
- 발표자는 Codex 의 GPT 모델이 Claude 의 작업을 리뷰하면 두 모델이 서로 보완된다고 말했다. 발표자의 순서는 Codex 로 코딩, Claude 로 리뷰, Codex 로 수정이다. [▶ 14:00](https://www.youtube.com/watch?v=Be5b6D1IoLI&t=840s)
- 주의: 이 주장은 발표자 1명의 경험이다. 발표자는 비교 데이터를 보여 주지 않았다.
- 주의: 원칙의 마지막 문장과 프롬프트 문장의 "설명을 나중에 준다" 와 "깨뜨릴 입력 3개" 는 Aside 의 크로스 리뷰 예시를 줄인 것이다. 발표자의 발언이 아니다.
- 주의: Aside 는 두 모델이 같은 공개 코드로 학습해서 공통으로 놓치는 것이 남는다고 지적한다. Aside 는 근거로 LLM 의 자기선호 편향 연구를 든다. [arXiv 2404.13076](https://arxiv.org/abs/2404.13076) Claude 는 이 논문의 원문을 확인하지 않았다.
- 주의: 모델 사이의 차이는 모델 세대마다 바뀐다. 그래서 half_life 는 short 다.
- 주의: 자동 생성 자막 기준이다.
- 주의: Claude Code 팀의 검증 글은 1차 리뷰어 위에 더 비싼 두 번째 리뷰어를 더하는 것이 1차를 조율하는 것보다 자주 더 나쁜 방법이라고 적는다. 다른 회사의 모델을 리뷰어로 쓰는 것에 대한 말은 그 글에 없다. 이 카드의 순서는 리뷰어를 더하는 것이 아니라 리뷰어를 다른 모델로 두는 것이다. 카드는 `tune-one-reviewer-before-stacking` 이다. [검증 글](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)

## 지난 방식

- 같은 세션에게 "리뷰해 줘" 라고 묻는 방식이다. 관련 카드 `grade-outside-session` 이 이 방식을 2024년식으로 적는다.
