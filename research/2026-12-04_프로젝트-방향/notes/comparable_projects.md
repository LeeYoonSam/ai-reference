# 비교 대상 프로젝트 조사: "AI 에이전트와 일하는 방법" 을 묶어 배포하는 공개 프로젝트 (2026-12-04 기준)

조사 방법을 먼저 적는다.

- 저장소 수치(스타, 포크, 열린 이슈, 생성일, 마지막 push)는 모두 2026-12-04 에 GitHub 공개 API(`api.github.com/repos/<owner>/<repo>`)에서 읽은 값이다. 아래에서 "API 조회" 라고 적는다.
- README, SKILL.md, RELEASE-NOTES 인용은 같은 날 `raw.githubusercontent.com` 의 main 브랜치에서 읽은 원문이다.
- "검색 요약" 이라고 적은 항목은 원문을 직접 열지 않고 검색 결과 요약만 본 것이다. 보고서에 쓸 때는 신뢰도를 한 단계 낮춰야 한다.
- 커뮤니티 의견은 "커뮤니티 의견" 이라고 표시했다.

## 1. 스킬·플러그인 묶음: 구조, 설치, 크기, 갱신 주기, 모델 업그레이드 대응, 폐기

### Takeaway
2026년 말의 대표 묶음은 모두 "마켓플레이스에서 한 줄로 설치하는 플러그인 + SKILL.md 폴더" 형태로 수렴했고, 여러 하니스(Claude Code, Codex, Cursor 등)를 동시에 지원한다. 모델이 좋아질수록 스킬을 줄이고 지우는 움직임이 릴리스 노트에 명시적으로 나타나며(superpowers, gstack, compound-engineering), 스킬 수를 늘리는 쪽(wshobson/agents, ECC)과 뚜렷이 갈린다.

### Cited Findings

**수치 표 (2026-12-04 API 조회)**

| 저장소 | 스타 | 포크 | 열린 이슈 | 생성일 | 마지막 push | 라이선스 |
|---|---:|---:|---:|---|---|---|
| obra/superpowers | 332,277 | 29,731 | 389 | 2025-10-09 | 2026-11-28 | MIT |
| affaan-m/ECC (구 everything-claude-code) | 315,975 | 미확인 | 미확인 | 2026-01-18 | 2026-12-01 | 미확인 |
| anthropics/skills | 204,059 | 23,885 | 1,599 | 2025-09-22 | 2026-12-03 | 표시 없음 |
| github/spec-kit | 153,692 | 13,816 | 261 | 2025-08-21 | 2026-12-03 | MIT |
| garrytan/gstack | 143,388 | 21,189 | 50 | 2026-03-11 | 2026-12-04 | MIT |
| anthropics/claude-plugins-official | 49,087 | 5,194 | 1,353 | 2025-11-20 | 2026-12-03 | Apache-2.0 |
| wshobson/agents | 43,197 | 4,577 | 13 | 2025-07-24 | 2026-12-02 | MIT |
| vercel-labs/skills (`npx skills`) | 42,225 | 3,764 | 812 | 2026-01-14 | 2026-12-04 | MIT |
| EveryInc/compound-engineering-plugin | 26,330 | 2,056 | 92 | 2025-10-09 | 2026-12-04 | MIT |
| cursor/plugins (pstack 포함) | 21,380 | 2,532 | 747 | 2026-01-23 | 2026-12-04 | 표시 없음 |

