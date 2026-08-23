---
document_type: project-canonical
owner: "{{REQUIRED: team or role}}"
last_verified: "{{REQUIRED: YYYY-MM-DD or UNVERIFIED}}"
verification_source:
  - "{{REQUIRED: code paths, structural tests, deployment config, or approved design}}"
---

# Project Architecture

## 1. 목적과 범위

프로젝트의 의도된 component/layer 책임, dependency direction과 기계적으로 보호해야 할 invariant를 정의한다. 현재 코드 디렉터리를 단순 나열하지 않는다.

범위:

- {{REQUIRED: repository/application boundary}}

비범위:

- {{systems documented elsewhere}}

## 2. System Context

```text
{{REQUIRED: users/systems → this system → external systems}}
```

핵심 사용자/consumer, 입력, 출력과 신뢰 경계를 설명한다.

## 3. Domains and Components

| Domain/component | 책임 | 소유 데이터/state | public boundary | code location |
|---|---|---|---|---|
| {{name}} | {{single cohesive responsibility}} | {{state}} | {{API/event/interface}} | `{{path}}` |

## 4. Layers and Dependency Direction

```text
{{REQUIRED: allowed dependency diagram}}
```

| From | 허용 dependency | 금지 dependency | enforcement |
|---|---|---|---|
| {{layer/module}} | {{targets}} | {{targets}} | {{lint/structural test/type boundary}} |

규칙:

- 의존성은 표에 명시된 방향으로만 흐른다.
- cross-cutting concern은 명시된 provider/interface를 통해 들어온다.
- 예외는 암묵적 import가 아니라 승인된 exception record를 요구한다.

## 5. Primary Data Flows

### {{Flow name}}

```text
Input → Validation → Domain processing → Persistence/side effect → Output
```

- Entry/trust boundary: {{location}}
- Validation: {{owner and schema}}
- Transaction/state owner: {{owner}}
- Failure/rollback: {{behavior}}
- Observability: {{logs/metrics/traces}}

핵심 flow별로 반복한다. 모든 함수 호출을 나열하지 않는다.

## 6. Contracts and Boundaries

| Contract | Producer/owner | Consumers | compatibility policy | verification |
|---|---|---|---|---|
| {{API/event/schema/config}} | {{owner}} | {{consumers}} | {{policy}} | {{contract test/schema lint}} |

## 7. State and Lifecycle

- process/session/request state owner: {{REQUIRED}}
- creation/start condition: {{REQUIRED}}
- cleanup/termination condition: {{REQUIRED}}
- retry/idempotency/order semantics: {{REQUIRED if applicable}}
- concurrency boundary: {{REQUIRED if applicable}}

## 8. Persistence and Migration

- source of truth: {{database/store or none}}
- transaction boundary: {{owner}}
- schema/migration location: `{{path}}`
- backward compatibility rule: {{policy}}
- backup/rollback/recovery: {{procedure link}}

## 9. Cross-cutting Concerns

| Concern | entry mechanism | owner | prohibited shortcut |
|---|---|---|---|
| Authentication/authorization | {{provider/interface}} | {{owner}} | {{example}} |
| Validation | {{boundary/schema}} | {{owner}} | unchecked shape |
| Logging/telemetry | {{API}} | {{owner}} | unstructured sensitive output |
| Feature flags/config | {{provider}} | {{owner}} | scattered direct reads |

## 10. Invariants and Enforcement

| Invariant | 이유 | enforcement | command |
|---|---|---|---|
| {{rule}} | {{risk prevented}} | {{lint/test/type/runtime check}} | {{COMMANDS entry}} |

문서에만 있고 enforce되지 않는 invariant는 `manual-review`로 명시하며 자동 강제처럼 표현하지 않는다.

## 11. Architecture Decisions

| Decision | status | rationale source | affected areas |
|---|---|---|---|
| {{decision/link}} | active/superseded | {{approved design/Wiki provenance}} | {{areas}} |

## 12. Change Protocol

다음은 기본 S2다.

- layer/dependency direction 변경
- public contract 또는 persistence model 변경
- 새 framework/service/queue/cache/global state
- transaction/lifecycle owner 변경

versioned ExecPlan, compatibility/rollback, architecture review와 이 문서 갱신이 필요하다.
