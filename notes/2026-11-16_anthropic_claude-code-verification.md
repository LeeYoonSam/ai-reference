---
title: "How the Claude Code team thinks about verification: 투자할 테스트 3가지와 검증기를 정직하게 두는 법"
doc_id: web-anthropic-claude-code-verification
doc_type: article-reference
source_url: https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/
channel: Anthropic
speakers: [Addy Osmani]
published: 2026-11-16
related_sources:
  - https://claude.dev/blog/solving-code-review-at-anthropic/
  - https://code.claude.com/docs/en/code-review-customize
summarized: 2026-12-11
summarizer: Claude
raw:
  dir: raw/2026-11-16_anthropic_claude-code-verification/
  html_sha256: 043037873281a13e8b67ccddcb8fe6ca1194f82f493d7f5b8a309ce924e6dac3
tags: [verification, review, testing, rules]
valid_as_of: 2026-12-11
---

# How the Claude Code team thinks about verification: 투자할 테스트 3가지와 검증기를 정직하게 두는 법

## 한 줄 요약

글은 검증 루프가 Claude 에게 더 많은 일을 맡기게 하는 기본 단위라고 쓰고, 투자할 테스트 3가지와 Claude Code 팀이 검증 계층을 운영하는 방법 9가지를 적는다.

## TL;DR

- **검증 루프가 병렬 수를 정한다.** 검증 루프가 없으면 사람이 전부 확인해야 해서 Claude 를 1~2개만 돌릴 수 있다.
- **테스트 3가지에 투자한다.** E2E, property, differential 이다. 하나만 고르면 E2E 다.
- **검증은 변경을 실행하는 것이다.** 글은 앱을 끝에서 끝까지 돌리는 것이 테스트보다 중요하다고 쓴다.
- **변경은 자기를 판정하는 검사를 고칠 수 없다.** 규칙은 변경이 고칠 수 없는 브랜치에 둔다.
- **리뷰어를 쌓지 않는다.** 1차 리뷰어를 조율하고, 라운드는 앞 라운드 위에 쌓는다.
- **검사를 실제로 중요했던 버그로 채점한다.** 놓친 것은 규칙으로 만들고, 규칙도 주기적으로 정리한다.

## 핵심 원칙

### 검증 루프의 자리

- 글은 Claude Code 팀 코드의 대부분(약 90%)을 Claude 가 쓰고 리뷰한다고 적는다.
- 글은 검증하기 비쌌던 것(테스트, 벤치마크, 명세, 실제 E2E 실행)을 이제 에이전트에게 싸게 요청할 수 있다고 적는다. 만들어진 테스트는 소프트웨어로 돌아서 토큰을 많이 더 쓰지 않고 자주 돌릴 수 있다.
- 검증 결과로 루프를 닫는다. 예: 에이전트가 로그에서 사용자 데이터를 찾는 테스트에 되풀이해 실패하면 hook 이나 더 분명한 CLAUDE.md 규칙을 만든다.

### 테스트가 피할 실패

- 테스트가 불안정하면 에이전트가 실패한 코드를 고치지 않고 다시 돌리게 길든다.
- 테스트가 느리면 에이전트가 테스트를 덜 돌려 문제 위치를 짚기 어렵다.
- 무거운 테스트는 변경을 커밋하기 전에 돌리는 것이 가장 좋다.

### 투자할 테스트 3가지

| 테스트 | 하는 일 | 글이 든 이유와 쓰임 |
|---|---|---|
| E2E | 장바구니 담기, 결제, 확인 쪽 이동 같은 실제 사용자 흐름을 적는다. | 속이기 어렵다. 기능 전체가 되거나 안 된다. 끝남의 기준이 분명하고 무엇이 깨졌는지 구체적으로 말해 준다. |
| Property | 실패할 수 없다고 생각하는 진술을 쓰고, 라이브러리가 입력 수천 개를 만들어 반증을 시도한다. | 사람이 놓치는 경계 사례를 본다. 원래 코드를 쓴 에이전트와 같은 편향으로 만들지 않은 입력이다. 명세가 실제 동작과 멀어진 재작성에 좋다. |
| Differential | 옛 시스템과 새 시스템에 같은 입력을 넣고 결과가 다른지 본다. | 기능이 그대로여야 하는 대규모 마이그레이션에 좋다. 무작위 입력이나 프로덕션 트래픽 표본을 쓴다. 공백 같은 무관한 차이는 정규화하고, 승인한 변경 목록을 둔다. |

