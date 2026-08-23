# Harness Version

## Current Version

```text
0.7.0-rc.1
```

상태: **Automation release candidate**  
기준일: **2026-08-24**

이 버전은 문서·template 중심의 Harness에 자동 설치, 안전한 업데이트, 구조 검사, CI와 임시 프로젝트 회귀 테스트를 연결한 릴리스 후보다. qualifying troubleshooting뿐 아니라 완료된 개발·리팩터링의 날짜와 project version, 목적과 검증 결과를 별도 Markdown 이력으로 누적한다.

실제 제품 프로젝트에서 장기간 사용한 pilot 결과는 아직 없으므로 production-ready `1.0.0`으로 보지 않는다.

## 포함된 항목

- authority, task routing, S0/S1/S2 risk와 planning
- FEATURE, BUGFIX, REFACTOR, ARCHITECTURE, TEST, DOC playbook
- deterministic verification 뒤 semantic review와 feedback loop
- qualifying failure의 automatic troubleshooting capture
- 완료된 개발·리팩터링의 automatic development history
- 육하원칙 요약과 상세 evidence를 함께 쓰는 troubleshooting template
- 날짜, project version, behavior 영향과 verification을 쓰는 development log template
- 실제 적용한 review와 참조 문서를 기록하는 `refs` 기호 줄과 `risk` 필드 계약
- adapter에 인라인된 언어 무관 Coding Rules 13개
- 검증·리뷰 루프의 3회 재시도 상한과 escalate 계약
- Project Canonical Docs, ExecPlan과 Tech Debt template
- Raw Sources + Wiki + Schema 구조와 Ingest/Query/Lint 계약
- Codex, Claude Code 및 기타 agent adapter template
- `scripts/install`, `scripts/update`, `scripts/lint-harness`
- 임시 frontend/backend 프로젝트의 설치·업데이트·보존 회귀 테스트
- GitHub Actions workflow

## 아직 포함되지 않은 항목

- 실제 제품 프로젝트의 장기 pilot 결과
- 에이전트 세션 밖 production의 background incident monitoring
- Sentry 등 observability 또는 incident system과의 자동 연동
- 프로젝트 version의 자동 생성·bump
- Windows용 native PowerShell installer
- 실제 사용 환경의 비용·품질 지표
- 공개 배포용 license 확정

## Versioning Policy

이 Harness는 Semantic Versioning을 다음과 같이 적용한다.

- **MAJOR**: 프로젝트 migration 또는 명시적 재승인이 필요한 authority, lifecycle, directory contract의 비호환 변경
- **MINOR**: 하위 호환되는 playbook, review gate, template, lint rule, automation 또는 adapter 추가
- **PATCH**: 의미를 바꾸지 않는 설명 보정, broken link 수정과 오탈자 수정
- **draft / rc**: 실제 프로젝트 pilot과 rollout 전 단계

문구가 작아 보여도 작업 완료 조건이나 강제 수준을 바꾸면 PATCH가 아니라 MINOR 이상으로 취급한다.

## Milestones

| 버전 | 범위 | 상태 |
|---|---|---|
| `0.1.0` | Core, standards, playbooks, verification/review | 완료 |
| `0.2.0-rc.1` | Knowledge Promotion, LLM Wiki, maintenance, adapters, 수동 설치 검증 | 완료 |
| `0.2.0-rc.2` | automatic troubleshooting capture와 누적 template | 완료 |
| `0.3.0-rc.1` | install/update/lint, CI, development history, 보존 회귀 테스트 | 완료 |
| `0.4.0-rc.1` | review 적용 여부와 참조 문서의 명시적 기록 (`refs`) | 완료 |
| `0.5.0-rc.1` | refs/risk 기계 검사 lint, playbook 산출물 게이트, 사용 예시 문서 | 완료 |
| `0.6.0-rc.1` | adapter 중앙 소유 전환(`AGENT-NOTES.md` 분리), Google Engineering Practices 리뷰의 명시적 참조 강제, plan lifecycle 검사 | 완료 |
| `0.7.0-rc.1` | Coding Rules 인라인, 루프 재시도 상한, 참조 그래프 전수 점검(고아 문서 배선), README 전면 재구성 | 현재 릴리스 후보 |
| `0.7.0` | 실제 제품 pilot 결과와 발견된 migration 반영 | 예정 |
| `1.0.0` | 팀 rollout 기준, license와 운영 지표 충족 | 예정 |

## Project Version Lock

실제 프로젝트에 설치할 때 `.engineering/team/INSTALLATION.yml`에 다음 정보를 기록한다.

```yaml
harness_version: 0.7.0-rc.1
source_repository: team-engineering-harness
source_revision: <git-commit-or-local-snapshot>
installed_at: <iso-8601-timestamp>
```

설치 스크립트가 version, 원본 revision과 UTC 설치 시각을 자동으로 작성한다.

프로젝트의 `.engineering/team/`을 직접 수정하면 중앙 version과 drift한 것으로 간주한다. 프로젝트 고유 규칙과 누적 기록은 `.engineering/project/`에 둔다.

## Update Ownership

