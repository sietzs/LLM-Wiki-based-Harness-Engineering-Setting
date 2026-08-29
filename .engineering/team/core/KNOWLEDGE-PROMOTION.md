# Knowledge Promotion

## 1. 목적

작업 중 발견한 정보가 Project Canonical Docs, LLM Wiki, ExecPlan, Tech Debt 또는 일시적 출력 중 어디에 속하는지 판정한다. 목표는 유용한 지식을 누적하면서도 Wiki가 task log와 추측으로 오염되는 것을 막는 것이다.

## 2. Promotion Is a Gate

코드 변경이 완료되었다고 자동으로 Wiki를 수정하지 않는다. 다음 질문을 모두 검토한다.

1. 미래의 여러 작업에서 다시 사용할 가능성이 있는가?
2. 프로젝트 고유의 decision, constraint, root cause, concept 또는 validated pattern인가?
3. 원본 문서, 코드 위치, test, log 또는 실행 결과에 provenance를 연결할 수 있는가?
4. 현재 task 상태가 아니라 완료 후에도 유효한가?
5. 기존 canonical page나 Wiki page를 갱신할 내용인가, 정말 새 page가 필요한가?
6. 상위 authority와 충돌하지 않는가?

1~4 중 하나라도 아니면 기본적으로 승격하지 않는다.

## 3. Destination Decision

| 지식 종류 | 목적지 | 예시 |
|---|---|---|
| 팀 공통 normative rule | 중앙 Harness 변경 제안 | 반복된 review invariant |
| 프로젝트의 의도된 현재 사실·규칙 | `.engineering/project/` | 공식 test 명령, architecture boundary |
| 재사용 가치가 있는 문제의 진단·해결 이력 | `.engineering/project/TROUBLESHOOTING.md` | 환경 문제, 반복 오류, verified fix |
| 승인된 원본 evidence | `llm-wiki/raw/`의 새 snapshot | 승인 요구사항, incident 원문 |
| durable derived synthesis | `llm-wiki/wiki/` | root cause와 여러 component 관계 |
| 진행 중 결정·발견 | active ExecPlan | migration 중 발견한 제약 |
| 알려진 미해결 문제 | `plans/TECH-DEBT.md` | 범위 밖 architecture drift |
| 일시적 출력 | 저장하지 않음 | 한 번의 build log, 임시 hypothesis |

## 4. Canonical Docs vs Wiki

Canonical Docs에 기록:

- 에이전트와 개발자가 현재 따라야 하는 명령 또는 규칙
- 승인된 architecture와 dependency direction
- 지원 버전, 배포 전제, 변경 금지 제약

Wiki에 기록:

- 왜 그 결정이 생겼는지에 대한 source-backed synthesis
- component와 incident 사이의 누적 관계
- 여러 source를 가로지르는 프로젝트 개념과 pattern
- 과거 결정과 현재 영향의 연결

Wiki page가 normative wording을 새로 만들지 않는다. 규칙 변경이 필요하면 canonical doc을 먼저 review한다.

### 4.1 Troubleshooting Register vs Wiki

[TROUBLESHOOTING.md](./TROUBLESHOOTING.md)의 trigger에 해당하는 episode는 재현·진단·해결을 프로젝트 register에 자동 기록한다. 이것은 Wiki 자동 승격을 의미하지 않는다.

- 단일 문제의 searchable operational history → `TROUBLESHOOTING.md`
- 현재 따라야 할 공식 rule/command → 해당 Project Canonical 문서
- 여러 문제를 가로지르는 durable 관계·pattern → 이 문서의 Promotion Gate를 통과한 Wiki page

같은 내용을 세 위치에 복사하지 않고 entry에서 승격된 문서를 링크한다.

## 5. Promotion Workflow

1. candidate knowledge를 한 문장 claim으로 작성한다.
2. destination type을 선택한다.
3. provenance와 적용 범위·시점을 확인한다.
4. 기존 index/page에서 중복 또는 더 적절한 위치를 검색한다.
5. contradiction이 있으면 [AUTHORITY.md](./AUTHORITY.md)를 적용한다.
6. 새 page보다 기존 page update를 우선한다.
7. schema에 맞게 수정한다.
8. `wiki/index.md`와 append-only `wiki/log.md`를 같은 change에서 갱신한다.
9. link/provenance/lint를 실행한다.
10. diff에서 unsupported generalization이 없는지 review한다.

## 6. Claim Status

Wiki의 의미 있는 claim은 다음 상태 중 하나를 가질 수 있다.

- `candidate`: evidence가 있으나 검토 또는 추가 확인 필요
- `verified`: 명시된 source와 범위에서 확인됨
- `superseded`: 더 최신 source가 대체함
- `contradicted`: 동시에 참일 수 없는 evidence가 발견됨
- `stale`: source/code 변경으로 최신성을 보장할 수 없음

상태 변경은 이전 claim을 조용히 삭제하는 대신 log와 provenance에 남긴다.

## 7. Examples

### Promote to Project Docs

세 번의 실행과 CI에서 동일한 통합 test 명령이 확인되었고 기존 COMMANDS가 틀렸다.

→ `COMMANDS.md` 수정 + Doc Gardening 기록. Wiki page는 필요 없음.

### Promote to Wiki

WebSocket disconnect leak의 root cause가 registry ownership, cleanup ordering과 외부 subscription lifecycle의 관계에 있었고 regression test로 확인되었다.

→ incident/component page 갱신 + code/test provenance + index/log 갱신.

### Do Not Promote

의존성 다운로드가 한 번 timeout났고 재실행에 성공했다.

→ 반복성과 운영 영향이 확인되지 않으면 transient output.

### Track as Tech Debt

현재 bugfix 범위 밖에서 세 모듈이 같은 validation helper를 중복 구현함을 발견했다.

→ 현재 diff에 리팩터링을 섞지 않고 TECH-DEBT에 evidence와 scope 기록.

## 8. Quality Gate

Promotion 완료 전 확인:

- claim이 source가 말하는 범위를 과장하지 않는다.
- Wiki가 자기 자신만 순환 인용하지 않는다.
- raw source를 복사한 긴 요약보다 정확한 pointer와 synthesis를 제공한다.
- 개인·비밀·민감 정보가 불필요하게 영구 기록되지 않는다.
- page title, type, status, updated date와 provenance가 schema에 맞다.
- index와 log가 함께 갱신되었다.

## 9. Non-goals

- 모든 chat을 장기 기억으로 저장하기
- 모델 confidence score만으로 사실을 확정하기
- Wiki를 issue tracker 또는 build log 저장소로 사용하기
- canonical 규칙 변경을 Wiki edit로 우회하기
- source 없이 “best practice”를 프로젝트 사실처럼 기록하기
