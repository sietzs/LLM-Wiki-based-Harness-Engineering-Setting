# Troubleshooting

재현과 진단에 비용이 들었거나 다시 일어날 수 있는 기술 문제의 기록이다. 기록 조건과 규칙은 `.engineering/team/HARNESS.md` 7.1절에 있다. 새 항목을 만들기 전에 error signature와 component로 이 문서를 검색하고, 같은 원인이면 기존 항목을 갱신한다. 새 항목은 맨 아래에 추가한다.

## 항목 형식

````markdown
## [TS-YYYYMMDD-NNN] 증상이 드러나는 제목

- status: investigating | mitigated | monitoring | resolved | blocked
- component: repository-relative path 또는 module
- environment: local | ci | staging | production
- signature: 검색 가능한 핵심 오류 문구 (secret와 변하는 값 제거)
- 무엇을: 기대와 달랐던 증상과 영향
- 언제·어디서: 발생 조건과 탐지 시점
- 왜: 확인된 근본 원인. 미확정이면 "가설: …" 또는 "조사 중"
- 어떻게: 해결 또는 workaround
- 검증: 실제 실행한 명령과 결과
- 재발 방지: 추가한 test·lint·문서. 없으면 "없음"
- links: DEV-…, issue, PR | none

### 진단 기록

- YYYY-MM-DD — 가설, 실행한 명령·실험, 관찰, 결론
````

## 기록

<!-- 새 항목은 이 아래에 추가한다. -->

## [TS-20261204-001] Windows에서 lint 스크립트 직접 실행과 회귀 테스트가 실패

- status: resolved
- component: `scripts/lint-harness`, `tests/test-harness.sh` (0.7), `.engineering/team/harness.py` (0.8)
- environment: local (Windows 11, Git Bash, Python 3.14.0)
- signature: `Python` 한 단어만 출력되고 exit code 49
- 무엇을: 0.7의 `tests/test-harness.sh`가 첫 lint 호출에서 exit 49로 끝났다. `./scripts/lint-harness` 직접 실행도 같은 증상이었다.
- 언제·어디서: 2026-12-04, Windows에서 스크립트를 shebang(`#!/usr/bin/env python3`)으로 실행할 때
- 왜: Windows의 `python3`가 실제 인터프리터가 아니라 `WindowsApps`의 Microsoft Store stub으로 잡힌다. `python scripts/lint-harness`로 실행하면 통과했다.
- 어떻게: 0.8에서 Bash 스크립트를 없애고 `python <script>` 형태로만 실행하도록 바꿨다. 테스트는 `sys.executable`로 도구를 호출한다.
- 검증: `python tests/test_harness.py` → passed (Windows 11)
- 재발 방지: CI matrix에 `windows-latest` 추가. `COMMANDS.md`의 알려진 제한에 기록.
- links: DEV-20261204-001

### 진단 기록

- 2026-12-04 — `bash tests/test-harness.sh` 출력이 `Python`뿐이고 rc=49. `which python3` → `…/WindowsApps/python3`. `python scripts/lint-harness`는 PASS → shebang 경로 문제로 확정.
