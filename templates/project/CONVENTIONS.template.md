---
document_type: project-canonical
owner: "{{REQUIRED: team or role}}"
last_verified: "{{REQUIRED: YYYY-MM-DD or UNVERIFIED}}"
verification_source:
  - "{{REQUIRED: style config, representative code, lint/test config}}"
---

# Project Conventions

## 1. 목적

이 프로젝트에서 선택한 구현 관례를 기록한다. 일반적인 프로그래밍 조언을 반복하지 않고, 동등한 선택지 사이에서 일관성을 만드는 프로젝트 고유 규칙에 집중한다.

## 2. Repository Layout

| 경로 | 책임 | 허용 내용 | 금지 내용 |
|---|---|---|---|
| `{{path}}` | {{responsibility}} | {{content}} | {{content}} |

파일 배치가 architecture boundary라면 [ARCHITECTURE.md](./ARCHITECTURE.md)에 정의하고 여기서는 naming/layout만 설명한다.

## 3. Naming

| 대상 | convention | 좋은 예 | 피할 예 |
|---|---|---|---|
| files/modules | {{rule}} | {{example}} | {{example}} |
| types/classes | {{rule}} | {{example}} | {{example}} |
| functions | {{rule}} | {{example}} | {{example}} |
| tests | {{condition + behavior style}} | {{example}} | {{example}} |
| API/schema fields | {{rule}} | {{example}} | {{example}} |

generic `data`, `manager`, `helper`, `util`은 실제 책임을 표현할 때만 사용한다.

## 4. Error Handling

- domain error representation: {{REQUIRED}}
- boundary translation: {{REQUIRED}}
- retryable vs terminal classification: {{if applicable}}
- user-facing error policy: {{REQUIRED}}
- prohibited patterns: {{silent catch, unchecked assertion, etc.}}

error를 log한 뒤 다시 던져 중복 기록하는지, 민감 정보가 노출되는지 프로젝트 실제 pattern을 명시한다.

## 5. Validation and Data Shapes

- external/untrusted input boundary: {{locations}}
- validation/schema mechanism: {{mechanism}}
- internal typed representation: {{pattern}}
- serialization/deserialization convention: {{pattern}}
- unknown/missing field policy: {{policy}}

## 6. Logging and Observability

- logger/telemetry API: {{REQUIRED}}
- required context fields: {{request/session/correlation IDs}}
- level convention: {{debug/info/warn/error}}
- sensitive data rule: {{REQUIRED}}
- metric/trace naming: {{if applicable}}

## 7. Async, Concurrency and Lifecycle

- cancellation propagation: {{policy}}
- timeout/retry ownership: {{policy}}
- resource cleanup: {{pattern}}
- concurrency limits: {{pattern}}
- idempotency/ordering: {{if applicable}}

## 8. Tests

- test file location/naming: {{REQUIRED}}
- unit/integration/contract markers: {{REQUIRED}}
- fixture/factory pattern: {{REQUIRED}}
- mock/fake boundary: {{REQUIRED}}
- time/random/network control: {{REQUIRED}}
- snapshot policy: {{if applicable}}

실행 명령은 [COMMANDS.md](./COMMANDS.md)에만 정의한다.

## 9. Comments and Documentation

- comment는 non-obvious 이유와 constraint를 설명한다.
- public API documentation convention: {{REQUIRED}}
- TODO format: {{owner/context/tracking requirement}}
- generated file header: {{if applicable}}

## 10. Generated Code and Dependencies

- generated paths: {{paths}}
- source inputs: {{paths}}
- generation command: [COMMANDS.md](./COMMANDS.md)
- 직접 편집 금지 범위: {{paths}}
- dependency 추가 review 기준: {{policy}}

## 11. Local Exceptions

| 규칙 | scope | reason/evidence | owner | expiry |
|---|---|---|---|---|
| {{exception or none}} | {{scope}} | {{reason}} | {{owner}} | {{date/null}} |

관찰되는 기존 위반은 자동으로 convention이 아니다. 승인된 규칙과 반복된 나쁜 패턴을 구분한다.
