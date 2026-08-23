# Feedback Loop

## 1. 목적

Self-review와 independent review의 finding을 수정·재검증·재리뷰로 연결하고, 반복되는 실패를 Harness 개선으로 환류한다.

## 2. Loop

```text
Self Review
  → Independent Engineering Review
  → Classify Findings
  → Resolve Blockers / Answer Questions
  → Re-run Affected Verification
  → Review New Diff
  → Repeat until Exit Conditions
```

review 횟수만으로 종료하지 않는다.

## 3. Finding Intake

각 finding에 다음을 확인한다.

- classification
- exact location/scope
- evidence와 affected contract
- requested outcome 또는 question
- 현재 task blocker인지 follow-up인지

중복 finding은 하나로 연결하되 서로 다른 root cause를 무리하게 합치지 않는다.

## 4. Response Types

### Accept and Fix

근거가 타당하면 최소 수정하고 영향을 받은 검증을 재실행한다.

### Clarify with Evidence

현재 구현이 맞다면 code/test/doc/authority 근거로 설명한다. 설명이 길어야 이해되는 code라면 code 자체 개선도 검토한다.

### Reclassify

현재 scope를 막지 않는 유효한 문제는 follow-up/Tech Debt로 분리한다. 단순히 어렵다는 이유로 blocker를 낮추지 않는다.

### Escalate Decision

서로 다른 제품 behavior, security trade-off 또는 authority 충돌이면 선택지와 영향이 포함된 단일 결정을 요청한다.

## 5. Reverification Matrix

수정 유형별 최소 재검증:

| 수정 | 다시 실행 |
|---|---|
| logic/behavior | targeted regression + related suite |
| type/signature/contract | typecheck + callers + contract tests |
| migration/schema | forward/backward + mixed-version/rollback checks |
| test only | changed test + related suite + sensitivity review |
| docs/commands | links + example/command verification |
| formatting/naming | formatter/lint + relevant compile |

초기 pass 결과를 수정 후 그대로 재사용하지 않는다.

## 6. Review the New Diff

feedback fix가 다음 문제를 만들지 확인한다.

- scope creep
- special case와 complexity 증가
- 이전 test만 맞추는 hardcoding
- 새로운 failure/cleanup path
- comment와 code 불일치
- unrelated formatter/generated changes

## 7. Convergence and Exit

종료 조건:

- 모든 blocker가 resolved 또는 명시적으로 승인됨
- question에 필요한 evidence/decision이 있음
- 수정 후 required deterministic verification 통과
- 새 diff self-review 완료
- non-blocking/follow-up이 적절한 목적지에 기록됨
- known risk가 최종 보고에 포함됨

reviewer 간 의견 수렴만으로 correctness를 증명하지 않는다.

**반복 상한**: 같은 finding이 수정 → 재검증 → 재리뷰를 **3회** 돌고도 해소되지 않으면 루프를 계속하지 않는다. blocker면 escalate하고, 아니면 근거와 함께 follow-up으로 전환해 기록한다. 상한 도달 자체가 반복되면 [8. Repeated Failure Promotion](#8-repeated-failure-promotion)에 따라 누락된 문서·test·tool을 조사한다.

## 8. Repeated Failure Promotion

같은 class의 finding이 반복되면 다음 순서로 가장 적절한 feedback 장치를 선택한다.

1. local code/API를 더 명확하게 만들기
2. regression/structural test
3. lint/CI invariant
4. canonical project documentation
5. task playbook 보정
6. durable rationale의 Wiki 승격
7. tool/automation

모든 반복 실패를 `AGENTS.md` 한 줄 추가로 해결하지 않는다.

## 9. Feedback Record

S2 또는 반복 finding은 다음을 기록한다.

```yaml
finding: <short identifier>
classification: blocker|non_blocking|question|follow_up
root_cause: <confirmed or candidate>
resolution: <code/test/doc/tool change>
verification: <commands/evidence>
system_improvement: <none or promoted control>
```

## 10. Anti-patterns

- reviewer가 만족할 때까지 무의미하게 같은 prompt 반복
- feedback을 test expectation hardcoding으로만 통과
- 수정 후 검증 생략
- valid blocker를 “scope 밖”으로 밀어내기
- 동일 comment를 여러 문서와 adapter에 복사
- 미해결 question을 approval로 오해
