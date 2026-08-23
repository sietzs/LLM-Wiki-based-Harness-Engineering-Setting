---
document_type: troubleshooting-register
owner: "{{REQUIRED: team or role}}"
default_timezone: "{{REQUIRED: timezone, for example Asia/Seoul or UTC}}"
last_reviewed: "{{REQUIRED: YYYY-MM-DD}}"
---

# Project Troubleshooting Log

## 1. 목적

코딩 중 발견한 재사용 가치가 있는 기술 문제를 한 문서에 누적한다. 에이전트는 [Automatic Troubleshooting Capture](../team/core/TROUBLESHOOTING.md)의 trigger가 발생하면 별도 요청 없이 이 문서를 검색하고 새 항목을 만들거나 기존 항목을 갱신한다.

이 문서는 개인의 잘못을 기록하는 장애 보고서가 아니다. 다음 개발자가 같은 증상을 더 빨리 검색·재현·해결하도록 만드는 프로젝트 운영 기억이다.

## 2. 빠른 검색

새 항목을 만들기 전에 error signature, component, environment와 증상 단어로 검색한다.

```bash
rg -n "<error-signature|component|symptom>" .engineering/project/TROUBLESHOOTING.md
```

동일한 원인·증상의 기록이 있으면 새 ID 대신 기존 항목의 occurrence, evidence, verification과 update history를 갱신한다.

## 3. 자동 작성 규칙

- ID: `TS-YYYYMMDD-NNN`
- 새 항목 위치: 이 문서 맨 아래
- 최초 status: `investigating`
- 모르는 값: 추측하지 않고 `조사 중`, `unknown` 또는 `null`
- 해결 status: verification evidence가 있을 때만 `resolved`
- 민감 정보: token, 개인정보, 고객 원문 데이터와 전체 log를 기록하지 않음
- monorepo: 문서는 하나만 유지하고 `component`, `environment`, `tags`로 구분

## 4. 항목 Template

trigger가 발생하면 다음 block을 복사해 문서 맨 아래에 추가한다. 위에는 블로그 요약처럼 쉬운 육하원칙을, 아래에는 개발자가 재현할 수 있는 상세 evidence를 쓴다.

````markdown
## [TS-YYYYMMDD-NNN] 증상이 드러나는 짧은 제목

### 한눈에 보는 육하원칙

| 질문 | 한 줄 설명 |
|---|---|
| 언제 | 최초 발생·탐지·해결 시점과 발생 조건 |
| 어디서 | 환경, 서비스/모듈과 주요 경로 |
| 누가 | 영향을 받은 사용자/시스템과 탐지 주체 |
| 무엇을 | 기대와 실제가 어떻게 달랐는지 |
| 왜 | 확인된 근본 원인 또는 `조사 중` |
| 어떻게 | 해결·완화 방법과 검증 결과 |

### 기술 Metadata

```yaml
id: TS-YYYYMMDD-NNN
status: investigating|mitigated|monitoring|resolved|blocked
severity: critical|high|medium|low
category: code|config|dependency|environment|data|integration|infrastructure|tooling|performance|security
component:
  - repository-relative/path-or-component
environment: local|ci|staging|production|multiple
error_signature: "검색 가능한 핵심 오류; secret와 volatile 값 제거"
frequency: once|intermittent|recurring|continuous
root_cause_status: unknown|hypothesis|confirmed
first_observed_at: YYYY-MM-DD HH:mm TZ|null
detected_at: YYYY-MM-DD HH:mm TZ
resolved_at: YYYY-MM-DD HH:mm TZ|null
detection_source: human|test|ci|monitoring|agent|external-report
related_change:
  - task|issue|PR|commit|deployment|none
related_development_change:
  - DEV-YYYYMMDD-NNN|none
tags:
  - small-searchable-tag
```

### 1. 증상

- 기대 동작:
- 실제 동작:
- 사용자 또는 시스템에서 보이는 현상:

### 2. 영향

- 영향받은 사용자·데이터·기능:
- 범위와 빈도:
- 보안·데이터·운영 위험:
- 사용 가능한 workaround:

### 3. 재현 방법

전제 조건:

1. 실행 환경과 필요한 상태를 준비한다.
2. 문제를 일으키는 최소 동작을 수행한다.
3. 어떤 관찰 결과가 나오면 재현 성공인지 적는다.

재현 안정성: always|intermittent|not-reproduced

### 4. Evidence와 진단 Timeline

| 시각 | 가설/질문 | 실행·확인 | 핵심 관찰 | 결론 |
|---|---|---|---|---|
| YYYY-MM-DD HH:mm TZ | 확인할 내용 | command, test, log query 또는 code path | sanitized result | supported/rejected/next |

### 5. 근본 원인

- root cause:
- causal chain:
- contributing factors:
- 원인 확정 evidence:

미확정이면 `root_cause_status: hypothesis`를 유지하고 확인되지 않은 부분을 명시한다.

### 6. 해결과 Workaround

- 적용한 최소 수정:
- 임시 workaround:
- 수정하지 않은 범위와 이유:
- rollback/recovery 방법:

### 7. 검증

| working directory | environment | command/방법 | 결과 | 확인한 behavior | 한계 |
|---|---|---|---|---|---|
| `.` | local/ci/etc | exact command | pass/fail/not-run | 확인 내용 | coverage gap |

### 8. 재발 방지와 후속 작업

- [ ] regression test
- [ ] lint/type/schema/runtime guardrail
- [ ] canonical 문서 또는 runbook 갱신
- [ ] monitoring/alert 개선
- [ ] Tech Debt 또는 후속 task

해당하지 않는 항목은 삭제하거나 `N/A`와 이유를 적는다.

### 9. 관련 자료

- code/test:
- issue/plan/PR/commit:
- 관련 development log ID:
- log/trace/artifact pointer:
- 관련 troubleshooting ID:
- 관련 canonical/Wiki 문서:

### 10. Update History

| 시각 | 변경 | evidence/작성 주체 |
|---|---|---|
| YYYY-MM-DD HH:mm TZ | created/status/root cause/resolution update | source or role |
````

## 5. 누적 기록

새 troubleshooting 항목을 이 아래에 시간순으로 추가한다.
