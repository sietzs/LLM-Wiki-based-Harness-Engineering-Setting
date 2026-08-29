# Bugfix Playbook

## 1. 적용 조건

승인되거나 기대되는 behavior와 actual behavior 사이의 재현 가능한 차이를 수정할 때 사용한다.

## 2. Required Inputs

- expected vs actual behavior
- reproduction steps 또는 error/test/log evidence
- 관련 code와 최근 change
- runtime/environment 정보
- existing tests와 project commands
- `.engineering/project/TROUBLESHOOTING.md`의 유사 error signature/component 검색 결과
- [../standards/CHANGE-POLICY.md](../standards/CHANGE-POLICY.md)의 scope contract — 최소 fix 범위를 먼저 정한다

## 3. Workflow

### A. Search and Open the Troubleshooting Record

구현 전에 `.engineering/project/TROUBLESHOOTING.md`에서 error signature, component, environment와 증상을 검색한다.

[../core/TROUBLESHOOTING.md](../core/TROUBLESHOOTING.md)의 trigger에 해당하면 별도 요청 없이 다음 중 하나를 수행한다.

- 같은 원인·증상: 기존 entry의 occurrence, evidence와 status 갱신
- 새 문제: `TS-YYYYMMDD-NNN` entry 생성, status `investigating`

처음부터 알려진 사실만 쓰고 root cause는 확인 전까지 `unknown` 또는 `hypothesis`로 둔다.

### B. Reproduce

가능하면 현재 코드에서 bug를 재현한다. 원래 보고와 같은 failure인지 확인한다.

재현하지 못하면:

- 무엇을 시도했는지 기록한다.
- 환경/데이터 차이를 확인한다.
- 가설과 확정 사실을 분리한다.
- 추측 fix를 바로 구현하지 않는다.

### C. Bound the Impact

affected users/data/path, 최초 발생 version, frequency, security/data risk와 workaround를 확인한다. 위험도 상승 trigger가 있으면 tier를 갱신한다.

### D. Form Evidence-based Hypotheses

각 가설에 supporting/contradicting evidence와 검증 방법을 둔다. error message를 제거하는 것과 root cause 해결을 구분한다.

### E. Confirm Root Cause

code path, state transition, log/trace 또는 focused experiment로 가장 가능성 높은 원인을 확인한다.

### F. Add Regression Protection

가능하면 fix 전 실패하는 regression test를 먼저 만든다. 그렇지 못하면 동등한 repeatable verification과 남은 gap을 기록한다.

### G. Implement Minimal Fix

- 확인된 원인만 수정한다.
- unrelated refactor/formatting을 섞지 않는다.
- 기존 contract를 불필요하게 바꾸지 않는다.
- lifecycle bug면 ownership, cleanup과 idempotency를 함께 검토한다.

### H. Verify

- 원래 reproduction이 더 이상 실패하지 않음
- regression test 통과
- 인접 behavior suite 통과
- 새로운 error/operational symptom 없음

### I. Review and Learn

fix가 symptom masking인지, 동일 class bug가 다른 위치에 있는지 review한다. 범위 밖 정리는 별도 Tech Debt로 기록한다.

## 4. Automatic Troubleshooting Record

trigger에 해당하는 entry는 조사와 같은 change에서 계속 갱신한다.

- 위에는 비개발자도 읽을 수 있는 육하원칙 한 줄 요약
- 아래에는 structured metadata, 재현, evidence timeline, 근본 원인, 해결, 검증과 예방 조치
- 해결되지 않으면 `mitigated`, `monitoring`, `blocked` 또는 `investigating`과 다음 단계를 기록
- 실제 regression/operational verification이 있을 때만 `resolved`

task 완료 보고에는 entry ID를 포함한다. trigger에 해당하지 않았다면 이유를 한 줄로 남긴다.

## 5. Incident Knowledge Promotion

재발 가능하고 여러 component 관계를 설명하는 root cause라면 incident Wiki page 후보로 평가한다. 한 번의 stack trace와 build output은 자동 승격하지 않는다.

Troubleshooting register 기록과 Wiki promotion은 별개다. qualifying episode는 register에 자동 기록하지만 Wiki는 durable knowledge gate를 통과할 때만 갱신한다.

## 6. Completion Gate

- expected/actual 차이가 명확하다.
- root cause와 evidence가 연결된다.
- troubleshooting trigger를 평가했고 해당 entry 또는 미기록 이유가 있다.
- fix 범위가 최소다.
- regression protection 또는 대체 검증이 있다.
- 원래 reproduction과 관련 suite 결과가 기록되었다.
- workaround, remaining exposure와 follow-up이 공개되었다.
- 변경이 [../standards/ENGINEERING-PRINCIPLES.md](../standards/ENGINEERING-PRINCIPLES.md)의 단순성·계층 존중·정확성 원칙을 지켰다.
- S1 이상이면 [../review/ENGINEERING-REVIEW.md](../review/ENGINEERING-REVIEW.md)(Google Engineering Practices 기반)를 열어 4.1 Design부터 4.10 Broader Context까지 순서대로 리뷰하고, 결과 행을 검증 표에 남긴다.
- `DEVELOPMENT-LOG.md` 항목에 `risk:`와 실제 연 문서의 `refs:` 기호 줄을 남긴다. S1 이상인데 `refs`에 `E+`가 없으면 lint가 error를 낸다.

## 7. Output Summary

```text
Symptom:
Root cause:
Minimal fix:
Regression evidence:
Troubleshooting: <TS-ID updated | not triggered because ...>
Commands actually run:
Remaining risk:
```
