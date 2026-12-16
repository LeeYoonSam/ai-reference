"""Regenerate the AUTO blocks in README.md and README.ko.md, and check docs and library integrity.
README.md 와 README.ko.md 의 AUTO 블록을 다시 만들고, 문서와 라이브러리의 정합성을 검사한다.

Usage:
    python3 scripts/update_docs.py           # rewrite AUTO blocks in place
    python3 scripts/update_docs.py --check   # exit 1 if anything is stale or broken

The script uses only the Python standard library, so git hooks and CI can run it
without installing packages.

AUTO blocks look like this in both READMEs:
    <!-- AUTO:cards -->
    ...generated content...
    <!-- /AUTO:cards -->

Do not edit text between the markers by hand. The next run overwrites it.

Checks in --check mode:
  1. Every AUTO block matches what the generator would write now.
  2. README.md and README.ko.md have the same heading structure (translation parity).
  3. Every top-level folder or file has a description in LAYOUT below.
  4. Every card file is listed in index.md, and every index.md link points to a file.
  5. Every script in scripts/ has a two-line docstring (English line, Korean line).
  6. Every card has valid frontmatter, a source note that exists, an evidence section with
     a link, no empty section, no role sentence in a prompt block, and no dangling card id.
     The status is active, needs-review, deprecated, or retired. At most 100 cards are active.
  7. index.md starts with a "where to start" map whose card ids all exist.
  8. CLAUDE.md does not @import cards, and git tracks nothing under raw/.

Warnings (printed, never a failure, so time alone never blocks a commit):
  - An active card whose review_by date has passed.
  - An experiment in log.md whose end date has passed with no experiment-result line.
  - No feed-check line in log.md for more than 7 days, while the weekly-feed-check experiment is open.

Checks 6 to 8 turn prose rules from CLAUDE.md and DESIGN.md into deterministic checks.
Each message says what to do instead, because an agent reads the message and acts on it.
"""

from __future__ import annotations

import ast
import os
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READMES = {"en": ROOT / "README.md", "ko": ROOT / "README.ko.md"}

# Top-level entries and their descriptions. Add a line here when you add a top-level entry.
# --check fails on any entry missing from this table, so the README layout cannot drift.
LAYOUT = {
    "README.md": ("Project guide (English). AUTO blocks are generated.", "프로젝트 안내서(영어). AUTO 블록은 자동 생성된다."),
    "README.ko.md": ("Project guide (Korean).", "프로젝트 안내서(한국어)."),
    "DESIGN.md": ("Design document. The source of truth for all rules.", "설계 문서. 모든 규칙의 원본이다."),
    "CLAUDE.md": ("Rules Claude follows in every session in this repository.", "Claude 가 이 저장소의 모든 세션에서 따르는 규칙."),
    "index.md": ("One line per card. Claude reads this first.", "카드마다 1줄. Claude 가 가장 먼저 읽는다."),
    "log.md": ("Append-only work log (requested, ingested, verified, researched, recommend, refine, compare, plan-check, verify, feed-check, experiment, experiment-note, experiment-result).", "추가만 하는 작업 기록(requested, ingested, verified, researched, recommend, refine, compare, plan-check, verify, feed-check, experiment, experiment-note, experiment-result)."),
    "notes": ("Normalized notes. One per source.", "표준 형식 요약 노트. 원천 1개당 1개."),
    "cards": ("Cards. One principle, pattern, prompt, or case per file.", "카드. 파일 1개에 원칙, 패턴, 프롬프트, 사례 중 1개."),
    "templates": ("Aside request templates used by /aside.", "/aside 가 쓰는 Aside 요청 템플릿."),
    "scripts": ("Conversion, documentation, install, and feed-check scripts.", "변환, 문서 자동화, 설치, 피드 확인 스크립트."),
    "research": ("Deep-research notes and reports behind the design.", "설계의 근거가 된 딥리서치 노트와 보고서."),
    ".claude": ("Claude Code skills (/ref, /plan-check, /aside) and the ref-verifier agent.", "Claude Code skill(/ref, /plan-check, /aside)과 ref-verifier 에이전트."),
    ".githooks": ("Git hooks. pre-commit regenerates and checks the docs.", "git hook. pre-commit 이 문서를 다시 만들고 검사한다."),
    ".github": ("CI workflow that runs the docs check on GitHub.", "GitHub 에서 문서 검사를 실행하는 CI workflow."),
    ".gitignore": ("Keeps raw/ and site/ out of git.", "raw/ 와 site/ 를 git 에서 제외한다."),
    ".gitattributes": ("Tells git to keep both sides when log.md lines from two machines merge.", "두 기기가 더한 log.md 줄을 병합할 때 양쪽을 모두 살리게 한다."),
    "raw": ("Local only. Original PDF, HTML, transcripts, images. Not in git.", "로컬 전용. 원본 PDF, HTML, 자막, 이미지. git 에 없다."),
    "site": ("Local only. Generated web pages. The plan was dropped on 2026-12-04. Not in git.", "로컬 전용. 생성된 웹페이지. 2026-12-04 에 계획을 내렸다. git 에 없다."),
}
SKIP_ENTRIES = {".git", ".DS_Store", "__pycache__", ".venv"}
LOCAL_ONLY = {"raw"}

