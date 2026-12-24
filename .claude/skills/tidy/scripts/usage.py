"""Count how often each personal skill and agent was used, from records that already exist. Read-only.
개인 skill 과 에이전트가 얼마나 쓰였는지 이미 있는 기록으로 센다. 읽기만 한다.

Usage:
    python3 usage.py [--days 30]                      # one row per personal skill or agent
    python3 usage.py --samples <skill> [--limit 8]    # what the user said right after each use

Three sources. None is complete, so a low number does not prove that a skill is unused:
  - ~/.claude.json "skillUsage": total count and last use. Not documented, so it may change or vanish.
  - ~/.claude/projects/*/*.jsonl: sessions on this machine. Claude Code deletes old ones (30 days by default).
    "opened" counts sessions that opened the SKILL.md file. That can be a use, an edit, or a study.
  - log.md in this repository: lines that /ref, /plan-check, /aside and ref-verifier add on each use.
"""
from __future__ import annotations

import argparse
import json
import re
import time
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

CLAUDE = Path.home() / ".claude"
COMMAND = re.compile(r"<command-name>/?([\w:.-]+)</command-name>")
ROOT = Path(__file__).resolve().parents[4]
LOG_KIND = {"recommend": "ref", "plan-check": "plan-check", "requested": "aside", "verify": "ref-verifier"}
OPENED = re.compile(r"([\w.-]+)/SKILL\.md")
SECRET = re.compile(r"(?i)\b(?:sk-|ghp_|xox[a-z]-|AKIA|eyJ)[\w./+=-]{8,}|(?:token|password|secret|api[_-]?key)\s*[=:]\s*\S+")


def personal_skills() -> dict[str, dict]:
    found = {}
    for d in sorted((CLAUDE / "skills").glob("*")):
        f = d / "SKILL.md"
        if d.name.startswith(".") or not f.is_file():
            continue
        head = f.read_text(encoding="utf-8", errors="ignore").split("\n---", 1)[0]
        found[d.name] = {
            "path": str(d.resolve()),
            "manual": bool(re.search(r"^disable-model-invocation:\s*true", head, re.M)),
            "chars": len(head),
        }
    for f in sorted((CLAUDE / "agents").glob("*.md")):
        if not f.exists():
            continue
        head = f.read_text(encoding="utf-8", errors="ignore").split("\n---", 1)[0]
        found[f.stem] = {"path": str(f.resolve()), "manual": False, "chars": len(head)}
    return found


def broken_links() -> list[str]:
    links = [*(CLAUDE / "skills").glob("*"), *(CLAUDE / "agents").glob("*")]
    return [f"{x} -> {x.readlink()}" for x in sorted(links) if x.is_symlink() and not x.exists()]


def log_lines() -> dict[str, tuple[int, str]]:
    """{name: (number of lines, last date)} from log.md."""
    out: dict[str, tuple[int, str]] = {}
    log = ROOT / "log.md"
    for m in re.finditer(r"^(\d{4}-\d{2}-\d{2}) ([\w-]+) \|", log.read_text(encoding="utf-8") if log.is_file() else "", re.M):
        if m.group(2) in LOG_KIND:
            name = LOG_KIND[m.group(2)]
            out[name] = (out.get(name, (0, ""))[0] + 1, m.group(1))
    return out


