---
status: in_progress
risk: S2
created: "{{YYYY-MM-DD}}"
---

# ExecPlan: {{결과 중심 제목}}

<!-- S2 작업의 계획이다. 구현 전에 쓰고 `.engineering/plans/active/<yyyy-mm-dd>-<slug>.md`에 둔다. "(해당하면)" 절은 해당하지 않으면 지운다. 완료되면 `status: completed`로 바꾸고 `plans/completed/`로 옮긴다. -->

## 1. Outcome과 Scope

- Goal: {{사용자가 관찰할 수 있는 결과}}
- In scope: {{바꾸는 것}}
- Out of scope: {{바꾸지 않는 것}}
- Behavior to preserve: {{유지할 동작과 contract}}

## 2. 현재 상태 (증거) (해당하면)

{{지금 어떻게 동작하는지와 확인한 파일·test·명령. 추측은 적지 않는다.}}

## 3. 설계와 대안 (해당하면)

| 선택지 | 장점 | 비용·위험 | 결정 |
|---|---|---|---|
| 작은 local change | | | |
| 제안안 | | | |
| 안 바꾼다 | | | |

{{선택한 설계의 경계, 의존 방향, contract 변화}}

## 4. 단계

각 단계는 build와 test가 통과하는 안전한 중간 상태로 끝난다. 한 번에 하나만 진행한다.

| # | 단계 | 완료 증거 (명령·test) | 상태 |
|---|---|---|---|
| 1 | {{현재 동작을 test로 고정}} | {{증거}} | pending |
| 2 | {{호환되는 경계 도입}} | {{증거}} | pending |
| 3 | {{호출자·데이터 이전}} | {{증거}} | pending |
| 4 | {{옛 경로 제거}} | {{증거}} | pending |

## 5. Migration과 Rollback

{{old/new가 공존하는 중간 상태, 데이터 변환, 각 단계의 rollback 방법과 그 검증. "git revert"만 적지 않는다.}}

## 6. 검증 Matrix (해당하면)

| 바뀐 동작·영역 | 검증 | 결과 |
|---|---|---|
| {{영역}} | {{명령 또는 test}} | not_run |

## 7. Log

진행과 결정을 증거와 함께 덧붙인다. 계획이 바뀌면 이유를 적는다.

- {{YYYY-MM-DD}} — {{확인한 사실 또는 결정과 이유}}

## 8. 위험과 사람의 판단이 필요한 지점 (해당하면)

- {{위험, 열린 질문, 승인이 필요한 결정}}
