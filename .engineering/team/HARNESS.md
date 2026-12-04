# Harness

`AGENTS.md`가 매 작업에 필요한 최소 계약이고, 이 문서는 그 세부다. S1 이상이거나 판단이 서지 않을 때 필요한 절만 읽는다.

강제 수준: **MUST**는 예외 기록 없이 생략할 수 없다. 그 외 문장은 근거가 있으면 조정할 수 있고, 조정했으면 결과에 근거를 남긴다.

## 1. 원칙

- **증거가 자신감보다 우선한다.** 판정 근거는 명령, exit code, test, 관찰 결과다. 모델의 확신은 근거가 아니다.
- **최소 컨텍스트.** 전체 Harness나 전체 Wiki를 관성적으로 읽지 않는다. 지금 단계에 필요한 문서만 연다.
- **작은 self-contained change.** 하나의 변경은 하나의 목적을 가진다. 무관한 리팩터링·포맷팅·dependency 추가를 섞지 않는다.
- **기계 검증이 의미 리뷰보다 먼저다.** 기계가 잡을 수 있는 실패를 리뷰로 넘기지 않는다.
- **반복 실패는 프롬프트가 아니라 시스템을 고친다.** 같은 종류의 실패가 반복되면 test, lint, 문서, 도구 중 무엇이 빠졌는지 찾는다.

## 2. Task Type

type은 **무엇을 하는가**, risk tier는 **얼마나 깊게 하는가**다. 둘은 따로 정한다. 요청에 여러 type이 섞이면 사용자가 원하는 결과를 primary로 잡고, 독립적으로 리뷰 가능한 부분은 별도 변경으로 나눈다.

| Type | 언제 | MUST | 금지 |
|---|---|---|---|
| FEATURE | 전에 없던 observable behavior 추가 | 입력·출력·오류·보존할 동작을 먼저 정의한다. 기존 유사 기능의 패턴을 따른다. 대표 성공 + 핵심 edge/failure를 test로 보호한다. | 추측성 옵션, 요구에 없는 abstraction |
| BUGFIX | 기대 동작과 실제 동작의 차이 수정 | `TROUBLESHOOTING.md`를 먼저 검색한다. 재현한다. 근본 원인을 증거로 확정한다. 수정 전 실패하는 regression test를 만든다(불가능하면 동등한 반복 가능 검증과 남은 gap을 기록). 확인된 원인만 고친다. | 재현 없이 추측으로 수정, 오류 메시지만 없애는 symptom masking |
| REFACTOR | 외부 동작을 유지한 구조 개선 | 개선할 구체적 문제를 말로 쓴다. 보존할 동작을 test로 고정한 뒤 시작한다. 기계적 rename/move와 의미 있는 구조 변경을 분리한다. | behavior 변경 혼입. 버그를 발견하면 별도 BUGFIX로 분리한다. |
| ARCHITECTURE | 경계, 의존 방향, public contract, persistence, topology 변경 | 기본 S2. 현재 상태를 증거로 기록한다. 대안을 비교한다(작은 local change / 제안안 / 안 바꿀 때의 비용). protect → expand → migrate → contract 순서로 나눈다(옛 경로를 의도적으로 남기면 contract 단계를 "제거 안 함"과 이유로 기록). rollback을 설계한다. 가능한 invariant는 type·test·lint로 강제한다. | "확장성"만을 근거로 한 도입, 비가역 일괄 전환, rollback을 `git revert` 한 줄로 끝내기 |
| TEST | production 변경 없는 test 변경 | 어떤 잘못된 동작을 잡을지 한 문장으로 쓴다. test가 실제 결함에 민감한지 증명한다(수정을 빼면 실패하는가). clock·random·network·공유 상태를 통제한다. | test를 통과시키려고 production 수정, sleep·재시도로 flake 숨기기 |
| DOC | runtime 변경 없는 문서 변경 | code·명령·승인된 원본에서 사실을 직접 확인한다. 새 문서보다 기존 문서 갱신을 우선한다. 링크와 예시 명령을 검증한다. | 다른 요약 문서만 보고 canonical 문서를 고치기 |

