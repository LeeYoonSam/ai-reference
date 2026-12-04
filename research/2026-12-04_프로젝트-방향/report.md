# 카드를 늘리지 말고 실험대로 바꿔라

## 검수에서 찾은 정정 (2026-12-04)

이 보고서를 쓴 뒤에 별도 세션 4개가 검수했고 판정 세션 1개가 걸렀다. 본문은 그날의 조사 결과로 그대로 둔다. 본문과 아래 줄이 다르면 아래 줄이 맞다. 현재 방향과 계획은 `DESIGN.md` 19절이다.

**이 보고서가 답하지 않은 것**

- 이 보고서가 답한 질문은 배포 범위와 검증이다. "범용 AI Agent 가 무슨 일을 하나" 와 "여러 기기를 어떻게 운영하나" 는 조사하지 않았다.
- 소유자는 보고서 뒤에 "공개 배포는 고려하지 않는다. 개인 기기 여러 대의 로컬 전체에서 쓴다" 고 정했다. 공개 여부를 다룬 부분은 판단에 쓰지 않는다.

**쓰지 않는 부분**

- 결론의 판정식("셋이 모두 0이면")은 쓰지 않는다. 추천되지 않은 카드 수는 0이 좋은 값이라서 조건이 발동하지 않는다. 현행은 `DESIGN.md` 19.4절이다.
- 실행 계획 1~6번과 8번은 2026-12-04 에 끝났다. 5번의 Fable 5 인용 대조도 끝났다. "기존 보고서가 인용한 문장을 이번에 찾지 못했다" 문단의 앞부분은 같은 문단 끝의 확인으로 해소됐다.
- 실행 계획 7번과 9번(`claude plugin eval` 로 재기)은 그대로 할 수 없다. `/ref` 는 사람이 부를 때만 동작하므로 모델이 스스로 부르지 못해 차이가 0으로 나온다. 이 도구는 plugin 있음과 없음만 재고, 9번의 변형 2개 비교와 맞지 않는다.
- "`retired` 카드를 `index.md` 에서 뺀다" 는 채택하지 않았다. 검사가 모든 카드가 index 에 있기를 요구한다.

**과장했거나 근거가 약한 주장**

- "큰 skill 묶음의 유지보수자들이 줄이는 쪽으로 움직였다" 의 근거는 superpowers 와 gstack 2곳이다. 조사 노트는 skill 수를 늘리는 쪽(wshobson/agents, ECC)도 있다고 적는다. superpowers v5.1.0 과 v6.1.0 은 2026년 상반기다. v6.4.1 은 skill 을 지운 것이 아니라 다시 만든 사례다.
- "이 프로젝트만 가진 것" 과 "조사한 약 25개 저장소 가운데 없었다" 는 "찾지 못했다" 를 넓혀 쓴 것이다. 25개 중 7개 이상은 스타 수만 봤다. 유통기한 필드는 커뮤니티 글과 작은 도구 몇 개에 다른 사례가 있다.
- "범용 카드는 모델이 이미 아는 내용일 위험이 크다" 는 노트에서 "일 수 있다. 비교로 확인할 수 있다" 다. 같은 노트는 사람이 선별한 지침이 평균적으로 이득이라는 연구(검색 요약)를 카드 쪽 근거로 읽었다.
- "중앙 저장소는 오해" 와 "Avoid stating the obvious" 는 원문에서 CLAUDE.md 에 대한 문장이다. 필요할 때만 읽는 카드에 대한 반대 근거가 아니다. 노트는 이 문장을 현재 구조를 지지하는 쪽으로 읽었다.
- Karpathy gist 댓글(0.64 대 0.88)을 노트는 "원천을 보관한다" 원칙을 지지하는 근거로 읽었다. knowledge-wiki README 가 직접 잰 "정제 층이 이득" 수치는 본문에서 빠졌다.
- "사람이 선별하지 않은 지침은 효과가 없거나 해롭다는 연구가 있다" 는 검색 요약으로만 확인했다. "해롭다" 쪽 연구는 판에 따라 "개선 없음" 이다.
- 역할 문장 규칙을 유지하는 근거 3개 중 2개가 약하다. superpowers 는 페르소나를 프롬프트 템플릿으로 옮겼다. gstack 의 인용은 "시험이 이득을 보일 여지를 거의 주지 않았다" 는 뒤 절반이 빠졌다.
- "붙여 넣기 단계가 있는 장치는 없다" 의 범위는 Skills 문서 1쪽이다. Console 의 prompt improver 와 prompt generator 의 현황은 확인하지 못했다.

**표시가 빠졌거나 값이 틀어진 곳**

- Plugin evals 인용 3개("Catch regressions…", "a `Δ` near zero…", 격리 실행)는 조사자가 직접 읽지 않았다. 하위 조사의 문서 인용이다.
- 배포 방식 비교표는 전체가 조사 노트의 추론이다. `--plugin-dir` 은 한 세션만 로드한다. 개인 skill 폴더는 카드 수정이 바로 반영된다.
- 조사 노트는 "기기가 2대 이상이면 비공개 마켓플레이스가 맞다" 고 추론했다. 이 보고서는 clone 과 `git pull` 을 골랐고 그 차이를 표시하지 않았다. clone 방식의 비용(기기마다 `log.md` 가 갈라진다, pull 을 잊으면 옛 카드를 추천한다)은 다루지 않았다.
- `.agents/skills` 경로의 출처는 Agent Skills Specification 이 아니라 Codex 와 Gemini CLI 문서다(요약 경유). Claude Code 가 그 경로를 읽는지는 확인하지 못했다.
- 수동 비교 0건의 원인을 "3단계의 번거로움" 으로 본 것은 가설이다. 5주 동안 `/ref` 를 몇 번 불렀는지 기록이 없어서, 쓰지 않은 것이 원인일 수 있다.

