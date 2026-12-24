"""Set up this machine: link the skills and the agent into the personal Claude folder, turn on git hooks, link raw/ to a synced folder, and sync the usage log.
이 기기를 준비한다. skill 과 에이전트를 개인 Claude 폴더에 연결하고, git hook 을 켜고, raw/ 를 동기화 폴더에 연결하고, 사용 기록을 맞춘다.

사용법:
    python3 scripts/install.py                 # 설치. 여러 번 실행해도 결과가 같다.
    python3 scripts/install.py --check         # 상태만 확인한다. 아무것도 바꾸지 않는다.
    python3 scripts/install.py --raw <폴더>    # 선택 사항. raw/ 를 클라우드 드라이브 안의 폴더로 연결한다.
    python3 scripts/install.py --sync          # log.md 만 커밋하고, pull 하고, push 한다.
    python3 scripts/install.py --remove        # 이 스크립트가 만든 링크를 지운다.

.claude/skills/ 의 skill 과 .claude/agents/ 의 에이전트를 모두 연결한다. 이 저장소 전용인 aside, verify, run-* 는 뺀다.
폴더를 지우고 다시 실행하면 그 링크도 지운다. 다른 저장소를 가리키는 링크는 건드리지 않는다. 링크는 복사본이 아니다. 카드를 고치면 바로 반영된다.
--sync 는 log.md 만 커밋한다. 카드, 노트, 문서의 변경은 사용자가 직접 커밋한다.
"""
from __future__ import annotations

import os
import subprocess
import sys
from fnmatch import fnmatch
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOME = Path.home() / ".claude"
SKILLS, AGENTS = ROOT / ".claude" / "skills", ROOT / ".claude" / "agents"
# Skills that only make sense inside this repository. A personal "verify" would also hide
# the verify skill of every other repository, because personal skills win over project skills.
LOCAL_ONLY = ("aside", "verify", "run-*")
RAW = ROOT / "raw"


def git(*args: str, check: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=check)


def links() -> list[tuple[Path, Path]]:
    """(link in the personal Claude folder, source in this repository) for every shared skill and agent."""
    skills = [f.parent for f in sorted(SKILLS.glob("*/SKILL.md"))]
    shared = [d for d in skills if not any(fnmatch(d.name, pattern) for pattern in LOCAL_ONLY)]
    return [(HOME / "skills" / d.name, d) for d in shared] + [
        (HOME / "agents" / f.name, f) for f in sorted(AGENTS.glob("*.md"))
    ]


def stale_links() -> list[Path]:
    """Links that point into this repository but should not exist: the source is gone or is local only.
    Links to anywhere else are never returned, broken or not."""
    wanted = {link for link, _ in links()}
    found = []
    for folder, source in ((HOME / "skills", SKILLS), (HOME / "agents", AGENTS)):
        for link in sorted(folder.glob("*")) if folder.is_dir() else []:
            if link.is_symlink() and link not in wanted:
                target = Path(os.path.normpath(link.parent / os.readlink(link)))
                if target.parent == source:
                    found.append(link)
    return found


def linked(link: Path, source: Path) -> bool:
    return link.is_symlink() and source.exists() and link.resolve() == source.resolve()


def all_linked() -> bool:
    return all(linked(link, source) for link, source in links()) and not stale_links()


def check() -> int:
    hooks = git("config", "core.hooksPath").stdout.strip()
    for link, source in links():
        print(f"link: {'ok' if linked(link, source) else 'missing'} ({link})")
    for link in stale_links():
        print(f"link: stale, run install.py to remove it ({link})")
    print(f"git hooks: {'ok' if hooks == '.githooks' else 'off'}")
    if RAW.is_symlink():
        print(f"raw/: linked to {RAW.resolve()}")
    elif RAW.is_dir():
        print("raw/: a local folder. It holds the sources that this machine brought in. This is the normal state.")
    else:
        print("raw/: none on this machine. /ref, /plan-check and ref-verifier do not need it. To check a card again, open its source link.")
    pending = git("status", "--porcelain", "--", "log.md").stdout.strip()
    print(f"log.md: {'has lines that are not committed. Run --sync.' if pending else 'committed'}")
    return 0 if all_linked() and hooks == ".githooks" else 1


def link_raw(target_arg: str) -> int:
    target = Path(target_arg).expanduser().resolve()
    if RAW.is_symlink():
        print(f"raw/ already links to {RAW.resolve()}. Remove the link yourself to change it.")
        return 0 if RAW.resolve() == target else 1
    if RAW.is_dir() and any(RAW.iterdir()):
        print(
            f"raw/ holds files on this machine. This script does not move source files.\n"
            f"Move them yourself, then run this again:\n"
            f"  mkdir -p '{target}' && mv '{RAW}'/* '{target}'/ && rmdir '{RAW}'",
            file=sys.stderr,
        )
        return 1
    if RAW.is_dir():
        RAW.rmdir()
    target.mkdir(parents=True, exist_ok=True)
    RAW.symlink_to(target, target_is_directory=True)
    print(f"linked {RAW} -> {target}")
    return 0


def sync() -> int:
    if git("status", "--porcelain", "--", "log.md").stdout.strip():
        # Commit log.md only. The pre-commit hook is skipped because nothing else is in this commit.
        done = git("commit", "--no-verify", "-m", "log: 사용 기록 동기화", "--", "log.md")
        if done.returncode != 0:
            print(done.stderr.strip() or done.stdout.strip(), file=sys.stderr)
            return 1
        print("committed log.md")
    else:
        print("log.md: nothing to commit")
    for step in (("pull", "--rebase", "--autostash"), ("push",)):
        done = git(*step)
        if done.returncode != 0:
            print(f"git {' '.join(step)} failed:\n{done.stderr.strip()}", file=sys.stderr)
            return 1
        print(f"git {step[0]}: ok")
    return 0


def main() -> int:
    args = sys.argv[1:]
    arg = args[0] if args else ""
    if arg == "--check":
        return check()
    if arg == "--sync":
        return sync()
    if arg == "--raw":
        if len(args) < 2:
            print("Usage: python3 scripts/install.py --raw <folder inside your cloud drive>", file=sys.stderr)
            return 1
        return link_raw(args[1])
    if arg == "--remove":
        for link, source in links():
            if link.is_symlink() and link.resolve() == source.resolve():
                link.unlink()
                print(f"removed {link}")
            else:
                print(f"{link} is not a link to this repository. Nothing removed.")
        return 0
    failed = False
    for link in stale_links():
        link.unlink()
        print(f"removed a stale link: {link}")
    for link, source in links():
        if linked(link, source):
            print(f"link: already ok ({link})")
        elif link.exists() or link.is_symlink():
            print(f"{link} already exists and points somewhere else. Remove it yourself, then run this again.", file=sys.stderr)
            failed = True
        else:
            link.parent.mkdir(parents=True, exist_ok=True)
            try:
                link.symlink_to(source, target_is_directory=source.is_dir())
            except OSError as e:
                print(f"Could not create the link: {e}. On Windows, turn on Developer Mode or run as administrator.", file=sys.stderr)
                return 1
            print(f"linked {link} -> {source}")
    if failed:
        return 1
    git("config", "core.hooksPath", ".githooks", check=True)
    print("git hooks: on")
    print("Open a new Claude Code session in any project and type / to see the skills.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
