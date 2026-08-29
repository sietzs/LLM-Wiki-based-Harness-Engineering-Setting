# Deterministic Verification

## 1. 목적

의미론적 리뷰 전에 기계적으로 판정 가능한 실패를 저비용 순서로 제거한다. 검증은 모델의 자신감이나 설명이 아니라 명령, exit status, assertion, artifact와 관찰 가능한 결과를 근거로 한다.

## 2. Command Authority

프로젝트에서 실행할 canonical command는 `.engineering/project/COMMANDS.md`에 정의한다.

명령이 없거나 실패하면 임의로 성공을 가정하지 않는다.

1. CI config, package/build file과 인접 문서를 조사한다.
2. 확인된 명령은 현재 작업 결과에 provisional로 기록한다.
3. 반복 가능성이 검증된 뒤 COMMANDS.md 수정 대상으로 올린다.
4. 문서 drift는 Doc Gardening finding으로 분류한다.

## 3. Verification Order

다음 순서를 기본으로 하되 프로젝트에 존재하지 않는 stage는 명시적으로 `not applicable`로 기록한다.

```text
0. Preconditions / environment
1. Format check
2. Static lint
3. Typecheck / compile
4. Targeted tests
5. Related broader tests
6. Build / package
7. Contract / migration / security checks
8. Operational or UI verification
```

앞 단계 failure가 뒤 단계 결과를 무의미하게 만들면 즉시 수정 후 처음 영향을 받는 단계부터 다시 실행한다.

## 4. Stage Contract

### 4.1 Preconditions

확인:

- 지원 runtime/tool version
- dependency install 상태와 lockfile
- 필요한 service/fixture/environment
- worktree/branch와 uncommitted user change
- test data와 destructive side effect

환경 부족과 code failure를 구분한다.

### 4.2 Format Check

formatter가 파일을 자동 수정하는 command와 check-only command를 구분한다. 전체 저장소 포맷 변경을 현재 task에 섞지 않는다.

### 4.3 Static Lint

일반 lint뿐 아니라 architecture boundary, forbidden dependency, schema, documentation link와 policy 검사도 포함할 수 있다.

### 4.4 Typecheck / Compile

변경 대상이 속한 최소 compile unit부터 시작하고, risk에 따라 전체 build graph로 확장한다.

### 4.5 Targeted Tests

변경 behavior와 직접 관련된 test를 먼저 실행한다. bugfix는 regression test가 원래 defect를 보호하는지 확인한다.

### 4.6 Broader Tests

영향받는 module/domain suite, integration, contract 또는 lifecycle test로 확장한다. 무조건 전체 test를 실행하는 대신 risk와 dependency를 근거로 범위를 정한다.

### 4.7 Build / Package

실제 배포 artifact, bundle, image 또는 package 생성 경로가 compile/test와 다르면 별도로 검증한다.

### 4.8 Specialized Checks

해당되는 경우:

- API/event/schema compatibility
- database migration forward/backward
- security/static analysis
- license/dependency policy
- performance budget
- generated file drift

### 4.9 Operational / UI Verification

에이전트가 직접 접근 가능한 앱, log, metric, trace, screenshot 또는 DOM을 사용한다. 수동 검증은 정확한 환경·단계·관찰 결과를 기록한다.

## 5. Risk-based Profiles

| Tier | 필수 최소 검증 |
|---|---|
| S0 | 관련 format/lint 또는 문서 check + targeted verification |
| S1 | format/lint/typecheck + targeted tests + 관련 suite + 필요한 build |
| S2 | S1 전체 + contract/migration/security/operational matrix + rollback verification |

짧은 diff라도 security, data 또는 contract를 건드리면 S2 profile을 적용한다.

## 6. Change-to-Verification Mapping

계획 또는 최종 결과에 다음 표를 채울 수 있어야 한다.

| Changed behavior/area | Verification | Result | Evidence |
|---|---|---|---|
| 예: disconnect cleanup | lifecycle regression test | pass | command + test name |
| 예: API response | contract test | pass | command + artifact |
| 예: doc command | clean environment run | not run | 환경 부재와 follow-up |

중요한 change에 대응하는 verification이 없으면 coverage gap으로 취급한다.

## 7. Failure Handling

failure 발생 시:

1. exact command, exit code와 핵심 output을 보존한다.
2. code defect, environment, known flake, unrelated pre-existing failure를 구분한다.
3. [../core/TROUBLESHOOTING.md](../core/TROUBLESHOOTING.md)의 자동 기록 trigger를 평가한다.
4. 해당하면 기존 entry를 검색하고 create/update한 뒤 진단 evidence를 같은 entry에 누적한다.
5. 현재 change와 무관하다는 결론에도 근거를 제시한다.
6. 관련 fix 후 영향을 받은 stage를 재실행하고 entry의 verification/status를 갱신한다.
7. unexplained failure를 무시하고 review로 넘어가지 않는다.
8. **재시도 상한**: 같은 failure signature에 대한 수정 시도가 **3회** 실패하면 더 시도하지 않는다. 루프를 멈추고 `TS-*` entry를 `status: blocked`로 만들거나 갱신한 뒤, 지금까지의 가설·시도·결과를 정리해 escalate한다. "이번에는 될 것 같다"는 4번째 시도의 근거가 되지 않는다 — 새 evidence가 failure의 분류(2번)를 바꿀 때만 카운트를 리셋한다.

## 8. Flaky or Non-deterministic Checks

단순 재실행 성공은 pass evidence가 아니다.

- 실행 횟수와 결과 분포
- seed, timing, shared state와 environment
- change 이전에도 발생했는지
- quarantine/owner/recovery condition

을 기록한다. 중요한 gate를 영구 skip하지 않는다.

## 9. Verification Evidence Record

```yaml
command: <exact command>
working_directory: <repo-relative path>
environment: <relevant runtime/profile>
result: pass|fail|not_run|not_applicable
started_at: <timestamp if useful>
summary: <tests/checks/artifacts>
limitations: <coverage gaps or unavailable dependencies>
```

secret, token, 개인정보와 불필요한 전체 log를 장기 문서에 복사하지 않는다.

## 10. Gate to Semantic Review

Semantic review 진입 조건:

- task/risk에 필요한 deterministic stages가 pass
- not_run/not_applicable 항목과 이유가 공개됨
- unexplained failure 없음
- qualifying failure의 troubleshooting record가 최신 상태
- generated artifact와 working tree가 예상 상태
- test result가 변경 behavior와 연결됨

## 11. Prohibited Claims

- 실행하지 않은 test를 “통과할 것” 또는 “통과함”으로 보고
- 일부 targeted test 성공을 전체 suite 성공으로 확대
- formatter가 실행되었다는 이유로 code correctness 주장
- build 성공을 user behavior 검증으로 대체
- flaky failure를 근거 없이 unrelated로 표시