ai-reference 는 공개 범용 프로젝트로 넓히지 않는다. 소유자 1명이 자기 모든 프로젝트에서 쓰는 개인 실험대로 바꾼다. 바꾸는 것은 세 가지다. 첫째, `/ref` 를 저장소 밖에서도 제자리 로드되게 포장한다. 둘째, 5주 동안 0건이던 수동 비교를 자동 기록과 세션 안 가림 비교로 바꾼다. 셋째, 카드와 skill 을 "끄는 방법과 종료일이 있는 실험" 으로 다룬다. 이유는 네 가지다. Claude Code 공식 문서는 혼자 쓰는 동안 standalone 이나 제자리 로드를 권한다. 배포 범위를 넓히면 버전, 신뢰, 지원 의무가 붙어 폐기 속도가 느려진다. 큰 skill 묶음의 유지보수자들은 2026년 하반기에 스스로 줄이고 지우는 쪽으로 움직였다. 사람이 선별하지 않은 지침은 효과가 없거나 해롭다는 연구가 있다. 이 프로젝트만 가진 것은 카드 내용이 아니다. 사용 시점 비교, 사전 만료, 근거 등급이라는 틀이다. 다만 그 틀의 핵심인 사용 시점 비교는 아직 한 번도 작동하지 않았다. 다음 4주는 이 틀이 실제로 도는지 확인하는 기간이다. 돌지 않으면 그 장치를 폐기하는 것도 이 계획에 들어 있다.

이 보고서는 조사 노트 4개를 종합했다. 노트에서 "검색 요약", "요약 경유", "확인하지 못함" 으로 표시된 주장은 본문에서도 그렇게 표시한다. 표시가 없는 인용은 조사자가 2026-12-04 에 원문을 직접 읽은 것이다. "추론" 이라고 적은 문장은 근거에서 끌어낸 판단이고 출처가 직접 말한 것이 아니다.

## 범위는 "나의 모든 프로젝트" 까지만 넓힌다

