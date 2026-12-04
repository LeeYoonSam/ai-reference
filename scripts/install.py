"""Set up this machine: link the skills and the agent into the personal Claude folder, turn on git hooks, link raw/ to a synced folder, and sync the usage log.
이 기기를 준비한다. skill 과 에이전트를 개인 Claude 폴더에 연결하고, git hook 을 켜고, raw/ 를 동기화 폴더에 연결하고, 사용 기록을 맞춘다.

사용법:
    python3 scripts/install.py                 # 설치. 여러 번 실행해도 결과가 같다.
    python3 scripts/install.py --check         # 상태만 확인한다. 아무것도 바꾸지 않는다.
    python3 scripts/install.py --raw <폴더>    # 선택 사항. raw/ 를 클라우드 드라이브 안의 폴더로 연결한다.
    python3 scripts/install.py --sync          # log.md 만 커밋하고, pull 하고, push 한다.
    python3 scripts/install.py --remove        # 이 스크립트가 만든 링크를 지운다.

연결하는 것은 /ref, /plan-check, ref-verifier 에이전트다. 링크는 복사본이 아니다. 카드를 고치면 바로 반영된다.
--sync 는 log.md 만 커밋한다. 카드, 노트, 문서의 변경은 사용자가 직접 커밋한다.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOME = Path.home() / ".claude"
# (link in the personal Claude folder, source in this repository)
LINKS = [
    (HOME / "skills" / "ref", ROOT / ".claude" / "skills" / "ref"),
    (HOME / "skills" / "plan-check", ROOT / ".claude" / "skills" / "plan-check"),
    (HOME / "agents" / "ref-verifier.md", ROOT / ".claude" / "agents" / "ref-verifier.md"),
]
RAW = ROOT / "raw"


def git(*args: str, check: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=check)


def linked(link: Path, source: Path) -> bool:
    return link.is_symlink() and source.exists() and link.resolve() == source.resolve()


def all_linked() -> bool:
    return all(linked(link, source) for link, source in LINKS)


def check() -> int:
    hooks = git("config", "core.hooksPath").stdout.strip()
    for link, source in LINKS:
        print(f"link: {'ok' if linked(link, source) else 'missing'} ({link})")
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
        for link, source in LINKS:
            if link.is_symlink() and link.resolve() == source.resolve():
                link.unlink()
                print(f"removed {link}")
            else:
                print(f"{link} is not a link to this repository. Nothing removed.")
        return 0
    failed = False
    for link, source in LINKS:
        if not source.exists():
            # The experiment was dropped and its file deleted. Remove a link that this script made earlier.
            if link.is_symlink() and not link.exists():
                link.unlink()
                print(f"removed a dangling link: {link}")
            continue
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
    print("Open a new Claude Code session in any project and type /ref or /plan-check.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
