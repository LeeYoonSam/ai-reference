---
id: codebase-is-the-largest-input
title: 코드베이스가 에이전트의 가장 큰 입력이다. 나쁜 예시를 먼저 지운다
type: principle
scope: agent-task
tags: [environment, context, codebase]
source_note: notes/2026-11-14_ai-engineer_all-code-is-slop.md
source_url: "https://www.youtube.com/watch?v=O_zcc6Xl12g&t=181s"
author: Lauren Tan (SpaceXSI, Grok Bot)
tier: T1
source_date: 2026-11-14
valid_as_of: 2026-12-04
model_context: Grok Bot, Cursor, 2026-11
half_life: medium
review_by: 2027-12-04
status: active
superseded_by:
---
## 원칙

에이전트는 입력을 바탕으로 출력을 만든다. 저장소의 기존 코드는 에이전트의 가장 큰 입력 중 하나다. 워크어라운드, 안티패턴, 폐기된 코드, 기술 부채는 다음 에이전트에게 확립된 패턴으로 보인다. 그래서 에이전트는 그것을 복제한다. 사용자는 에이전트가 좋은 것만 복사하도록 나쁜 예시를 저장소에서 지운다.

## 언제 쓰나

- 에이전트가 프롬프트의 지시와 다르게 저장소의 옛 방식을 따라 할 때 쓴다.
- 새 규칙이나 새 린트를 더할 때 쓴다. 기존 위반을 같이 정리한다.
- 에이전트에게 "기존 파일을 참고해서 만들어 줘" 라고 맡기기 전에 쓴다. 참고할 파일이 본보기로 적절한지 먼저 본다.

## 프롬프트 문장

```text
[새 작업] 을 시작하기 전에, 이 저장소에서 같은 종류의 기존 구현을 모두 찾아 줘.
구현 방식이 2가지 이상이면, 방식별로 파일 수와 가장 최근 수정일을 표로 보여 줘.
어느 방식을 본보기로 삼을지 내가 정한다. 내가 고르지 않은 방식의 파일은 정리 대상 목록으로 따로 적어 줘.
```

## 근거

- Lauren Tan 은 에이전트가 입력을 바탕으로 출력을 만들고, 코드베이스가 가장 큰 입력 중 하나라고 말했다. [▶ 03:01](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=181s)
- 발표자는 워크어라운드, 안티패턴, deprecated 코드, 기술 부채가 코드베이스의 확립된 패턴처럼 보여서 다음 에이전트가 그대로 복사한다고 말했다. 발표자는 이것을 정원에 퍼지는 잡초에 비유했다. [▶ 04:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=264s)
- 발표자는 에이전트가 항상 좋은 것을 복사하도록 코드베이스를 최대한 깨끗하게 유지하라고 말했다. [▶ 04:51](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=291s)
- 사례: Cursor 에서 에이전트는 `setTimeout` 같은 명령형 타이머를 빠른 수정으로 썼다. [▶ 07:22](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=442s) 타이머가 코드 전체로 퍼졌고 앱 성능이 나빠졌다. [▶ 08:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=492s)
- 발표자는 결론에서 린트 규칙으로 새 안티패턴을 막고 옛 패턴도 정리하라고 말했다. [▶ 15:17](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=917s)
- 주의: 자동 생성 자막 기준이다. 사례는 발표자의 자기 보고다.
