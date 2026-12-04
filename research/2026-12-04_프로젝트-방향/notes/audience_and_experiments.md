# 사용자 선택과 실험 수명주기 (audience and experiments)

조사일은 2026-12-04 이다. 각 항목 끝의 날짜는 원문 게시일 또는 확인일이다.
"증거" 는 1차 출처에서 직접 확인한 문장이다. "의견" 은 실무자 주장이나 2차 요약이다. 구분해서 적었다.
Cited Findings 에는 이번 조사에서 직접 열어 본 페이지만 넣었다. 열어 보지 못한 내용은 Gaps 로 옮겼다.

## 1. 상호작용 방식: "프롬프트 추천" 과 "제자리 적용" 중 무엇이 쓰이는가

### Takeaway
"도우미가 프롬프트를 써 주고 사용자가 새 세션에 붙여 넣는" 방식이 실제로 쓰인다는 사용 데이터는 찾지 못했다. 반면 Anthropic 공식 문서와 실무자 도구는 모두 "지침을 작업 자리에서 적용하는" 장치(설명으로 자동 호출되는 skill, hook, 기준선 비교 eval)를 중심으로 설계되어 있다.

### Cited Findings
- [증거, 2026-12-04 확인] Claude Code 는 skill 설명만 항상 컨텍스트에 싣고, 본문은 호출될 때 싣는다. "In a regular session, skill descriptions are loaded into context so Claude knows what's available, but full skill content only loads when invoked." — [Claude Code docs: Skills](https://code.claude.com/docs/en/skills)
- [증거, 2026-12-04 확인] 매번 지켜야 하는 규칙은 skill 글이 아니라 hook 으로 옮기라고 공식 문서가 권한다. "Claude skipped a rule that must hold every time: move the rule into a hook ... Claude Code runs that hook when its event occurs ... whether or not Claude is following the skill." — [Claude Code docs: Skills, Troubleshooting](https://code.claude.com/docs/en/skills)
- [증거, 2026-12-04 확인] skill 본문은 호출 시점에 한 번 들어가고 다시 읽히지 않는다. 압축(compaction) 뒤에는 앞부분만 남을 수 있다. "Claude Code adds the skill's content to the conversation when the skill is invoked and doesn't re-read the file on later turns." — [Claude Code docs: Skills](https://code.claude.com/docs/en/skills)
- [증거, 2026-12-04 확인] 수동 호출 전용으로 만들 수 있다. `disable-model-invocation`: "Set to `true` to prevent Claude from automatically loading this skill. Use for workflows you want to trigger manually with `/name`." 반대로 `user-invocable: false` 는 "background knowledge users shouldn't invoke directly" 용이다. — [Claude Code docs: Skills](https://code.claude.com/docs/en/skills)
- [증거, 2026-12-04 확인] `paths` frontmatter 로 특정 파일을 다룰 때만 skill 을 활성화할 수 있다. "Glob patterns for the files that activate this skill" — [Claude Code docs: Skills](https://code.claude.com/docs/en/skills)
- [증거, 2026-12-04 확인] 공식 문서는 "skill 이 호출됐다" 와 "skill 이 도움이 됐다" 를 구분한다. "Seeing a skill trigger tells you Claude found it, not that it did what you intended." 확인 방법은 기준선 비교다. "run each one in a fresh session with the skill available and again with it turned off, and compare the results." — [Claude Code docs: Skills, Evaluate and iterate](https://code.claude.com/docs/en/skills)
- [증거, 게시 2026-07-24] Anthropic 은 예시와 규칙을 많이 넣는 프롬프트가 최신 모델을 과하게 제약한다고 밝혔다. "With our newest models, we've found that giving examples actually constrains them to a certain exploration space." "Overall, we found that we were overconstraining Claude Code, both through our system prompt and in our CLAUDE.md files and skills." — [Thariq Shihipar, The new rules of context engineering for Claude 5 generation models](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models) (조사 시점에 이 주소는 claude.dev 로 308 리다이렉트됐다)
- [증거, 2026-12-04 확인] pstack(Cursor plugins 저장소, 작성자 표기 "poteto") 에는 프롬프트를 고쳐 주기만 하는 skill 과 제자리에서 구조를 고치는 skill 이 함께 있다. `sharpen` 은 프롬프트를 깊게 다듬어 "다시 쓴 프롬프트만 돌려주고 작업은 하지 않는다"(README 요약). `correct` 는 "you keep correcting agents for the same mistakes" 상황에서 이력을 뒤져 실수 유형을 찾고 "fixes each at the highest level that works" 하며 문서는 마지막 수단이다. 원칙 이름은 `encode-lessons-in-structure` 이고 규칙을 "as a lint, metadata flag, runtime check, or script instead of more text" 로 옮기라고 한다. — [cursor/plugins: pstack](https://github.com/cursor/plugins/tree/main/pstack)
- [증거, 2026-12-04 확인] pstack 의 기본 진입점은 자동 라우팅이다. "Tell `poteto-mode` your goal and it will invoke the correct workflow for the task." 라우팅은 끌 수 있다. "Run `setup-pstack` to turn automatic routing on or off" — [pstack-claude README (Michael Denyer 의 Claude Code 포팅)](https://raw.githubusercontent.com/michael-denyer/pstack-claude/HEAD/README.md)
- [증거, 2026-12-04 확인] Anthropic 프롬프트 가이드는 예전 모델용 강한 표현이 지금은 과잉 호출을 만든다고 적는다. "If your prompts were designed to reduce undertriggering on tools or skills, these models might now overtrigger. The fix is to soften any aggressive language." "Remove over-prompting. Tools that undertriggered in previous models are likely to trigger appropriately now." — [Claude Platform docs: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [증거, 2026-12-04 확인. 저장소 규칙과 충돌] 같은 가이드에 "Give Claude a role" 절이 있다. "Setting a role in the system prompt focuses Claude's behavior and tone for your use case. Even a single sentence makes a difference". 이 저장소 CLAUDE.md 의 "추천 프롬프트에 역할 문장을 넣지 않는다" 규칙과 방향이 다르다. — [Claude Platform docs: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

### Inferences
- `/ref` 의 "프롬프트를 추천하고 사용자가 붙여 넣는" 흐름은 공식 도구가 미는 방향과 다르다. 공식 문서의 장치는 (a) 설명으로 자동 호출, (b) 파일 경로로 활성화, (c) hook 으로 강제, (d) 기준선과 비교하는 eval 네 가지다. 붙여 넣기 단계가 있는 장치는 없다.
- pstack 에 `sharpen`(프롬프트만 고침) 과 `correct`(구조를 고침) 가 함께 있다는 점은, 두 방식이 배타적이지 않다는 근거다. 다만 pstack 의 기본 진입점은 자동 라우팅이다. 프롬프트 다듬기는 보조 skill 이다.
- 카드가 "원칙 1개 + 출처 + 만료일" 형식이므로, 카드를 프롬프트 재료로 쓰는 것보다 "실행 전 계획이나 프롬프트를 카드로 점검하는 검토자(pre-flight)" 로 쓰는 편이 제자리 적용 방향과 맞는다. 이것은 추론이다. 검토자 방식이 추천 방식보다 낫다는 직접 비교 증거는 찾지 못했다.
- 2026-07 Anthropic 글의 "예시가 탐색 공간을 좁힌다" 는 문장은 긴 추천 프롬프트에도 적용될 수 있다. `/ref` 가 이미 "기본(plain) 프롬프트" 를 함께 내는 설계는 이 위험에 대한 대비로 읽힌다.

### Gaps
- "프롬프트 추천 도구를 사람들이 실제로 계속 쓰는가" 에 대한 사용 통계, 설문, 사례 연구를 찾지 못했다. 이 질문은 증거가 없는 상태다.
- Console 의 prompt improver / prompt generator 문서를 확인하지 못했다. `platform.claude.com/.../prompt-improver` 주소는 조사 시점에 "Prompting best practices" 페이지 내용을 돌려줬고, 그 페이지에 improver 나 generator 라는 단어는 없었다. 기능이 남아 있는지, 폐기됐는지 판단할 근거가 없다.
- 메타 프롬프팅 비판 글(실무자 스레드)은 이번 조사에서 직접 열어 보지 못했다.
- Lauren Tan 본인의 발표나 글에서 "encode corrections in structure" 원문을 확인하지 못했다. 확인한 것은 pstack README 의 원칙 이름 `encode-lessons-in-structure` 다. README 에는 Lauren Tan 이름이 없고 작성자가 "poteto" 로 표기된다. pstack 이 Lauren Tan 의 것이라는 서술은 2차 출처([The Neuron 해설](https://www.theneuron.ai/explainer-articles/pstack-explained-lauren-tans-system-for-trustworthy-ai-agents/), 검색 결과로만 확인)에 있다.

## 2. 사용자: 혼자, 팀, 공개 중 누구인가

### Takeaway
Claude Code 는 "나 → 프로젝트 → 조직" 범위를 설정 파일 위치로 나눈다. 범위를 넓힐수록 신뢰 확인, 버전 고정, 검증, 지원 주소 같은 의무가 문서에 명시적으로 붙는다. 개인 라이브러리를 공개했을 때의 결과를 다룬 사례 보고는 찾지 못했다.

### Cited Findings
- [증거, 2026-12-04 확인] 설정 범위는 4개다. User(`~/.claude/settings.json`, "You, in every project on this machine"), Shared project(`.claude/settings.json`, "Everyone working in the folder that contains it. In a git repository, commit it so teammates get it"), Project local(`.claude/settings.local.json`, "You, in this one project only ... Personal overrides for one project, and testing before you share"), Managed("Everyone your organization deploys it to"). — [Claude Code docs: Settings](https://code.claude.com/docs/en/settings)
- [증거, 2026-12-04 확인] 우선순위는 Managed > Command line(`--settings`) > Project local > Shared project > User 다. — [Claude Code docs: Settings precedence](https://code.claude.com/docs/en/settings)
- [증거, 2026-12-04 확인] skill 위치와 범위. Personal `~/.claude/skills/` 는 "All your projects on this machine, but not Cowork or cloud sessions". Project `.claude/skills/` 는 "Sessions in this repository ... Commit it so your team gets it too". Plugin 은 "Wherever the plugin is enabled, as `/plugin-name:skill-name`". — [Claude Code docs: Skills](https://code.claude.com/docs/en/skills)
- [증거, 2026-12-04 확인] 이름이 겹치면 개인 skill 이 프로젝트 skill 을 이긴다. "Enterprise over personal, and personal over project." plugin skill 은 이름 공간이 달라 둘 다 로드된다. — [Claude Code docs: Skills](https://code.claude.com/docs/en/skills)
- [증거, 2026-12-04 확인] 공유 방법은 3가지로 정리되어 있다. "Project skills: Commit `.claude/skills/` to version control / Plugins: Create a `skills/` directory in your plugin / Managed: Deploy organization-wide through managed settings" — [Claude Code docs: Skills, Share skills](https://code.claude.com/docs/en/skills)
- [증거, 2026-12-04 확인] 공유하면 신뢰 부담이 생긴다. "A skill can grant itself broad tool access, so review the `allowed-tools` of skills checked into a repository before you run Claude Code there." 커밋한 설정 일부는 팀원이 폴더를 신뢰한 뒤에만 적용된다. "`permissions.allow` rules, `permissions.additionalDirectories`, `extraKnownMarketplaces`, and most `env` values apply only after each teammate trusts the folder." — [Claude Code docs: Skills](https://code.claude.com/docs/en/skills), [Settings](https://code.claude.com/docs/en/settings)
- [증거, 2026-12-04 확인] plugin 으로 배포하면 버전 책임이 생긴다. `version`: "Setting it keeps users on that version until you change it". `defaultEnabled` 를 나중에 바꿔도 기존 사용자 설정은 바뀌지 않는다. "Once a user's `enabledPlugins` entry is written, it persists across plugin updates". — [Claude Code docs: Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)
- [증거, 2026-12-04 확인] 공개 디렉터리에 올리려면 지원과 정책 주소 필드가 있다. `supportUrl`, `privacyPolicyUrl`, `termsOfServiceUrl`, `documentationUrl`. 검증 명령은 `claude plugin validate` 이고 `--strict` 로 CI 에서 경고를 실패로 바꿀 수 있다. — [Claude Code docs: Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)
- [증거, 2026-12-04 확인] plugin 루트의 CLAUDE.md 는 컨텍스트로 로드되지 않는다. "A `CLAUDE.md` at the plugin root isn't loaded as context ... To include instructions that load into Claude's context, put them in a skill." — [Claude Code docs: Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)
- [증거, 게시 2026-07-24] Anthropic 은 skill 의 가치가 "특정한 의견" 에 있다고 쓴다. "It's best when skills encode particular opinions, knowledge, or best practices that are particular to you, your team, or product." — [The new rules of context engineering](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)
- [의견, 2차 요약. 2026-01 스레드를 정리한 글] Boris Cherny 팀은 Claude Code 저장소에 공유 CLAUDE.md 1개를 git 에 두고 팀 전체가 주 여러 번 고친다고 전해진다. 원문 스레드는 이번에 확인하지 못했다. — [검색 결과로 확인한 정리 글: How the Creator of Claude Code Actually Uses Claude Code](https://getpushtoprod.substack.com/p/how-the-creator-of-claude-code-actually)

### Inferences
- "저장소 안에서만 쓰는 도우미" 와 "어느 프로젝트에서나 쓰는 범용 프로젝트" 사이에 중간 단계가 있다. 같은 사람이 모든 프로젝트에서 쓰는 것은 개인 범위(`~/.claude/skills/` 또는 개인 plugin) 로 충분하다. 사용자가 1명이면 버전 고정, 지원 주소, 신뢰 확인 부담이 생기지 않는다.
- 팀이나 공개로 넓히면 문서에 적힌 부담이 따라온다: `allowed-tools` 검토, 폴더 신뢰 절차, 버전 고정, `claude plugin validate`, 지원 주소. 소유자의 목표가 "빠르게 적용하고 버리기" 이므로, 사용자를 늘리는 것은 버리는 속도를 늦춘다. `defaultEnabled` 변경이 기존 사용자에게 적용되지 않는다는 점이 그 예다.
- Anthropic 의 "particular to you, your team, or product" 문장은 범용 원칙 카드보다 소유자 업무(Android, 사내 워크플로)에 특화된 내용이 skill 로서 가치가 크다는 근거로 읽을 수 있다. 44장 카드 중 출처가 공개 영상인 일반 원칙은 모델이 이미 아는 내용일 수 있다. 이 점은 4절의 기준선 비교로 확인할 수 있다.
- 개인 skill 은 Cowork 와 클라우드 세션에 로드되지 않는다("but not Cowork or cloud sessions"). 여러 표면에서 쓰려면 plugin 이나 claude.ai 동기화가 필요하다. 이것이 개인 범위의 실제 한계다.

### Gaps
- 개인 설정을 공개한 뒤 어떻게 됐는지(유지 부담, 이슈 대응, 포기 여부)를 다룬 1차 사례 보고를 찾지 못했다. pstack-claude 는 타인이 만든 포팅이라는 사실만 확인했다.
- managed settings, marketplace 문서(`strictKnownMarketplaces` 등)의 세부 문장은 열어 보지 못했다.
- 팀 공유 시 검토 절차(누가 skill 변경을 승인하는가)에 대한 실무자 보고를 찾지 못했다.

## 3. 에이전트 설정의 실험 수명주기 (제안, 시험, 측정, 유지 또는 폐기)

### Takeaway
Claude Code 에는 기능 플래그처럼 쓸 수 있는 공식 스위치가 여러 층에 있다. 한 세션만(`--settings`), 나만 이 프로젝트에서(`settings.local.json`), skill 단위 4단계(`skillOverrides`), plugin 단위(`enabledPlugins`) 다. "가설, 시작일, 종료일, 지표를 적는 실험 등록부" 를 운영한 사람의 보고는 찾지 못했다. 그 부분은 소유자가 새로 설계해야 한다.

### Cited Findings
- [증거, 2026-12-04 확인] 저장하지 않고 한 세션만 값을 시험할 수 있다. "To try a value without saving it, set it when you start Claude Code." `--settings` 는 "lasts one session and doesn't write to any file". — [Claude Code docs: Settings](https://code.claude.com/docs/en/settings)
- [증거, 2026-12-04 확인] `settings.local.json` 의 용도에 "testing before you share" 가 명시되어 있다. Claude Code 가 이 파일을 전역 git exclude 에 넣어 커밋에서 빠진다. — [Claude Code docs: Settings](https://code.claude.com/docs/en/settings)
- [증거, 2026-12-04 확인] 설정 파일 변경은 대부분 실행 중인 세션에 바로 반영된다. "Claude Code watches your settings files and reloads them when they change, so it applies most edits to the running session without a restart, including edits to `permissions`, `hooks`". — [Claude Code docs: Settings](https://code.claude.com/docs/en/settings)
- [증거, 2026-12-04 확인] `skillOverrides` 는 skill 파일을 고치지 않고 설정에서 4단계로 조절한다: `"on"`(이름과 설명), `"name-only"`(이름만), `"user-invocable-only"`(모델에게 숨김, `/` 메뉴에는 있음), `"off"`(둘 다 숨김). `/skills` 메뉴에서 Space 로 바꾸면 `.claude/settings.local.json` 에 저장된다. 단 "Plugin skills are not affected by `skillOverrides`. Manage those through `/plugin` instead." — [Claude Code docs: Skills, Override skill visibility](https://code.claude.com/docs/en/skills)
- [증거, 2026-12-04 확인] 모든 skill 을 한 번에 끄려면 권한 deny 규칙에 `Skill` 을 넣는다. 특정 skill 은 `Skill(deploy *)` 로 막는다. — [Claude Code docs: Skills, Restrict Claude's skill access](https://code.claude.com/docs/en/skills)
- [증거, 2026-12-04 확인] plugin 은 `enabledPlugins` 설정과 manifest 의 `defaultEnabled`("Whether the plugin starts enabled when the user hasn't set it ... Defaults to `true`") 로 켜고 끈다. 설치 없이 `--plugin-dir` 로 디렉터리에서 로드하는 방법도 문서에 언급된다. — [Claude Code docs: Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)
- [증거, 2026-12-04 확인] 클라우드 세션에서 저장소가 여러 개일 때 `.claude/settings.json` 중 `enabledPlugins` 와 `extraKnownMarketplaces` 키만 읽힌다. plugin 스위치가 프로젝트별 실험 단위로 쓰이도록 설계되어 있다는 뜻이다. — [Claude Code docs: Settings in cloud sessions](https://code.claude.com/docs/en/settings)
- [증거, 2026-12-04 확인] 안 쓰는 skill 을 찾는 공식 명령이 있다. "Every skill in the skill listing adds to your context on every turn, whether or not Claude ever uses it. Run `/skill-doctor` to see what each of your skills costs and how often it gets used, so you can decide which ones to turn off." 보고서는 "flags skills in the listing that have never been invoked" 하고 "lists plugins you haven't used recently". v2.1.252 이상. — [Claude Code docs: Skills, Find unused skills](https://code.claude.com/docs/en/skills)
- [증거, 2026-12-04 확인] 기준선 비교용 "끄는 방법" 이 출처별로 정해져 있다. 개인·프로젝트 skill 은 `skillOverrides` 에서 `"off"`, plugin skill 은 `claude plugin eval` 이 "repeats each run with no plugin loaded". — [Claude Code docs: Skills, Evaluate and iterate](https://code.claude.com/docs/en/skills)
- [증거, 2026-12-04 확인] skill-creator plugin 은 버전 비교를 지원한다. "Version comparison: runs a blind A/B between two versions of the skill so you can confirm an edit is an improvement before committing it". "Description tuning: generates should-trigger and should-not-trigger prompts, measures the hit rate". — [Claude Code docs: Skills, Run evals with skill-creator](https://code.claude.com/docs/en/skills)
- [증거, 2026-12-04 확인] pstack 의 `correct` 는 "규칙과 그 규칙을 강제하는 장치를 짝지은 표" 를 유지한다(README 요약). `reflect` 는 긴 작업의 방법을 skill 수정으로 남긴다. `automate-me` 는 사용자의 대화 기록에서 `-mode` skill 초안을 만든다. — [cursor/plugins: pstack](https://github.com/cursor/plugins/tree/main/pstack)
- [증거, 게시 2026-07-24] Anthropic 은 지침 단순화를 돕는 명령을 냈다고 밝혔다. "Across your system prompt, skills, and CLAUDE.md files, you may need to simplify just like we did." "We rolled out a new command called `claude doctor`, which will help you do this automatically." 같은 글 안에서 `/doctor` 라고도 적어 명령 이름 표기가 일치하지 않는다. — [The new rules of context engineering](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)
- [의견, 출처 불명 2차 글] "몇 주 뒤 CLAUDE.md 를 가지치기하라. 몸에 익은 것은 지워도 된다" 는 조언이 있다. Boris Cherny 본인의 말로 확인되지 않았다. — [검색 결과로만 확인: skzl-ai Boris Cherny playbook (2026-05 기준이라고 표기)](https://skzl-ai.github.io/boris-cherny-claude-code-playbook/)

### Inferences
아래는 위 증거에서 조합한 설계안이다. 누군가 이대로 운영했다는 보고는 없다.

- 실험 단위별로 쓸 수 있는 스위치를 정리하면 다음과 같다.

  | 실험 단위 | 켜는 법 | 깨끗이 끄는 법 | 근거 |
  | :- | :- | :- | :- |
  | 설정 값 1개 | `claude --settings '{...}'` | 세션 종료 | Settings 문서 |
  | 내 프로젝트 1개에서만 | `.claude/settings.local.json` | 키 삭제 (git 에 흔적 없음) | Settings 문서 |
  | 개인·프로젝트 skill | 파일 추가 | `skillOverrides` `"off"`, 그다음 파일 삭제 | Skills 문서 |
  | 자동 호출만 중지 | (없음) | `disable-model-invocation: true` 또는 `"user-invocable-only"` | Skills 문서 |
  | 묶음(skill + hook + agent) | plugin 으로 묶고 `enabledPlugins` | plugin 비활성화 또는 제거 | Plugin 문서 |

- 실험은 "묶음 단위" 로 버릴 수 있어야 한다. hook, skill, agent 가 여러 파일에 흩어지면 폐기할 때 잔여물이 남는다. plugin 1개 = 실험 1개로 묶으면 스위치 1개로 끄고 지울 수 있다. "lab plugin" 과 "stable plugin" 을 나누는 구성이 이 조건을 만족한다. 다만 plugin skill 은 `skillOverrides` 가 듣지 않으므로, skill 1개만 끄는 세밀한 조절은 개인·프로젝트 skill 쪽이 쉽다.
- 실험 등록부의 최소 필드는 이 저장소 카드 형식(출처, 만료일)을 그대로 확장하면 된다: 가설, 시작일, 종료일(kill date), 지표, 끄는 방법, 결과. `log.md` 가 이미 추가 전용 기록이므로 등록부를 따로 만들지 않고 줄 형식만 정해도 된다.
- 종료일 자동 집행 장치는 공식 기능에서 찾지 못했다. 가장 가까운 것은 `/skill-doctor` 의 "한 번도 호출되지 않은 skill" 표시다. 주기적으로 `/skill-doctor` 를 돌려 미사용 항목을 끄는 것이 문서가 직접 지원하는 가지치기 절차다.
- 승격 규칙은 공식 문서의 기준선 논리를 따를 수 있다. "켠 것이 끈 것보다 나을 때만 남긴다". 차이가 0 이면 지운다.

### Gaps
- "설정을 실험으로 운영" 한 개인의 글(등록부, 주간 가지치기, 자동 만료)을 찾지 못했다. Boris Cherny 가 미사용 skill 을 감사한다는 1차 출처도 찾지 못했다. 확인한 것은 제품 기능 `/skill-doctor` 뿐이다.
- `claude plugin enable/disable` CLI 의 정확한 문법과 `--scope` 옵션 문장은 열어 보지 못했다(`plugins/cli-reference` 페이지 미확인).
- `/doctor` 가 지침 단순화를 어떻게 돕는지(무엇을 지우라고 제안하는지)의 세부 동작을 확인하지 못했다.
- hook 을 실험 단위로 켜고 끄는 방법(`disableAllHooks` 등)의 문장을 확인하지 못했다.

## 4. 개인 에이전트 설정을 어떻게 측정하는가

### Takeaway
"빨라진 느낌" 은 측정으로 쓸 수 없다. METR 은 자기 보고 속도 향상이 "quite unreliable" 하다고 반복해서 밝혔고, 2026-02 후속 실험은 표본 선택 문제로 신뢰할 수 없다고 스스로 판정했다. 한 사람이 쓸 수 있는 정직한 방법은 공식 문서가 권하는 "켜고 끈 두 번의 실행 비교" 와 도구가 자동으로 세는 값(호출 횟수, 컨텍스트 비용)이다.

### Cited Findings
- [증거, 게시 2026-02-24] METR 은 초기 2025 연구 추정을 이렇게 요약한다. "the use of AI causes tasks to take 19% longer, with a confidence interval between +2% and +39%." — [METR, 2026-02-24 uplift update](https://metr.org/blog/2026-02-24-uplift-update/)
- [증거, 게시 2026-02-24] 2025-08 이후 새 실험의 추정. 다시 참여한 기존 개발자: "we now estimate a speedup of -18% with a confidence interval between -38% and +9%." 새로 모집한 개발자: "the estimated speedup is -4%, with a confidence interval between -15% and +9%." (METR 표기에서 음수 speedup 은 작업 시간이 줄었다는 뜻으로 읽히나, 부호 해석은 원문에서 다시 확인해야 한다.) — [METR, 2026-02-24 uplift update](https://metr.org/blog/2026-02-24-uplift-update/)
- [증거, 게시 2026-02-24] METR 은 이 데이터를 신뢰하기 어렵다고 본다. 주된 이유는 "developers choosing not to participate in the study because they do not wish to work without AI" 다. 개발자의 30%~50% 가 AI 없이 하기 싫은 작업을 실험에 내지 않았다고 답했다. 여러 에이전트를 동시에 돌리는 개발자는 시간 기록이 부정확하다. — [METR, 2026-02-24 uplift update](https://metr.org/blog/2026-02-24-uplift-update/)
- [증거, 게시 2026-02-24] 자기 보고에 대한 METR 의 문장. "Some developers self-report very high speedups" 이지만 "those estimates can be quite unreliable". 2026 초의 실제 향상이 2025 초보다 클 것으로 보지만 데이터는 "only very weak evidence" 라고 한다. — [METR, 2026-02-24 uplift update](https://metr.org/blog/2026-02-24-uplift-update/)
- [증거(설문), 조사 기간 2025-06-13~07-21] DORA 2025 는 약 5,000명 응답을 바탕으로 AI 를 "amplifier" 로 규정한다. 약 90% 가 업무에 AI 를 쓰고, 80% 이상이 생산성이 올랐다고 믿으며, 약 30% 는 AI 가 만든 코드를 거의 또는 전혀 신뢰하지 않는다. 이 수치는 검색 결과 요약으로 확인했다. 보고서 본문은 열지 않았다. — [DORA 2025 report page](https://dora.dev/dora-report-2025/), [Google blog 요약](https://blog.google/technology/developers/dora-report-2025/)
- [증거, 2026-12-04 확인] 공식 문서의 기준선 논리. "A high score on its own doesn't tell you the plugin helped, because Claude might do as well without it. To separate the two, a case's runs are repeated with no plugin loaded, and you get two scores, `WITH` and `W/OUT`. Their difference, `Δ`, is what the plugin contributed. If a case scores 1.0 both with and without the plugin, the plugin isn't what made it pass." — [Claude Code docs: Test plugins with evals](https://code.claude.com/docs/en/plugin-evals)
- [증거, 2026-12-04 확인] `claude plugin eval` 의 기본 반복은 케이스당 3회다(`--runs <n>`: "Each case's `runs`, else 3"). grader 6종 중 `regex`, `tool_used`, `tool_order`, `file_exists` 는 "computed from the transcript and files and cost nothing" 이고 `llm`, `baseline` 은 판정 모델을 호출해 비용이 든다. — [Claude Code docs: Test plugins with evals](https://code.claude.com/docs/en/plugin-evals)
- [증거, 2026-12-04 확인] 비용 경고. "Every eval run and every judge grader is a real model call on your account". 총 호출 수는 대략 "cases × runs agent runs with the plugin and the same number again for the no-plugin baseline". `--max-cost-usd` 로 상한을 둘 수 있다. — [Claude Code docs: Test plugins with evals](https://code.claude.com/docs/en/plugin-evals)
- [증거, 2026-12-04 확인] "skill 이 호출됐는가" 같은 검사는 점수에서 뺀다. "A check like 'the skill was invoked' can never pass without the plugin, so counting it would push the without-arm toward zero and inflate `Δ`." — [Claude Code docs: Test plugins with evals](https://code.claude.com/docs/en/plugin-evals)
- [증거, 2026-12-04 확인] 기록된 대화를 이어서 평가할 수 있다. `context.history_file` 에 `.jsonl` 대화 기록을 지정하면 "the case's prompt becomes the next user turn". — [Claude Code docs: Test plugins with evals](https://code.claude.com/docs/en/plugin-evals)
- [증거, 2026-12-04 확인] 새 세션에서 비교해야 한다. "A fresh session matters because leftover context from authoring the skill will mask gaps in the written instructions." — [Claude Code docs: Skills](https://code.claude.com/docs/en/skills)
- [증거, 2026-12-04 확인] skill-creator 의 benchmark 는 통과율과 함께 비용을 잰다. "aggregates pass rate, time, and tokens for with-skill versus without-skill ... so you can compare the pass-rate improvement against the token and time overhead". — [Claude Code docs: Skills](https://code.claude.com/docs/en/skills)
- [증거, 2026-12-04 확인] pstack 은 반복 교정을 측정 신호로 쓴다. `correct` 는 "mines history for mistake classes" 한다. `benchmark-checklist` 는 측정된 숫자를 행동 전에 검증한다(README 요약). — [cursor/plugins: pstack](https://github.com/cursor/plugins/tree/main/pstack)

### Inferences
- METR 2026-02 글의 핵심 함의는 "자기 평가는 도구를 못 쓰게 하면 참여 자체를 거부할 만큼 도구에 익숙해진 사람에게서 가장 왜곡된다" 는 것이다. 소유자는 이미 skill, plugin, MCP 를 많이 쓰므로 같은 조건이다. "이 설정이 좋다는 느낌" 을 유지 근거로 쓰면 안 된다.
- DORA 2025 의 "80% 이상이 생산성 향상을 믿는다" 와 "30% 는 코드를 신뢰하지 않는다" 가 함께 나온다는 점도 인식과 결과가 따로 움직인다는 근거다. 단 DORA 는 설문이어서 인식 자체를 재는 자료다.
- 한 사람에게 값싸고 정직한 신호를 비용 순으로 놓으면 다음과 같다.
  1. 도구가 자동으로 세는 값: `/skill-doctor` 의 호출 횟수와 컨텍스트 비용. 수집 비용 0.
  2. 대화 기록에서 세는 값: 같은 종류의 교정이 반복된 횟수(pstack `correct` 방식). 기록이 이미 있다.
  3. 짝 실행: 실제 업무 프롬프트 몇 개를 새 세션에서 켠 상태와 끈 상태로 돌려 비교. 문서가 권하는 방식이다. 케이스당 3회가 기본값이다.
  4. 자동 채점 eval: `regex`, `file_exists` 같은 무료 grader 부터 쓰고, 판정 모델 grader 는 필요할 때만 쓴다.
- "교정 횟수", "재작업", "수락까지 걸린 시간" 을 개인이 측정해 설정을 고른 사례의 수치 보고는 찾지 못했다. 이 지표들은 논리적으로 타당하지만 검증된 방법은 아니다.
- 표본이 1명이고 작업마다 난이도가 달라 짝 실행 결과도 분산이 크다. 공식 기본값이 3회 반복인 것은 1회 비교를 믿지 말라는 뜻으로 읽힌다. 차이가 작으면 "차이 없음" 으로 보고 지우는 쪽이 4절과 5절의 증거에 맞는다.

### Gaps
- METR 2025 원 논문(arXiv 2507.09089)의 "사전 예측 24% 단축, 사후 추정 20% 단축" 수치는 이번 조사에서 원문으로 다시 확인하지 못했다. 2026-02 METR 글에는 24% 예측 수치가 나오지 않았다. 보고서에 쓰려면 arXiv 초록을 확인해야 한다.
- DORA 2024 보고서의 수치(AI 도입과 전달 안정성·처리량의 관계)는 이번에 열어 보지 못했다. DORA 2025 의 "처리량은 늘고 불안정성도 는다" 는 문장도 2차 요약([TechTarget](https://www.techtarget.com/searchsoftwarequality/news/366631712/Google-DORA-Software-delivery-caught-up-to-AI-coding-tools), 검색 결과)으로만 확인했다. 정확한 수치는 보고서 PDF 확인이 필요하다.
- METR 글의 speedup 부호 규칙을 원문에서 직접 확인하지 못했다.
- 개인 단위의 대화 기록 기반 지표(교정률 등)를 정의하고 검증한 연구를 찾지 못했다.

## 5. 과하게 만드는 위험과 최소 구조

### Takeaway
skill 을 많이 깔면 비용이 든다는 것은 공식 문서에 수치로 적혀 있다. 목록 예산은 컨텍스트 창의 1% 이고 넘치면 덜 쓰는 skill 의 설명이 잘려 호출이 안 된다. Anthropic 은 2026-07 에 Claude Code 시스템 프롬프트의 80% 이상을 지웠고 코딩 평가 손실이 없었다고 밝혔다. 다만 이 주장의 평가 자료는 공개되지 않았다.

### Cited Findings
- [증거, 2026-12-04 확인] skill 목록 예산. "The listing always contains every skill name, but if you have many skills, Claude Code drops some descriptions to fit the listing's character budget, which removes the keywords Claude needs to match your request. The budget scales at 1% of the model's context window. When the listing overflows, Claude Code drops descriptions starting with the skills you invoke least". — [Claude Code docs: Skills, Skill descriptions are cut short](https://code.claude.com/docs/en/skills)
- [증거, 2026-12-04 확인] skill 1개의 설명은 1,536자에서 잘린다. "the combined `description` and `when_to_use` text is truncated at 1,536 characters in the skill listing to reduce context usage." 예산은 `skillListingBudgetFraction` 으로 올릴 수 있다. — [Claude Code docs: Skills](https://code.claude.com/docs/en/skills)
- [증거, 2026-12-04 확인] 안 쓰는 skill 도 매 턴 비용을 낸다. "Every skill in the skill listing adds to your context on every turn, whether or not Claude ever uses it." — [Claude Code docs: Skills, Find unused skills](https://code.claude.com/docs/en/skills)
- [증거, 게시 2026-07-24] "We removed over 80% of Claude Code's system prompt for models like Claude Opus 5 and Claude Fable 5 with no measurable loss on our coding evaluations." — [The new rules of context engineering](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)
- [증거, 게시 2026-07-24] 같은 글의 6가지 전환: 규칙 → 판단, 예시 → 인터페이스 설계, 전부 앞에 → progressive disclosure, 반복 → 단순한 도구 설명, CLAUDE.md 메모리 → auto-memory, 단순 명세 → 풍부한 참조. 예: TodoWrite 설명이 약 9,100자에서 한 문장으로 줄었다. — [The new rules of context engineering](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)
- [증거, 게시 2026-07-24] 충돌하는 지침의 비용. 한 요청 안에 "leave documentation as appropriate" 와 "DO NOT add comments" 가 함께 있던 예를 들며 "Claude must think more carefully about these overlapping and conflicting messages before deciding what to do." — [The new rules of context engineering](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)
- [증거, 게시 2026-07-24] "모든 관행의 중앙 저장소" 는 오해라고 한다. "A common myth is that you want to make these a central repository for every known practice that you might run into, because Claude would not find it otherwise." 권고: "Keep your CLAUDE.md lightweight ... spend most of the tokens on gotchas inside of the codebase." "Avoid stating 'the obvious' things Claude should know". — [The new rules of context engineering](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)
- [증거, 게시 2026-07-24] skill 에 대한 권고. "Think of skills as lightweight guides to let Claude find information when needed. Avoid making them overconstrained, except in highly important areas." "For long skills, try and use progressive disclosure as much as possible". — [The new rules of context engineering](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)
- [증거, 2026-12-04 확인] 이전 모델용 지침이 최신 모델에서 역효과를 낸다는 구체 사례. 자기 검증 지시에 대해 "Claude Opus 5 is the exception: it verifies its own work well without explicit instruction, and verification instructions carried over from prompts tuned for earlier models can cause over-verification, adding tokens and latency. On Claude Opus 5, remove these instructions rather than rewriting them." — [Claude Platform docs: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [의견·반론, 2차 보도. 2026-07 이후] 80% 삭제 주장에 대한 비판이 있다. Anthropic 이 프롬프트 차이, 토큰 수, 평가 세트, 방법, 점수를 공개하지 않았다는 지적, 실제 감소가 약 70% 라는 분석, 트래픽을 캡처해 보니 Opus 5 용 프롬프트가 오히려 길었다는 개인 측정이 검색 결과에 나온다. 모두 직접 열어 확인하지 않았고 제3자 측정은 검증되지 않았다. — [The Decoder 보도](https://the-decoder.com/anthropic-says-it-cut-80-percent-of-claude-codes-system-prompt-because-fable-5-models-want-a-smaller-system-prompt/), [IBTimes 보도](https://www.ibtimes.sg/A000NdN)

### Inferences
- 44장 카드를 CLAUDE.md 에 import 하지 않는다는 이 저장소의 기존 규칙은 2026-07 Anthropic 글의 "중앙 저장소는 오해" 와 같은 방향이다. 카드를 skill 본문이나 참조 파일로 두고 필요할 때만 읽게 하는 현재 구조는 progressive disclosure 권고에 맞는다.
- 위험은 카드 수가 아니라 "항상 실리는 것" 의 양이다. 소유자 환경에는 이미 skill 과 plugin 이 많다. 목록 예산(1%)을 넘으면 덜 쓰는 skill 의 설명부터 잘리므로, 새 skill 을 더하면 기존 skill 의 호출률이 떨어질 수 있다. 실험을 더할 때마다 `/doctor` 와 `/skill-doctor` 로 목록 비용을 확인하는 절차가 필요하다.
- 카드에 만료일이 있는 것은 "이전 모델용 지침이 역효과를 낸다" 는 증거(Opus 5 의 과잉 검증 예)와 맞는 장치다. 모델 세대가 바뀔 때 카드를 다시 기준선과 비교해야 한다. 80% 삭제 사례는 "모델이 바뀌면 지침의 대부분이 필요 없어질 수 있다" 는 가장 강한 공개 사례지만, 평가 자료가 비공개여서 크기를 그대로 믿을 수는 없다.
- 빠른 실험을 지원하는 최소 구조는 다음 4가지로 줄일 수 있다(추론).
  1. 스위치: 실험마다 끄는 방법 1개(3절의 표).
  2. 기록: 가설, 시작일, 종료일, 결과를 적는 추가 전용 줄(`log.md` 형식 재사용).
  3. 기준선: 아무 설정 없는 프롬프트로 같은 일을 시킨 결과. `/ref` 가 이미 기본 프롬프트를 함께 낸다.
  4. 가지치기 신호: `/skill-doctor` 의 미사용 표시.
  이보다 큰 구조(자동 만료 스크립트, 대시보드, 공개 배포)는 실험 속도를 올린다는 증거가 없다.

### Gaps
- "skill 을 N개 이상 깔면 성능이 떨어진다" 는 측정 수치를 찾지 못했다. 확인한 것은 예산 초과 시 설명이 잘린다는 동작 설명이다.
- 잘못된 skill 이 호출되는 빈도(mis-triggering)에 대한 정량 자료를 찾지 못했다.
- Anthropic 의 "plain prompt 를 먼저 시도하라" 는 직접 문장을 이번 조사에서 확인하지 못했다. 2026-07 글은 프롬프팅 조언을 "Fable field guide" 로 넘기는데 그 문서를 열지 않았다.
- 80% 삭제의 평가 세트와 점수는 공개되지 않았다(비판 보도 기준). 독립 재현도 찾지 못했다.

## 6. 비개발자의 사용

### Takeaway
비개발자에게 가는 공식 경로는 조직 설정의 plugin·skill 배포다. 관리자가 Git 저장소를 연결하면 구성원이 claude.ai 와 Cowork 의 "Customize > Plugins" 에서 받는다. 구성원은 저장소 접근 권한이 필요 없다. 비개발자가 이런 지침을 실제로 어떻게 소비하는지에 대한 사용 증거는 찾지 못했다.

### Cited Findings
- [증거, 2026-12-04 확인] 조직 배포 경로. "You can distribute your organization's own plugins by syncing a Git repository that holds them from Organization settings > Plugins & skills. Members then find those plugins under Customize > Plugins with the availability you set." — [Claude docs: Sync your organization's plugins from a repository](https://claude.com/docs/plugins/org-sync)
- [증거, 2026-12-04 확인] 구성원은 Git 을 몰라도 된다. "Members don't need access to the repository themselves, and their Git credentials aren't involved." "Organization sync packages each plugin during distribution, so members never need access to a separate source repository." — [Claude docs: org-sync](https://claude.com/docs/plugins/org-sync)
- [증거, 2026-12-04 확인] 저장소를 연결하는 사람은 Owner 다. 기본 브랜치에 push 하면 자동 동기화된다("Sync automatically ... the marketplace syncs each time someone pushes to the default branch"). github.com 과 gitlab.com 에서는 marketplace 저장소가 private 또는 internal 이어야 한다. Team 또는 Enterprise 플랜 조건이 적혀 있다. — [Claude docs: org-sync](https://claude.com/docs/plugins/org-sync)
- [증거, 2026-12-04 확인] 관리자는 plugin 별 제공 수준을 정한다: "available, installed by default, or required" (다음 단계 링크 설명). 하나의 plugin 으로 claude.ai, Cowork, Claude Code CLI 사용자에게 함께 배포하는 안내가 따로 있다("reach members in claude.ai and Cowork and developers in the Claude Code command line with one plugin"). — [Claude docs: org-sync, Next steps](https://claude.com/docs/plugins/org-sync)
- [증거, 2026-12-04 확인] 표면 간 차이. claude.ai 와 Cowork 는 최상위 `bin/` 이 있는 plugin 을 거부한다("claude.ai rejects a plugin that has one"). 개인 skill(`~/.claude/skills/`)은 Cowork 와 클라우드 세션에 로드되지 않는다. — [Claude docs: org-sync](https://claude.com/docs/plugins/org-sync), [Claude Code docs: Skills](https://code.claude.com/docs/en/skills)
- [증거, 2026-12-04 확인] claude.ai 계정의 skill 은 Claude Code 로 동기화된다. `~/.claude/skills/synced` 하위 폴더에 내려받고, `anthropic-skills:` 이름 공간으로 호출된다. `syncClaudeAiSkills: false` 로 끌 수 있다. — [Claude Code docs: Skills](https://code.claude.com/docs/en/skills), [Settings](https://code.claude.com/docs/en/settings)
- [증거, 2026-12-04 확인] 프로젝트 저장소에 커밋한 skill 은 Slack 의 Claude Tag 채널에서도 로드된다. "project skills committed to a repo also load when that repo is used in a Claude Tag channel". — [Claude Code docs: Skills, Related resources](https://code.claude.com/docs/en/skills)

### Inferences
- HR 자동화 카드와 답변 형식 카드를 비개발자에게 전달하려면 "카드 라이브러리" 형태가 아니라 조직 plugin 안의 skill 형태여야 한다. 비개발자의 진입점은 "Customize > Plugins" 이고 git 저장소나 `/ref` 명령이 아니다.
- 이 경로는 조직 Owner 권한과 Team 또는 Enterprise 플랜이 필요하다. 개인 저장소 소유자가 혼자 열 수 있는 경로가 아니다. 따라서 비개발자 사용은 "개인 실험 도구" 와 다른 프로젝트로 보는 편이 맞다. 2절의 공유 부담(버전, 검토, 지원)이 그대로 붙는다.
- 한 사람이 claude.ai 에서도 쓰려는 목적이라면 claude.ai skill 동기화가 더 가벼운 경로다. 소유자 환경에 이미 `anthropic-skills:` 이름 공간의 동기화된 skill 이 있다는 점이 이 경로가 작동한다는 정황이다.

### Gaps
- 비개발자가 Projects, Cowork plugin, 조직 공유 skill 중 무엇을 실제로 쓰는지, 얼마나 유지하는지에 대한 사용 데이터나 사례 연구를 찾지 못했다. 이 질문은 증거가 없는 상태다.
- Claude.ai Projects 의 지침·지식 기능 문서와 Cowork plugin 문서(`claude.com/docs/cowork`, `plugins/admin`, `plugins/org-rollout`)는 열어 보지 못했다. 제공 수준 3단계의 세부 동작과 관리자 검토 절차를 확인하지 못했다.
- hook 이 claude.ai 와 Cowork 에서 실행되는지 확인하지 못했다.
