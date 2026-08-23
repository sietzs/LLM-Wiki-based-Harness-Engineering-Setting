---
document_type: exec-plan
status: draft
risk_tier: S2
owner: "{{REQUIRED: responsible person/role}}"
reviewers:
  - "{{REQUIRED}}"
created: "{{YYYY-MM-DD}}"
updated: "{{YYYY-MM-DD}}"
---

# ExecPlan: {{Outcome-oriented title}}

## 1. Outcome

사용자 또는 시스템 관점에서 완료 후 무엇이 참이어야 하는지 작성한다.

```text
{{REQUIRED: observable outcome, not implementation activity}}
```

## 2. Context and Motivation

현재 문제, 영향과 지금 해결해야 하는 이유를 기술적 evidence에 연결한다.

- problem/evidence: {{links, reproduction, metrics, approved requirement}}
- affected users/systems: {{scope}}
- current workaround: {{if any}}

## 3. Scope

### In Scope

- {{REQUIRED}}

### Out of Scope

- {{REQUIRED}}

### Behavior and Contracts to Preserve

- {{REQUIRED}}

## 4. Authority and Source Material

| 자료 | authority/type | relevant claim | version/date |
|---|---|---|---|
| {{project doc/raw/code/test}} | {{authority}} | {{claim}} | {{version}} |

충돌이 있으면 해결 상태와 `core/AUTHORITY.md` 적용 결과를 기록한다.

## 5. Current-state Evidence

- code paths/components: {{paths}}
- current data/control flow: {{description/diagram}}
- tests/commands run: {{exact evidence}}
- known gaps/uncertainty: {{items}}

구현 전 조사 결과를 사후 추측처럼 작성하지 않는다.

## 6. Proposed Design

### Responsibilities and Boundaries

| component/layer | responsibility | dependencies | invariant |
|---|---|---|---|
| {{component}} | {{responsibility}} | {{allowed dependencies}} | {{rule}} |

### Data and Contracts

- inputs/validation: {{details}}
- state/persistence: {{details}}
- outputs/errors: {{details}}
- public/event/schema compatibility: {{details}}

### Failure, Lifecycle and Operations

- timeout/retry/idempotency: {{details}}
- startup/shutdown/cleanup: {{details}}
- concurrency/order: {{details}}
- logging/metrics/tracing: {{details}}

## 7. Alternatives and Decisions

| option | benefits | costs/risks | decision |
|---|---|---|---|
| smallest local change | {{analysis}} | {{analysis}} | accept/reject |
| proposed design | {{analysis}} | {{analysis}} | accept/reject |
| no change/defer | {{analysis}} | {{analysis}} | accept/reject |

선택 이유는 개인 선호보다 요구사항, 제약과 evidence에 연결한다.

## 8. Implementation Plan

동시에 한 단계만 `in_progress`로 둔다.

| # | status | self-contained step | completion evidence | rollback boundary |
|---|---|---|---|---|
| 1 | pending | {{protect current behavior / prerequisite}} | {{test/artifact}} | {{boundary}} |
| 2 | pending | {{compatible implementation slice}} | {{test/artifact}} | {{boundary}} |
| 3 | pending | {{migration/consumer slice}} | {{test/artifact}} | {{boundary}} |
| 4 | pending | {{cleanup after evidence}} | {{test/artifact}} | {{boundary}} |

## 9. Migration and Compatibility

- old/new mixed state: {{behavior}}
- data migration/backfill: {{steps}}
- consumer rollout order: {{order}}
- deprecated path removal condition: {{evidence/date/owner}}
- production approval points: {{decisions}}

N/A라면 왜 해당되지 않는지 쓴다.

## 10. Verification Matrix

| requirement/risk | verification level | exact command/procedure | expected evidence | status |
|---|---|---|---|---|
| {{behavior}} | unit/integration/contract/e2e | {{COMMANDS entry}} | {{assertion/artifact}} | pending |
| {{migration risk}} | migration/rollback | {{procedure}} | {{evidence}} | pending |
| {{operational risk}} | log/metric/trace | {{procedure}} | {{signal}} | pending |

## 11. Rollout, Rollback and Recovery

- rollout stages and gates: {{details}}
- rollback trigger: {{observable condition}}
- rollback procedure: {{tested steps}}
- irreversible steps: {{items and approval}}
- backup/recovery validation: {{evidence}}

`git revert`만으로 data/external effect가 복구되는지 별도로 확인한다.

## 12. Progress Log

append-only로 갱신한다.

```text
{{YYYY-MM-DD}} — Plan created; current-state evidence gathered: ...
```

## 13. Decision Log

| date | decision/change | evidence/reason | approver/owner | consequences |
|---|---|---|---|---|
| {{date}} | {{decision}} | {{reason}} | {{owner}} | {{impact}} |

계획 변경을 조용히 덮어쓰지 않는다.

## 14. Risks and Open Questions

| item | type | likelihood/impact | mitigation/evidence | owner | status |
|---|---|---|---|---|---|
| {{risk/question}} | risk/decision | {{assessment}} | {{action}} | {{owner}} | open |

## 15. Completion Evidence

완료 시 실제 결과로 교체한다.

- outcome achieved: {{evidence}}
- commands actually run: {{exact commands/results}}
- review status: {{blockers resolved}}
- migration/rollback evidence: {{artifacts}}
- docs updated: {{paths}}
- remaining limitations: {{items}}
- knowledge promotion decision: {{canonical/wiki/debt/none}}

## 16. Archival Gate

- [ ] outcome과 acceptance criteria가 evidence로 충족됨
- [ ] 모든 필수 implementation step 완료
- [ ] required verification 통과 또는 승인된 예외
- [ ] architecture/engineering review blocker 없음
- [ ] rollout/rollback 결과 기록
- [ ] 남은 항목이 TECH-DEBT 또는 후속 task로 이동
- [ ] durable knowledge promotion 판정 완료
- [ ] `active/`에서 `completed/`로 이동 가능