def text_of(content) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return " ".join(b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text")
    return ""


def uses_in(path: str) -> list[tuple]:
    """(name, 'user', 'model' or 'opened', project, session, next message the user typed) for one session file."""
    f = Path(path)
    out: list[tuple] = []
    waiting: list[tuple[str, str]] = []
    for line in f.open(encoding="utf-8", errors="ignore"):
        # Tool results are most of the bytes and never hold a skill call or a typed message.
        if '"type":"tool_use"' not in line and ('"type":"user"' not in line or '"type":"tool_result"' in line):
            continue
        try:
            d = json.loads(line)
        except ValueError:
            continue
        content = (d.get("message") or {}).get("content") if isinstance(d.get("message"), dict) else None
        if d.get("type") == "assistant" and isinstance(content, list):
            for b in content:
                if not isinstance(b, dict) or b.get("type") != "tool_use":
                    continue
                args = b.get("input") or {}
                if b.get("name") == "Skill":
                    waiting.append((str(args.get("skill", "")), "model"))
                elif b.get("name") in ("Agent", "Task"):
                    waiting.append((str(args.get("subagent_type", "")), "model"))
                elif b.get("name") in ("Read", "Bash"):
                    opened = OPENED.findall(str(args.get("file_path") or args.get("command") or ""))
                    out += [(name, "opened", f.parent.name, f.stem, None) for name in set(opened)]
        elif d.get("type") == "user" and not d.get("isMeta"):
            text = text_of(content).strip()
            command = COMMAND.search(text)
            typed = (d.get("origin") or {}).get("kind") == "human" if isinstance(d.get("origin"), dict) else False
            if typed or command:
                said = "" if command else text
                out += [(name, who, f.parent.name, f.stem, said) for name, who in waiting]
                waiting = []
            if command:
                waiting.append((command.group(1), "user"))
    return out + [(name, who, f.parent.name, f.stem, None) for name, who in waiting]


def uses(days: int) -> list[tuple]:
    cutoff = time.time() - days * 86400
    files = [str(f) for f in (CLAUDE / "projects").glob("*/*.jsonl") if f.stat().st_mtime >= cutoff]
    with ProcessPoolExecutor(max_workers=4) as pool:
        return [u for found in pool.map(uses_in, files, chunksize=16) for u in found]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--days", type=int, default=30)
    ap.add_argument("--samples", metavar="SKILL")
    ap.add_argument("--limit", type=int, default=8)
    a = ap.parse_args()

    if a.samples:
        rows = [(p, s, said) for name, who, p, s, said in uses(a.days) if name == a.samples and who != "opened"]
        followed = [r for r in rows if r[2]]
        print(f"{a.samples}: {len(rows)} uses in {a.days} days, {len(followed)} followed by a typed message")
        for project, session, said in followed[-a.limit:]:
            print(f"- [{session[:8]}] {SECRET.sub('[masked]', ' '.join(said.split()))[:240]}")
        return 0

    try:
        total = json.loads((Path.home() / ".claude.json").read_text(encoding="utf-8")).get("skillUsage") or {}
    except (OSError, ValueError):
        total = {}
    recent: dict[str, dict] = defaultdict(lambda: {"user": 0, "model": 0, "opened": set(), "sessions": set(), "projects": set()})
    for name, who, project, session, _ in uses(a.days):
        r = recent[name]
        if who == "opened":
            r["opened"].add(session)
            continue
        r[who] += 1
        r["sessions"].add(session)
        r["projects"].add(project)
    skills = personal_skills()
    logged = log_lines()
    print(f"skills and agents: {len(skills)} | window: {a.days} days | total counts: {'yes' if total else 'not available'}")
    print("name | total | last used | user | model | sessions | folders | opened | log lines (last) | manual only | listing chars | path")
    rows = []
    for name, info in skills.items():
        t, r = total.get(name) or {}, recent[name]
        last = time.strftime("%F", time.localtime(t["lastUsedAt"] / 1000)) if t.get("lastUsedAt") else "-"
        rows.append((t.get("usageCount", 0), last, name, r, info))
    for count, last, name, r, info in sorted(rows, key=lambda x: (x[0], x[1])):
        print(f"{name} | {count} | {last} | {r['user']} | {r['model']} | {len(r['sessions'])} | {len(r['projects'])} | "
              f"{len(r['opened'])} | {'{} ({})'.format(*logged[name]) if name in logged else '-'} | "
              f"{'yes' if info['manual'] else 'no'} | {0 if info['manual'] else info['chars']} | {info['path']}")
    for link in broken_links():
        print(f"broken link: {link}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
