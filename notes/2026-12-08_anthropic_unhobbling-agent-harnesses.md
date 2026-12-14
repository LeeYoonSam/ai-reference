---
title: "Unhobbling agent harnesses: 지금 모델의 발목을 잡는 하네스 안티패턴"
doc_id: web-anthropic-unhobbling-agent-harnesses
doc_type: article-reference
source_url: https://claude.dev/blog/unhobbling-agent-harnesses/
channel: Anthropic
speakers: [Lance Martin]
published: 2026-12-08
related_sources:
  - https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/
  - https://github.com/anthropics/skills/tree/main/skills/claude-api
summarized: 2026-12-11
summarizer: Claude
raw:
  dir: raw/2026-12-08_anthropic_unhobbling-agent-harnesses/
  html_sha256: 7708150ac09ca20654ef0d0512630a53624ee5ba5c3af430ec1b7418fffe750f
tags: [harness, prompt, half-life, cost, multi-agent]
valid_as_of: 2026-12-11
---

# Unhobbling agent harnesses: 지금 모델의 발목을 잡는 하네스 안티패턴

## 한 줄 요약

글은 옛 모델의 한계를 메우려고 하네스에 더한 구조가 지금 모델에서는 비용만 늘린다고 쓰고, 그런 안티패턴을 3묶음으로 든 뒤 구조를 더하고 빼는 지침 6묶음을 적는다.

## TL;DR

- **구조의 적정량은 모델마다 다르다.** 글은 이것을 하네스 구조의 "goldilocks" 구간이라고 부른다.
- **없어진 빈틈을 메우는 구조가 있다.** 검증 의식, 중간 리뷰 단계, 추론 스캐폴드다.
- **푸는 방법을 정해 주는 구조가 있다.** 고정된 절차, 좁은 도구, 미리 정한 서브에이전트 역할과 의무 위임이다.
- **자원 신호를 숨기거나 왜곡하는 구조가 있다.** 너무 작은 토큰 예산, 보이지 않는 시간 한도, 부스터다.
- **글은 장난감 벤치마크로 비용을 쟀다.** 검증 의식 약 23%, 매 도구 호출 리뷰어 약 89%, 의무 위임 약 55%, 부스터 약 11% 다. 글은 앞의 2가지에 성능이나 정확도 이득이 없었다고 적는다. 뒤의 2가지는 비용만 적는다.
- **감사 명령이 있다.** `/doctor prompt-audit`, `/claude-api prompt-audit`, `/claude-api harness-audit` 다.

## 핵심 원칙

### 구조를 더하는 일과 비키는 일

글은 하네스 엔지니어링이 모델의 한계를 메우거나 관찰한 실패를 고치려고 처방형 지시 같은 구조를 더하는 일이 많다고 적는다. 그리고 Claude 가 더 유능해질수록 도움이 되지 않는 구조를 빼서 "get out of Claude's way" 하는 것이 중요하다고 적는다.

### 묶음 1. Claude 에게 더는 없는 빈틈을 메운다

- **Verification rituals.** 옛 모델은 확인 없이 끝났다고 했다. 하네스는 "double-check your work" 같은 지시를 더했다. 글은 Opus 5 부터 모델이 시키지 않아도 자기 작업을 확인하기 시작했다고 적고, 문서가 이런 지시를 지우라고 권한다고 적는다.
- **Redundant review steps.** 옛 모델은 긴 작업에서 덜 믿을 만했다. 하네스는 중간 행동이나 작업 단계를 리뷰하게 했다. 글은 Claude Opus 4.6 에서 평가자를 중간 빌드 단계에서 최종 앱의 완료 검사 1번으로 옮겼다고 적는다. 지금은 Claude Code 의 `/goal` 과 Claude Managed Agents(beta)의 dynamic workflows 로 최종 완료 검사를 할 수 있다고 적는다.
- **Reasoning scaffolds.** 생각을 소리 내어 쓰게 하거나 `<brainstorm>` 태그에 쓰게 하던 구조다. 글은 Claude 4 모델부터 interleaved thinking 으로 전용 think 도구가 대부분 필요 없어졌다고 적는다. Opus 5.5 에서는 추론을 써 내라는 지시가 요청 거절을 부를 수도 있다고 적는다.

### 묶음 2. Claude 에게 푸는 방법을 정해 준다

