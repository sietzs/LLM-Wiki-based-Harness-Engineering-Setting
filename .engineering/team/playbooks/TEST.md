# Test Playbook

## 1. 적용 조건

production behavior 변경 없이 test coverage, regression protection, test reliability 또는 fixture를 개선할 때 primary playbook으로 사용한다. Feature/bugfix와 함께 추가되는 test는 해당 primary playbook과 [../standards/TESTING-POLICY.md](../standards/TESTING-POLICY.md)를 따른다.

## 2. Required Inputs

- 보호할 observable behavior
- 관련 production code와 contract
- 기존 tests와 coverage gap
- project test commands와 framework convention
- 과거 regression/incident evidence

## 3. Workflow

### A. Define the Protection Goal

“coverage 증가”가 아니라 어떤 잘못된 behavior를 잡을지 한 문장으로 쓴다.

### B. Inspect Existing Coverage

중복 test, 더 적절한 test level, shared fixture와 known flaky behavior를 확인한다.

### C. Select Test Level and Cases

unit/integration/contract/lifecycle/e2e 중 risk를 직접 검증하는 최소 level을 선택한다. representative success와 중요한 edge/failure를 고른다.

### D. Prove Test Sensitivity

가능하면 다음 중 하나로 test가 실제 defect를 잡는지 확인한다.

- bugfix 제거 시 실패
- 잘못된 fixture/output에서 실패
- pre-fix revision에서 failure
- assertion이 핵심 contract를 직접 확인함을 review

### E. Keep Tests Deterministic

clock, random, network, shared state와 ordering을 통제한다. arbitrary sleep과 blind retry로 flake를 숨기지 않는다.

### F. Run Targeted and Related Suites

새 test만 실행하고 끝내지 않는다. 관련 suite에서 fixture/global state 영향도 확인한다.

## 4. Test-only Change Boundaries

- production behavior를 바꿔 test를 통과시키지 않는다.
- test 때문에 public API를 불필요하게 노출하지 않는다.
- large test infrastructure 도입은 현재 gap으로 정당화한다.
- 기존 잘못된 expectation 수정 시 canonical behavior evidence를 제시한다.

## 5. Completion Gate

- 보호할 behavior가 명확하다.
- test가 핵심 defect/contract에 민감하다.
- 구현 세부에 과도하게 결합되지 않았다.
- deterministic하며 기존 style을 따른다.
- targeted와 관련 suite 결과가 기록되었다.
- 남은 coverage gap이 공개되었다.
- S1 이상이면 [../review/ENGINEERING-REVIEW.md](../review/ENGINEERING-REVIEW.md)(Google Engineering Practices 기반)를 열어 4.1 Design부터 4.10 Broader Context까지 순서대로 리뷰하고, 결과 행을 검증 표에 남긴다.
- `DEVELOPMENT-LOG.md` 항목에 `risk:`와 실제 연 문서의 `refs:` 기호 줄을 남긴다. S1 이상인데 `refs`에 `E+`가 없으면 lint가 error를 낸다.

## 6. Output Summary

```text
Behavior protected:
Test level and rationale:
Cases added/changed:
Commands actually run:
Sensitivity evidence:
Remaining gaps:
```
