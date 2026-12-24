# AI Reference Library

**English** | [한국어](README.ko.md)

This repository is a personal library of methods for delegating work to Claude and other AI models. It turns video and article summaries into small cards. Each card holds one principle and an expiry date. When you start a task, Claude finds the matching cards and recommends a prompt. Claude always adds a plain prompt without cards, so you can see whether the cards still help.

<!-- AUTO:stats -->
| Sources | Cards | Skills | Last ingest |
|---|---|---|---|
| 13 | 62 (Delegation 9, Verification and review 14, Context, skills, handoff 10, HR automation cases 4, Answer format 8, Agent environment 6, Building a knowledge base 6, Agent loops 5) | 6 | 2026-12-24 |
<!-- /AUTO:stats -->

## Why this project exists

Advice about working with AI models changes fast. Boris Cherny, who created Claude Code, recommended starting in plan mode in January 2026. In June 2026 he said newer models rarely need a planning step. Felix Rieseberg of Anthropic said good skills have a short shelf life, because they carry instructions written for older models.

A folder of PDFs does not handle this well. You cannot search it quickly, and nothing tells you which advice is stale. This project solves three problems:

1. You find the right reference for a task in under a minute.
2. Claude turns references into a prompt for your task.
3. The library flags its own stale advice.

## Design

The full design is in [DESIGN.md](DESIGN.md). This section summarizes it.

### Principles

- **Keep the original sources.** A summary can be rebuilt. A lost source cannot be rebuilt or checked.
- **Keep cards small.** One card holds one principle. Claude reads only the cards it needs.
- **Give every card an expiry date.** Each card has `half_life` and `review_by` fields.
- **Do not force cards on the model.** A recommended prompt never pastes card text. Old instructions can hurt newer models.
- **Compare with a plain prompt when you ask.** `/ref 비교 <task>` writes a plain prompt without cards and compares the two results. When the same card is on the losing or tied side twice, the card goes back for review.
- **Grade outside the session.** A separate session checks the work. The session that made the work does not grade itself. The in-session comparison in `/ref` is weaker than this principle, because the same session rules load on both sides.
- **Add quickly, then fix or remove by use.** Skills, features, and rules go in without a registration step. `/tidy` shows what to fix or remove. A shared skill holds only the procedure. What differs by project stays in that project.

### Two jobs of /ref

The `/ref` skill does two jobs. Felix warned that fixed roles and stale skills limit a general model. The two jobs carry different risk.

| Job | What it does | Risk |
|---|---|---|
| Find | Shows cards and source links to you. | Low. The reader is a person. Card text does not enter the work session. |
| Recommend | Writes a prompt from cards. | Medium. The prompt goes to the work model. Stale cards can pass stale instructions. |

The recommend job follows four rules:

1. The prompt has no role sentence such as "You are an expert".
2. The prompt has only the goal, the reason, the location of the raw data, the check method, and the shape of the output. The shape of the output goes in only when a format card was picked.
3. Claude shows the prompt and then does the task with it in the same turn. It stops after the prompt if you ask for the prompt only. Actions that are hard to undo still follow the normal confirmation rules of the session.
4. The skill logs which cards it used. It compares with a plain prompt only when you ask with `/ref 비교 <task>`.

### What goes into git

Git holds text only. Two summaries take about 60 KB as markdown. The original PDF, HTML, Word, image, and transcript files for the same two sources take about 25 MB. These files stay in the local `raw/` folder, which git ignores.

## How it works

### Architecture

The library has three layers. This structure follows Andrej Karpathy's "LLM wiki" pattern.

```mermaid
flowchart TB
  subgraph local["Local only, not in git"]
    RAW["raw/: PDF, HTML, transcript, images"]
  end
  subgraph repo["In git"]
    NOTES["notes/: one normalized note per source"]
    CARDS["cards/: one principle per file"]
    INDEX["index.md: one line per card"]
  end
  RAW -->|"scripts/html2md.py"| NOTES
  NOTES -->|"Claude writes cards"| CARDS
  CARDS --> INDEX
  INDEX -->|"/ref reads first"| CLAUDE["Claude Code"]
```

Claude reads `index.md` first and opens only the cards that match. A card costs no context until Claude opens it. Up to about 100 sources, this index works without a search server.

### Ingest flow

A new source enters the library in nine steps. You do the first three. Claude does the rest.

```mermaid
flowchart LR
  U["You"] -->|"/aside link"| A["/aside skill"]
  A -->|"prompt in clipboard"| AS["Aside browser"]
  AS -->|"HTML, PDF, transcript, metadata"| SES["Aside session folder"]
  U -->|"say: 가져와줘"| C["Claude Code"]
  SES --> C
  C --> RAW["raw/"]
  RAW --> N["notes/"]
  N --> K["cards/"]
  K --> I["index.md"]
  C --> L["log.md"]
```

1. You type `/aside <link>` in Claude Code. Claude builds an Aside request prompt and copies it to the clipboard.
2. You paste the prompt into Aside. Aside summarizes the video and saves files named after the document ID.
3. You tell Claude "가져와줘", which means "bring it in".
4. Claude copies the Aside files into `raw/<slug>/`.
5. Claude converts the HTML into a draft note with `scripts/html2md.py`.
6. Claude compares the link and image counts with the counts that Aside reported.
7. Claude normalizes the note to the standard format.
8. Claude writes cards from the note.
9. A separate session that did not write the cards checks each card's evidence against the source. Claude fixes the lines it flags.
10. Claude adds the cards to `index.md`. If more than 100 cards are active, Claude asks you which card to retire.
11. Claude appends an `ingested` line and a `verified` line to `log.md`.

