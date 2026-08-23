# Feature Playbook

## 1. 적용 조건

이전에 제공되지 않던 observable capability 또는 behavior를 추가할 때 사용한다. 기존 defect 복원은 [BUGFIX.md](./BUGFIX.md)를 사용한다.

## 2. Required Inputs

- 사용자/제품 outcome과 acceptance criteria
- in-scope / out-of-scope
- 관련 code, tests와 local pattern
- `.engineering/project/COMMANDS.md`
- 필요한 경우 ARCHITECTURE, CONSTRAINTS와 승인 requirement
- [../core/RISK-TIERS.md](../core/RISK-TIERS.md)에 따른 tier
- [../standards/CHANGE-POLICY.md](../standards/CHANGE-POLICY.md)의 scope contract — 구현 전 in/out of scope와 보존 behavior를 정한다

## 3. Workflow

### A. Clarify Outcome

요청된 결과와 제안된 구현을 분리한다. 입력, 출력, 사용자-visible behavior, error와 보존할 기존 behavior를 정의한다.

### B. Inspect Existing System

- 유사 기능과 책임 owner를 찾는다.
- data validation, error handling, logging, test pattern을 확인한다.
- 새 abstraction 없이 기존 경계 안에서 해결 가능한지 판단한다.

### C. Design the Smallest Slice

- 한 번에 review 가능한 vertical slice를 선호한다.
- API/data/state 변화와 failure path를 명시한다.
- speculative option과 unrelated cleanup을 제외한다.
- S2이면 ExecPlan과 architecture review를 먼저 수행한다.

### D. Define Tests Before Completion

최소한 대표 success, 핵심 edge/failure와 compatibility 영향을 정한다. Test level은 [../standards/TESTING-POLICY.md](../standards/TESTING-POLICY.md)에 따른다.

### E. Implement

기존 architecture와 convention을 따르고 requirement에 필요한 코드만 변경한다. behavior에 필요한 docs와 tests를 같은 change에 둔다.

### F. Verify and Review

- deterministic verification
- acceptance criteria 대조
- engineering review
- feedback 수정 후 재검증

### G. Promote Knowledge Selectively

새로운 project rule, durable decision 또는 reusable constraint만 [../core/KNOWLEDGE-PROMOTION.md](../core/KNOWLEDGE-PROMOTION.md)에 따라 분류한다.

## 4. Feature Design Questions

- 이 behavior의 명확한 owner는 어느 module/layer인가?
- 기존 contract와 backward compatibility는 유지되는가?
- empty, invalid, unauthorized와 dependency failure는 어떻게 보이는가?
- 새 state의 lifecycle과 cleanup은 누가 책임지는가?
- 운영자가 성공/실패를 관찰할 수 있는가?
- 더 작은 사용자 가치 slice가 가능한가?

## 5. Completion Gate

- acceptance behavior가 code와 test로 증명된다.
- 관련 없는 변경이 없다.
- 주요 edge/failure path가 처리되었다.
- public/config/operational 변화가 문서화되었다.
- deterministic checks와 semantic review가 완료되었다.
- 미지원 또는 후속 범위가 명확하다.
- 변경이 [../standards/ENGINEERING-PRINCIPLES.md](../standards/ENGINEERING-PRINCIPLES.md)의 단순성·계층 존중·정확성 원칙을 지켰다.
- S1 이상이면 [../review/ENGINEERING-REVIEW.md](../review/ENGINEERING-REVIEW.md)(Google Engineering Practices 기반)를 열어 4.1 Design부터 4.10 Broader Context까지 순서대로 리뷰하고, 결과 행을 검증 표에 남긴다.
- `DEVELOPMENT-LOG.md` 항목에 `risk:`와 실제 연 문서의 `refs:` 기호 줄을 남긴다. S1 이상인데 `refs`에 `E+`가 없으면 lint가 error를 낸다.

## 6. Output Summary

```text
Outcome delivered:
Behavior added:
Files/modules affected:
Verification actually run:
Documentation updated:
Risks/follow-ups:
```