| 영역 | update 동작 |
|---|---|
| `.engineering/team/` | 중앙 release snapshot으로 교체 |
| `.engineering/project/` | 보존 |
| `TROUBLESHOOTING.md` | 보존 |
| `DEVELOPMENT-LOG.md` | 보존 |
| `.engineering/plans/` | 보존 |
| `.engineering/llm-wiki/` | 보존 |
| root `AGENTS.md`, `CLAUDE.md` | 중앙 template으로 교체 (내용 변경 시 timestamp backup; `--keep-adapters`로 이번 한 번 보류) |
| `.engineering/project/AGENT-NOTES.md` | 보존 (없으면 template 추가) |

## Release Gate

정식 버전으로 승격하려면 최소한 다음을 확인한다.

- 필수 문서, script와 directory가 모두 존재한다.
- Markdown code fence와 내부 상대 링크가 유효하다.
- 중복되거나 충돌하는 canonical 규칙이 없다.
- adapter가 100줄 이하이고 전체 표준을 복제하지 않는다.
- S0/S1/S2 task가 올바른 문서로 routing된다.
- qualifying failure와 completed change가 각각 올바른 기록으로 routing된다.
- 결정론적 검증이 의미론적 리뷰보다 먼저 실행된다.
- 설치와 업데이트가 project, troubleshooting, development history, plans와 Wiki를 보존한다.
- installed team snapshot의 version과 drift를 검사할 수 있다.
- CI에서 lint와 회귀 테스트가 실행된다.
- 실제 제품 pilot에서 발견한 위험과 migration을 release note에 반영한다.

## RC Verification Evidence

`0.7.0-rc.1`에서 추가로 확인한 항목:

- 중앙 Harness 59개 파일 전수 열람 검토 (core, standards, playbooks, review, verification, maintenance, llm-wiki schema, templates, adapters, scripts, tests, CI)
- 참조 그래프 기계 점검으로 inbound 0건 문서 2건 발견 후 배선: `standards/CHANGE-POLICY.md`(코드 playbook 4종의 Required Inputs), `maintenance/`(adapter 진입점 + README 실행 절)
- `refs` 기호에 standards·AUTHORITY·AGENT-NOTES 추가하고 lint 토큰 패턴 동기화 — "원칙을 열어라"는 지시와 기록 수단의 불일치 해소
- FEATURE playbook의 원칙 게이트 누락 보정 (playbook 6종 일관성)
- `adapters/OTHER-AGENT.template.md`를 현행 canonical path와 필수 behavior로 갱신
- adapter 95/100줄로 100줄 상한 유지
- 중앙 lint와 전체 회귀 테스트 통과

`0.6.0-rc.1`에서 확인한 항목:

- 실제 pilot에서 S2 작업 2건 연속으로 engineering review가 기록되지 않은 것을 근거로, playbook 6종·adapter·리뷰 문서 자체에 Google Engineering Practices 참조를 명시
- 완료된 plan이 `plans/active/`에 남아 있으면 lint가 경고

- update가 root adapter를 기본 교체하고 내용 동일 시 backup을 만들지 않음
- `--keep-adapters`의 보존 + version marker 동기화
- 다음 기본 update가 커스텀된 adapter를 backup 후 회수함
- update가 누락된 신규 project template(`AGENT-NOTES.md`)을 추가함
- `AGENT-NOTES.md`가 update 전후로 보존됨

**주의: update의 adapter 기본 동작이 보존→교체로 바뀌었다.** adapter에 직접 쓴 프로젝트 규칙이 있다면 update 전에 `AGENT-NOTES.md`로 옮긴다. backup은 항상 남는다.

`0.5.0-rc.1`에서 추가로 확인한 항목:

- `refs` 기호 문법과 S1+ `E+` 누락의 기계 검사 (`lint-harness`)
- 실제 pilot에서 refs가 산문으로 기록된 위반 사례를 근거로 검사 도입
- playbook 6종의 Completion Gate에 기록 산출물 요구 추가

`0.4.0-rc.1`에서 확인한 항목:

- 실제 프로젝트(fe/be 단일 저장소) pilot에서 development history와 ExecPlan, Tech Debt가 자동 기록됨
- 같은 pilot에서 S2 작업의 engineering review가 기록되지 않는 공백을 발견해 완료 조건에 반영
- adapter 73줄로 100줄 상한 유지
- 중앙 lint와 전체 회귀 테스트 통과

`0.3.0-rc.1`에서 확인한 항목:

- 53개 Markdown의 code fence 균형과 내부 상대 링크
- `AGENTS.template.md` 73줄로 100줄 상한 충족
- Bash install/update/test script 구문 검사
- 중앙 Harness lint 통과
- 임시 `frontend/` + `backend/` 프로젝트 자동 설치
- 설치 version, timestamp와 source revision manifest 생성
- unresolved project placeholder의 strict lint 실패와 초기화용 허용 모드
- update 뒤 project canonical docs 보존
- update 뒤 troubleshooting과 development history 보존
- update 뒤 plan, Wiki와 root adapter 보존
- 중앙 `.engineering/team/` drift 제거와 snapshot 교체
- 두 번째 install의 안전한 거부
- 명시적 adapter refresh의 timestamp backup
- 설치 프로젝트 strict lint 통과
- GitHub Actions에서 lint와 전체 회귀 테스트 실행하도록 구성

검증 명령:

```bash
./scripts/lint-harness
./tests/test-harness.sh
```

이 evidence는 자동 설치 구조와 프로젝트 소유 데이터 보존을 임시 저장소에서 증명한다. 실제 제품 코드에서의 troubleshooting trigger 정확도, development log의 장기 검색성, context 사용량과 팀 운영 효과는 pilot에서 추가로 검증해야 한다.
