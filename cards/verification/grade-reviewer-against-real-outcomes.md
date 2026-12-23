---
id: grade-reviewer-against-real-outcomes
title: 리뷰어와 위험 분류기는 리뷰 코멘트가 아니라 실제 사고와 revert 로 채점한다
type: pattern
scope: agent-task
tags: [verification, review, evals, risk]
source_note: notes/2026-12-08_anthropic_prs-doubled-code-review.md
source_url: "https://claude.dev/blog/our-prs-doubled-every-45-days/"
author: Mohamed Hegazy (Anthropic)
tier: T1
source_date: 2026-12-08
valid_as_of: 2026-12-11
model_context: 글은 모델 이름을 들지 않는다. Code Review 와 Claude Approvals(beta)를 든다
half_life: medium
review_by: 2027-12-11
status: needs-review
superseded_by:
---
## 원칙

자동 리뷰어나 위험 분류기를 믿기 전에, 지난 기간의 결과 데이터로 평가 세트를 만들어 채점한다. 결과 데이터는 사용자에게 영향을 준 사고, revert, fix-forward, 여러 사용자가 반응한 이슈다. 사례마다 저장소를 리뷰 시점 상태로 되돌리고 버그가 무엇이었는지 1문장 정답을 둔다. 문제없이 남은 변경을 대조군으로 넣어 과잉 지적을 잰다. 조율에 쓰는 세트와 시험에 쓰는 세트를 나눈다. 켠 뒤에도 같은 결과 지표를 주기적으로 보고 분류기를 고친다.

## 언제 쓰나

- AI 코드 리뷰어의 초록불을 사람 리뷰를 줄이는 근거로 쓰려 할 때 쓴다.
- 어떤 변경에 사람이 필요한지 정하는 분류기나 등급 규칙을 만들 때 쓴다.
- 리뷰어의 프롬프트나 규칙을 고친 뒤 나아졌는지 확인할 때 쓴다.
- Claude 의 해석: 사고와 revert 기록이 몇 건뿐인 작은 저장소에서는 평가 세트가 작아 결과가 흔들린다. 글은 12개월의 데이터를 썼다. 작은 세트에 대한 말은 이 원천에 없다.

## 프롬프트 문장

```text
지난 <기간> 의 revert, 핫픽스, 사고 기록을 git 이력과 <이슈 트래커> 에서 모아 줘.
건마다 원인이 된 변경을 찾아 줘. 찾지 못하면 "원인 변경 모름" 으로 적고 세트에서 빼 줘.
건마다 버그가 무엇이었는지 1문장으로 적어 줘. 이 문장이 정답이야.
같은 기간에 머지되고 문제없이 남은 변경을 같은 수만큼, 비슷한 크기로 골라 대조군으로 넣어 줘.
<리뷰어> 를 각 변경의 리뷰 시점 상태에서 돌려 줘.
정답의 버그를 맞게 짚은 건수, 놓친 건수, 대조군에서 지적한 건수를 표로 보고해 줘.
```

## 근거

- 글은 처음에 코드 리뷰 코멘트를 봤고 쓸모가 없었다고 적는다. "code review comments can be subjective. They also tend to not be consistent or exhaustive, so it is hard to build an eval on top of them." [글](https://claude.dev/blog/our-prs-doubled-every-45-days/)
- 글은 대신 사용자에게 영향을 준 결과를 봤다고 적는다. 결과에는 보통 단일한 기준이 있어서 변경이 안전했는지 말할 수 있다. 지난 12개월에서 사고, 공개 이슈, revert 전부, fix-forward, 앱별 신호(canary 를 stable 로 올리지 못한 경우)를 모았다. [글](https://claude.dev/blog/our-prs-doubled-every-45-days/)
- 글은 Code Review 를 그 데이터로 최적화했고 9월 말까지 평가의 실제 사고 중 80% 가까이를 잡았다고 적는다. [글](https://claude.dev/blog/our-prs-doubled-every-45-days/)
- 글은 분류기를 과거 데이터로 조율하고 시험했고 일부를 떼어 뒀다고 적는다. "Because we tuned and tested our classifiers on historic data, with a set held out, we had a lot of confidence before enabling any of this in production." [글](https://claude.dev/blog/our-prs-doubled-every-45-days/)
- 글은 켠 뒤의 바깥 루프를 적는다. 매일 신뢰성, 사고, 버그, revert 를 보고 그 데이터로 분류기를 고친다. 평가 기준선을 놓치면 문제를 본다. [글](https://claude.dev/blog/our-prs-doubled-every-45-days/)
- 글의 결과 수치다. 머지된 변경 1,000건당 revert 가 6월 4.9 에서 10월 1.6 이 됐고, 같은 기간 머지된 변경은 7배 넘게 늘었다. [글](https://claude.dev/blog/our-prs-doubled-every-45-days/)
- Claude Code 팀의 검증 글은 Code Review 팀이 지난 사고와 revert 로 만든 평가의 구조를 적는다. 이 평가가 위 글의 평가와 같은 것이라는 말은 두 글에 없다. 둘을 같은 방법으로 묶은 것은 이 카드의 해석이다. 사례마다 저장소를 리뷰 시점 상태로 되돌리고 버그가 무엇이었는지 1문장 정답을 둔다. "Only findings that correctly describe the bug in question get points. They use merged and stable changes as a control to prevent over-flagging. Their tuning set is split out from the fixed test set". [검증 글](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- 검증 글은 재현율을 원시 발견, 검증 뒤, 최종 리뷰에서 따로 쟀다고 적는다. 시스템이 이미 찾은 버그를 잃는지 보기 위해서다. [검증 글](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- 검증 글은 Claude Code 팀이 리뷰어를 정기적으로 리뷰한다고 적는다. 머지 뒤 revert 된 변경 수, 머지 전에 유지보수자가 거절한 변경 수, 크기를 맞춘 깨끗한 변경 표본을 본다. [검증 글](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- 합의: 관련 카드 `grade-outside-session` 은 가장 좋은 검증 신호가 실제 지표 같은 외부 증거라고 한다. 관련 카드 `automerge-starts-as-dry-run` 은 자동 승인을 켜기 전에 표시가 정확했는지 데이터로 보라고 한다. 관련 카드 `risk-tier-decides-human-review` 는 리스크 등급으로 사람이 볼 변경을 고른다.
- 주의: 관련 카드 `feedback-to-rules` 는 사용자가 준 피드백을 모아 규칙으로 만들라고 한다. 이 카드의 글은 리뷰 코멘트가 평가의 정답으로는 맞지 않다고 한다. 쓰임이 다르다. 검증 글은 사람의 리뷰 코멘트와 revert 에서 패턴을 뽑아 규칙 후보로 삼는다고 적는다. 둘을 충돌로 보지 않는 것은 이 카드의 해석이다.
- 주의: 수치는 Anthropic 이 자기 저장소에 대해 보고한 값이다. 평가의 사례 수는 이 원천에 없다. 글은 자사 제품을 소개하는 글이기도 하다.
- 주의: 프롬프트 문장의 "같은 수만큼" 은 이 카드가 고른 시작값이다. 검증 글은 평가의 대조군을 "merged and stable changes" 라고 적고 수와 크기를 정하지 않는다. 크기를 맞추는 것은 검증 글이 리뷰어 점검에서 본다고 한 "a size-matched subset of changes that have stayed clean" 에서 빌렸다. 원인 변경을 찾지 못한 건을 세트에서 빼는 것도 이 카드의 해석이다.
- 주의: 평가 설계의 원문은 검증 글이 링크한 10월 글에 있다. 이 카드는 그 글을 읽지 않았다.
