# Testing Policy

## 1. 목적

테스트를 변경의 부속물이 아니라 behavior contract와 회귀 방지 수단으로 다룬다.

## 2. Test the Behavior That Matters

테스트는 private method 호출 순서 같은 incidental implementation보다 외부에서 의미 있는 behavior를 검증한다.

좋은 테스트는 다음 질문에 답한다.

- 무엇이 깨지면 이 테스트가 실패하는가?
- 사용자가 의존하는 contract를 보호하는가?
- 실패 원인을 test name과 assertion에서 이해할 수 있는가?
- 구현을 안전하게 refactor할 여지를 남기는가?

## 3. Required by Change Type

| 변경 | 최소 기대 |
|---|---|
| Feature | acceptance behavior + 중요한 edge/failure path |
| Bugfix | fix 전 실패 가능한 regression test 또는 동등한 재현 검증 |
| Refactor | 기존 observable behavior 보존 test |
| Architecture/contract | unit + integration/contract + migration/compatibility 검증 |
| Test-only | production behavior를 실제로 보호하는지 mutation/failure reasoning |
| Doc-only | 명령, 링크, example 또는 schema의 실행/구조 검증 |

## 4. Test Level Selection

- **Unit**: 순수 로직, validation, transformation, local failure
- **Integration**: DB, filesystem, framework boundary, component 협력
- **Contract**: API/event/schema의 consumer-provider 호환
- **Lifecycle**: start/stop, cleanup, retry, cancellation, reconnect
- **End-to-end**: 핵심 사용자 journey와 실제 wiring
- **Manual/operational**: 자동화가 아직 불가능한 UI/배포/관찰 검증

가장 낮은 test level만 고집하지 않고 위험을 직접 검증할 수 있는 최소 조합을 선택한다.

## 5. Test Case Selection

해당되는 항목을 선택한다.

- representative success
- empty/missing/invalid input
- boundary value와 duplicate
- permission/authorization
- dependency failure와 timeout
- retry/idempotency/order
- concurrent access와 lifecycle cleanup
- backward compatibility
- bug reproduction

모든 가능한 조합을 나열하는 대신 risk와 contract에 중요한 사례를 선택한다.

## 6. Test Quality

테스트 코드도 production code와 같은 readability와 유지보수 기준을 따른다.

- test name은 조건과 기대 behavior를 표현한다.
- arrange/act/assert 경계를 이해할 수 있다.
- nondeterministic time, network와 shared state를 통제한다.
- assertion은 결과의 핵심 의미를 확인한다.
- fixture와 mock이 실제 contract를 왜곡하지 않는다.
- 지나친 snapshot이나 broad assertion으로 failure를 숨기지 않는다.

## 7. Regression Test

bugfix에서는 가능한 경우:

1. 현재 코드에서 bug를 재현하는 test를 작성한다.
2. fix 전 실패 이유가 보고된 bug와 같은지 확인한다.
3. 최소 fix를 구현한다.
4. regression test와 관련 suite를 통과시킨다.

재현 test가 현실적으로 불가능하면 이유, 대체 evidence와 남은 risk를 기록한다.

## 8. Flaky and Slow Tests

flake를 무조건 재실행해 통과시키지 않는다.

- failure output과 빈도를 기록한다.
- 현재 change가 원인인지 분리한다.
- quarantine이 필요하면 owner, 범위와 복구 조건을 둔다.
- 중요한 gate를 영구적으로 무시하지 않는다.

느린 test는 risk-based stage로 배치하되 필요한 검증을 생략한 것으로 숨기지 않는다.

## 9. Execution Reporting

최종 보고에 포함:

- 실제 실행한 정확한 command
- pass/fail 결과와 relevant count
- 실행하지 못한 test와 이유
- manual verification 결과
- 남은 coverage gap

실행하지 않은 테스트를 통과했다고 표현하지 않는다.

## 10. Test Review Gate

- 변경 behavior를 직접 보호한다.
- fix를 제거하면 regression test가 실패할 수 있다.
- happy path 외 중요한 risk를 포함한다.
- test가 구현 세부에 불필요하게 결합되지 않았다.
- 기존 test style과 command를 따른다.
- test 자체의 false positive/negative 위험을 검토했다.
