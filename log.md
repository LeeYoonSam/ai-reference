# 작업 기록

2026-10-29 ingested | yt-gV0CtvIX5zk | 2026-10-26_agentos_delegate-to-claude | 카드 12장
2026-10-29 ingested | yt-IrK71LslbFQ | 2026-10-28_wanted_hr-ai-agent-ep03 | 카드 5장
2026-10-30 researched | research/2026-10-30_답변-포맷 | 카드 8장 | 후보 2장 보류 (근거 약함: 검증 가능 수치, 통제 언어 범위)
2026-12-04 ingested | yt-Be5b6D1IoLI | 2026-09-26_svdev_ai-code-review | 카드 4장 | Aside 문서 1개가 영상 2개를 다룸. HTML 없음, md 와 자막만 가져옴
2026-12-04 ingested | yt-O_zcc6Xl12g | 2026-11-14_ai-engineer_all-code-is-slop | 카드 8장 | 위와 같은 Aside 문서
2026-12-04 ingested | web-github.com-knowledge-wiki | 2026-11-06_anthropic_knowledge-wiki | 카드 7장 | Aside 없이 Claude 가 GitHub 에서 직접 가져옴
2026-12-04 verified | yt-Be5b6D1IoLI, yt-O_zcc6Xl12g | 별도 세션이 카드 12장의 근거 57줄을 자막과 대조 | 과장 3건과 출처 표시 누락 11건을 고침
2026-12-04 researched | research/2026-12-04_프로젝트-방향 | 카드 0장 | 방향 결정: 공개 범용화 대신 개인 실험대. DESIGN.md 19절
2026-12-04 experiment | ref-everywhere | ~/.claude/skills/ref 링크로 모든 프로젝트에서 부를 수 있으면 다른 저장소 작업에서도 /ref 를 쓴다 | 2027-01-04 | 마지막 칸이 "밖" 인 recommend 줄 수 | rm ~/.claude/skills/ref
2026-12-04 experiment | ref-auto-usage-log | /ref 가 사용한 카드를 스스로 기록하면 한 번도 추천되지 않는 카드를 찾을 수 있다 | 2027-01-04 | recommend 줄 수와 한 번도 나오지 않은 카드 수 | SKILL.md 추천 모드 14단계 삭제
2026-12-04 experiment | ref-in-session-compare | 비교를 한 세션 안에서 끝내면 compare 기록이 쌓인다 | 2027-01-04 | compare 줄 주 2건 이상 | SKILL.md 의 "세션 안 비교" 절 삭제
2026-12-04 experiment | ref-manual-only | /ref 를 이름으로 부를 때만 동작하게 해도 쓰는 횟수가 줄지 않는다 | 2027-01-04 | recommend 줄 수 | SKILL.md frontmatter 의 disable-model-invocation 줄 삭제
2026-12-04 recommend | grade-outside-session, adversarial-review-with-judge, fact-check-primary-sources, extract-then-verify-then-organize, absence-claim-is-a-hypothesis | 안
2026-12-04 verified | research/2026-12-04_프로젝트-방향, DESIGN.md 19절 | 별도 세션 4개가 방향 문서를 검수하고 판정 세션 1개가 걸렀다 | 지적 142건을 35개로 합침. 타당 15, 부분 타당 14, 기각 6. 소유자 결정 6건은 DESIGN.md 19.7절
2026-12-04 experiment-note | ref-everywhere | 유지 기준: 마지막 칸이 "밖" 인 recommend 줄 4건 이상(주 1건). 근거 없는 시작값
2026-12-04 experiment-note | ref-auto-usage-log | 유지 기준: recommend 줄 8건 이상(주 2건). 근거 없는 시작값
2026-12-04 experiment-note | ref-in-session-compare | 유지 기준: compare 줄 8건 이상(주 2건). 0건이면 폐기. 1~7건이면 4주 연장 1번
2026-12-04 experiment-note | ref-everywhere, ref-auto-usage-log, ref-in-session-compare | 세 실험은 같은 날 켰고 지표가 겹친다. 효과를 따로 가르지 못하므로 묶음 1개로 판정한다
2026-12-04 experiment-result | ref-manual-only | 유지 | 기준선이 없어 판정할 수 없다. recommend 기록이 같은 날 시작됐다. skill 목록 예산 때문에 기본값으로 둔다. 끄는 법은 그대로다
2026-12-04 experiment | plan-check | 계획을 카드에 비춰 점검하면 사용자가 반영하는 지적이 나온다 | 2027-01-04 | plan-check 줄 4건 이상이고 반영 수의 합이 4 이상이면 유지. 근거 없는 시작값 | .claude/skills/plan-check 폴더를 지우고 install.py 를 실행한다
2026-12-04 experiment | ref-verifier | 새 컨텍스트의 검증 에이전트가 보고에서 틀린 주장을 찾는다 | 2027-01-04 | verify 줄 4건 이상이고 틀림의 합이 1 이상이면 유지. 근거 없는 시작값 | .claude/agents/ref-verifier.md 를 지우고 install.py 를 실행한다
2026-12-04 experiment | weekly-feed-check | 주 1회 공식 피드 2개 확인이 낡은 카드를 찾는다 | 2027-01-29 | feed-check 줄 6건 이상이고 needs-review 로 바꾼 카드가 1장 이상이면 유지. 근거 없는 시작값 | scripts/check_feeds.py 와 update_docs.py 의 overdue_feed_check 를 지운다
2026-12-04 experiment | multi-device-sync | log.md union 병합과 install.py --sync 로 기기 2대의 기록이 충돌 없이 합쳐진다 | 2027-01-04 | 두 번째 기기에서 --sync 성공 1회 이상이고 병합 충돌 0건이면 유지 | .gitattributes 의 log.md 줄을 지운다
2026-12-04 verify | 안 | 주장 8 | 틀림 4 | 확인 못 함 0
2026-12-04 requested | yt-Be5b6D1IoLI | https://www.youtube.com/watch?v=Be5b6D1IoLI
2026-12-04 ingested | web-claude-code-harness-audit | 2026-12-03_anthropic_harness-audit | 카드 1장 | 피드 확인에서 나온 항목. Aside 없이 Claude Code 2.1.335 에 든 안내서를 직접 가져옴. HTML 없음
2026-12-04 verified | web-claude-code-harness-audit | 별도 세션(ref-verifier)이 카드와 노트의 주장 35개를 원문과 대조 | 틀림 6건을 고침. 영어 인용과 숫자는 모두 맞았고 한국어 서술 6곳이 원문보다 좁거나 넓었음
2026-12-04 feed-check | 새 항목 18 | 없음
2026-12-04 experiment-note | weekly-feed-check | 마지막 feed-check 가 7일을 넘으면 알리는 장치를 더함: 저장소의 SessionStart hook, /ref 와 /plan-check 의 마지막 단계, 사용자 설정의 SessionStart hook(Mac 1대). 유지 기준과 종료일은 그대로. 되돌릴 때는 .claude/settings.json 과 두 skill 의 마지막 단계, check_feeds.py 의 --due 를 지운다
2026-12-04 ingested | yt-Be5b6D1IoLI | 2026-09-26_svdev_ai-code-review | 카드 0장. 같은 영상의 둘째 Aside 결과물(HTML, PDF, 메타데이터, 자막)을 원천 폴더에 더하고 노트 1개와 카드 2장을 보강 | 링크 225, 이미지 18. Aside 가 보고한 수는 받지 못함
2026-12-04 verified | yt-Be5b6D1IoLI | 별도 세션(ref-verifier)이 보탠 줄의 주장 35개를 스크린샷 3장과 자막에 대조 | 틀림 4건을 고침. 숫자, 구간, 타임스탬프, 해시는 맞았고 자막 인용 2곳, 해석 귀속 1곳, 화면 위치 1곳이 틀렸음
2026-12-07 recommend | delegate-goal-not-task, open-raw-data-and-computer, review-verification-artifacts, lead-with-outcome, skill-half-life-try-plain-prompt | 안
2026-12-07 experiment | ref-refine-in-session | 모드를 시작할 때 정하고 같은 세션의 후속 요청으로 추천 프롬프트를 고치면 사용자가 추천을 고쳐 쓴다 | 2027-01-04 | refine 줄 4건 이상이면 유지. 0건이면 폐기. 근거 없는 시작값 | .claude/skills/ref/SKILL.md 의 "이어서 고치기" 절, 추천 모드 16번 줄, 모드 선택 4~5번 줄을 지운다
2026-12-07 experiment-note | ref-refine-in-session | 모드 규칙을 같은 날 바꿈: 기본은 추천이고, 카드를 찾아 달라는 말이 있을 때만 찾기다. 글의 모양으로 정하는 규칙은 내림. 유지 기준과 종료일은 그대로. 끄는 법의 모드 선택 줄은 2~4번 줄이다
2026-12-07 experiment-note | ref-everywhere, ref-auto-usage-log, ref-in-session-compare | 2026-12-07 부터 /ref 의 기본 모드가 추천이다. 이날 이후의 recommend 줄 수는 이전과 조건이 다르다. 낱말만 넣던 조회도 recommend 줄을 남길 수 있다
2026-12-07 verify | 밖 | 주장 124 | 틀림 3 | 확인 못 함 5
2026-12-07 recommend | delegate-goal-not-task,open-raw-data-and-computer,review-verification-artifacts,readability-over-brevity,lists-only-when-multifaceted | 밖
2026-12-07 recommend | delegate-goal-not-task,deeper-not-bigger,open-raw-data-and-computer,grade-outside-session,review-verification-artifacts | 밖
2026-12-07 recommend | delegate-goal-not-task,deeper-not-bigger,open-raw-data-and-computer,review-verification-artifacts,grade-outside-session | 밖
2026-12-07 recommend | delegate-goal-not-task,check-what-ran-not-what-was-described,review-verification-artifacts,self-review-before-pr-then-ci-review,fix-inner-loop-before-automating | 밖
2026-12-07 verify | 밖 | 주장 23 | 틀림 3 | 확인 못 함 1
2026-12-07 recommend | delegate-goal-not-task,deeper-not-bigger,open-raw-data-and-computer,provenance-on-every-fact,absence-claim-is-a-hypothesis,extract-then-verify-then-organize,skill-half-life-try-plain-prompt,correction-to-deterministic-check | 밖
2026-12-08 verify | 밖 | 주장 237 | 틀림 7 | 확인 못 함 2
2026-12-08 verify | 밖 | 주장 238 | 틀림 7 | 확인 못 함 6
2026-12-08 verify | 밖 | 주장 188 | 틀림 12 | 확인 못 함 6
2026-12-08 verify | 밖 | 주장 257 | 틀림 16 | 확인 못 함 4
2026-12-08 verify | 밖 | 주장 200 | 틀림 14 | 확인 못 함 1
2026-12-08 verify | 밖 | 주장 153 | 틀림 18 | 확인 못 함 33
2026-12-08 recommend | adversarial-review-with-judge,grade-outside-session,review-verification-artifacts,open-raw-data-and-computer | 밖
2026-12-08 recommend | delegate-goal-not-task,open-raw-data-and-computer,fact-check-primary-sources,provenance-on-every-fact,absence-claim-is-a-hypothesis | 밖
2026-12-08 verify | 밖 | 주장 226 | 틀림 12 | 확인 못 함 20
2026-12-08 verify | 밖 | 주장 240 | 틀림 9 | 확인 못 함 13
2026-12-09 recommend | open-raw-data-and-computer,provenance-on-every-fact,keep-conflicts-and-superseded-values,absence-claim-is-a-hypothesis,lead-with-outcome | 밖
2026-12-09 recommend | nouns-to-verbs,role-sentence-roleplay-trap,lead-with-outcome,lists-only-when-multifaceted,review-verification-artifacts | 밖
2026-12-09 verify | 밖 | 주장 259 | 틀림 16 | 확인 못 함 0
2026-12-09 verify | 밖 | 주장 34 | 틀림 2 | 확인 못 함 1
2026-12-09 verify | 밖 | 주장 72 | 틀림 8 | 확인 못 함 0
2026-12-09 verify | 밖 | 주장 101 | 틀림 9 | 확인 못 함 2
2026-12-09 recommend | skill-half-life-try-plain-prompt,harness-guard-is-per-model,nouns-to-verbs,open-raw-data-and-computer,lead-with-outcome | 밖
2026-12-09 experiment-result | ref-in-session-compare | 폐기 | 소유자가 종료일보다 먼저 판정했다. 2026-12-04 부터 2026-12-09 까지 recommend 12건에 compare 0건이다. 추천 뒤의 비교 안내는 내리고, 비교는 "/ref 비교 <작업>" 요청형으로만 남긴다
2026-12-09 experiment | ref-run-directly | 추천 프롬프트 1개만 만들고 그 프롬프트로 작업을 바로 진행하면 /ref 를 계속 쓰고 프롬프트만 받는 일은 드물다 | 2027-01-09 | recommend 줄 8건 이상(주 2건)이면 유지. 근거 없는 시작값 | SKILL.md 추천 모드의 13~15단계를 지우고 "프롬프트만 내고 멈춘다" 로 바꾼다
2026-12-09 experiment-note | ref-refine-in-session | 2026-12-09 부터 이어서 고치기는 프롬프트만 받고 멈춘 경우에만 한다. 추천 프롬프트로 바로 진행하면 refine 줄이 생길 길이 없다. 이날 이후의 refine 0건은 이 절을 안 쓴 것인지 쓸 기회가 없던 것인지 가르지 못한다
2026-12-09 recommend | nouns-to-verbs,correction-to-deterministic-check,review-verification-artifacts,codebase-is-the-largest-input | 밖
2026-12-09 recommend | harness-guard-is-per-model,skill-half-life-try-plain-prompt,correction-to-deterministic-check,check-what-ran-not-what-was-described,lead-with-outcome | 밖
2026-12-09 recommend | provenance-on-every-fact,keep-conflicts-and-superseded-values,absence-claim-is-a-hypothesis,extract-then-verify-then-organize,lead-with-outcome | 밖
2026-12-09 recommend | review-verification-artifacts,check-what-ran-not-what-was-described,open-raw-data-and-computer,absence-claim-is-a-hypothesis,delegate-goal-not-task | 밖
2026-12-10 verify | 밖 | 주장 15 | 틀림 3 | 확인 못 함 0
2026-12-10 verify | 밖 | 주장 15 | 틀림 1 | 확인 못 함 0
2026-12-11 ingested | web-anthropic-harness-for-every-task | 2026-06-02_anthropic_harness-for-every-task | 2 | Aside 를 거치지 않고 직접 받음. 카드 workflow-only-when-one-context-breaks, name-workflow-shape-and-stop-condition
2026-12-11 ingested | web-claude-code-dynamic-workflows | 2026-05-28_anthropic_dynamic-workflows | 1 | 발표 글과 공식 문서 쪽을 한 노트로 묶음. 카드 workflow-small-slice-and-budget-first
2026-12-11 verified | notes 2개와 cards/delegation 의 워크플로우 카드 3장 | ref-verifier 가 raw 의 글, 문서, 발표 글과 대조. 주장 147 | 틀림 7 을 고침: 합의 줄 요약 1, source_date 1, 키워드 동의 범위 2, 해석 표시 없는 기준 3. 작은 차이 5곳도 고침
2026-12-11 recommend | exception-based-review, absence-claim-is-a-hypothesis, readability-over-brevity | 밖
2026-12-11 ingested | web-anthropic-unhobbling-agent-harnesses | 2026-12-08_anthropic_unhobbling-agent-harnesses | 1 | Aside 를 거치지 않고 직접 받음. 카드 drop-patches-for-gaps-model-no-longer-has
2026-12-11 ingested | web-anthropic-prs-doubled-code-review | 2026-12-08_anthropic_prs-doubled-code-review | 1 | Aside 를 거치지 않고 직접 받음. 카드 grade-reviewer-against-real-outcomes
2026-12-11 ingested | web-anthropic-claude-code-verification | 2026-11-16_anthropic_claude-code-verification | 0 | Aside 를 거치지 않고 직접 받음. 카드 상한 50장 때문에 이 글만의 카드는 만들지 않음. grade-reviewer-against-real-outcomes 의 근거로 씀
2026-12-11 verified | notes 3개와 카드 drop-patches-for-gaps-model-no-longer-has, grade-reviewer-against-real-outcomes | ref-verifier 가 raw 의 article.md 와 대조. 주장 약 235 | 틀림 4 를 고침: 이득 없음의 범위 1, 목표를 결과로 쓴 문장 1, 대조군 인용 1, 해석 표시 1. 작은 차이 8곳도 고침
2026-12-11 ingested | web-anthropic-claude-code-verification | 2026-11-16_anthropic_claude-code-verification | 2 | 같은 날 앞 줄의 카드 수 0 을 바꿈. 카드 check-lives-outside-the-change, tune-one-reviewer-before-stacking. 상한 50장 때문에 hr-automation 의 conversational-survey, upload-then-briefing, context-based-goal-suggestion 을 retired 로 바꿈(소유자 결정)
2026-12-11 ingested | web-anthropic-unhobbling-agent-harnesses | 2026-12-08_anthropic_unhobbling-agent-harnesses | 2 | 같은 날 앞 줄의 카드 수 1 을 바꿈. 더한 카드 show-real-limits-avoid-undersized-budgets
2026-12-11 verified | 카드 check-lives-outside-the-change, tune-one-reviewer-before-stacking, show-real-limits-avoid-undersized-budgets 와 기존 카드 3장에 더한 줄 | ref-verifier 가 raw 의 article.md 와 기존 카드와 대조. 주장 138 | 틀림 6 을 고침: 기존 카드 요약 3, 해석 표시 없는 원칙 2, 맥락이 바뀐 인용 1. 작은 차이 10곳도 고침. cross-model-review 와의 관계는 충돌에서 주의로 낮춤
2026-12-14 recommend | provenance-on-every-fact,keep-conflicts-and-superseded-values,absence-claim-is-a-hypothesis,delegate-goal-not-task,lead-with-outcome | 밖
2026-12-14 recommend | delegate-goal-not-task,review-verification-artifacts,grade-outside-session,check-what-ran-not-what-was-described,name-workflow-shape-and-stop-condition | 밖
2026-12-14 plan-check | extract-then-verify-then-organize,grade-outside-session,provenance-on-every-fact,keep-conflicts-and-superseded-values,check-what-ran-not-what-was-described | 밖 | 지적 4 | 반영 4
2026-12-14 recommend | provenance-on-every-fact,keep-conflicts-and-superseded-values,check-what-ran-not-what-was-described | 밖
2026-12-14 feed-check | 새 항목 21 | 없음
2026-12-14 recommend | grade-outside-session,adversarial-review-with-judge,cross-model-review,delegate-goal-not-task | 밖
2026-12-15 recommend | workflow-only-when-one-context-breaks,name-workflow-shape-and-stop-condition,workflow-small-slice-and-budget-first,review-verification-artifacts,grade-outside-session | 밖
2026-12-15 plan-check | review-verification-artifacts,grade-outside-session,codebase-is-the-largest-input | 밖 | 지적 3 | 반영 3
2026-12-15 plan-check | grade-outside-session,review-verification-artifacts | 밖 | 지적 2 | 반영 2
2026-12-15 plan-check | review-verification-artifacts,grade-outside-session,check-what-ran-not-what-was-described,check-lives-outside-the-change | 밖 | 지적 4 | 반영 4
2026-12-16 plan-check | review-verification-artifacts,grade-outside-session,check-what-ran-not-what-was-described,check-lives-outside-the-change | 밖 | 지적 2 | 반영 2
2026-12-16 plan-check | check-lives-outside-the-change,workflow-small-slice-and-budget-first,check-what-ran-not-what-was-described,correction-to-deterministic-check | 밖 | 지적 2 | 반영 2
2026-12-16 ingested | web-jonathannen-loop-engineering | 2026-12-14_jonathannen_loop-engineering | 4 | Aside 를 거치지 않고 직접 받음. 근거로 링크된 같은 저자 글 10개와 arXiv 2608.21884 초록을 raw 의 related 에 함께 저장. 새 분류 loops. 카드 loop-pauses-on-a-number, one-writer-per-loop-output, one-measurable-purpose-per-loop, close-the-loop-with-usage-signal. 기존 카드 6장에 합의·주의 줄을 더함
2026-12-16 verified | notes 2026-12-14_jonathannen_loop-engineering 와 카드 4장, 기존 카드 6장에 더한 줄 | ref-verifier 가 raw 의 text.txt, original.html, related 와 대조. 주장 74 | 틀림 1 을 고침: 게시일의 근거(메타데이터에 datePublished 가 있음). 작은 차이 10곳도 고침: 표시 없는 해석 4, 약해진 단서 3, 인용 위치 1, 빠진 링크 2
2026-12-16 ingested | web-jonathannen-loop-engineering | 2026-12-14_jonathannen_loop-engineering | 4 | 같은 날 앞 줄에 더함. 상한 50장 때문에 format 의 positive-format-instructions, markdown-only-when-rendered, fewer-format-rules, agent-report-outcome-first 를 retired 로 바꿈(소유자 결정)
2026-12-16 experiment | ref-facet-selection | /ref 추천과 /plan-check 가 지도와 5장 상한 대신 작업의 측면 5개(맡기기, 컨텍스트, 검증, 결과물 형식, 작업 영역)별로 index 전체에서 카드를 고르면, 작업에 맞는 카드가 더 다양하게 쓰이고 두루 맞는 카드 쏠림이 준다 | 2027-01-16 | 기간 안 recommend 줄 기준. 기준선 28장(2026-12-16 까지 쓰인 카드)에 없던 카드 8장 이상 등장, 상위 3장의 비중 25% 이하(기준선 32/106 약 30%), 줄당 평균 카드 수 8 이하를 모두 넘으면 유지. 근거 없는 시작값 | .claude/skills/ref/SKILL.md 의 "카드 고르기" 절을 지우고 추천 모드 2단계를 "찾기 모드의 카드 고르기" 로 되돌린다. plan-check SKILL.md 2~3단계도 되돌린다
2026-12-16 experiment-note | ref-facet-selection | 원인 분석: 2026-12-16 까지 recommend 22줄 중 16줄이 정확히 5장이다. 쓰인 카드 28장 중 21장이 "어디서 시작하나" 지도에 있었다. 추천 프롬프트의 항목이 목표, 이유, 데이터 위치, 검증 4가지여서 형식 카드가 들어갈 자리가 없었다. 지표가 ref-run-directly(recommend 줄 수)와 다르므로 함께 켠다
2026-12-16 experiment-note | ref-facet-selection | 같은 날 활성 카드 상한을 50장에서 100장으로 올리고 format 카드 4장(positive-format-instructions, markdown-only-when-rendered, fewer-format-rules, agent-report-outcome-first)을 다시 active 로 돌림(소유자 결정). 기준선 28장과 106 슬롯은 그대로 쓴다. 후보 카드가 54장으로 늘어 새 카드 등장 수가 커질 수 있다
2026-12-16 experiment-note | ref-facet-selection | 같은 날 hr-automation 카드 3장(conversational-survey, upload-then-briefing, context-based-goal-suggestion)도 다시 active 로 돌림(소유자 결정). 활성 카드 57장
2026-12-16 experiment-note | ref-facet-selection | 같은 날 데이터가 쌓이기 전에 고르는 방식을 바꿈(소유자 요청): 측면별 0~2장 대신 index 의 카드 전부를 영향 0~2, 구체성 0~1 로 채점하고 영향 2 인 카드만 쓴다. 상한 8장을 10장으로. 답에 아깝게 뺀 카드 3장 이하를 적는다. 유지 기준 중 줄당 평균 카드 수는 8 이하에서 7 이하로 바꾼다. 상한이 아니라 커트라인이 장수를 정하는지 보기 위해서다. 근거 없는 시작값. 끄는 법은 그대로
2026-12-16 plan-check | check-lives-outside-the-change,keep-conflicts-and-superseded-values,risk-tier-decides-human-review,comments-are-not-enforceable | 밖 | 지적 4 | 반영 4
2026-12-16 plan-check | grade-outside-session,review-verification-artifacts,check-lives-outside-the-change,absence-claim-is-a-hypothesis,codebase-is-the-largest-input | 밖 | 지적 5 | 반영 5
2026-12-16 plan-check | absence-claim-is-a-hypothesis,check-lives-outside-the-change,grade-outside-session,open-raw-data-and-computer,codebase-is-the-largest-input,check-what-ran-not-what-was-described,review-verification-artifacts | 밖 | 지적 4 | 반영 4
2026-12-16 plan-check | correction-to-deterministic-check,check-lives-outside-the-change,review-verification-artifacts,check-what-ran-not-what-was-described,grade-outside-session | 밖 | 지적 5 | 반영 5
2026-12-17 recommend | open-raw-data-and-computer,check-what-ran-not-what-was-described,absence-claim-is-a-hypothesis,keep-conflicts-and-superseded-values,provenance-on-every-fact,lead-with-outcome | 밖
2026-12-17 recommend | name-workflow-shape-and-stop-condition,open-raw-data-and-computer,absence-claim-is-a-hypothesis,grade-outside-session,review-verification-artifacts,check-what-ran-not-what-was-described,adversarial-review-with-judge,agent-report-outcome-first | 밖
2026-12-18 recommend | correction-to-deterministic-check,comments-are-not-enforceable,feedback-to-rules,absence-claim-is-a-hypothesis,provenance-on-every-fact,keep-conflicts-and-superseded-values,open-raw-data-and-computer,drop-patches-for-gaps-model-no-longer-has,grade-outside-session,layout-for-reader-who-pays-by-line | 밖
2026-12-18 verify | 밖 | 주장 112 | 틀림 8 | 확인 못 함 6
2026-12-21 verify | 밖 | 주장 30 | 틀림 6 | 확인 못 함 2
2026-12-21 recommend | delegate-goal-not-task,open-raw-data-and-computer,automerge-starts-as-dry-run,absence-claim-is-a-hypothesis,review-verification-artifacts,one-writer-per-loop-output | 밖
2026-12-21 refine | delegate-goal-not-task,open-raw-data-and-computer,automerge-starts-as-dry-run,absence-claim-is-a-hypothesis,review-verification-artifacts,one-writer-per-loop-output | 밖
2026-12-21 refine | delegate-goal-not-task,open-raw-data-and-computer,automerge-starts-as-dry-run,absence-claim-is-a-hypothesis,review-verification-artifacts,one-writer-per-loop-output | 밖
2026-12-21 verify | 밖 | 주장 15 | 틀림 3 | 확인 못 함 1
2026-12-22 verify | 밖 | 주장 13 | 틀림 1 | 확인 못 함 0
2026-12-23 recommend | delegate-goal-not-task,open-raw-data-and-computer,absence-claim-is-a-hypothesis,provenance-on-every-fact,lead-with-outcome | 밖
2026-12-23 recommend | correction-to-deterministic-check,error-message-points-to-root-cause,check-what-ran-not-what-was-described,extract-then-verify-then-organize | 밖
2026-12-23 feed-check | 새 항목 38 | grade-reviewer-against-real-outcomes,check-model-default-before-format-rules
2026-12-23 experiment-result | weekly-feed-check | 폐기 | 소유자가 종료일보다 먼저 판정했다. 그때까지 feed-check 3건, needs-review 로 바꾼 카드 2장이다. 주 1회 주기와 알림을 지우고, 확인은 사용자가 "피드 확인해줘" 라고 할 때만 한다. check_feeds.py 와 feed-check 줄은 남긴다
2026-12-24 plan-check | check-what-ran-not-what-was-described,check-lives-outside-the-change,review-verification-artifacts | 밖 | 지적 4 | 반영 4
2026-12-24 recommend | delegate-goal-not-task,feedback-to-rules,correction-to-deterministic-check,drop-patches-for-gaps-model-no-longer-has,harness-guard-is-per-model,check-what-ran-not-what-was-described,extract-then-verify-then-organize | 밖
2026-12-24 ingested | x-bcherny-how-i-use-claude-code | 2026-12-23_boris-cherny_how-i-use-claude-code | 5 | 스레드 14개 글. 기존 카드 2장(delegate-goal-not-task, set-absurd-goal)에 합의 줄을 더함. HTML 이 없어 text.txt 로 저장함
2026-12-24 experiment-note | 전체 | 실험 등록 절차를 끝낸다. 결과 줄이 없는 실험 8개는 판정하지 않고 닫는다. 정리는 /tidy 로 한다(소유자 결정, DESIGN.md 19.3절)
2026-12-24 verify | 안 | 주장 80 | 틀림 15 | 확인 못 함 2
2026-12-24 verified | notes 2026-12-23_boris-cherny_how-i-use-claude-code 와 카드 5장, 기존 카드 2장에 더한 줄 | ref-verifier 가 raw 의 text.txt, 이미지, 공식 문서와 대조. 주장 80 | 틀림 15 를 고침: 사실이나 단서 8, 표시 없는 해석 7. 확인 못 함 2 는 링크를 바꾸고 시험하지 않았다고 적음. 고친 뒤 다시 대조하지는 않음
2026-12-24 researched | research/2026-12-24_공통-skill-확장 | 카드 0장 | 공통 skill 2개(/project-setup, /tidy)를 더하고 실험 등록을 없앰. DESIGN.md 19절
