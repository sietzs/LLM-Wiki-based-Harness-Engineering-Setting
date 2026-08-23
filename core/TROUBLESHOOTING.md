# Automatic Troubleshooting Capture

## 1. 목적

코딩 중 발견한 비단순 기술 문제를 별도 요청 없이 프로젝트의 단일 `TROUBLESHOOTING.md`에 기록하고, 다음 작업에서 증상·오류 시그니처·컴포넌트로 다시 찾을 수 있게 한다.

이 정책은 단순 작업 일지를 만들기 위한 것이 아니다. 재현과 진단에 비용이 들었거나 다시 발생할 가능성이 있는 문제의 증거, 근본 원인, 해결과 검증을 보존한다.

## 2. “자동”의 의미와 경계

이 Harness에서 자동 기록은 다음을 의미한다.

- 에이전트가 작업 중 trigger를 확인하면 사용자에게 별도 허가를 묻지 않고 기록을 생성하거나 기존 항목을 갱신한다.
- BUGFIX뿐 아니라 FEATURE, REFACTOR, TEST, ARCHITECTURE 작업 중 발생한 qualifying failure에도 적용한다.
- 해결되지 않은 문제도 task가 끝나거나 escalation될 때 `investigating` 또는 `blocked` 상태로 남긴다.

이 문서 규칙만으로 실행 중인 애플리케이션을 백그라운드 감시하지는 않는다. 에이전트 세션 밖의 production incident 자동 수집은 별도 observability, hook 또는 incident integration이 필요하다.

## 3. 자동 기록 Trigger

다음 중 하나라도 해당하면 `TROUBLESHOOTING.md`에 MUST 기록한다.

1. 사용자-visible 장애, production 문제, 보안·개인정보·데이터 무결성 위험이 있다.
2. 같은 오류 또는 실질적으로 같은 증상이 반복되거나 기존 troubleshooting 항목과 일치한다.
3. 최초 실패 확인 뒤 원인을 찾기 위해 두 단계 이상의 의도적인 진단이 필요하다.
4. 환경, 설정, dependency, build tool, CI, 외부 integration 또는 infrastructure 고유 원인이 있다.
5. 해결에 비직관적 workaround, 복구 순서 또는 프로젝트 고유 지식이 필요하다.
6. 기술적 실패 때문에 작업이 `blocked`, `mitigated` 또는 미해결 상태로 끝난다.
7. 재발 방지 test, lint, guardrail, runbook 또는 canonical rule이 필요하다.

다음은 기본적으로 기록하지 않는다.

- 작성 직후 바로 고친 단순 오탈자나 syntax error
- TDD 과정의 의도된 첫 실패
- formatter나 lint의 명백한 1회성 자동 수정
- 반복성·프로젝트 특이성이 없는 일시적 network timeout
- 원인 조사 없이 즉시 고친 사소한 local command mistake

제외 조건이라도 반복되거나 작업을 차단하면 기록 trigger로 다시 분류한다.

## 4. 저장 위치와 단일 문서 원칙

기본 저장 위치:

```text
.engineering/project/TROUBLESHOOTING.md
```

- 하나의 Git 저장소는 하나의 troubleshooting register를 사용한다.
- monorepo도 frontend/backend별 파일을 만들지 않고 `component`, `environment`, `tags`로 구분한다.
- 새 항목은 문서의 누적 기록 맨 아래에 추가한다.
- ID는 `TS-YYYYMMDD-NNN` 형식을 사용한다. 날짜는 최초 탐지일, 번호는 그 날짜에 아직 사용하지 않은 다음 번호다.
- 같은 원인·증상의 기존 항목이 있으면 새 항목을 만들지 않고 occurrence, evidence, verification과 update history를 갱신한다.

파일이 없으면 설치 template의 구조로 초기화한 뒤 계속한다. 파일 누락 자체 때문에 안전한 bugfix를 중단하지 않는다.

## 5. 자동 기록 Workflow

