# Authority and Conflict Resolution

## 1. 목적

이 문서는 팀 표준, 프로젝트 문서, 승인된 원본, 실제 코드, 실행 결과와 Wiki가 서로 다를 때 무엇을 사실 또는 규칙으로 사용할지 정의한다.

핵심 원칙은 “하나의 전역 우선순위”가 아니라 **정보 종류별 권위자**다.

## 2. Authority by Information Type

| 정보 종류 | Primary Authority | Supporting Evidence | 파생 자료 |
|---|---|---|---|
| 팀 공통 품질·변경·리뷰 정책 | `.engineering/team/standards/`, `core/` | 승인된 exception | Wiki summary |
| 프로젝트의 의도된 architecture와 dependency boundary | `.engineering/project/ARCHITECTURE.md` | structural test, design decision | Wiki architecture page |
| 프로젝트 convention | `.engineering/project/CONVENTIONS.md` | 일관된 현재 코드 패턴 | Wiki pattern page |
| 실행·검증 명령 | `.engineering/project/COMMANDS.md` | CI config와 실제 성공 실행 | 대화 기록 |
| 보안·성능·호환성·운영 제약 | `.engineering/project/CONSTRAINTS.md` | 정책, SLO, 배포 설정 | Wiki constraint page |
| 승인된 요구사항·외부 증거 원문 | `.engineering/llm-wiki/raw/`의 승인 snapshot | source metadata | Wiki synthesis |
| 현재 구현된 behavior | live code + 재현 가능한 실행 결과 | tests, logs, trace | 문서 설명 |
| 진행 중 작업 상태와 결정 | active ExecPlan | diff와 검증 결과 | chat summary |
| 프로젝트 troubleshooting 이력 | `.engineering/project/TROUBLESHOOTING.md` | code, test, sanitized log/trace와 실행 결과 | Wiki incident synthesis |
| 누적 요약·관계·해석 | LLM Wiki | provenance가 가리키는 원본 | 다른 Wiki page |

## 3. 중요한 구분

### 3.1 Intended Behavior와 Actual Behavior

Project Canonical Docs는 의도된 구조와 제약을 설명한다. Live Code와 실행 결과는 현재 실제 동작을 보여준다.

둘이 다르면 다음 중 하나다.

- 코드 defect
- 승인되지 않은 behavior/architecture 변경
- canonical 문서가 stale
- 환경 또는 관찰 방법 차이

코드가 실행된다는 이유만으로 의도된 규칙을 자동으로 무효화하지 않는다. 문서에 쓰였다는 이유만으로 실제 behavior를 거짓으로 보고하지도 않는다.

### 3.2 Raw Source와 Wiki

Raw Source는 승인된 원본 snapshot이다. Wiki는 원본을 해석한 파생 지식이다.

- Wiki는 Raw Source를 override하지 않는다.
- Wiki claim은 provenance 없이 canonical fact가 될 수 없다.
- 기존 Raw Source의 오류는 파일을 덮어쓰지 않고 정정 source 또는 새 version을 추가한다.

### 3.3 Team Standard와 Project Exception

프로젝트는 기술적·규제적 필요에 따라 팀 표준의 예외를 가질 수 있다. 예외는 암묵적 관행이 아니라 다음을 포함하는 versioned record여야 한다.

```yaml
rule: <exception target>
scope: <files/modules/time range>
reason: <technical evidence>
owner: <responsible role>
approved_by: <authority>
created: <date>
expires: <date or null>
replacement_control: <alternative safeguard>
```

### 3.4 Troubleshooting Record와 Canonical Rule

`TROUBLESHOOTING.md`는 문제 발생 당시의 증거·진단·해결 이력에 대한 프로젝트 운영 기록이다. 현재 따라야 할 공식 command, architecture, convention 또는 constraint를 자동으로 정의하지 않는다.

troubleshooting 항목에서 반복 방지 규칙이 확인되면 해당 canonical 문서와 test/lint/tool을 별도 변경하고 entry에서 그 결과를 링크한다. 현재 code/test evidence와 기록이 다르면 기록을 조용히 진실로 간주하지 않고 environment, version과 stale 여부를 확인한다.

## 4. Conflict States

- **suspected**: 표현이 달라 보이지만 의미 충돌은 아직 검증되지 않음
- **confirmed**: 동일 범위·시점의 claim이 동시에 참일 수 없음
- **resolved**: 권위 자료 확인과 필요한 수정이 끝나고 근거가 기록됨