CATEGORY = {
    "delegation": ("Delegation", "맡기는 방식"),
    "verification": ("Verification and review", "검증과 리뷰"),
    "context": ("Context, skills, handoff", "컨텍스트, skill, 작업 이어 가기"),
    "hr-automation": ("HR automation cases", "HR 업무 자동화 사례"),
    "format": ("Answer format", "답변 포맷"),
    "environment": ("Agent environment", "에이전트 환경"),
    "knowledge": ("Building a knowledge base", "지식 베이스 만들기"),
    "loops": ("Agent loops", "에이전트 루프"),
}

T = {
    "en": {
        "sources": "Sources", "cards": "Cards", "skills": "Skills", "last": "Last ingest",
        "path": "Path", "desc": "Description", "local": "local only",
        "title": "Title", "type": "Type", "half": "Half-life", "review": "Review by",
        "pub": "Published", "channel": "Channel", "docid": "Doc ID", "ncards": "Cards",
        "skill": "Skill", "usage": "Usage", "file": "File", "purpose": "Purpose",
        "none": "None yet.",
    },
    "ko": {
        "sources": "원천", "cards": "카드", "skills": "skill", "last": "마지막 가져오기",
        "path": "경로", "desc": "설명", "local": "로컬 전용",
        "title": "제목", "type": "유형", "half": "반감기", "review": "재검토일",
        "pub": "게시일", "channel": "채널", "docid": "문서 ID", "ncards": "카드 수",
        "skill": "skill", "usage": "사용법", "file": "파일", "purpose": "용도",
        "none": "아직 없다.",
    },
}


# ---------- reading the repository ----------

def frontmatter(path: Path) -> dict[str, str]:
    """Read top-level scalar keys from YAML frontmatter. Nested blocks are skipped."""
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    out: dict[str, str] = {}
    for line in m.group(1).splitlines():
        km = re.match(r"([A-Za-z_][\w-]*):\s*(.*)$", line)
        if not km:
            continue
        value = re.sub(r"\s+#.*$", "", km.group(2)).strip().strip('"').strip("'")
        out[km.group(1)] = value
    return out


def cards() -> list[dict[str, str]]:
    items = []
    for p in sorted((ROOT / "cards").glob("*/*.md")):
        fm = frontmatter(p)
        fm["_path"] = p.relative_to(ROOT).as_posix()
        fm["_category"] = p.parent.name
        items.append(fm)
    return items


def notes() -> list[dict[str, str]]:
    items = []
    for p in sorted((ROOT / "notes").glob("*.md")):
        fm = frontmatter(p)
        fm["_path"] = p.relative_to(ROOT).as_posix()
        items.append(fm)
    return items


