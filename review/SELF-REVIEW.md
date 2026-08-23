# Self Review

## 1. 목적

변경 작성자가 independent review 전에 diff를 비판적으로 검사한다. Self-review는 구현 중의 익숙함 때문에 놓친 scope, correctness와 불필요한 복잡도를 제거하는 첫 번째 의미론적 gate다.

## 2. Entry Conditions

- 구현이 현재 plan 범위에서 완료됨
- 필요한 deterministic verification이 실행됨
- unexplained failure가 없음
- diff가 review 가능한 상태

## 3. Review Inputs

최소 입력:

- 사용자 outcome과 acceptance criteria
- task type, risk tier와 plan
- 전체 diff
- 변경 파일의 surrounding context
- 관련 architecture/constraints/conventions
- 실제 test/verification 결과

필요할 때 호출자, consumer, schema와 운영 맥락으로 확장한다.

## 4. Review Procedure

### A. Inspect the Diff Shape

- 예상한 파일만 바뀌었는가?
- generated/lock/format diff가 설명되는가?
- unrelated cleanup이나 debug artifact가 섞였는가?
- 삭제·rename·permission 변화가 의도적인가?

### B. Re-read the Requirement

구현이 편한 해석으로 outcome을 바꾸지 않았는지 확인한다. acceptance criteria별 evidence를 연결한다.

### C. Review Every Meaningful Line

각 변경에서 확인:

- 이 줄이 필요한 이유
- 잘못된 input/state에서의 behavior
- error와 cleanup path
- contract와 type/data shape 영향
- naming과 readability
- duplicated or dead path

### D. Review Context, Not Only Diff

- caller와 downstream consumer
- 같은 abstraction의 인접 구현
- transaction/lifecycle boundary
- test가 놓친 integration
- architecture dependency direction

### E. Challenge Complexity

- 더 단순한 local solution이 있는가?
- 미래 요구사항을 추측한 code가 있는가?
- 새 abstraction/dependency가 현재 문제를 실제로 줄이는가?
- configuration/flag/fallback이 불필요하게 늘었는가?

### F. Inspect Tests

- 변경 behavior를 직접 보호하는가?
- fix/feature를 제거하면 실패할 수 있는가?
- important edge/failure path가 있는가?
- mock/fixture가 actual contract를 왜곡하지 않는가?
- 실행 결과를 정확히 보고했는가?

### G. Inspect Docs and Operations

API/config/build/deploy/behavior 변화가 관련 문서에 반영되었는지, log/metric/error가 운영자에게 충분한지 확인한다.

## 5. Self-review Checklist

- [ ] 요구 outcome과 diff가 일치한다.
- [ ] in-scope 밖 변경이 없다.
- [ ] architecture와 책임 배치가 맞다.
- [ ] correctness와 edge/failure path를 검토했다.
- [ ] 불필요한 complexity가 없다.
- [ ] tests가 meaningful behavior를 보호한다.
- [ ] names/comments/style이 프로젝트와 일관된다.
- [ ] 모든 meaningful line을 확인했다.
- [ ] docs/operational impact를 확인했다.
- [ ] 실제 verification 결과와 미실행 항목을 정확히 기록했다.

## 6. Finding Handling

Self-review finding은 수정 후 diff와 관련 검증을 다시 확인한다. “독립 reviewer가 찾을 것”이라는 이유로 알려진 문제를 남기지 않는다.

## 7. Output

```text
Scope reviewed:
Issues found and fixed:
Verification rerun:
Known remaining risks:
Ready for independent review: yes|no
```
