# Refactor Playbook

## 1. 적용 조건

외부에서 관찰 가능한 behavior를 바꾸지 않고 code health를 개선할 때 사용한다.

## 2. Preconditions

- 개선할 구체적 문제를 설명할 수 있다.
- 보존할 behavior와 contract가 식별되었다.
- 현재 test가 behavior를 충분히 보호하거나 먼저 보강할 수 있다.
- feature/bugfix를 같은 change에 섞지 않는다. 변경 단위 규칙은 [../standards/CHANGE-POLICY.md](../standards/CHANGE-POLICY.md)를 따른다.

## 3. Workflow

### A. State the Code-health Problem

예: 중복 responsibility, 읽기 어려운 control flow, 잘못된 layer 배치, test 불가능한 결합. “더 깔끔하게”만으로는 부족하다.

### B. Establish Behavior Baseline

public API, data shape, error type, side effect, ordering, transaction/lifecycle과 performance-sensitive behavior를 기록하고 test로 보호한다.

### C. Choose the Smallest Refactoring Unit

mechanical rename/move와 semantic structure change를 가능하면 분리한다. broad formatter나 unrelated cleanup을 제외한다.

### D. Refactor in Reviewable Steps

- clearer names와 control flow
- cohesive smaller responsibilities
- dependency direction 유지
- 실제 복잡도를 줄이는 abstraction만 허용

### E. Verify Preservation

기존 tests, 추가 characterization test와 관련 integration check를 실행한다. output/order/performance가 contract이면 명시적으로 비교한다.

### F. Review Diff

behavior change가 숨어들지 않았는지 모든 meaningful line을 확인한다. 새 abstraction의 호출자와 failure semantics가 더 단순해졌는지 평가한다.

## 4. Stop Conditions

다음을 발견하면 현재 refactor에 섞지 않고 재분류한다.

- 실제 bug 또는 요구 behavior 변경 필요
- public contract/migration 필요
- architecture boundary 변경
- 보호 test 부재로 behavior 보존을 증명할 수 없음

## 5. Completion Gate

- 외부 behavior가 보존되었다.
- 구체적 code-health 지표가 개선되었다.
- diff가 작고 review 가능하다.
- 새 abstraction이 현재 복잡도를 실제로 줄인다.
- test와 verification이 behavior 보존을 뒷받침한다.
- 후속 refactor 후보가 현재 change에 섞이지 않았다.
- 변경이 [../standards/ENGINEERING-PRINCIPLES.md](../standards/ENGINEERING-PRINCIPLES.md)의 단순성·계층 존중·정확성 원칙을 지켰다.
- S1 이상이면 [../review/ENGINEERING-REVIEW.md](../review/ENGINEERING-REVIEW.md)(Google Engineering Practices 기반)를 열어 4.1 Design부터 4.10 Broader Context까지 순서대로 리뷰하고, 결과 행을 검증 표에 남긴다.
- `DEVELOPMENT-LOG.md` 항목에 `risk:`와 실제 연 문서의 `refs:` 기호 줄을 남긴다. S1 이상인데 `refs`에 `E+`가 없으면 lint가 error를 낸다.

## 6. Output Summary

```text
Problem improved:
Behavior preserved:
Structural changes:
Verification actually run:
Separated follow-ups:
```