```text
Unexpected technical failure
  → Trigger decision
      ├─ Not eligible: transient task evidence로만 유지
      └─ Eligible
          → 기존 항목 검색
          → create 또는 update
          → 진단하면서 evidence/timeline 갱신
          → 해결·완화·차단 상태 기록
          → verification과 prevention 기록
          → durable knowledge promotion 판단
```

### 5.1 Search and Deduplicate

새 ID를 만들기 전에 다음을 검색한다.

- 정규화한 error signature 또는 핵심 error text
- component/module/path
- 증상과 environment
- 관련 dependency 또는 external service

검색은 전체 Wiki보다 `TROUBLESHOOTING.md`에서 먼저 시작한다. 기존 항목과 같은 원인인지 확정할 수 없으면 새 항목을 만들고 `related`로 연결한다.

### 5.2 Open the Record

trigger가 확인된 시점에 알려진 값만으로 항목을 생성한다.

- status: `investigating`
- root cause status: `unknown` 또는 `hypothesis`
- 육하원칙 요약의 모르는 값: `조사 중`
- 최초 evidence: 실패 command, test, sanitized error 또는 관찰 결과

원인과 해결을 알 때까지 기다렸다가 사후에 기억으로 재구성하지 않는다.

### 5.3 Update During Diagnosis

각 의미 있는 진단 단계에 다음을 추가한다.

- 확인한 가설
- 실행한 command/experiment
- 핵심 관찰 결과
- 지지되거나 기각된 결론

긴 raw log 전체를 붙이지 않는다. 재현에 필요한 최소 error signature와 보존된 artifact, issue, trace 또는 log query 위치를 기록한다.

### 5.4 Close or Hand Off

task 종료 전 상태를 다음 중 하나로 갱신한다.

- `resolved`: 근본 원인 수정과 검증 완료
- `mitigated`: 영향은 줄였지만 근본 원인 또는 영구 수정이 남음
- `monitoring`: 수정 후 추가 관찰이 필요
- `blocked`: 해결에 외부 결정·권한·환경 변화가 필요
- `investigating`: 현재 task 이후에도 조사가 명시적으로 계속됨

`resolved`에는 실제 verification evidence가 MUST 있다. 단순히 코드가 그럴듯하다는 이유로 해결 상태로 바꾸지 않는다.

## 6. 두 단계 문서 구조

모든 항목은 같은 순서로 작성한다.

### 6.1 한눈에 보는 육하원칙

비개발자도 문제의 흐름을 이해할 수 있도록 각각 한두 문장으로 쓴다.

| 질문 | 기록할 내용 |
|---|---|
| 언제 | 최초 발생·탐지·해결 시점과 조건 |
| 어디서 | environment, component와 주요 code path |
| 누가 | 영향을 받은 사용자/시스템과 탐지 주체; 개인 비난 금지 |
| 무엇을 | 기대와 달랐던 증상과 핵심 영향 |
| 왜 | 확인된 근본 원인; 미확정이면 `조사 중` |
| 어떻게 | 해결·완화 방법과 검증 결과 |

### 6.2 개발자용 상세 기록

육하원칙 아래에는 검색, 재현과 재발 방지에 필요한 구조화된 속성과 evidence를 둔다.

| 속성 | 허용 값 또는 의미 |
|---|---|
| `status` | investigating, mitigated, monitoring, resolved, blocked |
| `severity` | critical, high, medium, low |
| `category` | code, config, dependency, environment, data, integration, infrastructure, tooling, performance, security |
| `component` | repository-relative service/module/path |
| `environment` | local, ci, staging, production, multiple |
| `error_signature` | secret와 volatile 값을 제거한 검색 가능한 핵심 오류 |
| `frequency` | once, intermittent, recurring, continuous |
| `root_cause_status` | unknown, hypothesis, confirmed |
| `detection_source` | human, test, ci, monitoring, agent, external report |
| `related_change` | task, PR, commit, deployment 또는 `none` |
| `related_development_change` | 문제 해결과 연결된 `DEV-*` 항목 또는 `none` |
| `tags` | 검색용 작은 vocabulary |

