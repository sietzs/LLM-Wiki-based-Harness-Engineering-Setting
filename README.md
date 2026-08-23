# Team Engineering Harness

> 프로젝트 규칙, 검증 절차, 개발 이력을 AI 코딩 작업에 연결하는 문서 기반 운영 도구
>
> 현재 버전: `0.6.0-rc.1` · 지원 환경: macOS/Linux, Bash, Python 3 (Windows는 Git Bash 또는 WSL)

AI와 함께 개발할 때 가장 자주 반복되는 일은 프로젝트 설명입니다. 구조와 명령, 지켜야 할 선을 매번 다시 말하지 않아도 되게 만드는 것—Team Engineering Harness는 그 설명을 저장소 안에 고정해 둡니다.

설치가 끝나면 실행 명령, architecture, 변경 제약, troubleshooting, 개발·리팩터링 이력이 하나의 문서 체계로 연결됩니다. AI는 실제 작업에 필요한 문서만 읽고, 작업이 끝나면 바뀐 사실과 검증 결과만 해당 문서에 반영합니다.

AI를 사용하지 않는 동안에는 아무것도 실행되지 않습니다. 자동 기록도 AI가 실제 코딩 세션에서 Harness 규칙을 읽고 작업하는 동안에만 발생합니다.

## 5분 개요 — 설치부터 첫 작업까지

### 세 줄 요약

1. 이 저장소를 clone하고, 내 프로젝트에 `scripts/install`을 한 번 실행한다.
2. 프로젝트에 생긴 `.engineering/project/` 문서 7개를 실제 사실로 채운다.
3. 이후에는 평소처럼 AI에게 일을 시키면 된다. AI가 문서를 스스로 읽고, 작업 후 기록을 스스로 남긴다.

### 사용 순서

```bash
# 1. harness 받기 (프로젝트 바깥에 둔다)
git clone https://github.com/sietzs/LLM-Wiki-based-Harness-Engineering-Setting.git ~/harness
~/harness/scripts/lint-harness                      # PASS 확인

# 2. 내 프로젝트에 설치 (Git 저장소 하나당 한 번)
~/harness/scripts/install --project ~/my-project
~/harness/scripts/lint-harness --project ~/my-project --allow-placeholders

# 3. 프로젝트 문서 채우기 — AI에게 시켜도 된다 (아래 프롬프트 참고)
# 4. 채운 뒤 엄격 검사
~/harness/scripts/lint-harness --project ~/my-project
```

문서 채우기용 프롬프트:

```text
현재 코드와 설정 파일을 근거로 .engineering/project 문서를 초기화해줘.
확인할 수 없는 값은 추측하지 말고 UNVERIFIED로 남겨줘.
COMMANDS.md에는 실제로 성공한 명령만 기록해줘.
```

### 예시 — 프롬프트 하나가 처리되는 흐름

설치가 끝난 프로젝트에서 이렇게 요청했다고 하자.

```text
지식 뷰어에 그래프 탐색 화면을 추가해줘.
```

AI는 `AGENTS.md`를 진입점으로 다음 순서로 움직인다.

```text
┌ 1. 분류        FEATURE로 분류, 위험도 S1 판정
│                (여러 파일 + 새 화면 → S0 아님, 계약 변경 없음 → S2 아님)
│
├ 2. 최소 문서만  COMMANDS.md   → 검증된 test/build 명령 확인
│    읽기        CONVENTIONS.md → 컴포넌트 명명·i18n 규칙 확인
│                playbooks/FEATURE.md → 작업 절차
│                (STACK, CONSTRAINTS 등 무관한 문서는 읽지 않는다)
│
├ 3. 구현        기존 패턴을 따라 화면 추가
│
├ 4. 결정론적    npm run lint → npm test → npm run build
│    검증        전부 통과할 때까지 리뷰로 넘어가지 않는다
│
├ 5. 리뷰        Self Review + Engineering Review(S1 필수)
│                finding이 나오면 수정 → 영향받은 검증만 재실행
│
└ 6. 기록        DEVELOPMENT-LOG.md에 항목 자동 추가:
                 - 무엇을 왜 바꿨고 어떻게 검증했는지
                 - risk: S1
                 - refs: "R+ K+ PB:FEATURE+ V+ S+ E+ | c+ v+"
                   (실제로 연 문서만 기호로 남긴다)
```