def skills() -> list[dict[str, str]]:
    items = []
    for p in sorted((ROOT / ".claude" / "skills").glob("*/SKILL.md")):
        fm = frontmatter(p)
        fm["_path"] = p.relative_to(ROOT).as_posix()
        items.append(fm)
    return items


def script_docs() -> list[tuple[str, str, str]]:
    out = []
    for p in sorted((ROOT / "scripts").glob("*.py")):
        doc = ast.get_docstring(ast.parse(p.read_text(encoding="utf-8"))) or ""
        lines = [line.strip() for line in doc.splitlines()]
        en = lines[0] if lines else ""
        ko = lines[1] if len(lines) > 1 else ""
        out.append((p.relative_to(ROOT).as_posix(), en, ko))
    return out


def last_ingest() -> str:
    log = ROOT / "log.md"
    if not log.exists():
        return "-"
    dates = re.findall(r"^(\d{4}-\d{2}-\d{2}) ingested", log.read_text(encoding="utf-8"), re.M)
    return max(dates) if dates else "-"


def top_entries() -> list[str]:
    # Local-only folders are always listed, so the output is the same on this Mac and in CI.
    names = {n for n in os.listdir(ROOT) if n not in SKIP_ENTRIES} | LOCAL_ONLY
    order = list(LAYOUT)
    return sorted(names, key=lambda n: (order.index(n) if n in order else len(order), n))


# ---------- rendering AUTO blocks ----------

def cell(text: str) -> str:
    return text.replace("|", "/").replace("\n", " ")


def render_stats(lang: str) -> str:
    t = T[lang]
    cs = cards()
    by_cat: dict[str, int] = {}
    order = list(CATEGORY)
    for c in sorted(cs, key=lambda c: order.index(c["_category"]) if c["_category"] in order else len(order)):
        by_cat[c["_category"]] = by_cat.get(c["_category"], 0) + 1
    i = 0 if lang == "en" else 1
    parts = ", ".join(f"{CATEGORY.get(k, (k, k))[i]} {v}" for k, v in by_cat.items())
    return "\n".join([
        f"| {t['sources']} | {t['cards']} | {t['skills']} | {t['last']} |",
        "|---|---|---|---|",
        f"| {len(notes())} | {len(cs)} ({parts}) | {len(skills())} | {last_ingest()} |",
    ])


def render_layout(lang: str) -> str:
    t = T[lang]
    i = 0 if lang == "en" else 1
    rows = [f"| {t['path']} | {t['desc']} |", "|---|---|"]
    for name in top_entries():
        is_dir = (ROOT / name).is_dir() or name in LOCAL_ONLY
        label = f"`{name}/`" if is_dir else f"`{name}`"
        desc = LAYOUT.get(name, ("UNDOCUMENTED. Add it to LAYOUT in scripts/update_docs.py.",) * 2)[i]
        rows.append(f"| {label} | {cell(desc)} |")
    return "\n".join(rows)


def render_sources(lang: str) -> str:
    t = T[lang]
    cs = cards()
    rows = [f"| {t['pub']} | {t['channel']} | {t['title']} | {t['docid']} | {t['ncards']} |", "|---|---|---|---|---|"]
    for n in notes():
        count = sum(1 for c in cs if c.get("source_note") == n["_path"])
        title = f"[{cell(n.get('title', n['_path']))}]({n['_path']})"
        rows.append(f"| {n.get('published', '-')} | {cell(n.get('channel', '-'))} | {title} | `{n.get('doc_id', '-')}` | {count} |")
    return "\n".join(rows) if len(rows) > 2 else t["none"]


