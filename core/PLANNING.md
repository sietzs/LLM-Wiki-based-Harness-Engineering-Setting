# Planning Policy

## 1. 목적

계획을 대화 속 일회성 목록이 아니라 위험도에 맞는 실행·검증 계약으로 사용한다. 계획의 상세도는 작업 복잡도에 비례해야 한다.

## 2. 계획 원칙

좋은 계획은 다음 질문에 답한다.

- 어떤 observable outcome을 만들 것인가?
- 무엇은 바꾸지 않을 것인가?
- 현재 상태는 어떤 증거로 확인했는가?
- 어떤 작은 change 단위로 진행하는가?
- 각 단계가 완료되었다는 증거는 무엇인가?
- 실패하면 어디까지 rollback할 수 있는가?

파일 목록만 나열하거나 “구현하고 테스트”처럼 검증할 수 없는 계획은 충분하지 않다.

## 3. Tier별 계획

### S0

별도 plan 파일을 만들지 않는다.

최소 내부 순서:

```text
inspect source of truth → make local change → targeted check → diff review
```

### S1

작업 시작 시 3~7개의 reviewable step을 만든다. 각 step은 하나의 검증 가능한 결과를 가져야 한다.

포함 항목:

- 목표와 비범위
- 변경 대상과 보존 contract
- 구현 단계
- test/verification
- 문서 영향

세션이 길거나 handoff 가능성이 있으면 task-local Markdown plan으로 저장할 수 있다.

### S2

`.engineering/plans/active/<yyyy-mm-dd>-<slug>.md`에 versioned ExecPlan을 만든다. `templates/plans/EXEC-PLAN.template.md`를 사용한다.

MUST 포함:

- 사용자/제품 outcome
- scope와 non-goals
- current-state evidence
- architecture와 authority 자료
- decision와 alternatives
- 단계별 implementation slices
- migration/backward compatibility
- validation matrix와 observability
- rollback/recovery
- progress와 decision log
- completion evidence

## 4. Step Design

각 plan step은 다음 특성을 가져야 한다.

- 독립적으로 설명 가능
- 가능하면 독립적으로 검증 가능
- 다음 step의 전제 조건이 명확
- 관련 없는 cleanup을 포함하지 않음
- 실패 시 rollback 또는 수정 범위가 제한됨

선호 순서:

```text
protect current behavior with tests
→ introduce compatible boundary
→ migrate callers/data in bounded slices
→ remove old path after evidence
```

## 5. Plan Status

허용 상태:

- `pending`
- `in_progress`
- `completed`

동시에 하나의 implementation step만 `in_progress`로 둔다. 조사와 관찰 항목은 별도 evidence section에서 관리한다.

계획이 바뀌면 이전 내용을 조용히 덮어쓰지 않고 Decision Log에 이유를 남긴다.

## 6. Progress Update

진행 갱신에는 작업량이 아니라 증거를 기록한다.

좋음:

- “기존 실패를 `XTest`에서 재현했고 수정 전 실패 output을 기록함”
- “새 reader가 old/new schema fixture를 모두 통과함”

나쁨:

- “거의 완료”
- “코드 작성 중”

## 7. Completion and Archival

완료 시:

1. 모든 필수 step과 completion evidence를 확인한다.
2. 남은 비필수 항목은 `.engineering/plans/TECH-DEBT.md` 또는 후속 task로 분리한다.
3. final outcome, 실제 검증과 미실행 항목을 기록한다.
4. active plan을 `completed/`로 이동한다.
5. durable knowledge가 있으면 [KNOWLEDGE-PROMOTION.md](./KNOWLEDGE-PROMOTION.md)를 적용한다.

완료되지 않은 plan을 단순히 completed 폴더로 옮기지 않는다.

## 8. Plan Review Gate

S2 구현 시작 전 확인:

- 요구사항과 implementation assumption이 분리되었는가?
- authority와 current-state evidence가 있는가?
- 작은 compatible slice로 나뉘었는가?
- data/contract/security 위험이 반영되었는가?
- test, rollout, rollback과 observability가 있는가?
- 사람의 판단이 필요한 지점이 명시되었는가?

## 9. Anti-patterns

- plan을 구현 후 사후 작성하기
- line-by-line coding instruction으로 만들어 agent 판단을 막기
- 완료 증거 없이 checkbox만 완료 처리하기
- scope 증가를 plan에 반영하지 않기
- 기술 부채를 “나중에”라고만 쓰고 owner/context 없이 버리기
- S2 전체를 한 번에 바꾸고 마지막에만 test하기