작업 중 재사용 가치가 있는 장애를 만나면 `TROUBLESHOOTING.md`에, 범위 밖 후속 과제는 `plans/TECH-DEBT.md`에 함께 기록된다. 사용자가 시키지 않아도 된다.

### 잘 돌고 있는지 확인하는 법

```bash
# 각 작업이 어떤 문서를 실제로 읽고 어떤 리뷰를 했는지 한 줄씩 확인
rg -n '^refs:' .engineering/project/DEVELOPMENT-LOG.md

# 형식 위반과 리뷰 누락은 lint가 잡는다
~/harness/scripts/lint-harness --project ~/my-project
```

`refs` 기호의 뜻: 대문자 = 팀 공통 규칙(`E` = engineering review), 소문자 = 프로젝트 문서(`c` = COMMANDS). 접미사 `+` 적용 / `?` 확인했으나 해당 없음 / `!` 필요했으나 못 함.

S1 이상의 리뷰는 [Google Engineering Practices 기반 Engineering Review](./review/ENGINEERING-REVIEW.md)를 열어 4.1 Design부터 4.10 Broader Context까지 순서대로 적용합니다. 단순·국소 변경(S0)은 compact self-review만 하므로 리뷰 문서를 읽지 않고, 비용은 작업당 1회 약 2천 토큰입니다.

새 항목은 `risk:` 필드가 필수이며, `risk: S1|S2`인데 `refs`에 `E+`가 없으면 lint가 error를 냅니다. risk 필드를 빼먹는 것도 error입니다 — 리뷰 검사를 우회할 수 없습니다.

### 팀원이 최신 규칙을 받는 법

```bash
cd ~/harness && git pull                      # 1. 본사 개정판 받기
~/harness/scripts/update --project ~/my-project   # 2. 프로젝트에 반영
```

이 두 명령이면 공통 규칙(`team/` + root adapter)이 전부 최신으로 맞춰지고, 프로젝트의 기록·메모(`AGENT-NOTES.md` 포함)는 그대로 보존됩니다.

### 프로젝트만의 커스텀 규칙

공통 규칙에 없는, 이 프로젝트에서만 AI가 지킬 규칙은 `.engineering/project/AGENT-NOTES.md`에 씁니다.

```markdown
- 배포 전 반드시 ./scripts/preflight를 실행한다
- legacy/ 폴더는 리팩터링하지 않는다 (2026-09 폐기 예정)
```

root `AGENTS.md`/`CLAUDE.md`는 update가 교체하는 중앙 소유 파일이므로 직접 수정하지 않습니다.

### 의도적으로 다루지 않는 것

- **에이전트 위임·오케스트레이션** (메인/서브 모델 분업): 특정 도구 기능에 의존하면 Codex·Claude Code 어느 쪽에서도 동작해야 하는 이 harness의 전제가 깨진다. 필요하면 각 도구 설정에서 별도로 한다.
- **런타임 FLAGS**: 행동 전환은 S0/S1/S2 위험도 분류가 담당한다.
- **모든 대화의 자동 기록**: 재사용 가치가 검증된 것만 기록한다. Wiki가 초기에 비어 있는 것은 정상이다.

## 이 도구가 해결하는 문제

AI에게 프로젝트를 설명할 때 반복되는 정보는 대부분 비슷합니다.

- 프로젝트를 어디서 실행하는가
- frontend와 backend의 경계는 어디인가
- 어떤 명령을 검증된 명령으로 사용할 수 있는가
- 변경하면 안 되는 보안·데이터·호환성 조건은 무엇인가
- 작업이 끝났다고 판단할 기준은 무엇인가
- 이전에 같은 오류를 어떻게 조사하고 해결했는가
- 리팩터링에서 어떤 외부 동작을 보존했는가

이 내용을 대화에만 두면 세션이 바뀔 때마다 다시 설명해야 하고, 해결 과정과 변경 이유도 흩어집니다. Harness는 이 정보를 역할별 Markdown 문서로 분리하고, AI가 작업 종류에 맞는 문서만 선택해 읽도록 연결합니다.

Git은 파일과 코드의 변경 이력을 보관합니다. Harness의 Markdown 기록은 그 변경의 이유, 영향, 검증 결과와 후속 판단을 보완합니다. 둘은 서로 대체하지 않습니다.

