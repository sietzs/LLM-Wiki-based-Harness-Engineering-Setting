---
last_verified: "2026-12-04"
---

# Commands

| 목적 | 작업 디렉터리 | 명령 | 부작용 | 확인일 |
|---|---|---|---|---|
| setup | `.` | 없음 (clone만 하면 된다) | 없음 | 2026-12-04 |
| lint | `.` | `python .engineering/team/harness.py lint` | 없음 | 2026-12-04 |
| test (전체) | `.` | `python tests/test_harness.py` | OS 임시 디렉터리에 프로젝트를 만들고 끝나면 지운다 | 2026-12-04 |
| 다른 프로젝트에 설치·업데이트 | `.` | `python .engineering/team/harness.py install --project <path>` | 대상의 `.engineering/team/`과 root adapter를 교체한다 | 2026-12-04 |
| 다른 프로젝트 검사 | `.` | `python .engineering/team/harness.py lint --project <path>` | 없음 | 2026-12-04 |

format check, typecheck, build 단계는 없다(not applicable).

## 위험한 명령

`install --project <path>`는 대상 프로젝트의 `AGENTS.md`와 `CLAUDE.md`를 교체한다. 내용이 다르면 `*.harness-backup-<timestamp>`로 남긴다.

## 알려진 제한

- Windows에서 `python3`는 Microsoft Store stub일 수 있다. `python`으로 실행한다 (TS-20261204-001).
