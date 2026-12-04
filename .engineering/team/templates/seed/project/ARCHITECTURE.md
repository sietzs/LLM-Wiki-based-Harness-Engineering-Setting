---
last_verified: "{{YYYY-MM-DD}}"  # 이 문서를 code와 마지막으로 대조한 날짜. 전부 검증했다는 뜻이 아니다.
---

# Architecture

**의도된** 구조를 적는다. 디렉터리 나열이 아니라 책임, 의존 방향, 지켜야 할 invariant다. 실제 code와 다르면 어느 쪽이 틀렸는지 판정한다(`.engineering/team/HARNESS.md` 8절).

## Components

| Component | 책임 | 소유 데이터/state | 위치 |
|---|---|---|---|
| {{이름}} | {{책임}} | {{state}} | `{{path}}` |

## 의존 방향

```text
{{예: UI → Service → Repository. 역방향 금지.}}
```

| From | 허용 | 금지 | 강제 수단 (lint/test/없음) |
|---|---|---|---|
| {{layer}} | {{허용}} | {{금지}} | {{수단}} |

## 핵심 흐름

{{주요 요청 1~3개의 입력 → 검증 → 처리 → 저장/부작용 → 출력. 신뢰 경계와 실패 시 동작 포함.}}

## Contract

{{public API, event, schema, 설정 key 중 호환성을 지켜야 하는 것과 변경 규칙. 없으면 "없음"}}

## Invariant

| Invariant | 이유 | 강제 수단 |
|---|---|---|
| {{항상 참이어야 하는 것}} | {{이유}} | {{test/lint/리뷰}} |
