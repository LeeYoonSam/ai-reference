# 카드 목록

Claude 는 이 파일을 가장 먼저 읽는다. 카드마다 1줄이다. 형식은 `DESIGN.md` 9.3절이다.

## 어디서 시작하나

작업 종류마다 먼저 열 카드다. 아래 이름은 카드 id 다. 전체 목록은 그 아래 분류에 있다.

- 일을 맡기는 프롬프트를 쓴다: `delegate-goal-not-task`, `deeper-not-bigger`, `open-raw-data-and-computer`, `show-real-limits-avoid-undersized-budgets`
- 결과를 검증한다: `grade-outside-session`, `review-verification-artifacts`, `check-what-ran-not-what-was-described`, `verify-skill-in-each-repo`
- 코드 리뷰를 자동화한다: `self-review-before-pr-then-ci-review`, `risk-tier-decides-human-review`, `automerge-starts-as-dry-run`, `grade-reviewer-against-real-outcomes`, `tune-one-reviewer-before-stacking`
- 에이전트가 같은 실수를 반복한다: `correction-to-deterministic-check`, `codebase-is-the-largest-input`, `feedback-to-rules`
- 문서 묶음을 정리본이나 위키로 만든다: `extract-then-verify-then-organize`, `provenance-on-every-fact`, `keep-conflicts-and-superseded-values`
- 규칙, skill, CLAUDE.md, 하네스를 고친다: `skill-half-life-try-plain-prompt`, `harness-guard-is-per-model`, `drop-patches-for-gaps-model-no-longer-has`, `fewer-format-rules`, `comments-are-not-enforceable`
- 답변과 보고의 형식을 정한다: `lead-with-outcome`, `agent-report-outcome-first`, `readability-over-brevity`, `check-model-default-before-format-rules`
- 큰 작업을 워크플로우로 맡길지 정한다: `workflow-only-when-one-context-breaks`, `name-workflow-shape-and-stop-condition`, `workflow-small-slice-and-budget-first`
- 여러 에이전트나 자동화를 만든다: `fix-inner-loop-before-automating`, `adversarial-review-with-judge`, `source-text-is-data-not-instructions`, `check-lives-outside-the-change`
- 새 저장소에서 Claude 가 일할 준비를 한다: `verify-skill-in-each-repo`, `principles-and-threat-model-in-repo`, `wrong-call-means-missing-context`
- 일정이나 이벤트로 계속 도는 에이전트 루프를 설계한다: `one-measurable-purpose-per-loop`, `one-writer-per-loop-output`, `loop-pauses-on-a-number`, `close-the-loop-with-usage-signal`, `check-lives-outside-the-change`

## 맡기는 방식

