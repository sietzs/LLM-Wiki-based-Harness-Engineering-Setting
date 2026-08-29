---
document_type: project-canonical
owner: "harness-maintainer (개인)"
last_verified: "2026-08-29"
verification_source:
  - "로컬 실행 확인 (python scripts/lint-harness --project .)"
---

# Project Commands

## 1. 목적

에이전트와 개발자가 setup, 검증, build, 실행과 운영 확인에 사용하는 canonical command를 정의한다. 실제로 검증되지 않은 명령은 canonical로 표시하지 않는다.

## 2. Safety Rules

- command는 repository-relative working directory를 사용한다.
- secret 값 자체를 문서에 기록하지 않는다.
- 데이터 삭제, migration, publish/deploy command는 `destructive/external side effect`를 명시한다.
- broad fix/format command는 현재 task 밖 파일을 바꿀 수 있음을 경고한다.
- 실행하지 않은 command는 `UNVERIFIED` 상태로 둔다.

## 3. Environment Prerequisites

| 항목 | 요구 version/state | 확인 command | source |
|---|---|---|---|
| Runtime | python 3.10+ · bash | `python --version` | [STACK.md](./STACK.md) |
| Package/build tool | 없음 (클론 즉시 사용) | - | - |

## 4. Canonical Command Matrix


| ID | 목적 | working directory | command | side effect | verified evidence |
|---|---|---|---|---|---|
| setup | 없음 — git clone 만 | `.` | `git clone <repo>` | 없음 | 2026-08-29 local |
| lint | 하네스 구조 검증 | `.` | `python scripts/lint-harness --project .` | none | 2026-08-29 local 실행 성공 |
| test-unit | 해당 없음 (구조 검증이 유일한 자동 검사) | `.` | N/A | - | - |

## 5. Targeted Test Patterns

| 범위 | command pattern | example | 주의사항 |
|---|---|---|---|

example은 실제 존재하는 stable test 또는 명백한 placeholder로 구분한다.

## 6. Generated Artifacts

| artifact | source | generation command | drift check | direct edit |
|---|---|---|---|---|

## 7. Database and Migration

| 목적 | command | environment restriction | destructive | rollback/backup |
|---|---|---|---|---|

production migration/deploy command는 별도 승인과 runbook 없이 에이전트가 실행할 기본 command로 두지 않는다.

## 8. Verification Profiles

### S0

```text
`python scripts/lint-harness --project .` — 문서 변경 후 필수.
```

### S1

```text
lint-harness + 설치 스모크(임시 디렉터리에 `scripts/install --project <tmp>` 후 lint).
```

### S2

```text
S1 절차 + 설치된 실프로젝트 1곳에서 `scripts/update` 리허설.
```

각 줄을 실제 command ID로 교체한다.

## 9. Known Command Limitations

| command ID | limitation/flake | evidence | workaround | owner/review date |
|---|---|---|---|---|
