# Task Routing

## 1. 목적

작업의 primary intent를 분류하고 필요한 playbook과 최소 컨텍스트를 선택한다. Task type은 **무엇을 하는가**, risk tier는 **얼마나 깊게 계획·검증하는가**를 결정한다.

Risk tier는 [RISK-TIERS.md](./RISK-TIERS.md)에서 별도로 정한다.

## 2. Routing Output

모든 비단순 작업은 다음 형식으로 분류한다.

```yaml
primary_type: BUGFIX
secondary_concerns: [TEST]
risk_tier: S1
playbook: .engineering/team/playbooks/BUGFIX.md
project_context:
  - .engineering/project/COMMANDS.md
  - .engineering/project/ARCHITECTURE.md
  - .engineering/project/TROUBLESHOOTING.md
wiki_query: optional
reason: "재현 가능한 기존 behavior 결함을 최소 수정하는 작업"
```

## 3. Task Types

### FEATURE

사용자가 이전에 제공되지 않던 observable behavior 또는 capability를 요구한다.

대표 신호:

- 새 API, UI 흐름, command, integration 또는 사용자 기능
- 기존 입력에 새 결과 또는 선택지 추가

사용 문서: `playbooks/FEATURE.md`

FEATURE가 아닌 경우:

- 승인된 behavior가 깨진 상태 복원 → BUGFIX
- 외부 behavior 보존 구조 개선 → REFACTOR

### BUGFIX

기대되거나 승인된 behavior와 actual behavior의 차이를 재현하고 수정한다.

대표 신호:

- error, regression, leak, 잘못된 응답, crash
- 실패하는 test 또는 재현 단계가 존재
- 문서화된 contract 불이행

사용 문서: `playbooks/BUGFIX.md`

필수 concern: 재현 또는 기술적 evidence, regression verification.

BUGFIX는 구현 전에 `TROUBLESHOOTING.md`에서 error signature, component와 증상을 검색한다. [TROUBLESHOOTING.md](./TROUBLESHOOTING.md)의 trigger에 해당하면 기존 항목을 갱신하거나 새 항목을 자동 생성한다.

### REFACTOR

외부에서 관찰 가능한 behavior를 유지하면서 readability, maintainability, responsibility boundary 또는 testability를 개선한다.

사용 문서: `playbooks/REFACTOR.md`

behavior 변경이 함께 필요하면 원칙적으로 별도 FEATURE/BUGFIX change로 분리한다.

### ARCHITECTURE

module/layer boundary, dependency direction, public contract, persistence model 또는 배포 topology를 변경한다.

대표 신호:

- 새 service/package/layer/framework
- cross-domain dependency 변경
- database schema/migration
- public API/event contract 변경
- queue/cache/scheduler/global state 도입

사용 문서: `playbooks/ARCHITECTURE-CHANGE.md`

기본 위험도는 S2다. 명백한 문서 보정만 하는 경우에만 낮출 수 있다.

### TEST

production behavior 변경 없이 test coverage, test reliability, fixture 또는 verification만 변경한다.

사용 문서: `playbooks/TEST.md`

production behavior를 고치는 test 동반 작업의 primary type은 BUGFIX/FEATURE이고 TEST는 secondary concern이다.

### DOC

runtime behavior 변경 없이 canonical 문서, 사용자 문서, 운영 절차 또는 Wiki schema/page를 변경한다.

사용 문서: `playbooks/DOC.md`

문서가 behavior 변경과 함께 바뀌면 primary type은 해당 behavior 작업이다.

## 4. Mixed Tasks

하나의 요청에 여러 type이 포함되면 다음 순서로 처리한다.

1. 사용자가 원하는 observable outcome을 primary type으로 정한다.
2. TEST/DOC는 보통 secondary concern으로 둔다.
3. 독립적으로 리뷰 가능한 REFACTOR는 별도 change로 분리한다.
4. ARCHITECTURE concern이 있으면 위험도와 planning은 ARCHITECTURE 기준을 따른다.
5. 두 behavior 변경이 독립적이면 별도 plan 또는 PR로 분리한다.

모든 secondary playbook을 전문 로드하지 않는다. 필요한 gate만 primary playbook에서 링크로 따른다.

## 5. Context Routing Matrix