- [맡기기 전에 깊이 프롬프트의 4가지 질문을 먼저 묻는다](cards/delegation/deeper-not-bigger.md): 작업을 맡기기 직전에 Claude 가 4가지 질문에 답하고 프롬프트 전체를 더 깊게 다시 쓴다. · prompt · delegation, depth, prompt · review_by 2027-10-29
- [작업을 하나씩 집어 주지 말고 목표로 맡긴다](cards/delegation/delegate-goal-not-task.md): 사용자는 개별 작업 대신 결과를 목표로 준다. Claude 가 우선순위를 스스로 판단한다. 목표가 모델의 한계에 닿으면, 사용자는 다음 세대 모델에서 다시 시도한다. · principle · delegation, altitude, goal · review_by 2027-10-29
- [과제를 명사가 아니라 동사로 다시 정의하고 다른 분야의 방법을 끌어온다](cards/delegation/nouns-to-verbs.md): 사용자는 결과물 이름 대신 결과물이 하는 일로 과제를 다시 정의한다. 그다음 사용자는 그 일을 잘하는 분야의 실제 방법을 적용하게 한다. · pattern · delegation, range · review_by 2027-10-29
- [역할을 씌우면 말투만 바뀐다. 전문가의 방법과 도구를 쓰게 한다](cards/delegation/role-sentence-roleplay-trap.md): 사용자는 역할 문장 대신 Claude 에게 최고 전문가의 방법과 도구를 먼저 말하게 한다. 그다음 Claude 가 그 방법과 도구를 실제로 쓴다. · anti-pattern · delegation, role-prompt, depth · review_by 2027-01-29
- [목표는 일부러 터무니없이 높게 잡고 해 볼 만하다고 말해 준다](cards/delegation/set-absurd-goal.md): 사용자는 필요한 값보다 훨씬 높은 목표를 준다. 예: 10초를 5초로 줄여야 하면 0.2초를 요구한다. 그리고 그 목표가 해 볼 만하다고 말한다. · pattern · delegation, depth, goal · review_by 2027-01-29
- [워크플로우는 한 컨텍스트가 무너질 작업에만 쓴다. 보통 작업에는 쓰지 않는다](cards/delegation/workflow-only-when-one-context-breaks.md): 항목이 많다, 만든 쪽이 검증한다, 턴이 길어 제약을 잊는다 중 하나가 예상될 때만 워크플로우를 쓴다. 아니면 세션 1개로 한다. · principle · delegation, workflow, multi-agent, cost · review_by 2027-12-11
- [워크플로우를 맡길 때 모양과 멈춤 조건을 프롬프트에 적는다](cards/delegation/name-workflow-shape-and-stop-condition.md): 프롬프트에 나눌 단위, 검증하는 쪽, 멈춤 조건, 쓰기 격리를 적는다. 모양은 패턴 6개에서 고른다. 스크립트는 Claude 가 쓴다. · pattern · delegation, workflow, multi-agent, verification · review_by 2027-03-11
- [큰 워크플로우는 작은 조각으로 먼저 돌리고 크기와 예산을 프롬프트에 적는다](cards/delegation/workflow-small-slice-and-budget-first.md): 폴더 1개나 좁은 질문으로 먼저 돌려 토큰 사용량을 본다. 에이전트 수, 토큰 예산, 작은 모델을 쓸 단계를 적는다. · pattern · delegation, workflow, cost, scope · review_by 2027-03-11
- [최적화는 목표 숫자를 주고 닿을 때까지 재고 고치게 한다](cards/delegation/numeric-target-keep-iterating.md): 방법 대신 숫자와 멈출 때를 준다. 재는 명령이 없으면 그것부터 만들게 한다. · prompt · delegation, optimization, goal, verification · review_by 2027-03-24

## 검증과 리뷰

