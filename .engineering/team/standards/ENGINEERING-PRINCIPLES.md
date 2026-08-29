# Engineering Principles

## 1. 목적

모든 변경과 리뷰에서 사용하는 공통 품질 기준을 정의한다. 이 문서는 작업 절차가 아니라 판단 기준이다.

## 2. Long-term Code Health

변경은 단순히 현재 입력에서 한 번 동작하는 것을 넘어 코드베이스의 이해 가능성, 정확성, 유지보수성, 테스트 가능성을 개선하거나 최소한 악화하지 않아야 한다.

완벽한 설계를 기다리며 유의미한 개선을 막지 않는다. 다만 긴급 상황이 아닌데 명확하게 code health를 악화하는 변경을 편의상 수용하지 않는다.

## 3. Technical Evidence over Preference

설계와 리뷰 판단은 다음 근거를 우선한다.

1. 승인된 요구사항과 제약
2. 재현 가능한 동작과 test 결과
3. 프로젝트 canonical architecture와 convention
4. 운영 데이터와 실패 증거
5. 확립된 engineering principle
6. 개인적 선호

동등하게 타당한 선택지라면 기존 코드베이스와 더 일관된 방식을 선택한다.

## 4. Simplicity for the Known Requirement

현재 확인된 문제를 해결하는 가장 단순한 설계를 선호한다.

새 abstraction, dependency, framework, service, queue, cache, scheduler 또는 global state는 현재 요구사항과 evidence로 정당화되어야 한다. “나중에 필요할 수 있음”만으로 복잡도를 추가하지 않는다.

단순함은 짧은 코드가 아니라 책임, control flow, data shape와 failure behavior를 빠르게 이해할 수 있다는 뜻이다.

## 5. Respect Existing Architecture

변경 전 관련 module, layer, dependency direction과 local pattern을 확인한다.

- 책임을 올바른 layer에 둔다.
- cross-layer leakage와 hidden coupling을 만들지 않는다.
- public contract를 명시 없이 바꾸지 않는다.
- 기존 나쁜 패턴을 반복하는 대신 현재 scope에서 안전한 표준 준수와 별도 cleanup을 구분한다.

## 6. Functional Correctness

happy path만이 아니라 해당되는 다음 상황을 검토한다.

- invalid, empty, missing, duplicate input
- partial failure와 external dependency failure
- timeout, retry, cancellation과 cleanup
- concurrency, ordering, idempotency와 lifecycle
- permission, privacy와 trust boundary
- 사용자-visible error와 recovery

요구되지 않은 기존 behavior는 보존한다.

## 7. Performance Follows the Data

코드가 다루는 데이터의 실제 규모에서 시간·공간 복잡도가 요구사항을 만족해야 한다.

- 입력 규모가 커질 때의 성장 곡선을 확인한다. 상수 규모 데이터에 O(n²)는 문제가 아니지만, 사용자·문서·노드 수에 비례해 자라는 경로에서는 문제다.
- 반복문 안의 I/O, 쿼리(N+1), 불필요한 전체 스캔·정렬·직렬화를 피한다.
- 크기가 입력에 비례해 자라는 자료구조는 상한, paging 또는 streaming 경계를 갖는다.
- 외부 호출과 대용량 처리에는 timeout과 실패 경로가 있다.

단, **측정 없는 선제 최적화는 하지 않는다.** 병목은 추측이 아니라 측정으로 확인하고, 아직 측정되지 않은 성능 우려는 최적화 대신 Tech Debt로 기록한다. 최적화는 복잡도를 올리는 변경이므로 그 자체가 evidence로 정당화되어야 한다.

## 8. Readability and Understandability

미래의 개발자와 에이전트가 외부 설명 없이 코드를 이해할 수 있어야 한다.

- 이름은 역할과 의도를 표현한다.
- control flow는 추적 가능해야 한다.
- 함수와 module은 응집된 책임을 가진다.
- comment는 코드가 말하지 못하는 이유, 제약과 trade-off를 설명한다.
- 코드가 이해되지 않으면 긴 review comment보다 코드 자체를 먼저 명확하게 한다.

## 9. Tests and Documentation Are Part of the Change

behavior가 바뀌면 검증과 관련 문서를 같은 변경 범위에서 고려한다.

- bugfix는 가능한 경우 fix 전 실패하고 fix 후 통과하는 regression test를 가진다.
- test는 구현 세부가 아니라 의미 있는 observable behavior를 보호한다.
- API, 설정, build, deployment, 운영 또는 사용자 behavior 변경은 해당 문서를 갱신한다.

상세 기준은 [TESTING-POLICY.md](./TESTING-POLICY.md)와 [DOCUMENTATION-POLICY.md](./DOCUMENTATION-POLICY.md)를 따른다.

## 10. Review the Whole Change

리뷰는 diff의 일부나 실행 결과 하나만 확인하지 않는다. 설계, 기능, 복잡도, 테스트, naming, comments, style, consistency, documentation, 모든 meaningful changed line과 broader context를 확인한다.

필요한 맥락은 점진적으로 확장하되, 이해하지 못한 코드를 추측으로 승인하지 않는다.

## 11. Improve the System from Feedback

반복되는 review finding과 defect는 개인 기억이나 더 긴 prompt에만 남기지 않는다.

- 설명이 필요한 사실 → canonical document
- 기계적으로 판정 가능한 invariant → lint/test/CI
- 반복 작업 → tool 또는 playbook
- 누적된 rationale → provenance가 있는 Wiki

## 12. Quality Questions

변경 전과 리뷰 시 확인한다.

- 이 변경은 실제 요구사항을 해결하는가?
- 더 작은 self-contained change가 가능한가?
- 현재 architecture와 책임 배치에 맞는가?
- 불필요한 복잡도를 추가하는가?
- 실패와 edge case가 명확한가?
- test가 고장 난 코드를 실제로 잡을 수 있는가?
- 미래 reader가 diff의 이유를 이해할 수 있는가?
