---
id: "{{REQUIRED: stable-kebab-case-id}}"
page_type: "{{architecture|component|decision|concept|incident|constraint|pattern}}"
title: "{{REQUIRED: human-readable title}}"
status: candidate
created: "{{YYYY-MM-DD}}"
updated: "{{YYYY-MM-DD}}"
owners:
  - "{{REQUIRED: role/team}}"
tags: []
source_ids: []
---

# {{Title}}

## Summary

{{현재 이해, scope와 status를 2~5문장으로 작성한다. Source가 말하는 범위를 넓히지 않는다.}}

## {{Page-type Required Section 1}}

{{`schema/PAGE-TYPES.md`에서 선택한 page type의 필수 section으로 교체한다.}}

## {{Page-type Required Section 2}}

{{Source-backed synthesis. 중요한 claim 바로 뒤에 provenance footnote를 둔다.}}

## Evidence and Provenance

| Claim/topic | Source | Scope/version | Verification status |
|---|---|---|---|
| {{claim}} | {{SRC ID, canonical doc, code symbol, or execution}} | {{scope}} | candidate/verified |

Footnote example:

```markdown
중요한 claim.[^evidence-id]

[^evidence-id]: Raw `SRC-YYYY-NNN`, section; or Code `path#symbol`, revision; verified by exact command/date.
```

## Related Pages

- [{{Related page}}]({{relative-path}}) — {{relationship, not just “related”}}

## Open Questions or Freshness Risks

- {{unresolved question, contradiction, changing code/source, or none}}

## Page Review Checklist

- [ ] page type/path와 stable ID가 일치한다.
- [ ] summary가 fact/inference/status를 구분한다.
- [ ] 중요한 claim에 primary evidence provenance가 있다.
- [ ] canonical rule을 override하지 않는다.
- [ ] related link가 실제 관계를 설명한다.
- [ ] index entry와 log entry가 같은 change에 있다.
- [ ] schema/link/provenance lint를 통과했다.