- **Fixed process guidance.** 고정된 단계 순서나 규칙이다. 글은 Claude Opus 5 와 Claude Fable 5 같은 모델에서 Claude Code 가 시스템 프롬프트의 80% 이상을 지웠고 코딩 평가에서 잴 수 있는 손실이 없었다고 적는다. 예: 옛 프롬프트는 기본으로 주석을 피하라고 했다. 바꾼 프롬프트는 주변 코드의 "comment density, naming, and idiom" 에 맞추라고 했다.
- **Narrow tools.** 좁은 도구는 덜 유능한 모델을 돕지만, 만든 사람이 할 수 있는 일을 미리 정하므로 천장이 될 수 있다. 글은 FLT(페르마의 마지막 정리) 형식화 작업에서 메시지 도구 대신 공유 SQL 데이터베이스를 줬다고 적는다.
- **Mis-calibrated sub-agents.** 미리 정한 서브에이전트 역할로 컨텍스트를 나누고 위임을 강제하는 구조다. 글은 여러 기업 배포에서 skill 로 컨텍스트를 관리하는 단일 에이전트가 미리 정한 전문 서브에이전트 팀보다 자주 나았다고 적는다.

### 묶음 3. 자원 신호를 숨기거나 왜곡한다

- **Undersized token budgets.** 토큰 사용량은 모델마다 다르다. 한 모델에 맞춘 예산이 다른 모델에는 작을 수 있다. 예산이 작업에 비해 작으면 Claude 가 일이 끝나기 전에 멈출 수 있다.
- **No sense of time.** 타임아웃이 있는데 지난 시간을 보여 주는 시계가 없으면 Claude 가 일한 시간을 잘못 짐작한다. 끝낼 수 없는 일을 시작하거나, 확인할 시간이 남았는데 멈춘다. 글은 Opus 5.5 가 하네스가 보여 주는 경과 시간에 잘 반응한다고 적는다.
- **Boosters.** IMPORTANT, MUST, CRITICAL 같은 강조다. 글은 Claude 가 시스템 프롬프트에 더 잘 반응하게 됐고 effort 파라미터로 일의 양을 조절할 수 있다고 적는다. 부스터는 이제 "a secondary, uncalibrated effort signal" 이다.

### 지침 6묶음

| 묶음 | 지침 |
|---|---|
| Verification | 끝난 작업을 분명한 완료 기준으로 검사한다. 구체적인 검증 실패를 Claude 에게 돌려주고 재시도 횟수를 제한한다. 중복된 검증 지시와 중간 품질 리뷰 단계를 피한다. |
| Effort | effort 로 일의 양을 조절한다. 부스터와 대본식 추론을 피한다. 일이 얕아 보이면 지시를 더하기 전에 effort 를 올려 본다. |
| Process guidance | 목표, 이유, 완료 기준을 준다. 순서나 빠짐없음이 중요하지 않으면 단계를 처방하지 않는다. 낡은 규칙을 지운다. 남기는 규칙에는 언제 적용되는지와 이유를 적는다. |
| Tool design | 인터페이스가 단순한 범용 도구(예: shell, SQL)를 준다. 겹치는 단일 목적 도구를 피한다. 경계를 강제하거나 시험에서 쓸모가 확인된 좁은 도구는 남긴다. |
| Multi-agent | 서브에이전트 위임이 언제 값을 하는지 알려 준다. 의무 위임을 피한다. 각 부분이 필요로 하는 컨텍스트로 일을 나누게 한다. 고정된 서브에이전트 역할(예: 조직도를 본뜬 역할)을 피한다. |
| Resource signals and persistence | 계획의 기준이 될 실제 시간과 토큰 한도를 보여 준다. 빨리 끝낼지, 있는 자원을 쓸지 말한다. 일찍 멈추면 피할 멈춤의 종류를 이름으로 들되 필요한 승인은 남긴다. 작업에 비해 너무 작은 한도를 피하되 강한 한도는 안전장치로 남긴다. |

### 지침을 적용하는 명령

- Claude Code 지시문(CLAUDE.md, skill)을 감사하려면 `claude update` 뒤 세션에서 `/doctor prompt-audit` 을 실행한다.
- Claude Platform 위의 자체 하네스는 에이전트 작업 폴더에서 `/claude-api prompt-audit` 으로 프롬프트, 도구 설명, skill 을 본다.
- 하네스 코드는 `/claude-api harness-audit` 으로 본다.
- 글은 자기 하네스에서 효과를 재려면 감사가 제안한 변경을 적용하기 전과 후에 평가를 돌리고 점수와 비용을 비교하라고 적는다.
- 글은 사람이 지켜보지 않는 실행에서 Claude 에게 작업이나 환경의 문제(없는 파일, 듣지 않는 자격 증명, 오류 없이 실패하는 도구)를 보고하는 도구를 주라고 적는다.