Copy the files soon after Aside finishes. If you delete the task in Aside, its session folder goes with it.

### Recommend flow

```mermaid
sequenceDiagram
  participant U as You
  participant R as /ref skill
  participant L as index.md and cards
  participant S as Fresh subagents
  U->>R: /ref task description
  R->>L: Score every card in the index, pick up to 10 above the cutoff
  R-->>U: Recommended prompt, card IDs
  R->>L: Add a recommend line to log.md
  R-->>U: The result of the task, done with that prompt
  U->>R: /ref 비교 task description
  R->>S: Write a plain prompt, run each prompt in its own subagent, judge blind
  R-->>U: Both results and the verdict
  R->>L: Add a compare line to log.md
```

When the same card appears twice in a comparison that the plain prompt won or tied, `/ref` asks whether to set the card `status` to `needs-review`.

## Repository layout

<!-- AUTO:layout -->
| Path | Description |
|---|---|
| `README.md` | Project guide (English). AUTO blocks are generated. |
| `README.ko.md` | Project guide (Korean). |
| `DESIGN.md` | Design document. The source of truth for all rules. |
| `CLAUDE.md` | Rules Claude follows in every session in this repository. |
| `index.md` | One line per card. Claude reads this first. |
| `log.md` | Append-only work log (requested, ingested, verified, researched, recommend, refine, compare, plan-check, verify, feed-check). |
| `notes/` | Normalized notes. One per source. |
| `cards/` | Cards. One principle, pattern, prompt, or case per file. |
| `templates/` | Aside request templates used by /aside. |
| `scripts/` | Conversion, documentation, install, and feed-check scripts. |
| `research/` | Deep-research notes and reports behind the design. |
| `.claude/` | Claude Code skills and agents. The Skills table below lists them. |
| `.githooks/` | Git hooks. pre-commit regenerates and checks the docs. |
| `.github/` | CI workflow that runs the docs check on GitHub. |
| `.gitignore` | Keeps raw/ and site/ out of git. |
| `.gitattributes` | Tells git to keep both sides when log.md lines from two machines merge. |
| `raw/` | Local only. Original PDF, HTML, transcripts, images. Not in git. |
<!-- /AUTO:layout -->

## Installation

### Requirements