## 전체 구조

Harness에는 중앙 원본과 프로젝트 설치본이 있습니다.

```text
중앙 Harness 저장소
├── core/                 ← lifecycle, routing, authority, troubleshooting
├── standards/            ← 팀 공통 engineering 기준
├── playbooks/            ← feature, bugfix, refactor 등 작업 절차
├── verification/         ← 결정론적 검증 기준
├── review/               ← self-review와 engineering review
├── maintenance/          ← 문서·Wiki·코드 유지보수 절차
├── templates/            ← 프로젝트 문서와 계획·Wiki 초기 구조
├── adapters/             ← AGENTS.md, CLAUDE.md 연결 template
└── scripts/              ← install, update, lint 도구

실제 프로젝트
├── AGENTS.md             ← AI 작업의 시작점
├── CLAUDE.md             ← Claude Code용 thin adapter
└── .engineering/
    ├── team/             ← 중앙 Harness의 version 고정 snapshot
    ├── project/          ← 프로젝트가 직접 소유하는 사실과 규칙
    ├── plans/            ← 작업 계획과 완료 기록
    └── llm-wiki/         ← 승인된 원본과 출처가 연결된 파생 지식
```

중앙 Harness의 절대경로를 AI에게 매번 제공하는 방식은 사용하지 않습니다. AI는 실제 프로젝트 안에 설치된 `.engineering/team/`을 읽습니다. 따라서 여러 프로젝트가 서로 다른 Harness version을 사용해도 각 설치본의 version과 source revision을 확인할 수 있습니다.

## 설치본 안의 문서와 소유권

| 경로 | 역할 | 기본 소유자 | 갱신 방식 |
|---|---|---|---|
| `AGENTS.md` | AI가 읽을 문서와 작업 순서를 가리키는 root adapter | 프로젝트 + 중앙 template | 설치·adapter refresh·수동 병합 |
| `.engineering/team/` | 모든 프로젝트에 공통인 Harness 규칙 snapshot | 중앙 Harness | `scripts/update`로 교체 |
| `.engineering/project/STACK.md` | 실제 언어·runtime·framework·dependency version | 프로젝트 | 기술 스택이 확인된 사실로 바뀔 때 |
| `.engineering/project/ARCHITECTURE.md` | component, layer, 데이터 흐름, 의존 방향 | 프로젝트 | 구조나 경계가 바뀔 때 |
| `.engineering/project/CONVENTIONS.md` | 파일 배치, 명명, 오류 처리, 테스트 관례 | 프로젝트 | 프로젝트 관례가 바뀔 때 |
| `.engineering/project/COMMANDS.md` | setup, lint, test, build, run의 검증된 명령 | 프로젝트 | 명령이 추가·변경되거나 검증 상태가 바뀔 때 |
| `.engineering/project/CONSTRAINTS.md` | 보안·데이터·호환성·성능·운영 제약 | 프로젝트 | 지켜야 할 제약이 추가·변경될 때 |
| `.engineering/project/TROUBLESHOOTING.md` | 문제의 증상·진단·원인·해결·검증 이력 | 프로젝트 + AI | qualifying failure가 발생할 때 누적 |
| `.engineering/project/DEVELOPMENT-LOG.md` | 기능·수정·리팩터링의 목적·version·검증 이력 | 프로젝트 + AI | qualifying change가 완료될 때 누적 |
| `.engineering/plans/active/` | 진행 중인 복잡한 작업 계획 | 작업 담당자 | S2 또는 계획이 필요한 작업의 진행 중 갱신 |
| `.engineering/plans/completed/` | 완료된 계획과 결정 보존 | 작업 담당자 | 계획 완료 시 보존 |
| `.engineering/plans/TECH-DEBT.md` | 현재 범위에서 해결하지 않은 기술 부채 | 프로젝트 + AI | 후속 작업이나 미해결 개선이 생길 때 |
| `.engineering/llm-wiki/wiki/` | 여러 작업에서 재사용할 수 있게 정리한 지식 | 승인된 knowledge workflow | promotion 조건을 만족할 때만 |
| `.engineering/llm-wiki/wiki/index.md` | Wiki 현재 항목 catalog | knowledge workflow | Wiki page 변경과 함께 |
| `.engineering/llm-wiki/wiki/log.md` | Wiki operation의 append-only 이력 | knowledge workflow | Wiki 변경마다 append |
| `.engineering/llm-wiki/raw/` | 승인된 원본 자료 | 승인된 Ingest workflow | 기존 파일 수정·삭제 금지, 새 snapshot만 추가 |