def render_cards(lang: str) -> str:
    t = T[lang]
    i = 0 if lang == "en" else 1
    cs = cards()
    if not cs:
        return t["none"]
    out = []
    cats = list(dict.fromkeys(c["_category"] for c in cs))
    order = list(CATEGORY)
    cats.sort(key=lambda k: order.index(k) if k in order else len(order))
    for cat in cats:
        out.append(f"**{CATEGORY.get(cat, (cat, cat))[i]}**")
        out.append("")
        out.append(f"| {t['title']} | {t['type']} | {t['half']} | {t['review']} |")
        out.append("|---|---|---|---|")
        for c in (c for c in cs if c["_category"] == cat):
            out.append(f"| [{cell(c.get('title', c['_path']))}]({c['_path']}) | {c.get('type', '-')} | {c.get('half_life', '-')} | {c.get('review_by', '-')} |")
        out.append("")
    return "\n".join(out).rstrip()


def render_skills(lang: str) -> str:
    t = T[lang]
    rows = [f"| {t['skill']} | {t['usage']} | {t['file']} |", "|---|---|---|"]
    for s in skills():
        usage = f"`/{s.get('name', '?')} {s.get('argument-hint', '')}`".replace(" `", "`")
        rows.append(f"| `/{s.get('name', '?')}` | {cell(usage)} | [{s['_path']}]({s['_path']}) |")
    return "\n".join(rows) if len(rows) > 2 else t["none"]


def render_scripts(lang: str) -> str:
    t = T[lang]
    rows = [f"| {t['file']} | {t['purpose']} |", "|---|---|"]
    for path, en, ko in script_docs():
        rows.append(f"| [`{path}`]({path}) | {cell(en if lang == 'en' else ko)} |")
    return "\n".join(rows)


BLOCKS = {
    "stats": render_stats,
    "layout": render_layout,
    "sources": render_sources,
    "cards": render_cards,
    "skills": render_skills,
    "scripts": render_scripts,
}
MARKER = re.compile(r"(<!-- AUTO:(\w+) -->\n)(.*?)(<!-- /AUTO:\2 -->)", re.S)


def regenerate(text: str, lang: str) -> str:
    def repl(m: re.Match) -> str:
        name = m.group(2)
        if name not in BLOCKS:
            return m.group(0)
        return f"{m.group(1)}{BLOCKS[name](lang)}\n{m.group(4)}"
    return MARKER.sub(repl, text)


# ---------- checks ----------

def headings(text: str) -> list[int]:
    levels, fence = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            fence = not fence
        elif not fence and re.match(r"#{1,6} ", line):
            levels.append(len(line) - len(line.lstrip("#")))
    return levels


def check(texts: dict[str, str]) -> list[str]:
    problems = []
    for lang, path in READMES.items():
        if not path.exists():
            problems.append(f"{path.name} is missing.")
            continue
        current = path.read_text(encoding="utf-8")
        if regenerate(current, lang) != current:
            problems.append(f"{path.name}: AUTO blocks are stale. Run python3 scripts/update_docs.py.")
        missing = set(BLOCKS) - set(n for _, n, _, _ in MARKER.findall(current))
        if missing:
            problems.append(f"{path.name}: missing AUTO blocks: {', '.join(sorted(missing))}.")
    if all(p.exists() for p in READMES.values()):
        en, ko = (headings(READMES[k].read_text(encoding="utf-8")) for k in ("en", "ko"))
        if en != ko:
            problems.append(f"README.md and README.ko.md heading structure differs ({len(en)} vs {len(ko)} headings). Update the translation.")
    for name in top_entries():
        if name not in LAYOUT:
            problems.append(f"Top-level entry '{name}' has no description in LAYOUT (scripts/update_docs.py).")
    index = (ROOT / "index.md").read_text(encoding="utf-8") if (ROOT / "index.md").exists() else ""
    linked = set(re.findall(r"\]\((cards/[^)]+\.md)\)", index))
    on_disk = {c["_path"] for c in cards()}
    for p in sorted(on_disk - linked):
        problems.append(f"index.md does not list {p}.")
    for p in sorted(linked - on_disk):
        problems.append(f"index.md links to a missing file: {p}.")
    for path, en, ko in script_docs():
        if not en or not ko or not re.search(r"[가-힣]", ko):
            problems.append(f"{path}: docstring needs an English first line and a Korean second line.")
    problems += check_cards()
    problems += check_repo_rules()
    return problems


