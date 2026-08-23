# Change Policy

## 1. 목적

변경을 작고 자족적이며 검토·검증·rollback 가능한 단위로 유지한다.

## 2. Self-contained Change

하나의 change는 하나의 명확한 목적과 완료 조건을 가져야 한다.

같은 change에 포함:

- 요구 behavior를 구현하는 production code
- 그 behavior를 보호하는 test
- 해당 behavior와 직접 관련된 문서
- 구현에 반드시 필요한 최소 구조 변경

분리:

- 무관한 refactor 또는 cleanup
- 대규모 formatter 결과
- 별개의 feature/bugfix
- speculative abstraction
- 독립적으로 배포·검증 가능한 migration 단계

## 3. Scope Contract

구현 전 다음을 정한다.

```text
Goal:
In scope:
Out of scope:
Behavior to preserve:
Files/areas that must not change:
Completion evidence:
```

작업 중 scope가 늘어나면 조용히 흡수하지 않고 plan과 risk tier를 재평가한다.

## 4. Change Decomposition

큰 변경은 다음 전략 중 적절한 방식으로 나눈다.

- vertical slice: 사용자 behavior 하나를 end-to-end로 완성
- horizontal prerequisite: behavior를 바꾸지 않는 호환 가능한 기반 먼저 도입
- expand/migrate/contract: 계약 또는 schema를 양방향 호환 상태로 전환
- test-first protection: 현재 behavior 또는 bug reproduction을 test로 고정

각 단계는 가능하면 독립적으로 build/test되고 안전한 중간 상태를 유지한다.

## 5. Existing Behavior and Contracts

명시적 요구가 없는 한 다음을 보존한다.

- public API와 response/error semantics
- event/message/DTO shape
- persistence와 migration contract
- configuration key와 default behavior
- 사용자-visible workflow
- lifecycle cleanup과 operational behavior

의도적인 contract 변경은 영향, migration과 rollout을 문서화한다.

## 6. Dependencies and Abstractions

새 dependency 또는 abstraction 추가 전 확인:

- 현재 문제를 기존 코드로 명확하게 해결할 수 없는가?
- dependency의 ownership, security, license와 runtime cost를 감당할 수 있는가?
- 새 abstraction이 실제 중복/복잡도를 줄이는가?
- 호출자와 failure behavior가 더 명확해지는가?

한 번만 쓰는 범용 abstraction과 미래 요구사항을 추측한 extension point를 피한다.

## 7. Generated and Mechanical Changes

generated output, dependency lockfile, schema snapshot과 formatter 변경은 생성 원인과 함께 review한다.

- 직접 편집이 금지된 generated file을 손으로 고치지 않는다.
- generated diff가 지나치게 크면 behavior change와 분리할 수 있는지 검토한다.
- generation command와 tool version을 기록한다.

## 8. Emergency Changes

긴급 복구도 correctness와 검증을 포기하는 면허가 아니다. 정상 절차를 줄였다면 다음을 기록한다.

- 긴급성의 근거
- 생략한 gate와 대체 verification
- rollback 조건
- 후속 test/documentation/debt owner와 기한

## 9. Acceptance Gate

- 목적이 하나의 문장으로 설명된다.
- diff에 무관한 변경이 없다.
- behavior와 contract 영향이 명시되었다.
- 필요한 test와 docs가 같은 change에 있다.
- rollback 또는 수정 범위가 이해된다.
- 모든 meaningful changed line이 review되었다.
