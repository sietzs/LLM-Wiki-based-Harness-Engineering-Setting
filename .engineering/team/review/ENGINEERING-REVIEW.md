# Engineering Review Gate

> **Google Engineering Practices 기반 리뷰 방법론.** 원문: <https://google.github.io/eng-practices/> · 채택 근거와 재구성 방식: 중앙 Harness의 `SOURCES.md` 5절.
> S1 이상 코딩·리팩터링·리뷰 작업은 이 문서의 4.1~4.10을 순서대로 적용하고, 결과를 `DEVELOPMENT-LOG.md` 검증 표와 `refs`의 `E+`로 남긴다.

## 1. 목적

변경이 현재 요구사항을 만족하면서 전체 code health를 개선하거나 최소한 악화하지 않는지 판단한다. 완벽함보다 지속적인 개선을 지향하되, 명확한 correctness·security·maintainability 회귀는 차단한다.

## 2. Review Principles

- 기술적 사실과 재현 가능한 evidence를 개인 선호보다 우선한다.
- 기존 style과 동등하게 타당한 구현이면 선호 차이만으로 재작성시키지 않는다.
- 이해되지 않은 부분은 추측으로 승인하지 않고 code 또는 context를 명확하게 한다.
- 작은 self-contained change를 선호한다.
- deterministic verification 결과를 사용하되 semantic correctness를 대신하게 하지 않는다.

## 3. Required Inputs

- goal, scope/non-goals와 acceptance criteria
- task type, risk tier와 plan/ExecPlan
- diff와 surrounding context
- 관련 project canonical docs
- actual verification evidence
- known risks, assumptions와 migration/rollback(S2)

입력이 불충분하면 “문제 없음”이 아니라 확인 불가 finding을 남긴다.

## 4. Review Order

### 4.1 Design

- 변경이 올바른 module/layer에 있는가?
- 기존 architecture에 통합되는가?
- responsibility와 dependency direction이 명확한가?
- 새 abstraction/dependency/service가 현재 요구로 정당화되는가?
- public/data/operational contract가 관리되는가?

### 4.2 Functionality

- 요구 behavior를 실제로 제공하는가?
- invalid/empty/missing/duplicate input은 어떤가?
- failure, retry, cleanup, concurrency와 lifecycle은 안전한가?
- 기존 behavior를 의도치 않게 바꾸지 않는가?
- security/privacy/permission boundary가 유지되는가?

### 4.3 Complexity

- 미래 maintainer가 빠르게 이해할 수 있는가?
- control flow와 state ownership이 단순한가?
- speculative generalization 또는 premature optimization이 있는가?
- 더 작은 change로 같은 outcome을 낼 수 있는가?

### 4.4 Tests

- behavior change에 적절한 test level이 있는가?
- bugfix regression test가 실제 defect에 민감한가?
- success뿐 아니라 중요한 edge/failure를 다루는가?
- test가 implementation detail에 불필요하게 결합되는가?
- 실행 결과와 coverage gap이 정확히 보고되었는가?

### 4.5 Naming

이름이 purpose, domain concept, unit/ownership을 정확히 표현하는가? 약어와 generic name이 이해를 방해하지 않는가?

### 4.6 Comments

comment가 `what`을 반복하지 않고 non-obvious `why`, constraint, trade-off를 설명하는가? 코드 자체를 명확하게 할 수 있는 문제를 comment로 덮지 않았는가?

### 4.7 Style and Consistency

프로젝트 style guide와 local pattern을 따르는가? 자동 formatter와 generated file 규칙을 지켰는가? 개인 취향 차이만으로 block하지 않는다.

### 4.8 Documentation

API, setup, config, build, deploy, migration, user/operational behavior 변화가 문서에 반영되었는가? 문서가 실제 code/command와 일치하는가?

### 4.9 Every Meaningful Line

중요하지 않아 보이는 glue code, error handling, config, generated input과 test helper까지 확인한다. review하지 않은 line을 관성적으로 승인하지 않는다.

### 4.10 Broader Context

caller, consumer, domain invariant, deployment, monitoring과 미래 변경 비용에 미치는 영향을 필요한 만큼 확인한다. 전체 repository preload가 아니라 finding이 요구하는 방향으로 확장한다.

## 5. Finding Classification

- **Blocker**: correctness, security, data integrity, contract, architecture invariant 또는 명확한 code-health 회귀. 수정/판정 전 완료 불가.
- **Non-blocking**: 현재 change를 막지 않는 개선 제안. 근거와 value를 설명.
- **Question**: 이해 또는 evidence가 부족해 판단이 필요한 항목.
- **Follow-up**: 현재 scope와 분리해야 하는 유효한 후속 작업.

모호한 “이상함”, “더 깔끔하게” 대신 다음 형식을 사용한다.

```text
[Classification] 짧은 제목
Location: file/symbol/line
Evidence: 현재 code/test/contract에서 확인한 사실
Impact: 어떤 behavior/risk/code health에 영향
Required change or question: 최소 수정 또는 필요한 결정
```

## 6. Approval Gate

승인 조건:

- acceptance criteria가 evidence로 충족됨
- blocker 없음
- required verification 통과 또는 명시적 승인된 예외
- change scope가 self-contained
- test/docs/migration/rollback이 risk에 비례
- unresolved question과 follow-up이 숨겨지지 않음

“LGTM”은 모든 line이 이상적이라는 뜻이 아니라 이 change가 code health를 악화하지 않고 안전하게 진행할 수 있다는 판단이다.

## 7. Review Anti-patterns

- style preference를 correctness blocker처럼 표현
- diff만 보고 caller/contract를 전혀 확인하지 않음
- test green만으로 설계와 behavior를 승인
- 큰 unrelated refactor를 현재 fix의 조건으로 요구
- evidence 없이 모델이 작성했다는 이유로 더 엄격하거나 느슨하게 판단
- 모든 finding을 같은 severity로 취급