# ---------- library rules as deterministic checks ----------

CARD_KEYS = ["id", "title", "type", "scope", "tags", "source_note", "source_url", "author", "tier",
             "source_date", "valid_as_of", "model_context", "half_life", "review_by", "status"]
CARD_ENUMS = {
    "type": {"principle", "pattern", "prompt", "case", "anti-pattern"},
    "scope": {"agent-task", "api-output", "both"},
    "tier": {"T1", "T2"},
    "half_life": {"short", "medium", "long"},
    "status": {"active", "needs-review", "deprecated", "retired"},
}
ACTIVE_CARD_CAP = 100
# /ref picked cards by area (facet) from this date. Earlier recommend lines followed the
# start map and a 5-card cap, so they say little about whether a card is useful.
# /ref 가 이날부터 측면별로 카드를 고른다. 이전 recommend 줄은 지도와 5장 상한에 치우쳤다.
FACET_SELECTION_START = "2026-12-16"
RETIRE_MIN_CHANCES = 10


def card_added(path: str) -> str:
    try:
        out = subprocess.run(["git", "log", "--diff-filter=A", "--format=%ad", "--date=short", "--", path],
                             cwd=ROOT, capture_output=True, text=True, timeout=20).stdout.split()
    except (OSError, subprocess.SubprocessError):
        out = []
    return out[-1] if out else date.today().isoformat()


def retire_candidates(active: list[dict[str, str]]) -> str:
    log = ROOT / "log.md"
    lines = re.findall(r"^(\d{4}-\d{2}-\d{2}) recommend \|([^|]*)\|", log.read_text(encoding="utf-8"), re.M) if log.exists() else []
    rows = []
    for c in active:
        cid = c.get("id", "")
        since = max(card_added(c["_path"]), FACET_SELECTION_START)
        chances = [ids for d, ids in lines if d >= since]
        used = sum(1 for ids in chances if cid in [x.strip() for x in ids.split(",")])
        if used == 0 and len(chances) >= RETIRE_MIN_CHANCES:
            rows.append((len(chances), cid))
    if not rows:
        return (f" No card has had {RETIRE_MIN_CHANCES} recommend lines since {FACET_SELECTION_START} (or since it was added) without being picked,"
                " so the log cannot name candidates yet. The owner picks by topic. Lines before that date followed the start map and a 5-card cap.")
    rows.sort(reverse=True)
    return " Candidates, never picked in N recommend lines since " + FACET_SELECTION_START + " or since added: " + ", ".join(f"{cid} ({n})" for n, cid in rows[:8]) + "."
CARD_SECTIONS = ["원칙", "언제 쓰나", "프롬프트 문장", "근거", "지난 방식"]
DATE = re.compile(r"\d{4}-\d{2}-\d{2}$")
# A prompt line that opens by assigning a persona: "너는 ... 전문가다", "You are a ...".
ROLE = re.compile(r"^\s*(너는|당신은|넌)\s.*(전문가|엔지니어|리뷰어|분석가|컨설턴트|에이전트)|^\s*(You are|Act as) (a|an|the) ", re.I)
CARD_REF = re.compile(r"카드(?:는|인|도)? `([a-z0-9][a-z0-9-]+)`")


def sections(body: str) -> list[tuple[str, str]]:
    """Split a card body into (heading, text) pairs. Lines inside code fences are not headings."""
    out: list[tuple[str, list[str]]] = []
    fence = False
    for line in body.splitlines():
        if line.startswith("```"):
            fence = not fence
        if not fence and line.startswith("## "):
            out.append((line[3:].strip(), []))
        elif out:
            out[-1][1].append(line)
    return [(h, "\n".join(lines).strip()) for h, lines in out]


def text_blocks(body: str) -> list[str]:
    return re.findall(r"```text\n(.*?)```", body, re.S)