“contradicted” 또는 “stale”은 finding이며 자동 삭제 지시가 아니다.

## 5. Resolution Workflow

1. 충돌한 두 claim의 정확한 범위, 버전과 시점을 기록한다.
2. 단어 차이가 아니라 실제 의미와 behavior가 충돌하는지 확인한다.
3. 2장의 표에서 정보 종류와 primary authority를 찾는다.
4. 해당 authority의 최신성, 소유자와 적용 범위를 검증한다.
5. 가능하면 code/test/log/source 같은 독립 evidence로 확인한다.
6. 안전한 변경 범위가 있으면 그 부분은 계속 진행한다.
7. 판단 권한이 필요한 충돌만 owner에게 escalation한다.
8. 잘못되거나 stale한 파생 자료를 수정하고 링크된 page/index를 갱신한다.
9. resolution 근거와 날짜를 기록한다.

## 6. Common Cases

### Case A: Wiki가 architecture 문서와 다름

```text
ARCHITECTURE.md: Controller → Service → Repository
Wiki: Controller가 Repository에 직접 접근 가능
```

행동:

- canonical architecture와 structural test를 확인한다.
- Wiki claim을 근거로 boundary 위반을 구현하지 않는다.
- Wiki page를 stale candidate로 표시하고 provenance를 재검토한다.
- 승인된 architecture 변경이 확인되면 먼저 canonical doc과 검증 규칙을 갱신한다.

### Case B: COMMANDS.md 명령이 실패함

행동:

- 명령, 환경, error output과 CI 설정을 확인한다.
- 대체 명령이 한 번 성공했다는 이유로 canonical 명령을 즉시 바꾸지 않는다.
- 재현 가능한 새 명령과 지원 환경이 확인되면 COMMANDS.md를 수정한다.
- 문서가 stale이었다면 Doc Gardening finding으로 기록한다.

### Case C: Code behavior가 승인 요구사항과 다름

행동:

- 요구사항 source의 승인 상태와 적용 버전을 확인한다.
- test로 actual behavior를 재현한다.
- 요구사항이 여전히 유효하면 defect로 처리한다.
- behavior 변경이 의도된 것이었다면 승인 기록과 canonical docs 누락을 해결한다.

### Case D: 인접 코드가 팀 표준을 반복해서 위반함

행동:

- 기존 패턴을 단순 복제하지 않는다.
- 현재 변경 범위 안에서 안전하게 표준을 지킬 수 있는지 평가한다.
- 전체 정리가 필요하면 현재 task에 섞지 않고 Code Hygiene/Tech Debt로 분리한다.

### Case E: 두 Primary Source 방법론이 다르게 보임

행동:

- 서로 다른 책임 영역인지 `SOURCES.md`에서 확인한다.
- 이 Harness의 normative rule은 원문 문장이 아니라 review된 core/standard다.
- 새 해석이 policy 변경을 요구하면 version 변경과 decision review를 거친다.

## 7. Write Permissions

| 영역 | 일반 Agent | 승인된 Workflow |
|---|---|---|
| `.engineering/team/` | read-only | 중앙 install/update만 교체 |
| `.engineering/project/` | 변경 제안 가능 | project review 후 반영 |
| `.engineering/project/TROUBLESHOOTING.md` | qualifying failure에서 자동 append/update 가능 | Automatic Troubleshooting Capture |
| `.engineering/plans/` | task 범위에서 읽기/쓰기 | planning lifecycle |
| `.engineering/llm-wiki/raw/` | 기존 파일 read-only | 승인된 ingest가 새 snapshot 추가 |
| `.engineering/llm-wiki/wiki/` | schema 범위에서 수정 가능 | ingest/query promotion/lint workflow |
| product code/tests | task scope에서 수정 가능 | project permissions와 review gate |

## 8. Escalation Record

판단이 필요할 때 최소한 다음을 제공한다.

- 충돌하는 claim과 정확한 위치
- 각 자료의 authority, version과 last verified 정보
- 확인한 실행 증거
- 안전하게 계속할 수 있는 범위
- 선택지별 behavior, risk와 migration 영향
- 요청하는 단일 결정

## 9. Prohibited Shortcuts

- 더 최근에 수정된 파일이 항상 더 권위 있다고 가정하기
- Wiki page 수나 반복 횟수로 사실 여부를 결정하기
- 현재 코드 패턴이 많다는 이유로 architecture 위반을 정당화하기
- 충돌을 해결하기 위해 Raw Source를 조용히 수정하기
- 명시적 project exception 없이 team MUST를 약화하기