모든 문서를 매 작업마다 고치지는 않습니다. AI가 현재 변경으로 실제 프로젝트의 사실이나 규칙이 달라졌는지 확인한 뒤, 영향을 받은 문서만 갱신합니다.

## AI 작업 중 내부 동작

프로젝트 루트에서 AI 작업을 시작하면 `AGENTS.md`가 진입점이 됩니다. 이후의 흐름은 다음과 같습니다.

```text
1. 요청의 목표·범위·완료 조건 확인
2. FEATURE / BUGFIX / REFACTOR / ARCHITECTURE / TEST / DOC 분류
3. S0 / S1 / S2 위험도 결정
4. COMMANDS와 변경 대상에 필요한 project 문서만 읽기
5. 관련 playbook과 검증 기준 선택
6. 필요한 경우 기존 troubleshooting과 development history 검색
7. 계획 작성
8. 구현
9. deterministic verification 실행
10. semantic review와 feedback 반영
11. 변경된 project 문서 갱신
12. qualifying failure와 change의 이력 기록
13. 재사용 가치가 확인된 내용만 Wiki로 promotion
14. 실행한 검증과 남은 위험을 보고
```

핵심 순서는 `deterministic verification → semantic review`입니다. 코드가 lint, typecheck, test, build 같은 기계적 검사를 통과하기 전에 설계나 스타일만 보고 완료 처리하지 않습니다.

### 문서별 갱신 기준

- `STACK.md`: 언어, framework, runtime, 핵심 dependency version이 바뀐 경우
- `ARCHITECTURE.md`: frontend/backend 역할, 모듈 경계, 데이터 흐름, 의존 방향이 바뀐 경우
- `CONVENTIONS.md`: 파일 배치, 명명, 오류 처리, 테스트 작성 방식이 바뀐 경우
- `COMMANDS.md`: setup, 실행, lint, test, build 명령이 추가·변경되거나 검증 상태가 바뀐 경우
- `CONSTRAINTS.md`: 보안, 데이터, 호환성, 성능, 운영 조건이 바뀐 경우
- `TROUBLESHOOTING.md`: 다시 참고할 가치가 있는 기술 문제가 발생한 경우
- `DEVELOPMENT-LOG.md`: 기능 개발, 버그 수정, 리팩터링, 구조 변경이 완료된 경우
- `plans/active/`: 복잡하거나 위험한 작업을 시작하고 진행 상태가 바뀐 경우
- `plans/completed/`: 계획한 작업이 완료된 경우
- `TECH-DEBT.md`: 현재 작업에서 해결하지 못한 후속 과제가 생긴 경우
- `llm-wiki/wiki/`: 여러 작업에서 재사용할 durable knowledge가 확인된 경우
- `wiki/index.md`: Wiki page가 추가·변경된 경우
- `wiki/log.md`: Wiki operation이 발생한 경우

### 작업 종류와 위험도

AI는 모든 요청을 같은 방식으로 처리하지 않습니다. 먼저 작업의 성격과 영향 범위를 나눕니다.

| 분류 | 의미 | 기본 playbook | 기본 검증·review |
|---|---|---|---|
| `FEATURE` | 새로운 사용자 동작, API, UI, command 또는 integration 추가 | `FEATURE.md` | acceptance behavior와 edge/failure path |
| `BUGFIX` | 기대 동작과 실제 동작의 차이를 재현하고 수정 | `BUGFIX.md` | 재현, regression test, 관련 suite |
| `REFACTOR` | 외부 동작을 보존하면서 구조·가독성·testability 개선 | `REFACTOR.md` | behavior preservation과 diff scope |
| `ARCHITECTURE` | layer, service, contract, schema, migration, topology 변경 | `ARCHITECTURE-CHANGE.md` | migration, rollback, contract, architecture review |
| `TEST` | production behavior를 바꾸지 않는 test·fixture·verification 변경 | `TEST.md` | test가 실제 behavior를 보호하는지 확인 |
| `DOC` | canonical 문서, 운영 절차, 사용자 문서 또는 Wiki 변경 | `DOC.md` | source, authority, link, freshness 확인 |

