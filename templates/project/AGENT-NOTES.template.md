---
document_type: project-canonical
owner: "project"
last_verified: "installed"
verification_source:
  - "project decision"
---

# Project Agent Notes

## 1. 목적

**공통 Harness 규칙에 없는, 이 프로젝트에서만 AI가 지켜야 할 커스텀 규칙**을 기록한다.

- 이 파일은 프로젝트 소유다. `scripts/update`가 절대 덮어쓰지 않는다.
- 반대로 root `AGENTS.md`와 `CLAUDE.md`는 중앙 소유라서 update가 교체한다. **거기에 직접 쓴 내용은 다음 update에서 사라진다.** 프로젝트 고유 지침은 반드시 이 파일에 쓴다.
- 팀 공통으로 승격할 가치가 있는 규칙은 중앙 Harness 변경으로 제안한다.

## 2. 작성 규칙

- 규칙은 짧은 명령형 한 줄로 쓴다. 배경 설명이 필요하면 근거 문서를 링크한다.
- canonical 문서(STACK, ARCHITECTURE, CONVENTIONS, COMMANDS, CONSTRAINTS)에 속하는 사실은 여기 두지 않고 해당 문서에 쓴다.
- 기한이나 조건이 있는 규칙은 만료 시점을 함께 적고, 지난 규칙은 삭제한다.

## 3. Custom Rules

<!-- 예시:
- 배포 전 반드시 `./scripts/preflight`를 실행한다.
- `legacy/` 폴더는 리팩터링하지 않는다 (2026-09 폐기 예정).
-->

- 없음

## 4. Tool-specific Notes

특정 도구(Claude Code, Codex 등)에서만 다르게 동작해야 하는 내용만 적는다.

- 없음
