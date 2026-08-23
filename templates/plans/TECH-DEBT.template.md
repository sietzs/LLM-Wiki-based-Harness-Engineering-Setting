---
document_type: tech-debt-register
owner: "{{REQUIRED: team or role}}"
last_reviewed: "{{YYYY-MM-DD}}"
---

# Technical Debt Register

## 1. 목적

현재 task 범위에 섞지 않아야 하지만 미래 correctness, delivery 또는 maintainability 비용을 만드는 확인된 기술 부채를 추적한다. 일반적인 wish list나 근거 없는 rewrite 제안을 저장하지 않는다.

## 2. Entry Criteria

항목은 다음 중 하나 이상의 evidence를 가져야 한다.

- 반복 defect/incident/review finding
- architecture boundary 또는 canonical convention drift
- measurable build/test/performance/operational cost
- unsupported/deprecated dependency 또는 contract
- 현재 change를 반복해서 어렵게 만드는 coupling/duplication

## 3. Active Debt

### DEBT-{{NNN}} — {{Short outcome-oriented title}}

```yaml
status: proposed|confirmed|planned|in_progress|resolved|accepted
category: correctness|security|architecture|test|operations|dependency|documentation
scope:
  - <paths/components>
evidence:
  - <incident/test/metric/code/review>
impact: <current and compounding cost>
risk_if_ignored: <specific consequence>
suggested_boundary: <smallest useful change>
owner: <role/team>
target_review: <date>
related_plan: <link or null>
```

#### Context

{{왜 현재 task에 섞지 않았는지와 관련 system context}}

#### Resolution Evidence

미해결 상태에서는 비워 둔다. resolved 처리 시 code/test/lint/doc와 verification을 기록한다.

---

항목별로 위 형식을 반복한다.

## 4. Accepted Debt

해결하지 않기로 판단한 항목도 삭제하지 않고 decision, owner, review date와 replacement control을 기록한다.

| ID | accepted reason | approved by | replacement control | review date |
|---|---|---|---|---|
| {{ID}} | {{evidence-based reason}} | {{authority}} | {{control}} | {{date}} |

## 5. Resolved Debt

| ID | resolution | verification | resolved date | durable control |
|---|---|---|---|---|
| {{ID}} | {{change/plan}} | {{commands/evidence}} | {{date}} | {{lint/test/doc/tool}} |

## 6. Review Cadence

정기 review에서 확인:

- evidence와 영향이 여전히 유효한가?
- 반복 비용 또는 risk가 증가했는가?
- 작은 safe slice로 해결할 수 있는가?
- 이미 수정되었지만 register가 stale한가?
- 반복 항목을 lint/test/tool로 승격할 수 있는가?

우선순위는 오래된 순서가 아니라 correctness/security risk와 compounding cost로 정한다.

## 7. Prohibited Entries

- “코드가 마음에 들지 않음”
- source/evidence 없는 전면 rewrite
- owner와 scope가 없는 TODO dump
- 이미 승인된 feature backlog
- 현재 plan의 필수 미완료 항목을 완료처럼 보이게 옮긴 것
