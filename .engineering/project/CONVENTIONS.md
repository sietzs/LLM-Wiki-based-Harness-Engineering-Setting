---
last_verified: "2026-12-04"
---

# Conventions

| 주제 | 규칙 | 본보기 |
|---|---|---|
| 문서 언어 | team 문서와 template은 한국어 본문 + 영어 기술 용어. `AGENTS.md`는 영어 | `.engineering/team/HARNESS.md` |
| 문서 분량 | 에이전트가 이미 아는 일반론은 쓰지 않는다. 이 Harness가 요구하는 것만 쓴다. 같은 규칙을 두 문서에 쓰지 않고 가리킨다 | `.engineering/team/REVIEW.md` |
| 강제 수준 | 생략할 수 없는 것만 **MUST**로 표시 | `.engineering/team/HARNESS.md` |
| Template의 경로 언급 | 상대 링크 대신 설치 후 경로를 code span으로 | `.engineering/team/templates/seed/project/TROUBLESHOOTING.md` |
| Placeholder | 이중 중괄호로 감싼 설명. lint가 `.engineering/project/`에서 검사한다 | `.engineering/team/templates/seed/project/COMMANDS.md` |
| Python | 표준 라이브러리만. 파일 I/O는 `encoding="utf-8"` 명시. 출력 메시지는 영어, stdout/stderr는 UTF-8로 고정 | `.engineering/team/harness.py` |
| Lint 규칙 추가 | `check_*` 함수 하나 + `tests/test_harness.py`에 실패 사례 하나 | `check_wiki` |
| Test | framework 없이 assert. 임시 디렉터리에 실제로 설치해 검증 | `tests/test_harness.py` |

## 의도적 예외

없음