위 분류와 별도로 위험도를 정합니다.

| 위험도 | 기준 | 계획 | 검증·review |
|---|---|---|---|
| `S0` | 영향이 국소적이고 쉽게 확인·복구 가능 | 짧은 내부 순서 | targeted check와 compact self-review |
| `S1` | 일반적인 기능·버그·리팩터링 또는 제한된 다중 파일 변경 | lightweight plan | 관련 test와 engineering review |
| `S2` | architecture, public contract, migration, security, data, distributed lifecycle 또는 큰 불확실성 | versioned ExecPlan | risk matrix, rollback, architecture·engineering review |

짧은 변경이라도 데이터, 보안, public contract를 건드리면 위험도를 낮추지 않습니다. 작업 중 scope가 커지면 분류와 계획을 다시 평가합니다.

### 권위와 충돌 처리

문서와 코드가 다를 때 파일의 수정 시각이나 Wiki의 요약을 기준으로 임의 판단하지 않습니다. 정보 종류마다 기준이 다릅니다.

| 확인하려는 정보 | 우선 확인할 곳 | 보조 근거 |
|---|---|---|
| 팀 공통 품질·변경·review 규칙 | `.engineering/team/core/`, `.engineering/team/standards/` | 승인된 exception |
| 프로젝트 architecture와 dependency boundary | `.engineering/project/ARCHITECTURE.md` | structural test와 design decision |
| 실행·검증 명령 | `.engineering/project/COMMANDS.md` | CI 설정과 성공 실행 |
| 보안·성능·호환성·운영 제약 | `.engineering/project/CONSTRAINTS.md` | policy, SLO, deployment config |
| 현재 실제 behavior | live code와 재현 가능한 실행 결과 | test, log, trace |
| 진행 중 결정과 작업 상태 | active ExecPlan | diff와 검증 결과 |
| 누적 해석과 관계 | LLM Wiki | provenance가 가리키는 원본 |

Project 문서는 의도된 구조와 규칙을 말하고, code와 실행 결과는 현재 실제 동작을 보여줍니다. 둘이 다르면 defect, 승인되지 않은 변경, stale 문서, 환경 차이 중 무엇인지 확인합니다. Wiki는 canonical rule을 덮어쓸 수 없습니다.

### Review와 유지보수

결정론적 검증이 끝나면 변경 위험도에 맞게 review합니다.

- Self Review: diff 전체, 요구사항, 복잡도, test, 문서와 운영 영향을 다시 확인합니다.
- Engineering Review: S1/S2에서 design, functionality, complexity, tests, naming, comments, style, documentation, meaningful line과 broader context를 확인합니다.
- Feedback Loop: finding을 blocker, non-blocking, question, follow-up으로 나누고, 수정 뒤 영향을 받은 검증과 새 diff를 다시 봅니다.
- Code Hygiene: 반복되는 복잡도·중복·entropy를 별도 maintenance 작업으로 다룹니다.
- Doc Gardening: stale command, 구조와 링크 문제를 문서 maintenance로 다룹니다.
- Wiki Lint: schema, provenance, freshness, orphan, contradiction candidate와 gap을 검사합니다.

### LLM Wiki의 동작

LLM Wiki는 단순한 검색 폴더가 아닙니다. 세 계층을 분리합니다.

1. `raw/`: 승인된 requirement, design input, incident report, external reference의 immutable snapshot입니다. 기존 파일을 수정·삭제하지 않고 새 version을 추가합니다.
2. `wiki/`: raw, project canonical docs, code와 실행 evidence를 provenance로 연결한 파생 지식입니다. component, decision, incident, constraint, pattern을 관계와 함께 정리합니다.
3. `schema/`: page type, provenance, ingest, query, lint와 index/log 갱신 계약입니다.

새 자료는 Ingest에서 등록하고, 질문은 `wiki/index.md`에서 시작해 필요한 page와 원본만 확인합니다. 모든 대화와 모든 오류를 자동으로 Wiki에 저장하지 않습니다. 여러 작업에서 다시 쓸 가치와 출처가 확인된 내용만 Knowledge Promotion을 통과해 갱신합니다.