- [적대적 리뷰 여러 개를 돌리고 판사 Claude 가 타당한 비판만 거른다](cards/verification/adversarial-review-with-judge.md): 리뷰 스레드 여러 개가 결과물이 틀렸다는 것을 증명한다. 판사 Claude 가 타당한 비판만 걸러 만든 Claude 에게 넘긴다. · pattern · verification, review, adversarial-review · review_by 2027-10-29
- [팩트 체크는 1차 자료를 찾고 그 자료의 신뢰성까지 확인하게 한다](cards/verification/fact-check-primary-sources.md): 사용자는 스레드 1개에 모든 수치의 1차 자료를 찾게 한다. 그 스레드가 자료의 신뢰성도 판정한다. · prompt · verification, fact-check, prompt · review_by 2027-10-29
- [만든 세션이 아니라 바깥에서 채점한다](cards/verification/grade-outside-session.md): 사용자는 작업한 세션에게 채점을 맡기지 않는다. 검증은 외부 지표나 다른 세션으로 한다. 펠릭스의 블로그는 이 한계가 모델 지능과 함께 풀릴 수 있다고 본다. · principle · verification, review · review_by 2027-10-29
- [넘기기 불안하면 내 피드백과 Claude 의 피드백을 나란히 비교한다](cards/verification/side-by-side-with-claude.md): 사용자는 2개 메시지로 Claude 의 독립 피드백을 먼저 받는다. 그다음 사용자는 자기 피드백과 비교해 차이를 규칙으로 만든다. · pattern · verification, review, delegation · review_by 2027-10-29
- [리뷰에서 코드 대신 검증 아티팩트를 본다. 에이전트가 직접 실행한 증거를 받는다](cards/verification/review-verification-artifacts.md): 에이전트가 결과물을 직접 실행하고 영상, 스크린샷, 다이어그램 같은 증거를 함께 낸다. 사용자는 diff 대신 증거가 기대와 맞는지 본다. · pattern · verification, review, runtime-verification · review_by 2027-12-04
- [작성한 모델과 다른 모델에게 리뷰를 맡긴다](cards/verification/cross-model-review.md): 같은 모델은 새 세션에서도 같은 것을 놓친다는 실무자의 경험이다. 사용자는 다른 회사의 모델에게 diff 와 테스트만 주고 리뷰를 맡긴다. · pattern · verification, review, cross-model · review_by 2027-03-04
- [PR 전 셀프 리뷰가 기본적인 것을 잡고, PR 후 리뷰는 무거운 분석만 한다](cards/verification/self-review-before-pr-then-ci-review.md): git pre-push 훅이 셀프 리뷰를 실행하고 문제가 있으면 push 를 막는다. PR 후에는 CI 에이전트가 코멘트를 단다. · pattern · verification, review, git-hook, ci · review_by 2027-12-04
- [리스크 등급으로 사람이 볼 변경을 고른다. 사람은 판단을 보고 AI 는 패턴을 본다](cards/verification/risk-tier-decides-human-review.md): AI 가 변경마다 low, medium, high, critical 등급을 매긴다. 등급이 사람 리뷰의 양을 정한다. 처음에는 전부 medium 으로 둔다. · pattern · verification, review, risk, human-in-the-loop · review_by 2027-12-04
- [자동 승인은 드라이런으로 시작한다. 표시만 하고 데이터가 쌓인 뒤에 켠다](cards/verification/automerge-starts-as-dry-run.md): 처음에는 "자동 승인할 수 있었다" 는 표시만 단다. 팀 동의, 저위험 변경, 보수적 임계치, 1~2주 드라이런이 먼저다. · pattern · verification, automation, rollout, safety · review_by 2027-12-04
- [에이전트의 보고가 아니라 실행 기록을 확인한다](cards/verification/check-what-ran-not-what-was-described.md): 조율한 에이전트의 요약을 도구 호출과 로그 같은 기록과 맞춰 본다. 다르면 기록이 맞다. 모든 묶음이 읽혔는지를 가장 먼저 본다. · principle · verification, multi-agent, audit · review_by 2027-12-04
- [리뷰어와 위험 분류기는 리뷰 코멘트가 아니라 실제 사고와 revert 로 채점한다](cards/verification/grade-reviewer-against-real-outcomes.md): 지난 사고, revert, fix-forward 로 평가 세트를 만든다. 문제없이 남은 변경을 대조군으로 넣고, 조율 세트와 시험 세트를 나눈다. · pattern · verification, review, evals, risk · review_by 2027-12-11
- [검사는 판정받는 변경이 고칠 수 없는 곳에 둔다](cards/verification/check-lives-outside-the-change.md): 변경을 통과시키는 규칙은 변경이 손댈 수 없는 곳에서 읽는다. 리뷰 결과는 리뷰한 커밋에 묶는다. · principle · verification, review, rules, safety · review_by 2027-12-11
- [리뷰어를 더 쌓기 전에 1차 리뷰어를 조율하고, 라운드는 앞 라운드 위에 쌓는다](cards/verification/tune-one-reviewer-before-stacking.md): 놓친 사례에서 규칙을 뽑아 리뷰어의 지침 파일에 넣는다. 다음 라운드는 앞 라운드의 결과를 받아서 본다. · pattern · verification, review, rules, cost · review_by 2027-12-11
- [저장소마다 끝까지 실행해 보는 방법을 verify skill 로 적어 둔다](cards/verification/verify-skill-in-each-repo.md): 실행 위치, 빌드, 깨뜨려 볼 방법, 보고할 것을 `.claude/skills/verify/SKILL.md` 에 짧게 적는다. 절차는 저장소마다 다르므로 공통 skill 로 합치지 않는다. · pattern · verification, runtime-verification, skill · review_by 2027-12-24

## 컨텍스트, skill, 작업 이어 가기