질문 1의 두 선택지는 양자택일이 아니다. 공식 문서에 그 사이 단계가 있다. 문서는 "Keep that standalone setup while it serves one project or only you. Make a plugin when you want to share the setup with others, install it in several projects, or publish versioned releases." 라고 쓴다 ([Create a plugin](https://code.claude.com/docs/en/plugins/create.md)). 마켓플레이스 문서는 혼자 쓰는 경우를 다른 경로로 보낸다. "**Using a plugin yourself**: load it with `--plugin-dir` or save it in your skills directory." ([Create a marketplace](https://code.claude.com/docs/en/plugin-marketplaces)). 이 프로젝트는 "A second repository needs the same setup" 신호에는 이미 닿았다 ([Extend Claude Code](https://code.claude.com/docs/en/features-overview)). 두 번째 사용자 신호에는 닿지 않았다. 따라서 다음 한 걸음은 마켓플레이스가 아니라 제자리 로드다.

제자리 로드를 고르는 이유는 수정 비용이다. 일반 마켓플레이스 플러그인은 설치할 때 캐시로 복사된다. 문서는 "Files outside the plugin directory aren't copied" 라고 쓴다. 로컬 경로로 추가한 마켓플레이스의 상대 경로 플러그인은 복사되지 않는다. "Your edits to the source directory take effect at the next session start or `/reload-plugins`, and you don't need to increase the version." ([Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)). 캐시 복사 방식은 낡은 카드가 설치본에 남는 경로를 하나 더 만든다. 제3자 마켓플레이스는 자동 업데이트가 기본으로 꺼져 있고, `version` 을 고정하면 새 커밋이 전달되지 않는다 ([Host and maintain a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md)). 레거시를 막으려는 프로젝트가 고를 배포 방식이 아니다.

| 방식 | 상시 비용 | 카드 수정이 닿는 경로 | 1인 유지 비용 | 판단 |
|---|---|---|---|---|
| 저장소 로컬 skill (현재) | 이 저장소에서만 설명 2개 | 즉시 | 없음 | 다른 프로젝트에서 못 쓴다. 고정 경로가 깨졌다. |
| 개인 범위 제자리 로드 (로컬 경로 마켓플레이스, `--plugin-dir`, 개인 skill 폴더) | 모든 프로젝트에서 설명 1개. `disable-model-invocation` 이면 0 | 다음 세션 | 낮음 | **추천** |
| 비공개 GitHub 마켓플레이스 | 같음 | push, 자동 업데이트 켜기, 캐시 복사 | 중간 | clone 없는 기기나 두 번째 사용자가 생길 때 |
| `.agents/skills` 표준 skill | 도구마다 설명 | 도구마다 다름 | 낮음~중간 | 다른 하니스를 실제로 쓸 때 |
| MCP 서버 | 도구 이름과 서버 설명 | 서버 배포에 따름 | 높음 | 카드 수백 장이거나 파일 시스템 없는 표면일 때 |
| SessionStart hook 주입 | 모든 세션 | 스크립트 | 낮음~중간 | 쓰지 않는다 |

표의 판단 칸은 추론이다. 비용과 경로 칸은 공식 문서에서 왔다 ([Plugins overview](https://code.claude.com/docs/en/plugins), [Skills](https://code.claude.com/docs/en/skills), [MCP](https://code.claude.com/docs/en/mcp)). MCP 는 지금 맞지 않는다. 공식 문서가 MCP 를 "Protocol for connecting to external services" 로, skill 을 "Knowledge, workflows, and reference material" 로 나눈다 ([Extend Claude Code](https://code.claude.com/docs/en/features-overview)). 카드 44장은 176KB 이고 Read 도구로 충분하다. hook 주입도 맞지 않는다. hook 문자열은 10,000자에서 잘리는데(요약 경유) `index.md` 는 18,382바이트다 ([Hooks reference](https://code.claude.com/docs/en/hooks)).

공개로 넓히지 않는 이유는 세 가지다. **첫째, 넓히면 버리기 어려워진다.** plugin 의 `defaultEnabled` 를 나중에 바꿔도 기존 사용자 설정은 바뀌지 않는다. 이름을 바꾸면 기존 설치가 깨진다 ([Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference), [Host and maintain a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md)). 빠르게 적용하고 폐기하려는 목표와 반대 방향이다. **둘째, 참고 자료형은 설치형처럼 퍼지지 않는다.** 스타 상위 묶음은 "설치 한 줄에 워크플로 전체" 를 준다. obra/superpowers 는 332,277, garrytan/gstack 은 143,388 이다. 참고 자료형인 simonw/til 은 1,472 다(모두 2026-12-04 GitHub API 조회. [superpowers](https://github.com/obra/superpowers), [gstack](https://github.com/garrytan/gstack), [simonw/til](https://github.com/simonw/til)). 스타는 사용량이 아니다. 설치 수와 이탈률은 어느 프로젝트에서도 공개 수치를 찾지 못했다. **셋째, 범용 카드는 모델이 이미 아는 내용일 위험이 크다.** Anthropic 은 "It's best when skills encode particular opinions, knowledge, or best practices that are particular to you, your team, or product." 라고 쓴다. 같은 글은 "모든 관행의 중앙 저장소" 를 오해라고 부른다 ([Thariq Shihipar, 2026-07-24](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/)). skill 작성 지침도 "Only add context Claude doesn't already have." 라고 쓴다 ([Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)).

일반화할 수 있는 것이 있다면 카드가 아니라 틀이다. 조사한 약 25개 저장소 가운데 사용 시점마다 지침을 쓴 판과 안 쓴 판을 나란히 주는 프로젝트는 없었다. 항목마다 만료 필드를 미리 붙이는 것도 공식 스펙과 주요 묶음에 없었다. SKILL.md 의 필수 필드는 `name` 과 `description` 뿐이다 ([Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)). Fabric 은 내장 패턴과 사용자 패턴을 물리적으로 나누고 사용자 패턴을 갱신에서 제외한다 ([Fabric README](https://github.com/danielmiessler/Fabric)). "틀은 공용, 카드는 개인" 으로 나눌 선례다. 다만 이 빈틈이 수요가 없어서 비어 있을 가능성을 배제할 근거가 없다. "찾지 못했다" 의 범위는 영어권 검색 10여 회다. 그래서 틀의 공개는 지금 하지 않고 조건부로 미룬다.

## 가장 쓸모가 큰 사용자는 소유자 자신이고, 쓰는 자리는 작업하던 세션이다

질문 3에 대한 직접 증거는 약하다. "프롬프트를 추천받아 새 세션에 붙여 넣는" 도구를 사람들이 계속 쓴다는 사용 통계, 설문, 사례 연구를 찾지 못했다. 이 저장소 자신의 기록이 유일한 자료이고, 그 기록은 5주 동안 비교 0건이다. 반대쪽 정황은 있다. 공식 문서의 장치는 설명으로 자동 호출, 파일 경로로 활성화, hook 으로 강제, 기준선 비교 네 가지다. 붙여 넣기 단계가 있는 장치는 없다 ([Skills](https://code.claude.com/docs/en/skills)). pstack 에는 프롬프트만 고쳐 주는 `sharpen` 과 구조를 고치는 `correct` 가 함께 있지만 기본 진입점은 자동 라우팅이다 ([pstack](https://github.com/cursor/plugins/tree/main/pstack)). pstack 의 원작자가 Lauren Tan 이라는 서술은 2차 출처에서만 확인했다. README 의 작성자 표기는 "poteto" 다.

소유자가 가장 맞는 사용자인 이유는 조건이 겹치기 때문이다. 소유자는 skill, plugin, MCP, 다중 에이전트 workflow 를 매일 쓴다. 개인 skill 폴더에 이미 20개 넘는 skill 이 있다(로컬 관찰). 카드의 가치는 "소유자의 실제 업무에서 기본 프롬프트를 이기는가" 로만 확인된다. 제작자들 스스로 자기 측정이 남의 과제로 옮겨지지 않는다고 쓴다. superpowers 는 "these numbers won't hold on every harness and for every workload" 라고 적는다 ([superpowers RELEASE-NOTES](https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md)). 사용 시점 비교는 이 문제를 사용자의 과제에서 직접 푸는 방법이다. 그 비교 노동을 감당할 동기가 있는 사람은 지금 소유자뿐이다.

쓰는 방식은 두 가지를 바꾼다. 첫째, `/ref` 는 사람이 이름으로 부르는 skill 로 고정한다. 목록 예산은 컨텍스트 창의 1% 이고 넘치면 "drops descriptions starting with the skills you invoke least" 다. `disable-model-invocation: true` 를 걸면 설명이 컨텍스트에 실리지 않는다. 문서는 "User-only skills have zero cost until invoked." 라고 쓴다 ([Skills](https://code.claude.com/docs/en/skills), [Extend Claude Code](https://code.claude.com/docs/en/features-overview)). skill 이 많은 소유자 환경에서는 이 설정이 `/ref` 자신과 다른 skill 을 함께 보호한다. 둘째, 붙여 넣기 대신 작업하던 세션에서 끝내는 모드를 실험으로 더한다. 후보는 "실행 전 계획이나 프롬프트를 카드로 점검하는 모드" 다. 이것은 추론에서 나온 안이다. 점검 방식이 추천 방식보다 낫다는 직접 비교 증거는 찾지 못했다. 그래서 확정 기능이 아니라 종료일이 있는 실험으로 등록한다.

비개발자와 팀은 지금 대상이 아니다. 비개발자에게 가는 공식 경로는 조직 설정의 plugin 동기화다. 구성원은 "Customize > Plugins" 에서 받고 Git 을 몰라도 된다. 그 경로는 조직 Owner 권한과 Team 또는 Enterprise 플랜이 필요하다 ([Sync your organization's plugins from a repository](https://claude.com/docs/plugins/org-sync)). 개인 저장소 소유자가 혼자 열 수 있는 경로가 아니다. 비개발자가 이런 지침을 실제로 어떻게 소비하는지에 대한 사용 증거도 찾지 못했다. HR 자동화 카드와 답변 포맷 카드는 남기되, 비개발자 배포는 다른 프로젝트로 본다.

## 낡음은 두 종류이고 날짜는 한 종류만 잡는다

카드가 낡는 경로는 두 가지다. 하나는 사실이 바뀌는 것이다. 명령 이름, 한도, 기능이 여기에 든다. 다른 하나는 모델이 좋아져 규칙이 불필요하거나 해로워지는 것이다. `review_by` 는 앞의 것만 잡는다. 뒤의 것은 날짜가 아니라 모델 출시가 계기다(추론). 뒤의 것의 근거는 강하다. Anthropic 은 "We removed over 80% of Claude Code's system prompt for models like Claude Opus 5 and Claude Fable 5 with no measurable loss on our coding evaluations." 라고 썼다 ([Thariq Shihipar, 2026-07-24](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/)). 이 주장의 평가 세트와 점수는 공개되지 않았다. 실제 감소가 약 70% 라는 분석과 반대 방향의 개인 측정이 있다는 보도는 검색 결과로만 확인했다 ([The Decoder](https://the-decoder.com/anthropic-says-it-cut-80-percent-of-claude-codes-system-prompt-because-fable-5-models-want-a-smaller-system-prompt/)). 공식 프롬프트 가이드에는 더 구체적인 예가 있다. Opus 5 에서는 예전 모델용 검증 지시가 과잉 검증을 만들므로 "remove these instructions rather than rewriting them" 이라고 쓴다 ([Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)).

공개 묶음의 유지보수자들도 같은 방향으로 움직였다. superpowers v6.1.0 은 "The verbose action-to-tool tables restated guidance modern agents already follow." 라며 참조 파일을 줄였다. v6.4.1 은 자기 skill 하나가 "measured the same as running with no plugin at all" 이었다고 인정했다 ([superpowers RELEASE-NOTES](https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md)). gstack 은 "deletes the skills that lose" 라고 쓰고, 통제 평가에서 이득이 없던 `/investigate` 를 지웠다고 적는다. 이 수치는 README 의 자기 보고이고 평가 저장소 원문은 읽지 않았다 ([gstack README](https://github.com/garrytan/gstack)). 이들의 폐기는 모두 사후 판단이다. 이 프로젝트의 사전 만료 필드는 그보다 앞선 장치다. 다만 만료 필드가 실제로 정리 행동을 일으킨다는 외부 사례는 찾지 못했다.

갱신·검증·폐기 장치는 다섯 가지로 충분하다. 모두 기존 파일과 기존 검사에 얹는다.

**사건 기반 재검토를 날짜 기반과 나란히 둔다.** 주력 모델이 바뀌면 `half_life: short` 카드와 고정 과제 세트를 다시 돌린다. DESIGN 13절에 이미 이 규칙이 있지만 실행된 적이 없다. wshobson/agents 는 측정을 날짜가 아니라 릴리스에 묶는다. "Runs repeat after each Claude Code release" ([wshobson/agents README](https://github.com/wshobson/agents)). 공식 문서도 `claude plugin eval` 의 용도로 "Catch regressions when you change the plugin or a new model is released." 를 든다 ([Plugin evals](https://code.claude.com/docs/en/plugin-evals)). 모델 교체 때 지시문을 다시 시험하는 공개 절차는 찾지 못했다.

**검토 도장은 실제로 다시 확인했을 때만 갱신한다.** Optimism 문서 정책은 `last-reviewed` 를 "bumped only by a review that actually re-verified the page, never by an unrelated edit passing through." 로 정한다. 기한이 지난 문서는 틀린 것이 아니라 미확인으로 보고 다음 점검의 맨 앞에 둔다 ([Optimism curation policy](https://docs.optimism.io/op-stack/contribute/curation-policy)). 카드의 `valid_as_of` 에 같은 규칙을 적용한다. `review_by` 가 지난 카드를 나열하는 일은 새 스크립트가 아니라 `update_docs.py --check` 의 경고 한 종류로 넣는다.

**폐기를 두 갈래로 나눈다.** 카드에는 이미 `superseded_by` 필드가 있다. 여기에 "모델이 좋아져 필요 없어짐" 을 뜻하는 `retired` 상태와 이유 한 줄을 더한다. ADR 은 옛 결정을 지우지 않는다. "If a decision is reversed, we will keep the old one around, but mark it as superseded." ([Michael Nygard, 2011-11-15](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)). Optimism 정책은 죽은 항목을 목차에서 뺀다. 두 관행을 합친다. 파일은 git 에 남기고 `index.md` 와 `/ref` 대상에서 뺀다. 이렇게 쌓인 폐기 기록이 "어떤 종류의 조언이 모델 세대와 함께 죽는가" 에 대한 이 프로젝트만의 자료가 된다(추론).

**입구를 막는다.** 활성 카드 상한을 50장으로 둔다. 지금 44장이다. 상한에 닿으면 새 카드 1장에 폐기 1장이 따른다. Optimism 정책은 주기를 지킬 수 없는 새 페이지를 "should not ship as a curated page" 로 막는다. compound-engineering 은 한 번에 남기는 교훈을 최대 1개로 제한하고 조건이 안 되면 "nothing is written" 이다 ([ce-compound SKILL.md](https://github.com/EveryInc/compound-engineering-plugin/blob/main/skills/ce-compound/SKILL.md)). 50 이라는 숫자는 근거가 없는 시작값이다.

**수집 자동화는 미룬다.** GitHub Atom 피드와 YouTube 채널 피드는 인증 없이 읽힌다. 조사자가 2026-12-04 에 `anthropics/claude-code` 릴리스 피드와 Anthropic YouTube 채널 피드에서 200 응답을 확인했다. Anthropic 공식 RSS 는 404 였다 ([claude-code releases.atom](https://github.com/anthropics/claude-code/releases.atom), [YouTube 피드](https://www.youtube.com/feeds/videos.xml?channel_id=UCrDwWp7EBBv4NwvScIpBDOA)). 만들 수는 있다. 그러나 수집량이 처리량을 넘으면 inbox 가 새 레거시가 된다(추론). 지금 병목은 수집이 아니라 검증과 폐기다. 5주 동안 원천 6개를 손으로 넣었고 비교는 0건이었다. Dreams 는 원본을 고치지 않고 새 사본을 내는 설계가 참고가 되지만, Managed Agents 의 memory store 가 전제이고 접근 신청과 API 과금이 필요하다 ([Dreams 문서](https://platform.claude.com/docs/en/managed-agents/dreams)). git 의 markdown 카드에는 맞지 않는다.

## 실험 구조는 스위치, 등록 줄, 기준선, 가지치기 신호 네 개다

질문 4의 답은 새 시스템이 아니다. Claude Code 에 이미 있는 스위치에 등록 줄 하나를 더하는 것이다. "가설, 시작일, 종료일, 지표를 적는 실험 등록부" 를 운영한 개인의 보고는 찾지 못했다. 아래 구조는 공식 기능을 조합한 설계안이고 누군가 이대로 운영했다는 근거는 없다.

| 실험 단위 | 켜는 법 | 깨끗이 끄는 법 |
|---|---|---|
| 설정 값 1개 | `claude --settings '{...}'` | 세션 종료. 파일에 남지 않는다. |
| 한 프로젝트에서 나만 | `.claude/settings.local.json` | 키 삭제. git 에 흔적이 없다. |
| 개인·프로젝트 skill 1개 | 파일 추가 | `skillOverrides` 를 `"off"`, 그다음 파일 삭제 |
| skill, hook, agent 묶음 | plugin 1개로 묶고 `enabledPlugins` | plugin 비활성화 또는 제거 |

표의 내용은 공식 문서에서 왔다. `--settings` 는 "lasts one session and doesn't write to any file" 이고, `settings.local.json` 의 용도에는 "testing before you share" 가 적혀 있다 ([Settings](https://code.claude.com/docs/en/settings)). `skillOverrides` 는 plugin skill 에는 듣지 않는다 ([Skills](https://code.claude.com/docs/en/skills)). 묶음 실험은 plugin 1개에 담아야 폐기할 때 잔여물이 남지 않는다(추론).

**등록 줄은 `log.md` 에 쓴다.** 새 파일을 만들지 않는다. 형식은 `날짜 experiment | 이름 | 가설 | 종료일 | 지표 | 끄는 법` 이다. 끝나면 `날짜 experiment-result | 이름 | 유지 또는 폐기 | 이유` 줄을 더한다. `log.md` 는 추가 전용이므로 기존 규칙과 맞는다. 종료일을 자동으로 집행하는 공식 기능은 찾지 못했다. 가장 가까운 것은 `/skill-doctor` 다. 이 명령은 "flags skills in the listing that have never been invoked" 한다 ([Skills](https://code.claude.com/docs/en/skills)). 월 1회 `/skill-doctor` 를 돌리고 `log.md` 에서 종료일이 지난 실험을 읽는 것이 집행 절차다.

**승격 규칙은 공식 문서의 기준선 논리를 따른다.** 문서는 "If a case scores 1.0 both with and without the plugin, the plugin isn't what made it pass." 라고 쓴다 ([Plugin evals](https://code.claude.com/docs/en/plugin-evals)). 켠 것이 끈 것보다 나을 때만 남긴다. 차이가 없으면 지운다. SkillsBench 는 사람이 다듬은 skill 이 평균 통과율을 약 16pp 올리지만 84개 과제 중 16개에서는 낮췄다고 보고한다. 모델이 스스로 쓴 skill 은 평균적으로 이득이 없었다. 이 수치는 검색 요약으로 확인했고 판마다 조금 다르다 ([arXiv:2602.12670](https://arxiv.org/abs/2602.12670)). "지침이 있으면 항상 낫다" 는 가정은 틀렸다. "느낌" 도 승격 근거가 못 된다. METR 은 자기 보고 속도 향상에 대해 "those estimates can be quite unreliable" 이라고 쓴다 ([METR, 2026-02-24](https://metr.org/blog/2026-02-24-uplift-update/)).

**비교의 마찰은 세 단계로 줄인다.** 수동 비교가 0건인 원인은 "두 세션을 열고, 둘을 읽고, 한 줄을 쓴다" 는 3단계다(추론).

첫 단계는 사람 손이 0 인 기록이다. `/ref` 가 추천할 때 쓴 카드 id 를 `log.md` 에 한 줄 자동으로 남긴다. 내장 도구는 skill 단위까지만 센다. `/skill-doctor` 는 `/ref` 가 몇 번 불렸는지는 알려 주지만 어느 카드가 쓰였는지는 모른다. 세션 기록의 기본 보존 기간은 30일이고 JSONL 스키마는 문서화되어 있지 않다(하위 조사의 문서 인용. [Claude directory](https://code.claude.com/docs/en/claude-directory.md)). 그래서 기록 파일을 파싱하지 않고 `/ref` 가 직접 쓴다. 이 줄이 주는 결론은 두 가지뿐이다. "이 카드는 석 달 동안 한 번도 추천되지 않았다" 와 "이 카드는 자주 쓰인다" 다. 카드가 도움이 된다는 증명은 아니다.

둘째 단계는 세션 안 가림 비교다. `/ref` 가 두 프롬프트를 낸 직후 새 컨텍스트의 subagent 2개가 각각 실행하고, 세 번째 subagent 가 산출물만 보고 판정한다. subagent 는 "runs in its own context window... It doesn't see your conversation history." 이고 worktree 격리 옵션이 있다(하위 조사의 문서 인용. [Subagents](https://code.claude.com/docs/en/sub-agents)). skill-creator 가 같은 구조를 쓴다. "For each test case, spawn two subagents in the same turn — one with the skill, one without." ([skill-creator SKILL.md](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md)). 판정 모델에는 순서 편향이 보고되어 있다. 순서를 바꿔 두 번 판정하고 결과가 다르면 무승부로 적는다. 이 편향 연구는 검색 요약으로만 확인했다 ([arXiv:2406.07791](https://arxiv.org/abs/2406.07791)). Anthropic 은 판정 모델에 "Unknown" 선택지를 주라고 하고 "LLM-as-judge graders should be closely calibrated with human experts" 라고 쓴다 ([Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)). 그래서 자동 판정은 선별이고 최종 기록은 사람이 확정한다. 대상은 계획과 초안처럼 읽기 전용 산출물을 내는 과제로 제한한다. 실제 업무 과제를 두 번 돌리면 부작용도 두 번 일어나기 때문이다.

셋째 단계는 고정 과제 세트다. Anthropic 은 "20-50 simple tasks drawn from real failures is a great start." 라고 쓴다 ([Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)). 1인 규모에서는 10개로 시작한다. `/ref` 를 plugin 으로 포장하면 `claude plugin eval` 이 있음과 없음을 케이스당 기본 3회씩 돌려 차이를 낸다 ([Plugin evals](https://code.claude.com/docs/en/plugin-evals)). 과제 10개에 3회 반복이면 에이전트 실행이 60회다. promptfoo 가이드의 실행당 $0.10~0.30 을 곱하면 한 번에 약 $6~18 이다. 이 금액은 두 출처를 곱한 추정이고 실측이 아니다 ([promptfoo: Evaluate coding agents](https://www.promptfoo.dev/docs/guides/evaluate-coding-agents/)). 과제가 20개 미만이면 통계적 유의성을 주장하기 어렵다. 승률보다 "카드 프롬프트가 진 사례의 이유" 를 모으는 쪽이 쓸모가 있다(추론). 카드 44장을 1장씩 시험하지 않는다. 시험 단위는 `/ref` 의 출력이다.

이 구조에서 실험이 실패로 끝나는 것은 정상 결과다. 세션 안 비교를 붙여도 4주 동안 기록이 쌓이지 않으면, "기본 프롬프트와 항상 비교한다" 는 원칙을 사용 시점에서는 폐기하고 모델 출시 때의 고정 세트 비교로 낮춘다. 사용자가 사용 시점 비교 노동을 꾸준히 한다는 외부 증거는 없다.

## 기존 규칙과 어긋나는 발견 일곱 가지

**역할 문장.** Anthropic 프롬프트 가이드에는 "Give Claude a role" 절이 있다. "Setting a role in the system prompt focuses Claude's behavior and tone for your use case. Even a single sentence makes a difference" 라고 쓴다 ([Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)). 조사자가 직접 확인한 문장이다. 이 저장소의 "추천 프롬프트에 역할 문장을 넣지 않는다" 규칙과 방향이 다르다. 규칙 쪽 근거도 있다. Wharton 의 연구는 전문가 페르소나가 사실 문제의 정확도를 전반적으로 올리지 못했다고 보고한다. 범위는 객관식 사실 문제이고 코딩 에이전트 과제가 아니며, 검색 요약으로만 확인했다 ([arXiv:2512.05858](https://arxiv.org/abs/2512.05858)). superpowers 는 v5.1.0 에서 유일한 named agent 를 지웠다. gstack 은 자기 역할형 리뷰 skill 에 대해 "have not shown a measured gain yet" 라고 적는다 ([superpowers RELEASE-NOTES](https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md), [gstack README](https://github.com/garrytan/gstack)). 판단은 이렇다. 규칙은 유지한다. 다만 규칙의 이유 문장 "역할 문장이 모델의 활용 범위를 좁히기 때문이다" 는 펠릭스의 발언에 기대고 있고, 공식 가이드는 시스템 프롬프트의 역할 한 문장을 권한다. 규칙의 적용 범위를 "에이전트 작업용 추천 프롬프트" 로 명시하고, 역할 한 문장 있음과 없음을 실험 후보에 올린다. 이 프로젝트의 원칙대로라면 규칙도 기준선과 비교해야 한다.

**기존 보고서가 인용한 문장을 이번에 찾지 못했다.** 2026-10-29 보고서와 `skill-half-life-try-plain-prompt` 카드는 Fable 5 공식 문서의 문장으로 "Skills developed for prior models are often too prescriptive for Claude Fable 5 and can degrade output quality" 를 인용한다 ([Prompting Claude Fable 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5)). 이번 조사는 "예전 skill 이 출력을 떨어뜨린다" 는 뜻의 문장을 1차 출처에서 찾지 못했다. 원인은 반증이 아니라 미확인이다. 이번 조사자는 그 Fable 5 페이지를 직접 열지 않았다. 확인된 가장 가까운 문장은 세 가지다. "we were overconstraining Claude Code, both through our system prompt and in our CLAUDE.md files and skills", "giving examples actually constrains them to a certain exploration space" ([Thariq Shihipar, 2026-07-24](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/)), 그리고 `/doctor prompt-audit` 이 찾는 대상인 "instructions written for older models" 다(하위 조사의 문서 인용. [Memory](https://code.claude.com/docs/en/memory.md)). 그 카드는 원문을 다시 대조하기 전까지 `valid_as_of` 를 갱신하지 않는다. DESIGN 17절의 "Anthropic 문서가 낡은 skill 의 위험을 경고한다" 는 결정 이유도 같은 문장에 기대고 있다. **보고서 작성 뒤의 확인(2026-12-04):** 그 Fable 5 페이지를 다시 열었다. "Skills developed for prior models are often too prescriptive for Claude Fable 5 and can degrade output quality." 와 "Separate, fresh-context verifier subagents tend to outperform self-critique." 가 원문 그대로 있다. 카드와 DESIGN 의 인용은 유효하다.

**기준선 비교는 더 이상 차별점이 아니다.** 설계 원칙 5번을 이 프로젝트의 고유한 점으로 서술하면 2026-12 기준으로 틀린다. Anthropic 문서, skill-creator, `claude plugin eval`, superpowers, gstack, knowledge-wiki quickstart 가 모두 지침 없는 기준선과 비교한다 ([Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), [knowledge-wiki README](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/knowledge-wiki/README.md)). 다른 점은 비교의 시점과 주체다. 남들은 제작자가 배포 전에 벤치마크로 비교한다. 이 프로젝트는 사용자가 매 요청에서 비교하도록 설계했다. 그리고 그 설계는 5주 동안 한 번도 실행되지 않았다. 원칙 5번은 지금 문서에만 있다.

**"세션 밖에서 채점한다" 와 세션 안 subagent 비교는 긴장 관계다.** subagent 는 새 컨텍스트에서 돌지만 부모 세션의 CLAUDE.md 와 skill 이 양쪽에 똑같이 실린다. 그래서 "카드 프롬프트의 추가 효과" 만 잰다(추론). 깨끗한 기준선은 `claude -p --bare` 나 `claude plugin eval` 의 격리 실행으로만 얻는다. `--bare` 는 "bare mode doesn't use your subscription login" 이라 API 키 과금이다(하위 조사의 문서 인용. [Headless](https://code.claude.com/docs/en/headless.md)). 이 보고서는 마찰을 줄이려고 원칙을 한 단계 느슨하게 적용하는 쪽을 추천했다. 이 타협은 DESIGN 에 명시해야 한다.

**반감기 기간이 외부 관행보다 길다.** `half_life` 는 short 3개월, medium 12개월이다. Optimism 정책은 프롬프트 모음과 해결 가이드를 90일, 길잡이 페이지를 180일마다 훑는다 ([Optimism curation policy](https://docs.optimism.io/op-stack/contribute/curation-policy)). AI 사용법은 변동이 큰 내용이다. medium 을 6개월로 줄일 근거가 된다. 다만 44장을 3개월 주기로 돌리면 한 주에 3~4장이다. 커뮤니티 글들은 일률 타이머보다 변동성과 사건 기반 검토를 권한다(검색 요약. [DEV](https://dev.to/saqueib/claude-code-skills-need-maintenance-not-just-a-good-first-draft-3bae)). 기간 값은 여전히 실증 근거가 없다.

**라이브러리의 전제 자체에 반대 증거가 있다.** 이 저장소는 공개 영상과 글에서 일반 원칙을 뽑아 쌓는다. Anthropic 은 "Avoid stating 'the obvious' things Claude should know" 라고 쓰고, skill 은 "information that pushes Claude out of its normal way of thinking" 에 집중하라고 쓴다 ([Thariq Shihipar, 2026-07-24](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/), [Thariq Shihipar, 2026-06-03](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)). Karpathy gist 의 댓글에는 정제 wiki 만 쓴 답이 0.64, 문서 전체를 넣은 답이 0.88 이었다는 보고가 있다. 재현 자료가 없는 자기 보고다 ([gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)). 카드가 사람에게 지도 역할을 하는 것은 이 증거와 충돌하지 않는다. 카드가 추천 프롬프트를 통해 모델의 결과를 올린다는 주장은 아직 근거가 없다. 44장 가운데 몇 장이 기본 프롬프트를 이기는지 이 저장소는 모른다.

**조사 노트와 저장소 사이의 사실 차이 세 건.** 노트 하나는 카드에 모델 세대를 적는 칸이 없다고 추론했다. 실제 카드에는 `model_context` 필드가 있다. 그 추론은 버린다. DESIGN 15절은 YouTube 채널 RSS 가 연구 환경에서 404 였다고 적는다. 이번에는 200 이었다. DESIGN 10.3절은 `/ref` 를 `~/.claude/skills/ref/` 로 "옮긴다" 고 적는다. 옮기면 카드가 저장소에 남아 경로 문제가 다시 생긴다. 공식 문서는 skill 참조를 "one level deep" 으로 두라고 권하는데 지금 구조는 SKILL.md, `index.md`, 카드의 두 단계다. `index.md` 는 81줄이어서 문서가 경고하는 부분 읽기 위험은 작다(추론. [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)).

## 실행 계획: 이번 주 다섯 가지, 1개월 네 가지, 나머지는 조건부

| 시기 | 할 일 | 끝났다는 증거 |
|---|---|---|
| 이번 주 | 1. `/ref` 의 고정 절대 경로를 없애고 두 Mac 에서 제자리 로드한다. | 다른 프로젝트 폴더에서 `/ref` 가 카드를 찾는다. |
| 이번 주 | 2. `/ref` 에 `disable-model-invocation: true` 를 건다. `/skill-doctor` 와 `/doctor` 를 한 번 돌려 결과를 `log.md` 에 적는다. | 목록 비용의 기준값 1줄 |
| 이번 주 | 3. `/ref` 가 추천할 때 카드 id 를 `log.md` 에 자동으로 1줄 남긴다. | 추천 1회에 줄 1개 |
| 이번 주 | 4. `log.md` 의 실험 줄 형식을 DESIGN 에 정하고 첫 실험을 등록한다. | `experiment` 줄 1개와 종료일 |
| 이번 주 | 5. 수동 비교 절차(DESIGN 10.3절)를 "5주 0건으로 폐기" 로 결정 기록에 남긴다. `skill-half-life-try-plain-prompt` 카드의 Fable 5 인용을 원문과 대조한다. | 결정 기록 1줄, 카드 수정 또는 확인 1줄 |
| 1개월 | 6. 세션 안 가림 비교를 `/ref` 에 선택 단계로 더한다. 읽기 전용 산출물 과제만 대상이다. | `compare` 줄이 주 2건 이상. 4주 뒤에도 0이면 폐기한다. |
| 1개월 | 7. 실제 업무에서 뽑은 고정 과제 10개를 만들고 `claude plugin eval` 로 `/ref` 있음과 없음을 1회 잰다. 모델을 고정하고 `--max-cost-usd` 로 상한을 둔다. | 차이 값 1개와 진 사례의 이유 목록 |
| 1개월 | 8. `status` 에 `retired` 를 더하고, `review_by` 경과 경고와 활성 카드 상한 50을 `update_docs.py --check` 에 넣는다. | 검사 통과, 경과 카드 목록 |
| 1개월 | 9. "계획 점검 모드" 와 "역할 한 문장 있음과 없음" 을 실험으로 등록해 7번의 과제 세트로 잰다. | `experiment-result` 줄 2개 |

1번은 방법을 두 개 시험해 고른다. 문서가 제자리 로드를 보장하는 방법은 저장소 루트에 `.claude-plugin/plugin.json` 과 `skills/ref/SKILL.md` 를 두고 `claude --plugin-dir` 또는 로컬 경로 마켓플레이스로 붙이는 것이다 ([Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md), [Create a plugin](https://code.claude.com/docs/en/plugins/create.md)). SKILL.md 본문에서는 `${CLAUDE_PLUGIN_ROOT}` 나 `${CLAUDE_SKILL_DIR}` 로 카드를 가리킨다. 이 변수는 본문에서 치환되고 Bash 환경에는 없다 ([Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)). 두 Mac 은 각자 저장소를 clone 하고 `git pull` 로 맞춘다. 확인하지 못한 점이 세 가지 있다. 마켓플레이스 루트를 그대로 플러그인으로 삼는 `source` 표기는 문서에서 확인하지 못했다. `CLAUDE_CODE_PLUGIN_DIRS` 환경 변수를 셸 프로필에 두면 모든 세션에 적용되는지는 추론이다. `~/.claude/skills/ref` 를 저장소로 향하는 심볼릭 링크로 만드는 방법은 문서 근거가 없다. 30분 안에 직접 시험해서 되는 쪽을 쓴다. 포장하면 호출 이름이 `/<플러그인 이름>:ref` 로 바뀐다. 원본 `.claude/skills/ref` 를 남겨 두면 skill 이 두 번 뜬다. `/aside` 는 `log.md` 에 쓰는 skill 이므로 저장소 로컬에 그대로 둔다. 3번의 자동 기록도 쓰기다. 제자리 로드에서는 저장소의 `log.md` 로 가지만 캐시 복사 방식으로 가면 사라진다. 이것이 캐시 방식을 미루는 또 하나의 이유다. skill 동작과 설치 방법이 바뀌므로 두 README 와 DESIGN 을 같은 커밋에서 고친다.

7번에는 확인하지 못한 점이 있다. `claude plugin eval` 은 개인·프로젝트 설정을 싣지 않는 격리 실행이다. 수동 호출 전용 skill 을 eval 프롬프트에서 어떻게 부르는지는 노트에 근거가 없다. 문서는 가장 흔한 첫 결과가 "a `Δ` near zero with the case's `tool_used: Skill` grader failing" 이라고 쓴다 ([Plugin evals](https://code.claude.com/docs/en/plugin-evals)). 막히면 skill-creator 의 with/without 비교로 바꾼다.

조건이 생길 때만 하는 일은 다음과 같다. 주력 모델이 바뀌면 `half_life: short` 카드와 과제 세트를 다시 돌리고 `/doctor prompt-audit` 을 실행한다. 팀 동료가 쓰겠다고 하거나 clone 이 없는 기기와 클라우드 세션에서 써야 하면 비공개 GitHub 마켓플레이스로 옮긴다. 이때 `version` 을 생략하고 자동 업데이트를 켜고 쓰기 위치를 `${CLAUDE_PLUGIN_DATA}` 로 옮긴다. 모델 출시나 큰 기능 변경을 뒤늦게 알아 낡은 카드가 추천된 일이 두 번 생기면 피드 수집을 만든다. 형태는 피드 3~5개의 제목, 링크, 날짜만 `inbox` 에 더하는 스크립트이고 항목은 30일 뒤 지운다. Codex 나 다른 하니스를 실제로 쓰게 되면 표준 필드만 쓰는 SKILL.md 를 `~/.agents/skills/` 에 둔다. 이 경로 정보는 요약 경유로 확인했다 ([Agent Skills Specification](https://agentskills.io/specification)). 카드가 수백 장을 넘으면 `context: fork` 나 서버 쪽 검색을 검토한다. 비개발자에게 전달해야 하면 조직 plugin 동기화를 별도 프로젝트로 연다. 6번과 7번에서 비교가 실제 선택을 바꾼 사례가 열 건쯤 쌓이면 카드를 뺀 틀만 템플릿 저장소로 공개하는 것을 검토한다. 사이트 빌드는 계획에서 뺀다. 어느 사용 경로에도 필요하다는 근거가 없다.

## 결론

이 조사가 바꾼 것은 질문의 모양이다. "도우미로 둘 것인가, 범용으로 키울 것인가" 는 배포 범위를 묻는다. 근거가 가리키는 병목은 범위가 아니라 검증이다. 카드 44장, 만료 필드, 결정적 검사는 이미 있다. 없는 것은 "이 카드가 기본 프롬프트를 이겼다" 는 기록 한 줄이다. 공개 묶음들이 2026년 하반기에 도달한 결론도 같다. 측정하고, 진 것을 지우고, 지운 목록을 남긴다. 이 프로젝트는 그 결론을 설계 문서에 먼저 적었지만 실행은 그들보다 늦었다.

4주 뒤에 볼 숫자는 셋이다. `compare` 줄의 수, 한 번도 추천되지 않은 카드의 수, `retired` 로 바뀐 카드의 수다. 셋이 모두 0이면 이 라이브러리는 유통기한 표시가 붙은 보관함이다. 그때는 추천 기능을 내리고 사람이 읽는 찾기 기능만 남기는 것이 근거에 맞는 축소다. 어느 하나라도 움직이면, 그 기록은 조사한 어떤 프로젝트에도 없는 자료가 된다. 그 자료는 한 사람의 실제 업무에서 어떤 위임 조언이 모델 세대를 넘어 살아남았는지를 보여 준다.
