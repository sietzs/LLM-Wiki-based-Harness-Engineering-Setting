# Architecture Change Playbook

## 1. 적용 조건

module/layer boundary, dependency direction, public contract, persistence model, service topology 또는 cross-cutting infrastructure를 바꿀 때 사용한다.

기본 risk tier는 S2이며 [../core/PLANNING.md](../core/PLANNING.md)의 versioned ExecPlan이 필요하다.

## 2. Required Context

- 승인 requirement와 non-goals
- `.engineering/project/ARCHITECTURE.md`
- `.engineering/project/CONSTRAINTS.md`
- `.engineering/project/STACK.md`, `COMMANDS.md`
- 관련 Wiki decisions/constraints와 provenance
- current dependency graph와 tests
- [../standards/CHANGE-POLICY.md](../standards/CHANGE-POLICY.md)의 decomposition 전략 (expand/migrate/contract)

## 3. Workflow

### A. Describe Current State

현재 component, owner, data flow, dependency direction, contract, failure/operational behavior를 evidence와 함께 기록한다.

### B. Define the Architecture Problem

증상이나 개인 선호가 아니라 현재 구조가 요구사항/제약을 만족하지 못하는 이유를 설명한다.

### C. Evaluate Alternatives

최소한 다음을 비교한다.

- 현 구조의 작은 local change
- 제안 architecture change
- 변경하지 않을 경우의 cost/risk

각 선택지의 complexity, compatibility, operation, migration, testability와 reversibility를 평가한다.

### D. Specify Boundaries and Invariants

- 각 layer/module 책임
- 허용/금지 dependency
- validation과 trust boundary
- API/DTO/event/schema
- state ownership와 lifecycle
- error, retry, transaction semantics
- observability와 SLO impact

### E. Plan Compatible Migration

가능하면 protect → expand → migrate → verify → contract 순서로 나눈다. mixed version 상태, rollback과 data recovery를 설계한다.

### F. Encode Enforcement

문서만 작성하지 않고 가능한 invariant를 type, schema, structural test, lint, CI 또는 runtime check로 강제한다.

### G. Implement and Validate per Slice

각 slice가 안전한 중간 상태를 만들고 독립적으로 검증되도록 한다. 마지막에만 전체 test를 실행하는 방식을 피한다.

### H. Architecture and Engineering Review

architecture fit, forbidden dependency, compatibility, migration, rollback, operation과 일반 code quality를 각각 review한다.

## 4. Required ExecPlan Sections

- problem/outcome
- current-state evidence
- proposed boundaries and invariants
- alternatives and rejected reasons
- dependency/data/contract changes
- migration and backward compatibility
- validation and observability
- rollback/recovery
- decision and progress log

## 5. Completion Gate

- canonical architecture가 새 의도를 정확히 반영한다.
- migration과 rollback이 검증되었다.
- old/new contract compatibility가 설명·테스트되었다.
- boundary가 가능한 범위에서 기계적으로 강제된다.
- 운영자가 rollout 상태와 failure를 관찰할 수 있다.
- deprecated path 제거 조건과 owner가 명확하다.
- architecture/engineering review blocker가 없다.
- 변경이 [../standards/ENGINEERING-PRINCIPLES.md](../standards/ENGINEERING-PRINCIPLES.md)의 단순성·계층 존중·정확성 원칙을 지켰다.
- S1 이상이면 [../review/ENGINEERING-REVIEW.md](../review/ENGINEERING-REVIEW.md)(Google Engineering Practices 기반)를 열어 4.1 Design부터 4.10 Broader Context까지 순서대로 리뷰하고, 결과 행을 검증 표에 남긴다.
- `DEVELOPMENT-LOG.md` 항목에 `risk:`와 실제 연 문서의 `refs:` 기호 줄을 남긴다. S1 이상인데 `refs`에 `E+`가 없으면 lint가 error를 낸다.

## 6. Prohibited Shortcuts

- “확장성”만으로 새 framework/service 도입
- data migration과 reader/writer 변경을 한 번에 비가역적으로 수행
- 문서만으로 dependency boundary 강제
- current code pattern을 조사하지 않고 이상적 구조로 rewrite
- rollback을 “git revert” 한 줄로 끝내기
