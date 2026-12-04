# Development Log

완료된 변경의 이유와 검증 결과를 날짜순으로 누적한다. Git은 무엇이 바뀌었는지를, 이 문서는 왜 바꿨고 무엇으로 확인했는지를 남긴다. 기록 조건과 규칙은 `.engineering/team/HARNESS.md` 7.2절에 있다. 새 항목은 맨 아래에 추가하고, 같은 작업의 작은 후속 수정은 기존 항목에 덧붙인다.

`risk`와 `review`는 lint가 검사한다. `risk`는 `S0`, `S1`, `S2` 중 정확히 하나를 쓰고, `review`에는 실제로 적용한 리뷰만 쓴다. S1/S2 항목에 `engineering`이 없으면 error다.

## 항목 형식

````markdown
## [DEV-YYYYMMDD-NNN] 사람이 이해하기 쉬운 변경 제목

- date: YYYY-MM-DD
- type: feature | bugfix | refactor | architecture | test | docs | tooling
- risk: S1
- review: self, engineering
- version: before → after | unversioned
- component: 찾기 쉬운 영역 이름
- why: 사용자 문제 또는 변경 목적
- what: 달라진 동작 또는 보존한 동작. 호환성·migration 영향
- verify: `정확한 명령` → passed | failed | not_run (이유)
- links: TS-…, plan, issue, PR | none
- follow-up: 남은 위험과 후속 작업 | none
````

## 기록

<!-- 새 항목은 이 아래에 추가한다. -->