Severity 기본 기준:

- `critical`: 보안·데이터 손실 또는 광범위한 핵심 기능 중단, 안전한 workaround 없음
- `high`: 주요 사용자 흐름이나 배포를 막으며 영향 범위가 큼
- `medium`: 영향이 제한적이거나 명확한 workaround가 있음
- `low`: 사용자 영향 없이 개발·test·운영 효율에 국한됨

상세 본문은 증상, 영향, 재현, evidence/진단 timeline, 근본 원인, 해결/workaround, verification, 예방 조치와 관련 자료를 포함한다.

## 7. 작성 품질과 안전

MUST:

- 날짜·시각에 timezone을 포함하거나 프로젝트 기본 timezone을 문서 상단에 정의한다.
- 기대 동작과 실제 동작을 구분한다.
- 가설과 확인된 근본 원인을 구분한다.
- command는 working directory, environment와 결과를 함께 기록한다.
- 개인 이름보다 영향받은 역할·시스템과 detection source를 사용한다.
- token, credential, 개인정보, 고객 원문 데이터와 민감한 전체 log를 제거한다.
- code/test/log/trace/issue 같은 evidence pointer를 가능한 범위에서 연결한다.

MUST NOT:

- 특정 개인에게 책임을 돌리는 회고 작성
- 검증하지 않은 추측을 `confirmed`로 표시
- 같은 사건을 여러 ID로 중복 생성
- 문제 해결과 무관한 전체 terminal output 저장
- troubleshooting 기록만으로 새 architecture rule이나 command를 canonical화

## 8. 다른 지식 영역과의 관계

`TROUBLESHOOTING.md`는 프로젝트의 운영 기억이지 모든 규칙의 authority가 아니다.

- 현재 공식 command 변경 → `COMMANDS.md`
- architecture/constraint/convention 변경 → 해당 project canonical 문서
- 범위 밖 미해결 개선 → `plans/TECH-DEBT.md`
- 문제를 해결한 qualifying 코드 변경 → `DEVELOPMENT-LOG.md`에 기록하고 `TS-*`와 `DEV-*`를 서로 연결
- 여러 incident를 가로지르는 durable synthesis → Knowledge Promotion을 거쳐 Wiki
- 승인된 incident 원문 snapshot → 승인된 Ingest를 거쳐 Wiki `raw/`

같은 사실을 복사하지 말고 troubleshooting 항목에서 canonical 변경이나 Wiki page를 링크한다.

## 9. Completion Gate

qualifying failure가 발생한 task는 다음을 만족해야 완료할 수 있다.

- 기존 항목 검색 여부가 확인된다.
- trigger에 해당하면 ID가 생성되었거나 기존 ID가 갱신되었다.
- 육하원칙 요약과 알려진 technical metadata가 최신이다.
- root cause가 hypothesis인지 confirmed인지 명확하다.
- 실제 실행한 verification과 미실행 gap이 기록되었다.
- 미해결이면 status, 현재 workaround, owner/follow-up과 다음 진단 단계가 있다.
- final report에 troubleshooting ID 또는 기록하지 않은 이유가 포함된다.

## 10. Anti-patterns

- 모든 compiler/lint 오류를 무조건 새 항목으로 기록
- 해결한 뒤 기억에 의존해 timeline을 꾸밈
- root cause 없이 workaround만 있는데 `resolved` 처리
- “캐시 문제”, “네트워크 문제”처럼 증거 없는 모호한 원인
- monorepo 영역마다 별도 register를 만들어 검색을 분산
- 문서가 길어졌다는 이유로 검증된 과거 기록을 조용히 삭제

문서가 커지면 단일 `TROUBLESHOOTING.md`를 검색 가능한 index로 유지한 채 연도별 archive로 이동하는 migration을 review한다. archive 전에는 기본적으로 한 문서를 유지한다.