| Tool | Needed for | Required |
|---|---|---|
| macOS | `pbcopy` in `/aside`, Aside session paths | Yes |
| Git | Version control and the docs hook | Yes |
| [Claude Code](https://code.claude.com) | `/ref`, `/aside`, ingest, card writing | Yes |
| Python 3.11 or later | `scripts/update_docs.py` | Yes |
| [uv](https://docs.astral.sh/uv/) | `scripts/html2md.py` and its packages | Yes |
| [Aside](https://docs.aside.com) | Video summaries with screenshots | For new sources |
| [Obsidian](https://obsidian.md) | Browsing notes and cards with images | No |

### Setup

1. Clone the repository.

   ```bash
   git clone git@github.com:LeeYoonSam/ai-reference.git ~/Documents/ai-reference
   cd ~/Documents/ai-reference
   ```

2. Run the install script. It links the shared skills and the agent into your personal Claude folder and turns on the git hooks. The pre-commit hook keeps the README files current.

   ```bash
   python3 scripts/install.py
   ```

3. Check the docs and the library.

   ```bash
   python3 scripts/update_docs.py --check
   ```

4. You do not have to prepare `raw/`. A source stays only on the machine that brought it in. The skills and the notes still work without `raw/`. Note images do not show. To check a card against its source again, open the source link on the card.
5. Open a new Claude Code session in any project and type `/ref`. Use `/aside` only in a session opened in this repository folder.

You can clone to any path. `/ref` finds the repository that holds its own file.

### Use the skills from other repositories

The install script links every skill in `.claude/skills/` and every agent in `.claude/agents/` into `~/.claude`. It leaves out `aside`, `verify`, and `run-*`, which belong to this repository. To add a skill, create its folder and run the script. To remove one, delete the folder and run the script again. Links to other repositories stay as they are. A link is not a copy. So after `git pull` in this repository, every project sees the new cards from the next session. If you have several machines, clone and run the script once on each.

```bash
python3 scripts/install.py --check          # show the state
python3 scripts/install.py --sync           # commit log.md only, then pull and push
python3 scripts/install.py --raw <folder>   # optional: link raw/ to a cloud drive folder
python3 scripts/install.py --remove         # delete the links
```

The skills and the agent add usage lines to `log.md` and do not commit. Run `--sync` before and after you change machines. Git keeps the lines from both machines. `--sync` does not commit changes to cards or docs.

This is confirmed on macOS. Windows is not supported. Use `--raw` only when you need the source files on every machine. If `raw/` already holds files, the script does not link it and shows the command that moves them. `--sync` between two real machines and the `--raw` link are not tested yet.

## Usage

### Find cards

```text
/ref verification 카드 찾아줘
/ref 검증 관련 카드 보여줘
```

By default, `/ref` recommends a prompt. It shows a card list only when you ask it to find or show cards, as in "카드 찾아줘". You can also start the argument with `찾기`, as in `/ref 찾기 검증`. The first line of the answer names the mode.

Claude reads the "where to start" map at the top of `index.md` first. Claude shows up to five cards with their titles, summaries, source links, and review dates. If no card fits, Claude says the library does not have it and does not invent advice. A card past its `review_by` date gets a "재검증 필요" tag, which means "needs re-check".

### Get a prompt recommendation

Write the task as it is. You do not need the word `추천`, which means "recommend". If you write only a few words, Claude asks once what you want to do. You can also paste a prompt draft you already wrote. Then Claude keeps the goal and limits of the draft, and lists what it changed with the card IDs.

```text
/ref 신규 입사자 3개월 내 퇴사 원인을 분석해서 피플팀 회의 자료를 만들고 싶다
```

Claude returns three things:

1. A recommended prompt. Using five areas (delegation, context, verification, output format, and the task's own topic) as a frame, Claude scores every card in the index on two scales: impact (0 to 2) and specificity (0 or 1). It uses only cards with impact 2, ten at most. Being on the map at the top does not add to the score.
2. The IDs of the cards it used, with their area names, and up to three near-miss cards. Ask for one and Claude adds it.
3. The result of the task. Claude does the task with the recommended prompt in the same turn.

To get the prompt without the work, say so in the request, for example `프롬프트만 줘` ("give me the prompt only").

The skill adds a `recommend` line to `log.md` with the card IDs. You do not have to write it.

If you asked for the prompt only and then add a condition or another prompt in the same session, Claude revises the recommended prompt without a new `/ref` call. It shows the full revised prompt and what changed, and adds a `refine` line to `log.md`. It picks cards again only when the kind of task changes.

To compare, call `/ref 비교 <task>`. The skill writes the recommended prompt and a plain prompt without cards, and runs each in a fresh subagent. Two judge subagents decide without knowing which prompt used cards. They see the two results in opposite orders. If the two verdicts differ, the result is a tie. You confirm the verdict, and the skill adds a `compare` line to `log.md`. This works only for tasks whose result is one text, such as a plan or a draft. If you ran the recommended prompt and your own prompt yourself in fresh sessions, tell the skill with `/ref 비교 결과 추천 승`. The skill writes the line.

`/ref` runs only when you type it. Claude does not start it by itself. After you run the install script, `/ref` works in every project. Use `/aside` only in a session opened in this repository folder, because the install script does not link `/aside`.

### Check a plan and verify a result

```text
/plan-check
/plan-check docs/plan.md
```

`/plan-check` compares a plan or a delegation prompt with the cards and points out up to five gaps. Each point names the card ID behind it. It does not rewrite the plan. After you choose the numbers to apply, the skill adds a `plan-check` line to `log.md`.

`ref-verifier` is a verification agent. In a fresh context, it checks the report of a finished task against the files, the run records, and the sources. It returns only the claims that are wrong or that it could not confirm. It does not edit files. Tell Claude "ref-verifier 로 검증해줘", which means "verify with ref-verifier". Claude can also call it by itself before it reports a task as done. The agent adds a `verify` line to `log.md`.

### Set up a project and clean up skills

```text
/project-setup
/tidy
/tidy ref
```

`/project-setup` writes down what Claude would otherwise guess in a personal repository: product principles and a threat model, the wrap-up order (check, commit, push, deploy), and how to run the app end to end. It points to documents that already exist instead of writing new ones. It shows the list of files and asks before it writes. In a team repository it only reports.

`/tidy` counts how often each personal skill and agent was used, and reads what you said right after each use. It proposes keep, fix, hide, or remove, with the evidence. It changes only what you choose. A low count alone is not a reason to remove, because the records are incomplete.

Both run only when you type them.

### Add a new video or article

1. Type `/aside https://www.youtube.com/watch?v=<id>` in Claude Code.
2. Paste the prompt from your clipboard into Aside.
3. When Aside finishes, tell Claude "가져와줘".
4. Review the new note and cards that Claude made.
5. Ask Claude to commit them.

`/aside` stops if the library already has the same document ID. There is no template for article links yet. So Claude can fetch an article that needs no screenshots directly.

### View the library locally

| What you want to see | How |
|---|---|
| The original Aside layout | Open `raw/<slug>/original.html` or `original.pdf`. The HTML is a single file with its images inside. |
| The whole library | Open the repository folder as an Obsidian vault. |

Note images use relative paths into `raw/`. They show in Obsidian. They do not show on the GitHub website.

### Keep the library current

1. Each card has `half_life` and `review_by`. `short` means three months. `medium` and `long` mean twelve months.
2. When you change your main model, compare the `short` cards again, with and without the card. If the plain prompt does as well or better, set the card `status` to `retired`. Do not delete the file.
3. When you want to check for changes, tell Claude "피드 확인해줘", which means "check the feeds". Claude runs `python3 scripts/check_feeds.py`, reads the new items in the Claude Code changelog and the Claude Platform release notes, and asks whether to set the affected cards to `needs-review`. Items are not stored. There is no schedule and no reminder. The steps are in [DESIGN.md](DESIGN.md) section 12.4.
4. Add any other new source with `/aside` when you find one.
5. Treat summary channels as discovery tools only. Cards cite the original speaker or document.

### When to do what

| When | What to do |
|---|---|
| Before you delegate a task | Type `/ref <task description>`. If you already have a plan, type `/plan-check`. |
| When a task is finished | Tell Claude "ref-verifier 로 검증해줘". |
| Before and after you change machines | Run `python3 scripts/install.py --sync`. |
| When you want to check for changes to Claude Code or the models | Tell Claude "피드 확인해줘". |
| When the check prints a `review_by` warning | Ask Claude to check that card against its source again. If the card is still correct, Claude moves `valid_as_of` and `review_by`. If it is wrong, Claude sets `status` to `deprecated`. |
| When `/ref` proposes `needs-review` | If you agree, the card goes back for review. Check it against its source again, as above. |
| When more than 100 cards are active | The check fails. Set one existing card to `retired` or `deprecated` for each new card. The check lists candidates: cards never picked in 10 or more recommendations since 2026-12-16. |
| When skills or rules pile up | Type `/tidy`. Claude shows what to fix, hide, or remove, with evidence. You choose. |
| When you start using Claude in a personal repository | Type `/project-setup` in that repository. |
| On the day you change your main model, and each quarter | Compare the `short` cards again. Run `/doctor prompt-audit` to find old instructions. |

Check warnings show only at commit time. Nothing reminds you of the feed check, `/tidy`, or the quarterly tasks.

## Card format

Every card is a markdown file with YAML frontmatter. The full format is in [DESIGN.md](DESIGN.md) section 9.2.

```yaml
---
id: grade-outside-session
title: 만든 세션이 아니라 바깥에서 채점한다
type: principle          # principle, pattern, prompt, case, or anti-pattern
scope: agent-task        # agent-task, api-output, or both
tags: [verification, review]
source_note: notes/2026-10-26_agentos_delegate-to-claude.md
source_url: "https://www.youtube.com/watch?v=D-SVFneJ_Nk"
author: Felix Rieseberg (Anthropic)
tier: T1                 # T1 builder, T2 practitioner. A T3 summary channel alone cannot back a card
source_date: 2026-10-20
valid_as_of: 2026-10-29
model_context: Claude Opus 5.5, Claude Code v2.1
half_life: medium        # short, medium, or long
review_by: 2027-10-29
status: active           # active, needs-review, deprecated, or retired
superseded_by:
---
```

The body has up to five sections: principle, when to use, prompt text, evidence, and past approaches. A card leaves out any section that has no content.

## Documentation automation

The README files update themselves from the repository. You do not need to remember to update counts, tables, or the folder list.

### What is generated

`scripts/update_docs.py` fills six AUTO blocks in both README files.

| Block | Source |
|---|---|
| `stats` | Counts of notes, cards, and skills, plus the last `ingested` date in `log.md` |
| `layout` | Top-level entries, with descriptions from the `LAYOUT` table in the script |
| `sources` | Frontmatter of every file in `notes/` |
| `cards` | Frontmatter of every file in `cards/` |
| `skills` | Frontmatter of every `SKILL.md` in `.claude/skills/` |
| `scripts` | The two-line docstring of every script in `scripts/` |

Each block sits between `<!-- AUTO:name -->` and `<!-- /AUTO:name -->`. Do not edit inside the markers. The next run overwrites them.

### When it runs

```mermaid
flowchart LR
  E["You or Claude change files"] --> C["git commit"]
  C --> H[".githooks/pre-commit"]
  H --> G["update_docs.py rewrites AUTO blocks"]
  G --> S["README files staged"]
  S --> K["update_docs.py --check"]
  K -->|"pass"| OK["Commit goes through"]
  K -->|"fail"| STOP["Commit stops with a reason"]
  OK --> P["git push"]
  P --> CI["GitHub Actions: docs-check"]
```

- **Before every commit**, the pre-commit hook regenerates the AUTO blocks and stages the README files. It skips a README that has your own unstaged edits.
- **On every push and pull request**, the `docs-check` workflow runs the same check on GitHub.

The check fails in these cases:

1. An AUTO block is stale.
2. `README.md` and `README.ko.md` have a different heading structure. This catches a forgotten translation.
3. A top-level file or folder has no description in the `LAYOUT` table.
4. A card file is missing from `index.md`, or `index.md` links to a missing file.
5. A script has no English first line or no Korean second line in its docstring.
6. A card breaks the card format: a missing frontmatter key, a wrong value, an empty section, no link in the evidence section, a role sentence in a prompt block, a reference to a card that does not exist, or more than 100 active cards.
7. `index.md` has no "where to start" map, or the map names a card that does not exist.
8. `CLAUDE.md` imports a card with `@`, or git tracks a file under `raw/`.

The check also prints a warning for each card whose `review_by` date has passed. A warning does not stop a commit.

Checks 6 to 8 turn prose rules into deterministic checks. [DESIGN.md](DESIGN.md) section 18 lists each rule and what enforces it.

### What you still write by hand

The prose sections, such as this one, need a person or Claude to write them. The hook prints a reminder when a commit changes design or implementation files but not the README files. `CLAUDE.md` tells Claude to update both languages together.

## Catalog

This section is generated. It always matches the repository.

### Sources

<!-- AUTO:sources -->
| Published | Channel | Title | Doc ID | Cards |
|---|---|---|---|---|
| 2026-05-28 | Anthropic | [동적 워크플로우: 발표 글과 공식 문서](notes/2026-05-28_anthropic_dynamic-workflows.md) | `web-claude-code-dynamic-workflows` | 1 |
| 2026-06-02 | Anthropic | [A harness for every task: 동적 워크플로우의 패턴과 쓰지 않을 때](notes/2026-06-02_anthropic_harness-for-every-task.md) | `web-anthropic-harness-for-every-task` | 2 |
| 2026-09-26 | 실밸개발자 | [코드 리뷰가 병목이 되는 이유: AI 코드 리뷰 워크플로](notes/2026-09-26_svdev_ai-code-review.md) | `yt-Be5b6D1IoLI` | 4 |
| 2026-10-26 | AgentOS | [클로드에게 일을 맡기는 법](notes/2026-10-26_agentos_delegate-to-claude.md) | `yt-gV0CtvIX5zk` | 12 |
| 2026-10-28 | 원티드 | [HR AI 에이전트 실무 레퍼런스](notes/2026-10-28_wanted_hr-ai-agent-ep03.md) | `yt-IrK71LslbFQ` | 5 |
| 2026-11-06 | Anthropic | [Knowledge wiki with a dynamic workflow: 출처와 충돌을 지키는 지식 위키](notes/2026-11-06_anthropic_knowledge-wiki.md) | `web-github.com-knowledge-wiki` | 7 |
| 2026-11-14 | AI Engineer | [All Code Is Slop (Except Mine): 신뢰 기반 에이전트 환경](notes/2026-11-14_ai-engineer_all-code-is-slop.md) | `yt-O_zcc6Xl12g` | 8 |
| 2026-11-16 | Anthropic | [How the Claude Code team thinks about verification: 투자할 테스트 3가지와 검증기를 정직하게 두는 법](notes/2026-11-16_anthropic_claude-code-verification.md) | `web-anthropic-claude-code-verification` | 2 |
| 2026-12-03 | Anthropic | [Harness Audit: 옛 모델에 맞춰 쓴 하네스 코드를 찾는 절차](notes/2026-12-03_anthropic_harness-audit.md) | `web-claude-code-harness-audit` | 1 |
| 2026-12-08 | Anthropic | [Our PRs doubled every 45 days: 사람이 볼 변경을 결과 데이터로 정한 과정](notes/2026-12-08_anthropic_prs-doubled-code-review.md) | `web-anthropic-prs-doubled-code-review` | 1 |
| 2026-12-08 | Anthropic | [Unhobbling agent harnesses: 지금 모델의 발목을 잡는 하네스 안티패턴](notes/2026-12-08_anthropic_unhobbling-agent-harnesses.md) | `web-anthropic-unhobbling-agent-harnesses` | 2 |
| 2026-12-14 | jonathannen.com | [Principles of Loop Engineering: 에이전트 루프를 만들고 시험할 때의 원칙 9개](notes/2026-12-14_jonathannen_loop-engineering.md) | `web-jonathannen-loop-engineering` | 4 |
| 2026-12-23 | X @bcherny | [How I use Claude Code today: Claude Code 를 만든 사람의 사용법 12개](notes/2026-12-23_boris-cherny_how-i-use-claude-code.md) | `x-bcherny-how-i-use-claude-code` | 5 |
<!-- /AUTO:sources -->

### Cards

<!-- AUTO:cards -->
**Delegation**

| Title | Type | Half-life | Review by |
|---|---|---|---|
| [맡기기 전에 깊이 프롬프트의 4가지 질문을 먼저 묻는다](cards/delegation/deeper-not-bigger.md) | prompt | medium | 2027-10-29 |
| [작업을 하나씩 집어 주지 말고 목표로 맡긴다](cards/delegation/delegate-goal-not-task.md) | principle | medium | 2027-10-29 |
| [워크플로우를 맡길 때 모양과 멈춤 조건을 프롬프트에 적는다](cards/delegation/name-workflow-shape-and-stop-condition.md) | pattern | short | 2027-03-11 |
| [과제를 명사가 아니라 동사로 다시 정의하고 다른 분야의 방법을 끌어온다](cards/delegation/nouns-to-verbs.md) | pattern | medium | 2027-10-29 |
| [최적화는 목표 숫자를 주고 닿을 때까지 재고 고치게 한다](cards/delegation/numeric-target-keep-iterating.md) | prompt | short | 2027-03-24 |
| [역할을 씌우면 말투만 바뀐다. 전문가의 방법과 도구를 쓰게 한다](cards/delegation/role-sentence-roleplay-trap.md) | anti-pattern | short | 2027-01-29 |
| [목표는 일부러 터무니없이 높게 잡고 해 볼 만하다고 말해 준다](cards/delegation/set-absurd-goal.md) | pattern | short | 2027-01-29 |
| [워크플로우는 한 컨텍스트가 무너질 작업에만 쓴다. 보통 작업에는 쓰지 않는다](cards/delegation/workflow-only-when-one-context-breaks.md) | principle | medium | 2027-12-11 |
| [큰 워크플로우는 작은 조각으로 먼저 돌리고 크기와 예산을 프롬프트에 적는다](cards/delegation/workflow-small-slice-and-budget-first.md) | pattern | short | 2027-03-11 |

**Verification and review**

| Title | Type | Half-life | Review by |
|---|---|---|---|
| [적대적 리뷰 여러 개를 돌리고 판사 Claude 가 타당한 비판만 거른다](cards/verification/adversarial-review-with-judge.md) | pattern | medium | 2027-10-29 |
| [자동 승인은 드라이런으로 시작한다. 표시만 하고 데이터가 쌓인 뒤에 켠다](cards/verification/automerge-starts-as-dry-run.md) | pattern | medium | 2027-12-04 |
| [검사는 판정받는 변경이 고칠 수 없는 곳에 둔다](cards/verification/check-lives-outside-the-change.md) | principle | medium | 2027-12-11 |
| [에이전트의 보고가 아니라 실행 기록을 확인한다](cards/verification/check-what-ran-not-what-was-described.md) | principle | medium | 2027-12-04 |
| [작성한 모델과 다른 모델에게 리뷰를 맡긴다](cards/verification/cross-model-review.md) | pattern | short | 2027-03-04 |
| [팩트 체크는 1차 자료를 찾고 그 자료의 신뢰성까지 확인하게 한다](cards/verification/fact-check-primary-sources.md) | prompt | medium | 2027-10-29 |
| [만든 세션이 아니라 바깥에서 채점한다](cards/verification/grade-outside-session.md) | principle | medium | 2027-10-29 |
| [리뷰어와 위험 분류기는 리뷰 코멘트가 아니라 실제 사고와 revert 로 채점한다](cards/verification/grade-reviewer-against-real-outcomes.md) | pattern | medium | 2027-12-11 |
| [리뷰에서 코드 대신 검증 아티팩트를 본다. 에이전트가 직접 실행한 증거를 받는다](cards/verification/review-verification-artifacts.md) | pattern | medium | 2027-12-04 |
| [리스크 등급으로 사람이 볼 변경을 고른다. 사람은 판단을 보고 AI 는 패턴을 본다](cards/verification/risk-tier-decides-human-review.md) | pattern | medium | 2027-12-04 |
| [PR 전 셀프 리뷰가 기본적인 것을 잡고, PR 후 리뷰는 무거운 분석만 한다](cards/verification/self-review-before-pr-then-ci-review.md) | pattern | medium | 2027-12-04 |
| [넘기기 불안하면 내 피드백과 Claude 의 피드백을 나란히 비교한다](cards/verification/side-by-side-with-claude.md) | pattern | medium | 2027-10-29 |
| [리뷰어를 더 쌓기 전에 1차 리뷰어를 조율하고, 라운드는 앞 라운드 위에 쌓는다](cards/verification/tune-one-reviewer-before-stacking.md) | pattern | medium | 2027-12-11 |
| [저장소마다 끝까지 실행해 보는 방법을 verify skill 로 적어 둔다](cards/verification/verify-skill-in-each-repo.md) | pattern | medium | 2027-12-24 |

**Context, skills, handoff**

| Title | Type | Half-life | Review by |
|---|---|---|---|
| [옛 모델의 빈틈을 메우던 문장을 프롬프트에서 뺀다. 재확인 의식, 부스터, 추론 지시, 의무 위임이다](cards/context/drop-patches-for-gaps-model-no-longer-has.md) | anti-pattern | short | 2027-03-11 |
| [작업 정리 문서와 다음 프롬프트로 세션을 이어 간다](cards/context/end-of-day-handoff-doc.md) | pattern | short | 2027-01-29 |
| [기능 지도를 만들어 에이전트와 같은 이름으로 말한다](cards/context/feature-map-shared-vocabulary.md) | pattern | medium | 2027-12-04 |
| [내가 준 피드백을 모아 규칙 목록으로 바꾸고 리뷰 입력으로 쓴다](cards/context/feedback-to-rules.md) | pattern | medium | 2027-10-29 |
| [하네스의 가드마다 어느 모델의 어떤 실패 때문에 넣었는지 묻고, 제거는 하나씩 잰다](cards/context/harness-guard-is-per-model.md) | principle | medium | 2027-12-04 |
| [골라 준 요약 대신 원본 데이터와 컴퓨터를 열어 준다](cards/context/open-raw-data-and-computer.md) | principle | medium | 2027-10-29 |
| [제품 원칙, 디자인 원칙, 위협 모델을 저장소에 문서로 둔다](cards/context/principles-and-threat-model-in-repo.md) | pattern | medium | 2027-12-24 |
| [실제 시간과 토큰 한도를 보여 주고 빨리 끝낼지 다 쓸지 말한다. 너무 작은 예산은 일을 일찍 멈추게 할 수 있다](cards/context/show-real-limits-avoid-undersized-budgets.md) | pattern | short | 2027-03-11 |
| [스킬은 금방 낡는다. 스킬 없는 기본 프롬프트와 비교한다](cards/context/skill-half-life-try-plain-prompt.md) | principle | short | 2027-01-29 |
| [틀린 판단을 보면 어떤 컨텍스트가 있었어야 했는지 묻고 그 도구를 준다](cards/context/wrong-call-means-missing-context.md) | principle | medium | 2027-12-24 |

**HR automation cases**

| Title | Type | Half-life | Review by |
|---|---|---|---|
| [조직 목표와 개인 이력을 함께 주고 목표 후보를 제안받는다](cards/hr-automation/context-based-goal-suggestion.md) | case | medium | 2027-10-29 |
| [설문 폼을 공감하고 이어 묻는 대화로 바꾼다](cards/hr-automation/conversational-survey.md) | case | medium | 2027-10-29 |
| [AI 가 전 건을 판정하고 사람은 확인 필요 건만 본다](cards/hr-automation/exception-based-review.md) | case | medium | 2027-10-29 |
| [원천 파일을 올리면 계산과 브리핑을 한 번에 받는다](cards/hr-automation/upload-then-briefing.md) | case | medium | 2027-10-29 |

**Answer format**

| Title | Type | Half-life | Review by |
|---|---|---|---|
| [에이전트 작업 보고는 결과 1~2문장으로 시작하고 요약을 반복하지 않는다](cards/format/agent-report-outcome-first.md) | pattern | medium | 2027-10-30 |
| [포맷 규칙을 더하기 전에 모델의 기본값을 먼저 확인한다](cards/format/check-model-default-before-format-rules.md) | pattern | short | 2027-01-30 |
| [포맷 규칙은 적을수록 지켜진다. 기본값에서 벗어나게 하는 규칙만 남긴다](cards/format/fewer-format-rules.md) | principle | long | 2027-10-30 |
| [결론을 첫 문장에 쓴다](cards/format/lead-with-outcome.md) | principle | long | 2027-10-30 |
| [목록은 내용이 다면적일 때만 쓴다. 관계와 논증은 산문으로 쓴다](cards/format/lists-only-when-multifaceted.md) | principle | medium | 2027-10-30 |
| [마크다운은 렌더링되는 채널에서만 쓴다](cards/format/markdown-only-when-rendered.md) | principle | long | 2027-10-30 |
| [포맷 지시는 금지형이 아니라 원하는 형태로 쓴다](cards/format/positive-format-instructions.md) | pattern | long | 2027-10-30 |
| [가독성이 간결함보다 앞선다. 짧게 쓰는 방법은 내용 선택이다](cards/format/readability-over-brevity.md) | principle | medium | 2027-10-30 |

**Agent environment**

| Title | Type | Half-life | Review by |
|---|---|---|---|
| [잘 쓰기 어려운 것은 금지하고 허용 구역을 좁힌다](cards/environment/ban-what-needs-nuance.md) | pattern | medium | 2027-12-04 |
| [코드베이스가 에이전트의 가장 큰 입력이다. 나쁜 예시를 먼저 지운다](cards/environment/codebase-is-the-largest-input.md) | principle | medium | 2027-12-04 |
| [주석과 문서로 다음 에이전트에게 지시하지 않는다. 강제할 수 없기 때문이다](cards/environment/comments-are-not-enforceable.md) | anti-pattern | short | 2027-03-04 |
| [에이전트를 교정할 때 규칙 문서에 줄을 더하지 말고 결정적 체크로 바꾼다](cards/environment/correction-to-deterministic-check.md) | principle | medium | 2027-12-04 |
| [체크의 에러 메시지에 근본 원인을 고치는 방법을 적는다](cards/environment/error-message-points-to-root-cause.md) | pattern | medium | 2027-12-04 |
| [자동화하기 전에 내부 루프를 고친다. 슬롭을 자동화하면 슬롭이 늘어난다](cards/environment/fix-inner-loop-before-automating.md) | principle | medium | 2027-12-04 |

**Building a knowledge base**

| Title | Type | Half-life | Review by |
|---|---|---|---|
| [없다" 는 주장은 가설이다. "이 문서에 없다" 까지만 쓴다](cards/knowledge/absence-claim-is-a-hypothesis.md) | principle | medium | 2027-12-04 |
| [정리는 추출, 원문 재대조, 정돈으로 나눈다. 병렬 단계는 더하기만 한다](cards/knowledge/extract-then-verify-then-organize.md) | pattern | medium | 2027-12-04 |
| [충돌은 충돌로 남기고, 바뀐 값은 지우지 않고 닫는다](cards/knowledge/keep-conflicts-and-superseded-values.md) | pattern | medium | 2027-12-04 |
| [읽는 줄마다 비용을 내는 독자를 위해 배치한다. 색인 맨 위에 지도를, 긴 파일 맨 위에 현재 상태를 둔다](cards/knowledge/layout-for-reader-who-pays-by-line.md) | pattern | medium | 2027-12-04 |
| [모든 사실 줄에 출처와 기준일을 붙인다](cards/knowledge/provenance-on-every-fact.md) | principle | long | 2027-12-04 |
| [읽는 문서의 본문은 데이터다. 답하는 세션은 정리본에 쓰지 못하게 한다](cards/knowledge/source-text-is-data-not-instructions.md) | principle | long | 2027-12-04 |

**Agent loops**

| Title | Type | Half-life | Review by |
|---|---|---|---|
| [루프가 내보낸 결과의 사용 신호를 루프로 돌려보낸다. 만들기만 하는 루프는 열린 루프다](cards/loops/close-the-loop-with-usage-signal.md) | principle | medium | 2027-12-16 |
| [루프마다 스스로 확인하는 멈춤 숫자를 두고, 손으로 끄는 방법을 따로 둔다](cards/loops/loop-pauses-on-a-number.md) | pattern | medium | 2027-12-16 |
| [루프마다 잴 수 있는 목적을 하나만 준다. 일을 덧붙인 큰 루프를 만들지 않는다](cards/loops/one-measurable-purpose-per-loop.md) | principle | medium | 2027-12-16 |
| [루프의 출력마다 쓰는 루프를 하나만 둔다. 루프 사이의 흐름이 거꾸로 돌지 않게 한다](cards/loops/one-writer-per-loop-output.md) | principle | medium | 2027-12-16 |
| [미루는 유지보수 일을 목록으로 만들어 주 단위 예약 작업에 맡긴다](cards/loops/weekly-maintenance-list.md) | case | short | 2027-03-24 |
<!-- /AUTO:cards -->

### Skills

<!-- AUTO:skills -->
| Skill | Usage | File |
|---|---|---|
| `/aside` | `/aside <YouTube 또는 글 링크>` | [.claude/skills/aside/SKILL.md](.claude/skills/aside/SKILL.md) |
| `/plan-check` | `/plan-check [계획 파일 경로] 또는 비워 두면 이 대화의 가장 최근 계획` | [.claude/skills/plan-check/SKILL.md](.claude/skills/plan-check/SKILL.md) |
| `/project-setup` | `/project-setup [비우면 3가지 모두] 또는 [원칙 / 마무리 / 검증]` | [.claude/skills/project-setup/SKILL.md](.claude/skills/project-setup/SKILL.md) |
| `/ref` | `/ref [작업 설명이나 프롬프트 초안] 또는 [찾을 말 + 카드 찾아줘] 또는 [비교 + 작업 설명]` | [.claude/skills/ref/SKILL.md](.claude/skills/ref/SKILL.md) |
| `/tidy` | `/tidy [비우면 전체] 또는 [skill 이름] 또는 [지침 + 파일 경로]` | [.claude/skills/tidy/SKILL.md](.claude/skills/tidy/SKILL.md) |
| `/verify` | `/verify` | [.claude/skills/verify/SKILL.md](.claude/skills/verify/SKILL.md) |
<!-- /AUTO:skills -->

### Scripts

<!-- AUTO:scripts -->
| File | Purpose |
|---|---|
| [`scripts/check_feeds.py`](scripts/check_feeds.py) | List new items from two official feeds since the last feed-check line in log.md. |
| [`scripts/html2md.py`](scripts/html2md.py) | Convert an original Aside HTML file into a draft note (markdown) and image files. |
| [`scripts/install.py`](scripts/install.py) | Set up this machine: link the skills and the agent into the personal Claude folder, turn on git hooks, link raw/ to a synced folder, and sync the usage log. |
| [`scripts/update_docs.py`](scripts/update_docs.py) | Regenerate the AUTO blocks in README.md and README.ko.md, and check docs and library integrity. |
<!-- /AUTO:scripts -->

## Roadmap

| Phase | Work |
|---|---|
| Phase 1, done | Source folder, conversion, first cards, `/ref`, `/aside`, docs automation |
| 2026-12-04 to 2026-12-24 | `/ref` in every project, `/plan-check`, `ref-verifier`, log sync between machines |
| From 2026-12-24 | Shared skills for every project (`/project-setup`, `/tidy`) next to the cards. No experiment registration. See [DESIGN.md](DESIGN.md) section 19. |
| Dropped | Site build, daily feed collection, search server, plugin for team sharing, experiment registration. See [DESIGN.md](DESIGN.md) section 19.6. |

## Known limits

- The `half_life` periods are starting values. No data supports them yet.
- It is not confirmed that Aside always follows the requested file names.
- Timestamps in the Felix cards point to the AgentOS summary video. The matching times in the original interview are not yet found.
- `raw/` is not in git. Back it up with Time Machine or a cloud drive.
- No record yet shows that a card beats the plain prompt. As of 2026-12-09, `log.md` has no `compare` line. Since that day `/ref` does not offer the comparison by itself.
- The in-session comparison measures only what the cards add. The same CLAUDE.md and skills load on both sides.
- The link in the personal skills folder is confirmed on one Mac only. The official documentation allows it.
- The rule against role sentences differs from Anthropic's prompting guide. It will be decided again after a comparison.
- With several machines, `log.md` grows separately on each. The logs merge only when you run `install.py --sync`. A machine that did not pull recommends old cards.
- The `review_by` warnings show only at commit time.

## References

- Felix Rieseberg, [How to be more ambitious: A tutorial for humans with models](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/), 2026-10-13
- Andrej Karpathy, [LLM wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- Anthropic, [Claude Code memory](https://code.claude.com/docs/en/memory) and [features overview](https://code.claude.com/docs/en/features-overview)
- The research behind this design: [research/2026-10-29_지식베이스-설계/report.md](research/2026-10-29_지식베이스-설계/report.md)
- The research behind the direction, with review corrections: [research/2026-12-04_프로젝트-방향/report.md](research/2026-12-04_프로젝트-방향/report.md)
