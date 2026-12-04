# Review

Google Engineering Practices(<https://google.github.io/eng-practices/>)의 리뷰 기준을 에이전트 작업에 맞춘 gate다. deterministic verification이 통과한 뒤에 시작한다.

| Tier | 적용 |
|---|---|
| S0 | 3절 |
| S1 | 3절 + 4절(4.1~4.10 순서대로) |
| S2 | 3절 + 4절 + 5절 |

적용한 리뷰는 `DEVELOPMENT-LOG.md` 항목의 `review:`에 그대로 적는다(`self`, `engineering`, `architecture`). 적용하지 않은 리뷰를 적지 않는다.

## 1. 기준

변경이 요구사항을 만족하면서 전체 code health를 개선하거나 최소한 악화시키지 않는가를 판단한다. 완벽함보다 지속적인 개선을 지향하되, correctness·security·maintainability의 명확한 회귀는 차단한다.

- 기술적 사실과 재현 가능한 증거가 선호보다 우선한다.
- 기존 방식과 동등하게 타당하면 취향 차이만으로 다시 쓰게 하지 않는다.
- 이해하지 못한 부분을 추측으로 승인하지 않는다. code나 맥락을 명확하게 만든다.
- test가 통과했다는 사실이 설계와 동작의 승인을 대신하지 않는다.

## 2. 입력

목표와 scope, task type과 risk tier, 계획, **전체 diff**와 주변 맥락, 관련 project 문서, 실제 검증 결과. 입력이 부족하면 "문제 없음"이 아니라 "확인 불가" finding을 남긴다.

## 3. Self Review (모든 tier)

1. **Diff의 모양** — 예상한 파일만 바뀌었는가? 생성 파일·lock·포맷 diff가 설명되는가? 무관한 정리나 debug 흔적이 섞였는가? 삭제와 rename이 의도된 것인가?
2. **요구사항 다시 읽기** — 구현하기 편한 해석으로 결과를 바꾸지 않았는가? 성공 조건마다 증거가 연결되는가?
3. **의미 있는 모든 줄** — 이 줄이 왜 필요한가? 잘못된 입력·상태에서 어떻게 되는가? error와 cleanup 경로는? 죽은 경로나 중복이 생겼는가?
4. **Diff 바깥** — 호출자와 소비자, 같은 추상화의 인접 구현, transaction·lifecycle 경계.
5. **복잡도** — 더 단순한 local 해법이 있는가? 미래 요구를 추측한 code, 불필요한 flag·fallback·설정이 있는가?
6. **Test** — 변경된 동작을 직접 보호하는가? 수정을 빼면 실패하는가? mock이 실제 contract를 왜곡하지 않는가?
7. **보고의 정확성** — 실제로 실행한 검증과 실행하지 않은 검증을 구분했는가?

알고 있는 문제를 다음 리뷰에 넘기지 않는다.

## 4. Engineering Review (S1 이상, 순서대로)

### 4.1 Design

변경이 올바른 module·layer에 있는가? 책임과 의존 방향이 명확한가? 새 abstraction·dependency·service가 현재 요구로 정당화되는가? public·data·운영 contract가 관리되는가?

### 4.2 Functionality

요구한 동작을 실제로 제공하는가? 잘못된·빈·누락된·중복된 입력에서는? 실패, 재시도, cleanup, 동시성, lifecycle이 안전한가? 기존 동작을 의도치 않게 바꾸지 않는가? 권한·보안·개인정보 경계가 유지되는가?

### 4.3 Complexity

다음 유지보수자가 빠르게 이해할 수 있는가? 제어 흐름과 state 소유가 단순한가? 추측성 일반화나 이른 최적화가 있는가? 더 작은 변경으로 같은 결과를 낼 수 있는가?

### 4.4 Tests

동작 변경에 맞는 수준의 test가 있는가? bugfix의 regression test가 실제 결함에 민감한가? 성공뿐 아니라 중요한 edge·failure를 다루는가? 구현 세부에 불필요하게 결합되지 않았는가?

### 4.5 Naming

이름이 목적, 도메인 개념, 단위와 소유를 정확히 표현하는가?

### 4.6 Comments

comment가 `what`을 반복하지 않고 명백하지 않은 `why`, 제약, trade-off를 설명하는가? code를 명확하게 해야 할 문제를 comment로 덮지 않았는가?

### 4.7 Style and Consistency

프로젝트 style과 주변 패턴을 따르는가? 취향 차이만으로 막지 않는다.

### 4.8 Documentation

API, 설정, build, 배포, migration, 사용자·운영 동작의 변화가 문서에 반영되었는가? 문서가 실제 code·명령과 일치하는가?

### 4.9 Every Meaningful Line

glue code, error 처리, 설정, test helper까지 확인한다. 읽지 않은 줄을 관성으로 승인하지 않는다.

### 4.10 Broader Context

호출자, 소비자, 도메인 invariant, 배포, 모니터링, 미래 변경 비용에 미치는 영향을 finding이 요구하는 만큼 확인한다. 저장소 전체를 읽으라는 뜻이 아니다.

## 5. Architecture Review (S2)

- 새 경계와 의존 방향이 `ARCHITECTURE.md`에 반영되었고 code와 일치하는가?
- 금지된 의존이 생기지 않았는가? 그 금지가 문서가 아니라 type·test·lint로 강제되는가?
- old/new contract가 공존하는 중간 상태가 안전한가? 호환성이 test되었는가?
- migration과 rollback이 실제로 검증되었는가? "git revert"는 rollback 계획이 아니다.
- 운영자가 rollout 상태와 실패를 관찰할 수 있는가?
- 폐기할 경로의 제거 조건이 명확한가?

## 6. Finding

- **Blocker** — correctness, security, 데이터 무결성, contract, architecture invariant, 명확한 code-health 회귀. 고치거나 판정받기 전에는 완료할 수 없다.
- **Non-blocking** — 현재 변경을 막지 않는 개선 제안.
- **Question** — 판단에 증거나 맥락이 더 필요한 항목.
- **Follow-up** — 유효하지만 현재 scope와 분리할 작업. `TECH-DEBT.md`로 보낸다.

"이상함", "더 깔끔하게"처럼 쓰지 않는다.

```text
[분류] 짧은 제목
Location: file/symbol/line
Evidence: code·test·contract에서 확인한 사실
Impact: 어떤 동작·위험·code health에 영향을 주는가
Required: 최소 수정 또는 필요한 결정
```

단순히 어렵다는 이유로 blocker를 follow-up으로 낮추지 않는다.

## 7. Rework Loop

```text
finding 분류 → blocker 수정 / question 답변 → 영향받은 검증 재실행 → 새 diff 리뷰 → 반복
```

- 고친 뒤에는 처음의 pass 결과를 재사용하지 않는다. logic을 고쳤으면 관련 test를, signature를 고쳤으면 typecheck와 호출자를, 문서를 고쳤으면 링크와 예시를 다시 확인한다.
- 수정이 scope 확대, 특수 처리, test만 맞추는 hardcoding을 만들지 않았는지 본다.
- **반복 상한**: 같은 finding이 3회 돌아도 해소되지 않으면 계속하지 않는다. blocker면 escalate하고, 아니면 근거와 함께 follow-up으로 기록한다.

종료 조건: blocker 없음, question에 답이 있음, 수정 후 검증 통과, 새 diff의 self review 완료, 남은 위험이 완료 보고에 있음.

## 8. 반복되는 finding

같은 종류의 finding이 반복되면 가장 가까운 장치부터 고친다.

1. code나 API를 더 명확하게
2. regression 또는 structural test
3. lint·CI invariant
4. project canonical 문서
5. 중앙 Harness 변경 제안

`AGENTS.md`에 한 줄을 더하는 것으로 해결하지 않는다.