작업 중 새 사실이 나오면 type과 tier를 다시 정한다. 재분류는 실패가 아니다.

## 3. Risk Tier

tier 정의는 `AGENTS.md`에 있다. 줄 수가 아니라 실패의 영향과 복구 가능성으로 판단한다.

- 한 줄 변경이어도 설정 기본값, SQL 범위, 인증 조건을 바꾸면 S0가 아니다.
- 자동 검증이 약하면 한 단계 올린다.
- 기존 public contract·schema·config를 바꾸거나 없애면 S2, 호환되는 순수 추가는 S1이다.
- 작업 중 다음을 만나면 멈추고 tier와 계획을 갱신한다: 계획에 없던 schema/contract 변경, 새 외부 dependency, 현재 test가 동작을 보호하지 못함, 변경 범위의 큰 증가, 수동 데이터 정정 필요.
- tier를 낮추려면 새 증거가 필요하다.
- S2는 거대한 변경 하나가 아니라 작은 단계 여러 개를 뜻한다.

## 4. Plan과 Scope

구현 전에 scope를 고정한다. 작업 중 scope가 늘면 조용히 흡수하지 않고 계획과 tier를 다시 본다.

```text
Goal:
In scope:
Out of scope:
Behavior to preserve:
Completion evidence:
```

- **S0**: 계획 파일 없음. 확인 → 변경 → targeted check → diff 리뷰.
- **S1**: 3~7개 step. 각 step은 검증 가능한 결과 하나를 가진다. "구현하고 테스트"는 계획이 아니다.
- **S2 (MUST)**: `.engineering/team/templates/EXEC-PLAN.md`를 복사해 `.engineering/plans/active/<yyyy-mm-dd>-<slug>.md`를 만든다. 구현 **전에** 쓴다. Scope, 단계, Migration/Rollback, Log는 필수이고 나머지 절은 해당할 때만 쓴다. 진행 기록에는 작업량이 아니라 증거를 적는다. 계획이 바뀌면 이유를 Decision Log에 남긴다. 완료되면 `status: completed`로 바꾸고 `plans/completed/`로 옮긴다.

큰 변경을 나누는 방법: vertical slice(동작 하나를 끝까지), 호환되는 기반을 먼저 도입, expand/migrate/contract, 현재 동작을 test로 먼저 고정. 각 단계는 build와 test가 통과하는 안전한 중간 상태여야 한다.

범위 밖에서 발견한 문제는 현재 diff에 섞지 않고 `.engineering/plans/TECH-DEBT.md`에 증거와 함께 적는다.

## 5. Deterministic Verify

실행할 명령의 권위는 `.engineering/project/COMMANDS.md`다. 저비용 검사부터 실행한다.

```text
format check → lint → typecheck/compile → targeted test
→ related suite → build/package → contract/migration/security → operational/UI
```

프로젝트에 없는 단계는 `not applicable`로 적는다. tier별 최소 범위는 `AGENTS.md`의 표를 따른다.

실패했을 때:

1. 정확한 명령, exit code, 핵심 출력을 보존한다.
2. code 결함, 환경 문제, 알려진 flake, 변경과 무관한 기존 실패 중 무엇인지 **근거와 함께** 구분한다.
3. 7절의 troubleshooting trigger를 평가한다.
4. 고친 뒤 영향을 받은 단계부터 다시 실행한다. 수정 전의 pass 결과를 재사용하지 않는다.
5. **MUST — 재시도 상한**: 같은 failure에 대한 수정 시도가 3회 실패하면 멈춘다. `TS-*` 항목을 `blocked`로 남기고 가설·시도·결과를 정리해 escalate한다. 새 증거가 실패의 분류(2번)를 바꿀 때만 횟수를 다시 센다.
6. **MUST**: 목표 자체를 달성할 수 없다는 증거가 나오면 횟수와 무관하게 즉시 멈추고 `blocked`로 기록한다. check를 통과시키려고 contract나 정확성을 깨지 않는다.

