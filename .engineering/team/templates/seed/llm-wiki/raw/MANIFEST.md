# Raw Source Manifest

`raw/`의 모든 파일을 등록한다. 규칙은 `.engineering/team/WIKI.md` 2절에 있다. 기존 행은 지우지 않는다. 정정은 새 파일과 새 행으로 추가하고 이전 행의 status를 `superseded`로 바꾼다. sha256은 `harness.py lint`가 미등록 파일에 대해 출력한다.

<!-- 행 예: | SRC-2026-001 | 2026-01-15-payment-requirements.md | URL 또는 문서 출처 | 2026-01-15 | <sha256> | active | -->

| ID | path | origin | captured | sha256 | status |
|---|---|---|---|---|---|
