---
id: weekly-maintenance-list
title: 미루는 유지보수 일을 목록으로 만들어 주 단위 예약 작업에 맡긴다
type: case
scope: agent-task
tags: [loops, automation, maintenance, schedule]
source_note: notes/2026-12-23_boris-cherny_how-i-use-claude-code.md
source_url: "https://x.com/bcherny/status/2135821792099041602"
author: Boris Cherny (Anthropic)
tier: T1
source_date: 2026-12-23
valid_as_of: 2026-12-24
model_context: 글은 Opus 5.6 을 지금 모델의 예로 든다
half_life: short
review_by: 2027-03-24
status: active
superseded_by:
---
## 원칙

사람이 미루기 쉬운 유지보수 일을 예약 작업에 맡긴다. 저자가 매주 맡기는 일은 죽은 코드 지우기, 앱을 퍼징해 크래시 찾기, 출시된 실험 인라인, flaky 테스트 고치기, CI 속도 최적화, 번들 크기 줄이기, 문서 최신화 등이다. "미루기 쉬운" 은 이 카드의 해석이다.

## 언제 쓰나

- 매주 하고 싶지만 아무도 하지 않는 정리 일이 있을 때 쓴다. 이 항목은 이 카드의 해석이다.
- 결과를 확인할 방법이 있는 일부터 고른다. 이 항목은 이 카드의 해석이다. 방법은 카드 `verify-skill-in-each-repo` 를 본다.
- 저장소의 git 호스트를 먼저 확인한다. 클라우드 예약 작업은 GitHub 저장소가 필요하다. 다른 호스트이면 로컬 파일로 도는 데스크톱 예약 작업이나 세션 안의 `/loop` 를 검토한다. 다른 호스트에서 시험하지는 않았다. [문서](https://code.claude.com/docs/en/scheduled-tasks)

## 프롬프트 문장

```text
이 저장소에서 매주 맡길 만한 유지보수 일을 골라 줘.
후보: 죽은 코드, 끝난 실험 코드, flaky 테스트, CI 시간, 번들 크기, 낡은 문서.
후보마다 지금 상태를 숫자 1개로 재고, 결과를 확인할 방법이 있는지 적어 줘.
가장 효과가 큰 1개만 예약 작업으로 제안해 줘. 등록은 내가 고른 뒤에 해 줘.
```

## 근거

- 글은 매주 유지보수 일에 routines 를 많이 쓴다고 적고 위 일 7개를 예로 든다. [5/](https://x.com/bcherny/status/2135821792099041602)
- 글은 완벽한 프롬프트를 오래 만들 필요가 없다고 적는다. "Claude will get what you mean." [5/](https://x.com/bcherny/status/2135821792099041602)
- 공식 문서: 클라우드 예약 작업은 저장소를 clone 하려면 GitHub 접근이 필요하다. [문서](https://code.claude.com/docs/en/routines) 새로 clone 한 사본에서 돌아서 로컬 파일은 읽지 못한다. [문서](https://code.claude.com/docs/en/scheduled-tasks)
- 합의: 관련 카드 `one-measurable-purpose-per-loop` 는 루프마다 목적을 하나만 주라고 한다. 저자의 목록도 일마다 하나씩이다. 뒤 문장은 이 카드의 해석이다.
- 주의: 이 일들이 얼마나 줄었는지 잰 수치는 이 원천에 없다.