def check_cards() -> list[str]:
    problems = []
    cs = cards()
    active = [c for c in cs if c.get("status") in ("active", "needs-review")]
    if len(active) > ACTIVE_CARD_CAP:
        problems.append(
            f"cards/: {len(active)} cards are active. The cap is {ACTIVE_CARD_CAP}. "
            "Set one card to retired or deprecated for each card you add (DESIGN.md section 19.3)."
            + retire_candidates(active)
        )
    ids: dict[str, str] = {}
    for c in cs:
        path = c["_path"]
        for key in CARD_KEYS:
            if not c.get(key):
                problems.append(f"{path}: frontmatter key '{key}' is missing or empty. See DESIGN.md 9.2 for the card format.")
        for key, allowed in CARD_ENUMS.items():
            if c.get(key) and c[key] not in allowed:
                hint = " A card cites the original speaker, so a T3 summary channel cannot be the tier." if key == "tier" else ""
                problems.append(f"{path}: {key} is '{c[key]}'. Use one of: {', '.join(sorted(allowed))}.{hint}")
        for key in ("source_date", "valid_as_of", "review_by"):
            if c.get(key) and not DATE.match(c[key]):
                problems.append(f"{path}: {key} is '{c[key]}'. Write it as YYYY-MM-DD.")
        stem = Path(path).stem
        if c.get("id") and c["id"] != stem:
            problems.append(f"{path}: id '{c['id']}' differs from the file name. Rename the file or set id: {stem}.")
        if c.get("id") in ids:
            problems.append(f"{path}: id '{c['id']}' is already used by {ids[c['id']]}. One name belongs to one card.")
        ids.setdefault(c.get("id", ""), path)
        if c.get("source_note") and not (ROOT / c["source_note"]).exists():
            problems.append(f"{path}: source_note '{c['source_note']}' does not exist. Point it at the note in notes/ or the report in research/.")
    for c in cs:
        path = c["_path"]
        body = re.sub(r"\A---\n.*?\n---\n", "", (ROOT / path).read_text(encoding="utf-8"), flags=re.S)
        secs = sections(body)
        names = [h for h, _ in secs]
        for h, text in secs:
            if h not in CARD_SECTIONS:
                problems.append(f"{path}: section '## {h}' is not a card section. Use: {', '.join(CARD_SECTIONS)}.")
            if not text:
                problems.append(f"{path}: section '## {h}' is empty. Delete the heading too, because an empty heading invites invented content.")
        for required in ("원칙", "근거"):
            if required not in names:
                problems.append(f"{path}: section '## {required}' is missing. Every card states one principle and its evidence.")
        evidence = next((text for h, text in secs if h == "근거"), "")
        if evidence and not re.search(r"\]\(https?://", evidence):
            problems.append(f"{path}: '## 근거' has no link. Put the source link on each evidence line, where the reader finds it.")
        for block in text_blocks(body):
            for line in block.splitlines():
                if ROLE.search(line):
                    problems.append(f"{path}: prompt block has a role sentence: '{line.strip()[:50]}'. State the goal, reason, data location and check instead (DESIGN.md 4.2).")
        for ref in CARD_REF.findall(body):
            if ref not in ids:
                problems.append(f"{path}: refers to card `{ref}`, which does not exist. Fix the id or remove the reference.")
    index = (ROOT / "index.md").read_text(encoding="utf-8") if (ROOT / "index.md").exists() else ""
    m = re.search(r"^## 어디서 시작하나\n(.*?)(?=^## )", index, re.S | re.M)
    if cs and not m:
        problems.append("index.md has no '## 어디서 시작하나' map before the category lists. Add one line per kind of task naming 1 to 3 card ids.")
    elif m:
        for ref in re.findall(r"`([a-z0-9][a-z0-9-]+)`", m.group(1)):
            if ref not in ids:
                problems.append(f"index.md: the '어디서 시작하나' map names `{ref}`, which is not a card id.")
    return problems


