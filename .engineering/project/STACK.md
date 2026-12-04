---
last_verified: "2026-12-04"
---

# Stack

| 영역 | 기술 | 지원 version | 근거 (파일·CI) |
|---|---|---|---|
| Language/runtime | Python (표준 라이브러리만) | 3.9+ 문법 (`from __future__ import annotations`). 로컬 3.14.0에서 확인, CI는 `3.x` | `.engineering/team/harness.py`, `.github/workflows/harness-ci.yml` |
| Framework | 없음 | - | - |
| Data/infra | 없음 (파일 트리가 전부) | - | - |
| Test | assert 기반 단일 스크립트 | - | `tests/test_harness.py` |

문서는 Markdown이다. build 산출물과 외부 dependency가 없다.

## 지원 환경

- Local: Windows 11(Git Bash, PowerShell)에서 확인. macOS와 Linux는 CI로만 확인한다.
- CI: GitHub Actions `ubuntu-latest`, `windows-latest`, `macos-latest`.

## 외부 서비스

없음. `harness.py install`이 `git rev-parse HEAD`를 한 번 호출하며, 실패하면 revision을 `unknown`으로 기록한다.
