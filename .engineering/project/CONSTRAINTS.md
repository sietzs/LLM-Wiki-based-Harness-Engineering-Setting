---
document_type: project-canonical
owner: "harness-maintainer (개인)"
last_verified: "2026-08-29"
verification_source:
  - "core/AUTHORITY.md · 저장소 운영 방침"
---

# Project Constraints

## 1. 목적

구현 선택을 제한하는 프로젝트 고유의 보안, 데이터, 호환성, 성능, 운영과 변경 금지 조건을 기록한다. 선호가 아니라 위반 시 실제 위험이 있는 제약만 canonical로 둔다.

## 2. Constraint Format

각 제약은 다음을 포함한다.

```yaml
id: CONSTRAINT-001
level: MUST|SHOULD
scope: <modules/environments/data>
rule: <clear requirement>
reason: <risk or obligation>
evidence: <policy/SLO/contract/test>
enforcement: <lint/test/runtime/manual review>
owner: <role/team>
exception_process: <link or none>
```

## 3. Security and Privacy

| ID | level | rule/scope | reason/evidence | enforcement |
|---|---|---|---|---|
| SEC-01 | MUST | 저장소에 비밀·토큰·개인정보를 두지 않는다 (순수 공개 문서) | 운영 방침 | 리뷰 |

예시를 그대로 규칙으로 채택하지 않는다. 프로젝트 정책으로 확인된 내용만 기록한다.

## 4. Data Integrity and Retention

| ID | level | rule/scope | recovery/retention | enforcement |
|---|---|---|---|---|
| DATA-01 | MUST | 설치 스크립트는 대상 프로젝트 기존 파일을 덮기 전 백업한다 | `.harness-backup-*` | install 코드 |

## 5. Compatibility

| ID | contract | supported range | change/migration rule | enforcement |
|---|---|---|---|---|
| COMP-01 | 문서 스키마 | 설치본은 `scripts/update` 로만 갱신 | 버전은 VERSION.md 단일 출처 | lint-harness |

## 6. Performance and Capacity

| ID | journey/resource | objective/budget | measurement | escalation |
|---|---|---|---|---|

검증되지 않은 숫자를 hard requirement로 만들지 않는다.

## 7. Reliability and Operations


## 8. Environment and Deployment

| 환경 | 허용 작업 | 금지 작업 | approval/runbook |
|---|---|---|---|

## 9. Protected Areas

| path/system | restriction | reason | allowed workflow |
|---|---|---|---|

## 10. Exceptions

Exception record는 rule, scope, evidence, owner, approver, expiry와 replacement control을 포함한다. 만료 없는 예외도 review cadence를 가진다.

| constraint ID | scope | reason | approved by | expiry | replacement control |
|---|---|---|---|---|---|

## 11. Change Protocol

MUST constraint 변경은 기본적으로 S2다. 단순 문구 수정이 아니라 위험 수용 범위를 바꾸므로 evidence, owner 승인, migration과 enforcement 갱신이 필요하다.