def check_repo_rules() -> list[str]:
    problems = []
    for name in ("CLAUDE.md", ".claude/CLAUDE.md"):
        path = ROOT / name
        if path.exists() and re.search(r"^\s*@\S*cards/", path.read_text(encoding="utf-8"), re.M):
            problems.append(f"{name} imports a card with @. An imported file loads on every request. Let /ref read index.md and open cards on demand.")
    try:
        tracked = subprocess.run(["git", "ls-files", "--", "raw"], cwd=ROOT, capture_output=True, text=True, timeout=20)
        if tracked.returncode == 0 and tracked.stdout.strip():
            first = tracked.stdout.splitlines()[0]
            problems.append(f"git tracks files under raw/ (first: {first}). Run git rm --cached -r raw and keep raw/ in .gitignore.")
    except (OSError, subprocess.SubprocessError):
        pass  # No git here. The .gitignore entry still applies.
    return problems


def overdue_cards() -> list[str]:
    """Cards whose review_by date has passed. A warning, not a failure, so time alone never blocks a commit."""
    today = date.today().isoformat()
    return [
        f"{c['_path']}: review_by {c['review_by']} has passed. Re-verify the card against its source, then move valid_as_of and review_by."
        for c in cards()
        if c.get("status") in ("active", "needs-review") and DATE.match(c.get("review_by", "")) and c["review_by"] < today
    ]


EXPERIMENT = re.compile(r"^(\d{4}-\d{2}-\d{2}) experiment \| ([^|]+?) \| [^|]*\| (\d{4}-\d{2}-\d{2}) \|")
EXPERIMENT_RESULT = re.compile(r"^\d{4}-\d{2}-\d{2} experiment-result \| ([^|]+?) \|")


def overdue_experiments() -> list[str]:
    """Experiments in log.md whose end date has passed with no experiment-result line. A warning, not a failure."""
    log = ROOT / "log.md"
    if not log.exists():
        return []
    today = date.today().isoformat()
    lines = log.read_text(encoding="utf-8").splitlines()
    closed = {m.group(1) for m in map(EXPERIMENT_RESULT.match, lines) if m}
    return [
        f"log.md: experiment '{m.group(2)}' ended on {m.group(3)} with no result. Count its metric, then add an experiment-result line (keep or drop, with the reason)."
        for m in map(EXPERIMENT.match, lines)
        if m and m.group(3) < today and m.group(2) not in closed
    ]


FEED_CHECK = re.compile(r"^(\d{4}-\d{2}-\d{2}) feed-check \|")
FEED_EXPERIMENT = "weekly-feed-check"


def overdue_feed_check() -> list[str]:
    """Warn when the weekly feed check is more than 7 days old. Counts from the experiment start when no check exists."""
    log = ROOT / "log.md"
    if not log.exists():
        return []
    lines = log.read_text(encoding="utf-8").splitlines()
    started = [m.group(1) for m in map(EXPERIMENT.match, lines) if m and m.group(2) == FEED_EXPERIMENT]
    dropped = any(m and m.group(1) == FEED_EXPERIMENT and "폐기" in line for line in lines for m in [EXPERIMENT_RESULT.match(line)])
    if not started or dropped:
        return []
    last = max([m.group(1) for m in map(FEED_CHECK.match, lines) if m] + started)
    days = (date.today() - date.fromisoformat(last)).days
    if days <= 7:
        return []
    return [f"log.md: the last feed check was {days} days ago ({last}). Run python3 scripts/check_feeds.py and follow DESIGN.md section 12.4."]


def main() -> int:
    check_only = "--check" in sys.argv[1:]
    texts = {}
    for lang, path in READMES.items():
        if not path.exists():
            continue
        current = path.read_text(encoding="utf-8")
        texts[lang] = current
        if not check_only:
            new = regenerate(current, lang)
            if new != current:
                path.write_text(new, encoding="utf-8")
                print(f"updated {path.name}")
    if not check_only:
        return 0
    problems = check(texts)
    for w in overdue_cards() + overdue_experiments() + overdue_feed_check():
        print(f"docs check: warning: {w}", file=sys.stderr)
    for p in problems:
        print(f"docs check: {p}", file=sys.stderr)
    if not problems:
        print("docs check: ok")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