- [작업 정리 문서와 다음 프롬프트로 세션을 이어 간다](cards/context/end-of-day-handoff-doc.md): 하루 작업을 끝낼 때 Claude 에게 논의 내용을 문서로 정리하게 한다. 다음 세션 첫 프롬프트까지 쓰게 하고 다음 날 그것으로 재개한다. · pattern · context, delegation · review_by 2027-01-29
- [내가 준 피드백을 모아 규칙 목록으로 바꾸고 리뷰 입력으로 쓴다](cards/context/feedback-to-rules.md): Claude 가 사용자의 피드백을 모은다. 그다음 Claude 가 피드백을 규칙과 숨은 원칙 목록으로 줄인다. 사용자는 그 목록을 이후 리뷰의 입력 자료로 쓴다. · pattern · context, feedback, review · review_by 2027-10-29
- [골라 준 요약 대신 원본 데이터와 컴퓨터를 열어 준다](cards/context/open-raw-data-and-computer.md): 사용자는 요약 대신 원본 데이터, 직접 쓸 컴퓨터, 데이터를 가져오는 도구를 준다. 사용자는 각 도구가 가져오는 데이터를 설명한다. · principle · context, raw-data, tools · review_by 2027-10-29
- [스킬은 금방 낡는다. 스킬 없는 기본 프롬프트와 비교한다](cards/context/skill-half-life-try-plain-prompt.md): 사용자는 스킬을 쓴 결과와 기본 프롬프트 결과를 함께 만든다. Claude 는 두 결과의 차이 목록만 만든다. 어느 쪽이 나은지는 사용자가 판단한다. · principle · context, skills, model-upgrade · review_by 2027-01-29
- [기능 지도를 만들어 에이전트와 같은 이름으로 말한다](cards/context/feature-map-shared-vocabulary.md): 앱의 기능을 사용자 관점에서 나열한 문서를 만든다. 사용자와 에이전트가 같은 이름을 써서 에이전트가 대상을 추측하지 않는다. · pattern · context, vocabulary, runtime-verification · review_by 2027-12-04
- [하네스의 가드마다 어느 모델의 어떤 실패 때문에 넣었는지 묻고, 제거는 하나씩 잰다](cards/context/harness-guard-is-per-model.md): 에이전트를 감싼 코드와 규칙은 모델마다 다른 산물이다. 구성 요소마다 출처를 묻고, 제거는 가설로 하나씩 평가로 잰다. 테스트와 권한 게이트는 남긴다. · principle · context, harness, half-life, verification · review_by 2027-12-04
- [옛 모델의 빈틈을 메우던 문장을 프롬프트에서 뺀다. 재확인 의식, 부스터, 추론 지시, 의무 위임이다](cards/context/drop-patches-for-gaps-model-no-longer-has.md): "다시 확인해", IMPORTANT, 추론을 써 내라는 지시, 반드시 위임하라는 지시를 뺀다. 목표, 이유, 완료 기준을 적고 끝난 결과를 검사한다. · anti-pattern · context, prompt, harness, half-life, cost · review_by 2027-03-11
- [실제 시간과 토큰 한도를 보여 주고 빨리 끝낼지 다 쓸지 말한다. 너무 작은 예산은 일을 일찍 멈추게 할 수 있다](cards/context/show-real-limits-avoid-undersized-budgets.md): 한도의 실제 값과 우선순위를 프롬프트에 적는다. 강제되는 한도는 안전장치로 남긴다. · pattern · context, prompt, harness, cost, budget · review_by 2027-03-11
- [제품 원칙, 디자인 원칙, 위협 모델을 저장소에 문서로 둔다](cards/context/principles-and-threat-model-in-repo.md): Claude 가 짐작하던 판단 기준을 문서로 준다. 위협 모델이 없으면 Claude 가 최악을 가정해 과하게 막을 수 있다. · pattern · context, principles, security, docs · review_by 2027-12-24
- [틀린 판단을 보면 어떤 컨텍스트가 있었어야 했는지 묻고 그 도구를 준다](cards/context/wrong-call-means-missing-context.md): 프롬프트를 길게 고치기 전에 무엇을 알았다면 더 잘했을지 묻는다. 답이 데이터나 문서이면 그것을 연결한다. · principle · context, tools, mcp, feedback · review_by 2027-12-24