명령이 `COMMANDS.md`에 없거나 틀렸으면 CI 설정과 build 파일에서 찾아 이번 작업에 쓰고, 반복 가능함이 확인되면 `COMMANDS.md`를 고친다.

금지되는 주장 (MUST NOT):

- 실행하지 않은 test를 "통과함" 또는 "통과할 것"이라고 보고
- 일부 test의 성공을 전체 suite의 성공으로 확대
- build 성공을 동작 검증으로 대체
- 재실행해서 통과한 flaky test를 근거 없이 "무관함"으로 처리

## 6. Semantic Review와 Rework

`.engineering/team/REVIEW.md`를 따른다. S0는 3절(Self Review)만, S1은 3~4절, S2는 3~5절이다. finding을 고치면 영향을 받은 검증을 다시 실행하고 새 diff를 다시 리뷰한다. 같은 finding이 3회 돌아도 해소되지 않으면 escalate한다.

## 7. 기록

두 기록 모두 **요청을 기다리지 않고** 쓴다. Git은 무엇이 바뀌었는지를, 이 기록은 왜 바꿨고 무엇으로 확인했는지를 남긴다. secret, credential, 개인정보, 긴 원본 로그는 적지 않는다.

### 7.1 Troubleshooting — `.engineering/project/TROUBLESHOOTING.md`

다음 중 하나면 **MUST** 기록한다.

- 원인을 찾는 데 두 단계 이상의 의도적인 진단이 필요했다.
- 같은 증상이 반복되었거나 기존 항목과 일치한다.
- 원인이 환경, 설정, dependency, build 도구, CI, 외부 연동에 있다.
- 해결에 비직관적 workaround나 프로젝트 고유 지식이 필요했다.
- 작업이 `blocked` 또는 미해결로 끝난다.
- 사용자에게 보이는 장애이거나 보안·데이터 무결성 위험이 있다.

기록하지 않는 것: 바로 고친 오탈자·syntax error, TDD의 의도된 첫 실패, 1회성 formatter 수정, 반복되지 않은 일시적 network timeout.

규칙:

- 새 항목을 만들기 전에 error signature와 component로 검색한다. 같은 원인이면 기존 항목을 갱신한다.
- trigger를 확인한 시점에 `investigating`으로 연다. 해결한 뒤 기억으로 재구성하지 않는다.
- 가설과 확인된 원인을 구분한다. `resolved`는 실제 검증 증거가 있을 때만 쓴다. code는 고쳤지만 사용자 데이터나 환경이 아직 복구되지 않았으면 `mitigated`다.
- 이 기록은 운영 기억이다. 여기 적었다고 규칙이 되지 않는다. 재발 방지 규칙은 해당 canonical 문서나 test·lint로 옮기고 항목에서 가리킨다.

### 7.2 Development Log — `.engineering/project/DEVELOPMENT-LOG.md`

기록 대상: 사용자에게 보이는 동작의 추가·변경, 버그 수정, 비단순 리팩터링, architecture·contract·data model 변경, build·test·배포·개발 환경의 의미 있는 변경, 핵심 dependency version 변경.

기록하지 않는 것: 오탈자·공백 정리, project 문서 채우기, Wiki 편집, 생성 파일 재생성, 폐기된 실험. 같은 작업의 작은 후속 수정은 새 ID 없이 기존 항목에 덧붙인다.

규칙:

- 구현과 검증이 끝난 뒤, 완료 보고 전에 쓴다.
- **MUST**: `risk:`와 `review:`를 적는다. `review:`에는 실제로 적용한 리뷰만 적는다. lint는 S1/S2 항목에 `engineering`이 없으면 error를 낸다.
- 실행하지 않은 검증은 `not_run`과 이유를 적는다.
- project version은 실제 근거(manifest, tag)에서 읽는다. 없으면 `unversioned`. 기록을 위해 version을 만들거나 올리지 않는다.
- 문제를 해결한 변경이면 `TS-*`와 `DEV-*`를 서로 가리킨다.

## 8. 권위와 충돌

전역 우선순위는 없다. **정보 종류마다 권위자가 다르다.**

| 정보 | 권위자 |
|---|---|
| 팀 공통 절차·리뷰 기준 | `.engineering/team/` |
| 의도된 구조·관례·제약·명령 | `.engineering/project/`의 해당 문서 |
| 현재 실제 동작 | live code + 재현 가능한 실행 결과 |
| 승인된 요구사항·외부 원문 | `.engineering/llm-wiki/raw/` |
| 진행 중 작업의 상태와 결정 | active ExecPlan |
| 과거 문제의 진단 이력 | `TROUBLESHOOTING.md` |
| 누적된 요약·관계·해석 | Wiki (항상 파생 자료) |

- 문서와 code가 다르면 code 결함, 승인되지 않은 변경, 낡은 문서, 환경 차이 중 하나다. code가 돈다는 이유로 규칙을 무효화하지 않고, 문서에 있다는 이유로 실제 동작을 거짓으로 보고하지 않는다.
- 더 최근에 수정된 파일이 더 권위 있는 것은 아니다. 같은 패턴이 code에 많다고 architecture 위반이 정당화되지도 않는다.
- Wiki는 어떤 권위자도 override하지 못한다.
- 팀 규칙을 바꾸려면 중앙 Harness 저장소에 변경을 제안한다.
- 프로젝트 예외는 사용자가 명시적으로 승인한 경우에만 `CONSTRAINTS.md`에 범위, 이유, 승인자, 만료, 대체 통제와 함께 적는다. 암묵적 예외는 없다.
- 충돌해도 안전하게 진행할 수 있는 부분은 계속하고, 판단 권한이 필요한 부분만 escalate한다.

## 9. 지식의 목적지

작업에서 얻은 지식은 한 곳에만 둔다. 같은 내용을 여러 문서에 복사하지 않고 가리킨다.

| 지식 | 목적지 |
|---|---|
| 지금 따라야 하는 프로젝트 사실·규칙 | `.engineering/project/`의 해당 문서 |
| 한 문제의 진단·해결 이력 | `TROUBLESHOOTING.md` |
| 완료된 변경의 이유와 검증 | `DEVELOPMENT-LOG.md` |
| 진행 중인 결정 | active ExecPlan |
| 범위 밖 미해결 문제 | `plans/TECH-DEBT.md` |
| 여러 source를 가로지르는 지속적 관계·근거 | Wiki — `WIKI.md`의 promotion gate를 통과한 경우만 |
| 팀 공통으로 올릴 규칙 | 중앙 Harness 변경 제안 |
| 일회성 출력 | 저장하지 않는다 |

## 10. 유지보수 (사람이 요청할 때)

기능 작업에 섞지 않고 별도 변경으로 한다.

- **Code hygiene**: 반복되는 중복·복잡도·경계 침식을 찾아 작은 단위로 정리한다. 반복되는 위반은 문서가 아니라 lint나 test로 올린다.
- **Doc gardening**: `.engineering/project/` 문서를 code, CI 설정, 실제 명령 실행과 대조한다. 틀린 곳을 고치고 `last_verified`를 갱신한다.
- **Wiki lint**: `WIKI.md` 6절.

## 11. Escalate

`AGENTS.md`의 Escalate 조건을 따른다. 판단을 요청할 때는 충돌하는 주장과 위치, 확인한 증거, 안전하게 계속할 수 있는 범위, 선택지별 영향, 그리고 요청하는 **단일** 결정을 함께 낸다. 단순히 어렵다는 이유로는 멈추지 않는다.
