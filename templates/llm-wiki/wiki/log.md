# Wiki Log

> Chronological append-only history. 기존 entry를 수정, 삭제 또는 재정렬하지 않는다.

## Entry Format

```markdown
## [YYYY-MM-DD] <ingest|promotion|lint|repair|status-change> | <short title>

- Actor/workflow: <agent, person, automation>
- Sources: <source IDs or evidence>
- Pages: <created/updated/status-changed pages>
- Summary: <what changed and why>
- Verification: <lint/review evidence>
- Open items: <contradictions/gaps or none>
```

---

## [2026-08-19] initialization | Empty Wiki structure created

- Actor/workflow: Harness template initialization
- Sources: none
- Pages: `index.md`, `log.md`, `_PAGE-TEMPLATE.md`
- Summary: Raw + Wiki + Schema 구조를 초기화했으며 content page는 아직 없다.
- Verification: template structure review
- Open items: project-specific schema instantiation and first approved ingest