## HR 업무 자동화 사례

- [조직 목표와 개인 이력을 함께 주고 목표 후보를 제안받는다](cards/hr-automation/context-based-goal-suggestion.md): 조직 OKR, 리더 미션, 지난 반기 미션, 직무를 함께 주고 목표 후보와 지표를 제안받는다. 사람은 '왜 이 목표인가' 대화에 시간을 쓴다. 원티드 사례에서 리더 점검 기간이 약 7일에서 1.5일로 줄었다. · case · hr-automation, context, performance · review_by 2027-10-29
- [설문 폼을 공감하고 이어 묻는 대화로 바꾼다](cards/hr-automation/conversational-survey.md): 폼 설문 대신 AI 가 질문하고 공감하며 이어 묻는다. 대화가 끝나면 리포트로 요약한다. 원티드 온보딩 피드백 챗봇 사례에서 답이 길고 솔직해졌다. · case · hr-automation, survey · review_by 2027-10-29
- [AI 가 전 건을 판정하고 사람은 확인 필요 건만 본다](cards/hr-automation/exception-based-review.md): AI 가 증빙을 전 건 대조해 자동 확정과 확인 필요로 나누고 사유와 재확인 메시지 초안을 붙인다. 사람은 확인 필요 건만 본다. 원티드 성장지원비 사례에서 수동 검토가 8건으로 줄었다. · case · hr-automation, verification, review · review_by 2027-10-29
- [원천 파일을 올리면 계산과 브리핑을 한 번에 받는다](cards/hr-automation/upload-then-briefing.md): 도구가 원천 파일로 지표를 계산하고 AI 가 전월 대비 변화를 브리핑한다. 사람의 관심은 수식 검증에서 조직 관리 해석으로 옮겨 간다. 원티드 근태 대시보드 사례에서 2~3시간이 1~2분으로 줄었다. · case · hr-automation, reporting · review_by 2027-10-29

## 답변 포맷

- [결론을 첫 문장에 쓴다](cards/format/lead-with-outcome.md): Claude 는 첫 문장에 "무엇이 일어났나" 또는 "무엇을 찾았나" 의 답을 쓴다. 근거와 과정은 그 뒤에 쓴다. Anthropic 문서, NN/g, GOV.UK, BLUF 가 같은 규칙을 둔다. · principle · format, structure, readability · review_by 2027-10-30
- [가독성이 간결함보다 앞선다. 짧게 쓰는 방법은 내용 선택이다](cards/format/readability-over-brevity.md): Claude 는 짧게 쓸 때 내용을 고른다. 문장을 조각, 화살표, 약어로 압축하지 않는다. 최종 보고는 작업을 보지 않은 독자를 위해 완전한 문장으로 다시 쓴다. · principle · format, readability, length · review_by 2027-10-30
- [목록은 내용이 다면적일 때만 쓴다. 관계와 논증은 산문으로 쓴다](cards/format/lists-only-when-multifaceted.md): 병렬 항목과 절차는 목록으로 쓴다. 비교와 이유는 산문으로 쓴다. 목록은 2개 이상 7개 이하 항목이다. 감정적 대화와 거절에서는 포맷을 쓰지 않는다. · principle · format, lists, markdown · review_by 2027-10-30
- [마크다운은 렌더링되는 채널에서만 쓴다](cards/format/markdown-only-when-rendered.md): 채팅 UI 는 마크다운을 쓴다. 터미널, 음성, SNS 답글, API 본문은 평문으로 쓴다. 사용자는 프롬프트에 채널을 밝힌다. · principle · format, markdown, channel · review_by 2027-10-30
- [포맷 지시는 금지형이 아니라 원하는 형태로 쓴다](cards/format/positive-format-instructions.md): 사용자는 "마크다운 금지" 대신 "산문 단락으로" 처럼 원하는 모습을 쓴다. 예시 1개에 요청, 올바른 응답, 이유 1문장을 넣는다. · pattern · format, prompt, instruction · review_by 2027-10-30
- [포맷 규칙을 더하기 전에 모델의 기본값을 먼저 확인한다](cards/format/check-model-default-before-format-rules.md): 장황함과 포맷 기본값은 모델 세대마다 반대로 움직인다. 사용자는 규칙 없는 출력을 먼저 보고 기본값에서 벗어나게 하는 규칙만 쓴다. 모델을 바꾸면 포맷 규칙을 다시 검사한다. · pattern · format, model-upgrade, verbosity · review_by 2027-01-30
- [포맷 규칙은 적을수록 지켜진다. 기본값에서 벗어나게 하는 규칙만 남긴다](cards/format/fewer-format-rules.md): 제약이 5개로 늘면 동시 준수율은 50~62% 로 떨어진다. 사용자는 모델이 이미 하는 것을 규칙으로 쓰지 않는다. 금지 대신 기준을 준다. · principle · format, instruction, context · review_by 2027-10-30
- [에이전트 작업 보고는 결과 1~2문장으로 시작하고 요약을 반복하지 않는다](cards/format/agent-report-outcome-first.md): 도구 작업 뒤 "완료" 만 쓰는 것은 답이 아니다. 첫 문장에 결과를 쓴다. 메타 서술과 끝 요약을 뺀다. 오류와 테스트 실패는 전체를 쓴다. · pattern · format, agent, report · review_by 2027-10-30

