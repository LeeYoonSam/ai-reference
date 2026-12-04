# 배포 방식 비교: 개인 AI 위임 라이브러리를 모든 프로젝트에서 쓰게 만드는 방법 (2026-12 기준)

조사일: 2026-12-04. 따로 날짜를 적지 않은 출처는 조사일에 직접 읽은 현행 공식 문서다. 2026년 중반보다 오래된 출처에는 날짜를 붙였다.

인용 표기 규칙:
- "직접 인용" 은 문서 원문을 그대로 받은 것이다.
- "(요약 경유)" 는 가져오기 도구의 요약 모델이 추출한 문장이다. 뜻은 맞지만 글자 단위 일치는 보장하지 못한다. 보고서에 따옴표로 옮기기 전에 원문 확인이 필요하다.

로컬 측정값(출처 URL 없음, 이 저장소에서 직접 잼): 카드 44장 합계 176,205바이트, `index.md` 18,382바이트(81줄), `/ref` SKILL.md 4,287바이트, `/aside` SKILL.md 5,462바이트. `/ref` 는 라이브러리 루트 후보로 절대 경로 2개(`/Users/yoonsam/Documents/personal/ai-reference`, `/Users/leeyoonsam/Documents/ai-reference`)를 적어 두었다.

## 1. Claude Code 플러그인과 플러그인 마켓플레이스

### Takeaway
플러그인은 skill·agent·hook·MCP 서버를 한 단위로 묶는 "포장 계층" 이고, 공식 문서는 "혼자 또는 한 프로젝트에서 쓰는 동안은 standalone 을 유지하고, 여러 프로젝트에 설치하거나 남과 공유하거나 버전을 낼 때 플러그인으로 만들라" 고 말한다. 비공개 GitHub 저장소도 `.claude-plugin/marketplace.json` 만 있으면 마켓플레이스가 되지만, 제3자 마켓플레이스는 자동 업데이트가 기본으로 꺼져 있고, 설치본은 캐시로 복사되므로 플러그인 폴더 밖 파일은 따라가지 않는다.

### Cited Findings

