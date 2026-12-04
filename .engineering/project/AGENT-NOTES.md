# Agent Notes

이 저장소는 중앙 Harness 자체다. 일반 프로젝트와 다른 점만 적는다.

## Rules

- `.engineering/team/`은 이 저장소에서는 **편집 대상인 원본**이다 ("read-only" 규칙은 설치된 프로젝트에 해당한다).
- `.engineering/team/adapters/`를 고치면 root `AGENTS.md`, `CLAUDE.md`에 같은 내용을 복사한다. lint가 불일치를 잡는다.
- team 문서에 규칙을 더하기 전에 그것을 lint나 test로 강제할 수 있는지 먼저 본다. 문서는 늘리는 것보다 줄이는 쪽을 선호한다.
- 변경 후에는 `python .engineering/team/harness.py lint`와 `python tests/test_harness.py`를 둘 다 실행한다.
