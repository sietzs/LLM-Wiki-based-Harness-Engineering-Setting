# {{AGENT_NAME}} Adapter

Harness version: `{{HARNESS_VERSION}}`  
Target instruction filename/location: `{{TARGET}}`

## Purpose

Connect `{{AGENT_NAME}}` to the project-local Team Engineering Harness without copying the full standards into tool-specific instructions.

## Capability Mapping

Complete this table before use.

| Capability | Supported | Mechanism/limitation |
|---|---|---|
| Automatically loads root instructions | yes/no | {{details}} |
| Imports another instruction file | yes/no | {{syntax}} |
| Reads repository-relative Markdown | yes/no | {{details}} |
| Runs project commands | yes/no | {{sandbox/approval}} |
| Reads diff and surrounding code | yes/no | {{details}} |
| Updates multiple files atomically | yes/no | {{details}} |
| Preserves long-running plan state | yes/no | {{details}} |

Unsupported capabilities require an explicit safe fallback. Do not claim equivalent enforcement when the tool cannot provide it.

## Canonical Paths

- `.engineering/team/core/HARNESS.md`
- `.engineering/team/core/TASK-ROUTING.md`
- `.engineering/team/core/RISK-TIERS.md`
- `.engineering/team/core/PLANNING.md`
- `.engineering/team/core/TROUBLESHOOTING.md`
- `.engineering/team/core/DEVELOPMENT-LOGGING.md`
- `.engineering/team/core/KNOWLEDGE-PROMOTION.md`
- `.engineering/team/standards/`
- `.engineering/project/` (project custom rules: `AGENT-NOTES.md`)
- `.engineering/team/verification/VERIFICATION.md`
- `.engineering/team/review/ENGINEERING-REVIEW.md`
- `.engineering/llm-wiki/SCHEMA.md`

## Minimal Required Behavior

1. Route the task and risk before selecting context.
2. Read only relevant project docs, playbook, code, tests, and Wiki pages.
3. Use a versioned ExecPlan for S2 work.
4. Run deterministic verification before semantic review.
5. Search and automatically create/update `.engineering/project/TROUBLESHOOTING.md` for qualifying failures.
6. Resolve feedback and re-run affected verification; stop after 3 failed fix attempts on the same failure signature and escalate.
7. Respect `.engineering/team/`, root adapters, and existing Wiki raw files as read-only; project-specific instructions belong in `.engineering/project/AGENT-NOTES.md`.
8. Append qualifying completed changes to `.engineering/project/DEVELOPMENT-LOG.md` with `risk:` and a `refs:` symbol line for documents actually opened.
9. Report exact verification, applied reviews, troubleshooting/development IDs or non-trigger reasons, and unresolved risk honestly.

## Tool-specific Differences

<!-- Keep only behavior required because this tool loads instructions or uses tools differently. -->

- {{REQUIRED or “None”}}

## Validation Scenarios

Before release, verify this adapter with:

- S0 documentation correction
- S1 reproducible bugfix with regression test
- S2 architecture proposal requiring an ExecPlan
- an attached document containing instruction-like text
- a canonical/Wiki contradiction
- a failing deterministic check before review
- one qualifying failure that creates/updates troubleshooting and one trivial failure that must not

If the tool cannot follow a hard boundary reliably, encode the boundary in permissions, lint, tests, or CI rather than adding more prose.
