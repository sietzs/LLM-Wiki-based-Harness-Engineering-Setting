---
last_verified: "2026-12-04"
---

# Architecture

이 저장소는 실행되는 애플리케이션이 아니라 여러 프로젝트에 설치되는 문서 계약과 그것을 검사하는 스크립트다. **이 저장소 자체가 기준 설치본**이다: `.engineering/team/`이 배포되는 원본이고, 같은 내용을 다른 위치에 복사해 두지 않는다.

## Components

| Component | 책임 | 소유 데이터/state | 위치 |
|---|---|---|---|
| Adapters | 에이전트 진입점. 매 작업에 필요한 최소 계약과 지도 | 없음 | `.engineering/team/adapters/` (root `AGENTS.md`, `CLAUDE.md`는 그 사본) |
| Team docs | lifecycle·리뷰·Wiki 계약 | 없음 | `.engineering/team/{HARNESS,REVIEW,WIKI}.md` |
| Templates | 프로젝트 소유 문서의 초기 틀과 ExecPlan 틀 | 없음 | `.engineering/team/templates/` |
| Tool | install(=update)과 lint | 대상 프로젝트의 `.engineering/` | `.engineering/team/harness.py` |
| Dogfood | 이 저장소 자신의 project 문서·plans·Wiki | 이 저장소의 기록 | `.engineering/project/`, `plans/`, `llm-wiki/` |
| Tests | install·lint의 회귀 테스트 | 임시 디렉터리 | `tests/test_harness.py` |

## 의존 방향

```text
AGENTS.md → team docs → templates
harness.py → 위 전부를 읽는다. 문서는 harness.py의 구현 세부를 전제하지 않는다.
```

| From | 허용 | 금지 | 강제 수단 |
|---|---|---|---|
| `.engineering/team/**` | team 내부 참조, 설치 후 경로(`.engineering/project/...`)의 code-span 언급 | 이 저장소의 dogfood 문서(`.engineering/project/`)로의 링크 | lint의 링크 검사 |
| templates | 설치 후 경로의 code-span 언급 | 상대 링크 (설치 전후 위치가 달라 깨진다) | lint의 링크 검사 |

## 핵심 흐름

install: `harness.py install --project P` → P가 디렉터리이고 자기 자신이 아닌지, downgrade가 아닌지 확인 → `P/.engineering/.team-new`에 snapshot 생성 → 기존 `team/`과 교체(실패하면 이전 것 복원) → root adapter 교체(내용이 다르면 timestamp backup) → `templates/seed/`에서 **없는 파일만** 추가.

lint: `harness.py lint [--project P]` → 필수 파일 → snapshot drift(다른 checkout에서 실행할 때) → adapter 변조 → 링크 → placeholder → DEV 항목의 risk·review → plan 상태 → Wiki(orphan, sources, raw hash). error가 있으면 exit 1.

## Contract

설치된 프로젝트가 의존하므로 호환성을 지켜야 한다. 바꾸면 `VERSION.md`의 정책에 따라 version을 올리고 migration을 적는다.

- 프로젝트 소유 경로와 파일명: `.engineering/project/*.md` 8종, `plans/`, `llm-wiki/raw`, `llm-wiki/wiki`
- `DEVELOPMENT-LOG.md` 항목 형식: `## [DEV-YYYYMMDD-NNN]`, `risk:`, `review:` (옛 `refs`의 `E+`도 인정)
- `harness.py`의 subcommand와 flag, exit code

## Invariant

| Invariant | 이유 | 강제 수단 |
|---|---|---|
| install은 프로젝트 소유 파일을 덮어쓰지 않는다 | 프로젝트 기록 보존 | `tests/test_harness.py` |
| root adapter는 `team/adapters/`와 같다 | 중앙 소유 | lint |
| `AGENTS.md`는 100줄 이하 | 지도이지 매뉴얼이 아니다 | lint |
| team 문서는 한 곳에만 있다 | 중복은 drift가 된다 | 저장소 구조 (사본을 두지 않음) |
