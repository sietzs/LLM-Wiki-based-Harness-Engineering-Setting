# Documentation Policy

## 1. 목적

문서를 저장소의 실행 가능한 기록 시스템으로 유지한다. 문서는 현재 behavior, 의도, 운영 방법과 검증 가능한 출처를 정확히 연결해야 한다.

## 2. Documentation Classes

| 문서 | 역할 | 예시 |
|---|---|---|
| Team Standard | 팀 공통 normative rule | `standards/`, `core/` |
| Project Canonical | 현재 프로젝트가 따라야 할 사실·규칙 | STACK, ARCHITECTURE, COMMANDS |
| Plan/Decision | 작업 진행과 결정 기록 | active/completed ExecPlan |
| Operational Record | 발생한 문제의 증거·진단·해결 이력 | TROUBLESHOOTING, incident timeline |
| Development History | 완료된 변경의 목적·version·검증 이력 | DEVELOPMENT-LOG |
| Raw Source | 승인된 변경 불가 원본 snapshot | requirement, incident report |
| Wiki | provenance 기반 누적 synthesis | component, decision, incident page |
| User/Operator Docs | 사용·설정·배포·복구 안내 | README, runbook, API docs |

문서 종류를 섞지 않는다. Wiki를 canonical command source로 사용하거나 plan을 영구 architecture 문서처럼 사용하지 않는다.

Operational Record는 관찰된 사건과 검증을 보존하지만 새 normative rule을 만들지 않는다. 반복 방지 규칙이나 공식 command 변경은 review 후 해당 Project Canonical 문서로 승격한다.

Development History는 Git history를 대체하지 않는다. diff를 복제하는 대신 변경 이유, behavior 영향, project version과 verification evidence를 보존한다.

## 3. When Documentation Must Change

다음이 바뀌면 관련 문서를 같은 change에서 검토한다.

- public API, CLI 또는 user workflow
- configuration key/default와 environment requirement
- build, test, deploy, migration, rollback command
- architecture boundary와 dependency direction
- security/permission/operational constraint
- failure behavior와 recovery procedure
- 지원 version 또는 external integration

코드 comment만으로 사용자 또는 운영 문서 변경을 대신하지 않는다.

## 4. Accuracy and Authority

문서 작성 전 해당 정보의 primary authority를 [../core/AUTHORITY.md](../core/AUTHORITY.md)에서 확인한다.

- 명령은 실제 실행 또는 CI 근거 없이 canonical로 승격하지 않는다.
- behavior 설명은 code/test와 대조한다.
- 외부 claim은 source URL/version/date를 기록한다.
- uncertain claim은 확정 사실처럼 쓰지 않는다.
- stale 문서를 발견하면 조용히 우회하지 않고 수정 또는 finding을 만든다.

## 5. Writing Style

- 독자가 해야 할 행동과 완료 조건을 먼저 쓴다.
- 큰 설명보다 작은 안정적 entry point와 링크를 사용한다.
- 하나의 규칙을 여러 문서에 복사하지 않는다.
- title과 heading은 예측 가능하게 유지한다.
- 상대 링크를 사용해 프로젝트 snapshot에서도 동작하게 한다.
- example은 normative rule과 구분한다.
- “항상”, “안전”, “완료” 같은 절대 표현에는 검증 조건을 둔다.

## 6. Freshness Metadata

Project Canonical template은 다음 metadata를 사용한다.

```yaml
owner: <role or team>
last_verified: YYYY-MM-DD
verification_source:
  - <code, command, CI, policy or source>
```

날짜가 최신이라는 이유만으로 정확성을 보장하지 않는다. `verification_source`가 함께 있어야 한다.

Troubleshooting 같은 Operational Record는 document owner/default timezone/last reviewed와 항목별 occurred/detected/resolved timestamp, status, evidence를 사용한다. 해결 날짜만 있고 verification evidence가 없는 항목은 resolved로 취급하지 않는다.

## 7. Links and Navigation

- root adapter와 index에서 canonical 문서로 도달 가능해야 한다.
- orphan 문서를 만들지 않는다.
- 이동/rename 시 inbound link를 함께 수정한다.
- 전체 내용을 재복사하지 않고 의미 있는 link label을 사용한다.
- Wiki `index.md`와 chronological `log.md`의 역할을 혼동하지 않는다.

## 8. Review Gate

- 실제 behavior와 명령에 일치한다.
- 대상 독자와 문서 종류가 명확하다.
- authority와 provenance가 적절하다.
- 기존 canonical 내용과 중복·충돌하지 않는다.
- 링크와 example이 검증되었다.
- 변경 날짜, owner와 verification source가 필요한 경우 갱신되었다.
- 민감 정보, 임시 token 또는 개인 경로가 들어가지 않았다.

## 9. Maintenance

문서 최신성 문제는 `maintenance/DOC-GARDENING.md`에서 관리한다. 문서 drift를 발견했다고 무관한 production code refactor를 함께 수행하지 않는다.