- 글은 단위 테스트가 더 빠르고 덜 불안정하지만, 통과하고도 기능을 깨뜨릴 수 있다고 적는다.
- E2E 에서는 에이전트에게 실행 중인 실제 시스템을 다룰 손과 눈을 준다. skill 로 앱을 띄우고, 조작하고, 살펴보게 한다. 도구는 CDP, 시뮬레이터, API 하네스다.
- 기능 지도(feature map)는 에이전트의 안내서와 채점 기준이 될 수 있다.
- Property 의 예 4가지: round-trip 인코딩, 불변식, 멱등성, 동등성(최적화한 코드가 단순하지만 맞는 코드와 같은 결과를 낸다).
- 글이 든 라이브러리: fast-check(JS/TS), Hypothesis(Python), proptest(Rust).

### Claude Code 팀의 방법 9가지

1. **Verification means running the change.** 웹 변경은 Claude Chrome 확장, 모바일은 iOS 나 Android MCP, 데스크톱은 computer use, 백엔드는 서비스를 로컬에서 돌린다. 시뮬레이터를 띄우거나 앱을 돌리는 방법은 `verify` 라는 skill 로 적어 저장소의 `.claude/skills/` 에 둔다. 글은 Claude 가 변경을 커밋하기 전에 verify skill 을 쓸 줄 안다고 적는다.
2. **Failing tests require human attention.** Claude 가 검사를 돌리고 실패를 고친다. 3라운드 뒤에도 검사가 실패하면 Claude 가 멈추고 사람을 부른다.
3. **Code owners write their own checks.** 코드를 가진 사람이 그 코드의 검사를 쓰고, 검사가 자기가 지적할 것을 지적할 때까지 다듬는다. 검사가 리뷰어를 부를 때는 이유를 말한다.
4. **Reliability checks trigger on the diff.** 39개 항목의 신뢰성 체크리스트가 있다. 항목마다 diff 에서 읽을 수 있는 트리거, 검사, 근거가 된 사고나 PR 이 있다. Claude 는 diff 를 읽고 트리거가 맞는 항목만 확인한다. 보통 3~10개다.
5. **One reviewer, multiple rounds.** 리뷰어를 더 쌓아 리뷰를 개선하지 않는다. 글은 1차 리뷰어 위에 더 비싼 두 번째 리뷰어를 더하는 것이 1차를 조율하는 것보다 자주 나쁜 방법이라고 적는다. 대신 이 코드에서 무엇을 볼지 적은 REVIEW.md 를 둔다. 각 라운드는 처음부터 다시 확인하지 않고 앞 라운드와 지난 실패의 컨텍스트를 가리킨다.
6. **Changes can't modify their own checks.** 변경이 자기를 판정하는 검사를 고칠 수 있으면 그 검사는 깨진 것이다. Code Review 는 REVIEW.md 를 base 나 기본 브랜치에서 읽고 PR 의 변경에서 읽지 않는다. 리뷰는 커밋에 묶는다. 리뷰 중에 push 하면 그 리뷰 결과는 쓸모없다. 싼 검사를 먼저 돌린다. Claude 가 PR 을 열기 전에 테스트, 빌드, 린터를 돌린다.
7. **Start a new gate in observe mode.** 커밋마다 어떻게 검증했는지 도장을 찍는다. "none" 도 찍어서 검증하지 않은 커밋을 조회한다. 세션에 `/code-review` 나 `/verify` 가 없으면 커밋을 막을 수 있는 게이트가 있고 off, observe, enforce 모드가 있다. observe 는 막았을 것을 기록만 한다. enforce 에서 세션 안에 2번 막히면 다음 커밋은 통과시킨다.
8. **Test your checks on what actually matters.** 리뷰어를 정기적으로 리뷰한다. 머지 뒤 revert 된 변경 수, 머지 전에 유지보수자가 거절한 변경 수, 크기를 맞춘 깨끗한 변경 표본을 본다.
9. **Turn misses into rules.** 놓친 사례를 규칙으로 만드는 방법이 2가지다. 그리고 규칙도 정리한다.