## 에이전트 환경

- [에이전트를 교정할 때 규칙 문서에 줄을 더하지 말고 결정적 체크로 바꾼다](cards/environment/correction-to-deterministic-check.md): 교정을 코드로 강제할 수 있는지 먼저 묻는다. 설계, 린트·타입·테스트 순서로 고르고, 산문 규칙은 판단이 필요한 것에만 쓴다. · principle · environment, rules, lint, verification · review_by 2027-12-04
- [코드베이스가 에이전트의 가장 큰 입력이다. 나쁜 예시를 먼저 지운다](cards/environment/codebase-is-the-largest-input.md): 워크어라운드와 안티패턴은 다음 에이전트가 확립된 패턴으로 보고 복제한다. 사용자는 본보기로 삼을 구현을 정하고 나머지를 정리한다. · principle · environment, context, codebase · review_by 2027-12-04
- [잘 쓰기 어려운 것은 금지하고 허용 구역을 좁힌다](cards/environment/ban-what-needs-nuance.md): 에이전트가 자주 잘못 쓰는 기능은 리뷰에서 잡지 않고 린트로 금지한다. 허용 구역은 폴더 경계로 드러낸다. · pattern · environment, lint, architecture · review_by 2027-12-04
- [체크의 에러 메시지에 근본 원인을 고치는 방법을 적는다](cards/environment/error-message-points-to-root-cause.md): 에이전트는 에러 메시지를 읽고 다음 행동을 정한다. 메시지에 금지 이유와 대신 쓸 것을 적는다. · pattern · environment, lint, error-message · review_by 2027-12-04
- [주석과 문서로 다음 에이전트에게 지시하지 않는다. 강제할 수 없기 때문이다](cards/environment/comments-are-not-enforceable.md): 에이전트는 주석을 옳은 일을 하지 않은 정당화에 쓴다. 지시형 주석은 체크로 옮기고, 코드로 표현할 수 없는 이유만 남긴다. · anti-pattern · environment, comments, rules · review_by 2027-03-04
- [자동화하기 전에 내부 루프를 고친다. 슬롭을 자동화하면 슬롭이 늘어난다](cards/environment/fix-inner-loop-before-automating.md): 에이전트 1개의 결과물을 아직 손으로 고치고 있으면 자동화하지 않는다. 순서는 저장소 개선, 검증 수단, 자동화다. · principle · environment, automation, verification · review_by 2027-12-04

## 에이전트 루프