**플러그인을 쓸 때와 안 쓸 때 (공식 판단 기준)**
- 직접 인용: "Skills, subagents, hooks, and MCP servers all work on their own, without a plugin. A skill you save in `~/.claude/skills/`, for example, is available in every project on your machine." — [Plugins overview](https://code.claude.com/docs/en/plugins)
- 직접 인용: "Use a plugin when you want several skills, subagents, hooks, or MCP servers packaged as one unit. Install one to get a setup someone else built, with one command and updates from its marketplace. Make one to share your own setup, install it in many projects, or publish versioned releases." — [Plugins overview](https://code.claude.com/docs/en/plugins)
- 직접 인용: "Keep that standalone setup while it serves one project or only you. Make a plugin when you want to share the setup with others, install it in several projects, or publish versioned releases." — [Create a plugin](https://code.claude.com/docs/en/plugins/create.md)
- "Build your setup over time" 표의 마지막 줄. 직접 인용: "A second repository needs the same setup | Package it as a plugin" — [Extend Claude Code](https://code.claude.com/docs/en/features-overview)
- 마켓플레이스 문서는 혼자 쓰는 경우를 다른 경로로 보낸다. 직접 인용: "**Using a plugin yourself**: load it with `--plugin-dir` or save it in your skills directory." — [Create a marketplace](https://code.claude.com/docs/en/plugin-marketplaces)

**구조**
- 매니페스트는 `.claude-plugin/plugin.json` 이고 선택 사항이다. 직접 인용: "The manifest is optional. Without it, Claude Code loads the components it finds in the standard layout." 필수 키는 `name` 하나다("`name` is the only required key"). — [Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)
- 기본 위치: `skills/<name>/SKILL.md`, `commands/`(문서 표현 "Prefer `skills/` for new plugins"), `agents/`, `hooks/hooks.json`, `.mcp.json`, `.lsp.json`, `output-styles/`, `workflows/`, `themes/`, `monitors/monitors.json`, `bin/`. — [Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)
- `.claude-plugin/` 안에는 `plugin.json` 만 둔다. 직접 인용: "Only `plugin.json` goes inside `.claude-plugin/`. Components saved there don't load." — [Create a plugin](https://code.claude.com/docs/en/plugins/create.md)
- 플러그인 루트의 CLAUDE.md 는 컨텍스트로 로드되지 않는다. 직접 인용: "A `CLAUDE.md` at the plugin root isn't loaded as context, and `claude plugin validate` warns when it finds one. To include instructions that load into Claude's context, put them in a skill." — [Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)
- 이름 공간: 플러그인 skill 은 `/plugin-name:skill-name` 으로 불린다. 지금의 `/ref` 는 플러그인으로 옮기면 `/<플러그인 이름>:ref` 가 된다. 예외로, skills 디렉터리 플러그인의 루트 `SKILL.md` 는 접두사 없이 `/<name>` 으로 불린다("The root skill at `~/.claude/skills/my-tool/SKILL.md` is also a personal skill, so you invoke it as `/my-tool`, not `/my-tool:my-tool`."). — [Create a plugin](https://code.claude.com/docs/en/plugins/create.md)
- 플러그인 안 MCP 서버의 도구 이름은 `mcp__plugin_<plugin-name>_<server-name>__<tool-name>` 이다. — [MCP](https://code.claude.com/docs/en/mcp)
- 플러그인 subagent 는 `hooks`, `mcpServers`, `permissionMode` frontmatter 가 무시된다(요약 경유: "For security reasons, plugin subagents don't support the `hooks`, `mcpServers`, or `permissionMode` frontmatter fields."). — [Subagents](https://code.claude.com/docs/en/sub-agents)

**플러그인이 자기 파일을 가리키는 방법**
- 경로 변수 3개. `${CLAUDE_PLUGIN_ROOT}`: "Absolute path of the plugin's installed version". `${CLAUDE_PLUGIN_DATA}`: "`~/.claude/plugins/data/<id>/`, created on first reference and kept across plugin updates". `${CLAUDE_PROJECT_DIR}`: "The project root". — [Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)
- skill·command·agent 의 Markdown 본문 어디에서나 치환된다("Skill, command, and agent content | Anywhere in the Markdown body"). 다만 Bash 도구 환경에는 없다. 직접 인용: "The variables aren't present in the environment of commands Claude runs through the Bash tool, in the main session or in a subagent. In skill, command, and agent content, write the `${...}` reference in the Markdown body instead, and Claude Code substitutes the path inline when it loads the content." — [Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)
- 루트 경로는 버전마다 바뀐다. 직접 인용: "`${CLAUDE_PLUGIN_ROOT}` changes when the plugin updates, so don't write state there." 쓰기 상태는 `${CLAUDE_PLUGIN_DATA}` 에 둔다. — [Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)
- skill 쪽에는 `${CLAUDE_SKILL_DIR}` 이 따로 있다. 직접 인용: "The directory containing the skill's `SKILL.md` file. For plugin skills, this is the skill's subdirectory within the plugin, not the plugin root." — [Skills](https://code.claude.com/docs/en/skills)

**비공개 GitHub 저장소를 마켓플레이스로 만들기**
- 직접 인용: "A plugin marketplace is a directory or repository with a `.claude-plugin/marketplace.json` file that lists your plugins and where to fetch each one." 필수 필드는 `name`, `owner`, `plugins` 배열이고, 각 항목은 `name` 과 `source` 가 필요하다. 문서는 "The repository can be private" 라고 적는다. — [Create a marketplace](https://code.claude.com/docs/en/plugin-marketplaces)
- source 종류: 상대 경로(마켓플레이스 저장소 안), `github`, `git-subdir`, `url`, `archive`, `npm`, `command`. — [Create a marketplace](https://code.claude.com/docs/en/plugin-marketplaces)
- 마켓플레이스 루트 자체를 플러그인 source 로 삼는 항목이 있다는 것은 매니페스트 문서가 전제한다("When a marketplace entry whose `source` is the marketplace root lists specific `skills` subdirectories, only those subdirectories load, and the plugin's default `skills/` directory isn't scanned."). — [Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)
- 등록 명령: `/plugin marketplace add your-org/your-marketplace`, 설치: `/plugin install <plugin>@<marketplace>`. `#<ref>` 로 브랜치·태그를 고정할 수 있다. — [Host and maintain a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md)
- 인증은 사용자 기기의 git 자격 증명에 의존한다. 직접 인용: "Claude Code has no git token of its own, and `marketplace.json` has no field for one." GitHub `owner/repo` 형식은 SSH 를 먼저 시도하고 실패하면 HTTPS 로 간다. HTTPS 는 `gh auth login` 뒤 `gh auth setup-git` 으로 저장한 자격 증명이 있어야 한다. — [Host and maintain a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md)
- 직접 인용: "If a user sets `GITHUB_TOKEN` or another provider token in the environment, that alone doesn't authenticate the background check." — [Host and maintain a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md)
- Git LFS 파일은 받아 오지 않는다("The clone never downloads LFS content"). — [Host and maintain a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md)

**업데이트가 설치본에 닿는 경로와 버전**
- 자동 업데이트는 제3자 마켓플레이스에서 기본으로 꺼져 있다. 직접 인용: "Background auto-update is off for your marketplace by default, and `marketplace.json` has no field to turn it on." 사용자가 `/plugin` 의 Marketplaces 에서 켜거나, 수동으로 `/plugin marketplace update <name>` 또는 `claude plugin update <plugin>@<name>` 을 실행한다. — [Host and maintain a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md)
- 기본값 목록. 직접 인용: "on for Anthropic's official marketplaces such as `claude-plugins-official`, off for `knowledge-work-plugins` and `first-party-plugins`, on for marketplaces added from claude.ai, and off for every other marketplace" — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)
- 자동 업데이트 시점. 직접 인용: "In an interactive session, after you send your first message, Claude Code waits a random delay of up to ten minutes. It then refreshes every marketplace with auto-update on and updates the plugins installed from them on disk." 적용은 `/reload-plugins` 또는 다음 실행 때다. — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)
- 버전 계산 순서: (1) `plugin.json` 의 `version`, (2) 마켓플레이스 항목의 `version`, (3) 둘 다 없으면 source 종류에 따라 커밋 SHA 12자 등. — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)
- `version` 을 고정하면 커밋을 올려도 전달되지 않는다. 직접 인용: "If you set `\"version\": \"1.0.0\"` and push new commits without changing it, users don't receive them." 커밋을 따라가게 하려면 생략한다("**Omit `version`**: users track your commits instead. Leave `version` out of both `plugin.json` and the marketplace entry."). — [Host and maintain a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md)
- 릴리스 채널은 이름이 다른 마켓플레이스 2개가 같은 플러그인의 다른 ref 를 가리키게 만든다. — [Host and maintain a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md)
- 플러그인 `name` 을 바꾸면 기존 설치가 깨진다("changing it breaks every existing install"). `renames` 맵으로 이전한다. — [Host and maintain a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md)

**캐시 복사와 제자리 로드 (이 프로젝트에 가장 중요한 한계)**
- 일반 마켓플레이스 플러그인은 캐시로 복사된다. 직접 인용: "Claude Code copies the plugin into `cache/<marketplace>/<plugin>/<version>/` at install and loads that copy. Files outside the plugin directory aren't copied, so when a script inside a copied plugin reads a path above the plugin root, such as `../shared`, it doesn't find them" — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)
- 제자리 로드되는 경우 1, `--plugin-dir` 과 skills 디렉터리 플러그인: "on your machine, the directory loads in place." — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)
- 제자리 로드되는 경우 2, 로컬 경로로 추가한 마켓플레이스의 상대 경로 플러그인. 직접 인용: "the plugin loads in place from its path inside the marketplace folder. Your edits to the source directory take effect at the next session start or `/reload-plugins`, and you don't need to increase the version." — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)
- 플러그인 밖을 가리키는 컴포넌트 경로와 심볼릭 링크는 거부된다(같은 마켓플레이스 안의 플러그인 간 링크만 예외). — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)
- 이전 버전 폴더는 14일 뒤 정리된다. — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)

**마켓플레이스 없이 모든 세션에서 로드: skills 디렉터리 플러그인**
- 직접 인용: "Your personal skills directory is `~/.claude/skills/`, and a folder there that contains a `.claude-plugin/plugin.json` is a skills-directory plugin. Unless your administrator has blocked skills-directory plugins, Claude Code loads each one when a session starts, with no flag and no install step. `claude plugin init` scaffolds one for you." — [Create a plugin](https://code.claude.com/docs/en/plugins/create.md)
- 한 세션만 로드: `claude --plugin-dir ./my-plugin`, `--plugin-url`, 환경 변수 `CLAUDE_CODE_PLUGIN_DIRS`(v2.1.280 이상). — [Create a plugin](https://code.claude.com/docs/en/plugins/create.md)
- 기존 `.claude/` 설정을 플러그인으로 옮기는 절차가 문서에 있다(`cp -r .claude/skills my-plugin/` 등). 원본을 남겨 두면 skill 은 `/deploy` 와 `/my-plugin:deploy` 가 둘 다 뜨고 hook 은 두 번 실행된다. — [Create a plugin](https://code.claude.com/docs/en/plugins/create.md)

**설치 범위와 표면**
- user scope 는 "enabled for you in every project on this computer", project scope 는 커밋된 `.claude/settings.json` 을 통해, local scope 는 이 저장소에서 나만. — [Plugins overview](https://code.claude.com/docs/en/plugins)
- 클라우드 세션은 로컬 설정의 플러그인을 로드하지 않는다("A cloud session, including one in the browser at claude.ai/code, doesn't load the plugins in your local settings."). — [Plugins overview](https://code.claude.com/docs/en/plugins)
- claude.ai 계정에서 켠 플러그인은 터미널 세션에도 `<name>@synced` 로 동기화된다(v2.1.273 이상). — [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)
- `bin/` 폴더가 있는 플러그인은 claude.ai 와 Cowork 에 설치되지 않는다. — [Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)

**플러그인이 세션에 더하는 비용**
- 직접 인용: "An enabled plugin is part of every session, not only the sessions where you use it." — [Plugins overview](https://code.claude.com/docs/en/plugins)
- 직접 인용: "for each skill, agent, and command that Claude can invoke on its own, the name and description are in Claude's context on every turn so that Claude knows it exists. Those tokens count toward your usage and leave less room in the context window even in sessions where nothing from the plugin runs. The full text of a skill or agent loads only when it's used." — [Plugins overview](https://code.claude.com/docs/en/plugins)
- 플러그인의 MCP 서버는 켜진 세션마다 프로세스로 뜨고 hook 은 이벤트마다 실행된다. — [Plugins overview](https://code.claude.com/docs/en/plugins)
- 측정·검증 도구: `claude plugin validate`, `claude plugin eval`(플러그인이 있을 때와 없을 때를 비교), `/plugin` 의 "Not used recently" 목록. — [Create a plugin](https://code.claude.com/docs/en/plugins/create.md), [Plugins overview](https://code.claude.com/docs/en/plugins)

### Inferences
- 공식 기준으로 보면 이 프로젝트는 "두 번째 저장소가 같은 설정을 필요로 한다" 는 플러그인 전환 신호에 이미 닿아 있다. 다만 "혼자 쓴다" 는 조건에서는 문서가 마켓플레이스 대신 `--plugin-dir` 또는 skills 디렉터리를 권한다. 즉 (b) 로 가더라도 첫 단계는 마켓플레이스가 아니다.
- 한 사람이 한 기기에서 쓰는 경우 변경 비용이 가장 낮은 포장은 제자리 로드 2종이다. (1) 저장소 폴더를 로컬 경로 마켓플레이스로 추가하고 상대 경로 플러그인으로 설치, (2) `~/.claude/skills/` 아래 skills 디렉터리 플러그인. 둘 다 카드를 고치면 다음 세션에 바로 반영되고 버전을 올릴 필요가 없다.
- 기기가 2대 이상이면 비공개 GitHub 마켓플레이스가 맞다. 이때 `version` 을 생략하고(커밋 추적) 마켓플레이스 자동 업데이트를 직접 켜야 "push 하면 반영" 이 된다. 둘 중 하나라도 빠지면 설치본이 조용히 옛 카드에 머문다.
- 캐시 복사 규칙 때문에 카드와 `index.md` 는 반드시 플러그인 디렉터리 안에 있어야 한다. 저장소 루트를 플러그인 루트로 삼으면 git 에 있는 `notes/`, `research/` 도 함께 복사된다(`raw/` 는 git 제외라 빠진다). 플러그인을 하위 폴더로 두면 카드 폴더를 그 안으로 옮기거나 마켓플레이스 내부 심볼릭 링크를 써야 한다.
- 절대 경로 하드코딩은 `${CLAUDE_PLUGIN_ROOT}`(플러그인) 또는 `${CLAUDE_SKILL_DIR}`(skill 폴더 기준 상대 경로)로 없앨 수 있다. 변수는 SKILL.md 본문에 적어야 하고 Bash 환경 변수로 기대하면 안 된다.
- `/aside` 는 `log.md` 에 줄을 추가하는 쓰기 skill 이다. 캐시 복사본에서 실행하면 쓰기가 캐시(버전 폴더)로 가서 업데이트 때 사라진다. 쓰기가 필요한 skill 은 저장소 로컬에 남기고 읽기 전용인 `/ref` 만 포장하는 분리가 규칙과 맞는다.

### Gaps
- 마켓플레이스 루트를 그대로 플러그인으로 쓰는 항목의 정확한 `source` 표기(`"./"` 인지)는 marketplace reference 페이지를 읽지 않아 확인하지 못했다. 매니페스트 문서가 그 형태의 존재만 전제한다.
- `~/.claude/skills/<name>` 을 저장소 폴더로 향하는 심볼릭 링크로 만들었을 때 skills 디렉터리 플러그인이 정상 로드되는지는 문서에서 찾지 못했다. 직접 실험이 필요하다.
- 플러그인 하나의 파일 수·용량 상한은 `archive` source(256 MiB zip, 파일 100,000개)와 git clone 120초 타임아웃 외에는 찾지 못했다.
- 공식 마켓플레이스의 "Context cost estimate" 가 제3자 플러그인에도 표시되는지는 확인하지 못했다.

## 2. Agent Skills: 범위, progressive disclosure, 크기, 데이터 번들, 벤더 간 표준

### Takeaway
skill 은 설명(항상 로드) → SKILL.md 본문(호출 시) → 번들 파일(읽을 때) 3단계로 로드되고, 공식 문서는 큰 참조 자료와 데이터 파일을 skill 폴더에 넣어도 읽기 전에는 토큰이 들지 않는다고 명시한다. `~/.claude/skills` 에 두면 이 기기의 모든 프로젝트에서 쓸 수 있고, 같은 SKILL.md 형식을 Codex·Gemini CLI·Cursor 계열 도구가 `.agents/skills` 경로로 읽는다.

### Cited Findings

**위치와 우선순위 (Claude Code)**
- 위치 표(요약 경유): Enterprise(관리 설정), Personal `~/.claude/skills/<skill-name>/SKILL.md` "All your projects on this machine", Project `.claude/skills/<skill-name>/SKILL.md`, Nested `<subdir>/.claude/skills/`, Additional directory(`--add-dir` 로 넘긴 폴더의 `.claude/skills/`), Plugin `<plugin>/skills/<skill-name>/SKILL.md` "as `/plugin-name:skill-name`". — [Skills](https://code.claude.com/docs/en/skills)
- 이름이 겹치면 "managed > user > project for skills" 순서로 하나만 이긴다. 플러그인 skill 은 이름 공간이 달라 충돌하지 않는다. — [Extend Claude Code](https://code.claude.com/docs/en/features-overview)
- `--add-dir` 로 다른 폴더를 붙이면 그 폴더의 `.claude/skills/` 도 로드된다(요약 경유: "When you add a directory with `--add-dir` or `/add-dir`, Claude Code loads the skills in that directory's `.claude/skills/`"). — [Skills](https://code.claude.com/docs/en/skills)
- `~/.claude/skills/`, 프로젝트 `.claude/skills/`, `--add-dir` 폴더의 skill 변경은 세션 안에서 감지된다. — [Skills](https://code.claude.com/docs/en/skills)

**무엇이 언제 로드되나**
- 직접 인용: "In a regular session, skill descriptions are loaded into context so Claude knows what's available, but full skill content only loads when invoked." — [Skills](https://code.claude.com/docs/en/skills)
- 3단계 표. Level 1 Metadata: "Always (at startup)", "~100 tokens per Skill". Level 2 Instructions: "When Skill is triggered", "Under 5k tokens". Level 3+ Resources: "As needed", "None until accessed". — [Agent Skills overview (platform)](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- 표준 명세도 같은 수치다. "**Metadata** (~100 tokens)", "**Instructions** (< 5000 tokens recommended)", "**Resources** (as needed)". — [Agent Skills Specification](https://agentskills.io/specification)
- skill 목록 예산. 직접 인용: "The listing always contains every skill name, but if you have many skills, Claude Code drops some descriptions to fit the listing's character budget, which removes the keywords Claude needs to match your request. The budget scales at 1% of the model's context window. When the listing overflows, Claude Code drops descriptions starting with the skills you invoke least, so the skills you use most keep their full text." — [Skills](https://code.claude.com/docs/en/skills)
- 항목당 상한. 직접 인용: "each entry's combined text is capped at 1,536 characters regardless of budget." 예산은 `skillListingBudgetFraction` 또는 `SLASH_COMMAND_TOOL_CHAR_BUDGET` 으로 올린다. — [Skills](https://code.claude.com/docs/en/skills)
- 설명 비용을 0 으로 만드는 방법. 직접 인용: "Set `disable-model-invocation: true` in a skill's frontmatter to keep its description out of Claude's context." 그리고 "User-only skills have zero cost until invoked." — [Extend Claude Code](https://code.claude.com/docs/en/features-overview)
- `skillOverrides` 로 `"name-only"` 또는 `"off"` 를 줄 수 있지만 플러그인 skill 에는 적용되지 않는다("Plugin skills are not affected by `skillOverrides`. Manage those through `/plugin` instead."). — [Skills](https://code.claude.com/docs/en/skills)
- compaction 뒤. 직접 인용: "Claude Code re-attaches the most recent invocation of each skill after the summary, keeping the first 5,000 tokens of each. Re-attached skills share a combined budget of 25,000 tokens." 그래서 문서는 "put the most important instructions near the top of `SKILL.md`" 라고 권한다. — [Skills](https://code.claude.com/docs/en/skills)

**크기 권고**
- 직접 인용: "Keep your main `SKILL.md` under 500 lines. Move detailed reference material to separate files." — [Agent Skills Specification](https://agentskills.io/specification)
- `name` 은 최대 64자·소문자/숫자/하이픈, `description` 은 최대 1024자. — [Agent Skills Specification](https://agentskills.io/specification)
- 참조는 한 단계만. 직접 인용: "**Keep references one level deep from `SKILL.md`**." 이유: "Claude might partially read files when they're referenced from other referenced files. When encountering nested references, Claude might use commands such as `head -100` to preview content rather than reading entire files". — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- 100줄이 넘는 참조 파일에는 맨 위에 목차를 둔다("For reference files longer than 100 lines, include a table of contents at the top."). — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)

**데이터 파일(카드 라이브러리)을 번들하고 필요할 때 읽을 수 있나: 가능하다**
- 직접 인용: "**No practical limit on bundled content:** Files don't consume context until accessed, so Skills can include comprehensive API documentation, large datasets, or extensive examples. There's no context penalty for bundled content that isn't used." — [Agent Skills overview (platform)](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- 직접 인용: "A Skill can include dozens of reference files, but if your task only needs the sales schema, that's the one file Claude loads. The rest stay on the filesystem and cost zero tokens." — [Agent Skills overview (platform)](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- 표준 명세의 `assets/` 항목에 "Data files (lookup tables, schemas)" 가 있고, `references/` 는 "Agents load these on demand, so smaller files mean less use of context." 라고 적는다. — [Agent Skills Specification](https://agentskills.io/specification)
- 도메인별 분리 패턴(문서 예시는 `reference/finance.md`, `reference/sales.md` 등을 SKILL.md 가 안내하고 `grep` 으로 찾는 구조). — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- Thariq Shihipar (Anthropic, 2026-06-03 게시). 직접 인용: "A common misconception we hear about skills is that they are \"just markdown files.\" They're actually folders that can include scripts, assets, data, etc. that the agent can discover, explore and manipulate." 그리고 "You should think of the entire file system as a form of context engineering and progressive disclosure. Tell Claude what files are in your skill, and it will read them at appropriate times." — [Lessons from building Claude Code: How we use skills](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/) (claude.com/blog 주소가 이 주소로 리다이렉트된다)
- Claude Code 확장 기능: `` !`command` `` 로 skill 로드 전에 셸 출력을 본문에 끼워 넣을 수 있고, `context: fork` 와 `agent` 로 skill 을 subagent 컨텍스트에서 실행할 수 있다. — [Skills](https://code.claude.com/docs/en/skills)

**표면 간 동기화 한계**
- 직접 인용: "**Custom Skills do not sync across surfaces**." "Claude Code Skills are filesystem-based and separate from both claude.ai and the API." — [Agent Skills overview (platform)](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)

**벤더 간 표준과 다른 도구**
- 직접 인용: "The Agent Skills format was originally developed by Anthropic, released as an open standard, and has been adopted by a growing number of agent products." — [Agent Skills Overview](https://agentskills.io/home)
- 직접 인용: "Claude Code skills follow the Agent Skills open standard, which works across multiple AI tools. Claude Code extends the standard with additional features like invocation control, subagent execution, and dynamic context injection." — [Skills](https://code.claude.com/docs/en/skills)
- OpenAI Codex / ChatGPT (요약 경유, 날짜 없는 페이지): 저장소의 `.agents/skills`(현재 폴더에서 저장소 루트까지), 사용자 `$HOME/.agents/skills`, 관리자 `/etc/codex/skills`, 시스템 번들. 초기 목록은 모델 컨텍스트의 최대 2%(창 크기를 모르면 8,000자)이고, skill 이 많으면 설명을 먼저 줄이고 일부는 경고와 함께 뺀다. skill 은 "build on the open agent skills standard". 배포 형식은 플러그인이라고 적는다. — [Build skills | ChatGPT Learn](https://learn.chatgpt.com/docs/build-skills) (developers.openai.com/codex/skills 가 이 주소로 리다이렉트된다)
- Gemini CLI (요약 경유, 페이지 최종 수정 2026-04-30 으로 2026년 중반 이전): 사용자 `~/.gemini/skills/` 또는 `~/.agents/skills/`, 워크스페이스 `.gemini/skills/` 또는 `.agents/skills/`. 같은 계층에서는 `.agents/skills/` 가 우선한다. 활성화는 `activate_skill` 도구와 사용자 확인을 거친다. `gemini skills install <git URL 또는 로컬 폴더>` 로 설치한다. 같은 페이지는 무료 등급과 Google One 사용자에게 Gemini CLI 가 2026-06-18 에 Antigravity CLI 로 대체됐다고 적는다. — [Gemini CLI Skills](https://geminicli.com/docs/cli/skills/)
- Cursor 계열 (요약 경유, 날짜 없음): cursor.com/docs/context/skills 는 조사일에 docs.grok.com 의 "Grok Build" Agents Window 문서로 리다이렉트됐다. 그 문서는 프로젝트 `.agents/skills/`·`.cursor/skills/`, 사용자 `~/.agents/skills/`·`~/.cursor/skills/` 를 읽고, 호환 경로로 `.claude/skills/`, `.codex/skills/`, `~/.claude/skills/`, `~/.codex/skills/` 를 읽는다고 적는다. `disable-model-invocation` 도 지원한다. GitHub 에서 가져올 때는 skill 단독이 아니라 `.cursor-plugin/marketplace.json` 이 있는 플러그인 형태여야 한다. — [Grok Build: Skills](https://docs.grok.com/build/agents-window/skills)
- AGENTS.md: Claude Code 는 v2.1.277 부터 직접 읽는다. 직접 인용: "Claude Code can read `AGENTS.md` as your project instructions, so a repository already set up for other coding agents works without adding a `CLAUDE.md`, an import, or a setting." 기본값은 작업 폴더와 그 위에 `CLAUDE.md` 가 없을 때만 읽는다("By default, Claude reads `AGENTS.md` only when you have no `CLAUDE.md` in your working directory or above it."). — [How Claude remembers your project](https://code.claude.com/docs/en/memory)
- 2차 자료들은 Claude Code 의 AGENTS.md 지원 여부를 서로 다르게 적는다(2026-05, 2026-08 자료는 "미지원", 2026-11 자료는 "지원"). 위 공식 문서가 이 불일치를 "지원, v2.1.277 이상" 으로 정리한다. — [How Claude remembers your project](https://code.claude.com/docs/en/memory); 반대 서술의 예는 [검색 결과 요약에 나온 2026-05 호환표](https://codylindley.github.io/ai-harness-engineering-compatibility-matrix/)

### Inferences
- 카드 44장(약 176KB)은 "번들 데이터" 로 넣기에 작다. 3단계 구조에 그대로 맞는다: 설명(항상) → SKILL.md(호출 시) → `index.md`(호출 시 1회 읽음, 약 18KB) → 카드 3~5장(필요할 때). 지금 `/ref` 가 하는 일이 이미 이 구조이고, 빠진 것은 경로 이식성뿐이다.
- "한 단계 깊이" 권고와 현재 구조(SKILL.md → index.md → 카드)는 두 단계다. `index.md` 를 SKILL.md 가 직접 읽으라고 지시하고 카드 경로를 `index.md` 가 명시하므로 실무상 문제는 작아 보이지만, 문서가 경고하는 부분 읽기(`head -100`) 위험은 `index.md` 에 해당한다. `index.md` 는 81줄이라 100줄 목차 기준 아래다.
- 가장 싼 "어디서나" 는 `~/.claude/skills/ref/` 에 skill 을 두고 카드 폴더를 그 안에 두거나 `${CLAUDE_SKILL_DIR}` 기준으로 가리키는 것이다. 포장도 버전도 필요 없다. 단점은 기기 간 동기화를 직접 해야 한다는 점이다.
- 다른 도구까지 노린다면 표준 필드(`name`, `description`)만 쓰는 SKILL.md 를 `~/.agents/skills/` 에 두는 것이 공통분모다. Codex 와 Gemini CLI 가 그 경로를 읽고, Cursor 계열 문서는 `~/.claude/skills/` 도 읽는다고 적는다. Claude Code 전용 기능(`$ARGUMENTS`, `${CLAUDE_SKILL_DIR}`, `` !`cmd` ``, `context: fork`)에 기대면 그만큼 이식성이 줄어든다.
- 이 사용자의 세션에는 skill 이 이미 매우 많이 설치돼 있다(로컬 관찰). 목록 예산 1% 를 넘으면 덜 쓰는 skill 의 설명부터 잘리므로, `/ref` 를 모델이 스스로 고르게 두면 설명이 잘려 호출률이 떨어질 수 있다. `/ref` 처럼 사람이 이름으로 부르는 skill 은 `disable-model-invocation: true` 가 비용 0 이면서 이 위험도 피한다.

### Gaps
- Claude Code 가 `.agents/skills/` 또는 `~/.agents/skills/` 를 읽는지 확인하지 못했다. 읽은 skill 위치 표에는 그 경로가 없다.
- agentskills.io 의 Client Showcase 는 동적 페이지라 지원 도구 전체 목록과 개수를 추출하지 못했다.
- Cursor 문서 주소가 왜 Grok Build 문서로 리다이렉트되는지(제품 통합인지 문서 이전인지)는 확인하지 못했다. 리다이렉트는 서버가 준 값이고 검증하지 않았다.
- Codex·Gemini·Grok Build 문구는 요약 모델을 거쳤다. 2%/8,000자 같은 수치는 원문 재확인이 필요하다.
- 한국어 카드의 실제 토큰 수는 재지 않았다. 바이트 수만 있다.

## 3. MCP 서버를 지식 라이브러리 전달 수단으로 쓰기

### Takeaway
공식 문서는 MCP 를 "외부 서비스 연결" 로, skill 을 "지식·워크플로·참조 자료" 로 구분하므로, 로컬 Markdown 카드 44장은 skill 쪽 용도에 해당한다. MCP 가 이기는 조건은 원격 호스팅, 인증, 파일 시스템이 없는 클라이언트, 서버 쪽 검색이 필요할 때이고, 2026년 말에는 MCP 서버가 skill 자체를 제공하는 베타 기능도 생겼다.

### Cited Findings
- 직접 인용: "MCP connects Claude to external services. Skills extend what Claude knows, including how to use those services effectively." 표에서 MCP 는 "Protocol for connecting to external services", Skill 은 "Knowledge, workflows, and reference material". — [Extend Claude Code](https://code.claude.com/docs/en/features-overview)
- MCP 를 더하는 신호. 직접 인용: "You keep copying data from a browser tab Claude can't see | Connect that system as an MCP server". — [Extend Claude Code](https://code.claude.com/docs/en/features-overview)
- 컨텍스트 비용: tool search 가 기본으로 켜져 있다. 직접 인용: "Tool search keeps MCP context usage low by deferring tool definitions until Claude needs them. Only tool names and server instructions load at session start, so adding more MCP servers has minimal impact on your context window." — [MCP](https://code.claude.com/docs/en/mcp)
- 서버 instructions 와 미리 로드되는 도구 설명은 4,096자에서, tool search 로 로드되는 도구 설명은 16,384자에서 잘린다. — [MCP](https://code.claude.com/docs/en/mcp)
- 출력 한도: 도구 출력이 10,000 토큰을 넘으면 경고, 기본 최대 25,000 토큰(`MAX_MCP_OUTPUT_TOKENS`), 50,000자를 넘는 텍스트 결과는 파일로 저장된다. — [MCP](https://code.claude.com/docs/en/mcp)
- Resources: `@server:protocol://resource/path` 로 참조하면 첨부로 들어온다. 서버가 지원하면 Claude Code 가 리소스 목록·읽기 도구를 자동 제공한다. — [MCP](https://code.claude.com/docs/en/mcp)
- Prompts: MCP prompt 는 `/servername:promptname (MCP)` 로 나열되고 `/mcp__servername__promptname` 으로도 실행된다. — [MCP](https://code.claude.com/docs/en/mcp)
- 범위: local·user 는 `~/.claude.json`, project 는 저장소의 `.mcp.json`. user scope 는 "available across all projects on your machine". — [MCP](https://code.claude.com/docs/en/mcp)
- MCP 서버가 skill 을 제공하는 기능("Use skills from MCP servers"): 공개 베타, Claude Code v2.1.331 이상, skill 이름은 `<server>:<skill>`. 한도는 서버당 skill 100개, 텍스트 파일당 100 KB, skill 당 400 KB. Fable 모델 또는 Opus 4.8·Sonnet 5·Haiku 5.5 이상이 필요하고, 클라우드 세션·`claude -p`·Agent SDK 등에서는 지원되지 않는다. — [MCP](https://code.claude.com/docs/en/mcp)
- 사례, Context7: 설정 모드가 2개다. MCP 모드는 `resolve-library-id` 와 `query-docs` 도구를 등록하고, "CLI + Skills" 모드는 `find-docs` skill 을 설치해 `ctx7` CLI 명령으로 문서를 가져오며 MCP 가 필요 없다(요약 경유). — [Context7 CLI docs](https://context7.com/docs/clients/cli.md)
- 플러그인에 MCP 서버를 넣으면 플러그인이 켜진 모든 세션에서 서버 프로세스가 함께 뜬다. — [Plugins overview](https://code.claude.com/docs/en/plugins)

### Inferences
- 로컬 파일 44개를 읽는 데는 Read 도구로 충분하므로 MCP 서버는 얻는 것 없이 유지 비용(서버 코드, 런타임 의존성, 프로세스, 스키마)만 더한다. "실험적이고 고치기 싼" 조건과 반대 방향이다.
- MCP 가 맞아지는 조건: (1) 로컬 파일 시스템이 없는 표면(claude.ai 채팅, 모바일, 클라우드 세션)에서 써야 한다, (2) 여러 사람이 설치 없이 URL 하나로 쓴다, (3) 카드가 수백~수천 장으로 늘어 `index.md` 한 번 읽기로는 감당이 안 돼 서버 쪽 검색이 필요하다. 현재 규모(44장, 색인 18KB)는 셋 다 아니다.
- Context7 이 MCP 와 별도로 "CLI + skill" 모드를 제공한다는 사실은, 문서 검색 같은 지식 전달도 skill + CLI 로 충분한 경우가 많다는 방증이다. 다만 Context7 문서는 그 모드를 만든 이유나 토큰 비교를 적지 않았다.
- MCP 를 택하더라도 "MCP skills" 베타는 지원 표면이 좁고 조건이 많아 지금 의존하기에는 이르다.

### Gaps
- skill 과 MCP 의 토큰 비용을 같은 작업으로 비교한 1차 자료(Anthropic 측정치)는 찾지 못했다.
- Context7 의 MCP 도구 이름은 자료마다 다르다(`get-library-docs` 와 `query-docs`). 현행 공식 CLI 문서는 `query-docs` 다. 버전별 변경 이력은 확인하지 못했다.
- 개인 Markdown 지식 라이브러리를 MCP 로 제공하는 다른 대표 사례(예: 노트 앱 계열 서버)는 조사하지 못했다.

## 4. Subagent 와 hook 을 전달 수단으로 쓰기

### Takeaway
hook 은 출력을 돌려주지 않으면 컨텍스트 비용이 0 이고 SessionStart·UserPromptSubmit 에서 문자열을 주입할 수 있지만 문자열당 10,000자 상한이 있어 "포인터" 용도로만 맞다. subagent 는 카드를 자기 컨텍스트에서 읽고 요약만 돌려주므로 메인 컨텍스트를 지키지만, 설명이 메인 세션에 상주하고 결과가 요약으로 한 번 걸러진다.

### Cited Findings

**Hook**
- 직접 인용(표): Hooks 는 "On trigger" 에 로드되고 "Nothing (runs externally)", 비용은 "Zero, unless hook returns additional context". — [Extend Claude Code](https://code.claude.com/docs/en/features-overview)
- 주입 방법(요약 경유): `UserPromptSubmit`, `SessionStart` 등에서 exit 0 의 일반 stdout 이 컨텍스트로 들어가고, JSON 의 `additionalContext` 는 system reminder 로 감싸져 hook 이 실행된 지점에 삽입된다. SessionStart 는 "at the start of the conversation, before the first prompt", UserPromptSubmit 은 "alongside the submitted prompt". — [Hooks reference](https://code.claude.com/docs/en/hooks)
- 상한(요약 경유): "A hook's `additionalContext`, `systemMessage`, and `initialUserMessage` strings, and its plain stdout, are capped at 10,000 characters". 넘으면 파일로 저장되고 경로와 앞 2,000자 미리보기로 바뀐다. "Claude Code doesn't ask Claude to read the file, so keep anything Claude must always see within the cap." — [Hooks reference](https://code.claude.com/docs/en/hooks)
- SessionStart matcher 값: `startup`, `resume`, `clear`, `compact`, `fork`. UserPromptSubmit 은 matcher 가 없어 매번 실행된다. — [Hooks reference](https://code.claude.com/docs/en/hooks)
- 정의 위치: `~/.claude/settings.json`(모든 프로젝트), `.claude/settings.json`, `.claude/settings.local.json`, 관리 정책, 플러그인 `hooks/hooks.json`, skill frontmatter, subagent frontmatter. — [Hooks reference](https://code.claude.com/docs/en/hooks)
- 용도 구분. 직접 인용: "**Use a hook** when the action must happen the same way every time and doesn't need Claude to think." 그리고 "**Use a skill** when Claude should decide how to apply the steps, or when the content is knowledge rather than a script." — [Extend Claude Code](https://code.claude.com/docs/en/features-overview)
- skill 에 붙는 on-demand hook (Thariq Shihipar, 2026-06-03). 직접 인용: "Skills can include hooks that are only activated when the skill is called, and that only last for the duration of the session." — [Lessons from building Claude Code: How we use skills](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)

**Subagent**
- 직접 인용(표): Subagent 는 "Isolated execution context that returns summarized results", 쓰는 때는 "Context isolation, parallel tasks, specialized workers", 예시는 "Research task that reads many files but returns only key findings". — [Extend Claude Code](https://code.claude.com/docs/en/features-overview)
- 직접 인용: "The subagent might read dozens of files or run extensive searches, but your main conversation only receives a summary." — [Extend Claude Code](https://code.claude.com/docs/en/features-overview)
- 전환 신호. 직접 인용: "A side task floods your conversation with output you won't reference again | Route it through a subagent". — [Extend Claude Code](https://code.claude.com/docs/en/features-overview)
- 범위와 우선순위(요약 경유): 관리 설정(1) > `--agents` CLI(2) > `.claude/agents/`(3) > `~/.claude/agents/`(4, "All your projects") > 플러그인 `agents/`(5). — [Subagents](https://code.claude.com/docs/en/sub-agents)
- `skills` 필드는 skill 본문 전체를 시작 때 주입한다(요약 경유: "The full skill content is injected, not only the description."). `memory` 필드는 `user`(`~/.claude/agent-memory/<name>/`)·`project`·`local` 범위의 지속 메모리를 켠다. `omitClaudeMd: true` 는 CLAUDE.md 없이 시작한다. — [Subagents](https://code.claude.com/docs/en/sub-agents)
- 시작 컨텍스트(요약 경유): 자체 시스템 프롬프트, 위임 프롬프트, CLAUDE.md 계층, git 상태, 미리 로드한 skill. "It doesn't see your conversation history, the skills you've already invoked, or the files Claude has already read." — [Subagents](https://code.claude.com/docs/en/sub-agents)
- 설명의 상주 비용(요약 경유): "Those descriptions take up context, so keep them short." 사용자 정의 subagent 설명 합계가 15,000 토큰을 넘으면 시작 때 경고가 뜬다. — [Subagents](https://code.claude.com/docs/en/sub-agents)
- skill 을 subagent 에서 실행: frontmatter `context: fork` 와 `agent`. — [Skills](https://code.claude.com/docs/en/skills)
- skill 과 subagent 를 나누는 기준 (Michael Segner, Anthropic, 2026-06-18, 요약 경유): subagent 는 "when a side task like deep search, a log analysis pass, or a dependency audit would clutter your main conversation" 일 때, skill 은 단계별로 메인 스레드에서 보고 싶은 절차일 때. — [Steering Claude Code](https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more)

### Inferences
- `index.md` 는 18,382바이트라 hook 으로 통째로 주입할 수 없다(10,000자 상한). hook 으로 할 수 있는 일은 "이런 작업이면 `/ref` 를 써라" 같은 1~2줄 포인터다. 그런데 그 역할은 skill 설명이 이미 한다. 포인터 hook 은 skill 설명이 예산에서 잘릴 때의 보완책 정도다.
- UserPromptSubmit 주입은 매 프롬프트에 붙으므로 사실상 상시 로드 지침과 같은 비용 구조가 된다. SessionStart 는 세션당 1회지만 모든 프로젝트의 모든 세션에 붙는다. 둘 다 "쓸 때만 비용" 이라는 이 라이브러리의 장점을 깎는다.
- "librarian" subagent 는 카드 본문(3~5장)을 메인 컨텍스트에 올리지 않는 장점이 있지만, `/ref` 의 산출물은 사용자가 직접 읽고 고칠 "추천 프롬프트 + 카드를 쓰지 않은 프롬프트" 다. 요약으로 한 번 걸러지면 카드의 정확한 문구와 출처 링크가 빠질 위험이 있다. 카드 3~5장은 양이 작아 격리의 이득도 작다. 카드가 늘어 한 번에 수십 장을 훑어야 할 때 `context: fork` 로 전환하는 선택지로 남겨 두면 된다.
- subagent 의 `memory: user` 는 "어느 카드가 실제로 쓰였나" 같은 사용 기록을 모든 프로젝트에 걸쳐 쌓는 용도로 쓸 수 있다. 다만 이 저장소의 `log.md` 와 역할이 겹친다.

### Gaps
- hook 문서는 길이(약 30만 자) 때문에 SessionStart·UserPromptSubmit 전용 절을 직접 읽지 못했다. 위 인용은 일반 절과 요약 표에서 나왔다.
- "지식 라이브러리를 subagent 로 전달" 하는 구성을 Anthropic 이 직접 권하거나 측정한 자료는 찾지 못했다.
- SessionStart hook 주입 내용이 prompt cache 에 미치는 영향은 확인하지 못했다.

## 5. Anthropic 의 지침: 상시 로드 지침의 비용, skill 과다, Claude 5 세대용 skill 작성

### Takeaway
Anthropic 문서는 상시 로드 지침이 "매 요청" 비용을 내고 길어질수록 준수율이 떨어진다고 명시하며(CLAUDE.md 200줄 목표), skill 은 설명만 상주시키되 그 목록에도 예산(컨텍스트의 1%)이 있어 skill 이 많으면 설명이 잘린다고 적는다. skill 작성 지침의 핵심은 "Claude 가 이미 아는 것은 쓰지 말고, 목표와 제약을 주고, 실패에서 얻은 gotcha 를 쌓으라" 이다.

### Cited Findings

**상시 로드 지침의 비용**
- 직접 인용(표): CLAUDE.md 는 "Session start" 에 "Full content of each file that loads at session start" 가 로드되고 비용은 "Every request". — [Extend Claude Code](https://code.claude.com/docs/en/features-overview)
- 직접 인용: "**Size**: target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence." — [How Claude remembers your project](https://code.claude.com/docs/en/memory)
- import 는 비용을 줄이지 않는다. 직접 인용: "Imports help you organize a long file but don't reduce its context cost, because imported files load together with the CLAUDE.md that imports them." 재귀 import 는 최대 4단계다. — [How Claude remembers your project](https://code.claude.com/docs/en/memory)
- 직접 인용: "Every feature you add consumes some of Claude's context. Too much can fill up your context window, but it can also add noise that makes Claude less effective; skills may not trigger correctly, or Claude may lose track of your conventions." — [Extend Claude Code](https://code.claude.com/docs/en/features-overview)
- Michael Segner (Anthropic, 2026-06-18, 요약 경유): 루트 CLAUDE.md 의 비용은 "High. Every line costs tokens whether relevant or not." 이고 이는 "dilutes adherence to the instructions that actually matter." — [Steering Claude Code](https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more)
- 직접 인용: "The context window is a public good. Your Skill shares the context window with everything else Claude needs". — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- 지식은 CLAUDE.md 가 아니라 skill 로. 직접 인용: "**Put it in a skill** if it's reference material Claude needs sometimes (API docs, style guides) or a workflow you trigger with `/<name>`". 그리고 "Unlike CLAUDE.md content, a skill's body loads only when it's used, so long reference material costs almost nothing until you need it." — [Extend Claude Code](https://code.claude.com/docs/en/features-overview), [Skills](https://code.claude.com/docs/en/skills)

**skill 이 너무 많을 때**
- 목록 예산과 잘림 순서는 2절에 인용했다("The budget scales at 1% of the model's context window... drops descriptions starting with the skills you invoke least"). — [Skills](https://code.claude.com/docs/en/skills)
- 진단 도구: `/doctor` 가 목록의 컨텍스트 비용과 큰 기여자를 추정하고, `/skill-doctor` 가 끌 만한 skill 을 찾는다. — [Skills](https://code.claude.com/docs/en/skills)
- 직접 인용: "If descriptions are vague or overlap, Claude may load the wrong skill or miss one that would help." — [Extend Claude Code](https://code.claude.com/docs/en/features-overview)
- Thariq Shihipar (2026-06-03). 직접 인용: "For smaller teams working across relatively few repos, checking your skills into repos works well. But every skill that is checked in also adds a little bit to the context of the model. As you scale, an internal plugin marketplace allows you to distribute skills and let your team decide which ones to install, as well as include a setup flow." — [Lessons from building Claude Code: How we use skills](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)
- 같은 글, 범위가 넓은 skill 에 대해: "the ones that try to do too much straddle several and confuse the agent." — [Lessons from building Claude Code: How we use skills](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)
- platform 문서는 다수 설치를 전제한다. 직접 인용: "Claude uses it to choose the right Skill from potentially 100+ available Skills." — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)

**skill 작성 지침**
- 직접 인용: "**Default assumption:** Claude is already very smart. Only add context Claude doesn't already have." — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- Thariq Shihipar. 직접 인용: "Claude already knows how to code and can read your codebase. A skill that restates what Claude would do by default adds context without adding value. If you're publishing a skill that is primarily about knowledge, focus on information that pushes Claude out of its normal way of thinking." — [Lessons from building Claude Code: How we use skills](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)
- 설명은 요약이 아니라 호출 조건이다. 직접 인용: "the description field is not a summary, it's a description of when to trigger this skill." — [Lessons from building Claude Code: How we use skills](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)
- 설명은 3인칭으로 쓴다. 직접 인용: "**Always write in third person**. The description is injected into the system prompt, and inconsistent point-of-view can cause discovery problems." — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- gotcha. 직접 인용: "The highest-signal content in any skill is the Gotchas section. These sections should be built up from common failure points that Claude runs into when using your skill." — [Lessons from building Claude Code: How we use skills](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)
- 지나친 구체화 금지. 직접 인용: "Claude will generally try to stick to your instructions, and because skills are so reusable you'll want to be careful of being too specific in your instructions. Give Claude the information it needs, but give it the flexibility to adapt to the situation." 그림 설명: "State the goal and the constraints, not every step." — [Lessons from building Claude Code: How we use skills](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)
- 자유도는 작업의 취약성에 맞춘다(높음: 텍스트 지침, 낮음: 정해진 스크립트). — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- 모델별 시험. 직접 인용: "Skills act as additions to models, so effectiveness depends on the underlying model. Test your Skill with all the models you plan to use it with." 그리고 "**Claude Opus** (powerful reasoning): Does the Skill avoid over-explaining?" — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- 시간에 민감한 정보를 피하고 "old patterns" 절로 분리한다. — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- 평가 먼저. 직접 인용: "**Create evaluations BEFORE writing extensive documentation.**" Claude Code 쪽 도구로는 `claude plugin eval`(플러그인 유무 비교)과 skill-creator 플러그인의 `evals/evals.json` 이 있다. — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), [Skills](https://code.claude.com/docs/en/skills)
- 호출됨과 효과 있음은 다르다. 직접 인용: "Seeing a skill trigger tells you Claude found it, not that it did what you intended." — [Skills](https://code.claude.com/docs/en/skills)
- Agent Skills 지원 모델 목록에 `claude-fable-5-2`, `claude-mythos-5-2`, `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5` 등 5 세대가 들어 있고 "Agent Skills are available on every model." 이라고 적는다. — [Agent Skills overview (platform)](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)

### Inferences

**종합 비교 (위 1~5절의 인용에서 도출. 이 프로젝트 기준의 판단이다)**

| 방식 | 상시 컨텍스트 비용 | 쓸 때 비용 | 유지 비용 | 이식성 | 카드 수정이 반영되는 경로 |
|---|---|---|---|---|---|
| 저장소 로컬 skill (현재) | 그 저장소에서만 설명 2개 | SKILL.md + index.md + 카드 3~5장 | 없음 | 그 저장소, 또는 절대 경로가 우연히 맞는 곳 | 즉시 |
| 사용자 skill `~/.claude/skills/` | 모든 프로젝트에서 설명(또는 `disable-model-invocation` 으로 0) | 같음 | 낮음. 기기 간 동기화는 직접 | 이 기기의 모든 프로젝트. 클라우드 세션은 제외 | 즉시(세션 안 변경 감지) |
| skills 디렉터리 플러그인, 또는 로컬 경로 마켓플레이스 | 같음 | 같음 | 낮음. `plugin.json` 1개 | 이 기기의 모든 프로젝트 | 다음 세션 또는 `/reload-plugins`. 버전 불필요 |
| 비공개 GitHub 마켓플레이스 플러그인 | 같음 + 켜 둔 모든 세션 | 같음 | 중간. `marketplace.json`, 버전 정책, 자동 업데이트 켜기, git 자격 증명 | 여러 기기. claude.ai 동기화 경로도 가능 | push → 자동 업데이트(기본 꺼짐) 또는 수동 update → 캐시 복사 |
| `.agents/skills` 표준 SKILL.md | 도구마다 설명 | 같음 | 낮음~중간. Claude 전용 문법을 못 씀 | Codex, Gemini CLI, Cursor 계열까지 | 도구마다 다름 |
| MCP 서버 | 도구 이름 + 서버 instructions(4,096자 이내) | 호출 결과(기본 최대 25,000 토큰) | 높음. 서버 코드·런타임·프로세스 | MCP 클라이언트 전반, 원격이면 파일 시스템 없는 표면까지 | 서버 배포 방식에 따름 |
| SessionStart / UserPromptSubmit hook | 0, 단 주입하면 세션마다 또는 프롬프트마다 | 주입 문자열(10,000자 이내) | 낮음~중간. 스크립트 | 사용자 설정 또는 플러그인 범위 | 스크립트가 읽는 파일에 따름 |
| librarian subagent | 설명 상주 | 메인에는 요약만. 본문은 별도 컨텍스트 | 중간. 프롬프트 설계, 요약 손실 관리 | 사용자·플러그인 범위 | 즉시 |

- (a) 와 (b) 는 양자택일이 아니다. 공식 문서의 단계(standalone → 사용자 skill 또는 제자리 로드 플러그인 → 마켓플레이스)를 따르면 각 단계가 되돌리기 쉽다. "실험적이고 고치기 싼" 조건에 가장 맞는 다음 한 걸음은 제자리 로드 방식(사용자 skill 또는 skills 디렉터리 플러그인)이고, 마켓플레이스는 두 번째 기기나 두 번째 사용자가 생길 때의 선택지다.
- 이 저장소 CLAUDE.md 의 "카드를 CLAUDE.md 에 `@import` 하지 않는다" 규칙은 공식 문서의 "imported files load together with the CLAUDE.md that imports them" 과 일치한다. 어느 배포 방식을 택해도 카드 본문을 상시 로드로 옮기면 안 된다는 뜻이다.
- "Claude 는 이미 똑똑하다" 와 "기본 행동을 되풀이하는 skill 은 가치 없이 컨텍스트만 더한다" 는 지침은 `/ref` 가 이미 가진 장치(카드를 쓴 프롬프트와 카드를 쓰지 않은 프롬프트를 나란히 보여 주기)를 정당화한다. 배포 범위를 넓히기 전에 `claude plugin eval` 의 플러그인 유무 비교로 카드가 실제로 결과를 바꾸는지 재는 것이 Anthropic 지침의 순서("evaluations BEFORE")와 맞는다.
- 카드의 `half_life`·`review_by` 필드는 "시간에 민감한 정보를 피하라" 는 지침에 대한 이 프로젝트의 대응이다. 캐시 복사형 배포는 낡은 카드가 설치본에 남는 경로를 하나 더 만들므로, 그 방식에서는 자동 업데이트 설정이 선택이 아니라 필수 조건이 된다.

### Gaps
- Boris Cherny 와 Cat Wu 의 1차 발언(게시물, 인터뷰)은 이번 조사에서 직접 가져오지 못했다. 팀 구성원의 1차 자료는 Thariq Shihipar 의 블로그 글 1건과 Michael Segner 의 글 1건뿐이다.
- Thariq 글의 게시일은 블로그 기준 2026-06-03 이다. 2차 자료는 원래 X 스레드가 2026-03-17 이라고 적는데 원 스레드는 확인하지 못했다.
- Claude 5 세대 전용 skill 작성 지침은 찾지 못했다. platform 의 best practices 페이지는 모델을 Haiku·Sonnet·Opus 로만 구분하고 5 세대를 따로 다루지 않는다. 검색 결과로는 platform 문서에 모델별 프롬프트 페이지(Fable 5, Opus 5 등)가 있고 "instruction following", "over-verification" 같은 항목을 다룬다고 나오지만, 그 페이지를 직접 읽지 않았으므로 내용을 인용할 수 없다.
- "skill 이 몇 개를 넘으면 호출 정확도가 떨어진다" 는 수치는 찾지 못했다. 문서가 주는 것은 목록 예산(1%)과 잘림 순서뿐이다.
- `anthropics/skills`, `anthropics/claude-code` 저장소와 Anthropic 엔지니어링 블로그 원문("Equipping agents for the real world with Agent Skills")은 직접 읽지 않았다.
