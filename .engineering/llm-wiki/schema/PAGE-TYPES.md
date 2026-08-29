# Wiki Page Types

## 1. 목적

Wiki content page의 허용 type, 책임과 필수 section을 정의한다. 하나의 page에 여러 책임을 섞지 않는다.

공통 metadata와 status는 [../SCHEMA.md](../SCHEMA.md)를 따른다.

## 2. Common Sections

모든 content page에 포함:

1. `Summary`
2. type별 본문
3. `Evidence and Provenance`
4. `Related Pages`
5. `Open Questions or Freshness Risks`

## 3. Architecture

위치: `wiki/architecture/`

목적: 여러 component/domain을 가로지르는 구조, data/control flow와 dependency 관계의 누적 설명.

필수 section:

- Scope
- Current Structure
- Boundaries and Dependencies
- Key Flows
- Invariants and Enforcement
- Decisions Affecting This View

금지:

- Project `ARCHITECTURE.md`를 override하는 normative rule
- code/source 없이 이상적 architecture를 현재 사실처럼 기술

## 4. Component

위치: `wiki/components/`

목적: 특정 service/module/component의 책임, contract, state, 관계와 알려진 failure behavior를 누적.

필수 section:

- Responsibility and Boundary
- Inputs/Outputs and Contracts
- State and Lifecycle
- Dependencies and Consumers
- Failure and Observability
- Known Constraints

하나의 파일/class 목록이 아니라 안정적인 component concept를 다룬다.

## 5. Decision

위치: `wiki/decisions/`

목적: 승인된 결정, 당시 context/rationale, alternatives, consequences와 supersession을 연결.

추가 metadata:

```yaml
decision_status: proposed|accepted|rejected|superseded
decided_at: YYYY-MM-DD
decision_authority: <approved source/owner>
supersedes: []
superseded_by: null
```

필수 section:

- Decision
- Context
- Evidence and Constraints
- Alternatives Considered
- Consequences
- Revisit Conditions

Wiki가 결정을 승인하지 않는다. 승인 source를 synthesis한다.

## 6. Concept

위치: `wiki/concepts/`

목적: 프로젝트 고유 domain/technical term의 정확한 의미, 경계, 예와 관련 component를 설명.

필수 section:

- Definition
- Scope and Non-examples
- Representation in Code/Data
- Related Concepts/Components

generic 용어 사전이나 외부 문서 복사본을 만들지 않는다.

## 7. Incident

위치: `wiki/incidents/`

목적: 승인 incident source를 바탕으로 symptom, impact, confirmed root cause, resolution과 prevention을 누적.

필수 section:

- Summary and Impact
- Timeline Reference
- Detection and Symptoms
- Root Cause
- Contributing Conditions
- Resolution and Verification
- Preventive Controls
- Related Components/Decisions

root cause가 확정되지 않았으면 candidate로 명확히 표시한다.

## 8. Constraint

위치: `wiki/constraints/`

목적: 여러 source/incident/decision에서 드러난 제약의 배경과 영향을 synthesis.

필수 section:

- Constraint Summary
- Scope and Impact
- Evidence
- Current Controls
- Affected Components/Decisions
- Revisit Conditions

현재 따라야 할 normative constraint 자체는 Project `CONSTRAINTS.md`가 authority다.

## 9. Pattern

위치: `wiki/patterns/`

목적: 여러 검증된 code instance와 결과에서 확인된 프로젝트 고유 구현 pattern, 적용 조건과 trade-off.

필수 section:

- Problem and Context
- Pattern
- Applicability
- Known Good Instances
- Trade-offs and Failure Modes
- Related Convention/Enforcement

한 번 사용된 코드나 개인 preference를 pattern으로 승격하지 않는다.

## 10. Split and Merge Rules

Page 분리 신호:

- 서로 다른 owner/source cadence
- 한 subject의 변경이 다른 subject와 독립적
- query가 필요한 section을 찾기 어려움
- page type 책임이 두 개 이상 섞임

Page 병합 신호:

- 동일 entity/decision에 대한 중복 page
- 독립적 provenance나 lifecycle이 없음
- 한 page가 link stub만 유지

merge 시 old page를 즉시 삭제하지 않고 superseded/redirect 정보를 남기고 inbound link를 갱신한다.

## 11. Page Creation Gate

- 기존 page update로 해결할 수 없는가?
- stable subject와 page type이 있는가?
- 하나 이상의 유효 provenance가 있는가?
- future query에서 독립적으로 찾을 가치가 있는가?
- index category와 related page가 명확한가?
