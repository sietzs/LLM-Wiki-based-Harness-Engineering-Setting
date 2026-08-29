# Risk Tiers

## 1. 목적

위험도에 따라 컨텍스트, planning, 검증, review와 승인 깊이를 조정한다. 위험도는 변경 라인 수만이 아니라 실패의 영향, 불확실성, 복구 가능성과 경계 변경을 함께 본다.

## 2. Tier Summary

| Tier | 의미 | Planning | Verification | Review |
|---|---|---|---|---|
| S0 | trivial, 국소적, 쉽게 검증·복구 | short internal plan | targeted check | compact self-review |
| S1 | 일반적인 behavior 또는 다중 파일 변경 | lightweight plan | targeted + 관련 suite | engineering review |
| S2 | 복잡·고위험·architecture/contract 영향 | versioned ExecPlan | full risk-based matrix | architecture + engineering review |

## 3. Risk Dimensions

각 차원을 Low/Medium/High로 평가한다.

1. **Blast radius**: 한 함수/화면인가, 여러 domain/사용자인가?
2. **Reversibility**: 즉시 rollback 가능한가, 데이터/계약이 남는가?
3. **Data integrity**: 저장 데이터 변환·삭제·중복 위험이 있는가?
4. **Security/privacy**: 인증, 권한, 비밀, 개인정보 경계를 건드리는가?
5. **Contract compatibility**: public API, event, DB, config, CLI가 바뀌는가?
6. **Concurrency/lifecycle**: race, retry, cleanup, ordering, idempotency가 관련되는가?
7. **Operational impact**: 배포, migration, observability, SLO, 비용 영향이 있는가?
8. **Novelty/uncertainty**: 기존 패턴과 test가 충분한가?
9. **Verification strength**: 자동 test와 재현 환경이 있는가?
10. **Change coupling**: 여러 layer/service가 함께 바뀌는가?

하나의 High dimension이 항상 S2는 아니지만, security/privacy, irreversible data change, public contract migration은 기본적으로 S2다.

## 4. S0 — Trivial

모든 조건을 대체로 만족해야 한다.

- behavior가 바뀌지 않거나 영향이 매우 국소적
- 단일 또는 소수 파일
- 기존 pattern이 명확
- 실패를 쉽게 발견하고 복구 가능
- architecture, security, data, public contract 영향 없음

예:

- 정확성이 확인된 오탈자 또는 broken internal link 수정
- 동작 비변경 주석 보정
- 명백한 local test expectation 보정(원인 확인 필수)

필수:

- 관련 파일과 canonical source 확인
- targeted check
- compact diff self-review

S0가 아닌 예:

- 설정 기본값 한 줄 변경이 production behavior를 바꿈
- SQL 한 줄 변경이 데이터 범위를 바꿈
- 인증 조건 한 줄 변경

## 5. S1 — Normal

일반적인 기능, bugfix, refactor와 제한된 다중 파일 변경이다.

특징:

- 요구사항과 기존 pattern이 비교적 명확
- 영향 범위가 한 domain 또는 bounded component 안에 있음
- 자동 test로 주요 behavior를 검증 가능
- rollback 또는 수정이 현실적으로 가능

필수:

- lightweight plan
- 관련 project context와 primary playbook
- behavior test 또는 명시적 verification
- deterministic verification 통과
- full engineering review gate

대표 예:

- 기존 endpoint의 bounded feature 추가
- 재현 가능한 lifecycle leak 수정
- behavior-preserving service method refactor
- 관련 unit/integration test 추가

## 6. S2 — Complex / High Risk

다음 중 하나가 있으면 기본적으로 S2다.

- architecture boundary 또는 dependency direction 변경
- public API/event/schema/config compatibility 변경
- database migration, backfill, 데이터 삭제·재해석
- 인증, 인가, 비밀, 개인정보, 결제
- concurrency, distributed ordering, retry/idempotency
- deployment topology, rollback 또는 disaster recovery 영향
- 여러 domain/service에 걸친 coupled change
- 자동 검증이 약한 상태의 큰 behavior 변경

필수:

- versioned ExecPlan
- 관련 raw requirement와 canonical architecture/constraints 확인
- 대안, migration, rollback과 observability 계획
- 단계별 작은 change decomposition
- architecture review와 engineering review
- 판단이 필요한 지점의 명시적 승인

## 7. Classification Procedure

1. primary task type을 정한다.
2. 3장의 10개 dimension을 평가한다.
3. 기본 tier와 tier를 올린 trigger를 기록한다.
4. 현재 verification strength가 약하면 한 단계 올린다.
5. task 중 scope가 커지면 즉시 재분류한다.
6. tier를 낮출 때는 새로운 evidence를 기록한다.

권장 기록:

```yaml
tier: S2
high_dimensions:
  - contract_compatibility
  - reversibility
mitigations:
  - backward-compatible reader before writer migration
  - rollback script tested on snapshot
evidence:
  - .engineering/project/ARCHITECTURE.md
  - tests/contracts/...
```

## 8. Tier Escalation Triggers

작업 중 다음을 발견하면 멈춰서 plan과 tier를 갱신한다.

- 계획하지 않은 schema/contract 변경
- 새로운 외부 dependency 또는 service 필요
- 현재 test가 behavior를 보호하지 못함
- 실제 변경 파일/모듈이 예상보다 크게 증가
- 데이터 정정 또는 manual operation 필요
- canonical docs와 code가 충돌

## 9. Tier Does Not Mean

- S0는 test와 review가 필요 없다는 뜻이 아니다.
- S2는 반드시 거대한 PR 하나로 구현한다는 뜻이 아니다. 오히려 작은 단계로 나눈다.
- 긴 diff가 항상 S2인 것도, 짧은 diff가 항상 S0인 것도 아니다.
- 모델 confidence는 risk tier를 낮추는 evidence가 아니다.