### Troubleshooting 기록

모든 오류를 기록하지는 않습니다. 다음처럼 다시 조사할 가능성이 높거나 진단 비용이 있었던 문제만 기록합니다.

- 사용자에게 보이는 장애나 데이터·보안 위험
- 같은 오류의 반복 또는 기존 항목과 일치하는 문제
- 원인을 찾기 위해 두 단계 이상 진단한 문제
- 환경·설정·dependency·CI·integration 고유 문제
- 비직관적인 workaround나 복구 순서가 필요한 문제
- 해결되지 않아 작업을 막은 문제
- regression test, lint, guardrail 또는 runbook이 필요한 문제

AI는 먼저 `TROUBLESHOOTING.md`를 검색합니다. 기존 원인과 같은 문제면 기존 `TS-YYYYMMDD-NNN` 항목을 갱신하고, 새 문제면 새 ID를 만들어 다음 내용을 기록합니다.

- 육하원칙 요약
- 기대 동작과 실제 동작
- 재현 방법과 error signature
- 진단 과정과 근거
- 근본 원인 또는 현재 가설
- 해결·완화 방법
- 실제 검증 결과
- 재발 방지와 후속 작업

한 Git 저장소에는 troubleshooting register를 하나만 두고, monorepo에서는 component·environment·tag로 범위를 구분합니다. 기존 항목과 중복되면 새 항목을 만들지 않고 갱신하며, 기록은 문서 하단에 누적합니다. 상태는 `investigating`, `mitigated`, `monitoring`, `resolved`, `blocked` 중 하나를 사용하고, `resolved`는 실제 검증이 끝난 경우에만 사용합니다. 개인정보·secret·전체 로그를 그대로 남기지 않습니다.

### Development Log 기록

기능 개발, 버그 수정, 비단순 리팩터링, architecture 변경처럼 저장소에 의미 있는 변경이 완료되면 `DEVELOPMENT-LOG.md`에 `DEV-YYYYMMDD-NNN` 항목을 추가합니다.

항목에는 다음을 남깁니다.

- 날짜와 timezone
- 실제 project version before/after
- change type과 component
- 변경 이유와 결과
- 외부 behavior가 추가·변경·보존·제거되었는지
- 실행한 검증과 실행하지 못한 검증
- 관련 `TS-*`, plan, issue, PR, commit
- 남은 위험과 후속 작업

version 체계가 없는 프로젝트는 임의로 version을 만들지 않고 `unversioned`로 기록합니다. troubleshooting을 해결한 코드 변경이라면 `TS-*`와 `DEV-*`를 서로 연결합니다.

오탈자, 공백·format-only 변경, 생성 파일만의 변경, 버려진 실험과 같은 기록 가치가 낮은 변경은 development log에 쌓지 않습니다. version이 바뀌지 않았다면 before/after를 그대로 기록하고, 근거 없는 version bump를 만들지 않습니다.

## 설치

### 요구 사항

- macOS 또는 Linux
- Bash
- Python 3
- 적용할 프로젝트 디렉터리
- Git 저장소 권장

### 설치 명령

Harness 폴더에서 다음 명령을 실행합니다.

```bash
./scripts/install --project "/absolute/path/to/my-project"
```

설치 스크립트가 수행하는 작업은 다음과 같습니다.

1. `.engineering/team/`에 중앙 규칙 snapshot과 `INSTALLATION.yml` 생성
2. `.engineering/project/`에 project template 설치
3. `.engineering/plans/`와 `.engineering/llm-wiki/` 초기 구조 생성
4. root `AGENTS.md`, `CLAUDE.md` 설치
5. Harness version, source revision, 설치 시각 기록
6. 기존 project 문서와 Wiki 자료 보존

대상 경로가 없거나 Harness 자신을 대상으로 지정하면 설치하지 않습니다. 이미 내용이 있는 `.engineering/team/`에는 중앙 규칙을 섞지 않고 중단하며, Git이 없는 폴더에는 경고를 표시합니다. 설치 스크립트는 project의 stack이나 명령을 추측하지 않고, 설치 직후 lint도 별도로 실행해야 합니다.

Claude Code를 사용하지 않으면 다음 옵션을 사용합니다.

