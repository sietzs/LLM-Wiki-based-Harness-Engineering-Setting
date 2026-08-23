---
document_type: project-canonical
owner: "{{REQUIRED: team or role}}"
last_verified: "{{REQUIRED: YYYY-MM-DD or UNVERIFIED}}"
verification_source:
  - "{{REQUIRED: successful local/CI execution and config path}}"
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
| Runtime | {{REQUIRED}} | `{{command}}` | [STACK.md](./STACK.md) |
| Package/build tool | {{REQUIRED}} | `{{command}}` | {{config}} |
| Local service | {{if applicable}} | `{{command}}` | {{compose/fixture}} |
| Environment profile | {{safe profile}} | `{{command}}` | {{config}} |

## 4. Canonical Command Matrix

`{{...}}` placeholder가 남은 행은 설치 프로젝트에서 사용하면 안 된다.

| ID | 목적 | working directory | command | side effect | verified evidence |
|---|---|---|---|---|---|
| setup | dependency/setup | `.` | `{{REQUIRED}}` | {{files/network}} | {{date + CI/local}} |
| format-check | formatting check only | `.` | `{{REQUIRED}}` | none | {{evidence}} |
| format-fix | apply formatter | `.` | modifies files | broad file changes possible | {{evidence}} |
| lint | static lint | `.` | `{{REQUIRED}}` | none | {{evidence}} |
| typecheck | type/compile check | `.` | `{{REQUIRED}}` | build cache | {{evidence}} |
| test-unit | unit tests | `.` | `{{REQUIRED}}` | temp/cache | {{evidence}} |
| test-integration | integration tests | `.` | `{{REQUIRED or N/A}}` | local services/data | {{evidence}} |
| test-contract | contract/schema tests | `.` | `{{REQUIRED or N/A}}` | artifacts | {{evidence}} |
| test-e2e | end-to-end tests | `.` | `{{REQUIRED or N/A}}` | services/browser/data | {{evidence}} |
| build | production artifact | `.` | `{{REQUIRED}}` | build artifacts | {{evidence}} |
| run-local | local application | `.` | `{{REQUIRED}}` | ports/services | {{evidence}} |

## 5. Targeted Test Patterns

| 범위 | command pattern | example | 주의사항 |
|---|---|---|---|
| single file/class | `{{pattern}}` | `{{verified example}}` | {{framework caveat}} |
| single test | `{{pattern}}` | `{{verified example}}` | {{framework caveat}} |
| module/domain | `{{pattern}}` | `{{verified example}}` | {{dependencies}} |

example은 실제 존재하는 stable test 또는 명백한 placeholder로 구분한다.

## 6. Generated Artifacts

| artifact | source | generation command | drift check | direct edit |
|---|---|---|---|---|
| {{schema/client/docs}} | `{{path}}` | `{{command ID/exact command}}` | `{{check}}` | prohibited/allowed |

## 7. Database and Migration

| 목적 | command | environment restriction | destructive | rollback/backup |
|---|---|---|---|---|
| status/validate | `{{command}}` | {{safe env}} | no | N/A |
| apply local | `{{command}}` | local only | maybe | {{procedure}} |
| rollback/test | `{{command}}` | disposable data | yes | {{backup/fixture}} |

production migration/deploy command는 별도 승인과 runbook 없이 에이전트가 실행할 기본 command로 두지 않는다.

## 8. Verification Profiles

### S0

```text
{{format/lint/doc check + targeted verification}}
```

### S1

```text
{{format + lint + typecheck + targeted/related test + build as applicable}}
```

### S2

```text
{{S1 + contract/migration/security/operational checks}}
```

각 줄을 실제 command ID로 교체한다.

## 9. Known Command Limitations

| command ID | limitation/flake | evidence | workaround | owner/review date |
|---|---|---|---|---|
| {{none or item}} | {{issue}} | {{run/issue}} | {{approved workaround}} | {{owner/date}} |
