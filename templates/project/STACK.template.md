---
document_type: project-canonical
owner: "{{REQUIRED: team or role}}"
last_verified: "{{REQUIRED: YYYY-MM-DD or UNVERIFIED}}"
verification_source:
  - "{{REQUIRED: manifest, lockfile, runtime output, or policy}}"
---

# Project Stack

## 1. 목적

이 프로젝트에서 실제로 지원·운영하는 기술 스택과 버전 경계를 기록한다. 기술 소개 목록이 아니라 setup, compatibility와 변경 판단에 사용하는 canonical 문서다.

> 설치 시 이 안내 문단과 `{{...}}` placeholder를 프로젝트 사실로 교체한다. 검증하지 않은 항목은 추측해 채우지 말고 `UNVERIFIED`로 남긴다.

## 2. Runtime and Language

| 영역 | 기술 | 지원 버전 | 버전 근거 | 비고 |
|---|---|---|---|---|
| Primary language | {{REQUIRED}} | {{REQUIRED}} | {{manifest/runtime command}} | |
| Runtime | {{REQUIRED}} | {{REQUIRED}} | {{tool version/config}} | |
| Package/build tool | {{REQUIRED}} | {{REQUIRED}} | {{lock/config}} | |

지원 버전은 개발자 개인 환경이 아니라 CI와 배포 환경을 포함해 실제 검증된 범위를 기록한다.

## 3. Application Frameworks

| 책임 | framework/library | version source | 사용 범위 | owner |
|---|---|---|---|---|
| Web/API | {{if applicable}} | {{source}} | {{modules}} | {{owner}} |
| UI | {{if applicable}} | {{source}} | {{modules}} | {{owner}} |
| Persistence | {{if applicable}} | {{source}} | {{modules}} | {{owner}} |
| Messaging/background | {{if applicable}} | {{source}} | {{modules}} | {{owner}} |
| Test | {{REQUIRED}} | {{source}} | {{levels}} | {{owner}} |

전체 dependency를 복사하지 않는다. architecture와 작업 판단에 영향을 주는 핵심 기술만 둔다.

## 4. Data and Infrastructure

| 시스템 | 역할 | 지원/운영 version | 접근 경계 | local substitute |
|---|---|---|---|---|
| Database | {{if applicable}} | {{version}} | {{module/service}} | {{container/fixture}} |
| Cache | {{if applicable}} | {{version}} | {{module/service}} | {{substitute}} |
| Queue/Event | {{if applicable}} | {{version}} | {{module/service}} | {{substitute}} |
| Object storage | {{if applicable}} | {{version/API}} | {{module/service}} | {{substitute}} |

## 5. External Services

| 서비스 | 목적 | contract/version | failure mode | test strategy |
|---|---|---|---|---|
| {{service}} | {{purpose}} | {{API/SDK}} | {{timeout/retry/degradation}} | {{fake/sandbox/contract}} |

secret, token과 실제 credential을 기록하지 않는다. 설정 이름과 안전한 획득 경로만 관련 문서에 링크한다.

## 6. Supported Environments

| 환경 | 목적 | runtime/platform | 배포/실행 근거 | 제약 |
|---|---|---|---|---|
| Local | development | {{REQUIRED}} | [COMMANDS.md](./COMMANDS.md) | |
| CI | verification | {{REQUIRED}} | {{CI config}} | |
| Staging | {{if applicable}} | {{platform}} | {{deployment config}} | |
| Production | {{if applicable}} | {{platform}} | {{deployment config}} | |

## 7. Version Change Policy

runtime, framework 또는 infrastructure version 변경 시 확인한다.

- compatibility와 deprecation
- lock/generated file 변화
- local/CI/production parity
- migration과 rollback
- security/license 영향
- [COMMANDS.md](./COMMANDS.md)와 [CONSTRAINTS.md](./CONSTRAINTS.md) 갱신

고위험 upgrade는 S2로 분류하고 versioned ExecPlan을 사용한다.

## 8. Known Gaps

검증되지 않았거나 지원 종료 예정인 항목만 근거와 owner를 포함해 기록한다.

| 항목 | 상태 | evidence | owner | review date |
|---|---|---|---|---|
| {{gap or none}} | unverified/deprecated | {{source}} | {{owner}} | {{date}} |