```bash
./scripts/install --project "/absolute/path/to/my-project" --no-claude
```

기존 root adapter가 있는 프로젝트는 기본값으로 파일을 보존합니다. 중앙 adapter로 교체해야 할 때만 다음 옵션을 사용합니다. 기존 파일은 timestamp backup으로 남습니다.

```bash
./scripts/install \
  --project "/absolute/path/to/my-project" \
  --overwrite-adapters
```

### 설치 전 `.gitignore` 확인

Harness는 프로젝트의 `.gitignore`를 만들거나 수정하지 않습니다. 설치 전에 빌드 산출물이 Git에 추적되고 있지 않은지 확인합니다. 추적되고 있으면 dependency를 설치하거나 build를 실행할 때마다 의미 없는 diff가 쌓이고, 팀원 사이에 충돌이 생깁니다.

```bash
git -C "/absolute/path/to/my-project" ls-files \
  | grep -E 'node_modules/|\.next/|__pycache__/|\.egg-info/|\.venv/'
```

출력이 있으면 해당 규칙을 `.gitignore`에 추가한 뒤 추적을 끊습니다. `--cached`는 Git 추적만 끊고 디스크의 파일은 남깁니다.

```bash
git rm -r --cached "<추적 중인 경로>"
```

언어별로 자주 누락되는 항목은 다음과 같습니다.

| 언어/도구 | 규칙 |
|---|---|
| Node | `node_modules/`, `.next/`, `dist/`, `build/`, `*.tsbuildinfo` |
| Python | `__pycache__/`, `*.pyc`, `.venv/`, `.pytest_cache/`, `*.egg-info/` |
| 공통 | `.env`, `.env.*`(단 `.env.example` 제외), `*.log`, `.DS_Store` |

`*.egg-info/`는 특히 놓치기 쉽습니다. setuptools가 만드는 패키지 metadata이고 `uv sync`나 editable 설치마다 갱신되므로, 추적하면 매번 diff가 발생합니다.

### 설치 직후 초기화

Project template에는 확인되지 않은 값을 위한 placeholder가 있습니다. 설치 스크립트는 프로젝트의 기술 스택과 명령을 추측하지 않습니다.

프로젝트 루트에서 AI에게 다음 작업을 요청할 수 있습니다.

```text
현재 코드와 설정 파일을 근거로 .engineering/project 문서를 초기화해줘.
확인할 수 없는 값은 추측하지 말고 UNVERIFIED로 남겨줘.
COMMANDS.md에는 실제로 성공한 명령만 기록해줘.
```

초기화 중에는 placeholder를 허용한 검사를 실행할 수 있습니다.

```bash
./scripts/lint-harness \
  --project "/absolute/path/to/my-project" \
  --allow-placeholders
```

Project 문서를 사실로 채운 뒤에는 엄격한 검사를 실행합니다.

```bash
./scripts/lint-harness --project "/absolute/path/to/my-project"
```

자동화 스크립트를 사용할 수 없는 환경에서는 [adapter contract](./adapters/README.md)에 정의된 수동 설치 절차를 따릅니다.

## frontend와 backend가 한 저장소에 있는 경우

하나의 Git 저장소에는 Harness를 한 번만 설치합니다.

```text
shop/
├── .git/
├── frontend/
├── backend/
└── .engineering/
```

`shop/`에 Harness를 설치하고, `ARCHITECTURE.md`에서 두 영역의 책임과 의존 방향을 설명합니다. `COMMANDS.md`에는 명령별 working directory를 적습니다.

```markdown
| 목적 | working directory | command |
|---|---|---|
| frontend test | `frontend` | `npm test` |
| backend test | `backend` | `./gradlew test` |
```

frontend와 backend에 서로 다른 규칙이 필요하면 `.engineering/project/areas/frontend/`, `areas/backend/`를 추가하고, 특정 하위 디렉터리에서만 적용할 AI 지침은 해당 위치의 작은 `AGENTS.md`로 연결합니다.

각각 별도의 `.git/`을 가진 저장소라면 각각 독립된 프로젝트이므로 Harness도 따로 설치합니다.

## 업데이트

중앙 Harness의 새 version을 받은 뒤 프로젝트에서 다음 명령을 실행합니다.