### 검사를 채점하는 평가(8번의 자세한 내용)

- Code Review 팀은 지난 사고와 revert 로 평가를 만들었다. 사례마다 저장소를 리뷰 시점 상태로 되돌리고, 버그가 무엇이었는지 1문장 정답을 둔다.
- 그 버그를 맞게 설명한 발견만 점수를 받는다.
- 머지되고 안정적인 변경을 대조군으로 써서 과잉 지적을 막는다.
- 조율용 세트는 고정된 시험 세트와 나눈다.
- 재현율을 원시 발견, 검증 뒤, 최종 리뷰에서 따로 잰다. 시스템이 이미 찾은 버그를 잃는지 보기 위해서다.
- 타당성 말고 중요도도 본다. Code Review 는 Important, Nit, Pre-existing 으로 표시한다.
- Claude Code 팀은 다음 개선이 평가에 과적합이 되는 지점까지 재현율을 올린다.

### 놓친 것을 규칙으로(9번의 자세한 내용)

- 방법 1: 사람의 코드 리뷰 코멘트와 PR revert 에서 패턴을 뽑는다. 패턴은 PR 2개 이상에서 나오고 diff 에서 알아볼 수 있어야 규칙 후보가 된다. 에이전트 3개가 반증을 시도하고, 사람이 PR 에서 리뷰하고 승인한다.
- 방법 2: 알려진 사고와 이어진 PR 에 버그 탐지기 3개를 다시 돌린다. 2개 이상이 찾으면 탐지할 수 있는 버그다. 작은 diff 에서 놓쳤으면 REVIEW.md 규칙으로 만들 만한 빈틈이다.
- 불안정한 테스트도 같다. Claude 는 건너뛰거나, sleep 을 더하거나, 통과할 때까지 재시도할 수 없다. 원인을 찾지 못하면 테스트를 지우고 이유를 적는다.
- 테스트 묶음, 검증 단계, .md 파일은 두면 늘기만 하므로 주기적으로 정리한다.

## 사례·수치

- Claude Code 팀 코드의 약 90% 를 Claude 가 쓰고 리뷰한다.
- 구조화된 파일 생성에 대한 내부 시험에서, 별도 채점기가 기준표로 Claude 의 작업을 확인하면 표준 프롬프트 루프보다 과제 성공이 최대 10점 올랐다. 가장 어려운 문제에서 이득이 가장 컸다.
- 신뢰성 체크리스트는 39개 항목이고, diff 1개에 보통 3~10개가 걸린다. 예: "--resume loads old transcripts".
- 검사가 3라운드 뒤에도 실패하면 사람을 부른다.

## 체크리스트

- 에이전트가 변경을 실제로 실행해 볼 방법(verify skill)이 저장소에 있는가.
- 검사와 리뷰 규칙이 변경이 고칠 수 없는 곳에 있는가.
- 리뷰 결과가 어느 커밋의 것인지 알 수 있는가.
- 새 게이트를 observe 모드로 먼저 돌렸는가.
- 리뷰어를 revert 와 사고로 채점하는가. 대조군이 있는가.
- 놓친 버그가 규칙이 됐는가. 규칙을 정리하는 주기가 있는가.

## 주의·한계

- Aside 를 거치지 않고 Claude 가 직접 내려받았다. `html2md.py` 변환과 링크 수 비교를 하지 않았다. `article.md` 는 글이 제공하는 마크다운 사본이고 `text.txt` 는 태그를 지운 글이다.
- 글의 주소는 `claude.dev` 다. 다른 Anthropic 글의 관련 글 목록이 이 글로 연결한다.
- 글은 Claude Code 팀의 운영 방식을 적은 것이다. 방법마다의 효과 측정값은 "최대 10점" 말고는 이 원천에 없다.
- "최대 10점" 은 글이 링크한 다른 글의 수치다. 이 노트는 그 글을 읽지 않았다.
- 평가 설계의 자세한 내용은 글이 링크한 "solving code review at Anthropic" 글에 있다. 이 노트는 그 글을 읽지 않았다.
- 그림 A 는 이미지다. 이 노트는 그림의 설명 글만 읽었다.

## 출처

- [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
- `raw/2026-11-16_anthropic_claude-code-verification/article.md`
