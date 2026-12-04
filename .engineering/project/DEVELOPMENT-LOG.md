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

## [DEV-20261204-001] Harness를 핵심만 남기고 재구성 (0.8.0-rc.1)

- date: 2026-12-04 KST
- type: architecture
- risk: S2
- review: self, engineering, architecture
- version: 0.7.0-rc.1 → 0.8.0-rc.1
- component: 저장소 전체 (team 문서, install/update/lint, template, CI, README)
- why: team 문서가 30여 개 약 125KB로 불어나 S1 작업 한 번의 읽기 비용이 컸고, 같은 규칙이 playbook·standard·adapter에 반복됐다. 설치본 사본 60여 개가 저장소에 중복 커밋돼 있었고, lint는 설치된 프로젝트에서 단독 실행이 불가능했으며 E+/risk 검사를 우회할 수 있었다.
- what: team 문서를 `HARNESS.md`, `REVIEW.md`, `WIKI.md`로 통합. `scripts/install`, `scripts/update`, `scripts/lint-harness`를 `.engineering/team/harness.py` 하나로 통합(Bash·Perl 의존 제거, snapshot에 포함). 중앙 저장소를 기준 설치본으로 바꿔 사본 제거. Wiki를 flat page로 단순화하고 orphan·sources·raw sha256 검사 추가. `refs` 기호 줄을 `review:`로 대체(옛 `E+`는 계속 인정). root adapter 변조 검사, downgrade 거부 추가. 프로젝트 소유 경로와 파일명은 유지해 기존 설치는 install 한 번으로 올라온다. 삭제: maintenance 3종(HARNESS.md 10절로 축소), `OTHER-AGENT` adapter, `SOURCES.md`(README 1절로 축소), `--keep-adapters`·`--overwrite-adapters` flag, Markdown fence 검사, 7z 아카이브.
- verify: `python .engineering/team/harness.py lint` → passed. `python tests/test_harness.py` → passed (Windows 11, Python 3.14.0). 0.7.0-rc.1의 `scripts/install`로 만든 임시 프로젝트에 새 install 실행 후 설치본의 `harness.py lint --allow-placeholders` → passed (옛 문서 링크 warning 2건, 의도된 동작). macOS·Linux → not_run (CI matrix에 추가했으나 push 전이라 실행되지 않음).
- links: TS-20261204-001
- follow-up: S2인데 구현 전에 ExecPlan을 쓰지 않았다(사용자 요청으로 한 세션에 진행, 계획 대신 이 항목과 VERSION.md의 migration 절로 대체). 줄인 문서에서 에이전트 준수율이 유지되는지는 실제 프로젝트 pilot으로 확인해야 한다. 실제 pilot 프로젝트의 업그레이드는 아직 하지 않았다.

## [DEV-20261204-002] sample project pilot에서 드러난 Harness 공백 보완 (0.8.0-rc.2)

- date: 2026-12-04
- type: tooling
- risk: S1
- review: self, engineering
- version: 0.8.0-rc.1 → 0.8.0-rc.2
- component: `.engineering/team/` (AGENTS adapter, HARNESS, WIKI, harness.py check_wiki, templates), tests, README
- why: fresh agent로 sample project를 돌린 결과 S0 작업이 기록 여부를 알려고 HARNESS.md를 열어야 했고, 달성 불가능한 목표에서 check를 통과시키려 contract를 깨는 경로가 열려 있었으며, S2 정의가 호환되는 추가까지 포함했다. lint는 page를 뒷받침하지 않는 `sources`를 통과시켰고 COMMANDS·EXEC-PLAN·TECH-DEBT template에 자기모순과 표 깨짐이 있었다.
- what: `AGENTS.md`에 DEV/TS 기록 기준 요약, 달성 불가 시 즉시 `blocked`, S2를 기존 contract 변경·제거로 한정. HARNESS 2·3·4·5·7·8절, WIKI 2·3·5·6절 보강. `check_wiki`가 `sources`의 `SRC-…`(MANIFEST 등록, HTML comment 제외)와 `code:`/`doc:` 경로 존재를 검사(`source_ids:` 계속 인정). COMMANDS(UNVERIFIED 문장 제거, 없는 단계는 "없음"), DEVELOPMENT-LOG(date 형식), EXEC-PLAN(안내를 comment로, 선택 절 표시), TECH-DEBT·MANIFEST(예시 comment를 표 위로), `last_verified` 의미 주석. 이 저장소의 `plans/TECH-DEBT.md`, `llm-wiki/raw/MANIFEST.md`를 template과 동기화.
- verify: `python .engineering/team/harness.py lint` → passed. `python tests/test_harness.py` → passed (Windows 11). 새 lint 검사 2개는 각각 실패 사례 test가 있다. macOS·Linux → not_run (push 전).
- links: none
- follow-up: `code:`/`doc:` 경로 검사는 존재만 본다. 경로가 주장을 실제로 뒷받침하는지는 여전히 의미 검사(WIKI.md 6절)다. 이미 설치된 프로젝트의 TECH-DEBT·MANIFEST 표는 install이 덮어쓰지 않으므로 수동으로 예시 comment를 옮겨야 한다.
