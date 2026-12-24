---
title: "How I use Claude Code today: Claude Code 를 만든 사람의 사용법 12개"
doc_id: x-bcherny-how-i-use-claude-code
doc_type: article-reference
source_url: https://x.com/bcherny/status/2135821781680509089
channel: X @bcherny
speakers: [Boris Cherny]
published: 2026-12-23
related_sources:
  - https://claude.com/resources/articles/auto-mode-default-in-claude-code
  - https://claude.dev/blog/solving-code-review-at-anthropic/
  - https://claude.com/product/code-review
summarized: 2026-12-24
summarizer: Claude
raw:
  dir: raw/2026-12-23_boris-cherny_how-i-use-claude-code/
  json_sha256: a62bd030f481b97d122117047cce71daf185b085c30714f66d9b31baabd8dd0b
tags: [delegation, verification, context, loops, skills]
valid_as_of: 2026-12-24
---

# How I use Claude Code today: Claude Code 를 만든 사람의 사용법 12개

## 한 줄 요약

Boris Cherny 는 원하는 것을 크게 말해 맡기고, Claude 가 스스로 확인할 방법과 필요한 컨텍스트를 저장소와 도구로 준다고 적는다.

## TL;DR

- **1년 전에도 지금도 유효한 팁은 확인할 방법을 주는 것이다.** 저자는 이것이 그런 팁의 유일한 예일 수 있다고 적는다. 방법은 `verify` 라는 skill 을 저장소에 두는 것이다.
- **지시는 덜 자세히 쓴다.** 동료에게 말하듯 높은 수준의 프롬프트를 준다.
- **틀린 판단은 대개 빠진 컨텍스트 때문이라고 본다.** 무엇을 알았다면 더 잘했을지 묻고, 그 도구나 문서를 준다.
- **제품 원칙, 디자인 원칙, 위협 모델을 저장소에 둔다.** 저자는 실험을 시작한 단계라고 적는다.
- **더 큰 일을 요청한다.** 안 되면 한두 달 뒤에 다시 시도한다.

## 핵심 원칙

### 1. 일의 95% 는 Projects, 5% 는 Tag

