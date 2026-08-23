# Team Engineering Harness

> AI 코딩 에이전트(Claude Code, Codex 등)가 **팀의 공통 개발 규칙을 스스로 읽고, 지키고, 기록하게 만드는** 문서 기반 운영 도구
>
> 현재 버전: `0.7.0-rc.1` · 지원 환경: macOS/Linux, Bash, Python 3 (Windows는 Git Bash 또는 WSL)

## 1. 이 프로그램은 무엇인가

AI와 함께 개발할 때 가장 자주 반복되는 일은 프로젝트 설명입니다. 구조와 명령, 지켜야 할 선을 매 세션 다시 말하지 않아도 되게 — 이 Harness는 그 설명을 **저장소 안의 Markdown 문서 체계로 고정**합니다.

설치가 끝나면 AI는:

- 세션 시작 시 `AGENTS.md`(또는 `CLAUDE.md`)를 자동으로 읽어 작업 절차와 코딩 규칙을 로드하고
- 작업을 종류(FEATURE/BUGFIX/REFACTOR/…)와 위험도(S0/S1/S2)로 분류해 **필요한 문서만** 읽고
- lint·test·build 같은 기계 검증을 통과한 뒤에만 리뷰로 넘어가고, S1 이상은 Google 방법론 기반 engineering review를 적용하고
- 끝나면 무엇을 왜 바꿨고 어떻게 검증했는지를 **시키지 않아도 기록**합니다

AI를 사용하지 않는 동안에는 아무것도 실행되지 않습니다. 데몬·훅·백그라운드 감시가 아니라, 에이전트가 읽고 따르는 문서 계약과 그것을 기계 검사하는 스크립트의 조합입니다.

### 세 가지 기반 기술

| 영역 | 원본 | 이 Harness에서의 역할 |
|---|---|---|
| 엔지니어링 품질 기준 | Google Engineering Practices | 좋은 변경과 리뷰의 기준 (`standards/`, `review/`) |
| 에이전트 lifecycle | OpenAI Harness Engineering | 분류→최소 컨텍스트→검증→리뷰→기록의 실행 구조 (`core/`) |
| 영속 지식 계층 | Karpathy LLM Wiki | Raw+Wiki+Schema 3계층 지식 누적 (`templates/llm-wiki/`) |

채택/미채택/자체 변형의 상세 근거는 [SOURCES.md](./SOURCES.md)에 있습니다.

### 무엇이 아닌가

