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