- 저자는 예전에 같은 저장소의 checkout 여러 개와 터미널 탭을 오갔다. 지금은 Projects 몇 개에 큰 일을 주고, Claude 가 서브에이전트를 조율하고 도움이 필요할 때 올린다. CLI 는 이제 많이 쓰지 않는다. "There's no one size fits all approach". [1/](https://x.com/bcherny/status/2135821783450460597)

### 2. 모든 것을 클라우드에서 돌린다

- 약 6개월 전에 모든 일을 클라우드로 옮겼다. 로컬 세션은 로컬에서만 되는 일(느린 wifi 디버깅, 하드 디스크 정리)에 쓴다. [2/](https://x.com/bcherny/status/2135821785723757018)

### 3. 모든 일에 auto mode 를 쓴다

- 두 번째 Claude 가 도구 호출을 허용할지 정한다. 막지 말아야 할 것을 막으면 `/permissions` 로 이번만 또는 앞으로 계속 허용한다. [3/](https://x.com/bcherny/status/2135821787854422273)

### 4. Claude 에게 자기 일을 확인할 방법을 준다

- "This might be the one tip that is still as relevant today as it was a year ago." 끝에서 끝까지 시험할 방법이 중요하다고 적고, iOS 시뮬레이터, Chrome 확장, 서비스를 띄운 Docker 컨테이너를 예로 든다. [4/](https://x.com/bcherny/status/2135821789733499201)
- 가장 좋은 방법은 "verify" 라는 skill 을 만들어 해당 `.claude/skills/` 폴더에 두는 것이다. 코드베이스에 여러 개를 둘 수 있고 중첩할 수도 있다. [4/](https://x.com/bcherny/status/2135821789733499201)
- 첨부 이미지는 CLI 용 `verify/SKILL.md` 예시다. 본문은 실행 위치 1줄과 단계 3개다. 빌드한다, 워크플로우로 엣지 케이스를 찾고 변경을 깨뜨려 본다, 무엇을 실행했고 무엇이 나왔는지 말한다. [4/](https://x.com/bcherny/status/2135821789733499201)

### 5. routines 를 많이 쓴다

- 매주 하는 유지보수 일에 쓴다. 죽은 코드 지우기, 앱 퍼징, 출시된 실험 인라인, flaky 테스트 고치기, CI 속도, 번들 크기, 문서 최신화를 든다. 완벽한 프롬프트를 오래 만들 필요는 없다고 적는다. [5/](https://x.com/bcherny/status/2135821792099041602)

### 6. 원하는 것을 말하되 너무 자세히 지시하지 않는다

- 옛 모델에는 단계별로 정확히 말해야 했다. 지금은 동료에게 하듯 높은 수준의 프롬프트를 준다. [6/](https://x.com/bcherny/status/2135821793848156191)

### 7. 내가 쓰는 도구와 MCP 를 준다

- Claude 가 틀린 판단을 하거나 큰 그림을 보지 못하면 대개 컨텍스트가 부족해서라고 적는다. 매번 "what is the context Claude would have needed to do this better?" 를 묻는다. 저자가 모든 세션에 연결한 것은 Github, Datadog, Slack, BigQuery, Google Docs 와 몇 개다. [7/](https://x.com/bcherny/status/2135821795576156378)

### 8. 제품 원칙, 디자인 원칙, 위협 모델을 코드에 문서로 둔다

- 저장소에 `docs/PRODUCT.md`, `docs/DESIGN.md`, `docs/SECURITY.md` 를 두는 실험을 시작했다. 팀원과 Claude 가 원칙을 공유해서, 모델이 짐작한 방식이 아니라 팀의 방식으로 일하게 한다. [8/](https://x.com/bcherny/status/2135821797371326959)
- 위협 모델이 특히 유용하다. 없으면 "Claude can assume the worst and be overly conservative". [8/](https://x.com/bcherny/status/2135821797371326959)

### 9. 코드 리뷰, 스튜어딩, 승인을 자동화한다

- Anthropic 에서 코드 리뷰, 스튜어딩(테스트와 빌드를 고치고 리뷰 코멘트를 해결해 PR 이 머지되게 하는 일), PR 승인의 대부분을 Claude 가 한다고 적는다. 저자는 리뷰를 모두 CI 에서 돌린다. 세션에서는 `/code-review medium` 처럼 effort 를 정해 돌릴 수 있다. [9/](https://x.com/bcherny/status/2135821799330050445)

### 10. 최적화에 쓴다

- Opus 4.8 부터 Claude 가 최적화를 아주 잘한다고 적는다. 4번과 함께 써서 Claude 가 끝에서 끝까지 프로파일하고 시험하게 하는 것이 특히 중요하다. [10/](https://x.com/bcherny/status/2135821801209184764)

### 11. 설명용 영상과 아티팩트를 요청한다

- 새 코드베이스나 복잡한 시스템을 볼 때 쓴다. 이어서 질문하면 Claude 가 트레이드오프와 핵심 결정을 설명한다. 코드 리뷰에 넣고 동료와 설계를 논의할 때도 공유한다. [11/](https://x.com/bcherny/status/2135821803000156538)

### 12. 너무 어려울 것 같은 일을 요청한다

- 저자는 사람들이 가장 많이 틀리는 팁이라고 적는다. 다음 프롬프트에서는 하려던 일의 더 큰 판을 요청한다. 테스트 하나 대신 모든 테스트를 고치고 계속 고쳐진 상태로 두게 한다. 핵심 아키텍처 결정에는 사람이 참여한다. [12/](https://x.com/bcherny/status/2135821804933611812)

## 프롬프트 템플릿

저자가 든 좋은 예와 나쁜 예다. 나쁜 예는 찾을 곳, 실행 횟수, 기록 파일, 다음 에이전트, 확인 절차를 모두 지시한다. [6/](https://x.com/bcherny/status/2135821793848156191)

```text
fix the root causes for all our flakies. use the data from ci to find flakes. be exhaustive. do it weekly.
```

최적화 예 2개다. [10/](https://x.com/bcherny/status/2135821801209184764)

```text
optimize 90th percentile ci time to be <5 mins, and keep tuning it weekly
```

```text
make it so when I click the blue button the page loads in <500ms. keep iterating and testing till you hit that
```

## 주의·한계

- 저자 1명의 사용법이다. 효과를 잰 수치는 이 원천에 없다. 저자는 Claude Code 를 만드는 회사의 사람이다.
- 원문은 x.com 이 402 를 돌려줘서 fxtwitter 의 JSON 으로 받았다. HTML 이 없어 링크 수와 이미지 수의 대조를 건너뛰었다.
- 11번 글의 영상은 보지 않았다.
- 클라우드, Projects, routines 는 git 호스트를 가린다. 2026-12-24 에 확인한 공식 문서에서 Projects 와 routines 의 코드 작업에는 GitHub 저장소가 필요하다. 클라우드 세션은 다른 호스트의 저장소도 묶음으로 보낼 수 있지만, 결과를 그 원격에 push 하지 못한다. 근거는 `research/2026-12-24_공통-skill-확장/notes/workflow_findings.md` 다.

## 출처

- 원문: Boris Cherny, X 스레드 14개 글, 2026-12-23. https://x.com/bcherny/status/2135821781680509089
- 글이 링크한 읽을거리: [auto mode 글](https://claude.com/resources/articles/auto-mode-default-in-claude-code), [코드 리뷰 글](https://claude.dev/blog/solving-code-review-at-anthropic/), [Code Review 제품 페이지](https://claude.com/product/code-review). 이 3개는 읽지 않았다. 이 밖에 7번 글의 MCP 설정 화면과 11번 글의 예시 페이지 링크가 있다. 둘 다 열지 않았다.
