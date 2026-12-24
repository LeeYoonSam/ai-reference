---
id: principles-and-threat-model-in-repo
title: 제품 원칙, 디자인 원칙, 위협 모델을 저장소에 문서로 둔다
type: pattern
scope: agent-task
tags: [context, principles, security, docs]
source_note: notes/2026-12-23_boris-cherny_how-i-use-claude-code.md
source_url: "https://x.com/bcherny/status/2135821797371326959"
author: Boris Cherny (Anthropic)
tier: T1
source_date: 2026-12-23
valid_as_of: 2026-12-24
model_context: 글은 Opus 5.6 을 지금 모델의 예로 든다
half_life: medium
review_by: 2027-12-24
status: active
superseded_by:
---
## 원칙

Claude 가 짐작으로 채우던 판단 기준을 저장소의 문서로 준다. 글이 든 파일은 `docs/PRODUCT.md`, `docs/DESIGN.md`, `docs/SECURITY.md` 다. 위협 모델에는 보안에서 무엇을 신경 쓰는지 적는다. 걱정하지 않을 것도 함께 적으면 과한 방어를 줄일 수 있다. 마지막 문장은 이 카드의 해석이다.

## 언제 쓰나

- Claude 가 필요 없는 검증, 암호화, 확인 단계를 자꾸 더할 때 쓴다. 위협 모델이 없다는 신호일 수 있다. 이 항목은 이 카드의 해석이다.
- 결과가 동작은 하지만 "우리 제품답지 않다" 고 반복해서 고칠 때 쓴다. 이 항목은 이 카드의 해석이다.
- 같은 역할의 문서가 이미 있으면 새로 만들지 않고 `CLAUDE.md` 에서 가리킨다. 이 항목은 이 카드의 해석이다.

## 프롬프트 문장

```text
이 저장소의 위협 모델 초안을 docs/SECURITY.md 에 써 줘.
근거: 코드와 기존 문서에서 확인한 것만 쓰고, 확인하지 못한 것은 나에게 질문으로 남겨 줘.
담을 것: 지킬 것, 막을 상대와 경로, 걱정하지 않을 것과 그 이유.
끝나면 지금 코드에서 이 모델보다 과한 방어와 모자란 방어를 각각 목록으로 보여 줘. 코드는 고치지 마.
```

## 근거

- 글은 저장소에 이 문서 3개를 두는 실험을 시작했다고 적는다. 목적은 "so that the model does things our way rather than the way it assumes a product should work" 다. [8/](https://x.com/bcherny/status/2135821797371326959)
- 글은 위협 모델이 특히 유용하다고 적는다. "without them, Claude can assume the worst and be overly conservative." [8/](https://x.com/bcherny/status/2135821797371326959)
- 공식 문서: `CLAUDE.md` 에서 `@` 로 import 한 파일은 그 `CLAUDE.md` 와 함께 로드된다. 저장소 루트의 `CLAUDE.md` 이면 매 세션 시작할 때다. 긴 원칙 문서는 링크로 가리키는 편이 컨텍스트를 덜 쓴다. 뒤 문장은 이 카드의 해석이다. [문서](https://code.claude.com/docs/en/memory)
- 주의: 저자는 "I have started experimenting" 이라고 적는다. 오래 써서 확인한 방식이 아니다. 효과를 잰 수치는 이 원천에 없다.