| Type | 항상 확인 | 조건부 확인 | 기본 검증 초점 |
|---|---|---|---|
| FEATURE | COMMANDS, 관련 code/test, FEATURE playbook | ARCHITECTURE, CONSTRAINTS, Wiki decisions | acceptance behavior, edge/failure path |
| BUGFIX | COMMANDS, TROUBLESHOOTING 검색, 재현 증거, 관련 code/test, BUGFIX playbook | Wiki incidents, constraints, logs | pre-fix reproduction, regression test |
| REFACTOR | COMMANDS, behavior-preserving tests, REFACTOR playbook | ARCHITECTURE, conventions | behavior preservation, diff scope |
| ARCHITECTURE | ARCHITECTURE, CONSTRAINTS, COMMANDS, architecture playbook | STACK, Wiki decisions, raw requirements | boundary, contract, migration, rollback |
| TEST | COMMANDS, 관련 production/test code, TEST playbook | conventions, incidents | meaningful behavior, reliability |
| DOC | 대상 canonical source, DOC playbook | live code/commands, Wiki provenance | accuracy, authority, links, freshness |

## 6. Automatic Troubleshooting Route

모든 task type은 작업 중 예상 밖의 technical failure가 발생하면 [TROUBLESHOOTING.md](./TROUBLESHOOTING.md)의 trigger를 평가한다.

- trigger 충족: 사용자에게 별도 작성 요청을 기다리지 않고 project troubleshooting register를 create/update한다.
- 기존 항목 일치: occurrence, evidence, status와 verification을 갱신한다.
- 새 문제: `TS-YYYYMMDD-NNN`을 만들고 `investigating`으로 시작한다.
- 제외 조건: 현재 task evidence에만 남기고 최종 보고에서 기록하지 않은 이유를 간단히 밝힌다.

Troubleshooting 기록은 task type이 아니다. FEATURE 중 build 환경 문제, TEST 중 flake, REFACTOR 중 dependency 문제에도 같은 side route를 적용한다.

## 7. Automatic Development History Route

FEATURE, BUGFIX, REFACTOR, ARCHITECTURE 또는 의미 있는 tooling/test 변경이 완료되면 [DEVELOPMENT-LOGGING.md](./DEVELOPMENT-LOGGING.md)의 기록 조건을 평가한다.

- 기록 대상: `.engineering/project/DEVELOPMENT-LOG.md`에 `DEV-YYYYMMDD-NNN` append/update
- 같은 task의 작은 후속 변경: 새 ID 대신 기존 항목의 Update History 갱신
- refactor: 외부 behavior가 보존되었다는 verification을 반드시 기록
- bugfix/troubleshooting 연계: `DEV-*`와 `TS-*` ID를 서로 연결
- version 변경 없음: before/after에 같은 실제 version 또는 `unversioned` 기록

Development History는 task type이 아니라 완료 단계의 기록 route다.

## 8. Wiki Query Decision

Wiki query를 수행하는 경우:

- 과거 decision/rationale가 현재 설계에 영향
- 유사 incident 또는 알려진 constraint를 찾아야 함
- 여러 canonical/raw source의 누적 관계가 필요
- S2 작업에서 관련 history가 존재할 가능성이 높음

수행하지 않는 경우:

- S0 task이고 관련 파일만으로 사실이 충분
- 현재 code/test가 질문에 직접 답함
- Wiki가 아직 초기화되지 않았거나 provenance가 없음

Query는 항상 `wiki/index.md`에서 시작하며 전체 Wiki preload를 금지한다.

## 9. Reclassification

작업 중 새 사실이 발견되면 type과 tier를 다시 평가한다.

예:

- local bugfix가 public API contract 변경을 요구함 → ARCHITECTURE concern, S2로 상승
- architecture 변경으로 보였지만 stale 문서 한 줄 수정으로 확인됨 → DOC, S0/S1로 하향 가능
- refactor 중 기존 behavior defect 발견 → 현재 refactor와 bugfix를 분리

Reclassification은 실패가 아니다. 새 분류와 이유를 plan에 기록한다.

## 10. Invalid Routing Patterns

- “코드를 수정하므로 모두 FEATURE”로 분류하기
- TEST와 DOC를 항상 별도 primary task로 만들기
- ARCHITECTURE 영향을 숨기고 S1 bugfix로 처리하기
- task type만으로 risk tier를 자동 확정하기
- playbook 선택 후 모든 standards와 Wiki를 함께 읽기
- troubleshooting trigger를 BUGFIX에만 적용하거나 사소한 모든 실패를 새 entry로 기록하기
- 완료된 비단순 refactor를 Git diff에만 남기고 목적과 behavior 보존 evidence를 기록하지 않기
