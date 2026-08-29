# Code Hygiene and Entropy Control

## 1. 목적

에이전트와 사람이 기존의 불균일하거나 나쁜 패턴을 반복해 architecture와 code quality가 서서히 drift하는 문제를 지속적으로 줄인다.

이 작업은 제품 feature delivery, Wiki lint 또는 단순 문서 정리와 분리한다.

## 2. Golden Principles

프로젝트별 원칙은 canonical architecture/conventions와 기계적 enforcement에 둔다. 일반적인 검사 관점:

- shared invariant는 검증된 공통 owner에서 관리
- trust boundary에서 data shape validation
- explicit dependency와 typed/stable contract
- lifecycle owner와 cleanup 경로 명확화
- structured/consistent error와 observability
- 작은 cohesive module과 제한된 dependency direction
- duplicated local workaround보다 검증된 shared utility

프로젝트에서 정하지 않은 구체 implementation을 이 문서가 임의로 강제하지 않는다.

## 3. Signals

- 동일 helper/validation/error mapping 반복
- Controller/UI 등 잘못된 layer의 domain/persistence logic
- forbidden cross-domain dependency 또는 circular dependency
- 파일/함수 크기와 branch complexity 증가
- untyped/unchecked data traversal
- 임시 flag/fallback/deprecated path의 영구화
- copy-pasted test fixture와 mock drift
- TODO/FIXME에 owner/context 없음
- 반복 incident/review finding
- quality score 또는 coverage의 지속 하락

## 4. Workflow

1. deterministic metric/lint와 review evidence로 candidate를 수집한다.
2. 실제 code-health impact와 반복성을 확인한다.
3. false positive와 단순 style preference를 제거한다.
4. 작은 self-contained cleanup change로 나눈다.
5. behavior preservation test를 먼저 확인한다.
6. 높은 leverage invariant는 structural test/lint로 승격한다.
7. 각 cleanup 후 관련 verification과 engineering review를 수행한다.
8. TECH-DEBT와 quality tracking을 갱신한다.

## 5. Prioritization

우선순위가 높은 항목:

- correctness/security incident를 반복 유발
- agent가 복제하기 쉬운 잘못된 canonical-looking pattern
- architecture boundary를 약화
- 여러 feature의 변경 비용을 지속 증가
- 기계적으로 안전하게 탐지·수정 가능

개인적 style 차이와 현재 변경 비용이 이득보다 큰 cleanup은 낮은 우선순위다.

## 6. Change Policy

- feature/bugfix PR에 대규모 hygiene를 섞지 않는다.
- 하나의 cleanup은 하나의 pattern 또는 boundary를 목표로 한다.
- behavior change가 발견되면 별도 task로 재분류한다.
- auto-fix는 deterministic하고 diff가 review 가능해야 한다.
- 생성된 PR은 작은 시간 안에 목적과 안전성을 이해할 수 있어야 한다.

## 7. Enforcement Promotion

finding이 반복되면 다음을 선택한다.

- type/schema constraint
- custom lint와 actionable error message
- structural/architecture test
- shared helper/API
- code generator/template
- canonical convention

오류 메시지는 금지 사실뿐 아니라 올바른 대안과 관련 문서 위치를 제공한다.

## 8. Completion Gate

- 구체적 entropy signal이 감소했다.
- behavior가 보존되었다.
- cleanup diff가 독립적이고 review 가능하다.
- 새 abstraction이 실제 중복/복잡도를 줄였다.
- 재발 방지 control이 가능한 범위에서 추가되었다.
- 관련 test/lint/build가 통과했다.

## 9. Cadence

초기 권장: 주 1회 small-batch scan과 월별 trend review. 큰 “정리 주간”보다 지속적인 작은 상환을 선호한다.

## 10. Anti-patterns

- “AI-generated”라는 이유만으로 근거 없이 rewrite
- formatter/style churn을 hygiene 성과로 계산
- test 없이 broad refactor 자동 병합
- current task와 무관한 cleanup을 opportunistically 포함
- lint rule만 추가하고 기존 violation migration 계획 없음
- 모든 duplicate를 추상화해 오히려 coupling 증가
