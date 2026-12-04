# 가이드 라이브러리를 레거시로 만들지 않는 방법: 수집, 평가, 만료·폐기 (2026-12-04 기준)

표기 규칙: 각 항목 끝의 날짜는 출처의 게시일이다. "(1차)"는 원문을 직접 읽은 것이고, "(검색 요약)"은 검색 결과 요약만 본 것이라 원문 확인이 필요하다. 조사일은 모두 2026-12-04 다.

## 1. 평가 도구: skill·프롬프트·지시문이 기준선보다 나은지 시험하는 방법

### Takeaway
2026년 12월 기준으로 "지시문 있음 대 없음"을 시험하는 도구는 충분히 있다. 혼자 쓰는 규모에서 병목은 도구가 아니라 과제 세트(실제 실패에서 뽑은 20~50개)와 판정 기준을 만드는 일이고, Anthropic 은 LLM 판정을 사람 판정과 맞춰 보라고 요구한다.

### Cited Findings

Anthropic 의 평가 지침 (1차, 2026-01-09)
- 시작 규모: "20-50 simple tasks drawn from real failures is a great start." — [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- 반복 실행 이유: "Because model outputs vary between runs, we run multiple trials to produce more consistent results." 같은 글이 pass@k("at least one correct solution in k attempts")와 pass^k("the probability that all k trials succeed")를 구분하고, 어느 쪽을 쓸지는 "depends on product requirements" 라고 한다. 글은 k 의 권장값을 숫자로 주지 않는다. — [같은 글](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- LLM 판정의 약점: 표에 "Non-deterministic", "More expensive than code", "Requires calibration with human graders for accuracy" 라고 적혀 있다. — [같은 글](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- LLM 판정 설계: "LLM-as-judge graders should be closely calibrated with human experts", "give the LLM a way out, like providing an instruction to return \"Unknown\"", "grade each dimension with an isolated LLM-as-judge rather than using one to grade all dimensions", "vague rubrics produce inconsistent judgments." — [같은 글](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- 결과를 채점: "it's often better to grade what the agent produced, not the path it took." — [같은 글](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- 기록 읽기: "You won't know if your graders are working well unless you read the transcripts and grades from many trials." — [같은 글](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- 포화: "An eval at 100% tracks regressions but provides no signal for improvement." — [같은 글](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- 유지: "An eval suite is a living artifact that needs ongoing attention and clear ownership to remain useful." — [같은 글](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- 다른 방법과의 관계: "A/B testing validates significant changes once you have sufficient traffic.", "User feedback and transcript review are ongoing practices to fill the gaps". — [같은 글](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- 글이 이름을 든 도구는 Harbor("designed for running agents in containerized environments"), Braintrust("combines offline evaluation with production observability and experiment tracking"), LangSmith, Langfuse("a self-hosted open-source alternative")다. 도구 일반에 대해서는 "only as good as the eval tasks you run through them" 라고 한다. Promptfoo 와 Inspect 는 이 글에 나오지 않는다. — [같은 글](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

Claude Code 내장 도구 (하위 조사가 공식 문서를 읽고 인용한 것. 문서에 게시일이 없어 버전만 적는다)
- `claude plugin eval` 은 있다(v2.1.269 이상). "The `claude plugin eval` shell command runs your plugin against a suite of test cases and scores the results. Each case is a realistic prompt plus one or more graders." — [Plugin evals](https://code.claude.com/docs/en/plugins/plugin-evals.md)
- 있음 대 없음 비교가 기본 동작이다: "a case's runs are repeated with no plugin loaded, and you get two scores, `WITH` and `W/OUT`. Their difference, `Δ`, is what the plugin contributed." — [Plugin evals](https://code.claude.com/docs/en/plugins/plugin-evals.md)
- 반복 수: "each case runs three times by default" (`--runs` 로 바꾼다). 점수는 실행마다 통과한 grader 비율의 평균이고, 통과 기준 `--threshold` 의 기본값은 1.0 이다. — [Plugin evals](https://code.claude.com/docs/en/plugins/plugin-evals.md)
- 구성: `evals/<case>/prompt.md` 와 `evals/<case>/graders/<name>.md`. grader 종류는 `regex`, `tool_used`, `tool_order`, `file_exists`(비용 없음)와 `llm`, `baseline`(판정 모델 사용)이다. "There are no custom-code graders." 판정 rubric 은 "concrete PASS and FAIL conditions" 로 쓰라고 한다. — [Plugin evals](https://code.claude.com/docs/en/plugins/plugin-evals.md)
- 비용: "Every eval run and every judge grader is a real model call on your account, counted against your plan's usage or your API bill." 규모는 "roughly cases × runs agent runs with the plugin and the same number again for the no-plugin baseline, plus three short judge calls per llm or baseline grader per run" 다. `--max-cost-usd` 로 상한을 둔다. — [Plugin evals](https://code.claude.com/docs/en/plugins/plugin-evals.md)
- 격리: "Each run gets a temporary home directory, working directory, and Claude Code configuration... Personal and project Claude Code configuration files don't load." — [Plugin evals](https://code.claude.com/docs/en/plugins/plugin-evals.md)
- 모델 고정: CI 예시가 `--model` 과 `--judge-model` 을 고정한다. 이유는 "so a model rollout isn't mistaken for a plugin regression." 용도 설명에 "Catch regressions when you change the plugin or a new model is released." 가 있다. — [Plugin evals](https://code.claude.com/docs/en/plugins/plugin-evals.md)
- 흔한 첫 결과: "The most common first finding is a `Δ` near zero with the case's `tool_used: Skill` grader failing." skill 이 불리지 않아 차이가 0 이라는 뜻이다. — [Plugin evals](https://code.claude.com/docs/en/plugins/plugin-evals.md)
- 출력: 요약 표(`WITH`, `W/OUT`, `Δ`, `RUNS`, `COST`), `results/<timestamp>/aggregate-result.json`(`aggregates.meanDelta`, `cases[].aggregates.delta`, `costUsd`), `report.html`. — [Plugin evals](https://code.claude.com/docs/en/plugins/plugin-evals.md)
- `/skill-doctor` 는 있다(v2.1.252 이상). 범위는 사용량과 비용이다: "Run `/skill-doctor` to see what each of your skills costs and how often it gets used, so you can decide which ones to turn off." "It flags skills in the listing that have never been invoked". 트리거 문제나 설명 길이 검사는 문서에 없다. — [Skills](https://code.claude.com/docs/en/skills.md)
- skill-creator 의 평가 순환(하위 조사의 요약이고 원문 인용이 아니다): 시험 프롬프트 2~3개를 `evals/evals.json` 에 두고, 과제마다 skill 있음과 기준선(skill 없음 또는 이전 버전) subagent 를 동시에 돌리고, grader 가 채점하고, `benchmark.json` 에 "mean ± stddev and the delta" 를 낸다. analyzer 는 변별력 없는 판정 항목과 분산 큰 과제를 찾고, comparator 는 두 출력을 가려서 비교한다(선택). 설명문 최적화는 질의 20개(불려야 하는 것 8~10, 불리면 안 되는 것 8~10), 60/40 분할, 질의당 3회, 최대 5회 반복이다. — [skill-creator SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md)
- 두 도구는 과제 파일을 공유하지 않는다: "neither tool reads the other's case files." — [Skills](https://code.claude.com/docs/en/skills.md)
- skill 작성 지침: "Establish baseline: Measure Claude's performance without the Skill." — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)

통계 (검색 요약, 2024-11)
- Anthropic 의 Evan Miller 논문(arXiv:2411.00640, 2024-11-01)은 두 조건을 비교할 때 같은 문항에서의 차이(paired differences)를 검정하라고 권한다. 문항 난이도에서 오는 분산이 사라지기 때문이다. 문항이 묶음으로 나올 때는 clustered standard error 를 쓰라고 하고, 널리 쓰이는 평가에서 naive 표준오차보다 3배 넘게 커질 수 있다고 보고한다. — [arXiv:2411.00640](https://arxiv.org/abs/2411.00640); [Anthropic 요약 글, 2024-11-19](https://www.anthropic.com/research/statistical-approach-to-model-evals)

promptfoo (1차, 조사일 기준 문서)
- 코딩 에이전트 평가 가이드가 Claude Agent SDK provider(`anthropic:claude-agent-sdk`, 별칭 `anthropic:claude-code`)를 지원한다. 기본값은 임시 폴더, 도구 없음이고 쓰기·셸은 `append_allowed_tools` 와 `permission_mode` 로 켠다. — [Claude Agent SDK provider](https://www.promptfoo.dev/docs/providers/claude-agent-sdk/); [Evaluate coding agents](https://www.promptfoo.dev/docs/guides/evaluate-coding-agents/)
- 반복: 안정적이어야 하는 프롬프트에 `--repeat 3` 을 돌려 "to measure variance" 하라고 한다. 절반쯤 실패하는 프롬프트는 "the prompt is ambiguous" 이므로 재시도를 더하지 말고 지시를 고치라고 한다. — [Evaluate coding agents](https://www.promptfoo.dev/docs/guides/evaluate-coding-agents/)
- 판정: `llm-rubric`(예시 threshold 0.75, 0.8), `cost`·`latency` threshold, `trajectory:tool-used`·`trajectory:step-count`("Assert the path when the path matters")가 있다. 에이전트의 마지막 답은 자기 보고이므로 파일을 직접 확인하라고 경고한다. 예시 비용은 보안 감사 1건에 "$0.10–0.30", "30–120 seconds" 다. — [Evaluate coding agents](https://www.promptfoo.dev/docs/guides/evaluate-coding-agents/)
- `select-best` 는 여러 프롬프트·provider 의 출력을 비교해 승자 1개만 pass 로 표시한다. — [select-best](https://www.promptfoo.dev/docs/configuration/expected-outputs/model-graded/select-best/) (검색 요약)
- 이 가이드는 "skill 있음 대 없음" 비교를 직접 다루지 않고 별도 "Test Agent Skills" 가이드로 연결한다. 그 가이드는 읽지 못했다. — [Evaluate coding agents](https://www.promptfoo.dev/docs/guides/evaluate-coding-agents/)

Inspect (검색 요약)
- `inspect_swe` 패키지(Meridian Labs, PyPI 0.3.2, 2026-11-19)가 `claude_code()` 를 solver 로, `model_graded_qa()` 를 scorer 로 쓰는 예시를 문서화한다. Docker 샌드박스를 쓴다. — [inspect_swe Claude Code](https://meridianlabs-ai.github.io/inspect_swe/claude_code.html); [PyPI](https://pypi.org/project/inspect-swe/)

skill 효과의 실측 (검색 요약)
- SkillsBench(arXiv:2602.12670, 2026-02)는 사람이 다듬은 skill 이 평균 통과율을 16.2pp 올리지만 분야별 차이가 크고(+4.5pp~+51.9pp), 84개 과제 중 16개에서는 skill 이 통과율을 낮췄다고 보고한다. 모델이 스스로 쓴 skill 은 평균적으로 이득이 없었다. 버전마다 과제 수(84 또는 86)와 평균(16.2 또는 16.4pp)이 다르다. — [arXiv:2602.12670](https://arxiv.org/abs/2602.12670)

사람 판정과 맞추기 (검색 요약, 2차 출처)
- Hamel Husain 의 방법으로 소개되는 것: 전문가가 Pass/Fail 과 비평을 함께 적고, 판정 모델을 그 라벨에 맞춘다. 오류가 5% 인 데이터에서 항상 Pass 라고 답하는 판정 모델도 일치율 95% 가 나오므로, 일치율 대신 TPR·TNR 을 본다. — [System Design Newsletter 기고](https://newsletter.systemdesign.one/p/how-to-build-llm-judge); [Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/evals)
- Chrome 문서는 전문가 라벨 30개가 비전문가 라벨 300개보다 낫다고 쓴다. — [Build an expert judge](https://developer.chrome.com/docs/ai/evals/expert-judge)

LLM 판정 편향 논문
- 자기 선호: "an LLM evaluator scores its own outputs higher than others' while human annotators consider them of equal quality", 자기 인식 능력과 자기 선호 사이에 "a linear correlation" 이 있다. — [Panickssery, Bowman, Feng, arXiv:2404.13076, 2024-04-15](https://arxiv.org/abs/2404.13076) (1차, 초록)
- 반론: Roytburg 외(arXiv:2601.22548, 2026-01)는 판정 모델의 불확실성이 자기 선호 측정값을 부풀리며, 출력 일치 기준선을 쓰면 측정된 효과의 평균 89.6% 가 사라진다고 주장한다. — [arXiv:2601.22548](https://arxiv.org/abs/2601.22548) (검색 요약)
- 원인: Wataoka 외(arXiv:2410.21819)는 판정 모델이 perplexity 가 낮은(익숙한) 글을 선호한다고 본다. — [arXiv:2410.21819](https://arxiv.org/abs/2410.21819) (검색 요약)
- 위치 편향: Shi 외(arXiv:2406.07791)는 12개 판정 모델, 10만 건 넘는 평가에서 두 답의 순서를 바꾸면 승자가 바뀌는 현상이 우연이 아니며 판정 모델과 과제마다 방향이 다르다고 보고한다. 순서를 바꿔 두 번 판정하는 것이 흔한 완화책이다. — [arXiv:2406.07791](https://arxiv.org/abs/2406.07791); [arXiv:2602.02219](https://arxiv.org/abs/2602.02219) (검색 요약)

### Inferences
- 카드 44장을 1장씩 시험하는 것은 비용과 통계 양쪽에서 맞지 않는다. /ref 가 만든 "카드 프롬프트 대 맨 프롬프트" 쌍이 이미 시험 단위이므로, 시험 대상은 카드가 아니라 /ref 출력이다. 카드별 기여는 여러 쌍의 결과에 어떤 카드가 들어갔는지를 모아 추정한다.
- SkillsBench 의 "84개 중 16개에서 음의 효과" 는 "지침이 있으면 항상 낫다" 는 가정이 틀렸음을 보여 준다. 맨 프롬프트를 항상 함께 출력하는 현재 설계가 옳고, 빠진 것은 판정뿐이다.
- 과제가 20개 미만이면 통계적 유의성을 주장하기 어렵다. 혼자 쓰는 규모에서는 "승률" 보다 "카드 프롬프트가 진 사례의 이유" 를 모으는 것이 더 쓸모 있다. Anthropic 글도 실패에서 과제를 뽑으라고 한다.
- 판정 모델은 순서 편향이 있으므로 A/B 를 무작위 이름으로 가리고, 순서를 바꿔 두 번 판정하고, 두 판정이 다르면 "무승부" 로 기록한다. 판정 모델에게 "Unknown" 선택지를 준다.
- `claude plugin eval` 은 이 프로젝트가 손으로 하려던 일(있음 대 없음, 3회 반복, 판정, Δ)을 그대로 한다. 다만 시험 단위가 plugin 이다. /ref skill 을 plugin 으로 묶으면 "/ref 를 쓴 실행 대 안 쓴 실행" 의 Δ 를 명령 하나로 얻는다. 카드 1장의 효과는 이 도구로 직접 재지 못한다.
- 과제 10개, 3회 반복이면 에이전트 실행이 60회(있음 30, 없음 30)에 판정 호출이 더해진다. promptfoo 의 실행당 $0.10~0.30 을 대입하면 1회 전체 실행이 대략 $6~18 수준이다. 이 숫자는 두 출처를 곱한 추정이고 실측이 아니다. 구독 사용량에서 빠지게 할 수도 있다.
- 출처들의 반복 수가 일치한다. plugin eval 기본 3회, promptfoo `--repeat 3`, skill-creator 설명문 최적화 질의당 3회다.

### Gaps
- skill-creator SKILL.md 의 문장은 하위 조사의 요약으로만 확인했다. 인용하려면 원문을 다시 읽어야 한다.
- `claude plugin eval` 문서에 게시일과 GA 여부 표시가 없다.
- Anthropic 글은 trial 수나 사람-판정 일치율의 기준값을 숫자로 주지 않는다.
- Braintrust 의 2026년 12월 무료 구간과 가격은 확인하지 못했다. 유료 인프라일 수 있다.
- promptfoo "Test Agent Skills" 가이드의 내용은 읽지 못했다.
- 자기 선호 논문들은 대부분 2024~2025년 모델을 썼다. Claude 5 세대에서 같은 크기인지는 출처가 없다.

## 2. 가이드가 모델 세대와 함께 낡는다는 증거

### Takeaway
Anthropic 이 2026-07-24 에 직접 썼다. Claude 5 세대에서 Claude Code 시스템 프롬프트를 80% 넘게 지웠고 코딩 평가 손실이 없었으며, 예전 모델용 규칙과 예시가 새 모델을 과하게 묶는다고 했다. Claude Code 문서는 `/doctor prompt-audit` 이 "instructions written for older models" 를 문제로 찾는다고 적는다. 다만 "예전 skill 이 출력을 떨어뜨린다" 는 문장 그대로는 찾지 못했고, 모델 교체 때 다시 시험하라는 명시적 절차도 없다. 가장 가까운 것은 "skill 은 쓸 모델 전부에서 시험하라" 와 plugin eval 의 "new model is released" 용도다.

### Cited Findings
- "We removed over 80% of Claude Code's system prompt for models like Claude Opus 5 and Claude Fable 5 with no measurable loss on our coding evaluations." 평가 방법의 세부는 글에 없다. — [Thariq Shihipar, The new rules of context engineering for Claude 5 generation models, 2026-07-24](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/) (1차. claude.com/blog 주소는 이 주소로 넘어간다)
- "Overall, we found that we were overconstraining Claude Code, both through our system prompt and in our CLAUDE.md files and skills." — [같은 글](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/)
- 충돌: "when we read transcripts of our own internal usage of Claude Code, we see several conflicting messages in a single request like 'leave documentation as appropriate,' or 'DO NOT add comments' as our system prompt, skills, and user requests clash with each other." 그리고 "Claude must think more carefully about these overlapping and conflicting messages before deciding what to do." — [같은 글](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/)
- 규칙 → 판단: "while these constraints were once needed to avoid worst case scenarios, we have since found we can delete many of them and let the model use surrounding context and judgement instead." — [같은 글](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/)
- 예시: "With our newest models, we've found that giving examples actually constrains them to a certain exploration space." TodoWrite 설명이 약 9,100자에서 한 줄로 줄었다. — [같은 글](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/)
- skill: "Think of skills as lightweight guides to let Claude find information when needed. Avoid making them overconstrained, except in highly important areas." 검증과 코드 리뷰는 시스템 프롬프트에서 skill 로 옮겼다. — [같은 글](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/)
- CLAUDE.md: "Keep your CLAUDE.md lightweight ... spend most of the tokens on gotchas inside of the codebase.", "Avoid stating 'the obvious' things Claude should know". — [같은 글](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/)
- 점검 명령: "We've put these best practices in `claude doctor`; use the command `/doctor` in Claude Code to rightsize your skills, and CLAUDE.md files." — [같은 글](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/)
- `/doctor prompt-audit`(v2.1.283 이상): "Claude looks for problems such as instructions written for older models, references to files or commands that don't exist, and files that contradict each other." 요청하기 전에는 아무것도 바꾸지 않는다. — [Claude Code memory 문서](https://code.claude.com/docs/en/memory.md) (하위 조사의 문서 인용)
- CLAUDE.md 크기: "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence." — [Claude Code memory 문서](https://code.claude.com/docs/en/memory.md) (하위 조사의 문서 인용)
- skill 과 모델: "Skills act as additions to models, so effectiveness depends on the underlying model. Test your Skill with all the models you plan to use it with.", "What works perfectly for Opus might need more detail for Haiku." — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) (하위 조사의 문서 인용)
- 모델 이전 안내: "Review your prompts against Prompting Claude Haiku 5.5." 같은 글이 토크나이저 변화로 같은 입력이 Haiku 4.5 보다 약 30% 더 많은 토큰이 된다고 적는다. — [Haiku 5.5 migration guide](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide) (하위 조사의 문서 인용)
- 모델 출시를 회귀 시험의 계기로 든다: "Catch regressions when you change the plugin or a new model is released." — [Plugin evals](https://code.claude.com/docs/en/plugins/plugin-evals.md) (하위 조사의 문서 인용)
- Boris Cherny 가 2026-07-08 에 `/checkup` 을 알렸다: "1. Clean up unused skills/MCPs/plugins and save context 2. Dedup your local CLAUDE.md against the checked in CLAUDE.md 3. Break up root CLAUDE.md into nested CLAUDE.md's + skills 4. Turn off slow hooks ... /checkup confirms with you before making any changes." — [X 게시물](https://x.com/bcherny/status/2074997570317779038) (검색 결과에 실린 게시물 본문. 날짜는 검색 요약에서 왔다)
- `/checkup` 과 `/doctor` 의 관계는 출처마다 다르다. 한 댓글은 `/checkup` 이 `/doctor(checkup)` 으로 표시된다고 했고, 다른 댓글은 "Unrecognized command" 를 보고했다. — [Threads 게시물](https://www.threads.com/@boris_cherny/post/DajNgi_EXbe/new-in-claude-code-checkup-run-checkup-to-clean-up-unused-skills-mc-ps-plugins/?hl=en) (검색 요약)
- 반대 방향의 관찰: 한 블로그는 작은 모델에서는 짧은 프롬프트가 통하지 않을 수 있다고 시험했다. — [Antigma, 2026-07-25](https://antigma.ai/blog/2026/07/25/short-prompt-small-models) (제목만 확인, 본문 미확인)

### Inferences
- 카드의 낡음은 두 종류다. (a) 사실이 바뀐 것(기능 이름, 명령, 한도)과 (b) 모델이 좋아져서 규칙이 불필요하거나 해로워진 것이다. `half_life` 와 `review_by` 는 (a)만 잡는다. (b)는 날짜가 아니라 모델 출시가 계기이므로, "주력 모델이 바뀌면 전체 재검토" 라는 사건 기반 규칙이 따로 필요하다.
- Anthropic 글의 4개 "Then/Now" 쌍(규칙→판단, 예시→인터페이스 설계, 전부 앞에→점진적 공개, 과한 제약→가벼운 안내)은 카드 재검토용 체크리스트로 바로 쓸 수 있다. "이 카드는 규칙을 더하라고 하는가, 예시를 넣으라고 하는가" 를 묻는다.
- 카드에 "어느 모델 세대에서 관찰된 원칙인가" 를 적는 칸이 없으면 (b)를 걸러 낼 수 없다. 원천 게시일로 대신 추정할 수는 있다.
- Anthropic 자신도 충돌을 평가 점수가 아니라 내부 사용 기록을 읽어서 찾았다. 혼자 쓰는 규모에서도 기록 읽기가 1차 수단이다(5번 질문).

### Gaps
- "skills written for older models can degrade output" 라는 문장은 1차 출처에서 찾지 못했다. 가장 가까운 것은 "overconstraining", "examples actually constrains", 그리고 `/doctor prompt-audit` 의 "instructions written for older models" 다.
- 팀이 모델 교체 때 지시문을 다시 시험하는 공개 절차는 찾지 못했다. Anthropic 글은 `/doctor` 실행과 "try simplifying" 만 권한다.
- `/doctor prompt-audit` 이 프로젝트의 `cards/` 같은 임의 markdown 폴더도 검사하는지, CLAUDE.md·rules·skill 만 보는지는 확인하지 못했다.
- Claude Code best-practices 문서는 하위 조사에서 본문이 잘려 대부분 확인하지 못했다.
- 80% 삭감의 평가 세트, 과제 수, 반복 수는 공개되지 않았다.

## 3. 손이 덜 가는 자동 A/B

### Takeaway
쌍 비교는 사람 없이 돌릴 수 있다. 다만 판정 모델의 순서 편향과 자기 선호 때문에 자동 판정은 "사람이 볼 것을 추리는 선별" 로 쓰고 최종 기록은 사람이 30초 안에 확정하는 구조가 근거와 맞는다.

### Cited Findings
실행 수단 (하위 조사가 공식 문서를 읽고 인용한 것)
- headless 격리: `--bare` 는 "skipping auto-discovery of your hooks, skills, custom commands, subagents, MCP servers, auto memory, and CLAUDE.md." 조건이 있다. `ANTHROPIC_API_KEY` 가 필요하고 "bare mode doesn't use your subscription login." 문서는 "--bare is the recommended mode for scripted and SDK calls... and will become the default for -p in a future release." 라고 한다. — [Headless](https://code.claude.com/docs/en/headless.md)
- 비용 기록: `--output-format json` 은 "the response payload includes `total_cost_usd` and a per-model cost breakdown." 숫자는 "client-side estimates" 다. `--max-budget-usd` 로 상한을 둔다. 무인 실행용으로 `--permission-prompts none`(v2.1.259 이상)과 `--allowedTools` 가 있다. — [Headless](https://code.claude.com/docs/en/headless.md)
- 클라우드 예약 작업(routines): research preview 이고 "available on Pro, Max, Ultra, Team, and Enterprise plans." 실행마다 저장소를 새로 clone 하고 로컬 파일은 못 본다. 최소 간격은 1시간이고, 계정당 시간당 예약 실행 100회 한도가 있으며, 사용량은 구독에서 빠진다. — [Routines](https://code.claude.com/docs/en/routines.md)
- 데스크톱 예약 작업: 로컬 폴더에서 돈다. "Tasks only run while the desktop app is running and your computer is awake." 놓친 실행은 최근 7일 안에서 "exactly one catch-up run" 이다. 격리된 git worktree 에서 돌리는 옵션이 있다. — [Desktop scheduled tasks](https://code.claude.com/docs/en/desktop-scheduled-tasks.md)
- `/loop`: 세션 안에서만 돈다. "Tasks only fire while Claude Code is running and idle." 반복 작업은 만든 지 30일 뒤 만료된다. — [Scheduled tasks](https://code.claude.com/docs/en/scheduled-tasks.md)
- GitHub Actions: `on: schedule: - cron:` 예시가 있다. "GitHub runs scheduled workflows only from the default branch and, in public repositories, disables the schedule after 60 days without repository activity." 비용은 Actions 분과 API 토큰(또는 구독 OAuth 토큰)이다. — [GitHub Actions](https://code.claude.com/docs/en/github-actions.md)
- subagent: "Each subagent runs in its own context window... It doesn't see your conversation history." `isolation: worktree` 는 "run the subagent in a temporary git worktree" 다. 요청은 "count toward the same usage limits." — [Subagents](https://code.claude.com/docs/en/sub-agents.md)
- skill-creator 는 과제마다 있음·없음 subagent 를 한 턴에 동시에 띄우고, 가려서 비교하는 comparator 를 둔다(요약, 원문 미인용). — [skill-creator SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md)

판정의 함정
- 자동 판정은 사람 판정과 맞춰야 한다: "LLM-as-judge graders should be closely calibrated with human experts". — [Demystifying evals, 2026-01-09](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- 순서 편향은 우연이 아니고 방향이 과제마다 다르다. 순서를 바꿔 다시 판정해 일관성을 본다. — [arXiv:2406.07791](https://arxiv.org/abs/2406.07791) (검색 요약)
- 자기 선호는 보고되었지만 크기에 대해 논쟁이 있다. — [arXiv:2404.13076](https://arxiv.org/abs/2404.13076); [arXiv:2601.22548](https://arxiv.org/abs/2601.22548)
- 쌍 비교는 같은 과제에서의 차이를 보므로 분산이 줄어든다. — [arXiv:2411.00640](https://arxiv.org/abs/2411.00640) (검색 요약)
- 비용 감각: promptfoo 가이드의 예시는 에이전트 실행 1건에 $0.10~0.30, 30~120초다. — [Evaluate coding agents](https://www.promptfoo.dev/docs/guides/evaluate-coding-agents/)
- 반복 수: promptfoo 는 `--repeat 3` 을 권한다. — [Evaluate coding agents](https://www.promptfoo.dev/docs/guides/evaluate-coding-agents/)

### Inferences
- 마찰의 원인은 "두 세션을 열고, 둘을 읽고, 한 줄을 쓴다" 는 3단계다. 자동화가 앞의 두 단계를 없애면 사람에게는 "판정 요약을 읽고 동의/반대" 만 남는다.
- 실제 업무 과제로 A/B 를 돌리면 부작용(커밋, 파일 수정)이 두 번 일어난다. 계획·초안처럼 읽기 전용 산출물을 내는 과제만 자동 A/B 대상으로 삼거나, 각 조건을 별도 worktree 에서 돌려야 한다.
- 판정 세션은 어느 쪽이 카드 프롬프트인지 몰라야 한다. 프롬프트 자체를 판정 모델에게 보여 주지 않고 산출물만 보여 주는 것이 가장 간단한 눈가림이다.
- 승패 한 줄보다 "카드 프롬프트가 더 나았던 구체적 차이 1개 / 맨 프롬프트가 더 나았던 차이 1개" 를 기록하게 하면 카드 수정 재료가 된다.
- 마찰이 가장 작은 경로는 세션을 떠나지 않는 것이다. /ref 가 두 프롬프트를 낸 직후, 같은 세션에서 새 컨텍스트의 subagent 2개(worktree 격리)를 띄우고 세 번째 subagent 가 가려진 산출물을 판정하게 하면, 사용자는 요약에 한 번 답하면 된다. skill-creator 가 같은 구조를 쓴다.
- subagent 방식은 부모 세션의 CLAUDE.md 와 skill 이 양쪽에 똑같이 실리므로 "카드 프롬프트의 추가 효과" 만 잰다. 깨끗한 기준선이 필요하면 `claude -p --bare` 나 `claude plugin eval` 의 격리 실행을 써야 하고, `--bare` 는 구독이 아니라 API 키 과금이다.
- 예약 수단의 선택: 로컬 기록이나 `raw/` 가 필요한 일은 데스크톱 예약 작업(컴퓨터가 켜져 있어야 함), git 에 있는 것만으로 되는 일은 클라우드 예약 작업이나 GitHub Actions 다. `raw/` 는 git 에서 제외되므로 클라우드 실행은 원천 대조 검증을 못 한다.
- 고정 과제 세트의 회귀 시험(월 1회나 모델 출시 때)과 실제 업무 중의 즉석 A/B 는 다른 질문에 답한다. 앞의 것은 "모델이 바뀌어도 /ref 가 이득인가", 뒤의 것은 "이 과제 유형에서 이득인가" 다.

### Gaps
- `claude -p` 의 `--setting-sources` 와 `--max-turns` 는 headless 문서에서 확인하지 못했다(`--max-turns` 는 GitHub Actions 의 `claude_args` 예시에만 나온다).
- 클라우드 예약 작업의 실행당 가격은 문서에 없다. 구독 사용량에서 빠진다는 것만 확인했다.
- Claude 5 세대 모델을 판정 모델로 쓸 때의 자기 선호 실측치는 찾지 못했다.

## 4. 수집 자동화

### Takeaway
Anthropic 은 공식 RSS 를 내지 않지만, GitHub 의 Atom 피드와 YouTube 채널 피드, CHANGELOG 원문은 인증 없이 읽힌다(2026-12-04 에 직접 확인). X 계정은 무료로 안정적으로 긁을 방법을 찾지 못했다. 혼자 유지할 수 있는 수준은 "피드 수집은 스크립트, 선별은 예약 에이전트, 채택은 사람" 이다.

### Cited Findings
- 2026-12-04 에 직접 요청해 확인한 응답:
  - `https://github.com/anthropics/claude-code/releases.atom` → 200, Atom — [링크](https://github.com/anthropics/claude-code/releases.atom)
  - `https://github.com/anthropics/skills/commits/main.atom` → 200, Atom — [링크](https://github.com/anthropics/skills/commits/main.atom)
  - `https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md` → 200, 맨 위 버전 2.1.336 — [링크](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md)
  - `https://www.youtube.com/feeds/videos.xml?channel_id=UCrDwWp7EBBv4NwvScIpBDOA` (Anthropic 채널) → 200, 항목 15개 — [링크](https://www.youtube.com/feeds/videos.xml?channel_id=UCrDwWp7EBBv4NwvScIpBDOA)
  - `https://status.claude.com/history.rss` → 200 — [링크](https://status.claude.com/history.rss)
  - `https://www.anthropic.com/rss.xml`, `https://www.anthropic.com/news/rss.xml` → 404 — [링크](https://www.anthropic.com/news/rss.xml)
  - `https://simonwillison.net/atom/everything/` → 200, Atom — [링크](https://simonwillison.net/atom/everything/)
- 비공식 피드: Anthropic 엔지니어링 블로그용(GitHub Action 이 매시간 갱신)과 claude.com/blog 용(매일 06:00 UTC, 최근 20건 전문)이 있다. 둘 다 개인이 유지한다. — [conoro/anthropic-engineering-rss-feed](https://github.com/conoro/anthropic-engineering-rss-feed); [tim-hilde/anthropic-rss](https://github.com/tim-hilde/anthropic-rss) (검색 요약)
- Dreams(연구 미리보기, 2026-05-06 발표): "A dream reads an existing memory store alongside past session transcripts, then produces a new, reorganized memory store: duplicates merged, stale or contradicted entries replaced with the latest value, and new insights surfaced." — [Dreams 문서](https://platform.claude.com/docs/en/managed-agents/dreams) (1차)
- Dreams 는 원본을 건드리지 않는다: "The input store is never modified, so you can review the output and discard it if you don't like the result." 입력은 memory store 1개와 세션 1~100개다. — [Dreams 문서](https://platform.claude.com/docs/en/managed-agents/dreams)
- Dreams 의 조건: 접근 신청이 필요한 research preview 이고, beta 헤더 `dreaming-2026-04-21` 이 필요하며, "billed at standard API token rates", "Cost scales roughly linearly with the number and length of input sessions", 실행 시간은 "minutes to a few hours" 다. — [Dreams 문서](https://platform.claude.com/docs/en/managed-agents/dreams)
- 직접 만드는 방법: 문서가 Cookbook 의 "Dreaming with a dynamic workflow" 를 안내한다. "You decide when it runs, which transcripts it reads, and what it does with them." — [Dreams 문서](https://platform.claude.com/docs/en/managed-agents/dreams)
- 위험: 기록에는 에이전트가 쓰지 않은 내용이 많은데 자동 기록기가 그것을 읽는다는 지적이 있다. — [The New Stack](https://thenewstack.io/anthropic-agent-memory-dreaming/) (검색 요약)

### Inferences
- Dreams 의 설계 3가지가 카드 라이브러리에 그대로 옮겨진다. (1) 정리 작업은 원본을 고치지 않고 새 사본(브랜치나 PR)을 낸다. (2) 사람이 검토하고 버릴 수 있다. (3) 작은 묶음으로 시작한다. Dreams API 자체는 Managed Agents 세션과 memory store 가 전제라서 git 의 markdown 카드에는 맞지 않고, 접근 신청과 API 과금이 필요하다.
- 계획된 "GitHub Actions 일일 수집기" 는 피드 5~10개를 읽어 새 항목의 제목·링크·날짜만 inbox 파일에 더하는 수준이면 LLM 없이 무료로 돈다. LLM 이 필요한 단계는 "이 항목이 기존 카드와 겹치는가, 반박하는가, 새 원칙인가" 의 선별뿐이다.
- 수집량이 처리량을 넘으면 inbox 가 새 레거시가 된다. inbox 항목에도 만료(예: 30일 지나면 자동 삭제)를 두고, 추적 대상 목록에 상한을 둔다.
- 웹에서 가져온 글은 지시가 아니라 자료로 다뤄야 한다. 선별 에이전트에게 쓰기 권한을 inbox 파일로만 준다.

### Gaps
- X 계정을 무료로 안정적으로 수집하는 공식 방법은 조사하지 못했다. 사람 계정(Boris Cherny, Thariq Shihipar)의 글은 X 가 1차 출처인 경우가 많다.
- 비공식 RSS 두 저장소가 2026년 12월에도 갱신되는지는 직접 확인하지 않았다.
- Anthropic 문서(platform.claude.com, code.claude.com)의 변경 피드가 있는지는 확인하지 못했다.

## 5. 자기 세션 기록을 신호로 쓰기

### Takeaway
Anthropic 자신이 지시문 충돌을 사용 기록을 읽어서 찾았고, 평가 글도 기록 검토를 상시 실천으로 둔다. 수동 A/B 가 5주 동안 0건이었다면, 이미 쌓이는 기록에서 "카드 프롬프트를 쓴 세션에서 사용자가 몇 번 고쳐 말했는가" 를 뽑는 쪽이 마찰이 0 인 대안이다.

### Cited Findings
- "when we read transcripts of our own internal usage of Claude Code, we see several conflicting messages in a single request". — [Thariq Shihipar, 2026-07-24](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/)
- "User feedback and transcript review are ongoing practices to fill the gaps". — [Demystifying evals, 2026-01-09](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- "20-50 simple tasks drawn from real failures is a great start." — [같은 글](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- Dreams 는 과거 세션 기록에서 "patterns and insights" 를 뽑아 기억 저장소에 합치는 공식 사례다. — [Dreams 문서](https://platform.claude.com/docs/en/managed-agents/dreams)
- `/checkup` 은 쓰지 않는 skill·MCP·plugin 을 찾아 정리한다. 사용 여부를 기록에서 판단하는 공식 기능의 예다. — [Boris Cherny, 2026-07-08](https://x.com/bcherny/status/2074997570317779038)

Claude Code 의 기록과 계측 (하위 조사가 공식 문서를 읽고 인용한 것)
- `/insights`: "analyzes your recent sessions on this machine and writes an HTML report... A single run analyzes up to 200 sessions it hasn't seen before." 결과는 `~/.claude/usage-data/report.html` 에 쓴다. — [Costs](https://code.claude.com/docs/en/costs.md#analyze-your-usage-patterns)
- 기록 위치와 보존: `projects/<project>/<session>.jsonl`, subagent 는 `<session>/subagents/` 아래다. 보존 기간 `cleanupPeriodDays` 는 "The default is 30 days and the minimum is 1". 기록은 "not encrypted at rest" 다. JSONL 스키마는 문서화되어 있지 않다. — [Claude directory](https://code.claude.com/docs/en/claude-directory.md)
- `/fewer-permission-prompts`: "Scan your transcripts for common read-only Bash and MCP tool calls, then add a prioritized allowlist to project `.claude/settings.json`." 기록을 훑어 설정을 고치는 내장 선례다. — [Commands](https://code.claude.com/docs/en/commands.md)
- `/skill-doctor`: skill 별 컨텍스트 비용과 사용 빈도, 한 번도 불리지 않은 skill 을 보여 준다. — [Skills](https://code.claude.com/docs/en/skills.md)
- `/usage`: 사용량을 skill, subagent, plugin, MCP 서버별로 나눠 보여 준다. — [Costs](https://code.claude.com/docs/en/costs.md#plan-usage-breakdown)
- hook: `InstructionsLoaded`("When a CLAUDE.md or `.claude/rules/*.md` file is loaded into context"), `UserPromptSubmit`, `UserPromptExpansion`(사용자가 부른 skill 만), `PostToolUse`(도구 이름으로 매칭), `SessionEnd` 가 있다. `PostToolUse` 에 `Skill` 매처를 거는 예시는 문서에 없다. — [Hooks](https://code.claude.com/docs/en/hooks.md)
- OpenTelemetry: 비용·토큰 계수기와 `api_request` 이벤트에 `skill.name` 속성이 붙는다(v2.1.273 이상에서 실제 이름). skill 활성화 전용 이벤트는 없다. — [Monitoring usage](https://code.claude.com/docs/en/monitoring-usage.md)

### Inferences
- 기록에서 뽑을 수 있는 신호 3가지: (1) 어떤 카드가 /ref 추천에 들어갔는가(사용 빈도), (2) 추천 프롬프트로 시작한 세션에서 사용자가 교정한 횟수("아니", "다시", 되돌리기), (3) 한 번도 추천되지 않은 카드. (3)은 폐기 후보이고 (2)는 수정 후보다.
- 교정 횟수는 대조군이 없는 관찰 자료다. 과제 난이도가 섞이므로 "이 카드가 도움이 된다" 를 증명하지 못한다. 쓸 수 있는 결론은 "이 카드는 3개월 동안 한 번도 쓰이지 않았다" 와 "이 카드가 들어간 세션에서 같은 교정이 반복된다" 두 가지다.
- /ref 가 추천할 때 사용한 카드 ID 를 log.md 에 자동으로 한 줄 남기면, 기록 파일을 파싱하지 않고도 (1)과 (3)을 얻는다. compare 줄과 달리 사람 손이 필요 없다.

- 기록의 기본 보존 기간이 30일이다. 분기 단위로 카드 사용을 보려면 `cleanupPeriodDays` 를 늘리거나, 지워지기 전에 요약을 git 에 남겨야 한다. /ref 가 log.md 에 직접 쓰는 방식은 이 제약을 받지 않는다.
- 내장 도구는 skill 단위까지만 센다. `/skill-doctor` 는 /ref 가 불린 횟수는 알려 주지만 어느 카드가 쓰였는지는 모른다. 카드 단위 계측은 /ref 가 스스로 남겨야 한다.
- OpenTelemetry 는 수집기와 저장소를 따로 돌려야 하므로 혼자 쓰는 규모에는 과하다. log.md 한 줄이나 hook 으로 파일에 덧붙이는 것으로 충분하다.

### Gaps
- 기록 JSONL 의 스키마는 공식 문서에 없다. 파서를 만들면 버전이 바뀔 때 깨질 수 있다.
- `/insights` 보고서가 교정 횟수나 skill 별 결과를 담는지는 확인하지 못했다.
- `PostToolUse` 로 Skill 도구 호출을 잡을 수 있는지는 문서에서 확인되지 않았다.
- 교정 횟수를 지침 품질의 지표로 쓴 공개 사례나 그 타당성 검증은 찾지 못했다.

## 6. 문서·지식베이스의 폐기 정책 중 카드에 맞는 것

### Takeaway
카드의 `review_by` 와 `status` 에 그대로 맞는 관행은 3가지다. ADR 의 "지우지 않고 superseded 로 표시하고 후속 문서를 가리킨다", 내용 종류별 검토 주기, 그리고 "검토 도장은 실제로 다시 확인한 때만 갱신한다" 다.

### Cited Findings
- ADR: "If a later ADR changes or reverses a decision, it may be marked as \"deprecated\" or \"superseded\"", "If a decision is reversed, we will keep the old one around, but mark it as superseded.", "The whole document should be one or two pages long." — [Michael Nygard, Documenting Architecture Decisions, 2011-11-15](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) (1차)
- 검토 도장: `last-reviewed:` 는 "bumped only by a review that actually re-verified the page, never by an unrelated edit passing through." — [Optimism docs curation policy](https://docs.optimism.io/op-stack/contribute/curation-policy) (1차, 게시일 표시 없음)
- 종류별 주기: 해결 가이드·비교 페이지·프롬프트 모음은 90일, 길잡이·목차 페이지는 180일마다 훑는다. 매번 주기 대비 가장 오래된 것을 고른다. — [같은 정책](https://docs.optimism.io/op-stack/contribute/curation-policy)
- 기한이 지난 문서: "unverified curation is treated as a defect: it goes to the front of the next sweep." 틀렸다고 보지 않고 "미확인" 으로 본다. — [같은 정책](https://docs.optimism.io/op-stack/contribute/curation-policy)
- 죽은 항목: "removed or replaced in that sweep's change", 경고를 붙여 그대로 두지 않는다. 확인할 수 없게 된 페이지는 "removed from the nav and redirected". — [같은 정책](https://docs.optimism.io/op-stack/contribute/curation-policy)
- 입구 조건: 주기를 지킬 수 없는 새 페이지는 "should not ship as a curated page". 자동화가 훑지만 "a human still owns every merge". — [같은 정책](https://docs.optimism.io/op-stack/contribute/curation-policy)
- 지표: 문서 신선도는 정책 기간 안에 검토된 활성 문서의 비율이며, 자동 수정은 검토의 증거가 아니다. — [Metabase, documentation freshness](https://www.metabase.com/metrics/documentation-freshness) (검색 요약)
- 주기 예: 변동이 큰 내용 30일, 중간 90일, 오래가는 내용 180일. — [Docsie glossary](https://www.docsie.io/blog/glossary/doc-verification-freshness-tracking/) (검색 요약, 업체 글)
- CI 검사: Microsoft 의 한 저장소 정책은 마지막 갱신에서 90일이 넘은 markdown 을 검사에서 실패시킨다. — [microsoft hve-core documentation maintenance](https://microsoft.github.io/hve-core/docs/contributing/documentation-maintenance) (검색 요약)

### Inferences
- 현재 `half_life` (short 3개월, medium/long 12개월)는 Optimism 의 90일/180일보다 길다. AI 사용법은 변동이 큰 내용에 속하므로 medium 을 6개월로 줄일 근거가 된다. 다만 44장을 혼자 훑는 양을 먼저 계산해야 한다. 3개월 주기면 한 주에 3~4장이다.
- `deprecated` 하나로는 두 경우가 구분되지 않는다. "더 나은 카드로 대체됨(superseded_by: 카드 ID)" 과 "모델이 좋아져 필요 없어짐(retired, 이유 한 줄)" 을 나누면, 폐기 기록이 2번 질문의 "낡음 (b)" 증거로 쌓인다.
- ADR 은 옛 문서를 남기지만 Optimism 정책은 죽은 항목을 치운다. 카드에는 둘을 합치는 것이 맞다. 파일은 git 에 남기고(ADR), `index.md` 와 /ref 추천 대상에서는 뺀다(Optimism 의 "removed from the nav").
- "docs as tests" 에 해당하는 것은 카드마다 "이 카드가 틀렸다면 무엇이 관찰되는가" 한 줄을 두는 것이다. 그 줄이 1번 질문의 판정 기준(rubric)이 된다. 이 대응은 추론이고 출처가 없다.
- 입구 조건 규칙은 수집에도 적용된다. 검토 주기를 감당할 수 없으면 카드를 더하지 않는다. 카드 수 상한(예: 활성 50장)을 두면 새 카드를 넣을 때 폐기가 강제된다.

### Gaps
- "docs as tests" 라는 이름의 1차 출처(예: Manny Silva 의 책·Doc Detective)는 이번에 읽지 못했다.
- 개인 지식베이스(혼자 쓰는 Zettelkasten 류)에서 폐기 정책의 효과를 측정한 자료는 찾지 못했다.
- 프롬프트·지침 라이브러리에 특화된 공개 폐기 정책은 Optimism 의 "prompt libraries 90일" 한 줄 외에 찾지 못했다.
