@AGENTS.md

# Claude Code Adapter

The imported `AGENTS.md` and repository `.engineering/` documents are the canonical Harness instructions. This file contains Claude Code-specific differences only.

## Claude-specific Rules

- Resolve all referenced paths relative to the project repository root.
- Use the imported routing and risk rules before loading task-specific files.
- Do not duplicate the full Harness, standards, playbooks, or Wiki schema in `CLAUDE.md`.
- If an `@` import cannot be resolved, stop treating this file as complete and read the project root `AGENTS.md` directly.
- Tool capabilities do not weaken repository permissions, raw-source immutability, deterministic verification, or review gates.

## Project-specific Claude Notes

<!-- Add only notes that are genuinely unique to Claude Code in this project. -->

- None by default.