출처는 각 저장소다: [obra/superpowers](https://github.com/obra/superpowers), [affaan-m/ECC](https://github.com/affaan-m/ECC), [anthropics/skills](https://github.com/anthropics/skills), [github/spec-kit](https://github.com/github/spec-kit), [garrytan/gstack](https://github.com/garrytan/gstack), [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official), [wshobson/agents](https://github.com/wshobson/agents), [vercel-labs/skills](https://github.com/vercel-labs/skills), [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin), [cursor/plugins](https://github.com/cursor/plugins).

**obra/superpowers**

- 스킬은 15개다(2026-12-04 `skills/` 폴더 목록): brainstorming, diagnosing-superpowers, dispatching-parallel-agents, executing-plans, finishing-a-development-branch, receiving-code-review, requesting-code-review, subagent-driven-development, systematic-debugging, test-driven-development, using-git-worktrees, using-superpowers, verification-before-completion, writing-plans, writing-skills — [skills 폴더](https://github.com/obra/superpowers/tree/main/skills)
- 자기 소개는 "a complete software development methodology for your coding agents" 이고, 워크플로는 "Mandatory workflows, not suggestions." 라고 적는다. 새 스킬 기여는 일반적으로 받지 않는다고 README 가 안내한다 — [README](https://github.com/obra/superpowers)
- 설치 경로는 16개 하니스에 대해 각각 한 줄이다. 예: Claude Code `/plugin install superpowers@claude-plugins-official`, Cursor `/add-plugin superpowers`, Gemini CLI `gemini extensions install https://github.com/obra/superpowers` — [README](https://github.com/obra/superpowers)
- 갱신 주기: 최근 릴리스는 v7.0.2(2026-11-03), v7.0.1(2026-10-21), v7.0.0(2026-10-10), v6.4.2(2026-09-25), v6.4.1(2026-09-19) 다. 대략 2주에서 3주 간격이다 — [Releases](https://github.com/obra/superpowers/releases)
- 모델 업그레이드 대응 1: v6.4.2 는 "Some frontier models, including Opus 5.5, could get overzealous during plan writing and, with certain prompting, would sometimes try to implement the entire project while designing the plan." 라고 적고 writing-plans 를 고쳤다. 결과는 "plans took a quarter of the time and about a third of the tokens" 다 — [RELEASE-NOTES.md](https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md)
- 모델 업그레이드 대응 2: v6.1.0(2026-06-30)은 "Lower Per-Session Token Cost" 가 제목이다. "The `using-superpowers` bootstrap is injected into every session, so its size is paid for constantly." 라고 쓰고, "The verbose action-to-tool tables restated guidance modern agents already follow." 라는 이유로 하니스별 참조 파일을 줄이거나 지웠다 — [RELEASE-NOTES.md](https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md)
- 폐기 사례: v5.1.0(2026-04-30)은 "Removals" 절에서 레거시 슬래시 커맨드 3개와 유일한 named agent(`superpowers:code-reviewer`)를 지웠다. "Integration sections removed from skills — these were a legacy of the time before agents had native skills systems and didn't help with steering." 라고 적었다 — [RELEASE-NOTES.md](https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md)
- 효과가 없던 스킬을 스스로 인정한 사례: v6.4.1 은 "`executing-plans` was a 64-line stub that measured the same as running with no plugin at all. It is rebuilt" 라고 적었다 — [RELEASE-NOTES.md](https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md)
- v6.2.0(2026-07-23)은 11개 스킬에서 "Recap and persuasion prose" (Bottom Line, Key Principles, Real-World Impact, Advantages 절)를 지웠다 — [RELEASE-NOTES.md](https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md)
- 테스트: v6.0.0(2026-06-16)부터 스킬 동작 테스트는 `evals/` 서브모듈의 "drill" 로 옮겼다. drill 은 "runs real Claude Code, Codex, and Gemini sessions and judges them with an LLM" 이다 — [RELEASE-NOTES.md](https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md)

**cursor/plugins 의 pstack (Lauren Tan, poteto)**

- 자기 소개: "these are the same skills i use every day to ship high quality code at Cursor." 와 "the goal is not to maximize loc, in fact it's the opposite. pstack helps you write less, but higher quality code." — [pstack README](https://github.com/cursor/plugins/blob/main/pstack/README.md)
- 설치: Cursor 는 `/add-plugin pstack`, Claude Code 는 `/plugin marketplace add cursor/plugins` 다음 `/plugin install pstack@cursor-plugins` 다. Claude Code 용은 `harness/pstack/` 에 생성된 사본을 설치하고, CI 가 사본이 낡으면 실패한다 — [pstack README](https://github.com/cursor/plugins/blob/main/pstack/README.md)
- 구조: 진입점 스킬 `/poteto-mode` 가 요청을 22개 playbook(investigation, bug fix, perf, hillclimb, feature, refactoring, eval, authoring a skill 등) 중 하나에 맞추고, 나머지 스킬을 필요한 단계에서 부른다. README 는 "that's it. the other skills are situational, and the mode skill uses them for you as needed." 라고 적는다 — [pstack README](https://github.com/cursor/plugins/blob/main/pstack/README.md)
- 확인한 스킬 이름(2026-12-04 트리, 일부): architect, arena, automate-me, benchmark-checklist, blast-radius, correct, create-verification-skill, maintain-verification-skill, create-formal-verification-skill, maintain-formal-verification-skill, figure-it-out, how, in-your-own-words, interrogate, no-comments, poteto-help, poteto-mode. README 와 가이드는 reflect, unslop, statechart, reframe, setup-pstack, technical-writing, tdd, why, swarm 도 언급한다 — [pstack 폴더](https://github.com/cursor/plugins/tree/main/pstack)
- 갱신 주기: `pstack` 경로의 커밋은 API 첫 페이지에서만 100개이고, 그 범위가 2026-09-03 부터 2026-11-30 이다. 최근 커밋 예: "feat(pstack): add Lean 4 proof compilation to /statechart (#1366)" (2026-11-29), "feat(pstack): add /reframe ..." (2026-11-23) — [커밋 기록](https://github.com/cursor/plugins/commits/main/pstack)
- 모델 업그레이드 대응: 모델 배정이 스킬 본문과 분리된 설정이다. README 는 "code delegates ... go to opus 5.5 at xhigh ... the default panel is fable 5.2 / opus 5.5 / gemini 4 neon. `/setup-pstack` changes any of it." 라고 적는다. 2026-11-19 커밋 2개는 Gemini 좌석을 "Gemini 4 Neon" 으로 바꾼 것이고, 2026-11-16 커밋은 "shorter skill texts, worker.md, and Opus-first routing capped at xhigh (#1249)" 다 — [pstack README](https://github.com/cursor/plugins/blob/main/pstack/README.md), [커밋 기록](https://github.com/cursor/plugins/commits/main/pstack)
- "규칙은 맨 마지막 수단" 이라는 서열: `/correct` 는 반복되는 실수를 (1) 구조로 불가능하게, (2) 타입·lint·CI 로 차단, (3) 테스트로 포착, (4) 문서·에이전트 규칙으로 기록 순서로 고친다. 가이드는 "Write it down as a doc or agent rule. Nothing fails when an agent skips a rule, so this comes last." 라고 적는다 — [guide 09 Make it yours](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/09-make-it-yours.md)
- 작게 시작하라는 저자 권고: "Start smaller than you think. You don't need many skills on day one, or even this whole plugin. Prompt plainly, watch where agents fail, and add a skill or a check when the same failure shows up twice." — [guide 09 Make it yours](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/09-make-it-yours.md)

**anthropics/skills**

- 스킬 19개(2026-12-04 `skills/` 폴더): academy-guide, algorithmic-art, brand-guidelines, canvas-design, claude-api, discernment-nudge, doc-coauthoring, docx, frontend-design, internal-comms, mcp-builder, pdf, pptx, skill-creator, slack-gif-creator, theme-factory, web-artifacts-builder, webapp-testing, xlsx — [skills 폴더](https://github.com/anthropics/skills/tree/main/skills)
- 성격은 방법론이 아니라 예시와 참조다. README 는 "These skills are provided for demonstration and educational purposes only." 라고 적는다 — [README](https://github.com/anthropics/skills)
- 설치: `/plugin marketplace add anthropics/skills` 다음 `/plugin install document-skills@anthropic-agent-skills` 또는 `example-skills@anthropic-agent-skills`. Claude.ai 유료 플랜에는 이미 들어 있다 — [README](https://github.com/anthropics/skills)
- 표준 자체는 별도 사이트로 분리됐다: "For information about the Agent Skills standard, see agentskills.io." — [README](https://github.com/anthropics/skills)

**wshobson/agents**

- 크기: "The catalog contains 93 plugins, including 91 local plugins and 2 external entries. The local source contains 199 agents, 185 skills, and 103 commands." — [README](https://github.com/wshobson/agents)
- 구조: Claude Code 플러그인 형식의 Markdown 원본 하나를 쓰고, `tools/adapters/` 가 7개 하니스(Claude Code, Codex CLI, Cursor, OpenCode, Antigravity CLI, GitHub Copilot, Pi) 형식을 생성한다 — [README](https://github.com/wshobson/agents)
- 모델 업그레이드 대응: 에이전트 원본은 `opus`, `sonnet`, `haiku`, `fable`, `inherit` 같은 별칭만 적고, 어댑터가 하니스별 모델로 매핑한다 — [README](https://github.com/wshobson/agents)
- 설치: `/plugin marketplace add wshobson/agents` 다음 `/plugin install python-development@claude-code-workflows` 처럼 플러그인 단위로 고른다 — [README](https://github.com/wshobson/agents)
- 유료 층이 생겼다: "Verified is a paid product from Major7 Apps, founded by this repository's maintainer." — [README](https://github.com/wshobson/agents)

**garrytan/gstack**

- 자기 소개: "gstack tests itself in public against the same model running without it, and deletes the skills that lose." — [README](https://github.com/garrytan/gstack)
- 폐기 사례: "`/investigate` was removed after a controlled eval found no measurable gain, and `/cso` was removed after a plain \"audit this repo for security problems\" request named more real security advisories in three tries." 삭제 목록은 `docs/cut-skills.md` 에 있다고 적는다 — [README](https://github.com/garrytan/gstack)
- 기본 설치 크기: 62개 최상위 스킬 중 Core-10 만 기본 연결한다. "Core-10 currently loads ~2,185 tokens of passive frontmatter at session start ... cutting passive overhead by 74% compared with all 62 shipped top-level skills" — [README](https://github.com/garrytan/gstack)
- 설치: `git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git ~/.claude/skills/gstack && cd ~/.claude/skills/gstack && ./setup`, 또는 플러그인 마켓플레이스 — [README](https://github.com/garrytan/gstack)

**EveryInc/compound-engineering-plugin**

- 스킬 39개, 14개 에이전트 호스트 지원이라고 README 가 적는다. 설치는 `/plugin marketplace add EveryInc/compound-engineering-plugin` 다음 `/plugin install compound-engineering` — [README](https://github.com/EveryInc/compound-engineering-plugin)
- 폐기 방식이 드러난 사례: `ce-compound-refresh` 스킬은 본문이 "Compound Refresh (deprecated)" 이고, 호출하면 "`/ce-compound-refresh` has merged into `/ce-compound` and will go away in an upcoming release. This run continues as normal." 이라는 안내를 앞뒤로 출력한 뒤 새 스킬에 위임한다 — [ce-compound-refresh/SKILL.md](https://github.com/EveryInc/compound-engineering-plugin/blob/main/skills/ce-compound-refresh/SKILL.md)

**Anthropic 공식 문서의 권고**

- "The context window is a public good." 와 "Default assumption: Claude is already very smart. Only add context Claude doesn't already have." — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- "Skills act as additions to models, so effectiveness depends on the underlying model. Test your Skill with all the models you plan to use it with." Opus 에 대해서는 "Does the Skill avoid over-explaining?" 을 점검하라고 한다 — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- 시간에 묶인 정보는 본문에 넣지 말고 "Old patterns" 접힘 절에 두라고 한다. 스킬 자체의 만료일이나 폐기 절차는 이 문서에 없다 — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)

### Inferences
- 2026년 하반기의 공통 방향은 "덜 쓰기" 다. superpowers 는 설득 문구와 도구 매핑 표를 지웠고, pstack 은 "shorter skill texts" 커밋을 냈고, gstack 은 기본 설치를 62개에서 10개로 줄였다. 모델이 이미 따르는 지침을 스킬이 반복하면 비용만 든다는 인식이 유지보수자 쪽에 퍼져 있다.
- 폐기는 두 가지 방식으로 나타난다. (a) 릴리스 노트의 "Removals" 와 삭제 목록 문서(superpowers, gstack), (b) 이름은 남기고 안내문을 출력한 뒤 새 스킬로 넘기는 얇은 껍데기(compound-engineering). 어느 쪽도 스킬 파일 안에 "언제까지 유효" 를 미리 적지는 않는다. 폐기는 사후 판단이다.
- 모델 이름을 본문에서 떼어 내는 것이 표준 기법이 됐다(pstack 의 `/setup-pstack`, wshobson 의 별칭 매핑). ai-reference 의 카드가 특정 모델의 약점을 전제로 쓴 원칙을 담는다면, 같은 분리가 필요하다.
- 이 묶음들은 모두 "에이전트가 실행할 절차" 를 배포한다. ai-reference 처럼 "사람이 위임 프롬프트를 쓸 때 참고할 원칙 + 그 근거 원천" 을 배포하는 것은 표에 없다.

### Gaps
- affaan-m/ECC 는 스타 수와 설명만 확인했다. README, 스킬 수, 폐기 정책은 읽지 않았다.
- github/spec-kit 과 vercel-labs/skills 는 수치만 확인했고 구조는 읽지 않았다.
- anthropics/claude-code 저장소의 `plugins/` 폴더 내용과 anthropics/claude-plugins-official 의 플러그인 수는 확인하지 않았다. 스타 수(각 158,021 과 49,087, API 조회)만 있다 — [anthropics/claude-code](https://github.com/anthropics/claude-code)
- pstack 의 스킬 전체 수는 확인하지 못했다. 트리 출력을 80줄에서 잘랐기 때문이다. `pstack` 경로 커밋도 첫 페이지 100개만 봤다.
- superpowers 의 설치 수(스타가 아닌 실제 설치)는 공개 수치를 찾지 못했다.
- gstack 의 `docs/cut-skills.md` 와 gstack-evals 저장소 원문은 열지 않았다. 위 수치는 README 의 자기 보고다.

## 2. 큐레이션 목록과 프롬프트 라이브러리: 최신성을 어떻게 유지하나, 사용자 흐름은 무엇인가

### Takeaway
목록형 프로젝트는 "자동 검증 봇 + 한 사람의 선별" 로 최신성을 유지하고, 항목의 품질이나 유효 기간은 보증하지 않는다. Fabric 은 268개 패턴을 CLI 로 파이프에 꽂는 흐름으로 가장 오래 살아남았지만, 패턴 품질을 가르는 장치가 없다는 문제를 README 스스로 적고 있다.

### Cited Findings

**수치 (2026-12-04 API 조회)**

| 저장소 | 스타 | 포크 | 열린 이슈 | 생성일 | 마지막 push |
|---|---:|---:|---:|---|---|
| ComposioHQ/awesome-claude-skills | 80,941 | 10,036 | 1,949 | 2025-10-17 | 2026-09-18 |
| hesreallyhim/awesome-claude-code | 59,341 | 5,047 | 1,436 | 2025-04-19 | 2026-12-04 |
| anthropics/claude-cookbooks | 55,631 | 6,785 | 403 | 2023-08-15 | 2026-11-20 |
| danielmiessler/Fabric | 44,844 | 4,383 | 22 | 2024-01-03 | 2026-12-01 |
| github/awesome-copilot | 41,817 | 5,491 | 139 | 2025-06-11 | 2026-12-04 |
| PatrickJS/awesome-cursorrules | 41,208 | 3,567 | 142 | 2024-09-16 | 2026-05-30 |
| VoltAgent/awesome-agent-skills | 37,768 | 4,311 | 44 | 2025-10-28 | 2026-11-29 |

출처: [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills), [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code), [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks), [danielmiessler/Fabric](https://github.com/danielmiessler/Fabric), [github/awesome-copilot](https://github.com/github/awesome-copilot), [PatrickJS/awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules), [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills).

**hesreallyhim/awesome-claude-code**

- 등재 기준: "(i) Be at least 14 days old ... AND show signs of active development ... OR (ii) Have at least 100 stars." 와 "You may not recommend more than one resource at a time." — [CONTRIBUTING.md](https://github.com/hesreallyhim/awesome-claude-code/blob/main/CONTRIBUTING.md)
- 제출은 PR 이 아니라 웹 이슈 폼으로만 받는다. 봇은 형식만 본다: "The bot is a mechanical form-validator, it does not review the quality of the recommended resource." — [CONTRIBUTING.md](https://github.com/hesreallyhim/awesome-claude-code/blob/main/CONTRIBUTING.md)
- 선별은 한 사람의 재량이다: "there is no formal submission/review process at the moment." 와 "the point of an Awesome List is to be *selective*" — [CONTRIBUTING.md](https://github.com/hesreallyhim/awesome-claude-code/blob/main/CONTRIBUTING.md)
- 목록을 통째로 갈아엎은 흔적이 있다: "For initial launch, this list was deliberately selected to be non-overlapping with the previous list. Resources from the previous list will be re-incorporated at a reasonable cadence." — [CONTRIBUTING.md](https://github.com/hesreallyhim/awesome-claude-code/blob/main/CONTRIBUTING.md)
- 자동화: `.github/workflows/` 에 `validate-new-issue.yml`, `handle-resource-submission-commands.yml`, `regenerate-readme.yml`, `update-repo-ticker.yml`, `notify-on-merge.yml` 이 있다(2026-12-04 트리). README 는 템플릿에서 생성된다(`templates/README.template.md`) — [저장소](https://github.com/hesreallyhim/awesome-claude-code)
- README 의 분류(2026-12-04): Start Here, From Anthropic, Documentation·Knowledge & Learning, Agent Orchestration, Skills, Memory & Context Persistence, Observability & Monitoring, Configuration, Testing, Linting, Lists & Collections 등 — [README](https://github.com/hesreallyhim/awesome-claude-code/blob/main/README.md)

**VoltAgent/awesome-agent-skills, ComposioHQ/awesome-claude-skills, PatrickJS/awesome-cursorrules**

- VoltAgent 목록의 저장소 설명은 "A curated collection of 1000+ agent skills from official dev teams and the community, compatible with Claude Code, Codex, Gemini CLI, Cursor, and more" 다 — [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills)
- ComposioHQ 목록은 스타가 80,941 로 가장 많지만 마지막 push 가 2026-09-18 이다. 조회일 기준 약 11주 동안 갱신이 없다 — [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)
- awesome-cursorrules 는 마지막 push 가 2026-05-30 이다. 조회일 기준 약 6개월 동안 갱신이 없다 — [PatrickJS/awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules)

**danielmiessler/Fabric**

- 정의: "`fabric` is an open-source framework for augmenting humans using AI." 재사용 프롬프트를 Pattern 이라 부르고 실제 작업 단위로 정리한다 — [README](https://github.com/danielmiessler/Fabric)
- 크기: `data/patterns/` 아래 패턴 폴더는 268개다(2026-12-04 트리 조회). 최신 릴리스는 v1.4.588(2026-12-01)이다 — [patterns 폴더](https://github.com/danielmiessler/Fabric/tree/main/data/patterns), [Releases](https://github.com/danielmiessler/Fabric/releases)
- 사용자 흐름은 CLI 파이프다: `pbpaste | fabric --pattern summarize`, `yt <url> | fabric -p extract_wisdom` — [README](https://github.com/danielmiessler/Fabric)
- 갱신: `-U, --updatepatterns` 로 내장 패턴을 받는다. 사용자 패턴은 별도 폴더에 두며 "never affected by `fabric --updatepatterns`" 이고 같은 이름이면 사용자 것이 우선한다 — [README](https://github.com/danielmiessler/Fabric)
- 설치 방법이 많다: 설치 스크립트, Homebrew(`brew install fabric-ai`), winget, scoop, AUR, `go install`, Docker — [README](https://github.com/danielmiessler/Fabric)
- 패턴은 역할 문장으로 시작한다. `extract_wisdom/system.md` 의 첫 절은 "# IDENTITY and PURPOSE" 이고 "You extract surprising, insightful, and interesting information from text content." 로 시작한 뒤 "Take a step back and think step-by-step ..." 가 이어진다 — [extract_wisdom/system.md](https://github.com/danielmiessler/Fabric/blob/main/data/patterns/extract_wisdom/system.md)
- 품질 관리 장치는 README 에 없다. README 는 프롬프트의 문제를 "hard to discover new ones, know if they are good or not, and manage different versions" 라고 적는다 — [README](https://github.com/danielmiessler/Fabric)
- 같은 저자의 개인 하니스는 이름이 바뀌었다. `danielmiessler/Personal_AI_Infrastructure` 는 `danielmiessler/LifeOS` 로 리다이렉트된다(스타 20,730, 마지막 push 2026-11-18, API 조회) — [danielmiessler/LifeOS](https://github.com/danielmiessler/LifeOS)

**Anthropic cookbooks 와 quickstarts**

- claude-cookbooks 설명은 "A collection of notebooks/recipes showcasing some fun and effective ways of using Claude." 다 — [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks)
- quickstarts 는 모델·SDK 가 바뀔 때 일괄 갱신 커밋으로 최신성을 유지한다. knowledge-wiki 경로의 커밋: "Run the quickstarts on current SDK and model releases (#506)" (2026-10-06), "Pin the quickstarts to anthropic 2.0, @anthropic-ai/sdk 1.0 and ant 2.0 (#521)" (2026-10-23) — [커밋 기록](https://github.com/anthropics/claude-quickstarts/commits/main/managed-agents/knowledge-wiki)

### Inferences
- 목록형 프로젝트의 최신성은 "링크가 살아 있는가, 저장소가 활동 중인가" 수준이다. 항목 내용이 지금 모델에 여전히 유효한지는 아무도 확인하지 않는다. 스타가 가장 많은 목록(ComposioHQ)이 11주째 멈춰 있다는 점이 그 한계를 보여 준다.
- Fabric 의 패턴 형식(IDENTITY and PURPOSE + "think step-by-step")은 2024년 초 프롬프트 관습이 그대로 남은 것이다. ai-reference 의 "추천 프롬프트에 역할 문장을 넣지 않는다" 는 규칙과 정반대이고, 오래된 지침이 만료 없이 누적될 때 생기는 모습의 실례다.
- Fabric 이 사용자 패턴을 내장 패턴과 물리적으로 분리하고 갱신에서 제외한 설계는, ai-reference 를 일반 도구로 키울 때 "공용 카드 vs 개인 카드" 분리에 그대로 쓸 수 있는 선례다.
- awesome-claude-code 의 유지보수자 글("no formal submission/review process", 제출을 홍보 전략으로 쓰지 말라는 문단)은 목록이 커질수록 홍보성 제출을 막는 데 드는 비용이 커진다는 것을 보여 준다.

### Gaps
- Anthropic 의 "prompt library" 페이지(platform.claude.com 의 프롬프트 모음) 현재 상태는 확인하지 않았다.
- awesome-claude-code 의 항목 수와, 죽은 링크·낡은 저장소를 지우는 명시적 정책은 찾지 못했다. CONTRIBUTING.md 에는 등재 기준만 있다.
- VoltAgent 와 ComposioHQ 목록의 등재 기준과 유지 방식은 README 원문을 읽지 않았다.
- Fabric 패턴의 사용 빈도 분포(268개 중 실제로 쓰이는 수)는 공개 자료를 찾지 못했다.
- github/awesome-copilot 의 구조는 수치만 확인했다.

## 3. 개인 지식·"LLM wiki" 프로젝트: 원천, 정제 노트, 에이전트용 색인을 어떻게 나누나

### Takeaway
Karpathy 의 gist(2026-04-04)가 "raw 원천(읽기 전용) / LLM 이 쓰는 wiki / 스키마 파일 + index.md + log.md" 3층 구조를 표준 어휘로 만들었고, ai-reference 의 `raw/`·`notes/`·`cards/`·`index.md`·`log.md` 는 이 구조와 거의 같다. Anthropic 의 knowledge-wiki 퀵스타트는 같은 생각에 출처 표기와 "wiki 없이 원문 검색" 과의 비용·정확도 비교를 붙였다. gist 댓글에는 wiki 가 답의 원천으로는 원문보다 못하다는 측정 보고가 있다.

### Cited Findings

**Karpathy 의 LLM wiki gist**

- 생성일은 2026-04-04 이고 리비전은 1개다. 스타와 포크는 페이지에 각각 "5,000+" 로만 표시된다(2026-12-04 열람) — [gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- 3층: Raw sources 는 "your curated collection of source documents." 이고 LLM 은 읽기만 한다. Wiki 는 "The LLM owns this layer entirely." 다. Schema 는 "it's what makes the LLM a disciplined wiki maintainer rather than a generic chatbot." 이다 — [gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- 색인과 기록: index.md "is content-oriented. It's a catalog of everything in the wiki." log.md "is chronological. It's an append-only record of what happened and when." — [gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- 작업 3종: Ingest("A single source might touch 10-15 wiki pages."), Query("good answers can be filed back into the wiki as new pages."), Lint("contradictions between pages", "stale claims that newer sources have superseded" 점검) — [gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- 규모 한계를 스스로 적는다: "This works surprisingly well at moderate scale (~100 sources, ~hundreds of pages)." — [gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- gist 는 평가, 페이지 만료, wiki 없이 답하는 경우와의 비교를 다루지 않는다. 스스로 "intentionally abstract" 라고 한다 — [gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- 댓글의 비판(커뮤니티 의견, 읽은 범위는 페이지 앞 100,000자):
  - hallaai 는 문서 QA 벤치마크에서 wiki 만 쓴 경우 0.64, 일반 청크 RAG 0.72, 문서 전체를 컨텍스트에 넣은 경우 0.88 이었다고 보고했다. 정제 과정에서 구체 수치가 빠졌고, wiki 는 탐색 지도로는 잘 작동했다고 한다 — [gist 댓글](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
  - hyunsoo36 는 ingest 비용을 정당화하기 어려웠다고 한다. wiki 에 세부가 없어 에이전트가 결국 raw 를 다시 읽었고, 직접 검색과의 통제 측정을 요청했다 — [gist 댓글](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
  - karlwirth 는 wiki 를 에이전트 기억이 아니라 에이전트를 지휘하는 사람을 위한 문서로 써야 한다고 주장했다. 중요한 결정, 담당자가 있는 열린 질문, 현재 상태만 기록하라는 것이다 — [gist 댓글](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
  - gimalay 는 wiki 가 답보다 지도로 더 잘 작동한다는 데 동의했다. 수치는 원천 파일에 두고 frontmatter 쿼리로 페이지를 찾는다고 한다 — [gist 댓글](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- 파생물: `raw/` + `wiki/`(index.md, log.md) + CLAUDE.md 또는 AGENTS.md 스키마 구조를 그대로 쓰는 저장소가 여럿이다. 예: [ScrapingArt/Karpathy-LLM-Wiki-Stack](https://github.com/ScrapingArt/Karpathy-LLM-Wiki-Stack), [balukosuri/llm-wiki-karpathy](https://github.com/balukosuri/llm-wiki-karpathy), [weij/llm-wiki](https://github.com/weij/llm-wiki) (검색 요약으로만 확인)

**Anthropic knowledge-wiki 퀵스타트 (`anthropics/claude-quickstarts/managed-agents/knowledge-wiki`)**

- 이력: 최초 추가는 2026-08-03 ("Add Managed Agents knowledge-wiki cookbook quickstart (#441)"), 2026-11-06 에 "Knowledge wiki: rebuild the quickstart on a dynamic workflow (#534)" 로 다시 만들었다 — [커밋 기록](https://github.com/anthropics/claude-quickstarts/commits/main/managed-agents/knowledge-wiki)
- 정의와 대상: "A knowledge wiki for agentic retrieval that keeps its sources and its conflicts. For developers whose agents answer repeated questions over a slow-changing set of documents." — [README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/README.md)
- 원천과 충돌을 보존한다: "Provenance sits on every fact, conflicts between documents stay conflicts, and superseded figures stay superseded." 모든 사실에 `[source | as-of]` 표기를 붙인다 — [README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/README.md), [managed-agents README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/README.md)
- wiki 없는 경우와 비교한다: "With the wiki, a small model answers within a point of a larger model that searches the raw documents with no wiki, at about 1/15 of the price per answer, and about 3 points better than it does searching the documents itself." 그리고 "pays for itself after about 240 questions against that larger model." 노트북이 "measures what a question costs with the wiki and without it" 한다. 기준선용 프롬프트 `baseline_system.md` 가 따로 있다 — [README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/README.md)
- 빌드 비용: 기록된 실행(core 등급, 공시 8건, 텍스트 2.8 MB)은 23분, 정가 기준 약 16달러다. 읽는 에이전트는 Claude Haiku 5.5, 리드와 기준선은 Claude Sonnet 5.5 를 썼다 — [README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/README.md)
- 구조: 빌드는 extractor → resolver → analyzer → organizer 로 한 번 돌고, 질문에 답하는 에이전트는 wiki 를 읽기 전용으로 마운트한다 — [README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/README.md)
- 알려진 손실을 적는다: "about 5% of the lines filed to the busiest entity page lose content." 저장소 파일 하나의 상한은 100 KB 다 — [README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/README.md)
- 최신성 유지는 다른 문서에 넘긴다: 노트북이 "points to the dreaming cookbook for keeping the wiki current from your agents' transcripts." — [README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/README.md)

**Dreaming**

- 2026-12-04 기준 `anthropics/claude-quickstarts/managed-agents/` 폴더에는 dreaming 이라는 디렉터리가 없다. 있는 것은 assistant-ui, chat-sdk, copilot-kit-ag-ui, daily-brief, knowledge-wiki, linear, mcp-server-typescript, roadtrip-planner, self-hosted-sandboxes, sentry-autofix, sentry, slack 이다 — [managed-agents 폴더](https://github.com/anthropics/claude-quickstarts/tree/main/managed-agents)
- dreaming 은 쿡북과 플랫폼 문서로 존재한다. 쿡북 제목은 "Dreaming with a dynamic workflow" 다 — [Claude Cookbook](https://platform.claude.com/cookbook/managed-agents-cma-dreaming-with-a-dynamic-workflow) (검색 요약)
- 문서 설명: 메모리 스토어 쓰기는 국소적이고 점진적이어서 세션이 쌓이면 중복, 모순, 낡은 항목이 생기고, dream 이 과거 세션을 돌아보며 메모리를 정리한다. 베타 헤더 `dreaming-2026-04-21` 이 필요하다 — [Dreams 문서](https://platform.claude.com/docs/en/managed-agents/dreams) (검색 요약)
- 발표일은 2026-05-06 이다 — [SiliconANGLE](https://siliconangle.com/2026/05/06/anthropic-letting-claude-agents-dream-dont-sleep-job/) (검색 요약)

**Simon Willison 의 TIL**

- `simonw/til` 은 2020-04-19 에 만들어졌고, 스타 1,472, 포크 120, 마지막 push 2026-10-06 이다(API 조회). 설명은 "Today I Learned" 다 — [simonw/til](https://github.com/simonw/til)
- 주제별 색인 페이지가 공개돼 있다 — [til.simonwillison.net/llms](https://til.simonwillison.net/llms)
- Willison 은 Agent Skills 가 독립 표준으로 옮겨 간 일을 2025-12 에 기록했고, `skills` 태그로 글을 모아 둔다 — [simonwillison.net/tags/skills](https://simonwillison.net/tags/skills) (검색 요약)

### Inferences
- ai-reference 의 폴더 구조는 Karpathy gist 의 3층과 1:1 로 대응한다(`raw/` = raw sources, `notes/`+`cards/` = wiki, `CLAUDE.md`+`DESIGN.md` = schema, `index.md`, `log.md`). 구조 자체는 차별점이 아니다. 차이는 wiki 층을 "원천 1개당 노트 1개" 와 "원칙 1개당 카드 1장" 두 단계로 나눈 것과, 카드에 만료 필드를 둔 것이다.
- gist 댓글의 측정(0.64 vs 0.72 vs 0.88)과 "wiki 는 답이 아니라 지도" 라는 반응은 ai-reference 의 "원천을 보관한다" 와 "카드를 모델에 강제하지 않는다" 원칙을 지지한다. 정제 층은 세부를 잃는다.
- Anthropic 퀵스타트가 "wiki 있음 vs 없음" 을 비용과 점수로 재고 손익분기 질문 수(약 240)까지 적는다는 점은, 지식 묶음 쪽에서도 기준선 비교가 공식 예제 수준으로 올라왔다는 뜻이다. 다만 이것은 빌드 시점의 벤치마크이고, 매 질문마다 사용자에게 두 답을 나란히 보여 주는 것은 아니다.
- 지식 wiki 계열은 "천천히 변하는 문서 묶음" 을 전제한다(Anthropic README 의 "slow-changing"). ai-reference 의 내용(AI 위임 방법)은 모델 세대마다 바뀌는 빠른 주제다. 이 계열에는 내용 자체의 반감기를 다루는 장치가 없고, lint 나 dreaming 이 모순이 생긴 뒤에 정리한다.

### Gaps
- Simon Willison 이 TIL 을 어떻게 구성하고 에이전트에게 읽히는지(폴더 구조, 자동 생성 README, 검색 사이트)는 이번 조사에서 원문으로 확인하지 못했다. 저장소 수치와 색인 페이지 존재만 확인했다. Willison 이 Karpathy 의 LLM wiki 에 대해 쓴 글도 찾지 못했다.
- dreaming 쿡북과 문서는 원문을 열지 않았다. 통합 단계가 메모리를 어떻게 합치는지, 그리고 낡은 항목을 무엇으로 판정하는지는 미확인이다.
- Karpathy gist 댓글은 뒤쪽 약 8,800자를 읽지 않았다. 댓글 작성자의 측정은 재현 자료가 없는 자기 보고다.
- 파생 저장소들의 실제 사용 규모와 지속 여부는 확인하지 않았다.
- Obsidian 기반 개인 지식 프로젝트 등 다른 계열은 조사하지 않았다.

## 4. 자기 개선을 내세우는 개인 에이전트 하니스: 실제로 무엇이 재사용되나

### Takeaway
"학습이 쌓인다" 를 내세우는 프로젝트는 둘로 나뉜다. 세션 관찰을 자동으로 압축해 다음 세션에 색인으로 넣는 쪽(claude-mem, dreaming)과, 사람이 승인한 교훈만 저장소 문서·테스트·lint 로 남기는 쪽(compound-engineering, pstack)이다. 후자는 2026년 말에 "교훈을 문서로 쌓기" 에서 "가장 싼 내구 형태(테스트, lint, 표준)로 바꾸기" 로 옮겨 갔다. 재사용 효과를 수치로 보인 자료는 찾지 못했다.

### Cited Findings

**compound-engineering (Every, Kieran Klaassen)**

- 철학: "Each unit of engineering work should make subsequent units easier -- not harder." 와 "80% is in planning and review, 20% is in execution" — [README](https://github.com/EveryInc/compound-engineering-plugin)
- 재사용 경로: "`/ce-compound` writes learnings that the next `/ce-plan` reads as grounding." 저장 위치 기본값은 `docs/solutions/` 와 `docs/plans/` 이고 `docs_root` 설정으로 옮길 수 있다 — [README](https://github.com/EveryInc/compound-engineering-plugin)
- README 의 재사용 근거는 시연이다: "Run one teaches it. Run two remembers." 한 실행의 교훈이 18일 뒤 계획에 들어간 예를 보여 준다. 측정은 아니다 — [README](https://github.com/EveryInc/compound-engineering-plugin)
- 2026-12-04 의 `ce-compound` 설명은 문서 누적보다 형태 선택을 앞세운다: "Capture a solved problem's lesson in its cheapest durable form, a test or lint rule, a coding standard, or a repo learning, or refresh existing learnings against the codebase." — [ce-compound/SKILL.md](https://github.com/EveryInc/compound-engineering-plugin/blob/main/skills/ce-compound/SKILL.md)
- 한 번에 남기는 양을 제한한다: "at most one added test, added or tightened lint rule ..., or condition in an existing `CODING_STANDARDS.md`, and at most one learning under `<root>/solutions/`." 조건이 안 되면 아무것도 쓰지 않는다: "when no lesson qualifies, nothing is written and the report says why." — [ce-compound/SKILL.md](https://github.com/EveryInc/compound-engineering-plugin/blob/main/skills/ce-compound/SKILL.md)
- 낡은 교훈 처리: "An existing learning that became materially inaccurate or incomplete qualifies because leaving it would mislead. Update that learning instead of creating a duplicate." refresh 는 기존 교훈을 코드베이스와 대조하는 모드이고, 예전의 별도 스킬 `ce-compound-refresh` 는 `ce-compound` 로 합쳐졌다 — [ce-compound/SKILL.md](https://github.com/EveryInc/compound-engineering-plugin/blob/main/skills/ce-compound/SKILL.md), [ce-compound-refresh/SKILL.md](https://github.com/EveryInc/compound-engineering-plugin/blob/main/skills/ce-compound-refresh/SKILL.md)

**pstack 의 `/reflect`, `/correct`, `/automate-me`**

- `/reflect` 는 세션 기록에서 "lessons that would change a future agent's work" 만 남기고 Accepted, Rejected, Backlog 로 나눈 뒤 사람의 승인을 기다린다. 가이드는 "One weird session is an anecdote, not a rule." 이라고 적는다 — [guide 09](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/09-make-it-yours.md)
- `/correct` 는 최근 커밋, revert, 리뷰 댓글에서 실수 유형을 뽑는다. "A class counts once it has happened twice." 그리고 "proves each new check fails on a real past mistake." 에이전트 지침 파일에는 규칙과 그 규칙을 강제하는 장치를 짝지은 표를 유지해 "a rule that nothing enforces shows up as a repeat" 가 드러나게 한다 — [guide 09](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/09-make-it-yours.md)
- `/automate-me` 는 사용자의 최근 대화 기록에서 반복되는 선호를 뽑아 개인 mode 스킬 초안을 만들고 PR 로 연다. 갱신 모드는 "keeps rules you haven't contradicted, revises the ones with new evidence" 다 — [guide 09](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/09-make-it-yours.md)

**claude-mem**

- 스타 121,616, 포크 10,595, 마지막 push 2026-12-03 (API 조회). 설명은 "Persistent Context Across Sessions for Every Agent" 다 — [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem)
- 방식: "Claude-Mem runs a second agent beside it that takes notes while it works. The next session starts with a short index of what matters, and pulls in the details only when it needs them." — [README](https://github.com/thedotmack/claude-mem)
- 재사용 단위는 관찰 기록이다. 검색은 index → timeline → details 3단계이고 결과 하나의 색인 비용을 "~50-100 tokens/result" 라고 적는다. 저장은 `~/.claude-mem/claude-mem.db` (SQLite) 와 Chroma 다 — [README](https://github.com/thedotmack/claude-mem)

**dreaming (Anthropic)**

- 세션이 쌓이며 메모리 스토어에 생긴 중복, 모순, 낡은 항목을 과거 세션을 돌아보며 정리하는 연구 프리뷰 기능이다 — [Dreams 문서](https://platform.claude.com/docs/en/managed-agents/dreams) (검색 요약)
- 통합이 나쁜 습관을 영구 정책으로 굳힐 수 있다는 우려가 해설 글에 있다(커뮤니티 의견, 검색 요약) — [The New Stack](https://thenewstack.io/anthropic-agent-memory-dreaming/)

**자동 생성 지침의 효과에 대한 연구**

- SkillsBench(arXiv 2602.12670): 과제를 스킬 없음, 큐레이션된 스킬, 모델이 스스로 만든 스킬 3조건으로 돌렸다. 큐레이션된 스킬은 평균 통과율을 약 16 퍼센트포인트 올렸고, 스스로 만든 스킬은 평균적으로 이득이 없었다. NeurIPS 2026 포스터 판은 84개 과제, 큐레이션 +16.4pp, 자가 생성 -1.3pp, 악화된 과제 18개로 적는다. arXiv v1 초록은 +16.2pp 와 "16 of 84 tasks" 악화로 적어 판마다 수치가 조금 다르다 — [arXiv 2602.12670](https://arxiv.org/abs/2602.12670), [NeurIPS 2026 poster](https://neurips.cc/virtual/2026/poster/139353) (검색 요약)
- "Evaluating AGENTS.md" (arXiv 2602.11988, 2026-02): "context files tend to reduce task success rates compared to providing no repository context, while also increasing inference cost by over 20%." 초록은 개발자가 쓴 파일은 성공률을 약간 올리는 경향이 있다고 적는다. ICLR 판은 "성공률 감소" 대신 "개선 없음" 으로 표현이 더 약하다 — [arXiv 2602.11988](https://arxiv.org/abs/2602.11988) (검색 요약)

### Inferences
- 실제로 재사용되는 것은 "교훈 문장" 보다 "교훈이 바뀐 형태" 다. compound-engineering 과 pstack 은 둘 다 문서 규칙을 최후 수단으로 내렸다. 이유는 pstack 가이드의 한 문장에 있다: 규칙은 에이전트가 건너뛰어도 아무것도 실패하지 않는다.
- 자동 학습 쪽(claude-mem, dreaming)은 재사용 단위가 "이 프로젝트에서 있었던 일" 이다. ai-reference 의 재사용 단위는 "여러 프로젝트에 걸친 위임 원칙" 이고 근거가 외부 원천이다. 겹치지 않는다.
- SkillsBench 의 "스스로 만든 스킬은 이득이 없다" 와 AGENTS.md 연구의 "LLM 이 생성한 컨텍스트 파일은 성공률을 낮춘다" 는, 자기 개선 하니스의 핵심 약속(에이전트가 자기 지침을 쓴다)에 대한 가장 직접적인 반증 자료다. 사람이 선별하고 승인하는 단계가 효과의 원천이라는 해석과 맞는다. ai-reference 가 카드를 사람이 원천에서 뽑고 등급(tier)을 매기는 방식은 이 결과와 같은 방향이다.
- compound-engineering 의 "한 번에 최대 1개" 와 "조건이 안 되면 아무것도 쓰지 않는다" 는 누적형 시스템이 비대해지는 것을 입력 쪽에서 막는 장치다. ai-reference 에는 카드 수 상한이나 입력 제한이 설계 원칙으로 보이지 않는다.

### Gaps
- compound-engineering 의 교훈이 이후 계획 품질을 실제로 올리는지에 대한 측정 자료는 찾지 못했다. README 에는 시연만 있다.
- Claude Code 의 내장 자동 메모리(CLAUDE.md 자동 갱신, memory 디렉터리)의 현재 동작과 그에 대한 평가는 이번에 조사하지 않았다.
- claude-mem 이 낡은 관찰을 지우거나 가중치를 낮추는 정책은 README 발췌에서 확인하지 못했다.
- LifeOS(구 Personal_AI_Infrastructure)와 ECC 의 "instincts, memory" 기능은 설명 한 줄만 확인했다.
- SkillsBench 와 AGENTS.md 연구는 초록과 검색 요약만 봤다. 과제 구성과 한계는 원문 확인이 필요하다. 한 서베이(arXiv 2602.20867)는 스킬 효과의 정량 근거가 사실상 벤치마크 하나에 의존한다고 지적한다 — [arXiv 2602.20867](https://arxiv.org/pdf/2602.20867) (검색 요약)

## 5. 사용자는 누구이고, 채택 신호와 비판은 무엇을 말하나

### Takeaway
채택 신호(스타)는 "설치 한 줄 + 완결된 방법론" 을 파는 묶음에 몰려 있고, 사용자는 거의 전부 코딩 에이전트를 쓰는 개발자다. 비판은 세 갈래로 모인다: 스킬 수와 길이가 만드는 컨텍스트 비용, 모델이 바뀐 뒤에도 남는 낡은 지침, 근거 없는 역할 프롬프트. 유지보수자들이 2026년 하반기에 스스로 줄이기 시작했다는 점이 비판의 타당성을 뒷받침한다.

### Cited Findings

**사용자 층**

- superpowers 는 코딩 에이전트에 구조화된 개발 방법론을 원하는 개발자를 대상으로 하고, 기업에는 상용 지원을 별도로 안내한다 — [README](https://github.com/obra/superpowers)
- pstack 은 저자 개인의 방식임을 밝힌다: "poteto-mode is one person's style." 과 "fork it. improve it. make it yours." — [guide 09](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/09-make-it-yours.md), [pstack README](https://github.com/cursor/plugins/blob/main/pstack/README.md)
- anthropics/skills 는 문서·디자인·사내 커뮤니케이션 스킬을 포함하고 Claude.ai 유료 플랜에 기본 탑재돼 있어, 비개발자가 쓰는 유일한 대형 묶음이다 — [README](https://github.com/anthropics/skills)
- Fabric 은 터미널 파이프 사용자를 전제한다(`pbpaste | fabric --pattern summarize`) — [README](https://github.com/danielmiessler/Fabric)
- Anthropic knowledge-wiki 는 "developers whose agents answer repeated questions over a slow-changing set of documents" 를 대상으로 하고, 예제는 M&A 실사다 — [README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/README.md)
- Karpathy gist 는 개인 지식 베이스 패턴으로 제시된다 — [gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)

**채택 신호 (2026-12-04 API 조회, 스타 순)**

- obra/superpowers 332,277 / affaan-m/ECC 315,975 / anthropics/skills 204,059 / anthropics/claude-code 158,021 / github/spec-kit 153,692 / garrytan/gstack 143,388 / thedotmack/claude-mem 121,616 / ComposioHQ/awesome-claude-skills 80,941 / hesreallyhim/awesome-claude-code 59,341 / danielmiessler/Fabric 44,844 / wshobson/agents 43,197 / EveryInc/compound-engineering-plugin 26,330 / cursor/plugins 21,380 / simonw/til 1,472 — 출처는 1절과 2절 표의 각 저장소, [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem), [simonw/til](https://github.com/simonw/til)
- 열린 이슈 수는 성격을 가른다. anthropics/skills 1,599, awesome-claude-code 1,436(제출이 이슈로 들어오기 때문), superpowers 389, wshobson/agents 13, Fabric 22 다(API 조회. 이 값은 열린 PR 을 포함한다) — 각 저장소

**비판 1: 컨텍스트 비용과 스킬 비대**

- superpowers 이슈 #832 는 스킬이 호출되면 전체가 컨텍스트에 들어가므로 줄 수가 호출당 토큰 비용에 직결된다고 보고한다. 기여자가 14개 스킬을 약 69% 줄이고 "lean mode" 를 제안했다 — [obra/superpowers#832](https://github.com/obra/superpowers/issues/832) (검색 요약)
- Microsoft 개발자 블로그(Waldek Mastykarz, 2026-06-10): "Fifty skills with descriptions averaging 200 tokens each? That's 10,000 tokens burned before you've asked anything." 와 "The best skill setup is the smallest one that produces lift." 와 "Three well-scoped skills that the agent invokes correctly will outperform 50 that fight for context." 이 글은 주장만 하고 측정은 싣지 않는다 — [Stop skillmaxxing, save your tokens](https://developer.microsoft.com/blog/stop-skillmaxxing-save-your-tokens/)
- 같은 글의 권고: 항상 수동으로 부르는 것은 스킬이 아니라 프롬프트로 바꾸고, 매 세션에 실릴 필요가 없는 스킬은 `disable-model-invocation: true` 를 건다 — [Stop skillmaxxing, save your tokens](https://developer.microsoft.com/blog/stop-skillmaxxing-save-your-tokens/)
- 유지보수자 쪽의 인정: superpowers v6.1.0 "its size is paid for constantly", gstack "cutting passive overhead by 74% compared with all 62 shipped top-level skills" — [RELEASE-NOTES.md](https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md), [gstack README](https://github.com/garrytan/gstack)
- 커뮤니티 글 제목들이 같은 방향이다: "The Skill Hoarding Tax" (DEV), "I Installed 40 Claude Skills. Three Survived." (Towards AI) (커뮤니티 의견, 검색 결과 제목만 확인) — [DEV](https://dev.to/max_quimby/the-skill-hoarding-tax-23po), [Towards AI](https://pub.towardsai.net/i-installed-40-claude-skills-three-survived-29fe64f802ec)
- 반론도 있다. OpenAI 커뮤니티 포럼의 한 사용자는 superpowers 가 컨텍스트를 더 쓰더라도 실수를 줄이고 큰 작업을 정돈해 주면 합리적인 교환이라고 썼다(커뮤니티 의견, 검색 요약) — [OpenAI community](https://community.openai.com/t/how-are-people-managing-context-in-codex/1393098)

**비판 2: 낡은 지침**

- "Your Claude Code skills were written for a different model" (Hashnode)과 "Claude Code skills need maintenance, not just a good first draft" (DEV) 같은 글이 모델 교체 뒤 스킬이 조용히 낡는 문제를 다룬다(커뮤니티 의견, 검색 요약) — [Hashnode](https://hashnode.com/posts/your-claude-code-skills-were-written-for-a-different-model/6ace68dfad9951c3c75bef31), [DEV](https://dev.to/saqueib/claude-code-skills-need-maintenance-not-just-a-good-first-draft-3bae)
- superpowers 가 지운 것들이 실례다: 에이전트에 네이티브 스킬 시스템이 없던 시절의 "Integration sections", 최신 에이전트가 이미 따르는 도구 매핑 표 — [RELEASE-NOTES.md](https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md)
- Karpathy gist 댓글의 "ingest 비용 대비 효용" 비판도 같은 계열이다(커뮤니티 의견) — [gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)

**비판 3: 역할 프롬프트**

- Wharton Generative AI Labs 의 "Prompting Science Report 4: Playing Pretend: Expert Personas Don't Improve Factual Accuracy" (arXiv 2512.05858, 2025-12): 6개 모델을 GPQA Diamond 와 MMLU-Pro 로 시험했고, 페르소나 프롬프트는 페르소나 없는 기준선보다 정확도를 전반적으로 올리지 못했다. 분야가 맞지 않는 전문가 페르소나는 성능을 낮추기도 했다. 범위는 객관식 사실 문제이고 코딩 에이전트 과제는 아니다 — [arXiv 2512.05858](https://arxiv.org/abs/2512.05858), [Wharton GAIL](https://gail.wharton.upenn.edu/research-and-insights/playing-pretend-expert-personas/) (검색 요약)
- 역할 문장이 여전히 널리 배포되는 실례: Fabric 패턴의 "# IDENTITY and PURPOSE", wshobson/agents 의 199개 에이전트, gstack 의 CEO·eng 리뷰 스킬 — [extract_wisdom/system.md](https://github.com/danielmiessler/Fabric/blob/main/data/patterns/extract_wisdom/system.md), [wshobson README](https://github.com/wshobson/agents), [gstack README](https://github.com/garrytan/gstack)
- gstack 은 자기 역할형 리뷰 스킬에 대해 "The plan reviews have not shown a measured gain yet, and the tests so far left them little room to show one" 이라고 적는다 — [gstack README](https://github.com/garrytan/gstack)
- superpowers 는 v5.1.0 에서 유일한 named agent 를 지우고 페르소나와 체크리스트를 일반 서브에이전트용 프롬프트 템플릿으로 합쳤다 — [RELEASE-NOTES.md](https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md)

**비판 4: 상업화와 홍보 압력**

- wshobson/agents 는 측정·튜닝한 워크플로를 유료 층("agents Verified")으로 분리했다 — [README](https://github.com/wshobson/agents)
- awesome-claude-code 유지보수자는 등재를 홍보 전략으로 쓰지 말라는 문단을 CONTRIBUTING 에 넣었다 — [CONTRIBUTING.md](https://github.com/hesreallyhim/awesome-claude-code/blob/main/CONTRIBUTING.md)

### Inferences
- 스타 상위 묶음의 공통점은 "설치하면 워크플로 전체가 돌아간다" 는 약속이다. 원칙 카드 묶음처럼 "사람이 읽고 골라 쓰는 참고 자료" 는 같은 방식으로 퍼지지 않는다. 일반 도구로 키우려 할 때 채택 경로가 다르다는 뜻이다. simonw/til(스타 1,472)이 참고 자료형의 현실적 규모다.
- 비개발자 사용자를 가진 것은 Anthropic 공식 묶음뿐이다. 공개 커뮤니티 묶음은 모두 개발자 대상이다. ai-reference 의 `/ref` (업무 위임 프롬프트 추천)는 코딩에 한정되지 않으므로 사용자 층이 겹치지 않는 영역이 있다.
- 비판 세 갈래는 ai-reference 의 설계 원칙 세 개와 대응한다. 컨텍스트 비용 ↔ "카드를 모델에 강제하지 않는다", 낡은 지침 ↔ "모든 카드에 만료가 있다", 역할 프롬프트 ↔ "역할 문장을 넣지 않는다". 이 원칙들은 2026년 비판의 결론과 같은 쪽에 있다.
- 다만 유지보수자들이 스스로 줄이고 측정하기 시작했으므로, "남들은 측정하지 않는다" 는 전제는 2026-12 기준으로 더 이상 맞지 않는다(6절 참고).

### Gaps
- Hacker News 와 Reddit 스레드는 직접 열어 확인한 것이 없다. 한 블로그가 HN 에서 "스킬 수 vs 스킬 크기" 논쟁이 있다고 언급하지만 원 스레드를 찾지 못했다.
- 스타는 사용량이 아니다. 설치 수, 활성 사용자, 이탈률은 어느 프로젝트에서도 공개 수치를 찾지 못했다.
- superpowers 이슈 #832 는 검색 요약만 봤다. 유지보수자의 응답과 처리 결과는 미확인이다.
- 커뮤니티가 superpowers 를 12개 세션으로 시험해 토큰 약 14% 감소를 봤다는 글이 있으나 통제 실험이 아니고 원문을 확인하지 않았다 — [mcp.directory](https://mcp.directory/blog/superpowers-skill-worth-it-2026) (검색 요약)
- 팀 단위 채택 사례(회사가 묶음을 표준으로 도입한 경우)의 1차 자료는 찾지 못했다.
- 한국어권의 유사 프로젝트는 조사하지 않았다.

## 6. 지침 없는 기준선과 비교하거나, 지침에 만료·유효성 메타데이터를 붙이는 프로젝트가 있는가

### Takeaway
"지침 없는 기준선과 비교" 는 2026-12 기준으로 더 이상 드물지 않다. Anthropic 문서, skill-creator, `claude plugin eval`, superpowers, gstack, knowledge-wiki 가 모두 한다. 다만 전부 스킬을 만들거나 배포하기 전의 평가이고, 사용 시점마다 지침 쓴 결과와 안 쓴 결과를 사용자에게 나란히 주는 프로젝트는 찾지 못했다. 지침 항목마다 만료 필드(`half_life`, `review_by`)를 붙이는 것은 공식 스펙과 주요 묶음 어디에도 없고, 커뮤니티 블로그 제안과 소규모 도구 몇 개에만 있다.

### Cited Findings

**기준선 비교를 하는 곳**

- Anthropic 공식 문서: "Evaluation-driven development: 1. Identify gaps: Run Claude on representative tasks without a Skill. ... 3. Establish baseline: Measure Claude's performance without the Skill. ... 5. Iterate: Run evaluations, compare against baseline, and refine." 같은 문서는 "There is not currently a built-in way to run these evaluations." 라고 적는다 — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- Claude Code `claude plugin eval`: 각 케이스를 플러그인 있음과 없음으로 돌려 비교한다. 문서는 높은 점수만으로는 플러그인이 도왔다는 뜻이 아니라고 적는다(Claude 가 플러그인 없이도 잘할 수 있기 때문). 한 번 실행은 잡음이 크므로 기본 3회로 확인하라고 한다. Claude Code v2.1.269 이상이 필요하다 — [Plugin evals 문서](https://code.claude.com/docs/en/plugin-evals) (검색 요약)
- anthropics/skills 의 skill-creator: "For each test case, spawn two subagents in the same turn — one with the skill, one without." 새 스킬의 기준선은 "no skill at all" (`without_skill/`), 기존 스킬 개선의 기준선은 이전 판 스냅샷(`old_skill/`)이다. 분석 단계는 "assertions that always pass regardless of skill (non-discriminating)" 을 찾아낸다. 두 판을 가리고 비교하는 "Blind comparison" 절도 있다 — [skill-creator/SKILL.md](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md)
- superpowers 의 writing-skills: "If you didn't watch an agent fail without the skill, you don't know if the skill teaches the right thing." RED 단계는 "Run pressure scenario with subagent WITHOUT the skill. Document exact behavior" 다 — [writing-skills/SKILL.md](https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md)
- 같은 파일은 지침이 무지침보다 나빠진 실험을 기록한다: "the prohibition arm produced clearly more of the unwanted content than the recipe arm (fully separated distributions), and trended worse than even the no-guidance control" — [writing-skills/SKILL.md](https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md)
- gstack: "gstack tests itself in public against the same model running without it, and deletes the skills that lose." 자기 보고 수치: `/gstack-ship` 리뷰 패널은 심어 둔 버그 90개 중 71개(78.9%)를 잡았고 단순 리뷰 프롬프트 한 번은 38개(42.2%)였다(Claude Opus 5.5, 2026-11-23). `/review` 는 26.2% 대 3.6% 였다(2026-11-04). 평가 전체는 별도 저장소 gstack-evals 에 있다고 한다 — [gstack README](https://github.com/garrytan/gstack)
- pstack 의 eval playbook: 스킬·프롬프트 변경이 에이전트 행동에 주는 영향을 가려서 시험한다. 후보가 보는 어떤 경로나 프롬프트에도 `eval`, `test`, `judge`, `benchmark` 같은 단어를 넣지 않고, 다른 모델 계열의 심판이 라벨만 보고 채점하며, "Grade chain-following from the files it really read plus the shape of the code, never from the candidate's own claims." 라고 한다. 이것은 변형 A 대 B 비교이고, 무지침 기준선을 필수로 두지는 않는다 — [eval playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md)
- Anthropic knowledge-wiki: wiki 있음과 없음(원문 검색)의 답 품질과 질문당 비용을 노트북이 잰다. 기준선 프롬프트 파일이 따로 있다 — [README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/README.md)
- wshobson/agents 의 Verified 점수표: 결정적 심판(모델이 채점하지 않음)으로 워크플로를 6개 케이스 × 5회 돌려 Wilson 95% 구간과 함께 공개한다(2026-11-23: debug 29/30, ship-feature 20/30, `claude-haiku-5-5`). 그러나 기준선이 없다: "The free workflows have yet to be measured as baselines, so the scores do not establish a difference between the Verified and free workflows." — [docs/verified/README.md](https://github.com/wshobson/agents/blob/main/docs/verified/README.md)
- wshobson/agents 는 자기 LLM 심판의 한계도 적는다: "The LLM judge and Monte Carlo layers are experimental and are not validated against human labels." — [README](https://github.com/wshobson/agents)
- 학술 쪽: SkillsBench 는 스킬 없음 조건을 포함한 3조건 설계이고, AGENTS.md 연구는 컨텍스트 파일 없음과 비교한다(4절 참고) — [arXiv 2602.12670](https://arxiv.org/abs/2602.12670), [arXiv 2602.11988](https://arxiv.org/abs/2602.11988)

**기준선 비교가 보이지 않는 곳**

- Karpathy gist 는 평가를 다루지 않는다 — [gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- compound-engineering README 는 교훈의 효과를 재지 않는다. 시연만 있다 — [README](https://github.com/EveryInc/compound-engineering-plugin)
- Fabric README 에는 패턴 평가 절차가 없다 — [README](https://github.com/danielmiessler/Fabric)
- awesome 계열 목록은 봇이 형식만 검증한다 — [CONTRIBUTING.md](https://github.com/hesreallyhim/awesome-claude-code/blob/main/CONTRIBUTING.md)

**만료·유효성 메타데이터**

- Agent Skills 의 SKILL.md frontmatter 필수 필드는 `name` 과 `description` 둘뿐이다. 만료나 검토일 필드는 없다 — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- 공식 문서의 시간 관련 권고는 본문에서 시한부 정보를 빼고 "Old patterns" 절로 옮기라는 것뿐이다 — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- 검색에서 공식 스펙이나 주요 묶음에 `review_by`, `half-life`, `expires` 표준 필드는 나오지 않았다. 나온 것은 커뮤니티 관행이다(이하 모두 검색 요약, 커뮤니티 의견):
  - DEV 글 하나가 frontmatter 에 `last_reviewed`, `review_after_days`, `volatility`, `review_triggers` 를 넣자고 제안한다. 일률 만료("every skill expires in 90 days")에 반대하고 변동성 기반 검토를 권한다 — [DEV: Claude Code skills need maintenance](https://dev.to/saqueib/claude-code-skills-need-maintenance-not-just-a-good-first-draft-3bae)
  - Databricks 워크숍 템플릿의 skill-freshness-audit 스킬은 `last_verified` 날짜와 변동성 표를 쓰고 변동성이 높은 스킬을 먼저 점검한다 — [skills.sh](https://skills.sh/databricks-solutions/vibe-coding-workshop-template/skill-freshness-audit)
  - Tessl 레지스트리의 "context-decay" 스킬은 시간 만료를 두지 않고 모순, 명시적 검토, 무효화 사건이 있을 때만 재검토한다. 타이머가 아니라 트리거 방식이다 — [tessl.io](https://tessl.io/registry/skills/github/pskoett/pskoett-ai-skills/context-decay)
  - Hashnode 글 하나는 규칙마다 작은 회귀 세트를 두고 모델을 바꿀 때 이전·새 모델에서 다시 돌리라고 제안한다. 모델 교체를 못 견디는 스킬은 일이 아니라 모델을 묘사한 것이라는 논리다 — [Hashnode](https://hashnode.com/posts/your-claude-code-skills-were-written-for-a-different-model/6ace68dfad9951c3c75bef31)
- 주요 묶음의 실제 방식은 사후 폐기다. superpowers 의 릴리스 노트 "Removals", gstack 의 cut list, compound-engineering 의 deprecated 껍데기 스킬 — [RELEASE-NOTES.md](https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md), [gstack README](https://github.com/garrytan/gstack), [ce-compound-refresh/SKILL.md](https://github.com/EveryInc/compound-engineering-plugin/blob/main/skills/ce-compound-refresh/SKILL.md)
- 지식 쪽에서 가장 가까운 것은 사실 단위의 `[source | as-of]` 표기(Anthropic knowledge-wiki)와 "superseded figures stay superseded" 다. 이것은 "언제 기준 사실인가" 이지 "언제 다시 검토할 것인가" 가 아니다 — [README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/README.md)
- wshobson 의 Verified 는 재측정 일정을 약속한다: "Runs repeat after each Claude Code release". 유효성을 날짜가 아니라 릴리스 사건에 묶은 것이다 — [README](https://github.com/wshobson/agents)

### Inferences
- ai-reference 의 차별점을 "기준선과 비교한다" 로 서술하면 2026-12 기준으로 틀린다. 정확한 서술은 "비교의 시점과 주체가 다르다" 이다. 남들은 제작자가 배포 전에 벤치마크로 비교한다. ai-reference 는 사용자가 매 요청마다 카드 쓴 프롬프트와 안 쓴 프롬프트를 같이 받아 자기 과제에서 비교한다. 이 사용 시점 A/B 는 조사한 프로젝트 어디에도 없었다.
- 사용 시점 비교가 드문 이유도 추정할 수 있다. 스킬 묶음은 자동 발동이 전제라 사용자가 "스킬 없는 판" 을 볼 기회가 구조적으로 없다. ai-reference 는 `/ref` 가 프롬프트 텍스트를 내놓는 형태라 두 판을 나란히 주는 것이 자연스럽다.
- 항목별 사전 만료 필드는 실제로 드물다. 다만 아이디어 자체는 2026년 커뮤니티 글에 나와 있고, 그 글들의 결론은 "일률 타이머보다 변동성과 트리거" 쪽이다. ai-reference 의 `half_life` 는 변동성 개념과 가깝고 `review_by` 는 타이머다. wshobson 의 "릴리스마다 재측정" 과 Tessl 의 트리거 방식은 `review_by` 를 날짜 대신 "새 모델 세대 출시" 같은 사건에 묶는 대안을 시사한다.
- 기준선 비교를 하는 프로젝트들도 "세션 밖 채점" 은 일관되지 않다. pstack 과 gstack, wshobson Verified 는 분리된 심판이나 결정적 검사를 쓰지만, wshobson 은 자기 LLM 심판이 사람 라벨로 검증되지 않았다고 밝힌다. ai-reference 의 "세션 밖에서 채점한다" 원칙은 이 계열의 엄격한 쪽과 같은 선에 있다.
- 측정이 스킬을 지우는 근거가 된 공개 사례(gstack 의 `/investigate`, `/cso`, superpowers 의 `executing-plans` 스텁)는 ai-reference 가 카드 만료를 판단할 때 참고할 수 있는 형식을 준다: 지운 것의 목록, 수치, 대안을 문서로 남긴다.

### Gaps
- `claude plugin eval` 문서와 `/skill-doctor` 는 원문을 열지 않았다. `/skill-doctor` 는 공식 문서를 찾지 못했다.
- gstack 의 평가 저장소(gstack-evals)와 cut list 원문을 읽지 않았다. 표본 구성의 한계는 README 가 일부 적지만(예: 시험 버그 42개 중 41개가 과거 gstack PR 에서 나옴) 독립 검증은 없다.
- 사용 시점에 지침 있음/없음 두 결과를 나란히 내는 도구가 정말 없는지는 "찾지 못했다" 수준이다. 검색 범위는 위 프로젝트들과 영어권 검색 몇 회다.
- 커뮤니티의 만료 메타데이터 제안들이 실제로 얼마나 쓰이는지, 그리고 만료 필드가 유지보수 행동을 바꾸는지에 대한 자료는 찾지 못했다.
- Repo2Skill-Evo(arXiv 2605.10990 로 추정)라는 논문이 릴리스 뒤 스킬이 신호 없이 낡는 문제를 다룬다고 검색에 나왔으나 원문을 확인하지 않았다 — [arXiv 2605.10990](https://arxiv.org/html/2605.10990) (검색 요약)

## 7. 어느 프로젝트도 채우지 못한 빈틈

### Takeaway
조사한 프로젝트들은 (a) 에이전트가 실행할 절차, (b) 링크 목록, (c) 문서 묶음의 정제 wiki, (d) 세션 기억 가운데 하나를 배포한다. "사람이 위임 프롬프트를 쓸 때 참고하는 원칙을, 출처 등급과 유효 기간을 붙여, 사용 시점마다 무지침 판과 비교하게 하는" 조합은 없었다. 다만 이 빈틈이 수요가 있어서 비어 있는지, 수요가 없어서 비어 있는지는 이번 자료로 가릴 수 없다.

### Cited Findings
- 사용 시점 비교의 부재: 기준선 비교는 모두 제작·배포 단계에 있다. skill-creator 는 제작 중 `with_skill` 대 `without_skill`, `claude plugin eval` 은 플러그인 있음 대 없음 벤치마크, gstack 은 공개 평가 저장소, knowledge-wiki 는 노트북 벤치마크다 — [skill-creator/SKILL.md](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md), [Plugin evals 문서](https://code.claude.com/docs/en/plugin-evals), [gstack README](https://github.com/garrytan/gstack), [knowledge-wiki README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/README.md)
- 사전 만료의 부재: SKILL.md 필수 frontmatter 는 `name`, `description` 뿐이고, 주요 묶음의 폐기는 릴리스 노트와 삭제 목록으로 사후에 이뤄진다 — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), [superpowers RELEASE-NOTES.md](https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md)
- 지침의 출처 추적 부재: 스킬 묶음의 SKILL.md 는 왜 그 지침이 맞는지의 외부 근거와 그 근거의 신뢰 등급을 싣지 않는다. 출처를 사실마다 붙이는 것은 문서 wiki 쪽(Anthropic knowledge-wiki 의 `[source | as-of]`)뿐이고, 그 대상은 "일하는 방법" 이 아니라 도메인 문서의 사실이다 — [knowledge-wiki README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/README.md), [managed-agents README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/README.md)
- 빠르게 변하는 주제용 wiki 의 부재: Karpathy gist 는 중간 규모 개인 지식 베이스 패턴이고 만료를 다루지 않으며, Anthropic 예제는 "slow-changing set of documents" 를 명시적 전제로 둔다 — [gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), [knowledge-wiki README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/README.md)
- 비개발자·비코딩 위임 지침의 부재: 커뮤니티 묶음(superpowers, pstack, gstack, compound-engineering, wshobson/agents)은 모두 소프트웨어 개발 워크플로다. 비코딩 스킬을 가진 것은 anthropics/skills 의 문서·디자인·커뮤니케이션 예시뿐이고, 그것은 "demonstration and educational purposes only" 다 — [anthropics/skills README](https://github.com/anthropics/skills)
- "스킬을 쓰지 않는 선택" 을 제품 흐름에 넣은 것의 부재: 가장 가까운 것은 저자들의 권고 문장이다. pstack "Prompt plainly, watch where agents fail, and add a skill or a check when the same failure shows up twice." Microsoft 블로그 "The best skill setup is the smallest one that produces lift." 둘 다 권고이고 도구 기능은 아니다 — [guide 09](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/09-make-it-yours.md), [Stop skillmaxxing](https://developer.microsoft.com/blog/stop-skillmaxxing-save-your-tokens/)
- 측정 결과의 이식성 부재: gstack 은 자기 수치의 한계(시험 버그 대부분이 자기 과거 PR 에서 나옴)를 적고, superpowers 는 "these numbers won't hold on every harness and for every workload" 라고 적고, wshobson 은 점수가 "do not prove that a task succeeds in a project" 라고 적는다 — [gstack README](https://github.com/garrytan/gstack), [superpowers RELEASE-NOTES.md](https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md), [wshobson README](https://github.com/wshobson/agents)
- 사람이 선별한 지침만 효과가 있다는 연구 결과와, 선별 과정을 공개하는 프로젝트의 부재: SkillsBench 는 큐레이션된 스킬만 이득이 있고 자가 생성 스킬은 없다고 보고하지만, 조사한 묶음들은 스킬이 어떤 원천에서 어떤 기준으로 뽑혔는지를 항목 단위로 남기지 않는다 — [arXiv 2602.12670](https://arxiv.org/abs/2602.12670), [obra/superpowers](https://github.com/obra/superpowers)

### Inferences
- ai-reference 가 실험적으로 남으면서 남들과 겹치지 않을 수 있는 축은 넷이다. (1) 사용 시점 A/B: 카드 쓴 프롬프트와 안 쓴 프롬프트를 매번 같이 준다. (2) 사전 만료: 카드마다 반감기와 검토일을 미리 적는다. (3) 근거 등급: 원칙마다 원천과 그 등급을 남긴다. (4) 대상: 절차 실행이 아니라 사람의 위임 판단을 돕는다. 넷 중 (1)과 (2)는 이번 조사에서 실제로 드물다고 확인됐고, (3)과 (4)는 조사한 범위 안에서 보이지 않았다.
- 제작자가 재는 수치는 다른 사람의 과제로 옮겨지지 않는다고 제작자들 스스로 적는다. 사용 시점 A/B 는 이 이식성 문제를 사용자의 실제 과제에서 직접 푸는 방법이라는 점에서, 남들의 배포 전 벤치마크를 보완하는 위치에 있다.
- 일반 도구로 키울 때의 위험도 같은 자료에서 읽힌다. 스타 상위 묶음은 "설치 한 줄 + 자동 발동" 으로 퍼졌고, 참고 자료형은 규모가 작다(simonw/til). 커뮤니티 목록은 커질수록 홍보성 제출과 유지 부담을 맞았다. 묶음이 커지면 유지보수자들이 결국 줄이는 작업을 했다. ai-reference 가 카드 수를 늘리는 방향으로 일반화하면 같은 경로를 밟을 가능성이 높다.
- 반대로 일반화할 수 있는 것은 카드 내용이 아니라 틀일 수 있다. 원천 보관, 만료 필드, 사용 시점 비교, 세션 밖 채점이라는 네 장치는 내용과 무관하고, Fabric 이 내장 패턴과 사용자 패턴을 분리한 것처럼 "틀은 공용, 카드는 개인" 으로 나눌 선례가 있다. 이것은 추론이고 수요 증거는 없다.
- 빈틈이 비어 있는 이유가 수요 부족일 가능성을 배제할 수 없다. 사용 시점 A/B 는 사용자에게 매번 비교 노동을 요구하고, 이 조사에서 그런 노동을 사용자가 꾸준히 한다는 증거는 찾지 못했다.

### Gaps
- 위 빈틈들은 "조사한 범위에서 찾지 못했다" 이다. 조사 범위는 본문에 나온 약 25개 저장소와 영어권 검색 10여 회다. 비공개 사내 도구, 소규모 개인 저장소, 비영어권 프로젝트는 포함하지 않았다.
- 사용 시점 A/B 를 실제로 꾸준히 수행하는 사용자가 있는지, 그 비교가 프롬프트 선택을 바꾸는지에 대한 외부 자료는 없다. 이것은 ai-reference 자신의 `log.md` 나 사용 기록으로만 답할 수 있다.
- 만료 필드가 실제로 카드 정리를 일으키는지(검토일이 지난 카드가 실제로 검토·삭제되는지)에 대한 비교 가능한 외부 사례를 찾지 못했다.
- "위임 원칙을 사람에게 가르치는" 교육 자료(강의, 책, Anthropic Academy 등)와의 비교는 이번 범위에 넣지 않았다. anthropics/skills 에 `academy-guide`, `discernment-nudge` 스킬이 있다는 것만 확인했고 내용은 읽지 않았다 — [skills 폴더](https://github.com/anthropics/skills/tree/main/skills)