- 특정 AI 도구 전용이 아닙니다 — Codex는 `AGENTS.md`를, Claude Code는 `CLAUDE.md`를 통해 같은 규칙에 도달합니다
- 에이전트 오케스트레이션·모델 위임 프레임워크가 아닙니다 (의도적 비범위, [9절](#9-의도적으로-다루지-않는-것))
- Git을 대체하지 않습니다 — Git은 코드 변경을, Harness 기록은 그 변경의 이유·검증·후속 판단을 담당합니다

## 2. 전체 폴더 구조와 파일 역할

### 2.1 중앙 Harness 저장소 (이 저장소)

```text
harness/
├── README.md                  ← 이 문서
├── VERSION.md                 ← 현재 버전, versioning 정책, milestone, RC 검증 evidence
├── SOURCES.md                 ← 세 원본 기술의 채택·미채택·변형 추적
│
├── core/                      ← 에이전트 실행 lifecycle의 심장부
│   ├── HARNESS.md             ← 11단계 lifecycle과 단계별 MUST 계약 (최상위 문서)
│   ├── TASK-ROUTING.md        ← 작업을 6종으로 분류하고 playbook·컨텍스트를 선택
│   ├── RISK-TIERS.md          ← S0/S1/S2 판정 기준 (10개 위험 차원)
│   ├── PLANNING.md            ← tier별 계획 깊이; S2는 versioned ExecPlan 필수
│   ├── AUTHORITY.md           ← 문서·코드·Wiki가 충돌할 때 정보 종류별 권위자 판정
│   ├── TROUBLESHOOTING.md     ← qualifying failure의 자동 기록 trigger와 계약
│   ├── DEVELOPMENT-LOGGING.md ← 완료된 변경의 자동 이력 기록 계약
│   └── KNOWLEDGE-PROMOTION.md ← 작업 지식이 어디로 가는지 판정하는 게이트 (Wiki 오염 방지)
│
├── standards/                 ← 팀 공통 품질 기준
│   ├── ENGINEERING-PRINCIPLES.md ← 단순성·계층 존중·정확성·성능·가독성 원칙
│   ├── TESTING-POLICY.md      ← 변경 종류별 최소 테스트, regression 절차, flake 취급
│   ├── CHANGE-POLICY.md       ← scope contract, 변경 분해 전략, 긴급 변경 규칙
│   └── DOCUMENTATION-POLICY.md ← 문서 8종 분류, freshness metadata, 권위 규칙
│
├── playbooks/                 ← 작업 종류별 실행 절차 (해당하는 하나만 읽음)
│   ├── FEATURE.md             ← 새 기능: outcome 명확화→최소 slice→테스트 먼저 정의
│   ├── BUGFIX.md              ← 버그: TS 검색→재현→원인 확정→regression test→최소 수정
│   ├── REFACTOR.md            ← 리팩터링: behavior baseline 고정→보존 검증
│   ├── ARCHITECTURE-CHANGE.md ← 구조 변경: 대안 비교→호환 migration→기계적 강제
│   ├── TEST.md                ← 테스트 전용 변경: 민감도 증명, 결정론 유지
│   └── DOC.md                 ← 문서 변경: source of truth 검증, 권위 확인
│
├── verification/
│   └── VERIFICATION.md        ← 검증 순서(저비용부터), 실패 처리, 재시도 3회 상한
│
├── review/                    ← 의미론적 리뷰 게이트
│   ├── SELF-REVIEW.md         ← 작성자 자가 리뷰 (모든 위험도)
│   ├── ENGINEERING-REVIEW.md  ← Google 방법론 4.1~4.10 리뷰 (S1 이상 필수)
│   └── FEEDBACK-LOOP.md       ← finding 분류→수정→재검증 루프, 3회 상한, 반복 실패의 시스템 개선 환류
│
├── maintenance/               ← 정기 유지보수 (코딩 lifecycle과 분리, 사람이 시작)
│   ├── CODE-HYGIENE.md        ← 반복 복잡도·중복·경계 침식 정리 (권장 주 1회)
│   ├── DOC-GARDENING.md       ← canonical 문서와 실제의 drift 검사 (권장 격주)
│   └── WIKI-LINT.md           ← Wiki 구조·provenance·신선도 검사 (권장 월 1회)
│
├── templates/                 ← install 시 프로젝트로 복사되는 초기 구조
│   ├── project/               ← 프로젝트가 채우는 canonical 문서 8종의 빈 틀
│   │   ├── STACK.template.md          (기술 스택·버전)
│   │   ├── ARCHITECTURE.template.md   (구조·경계·의존 방향)
│   │   ├── CONVENTIONS.template.md    (명명·배치·오류 처리 관례)
│   │   ├── COMMANDS.template.md       (검증된 실행 명령)
│   │   ├── CONSTRAINTS.template.md    (보안·데이터·호환 제약)
│   │   ├── TROUBLESHOOTING.template.md (TS-* 누적 register)
│   │   ├── DEVELOPMENT-LOG.template.md (DEV-* 누적 이력 + refs 기호 범례)
│   │   └── AGENT-NOTES.template.md    (프로젝트 전용 커스텀 AI 규칙)
│   ├── plans/
│   │   ├── EXEC-PLAN.template.md      (S2 작업용 16절 계획 틀)
│   │   └── TECH-DEBT.template.md      (기술 부채 register)
│   └── llm-wiki/              ← LLM Wiki 초기 구조 전체
│       ├── SCHEMA.md                  (3계층 구조·권한·lifecycle 최상위 계약)
│       ├── schema/                    (PAGE-TYPES, PROVENANCE, INGEST, QUERY, LINT)
│       ├── raw/                       (불변 원본 snapshot 저장소 + MANIFEST)
│       └── wiki/                      (파생 지식 page + index.md + append-only log.md)
│
├── adapters/                  ← 도구별 진입점 template (중앙 소유, update가 교체)
│   ├── AGENTS.template.md     ← 모든 도구의 본체: 작업 절차 + Coding Rules 13 + 완료 조건
│   ├── CLAUDE.template.md     ← Claude Code용 thin adapter (@AGENTS.md import)
│   ├── OTHER-AGENT.template.md ← 새 도구 연결 시 채우는 capability mapping 틀
│   └── README.md              ← adapter 계약, 수동 설치 절차, 소유권 표
│
├── scripts/
│   ├── install                ← 프로젝트에 최초 설치 (Bash)
│   ├── update                 ← team snapshot·adapter를 새 버전으로 교체 (Bash)
│   └── lint-harness           ← 구조·링크·placeholder·refs·plan lifecycle 기계 검사 (Python 3)
│
├── tests/
│   └── test-harness.sh        ← 설치→lint→update→보존 회귀 테스트
└── .github/workflows/
    └── harness-ci.yml         ← push/PR마다 구문검사+lint+회귀 테스트
```

### 2.2 설치된 프로젝트의 구조

```text
my-project/
├── AGENTS.md                  ← AI 진입점 (중앙 소유 — 직접 수정 금지, update가 교체)
├── CLAUDE.md                  ← Claude Code 연결 (중앙 소유 — 〃)
├── .engineering/
│   ├── team/                  ← 중앙 Harness의 버전 고정 snapshot (읽기 전용)
│   │   └── INSTALLATION.yml   ← 설치 버전·원본 commit·시각 기록
│   ├── project/               ← 프로젝트 소유 — update가 절대 덮어쓰지 않음
│   │   ├── STACK.md ~ CONSTRAINTS.md   (사실로 채우는 canonical 5종)
│   │   ├── TROUBLESHOOTING.md          (TS-* 자동 누적)
│   │   ├── DEVELOPMENT-LOG.md          (DEV-* 자동 누적)
│   │   └── AGENT-NOTES.md              (이 프로젝트만의 커스텀 AI 규칙)
│   ├── plans/
│   │   ├── active/            ← 진행 중 S2 ExecPlan
│   │   ├── completed/         ← 완료된 plan 보존
│   │   └── TECH-DEBT.md       ← 기술 부채 누적
│   └── llm-wiki/              ← raw(불변) + wiki(파생) + schema(계약)
└── (fe/, be/, src/ … 실제 코드는 자유 구조)
```

### 2.3 소유권 한눈에

| 영역 | 소유 | update 시 |
|---|---|---|
| `.engineering/team/`, root `AGENTS.md`/`CLAUDE.md` | 중앙 | **교체** (adapter는 변경 시 timestamp backup) |
| `.engineering/project/` 전체 (`AGENT-NOTES.md` 포함) | 프로젝트 | 보존 |
| `.engineering/plans/`, `.engineering/llm-wiki/` | 프로젝트 | 보존 |

## 3. 전체 시나리오 흐름

### 3.1 최초 도입 (관리자 1회)

```text
중앙 저장소 준비: git clone → lint-harness로 무결성 확인 → 팀 Git 호스팅에 push
```

### 3.2 팀원 온보딩 (프로젝트당 1회)

```text
① harness clone (프로젝트 바깥에)
      git clone <팀 저장소 URL> ~/harness
② 프로젝트가 git 저장소인지 확인 (아니면 git init + .gitignore)
③ 설치
      ~/harness/scripts/install --project ~/my-project
④ 느슨한 검사
      ~/harness/scripts/lint-harness --project ~/my-project --allow-placeholders
⑤ .engineering/project/ 문서를 실제 사실로 채움 (AI에게 위임 가능 — 4.3절 프롬프트)
⑥ 엄격 검사 통과 → 커밋
      ~/harness/scripts/lint-harness --project ~/my-project
```

### 3.3 일상 코딩 — 프롬프트 하나가 처리되는 흐름

설치된 프로젝트에서 `지식 뷰어에 그래프 탐색 화면을 추가해줘`라고 요청하면:

```text
┌ 1. 분류        FEATURE로 분류, 위험도 S1 판정
│                (여러 파일 + 새 화면 → S0 아님, 계약 변경 없음 → S2 아님)
│
├ 2. 최소 문서만  COMMANDS.md   → 검증된 test/build 명령 확인
│    읽기        CONVENTIONS.md → 컴포넌트 명명·i18n 규칙 확인
│                AGENT-NOTES.md → 이 프로젝트만의 커스텀 규칙
│                playbooks/FEATURE.md → 작업 절차 + scope contract
│                (STACK, CONSTRAINTS 등 무관한 문서는 읽지 않는다)
│
├ 3. 구현        AGENTS.md의 Coding Rules 13개 항상 적용
│                기존 패턴을 따라 화면 추가
│
├ 4. 결정론적    npm run lint → npm test → npm run build
│    검증        전부 통과할 때까지 리뷰로 넘어가지 않는다
│                같은 실패에 수정 3회 실패 → 중단하고 TS 기록 + escalate
│
├ 5. 리뷰        Self Review + Engineering Review(S1 필수, Google 4.1~4.10 순서)
│                finding이 나오면 수정 → 영향받은 검증만 재실행 (3회 상한)
│
└ 6. 기록        DEVELOPMENT-LOG.md에 항목 자동 추가:
                 - 무엇을 왜 바꿨고 어떻게 검증했는지
                 - risk: S1
                 - refs: "R+ K+ PB:FEATURE+ G+ V+ S+ E+ | c+ v+ m+"
                   (실제로 연 문서만 기호로 — lint가 형식과 E+ 누락을 기계 검사)
```

작업 중 재사용 가치가 있는 장애를 만나면 `TROUBLESHOOTING.md`에, 범위 밖 후속 과제는 `plans/TECH-DEBT.md`에 함께 기록됩니다. 사용자가 시키지 않아도 됩니다.

### 3.4 규칙 개선과 팀 배포

```text
pilot에서 불편/구멍 발견
  → 중앙 harness의 core/standards/playbooks 수정 (설치본 team/은 절대 직접 수정 금지)
  → VERSION.md 갱신 (강제 수준 변경은 MINOR 이상)
  → ./scripts/lint-harness && ./tests/test-harness.sh 통과
  → commit + tag + push
  → 각 팀원: cd ~/harness && git pull
             ~/harness/scripts/update --project ~/my-project
     (이 두 명령으로 team/ + adapter 공통 규칙 전부 최신화, 프로젝트 기록은 보존)
```

### 3.5 유지보수 주기 (사람이 시작)

| 작업 | 대상 | 권장 주기 | 시작 방법 |
|---|---|---|---|
| Code Hygiene | 반복 복잡도·중복·경계 침식 | 주 1회 소규모 | AI에게 "code hygiene 스캔 돌려줘" |
| Doc Gardening | canonical 문서와 실제의 drift | 격주, 릴리스 전 | "doc gardening 해줘" |
| Wiki Lint | Wiki 구조·provenance·신선도 | 월 1회, 대규모 ingest 후 | "wiki lint 돌려줘" |

요청을 받으면 AI가 해당 `maintenance/` 문서를 열어 그 절차와 completion gate를 따릅니다. feature/bugfix에 유지보수 변경을 섞지 않는 것이 공통 규칙입니다.

## 4. 설치

### 4.1 요구 사항

- macOS 또는 Linux (Windows는 Git Bash 또는 WSL)
- Bash, Python 3
- 적용할 프로젝트 디렉터리 (Git 저장소 권장, 하나의 저장소당 설치 1회)

### 4.2 설치 전 `.gitignore` 확인

Harness는 프로젝트의 `.gitignore`를 만들거나 수정하지 않습니다. 설치 전에 빌드 산출물이 Git에 추적되고 있지 않은지 확인합니다.

```bash
git -C "/absolute/path/to/my-project" ls-files \
  | grep -E 'node_modules/|\.next/|__pycache__/|\.egg-info/|\.venv/'
```

출력이 있으면 규칙을 `.gitignore`에 추가한 뒤 추적을 끊습니다 (`git rm -r --cached <경로>` — 디스크 파일은 남습니다).

| 언어/도구 | 자주 누락되는 규칙 |
|---|---|
| Node | `node_modules/`, `.next/`, `dist/`, `build/`, `*.tsbuildinfo` |
| Python | `__pycache__/`, `*.pyc`, `.venv/`, `.pytest_cache/`, `*.egg-info/` |
| 공통 | `.env`(단 `.env.example` 제외), `*.log`, `.DS_Store`, `*.harness-backup-*` |

### 4.3 설치와 초기화

```bash
~/harness/scripts/install --project "/absolute/path/to/my-project"
~/harness/scripts/lint-harness --project "/absolute/path/to/my-project" --allow-placeholders
```

Claude Code를 쓰지 않으면 `--no-claude`, 기존 adapter를 교체하려면 `--overwrite-adapters`(timestamp backup 유지)를 사용합니다.

설치 직후 project 문서는 placeholder 상태입니다. 프로젝트 루트에서 AI에게:

```text
현재 코드와 설정 파일을 근거로 .engineering/project 문서를 초기화해줘.
확인할 수 없는 값은 추측하지 말고 UNVERIFIED로 남겨줘.
COMMANDS.md에는 실제로 성공한 명령만 기록해줘.
```

채운 뒤 `--allow-placeholders` 없이 lint가 PASS면 준비 완료입니다.

### 4.4 frontend/backend가 한 저장소인 경우

하나의 Git 저장소에는 한 번만 설치하고, `COMMANDS.md`에 명령별 working directory를, `ARCHITECTURE.md`에 두 영역의 경계를 적습니다. 영역별 규칙이 갈라지면 `.engineering/project/areas/<name>/`을 추가합니다. 각각 별도 `.git/`이면 독립 프로젝트이므로 각각 설치합니다.

## 5. 업데이트

```bash
cd ~/harness && git pull
~/harness/scripts/update --project "/absolute/path/to/my-project"
```

이 명령 하나로 중앙 관리 영역이 전부 최신화됩니다.

- `.engineering/team/` → 새 snapshot으로 교체
- root `AGENTS.md`, `CLAUDE.md` → 새 template으로 교체 (내용이 바뀐 경우에만, 기존 파일은 timestamp backup)
- 새 버전에 추가된 project template이 설치본에 없으면 생성

**root adapter는 중앙 소유입니다.** 직접 수정하면 다음 update에서 교체됩니다(backup은 남습니다). 프로젝트 고유의 AI 지침은 `.engineering/project/AGENT-NOTES.md`에 씁니다 — update가 절대 건드리지 않고, `AGENTS.md`가 이 파일을 가리키므로 어떤 도구든 함께 읽습니다.

adapter 교체를 이번 한 번 보류하려면 `--keep-adapters`(version marker만 동기화)를 사용합니다.

## 6. 검사와 CI

```bash
./scripts/lint-harness                              # 중앙 Harness 검사
./scripts/lint-harness --project <경로>              # 설치 프로젝트 검사
./tests/test-harness.sh                             # 설치·업데이트·보존 회귀 테스트
```

lint 검사 항목: 필수 파일·디렉터리, code fence·상대 링크, placeholder, adapter routing과 100줄 상한, 설치 버전·snapshot drift, **refs 기호 문법, S1+ 항목의 `E+` 누락(error), 신규 항목의 `risk` 필드 누락(error), 완료된 plan의 active/ 방치(warning)**. GitHub Actions가 push/PR마다 lint와 회귀 테스트를 실행합니다.

## 7. 잘 돌고 있는지 확인하는 법

```bash
# 각 작업이 어떤 문서를 실제로 읽고 어떤 리뷰를 했는지 한 줄씩
rg -n '^refs:' .engineering/project/DEVELOPMENT-LOG.md
```

`refs` 기호: 대문자 = 팀 규칙(`E`=engineering review, `G`=원칙, `C`=change policy…), 소문자 = 프로젝트 문서(`c`=COMMANDS, `m`=AGENT-NOTES…). 접미사 `+` 적용 / `?` 해당 없음 / `!` 필요했으나 못 함. 전체 범례는 설치본 `DEVELOPMENT-LOG.md` 4장에 있습니다.

S1 이상의 리뷰는 [Google Engineering Practices 기반 Engineering Review](./review/ENGINEERING-REVIEW.md)를 열어 4.1 Design부터 4.10 Broader Context까지 순서대로 적용합니다. 단순·국소 변경(S0)은 리뷰 문서를 읽지 않으므로 토큰 비용은 작업당 1회 약 2천 토큰(S1+)에 그칩니다.

## 8. 프로젝트만의 커스텀 규칙

공통 규칙에 없는, 이 프로젝트에서만 AI가 지킬 규칙은 `.engineering/project/AGENT-NOTES.md`에 씁니다.

```markdown
- 배포 전 반드시 ./scripts/preflight를 실행한다
- legacy/ 폴더는 리팩터링하지 않는다 (2026-09 폐기 예정)
```

## 9. 의도적으로 다루지 않는 것

- **에이전트 위임·오케스트레이션** (메인/서브 모델 분업): 특정 도구 기능에 의존하면 도구 무관성이 깨집니다. 필요하면 각 도구 설정에서 별도로 합니다.
- **런타임 FLAGS**: 행동 전환은 S0/S1/S2 위험도 분류가 담당합니다.
- **모든 대화의 자동 기록**: 재사용 가치가 검증된 것만 기록합니다. Wiki가 초기에 비어 있는 것은 정상입니다.

## 10. 현재 상태와 한계

`0.7.0-rc.1`은 자동 install/update/lint/CI, 회귀 테스트, adapter 중앙 소유, refs/risk 기계 검사, Google 리뷰 참조 강제, 루프 재시도 상한, 전 문서 참조 그래프 점검까지 포함한 release candidate입니다.

한 실제 제품 프로젝트(fe/be 단일 저장소) pilot에서 핵심 루프(분류→계획→검증→기록)가 검증되었으나, 다음은 아직 실사용 검증 전입니다.

- LLM Wiki의 Ingest/Query/Lint와 실제 promotion
- maintenance 3종의 실제 운영
- Windows 환경에서의 install/update 실행
- 다인원 팀의 장기 운영 지표

상세 이력과 검증 evidence는 [VERSION.md](./VERSION.md)를 보세요.

## 11. Harness 자체를 수정할 때

공통 규칙은 이 저장소의 `core/`, `standards/`, `playbooks/`, `verification/`, `review/`에서 수정합니다. 설치된 프로젝트의 `.engineering/team/`을 직접 수정하면 drift로 검출됩니다.

변경 전후 필수:

```bash
./scripts/lint-harness
./tests/test-harness.sh
```

버전 정책(요약): 강제 수준·완료 조건을 바꾸면 PATCH가 아니라 MINOR 이상. 상세는 [VERSION.md](./VERSION.md).

## 12. 더 읽을 문서

- [Harness lifecycle](./core/HARNESS.md) — 11단계 실행 계약
- [Task routing](./core/TASK-ROUTING.md) · [Risk tiers](./core/RISK-TIERS.md)
- [Automatic troubleshooting](./core/TROUBLESHOOTING.md) · [Development history](./core/DEVELOPMENT-LOGGING.md)
- [Engineering review](./review/ENGINEERING-REVIEW.md) · [Feedback loop](./review/FEEDBACK-LOOP.md)
- [LLM Wiki schema](./templates/llm-wiki/SCHEMA.md) · [Knowledge promotion](./core/KNOWLEDGE-PROMOTION.md)
- [Adapter contract](./adapters/README.md) — 수동 설치 절차 포함
- [Sources](./SOURCES.md) — 원본 기술과 변형 근거
