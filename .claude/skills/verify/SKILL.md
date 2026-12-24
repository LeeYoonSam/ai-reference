---
name: verify
description: 이 저장소의 skill, 에이전트, 스크립트를 바꾼 뒤 실제로 실행해서 깨뜨려 본다. 커밋 전에 쓴다. 카드, 노트, 문서만 바꿨으면 쓰지 않는다.
---

저장소 루트에서 실행한다. 카드와 문서의 형식은 pre-commit 의 `update_docs.py --check` 가 본다. 여기서는 바꾼 것을 움직여 본다.

1. 스크립트: 바꾼 스크립트를 실행한다. 빈 입력, 없는 파일, 같은 명령 두 번을 넣어 본다. `install.py` 는 `HOME=$(mktemp -d)` 로 실행한다. 폴더를 지운 뒤 링크가 없어지는지, 다른 곳을 가리키는 링크가 남는지 본다. 이 명령은 저장소의 git 설정 `core.hooksPath` 도 쓴다.
2. skill: 임시 폴더에 복사한 저장소에서 새 세션으로 부른다. `claude --setting-sources project -p "/<이름> <입력>" < /dev/null`. `--setting-sources project` 를 빼면 개인 폴더의 링크가 먼저라서 원본이 실행된다. 만든 세션의 기억 없이 끝까지 가는지, 묻지 않고 파일을 바꾸지 않는지 본다. `/ref`, `/plan-check`, `ref-verifier` 는 부를 때마다 `log.md` 에 줄을 더하므로 원본에서 시험하지 않는다.
3. 실행한 명령과 나온 결과를 말한다. 실행하지 못했으면 오류를 그대로 적는다.