- [루프마다 스스로 확인하는 멈춤 숫자를 두고, 손으로 끄는 방법을 따로 둔다](cards/loops/loop-pauses-on-a-number.md): 열린 PR 수나 머지 충돌 수가 한도에 닿으면 루프가 새 일을 시작하지 않는다. 한도는 루프마다 정하고, 사람이 끄는 스위치를 따로 둔다. · pattern · loops, automation, backpressure, safety · review_by 2027-12-16
- [루프의 출력마다 쓰는 루프를 하나만 둔다. 루프 사이의 흐름이 거꾸로 돌지 않게 한다](cards/loops/one-writer-per-loop-output.md): 두 루프가 같은 출력을 쓰면 서로 되돌리며 진동한다. 다른 루프는 읽기만 하고, 소유권을 나눌 수 없으면 충돌 수로 멈춘다. · principle · loops, multi-agent, ownership, automation · review_by 2027-12-16
- [루프마다 잴 수 있는 목적을 하나만 준다. 일을 덧붙인 큰 루프를 만들지 않는다](cards/loops/one-measurable-purpose-per-loop.md): 문서와 성능처럼 변경마다 보면 시야가 좁아지는 일은 전체를 목표로 하는 별도 루프로 뺀다. · principle · loops, automation, goal, scope · review_by 2027-12-16
- [루프가 내보낸 결과의 사용 신호를 루프로 돌려보낸다. 만들기만 하는 루프는 열린 루프다](cards/loops/close-the-loop-with-usage-signal.md): 사용량, 버그, 로그처럼 믿는 신호로 시작한다. 완료 기준은 "머지됨" 이 아니라 신호가 기대대로 움직였는지다. · principle · loops, feedback, production, automation · review_by 2027-12-16
- [미루는 유지보수 일을 목록으로 만들어 주 단위 예약 작업에 맡긴다](cards/loops/weekly-maintenance-list.md): 죽은 코드, flaky 테스트, CI 속도, 번들 크기, 낡은 문서처럼 매주 할 일을 고른다. 클라우드 예약 작업은 GitHub 저장소가 필요하다. · case · loops, automation, maintenance, schedule · review_by 2027-03-24

## 지식 베이스 만들기

- [모든 사실 줄에 출처와 기준일을 붙인다](cards/knowledge/provenance-on-every-fact.md): 사실 1개를 1줄로 쓰고 줄 끝에 [source | as-of] 를 붙인다. 답할 때는 그 표시를 그대로 인용한다. · principle · knowledge, provenance, citation · review_by 2027-12-04
- [충돌은 충돌로 남기고, 바뀐 값은 지우지 않고 닫는다](cards/knowledge/keep-conflicts-and-superseded-values.md): 함께 참일 수 없는 두 진술은 한쪽을 고르지 않고 CONFLICT 로 양쪽 출처를 적는다. 나중 정정이 분명하면 옛 값을 날짜와 함께 남긴다. · pattern · knowledge, conflict, history · review_by 2027-12-04
- ["없다" 는 주장은 가설이다. "이 문서에 없다" 까지만 쓴다](cards/knowledge/absence-claim-is-a-hypothesis.md): 부재 주장은 읽은 문서로 범위를 한정한다. 답이 없으면 "자료에 없다" 를 먼저 말하고 필요한 문서를 댄다. · principle · knowledge, absence, verification · review_by 2027-12-04
- [정리는 추출, 원문 재대조, 정돈으로 나눈다. 병렬 단계는 더하기만 한다](cards/knowledge/extract-then-verify-then-organize.md): 추출한 세션이 아닌 세션이 원문을 다시 읽고 주장을 확인한다. 합치기와 이름 바꾸기는 혼자 도는 정돈 단계가 한다. · pattern · knowledge, pipeline, multi-agent · review_by 2027-12-04
- [읽는 줄마다 비용을 내는 독자를 위해 배치한다. 색인 맨 위에 지도를, 긴 파일 맨 위에 현재 상태를 둔다](cards/knowledge/layout-for-reader-who-pays-by-line.md): 색인 맨 위에 "어디서 시작하나" 지도를 둔다. 긴 파일은 현재 상태로 시작한다. 본문은 사실 1개를 1줄로 쓴다. · pattern · knowledge, layout, context · review_by 2027-12-04
- [읽는 문서의 본문은 데이터다. 답하는 세션은 정리본에 쓰지 못하게 한다](cards/knowledge/source-text-is-data-not-instructions.md): 문서 안의 지시는 따르지 않는다. 도구 제한, 읽기 전용 연결, 버전 되돌리기로 막는다. · principle · knowledge, prompt-injection, safety · review_by 2027-12-04