```bash
./scripts/update --project "/absolute/path/to/my-project"
```

이 명령 하나로 중앙 관리 영역이 전부 최신화됩니다.

- `.engineering/team/` → 새 snapshot으로 교체
- root `AGENTS.md`, `CLAUDE.md` → 새 template으로 교체 (내용이 바뀐 경우에만, 기존 파일은 timestamp backup으로 보존)
- 새 version에 추가된 project template이 설치본에 없으면 생성

**root adapter는 중앙 소유입니다.** 프로젝트에서 `AGENTS.md`나 `CLAUDE.md`를 직접 수정하면 다음 update에서 교체됩니다(backup은 남습니다). 프로젝트 고유의 AI 지침은 `.engineering/project/AGENT-NOTES.md`에 씁니다 — 이 파일은 update가 절대 건드리지 않고, `AGENTS.md`가 이 파일을 가리키므로 Codex든 Claude Code든 항상 함께 읽습니다.

다음 영역은 중앙 update가 덮어쓰지 않습니다.

- `.engineering/project/` 전체 (`AGENT-NOTES.md` 포함)
- `.engineering/project/TROUBLESHOOTING.md`, `DEVELOPMENT-LOG.md`
- `.engineering/plans/`
- `.engineering/llm-wiki/`

adapter 교체를 이번 한 번 미루고 싶을 때만 다음 옵션을 사용합니다. 이 경우 version marker만 동기화됩니다.

```bash
./scripts/update \
  --project "/absolute/path/to/my-project" \
  --keep-adapters
```

## 검사와 CI

중앙 Harness 검사:

```bash
./scripts/lint-harness
```

설치된 프로젝트 검사:

```bash
./scripts/lint-harness --project "/absolute/path/to/my-project"
```

자동 설치·업데이트·보존 회귀 테스트:

```bash
./tests/test-harness.sh
```

검사 항목은 다음과 같습니다.

- 필수 파일과 디렉터리
- Markdown code fence와 상대 링크
- project placeholder
- root adapter routing
- 설치 version과 source snapshot drift
- `.engineering/team/`의 누락·임의 수정
- adapter 100줄 상한
- script 실행 권한

GitHub Actions에서는 중앙 lint와 전체 회귀 테스트를 함께 실행합니다.

## 현재 상태와 한계

`0.6.0-rc.1`은 자동 install, update, lint, CI, 임시 프로젝트 회귀 테스트에 더해 root adapter를 중앙 소유로 전환해 update만으로 공통 규칙이 전파되게 하고, 적용한 review와 참조 문서를 `refs` 기호로 기록하게 하고 그 형식과 리뷰 누락을 lint가 기계 검사하는 release candidate입니다.

완료된 범위:

- core lifecycle, authority, task routing, risk tier
- standards, playbooks, verification, review
- automatic troubleshooting과 development history
- project, plan, LLM Wiki template
- Codex·Claude Code adapter
- install, update, lint script
- 프로젝트 소유 문서 보존 테스트와 GitHub Actions
- 적용한 review와 참조 문서의 기록 계약 (`refs` 기호 줄 + `risk` 필드, lint 기계 검사)

아직 검증하지 않은 범위:

- 실제 제품 프로젝트에서의 장기 pilot
- production observability 또는 incident system 연동
- Windows native installer
- 실제 팀의 품질·비용 지표
- 공개 배포용 license

## Harness 자체를 수정할 때

공통 규칙은 `core/`, `standards/`, `playbooks/`, `verification/`, `review/`에서 관리합니다. 설치된 프로젝트의 `.engineering/team/`을 직접 수정하지 말고 중앙 Harness를 수정한 뒤 version을 올려 업데이트합니다.

변경 전후에 다음 명령을 실행합니다.

```bash
./scripts/lint-harness
./tests/test-harness.sh
```

상세 규칙은 다음 문서에 있습니다.

- [Harness lifecycle](./core/HARNESS.md)
- [Task routing](./core/TASK-ROUTING.md)
- [Automatic troubleshooting](./core/TROUBLESHOOTING.md)
- [Automatic development history](./core/DEVELOPMENT-LOGGING.md)
- [Adapter contract](./adapters/README.md)
- [Verification](./verification/VERIFICATION.md)
- [Version and release evidence](./VERSION.md)