## 사례·수치

글의 수치는 글이 "toy support-desk benchmark" 라고 부르는 벤치마크에서 나왔다.

| 넣은 구조 | 결과 |
|---|---|
| 환불이나 에스컬레이션 뒤에 주문을 다시 조회하라는 검증 의식(Claude Opus 5.5) | 티켓당 비용 약 23% 증가(1.59¢ 에서 1.95¢, 티켓 44개 평균). 성능 이득 없음 |
| 매 도구 호출을 확인하는 리뷰어 모델 | 티켓당 비용 약 89% 증가(1.81¢ 에서 3.42¢). 정확도 향상 없음 |
| 사실 확인을 전문 에이전트에게 반드시 맡기라는 지시 | 티켓당 비용 약 55% 증가(1.63¢ 에서 2.52¢). 비교 대상은 전문 에이전트를 쓸 수 있게만 둔 같은 하네스 |
| 티켓 12개 교대에 6,000 토큰 예산과 카운트다운 | 교대의 마지막 5개 티켓 중 41% 해결(90개 중 37개). 40,000 토큰 예산은 100%(90개 중 90개). 18개 교대 |
| "be extra careful on every ticket" 부스터 | 티켓당 비용 약 11% 증가(1.59¢ 에서 1.77¢). 환불 티켓에 환불 이력 확인이 더해짐 |
| 안티패턴 8개를 하나씩 넣고 맞는 감사를 실행 | 티켓당 비용 약 23% 감소(2.23¢ 에서 1.72¢), 정확도 99.1% 에서 99.9% |

- 6,000 토큰 예산 사례에서 한도를 강제하는 것은 없었다. 카운트다운이 줄자 Claude 가 멈추고 아무도 받지 않는 인계 메모를 썼다.
- FLT 형식화의 나중 실행에서 Prove2Me 를 git 과 SQL 데이터베이스 같은 범용 도구로 바꿨다. Fable 5.2 의 초기 버전이 팀을 조율하는 방법을 골랐다. 앞선 증명의 일부에서 시작해 더 빨리 끝냈고 출력 토큰의 3분의 1을 썼다.
- 그림 5 의 설명: 30시간 실행, 에이전트 1,000개 팀, 쓰기 36,612회, 읽기 311,734회.

## 체크리스트

- 프롬프트에 "다시 확인해" 같은 검증 의식이 있는가.
- IMPORTANT, MUST, CRITICAL 이나 "특히 조심해" 같은 강조가 있는가.
- 추론을 글로 써 내라는 지시가 있는가.
- 서브에이전트 위임을 강제하는가. 역할이 고정돼 있는가.
- 토큰 예산이나 시간 한도가 지금 모델의 사용량에 맞는가. Claude 가 그 한도를 볼 수 있는가.
- 남긴 규칙에 언제 적용되는지와 이유가 적혀 있는가.

## 주의·한계

- Aside 를 거치지 않고 Claude 가 직접 내려받았다. `html2md.py` 변환과 링크 수 비교를 하지 않았다. `article.md` 는 글이 제공하는 마크다운 사본이고 `text.txt` 는 태그를 지운 글이다.
- 글의 주소는 `claude.dev` 다. `claude.com/blog` 목록이 이 주소로 연결한다.
- 수치는 글쓴이가 만든 장난감 벤치마크의 값이다. 벤치마크의 과제와 채점 방법은 이 원천에 자세히 없다.
- 글은 감사 명령의 효과 수치에 대해 스스로 적는다. "We planted these patterns ourselves, so treat this as illustrative."
- 글은 지침이 모든 하네스에 맞지 않을 수 있다고 적는다. "they may not apply to every harness."
- 그림은 이미지와 영상이다. 이 노트는 그림의 설명 글과 `article.md` 의 그림 설명만 읽었다.
- 글이 링크한 문서(프롬프트 안내, effort, 마이그레이션 안내)는 이 노트가 읽지 않았다.

## 출처

- [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/)
- `raw/2026-12-08_anthropic_unhobbling-agent-harnesses/article.md`
