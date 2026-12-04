# Team Engineering Harness

> AI 코딩 에이전트(Claude Code, Codex 등)가 팀의 개발 규칙을 **스스로 읽고, 지키고, 기록하게** 만드는 문서 계약과 그것을 기계 검사하는 스크립트 하나.
>
> 현재 버전: `0.8.0-rc.2` · 필요한 것: Python 3 (Windows, macOS, Linux)

처음 읽는다면 그림으로 정리한 가이드 [docs/harness-guide.html](./docs/harness-guide.html)을 브라우저로 먼저 연다.

## 1. 무엇인가

프로젝트 저장소에 `.engineering/` 폴더와 `AGENTS.md`를 설치한다. 설치 후 에이전트는:

- 세션 시작 시 `AGENTS.md`를 읽어 작업 절차와 코딩 규칙을 얻고
- 작업을 종류(FEATURE/BUGFIX/REFACTOR/ARCHITECTURE/TEST/DOC)와 위험도(S0/S1/S2)로 분류해 **필요한 문서만** 읽고
- lint·test·build 같은 기계 검증을 통과한 뒤에만 리뷰로 넘어가고
- 끝나면 무엇을 왜 바꿨고 무엇으로 확인했는지를 **시키지 않아도** 기록한다

데몬이나 훅은 없다. 에이전트가 읽는 문서와, 그 결과물을 검사하는 `harness.py lint`가 전부다.

세 가지 원본을 조합했다.

| 원본 | 가져온 것 | 위치 |
|---|---|---|
| [OpenAI — Harness Engineering](https://openai.com/ko-KR/index/harness-engineering/) | 짧은 `AGENTS.md`를 지도로 쓰고 상세는 저장소 문서에 두는 progressive disclosure, 계획·기술 부채의 version 관리, 문서와 invariant의 기계 검사, 반복 실패를 시스템 개선으로 환류 | `AGENTS.md`, `HARNESS.md`, `harness.py` |
| [Google Engineering Practices](https://google.github.io/eng-practices/) | code health 중심의 리뷰 기준, 작은 self-contained change, design → functionality → … → broader context의 리뷰 순서 | `REVIEW.md` |
| [Karpathy — LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) | 불변 Raw + 파생 Wiki + Schema, Ingest/Query/Lint, `index.md`와 append-only `log.md` | `WIKI.md` |

원본에 없는 이 Harness의 자체 설계: 위험도 3단계, 정보 종류별 권위자, Wiki promotion gate(Wiki 오염 방지), 자동 troubleshooting·development 기록, 재시도 3회 상한, `src/`를 raw로 취급하지 않는 것.

## 2. 구조

**이 저장소 자체가 기준 설치본이다.** `.engineering/team/`이 배포되는 원본이며 다른 위치에 사본을 두지 않는다.

```text
AGENTS.md, CLAUDE.md         에이전트 진입점 (중앙 소유 — install이 교체)
docs/harness-guide.html      처음 읽는 사람용 시각 가이드 (이 저장소에만 있고 설치되지 않는다)
.engineering/
├── team/                    중앙 소유 — install이 통째로 교체, 프로젝트에서는 읽기 전용
│   ├── HARNESS.md           type별 규칙, 위험도, 계획, 검증, 기록, 권위
│   ├── REVIEW.md            self / engineering(4.1~4.10) / architecture 리뷰와 rework loop
│   ├── WIKI.md              LLM Wiki 계약 (raw, page, promotion gate, ingest/query/lint)
│   ├── harness.py           install과 lint
│   ├── adapters/            AGENTS.md, CLAUDE.md의 원본
│   ├── templates/           프로젝트 문서의 초기 틀, ExecPlan 틀
│   └── VERSION.md           버전, 이력, migration
├── project/                 프로젝트 소유 — install이 덮어쓰지 않는다
│   ├── STACK, ARCHITECTURE, CONVENTIONS, COMMANDS, CONSTRAINTS   사실로 채우는 5종
│   ├── TROUBLESHOOTING.md   TS-* 누적
│   ├── DEVELOPMENT-LOG.md   DEV-* 누적
│   └── AGENT-NOTES.md       이 프로젝트만의 AI 규칙
├── plans/                   프로젝트 소유 — active/, completed/, TECH-DEBT.md
└── llm-wiki/                프로젝트 소유 — raw/(불변 + MANIFEST), wiki/(page + index + log)
```

에이전트가 매 작업에 읽는 것은 `AGENTS.md`(약 80줄)와 `COMMANDS.md`, `AGENT-NOTES.md`뿐이다. S0 작업은 team 문서를 열 필요가 없다.

## 3. 설치와 업데이트

설치와 업데이트는 같은 명령이다. 몇 번을 실행해도 안전하다.

```bash
git clone <이 저장소> ~/harness
python ~/harness/.engineering/team/harness.py install --project /path/to/my-project
```

- `.engineering/team/` → 새 snapshot으로 교체 (구버전으로 되돌리는 실행은 거부)
- root `AGENTS.md`, `CLAUDE.md` → 교체. 내용이 달랐다면 `*.harness-backup-<timestamp>`로 남긴다
- `.engineering/project/`, `plans/`, `llm-wiki/` → **없는 파일만** 추가. 기존 내용은 건드리지 않는다

Claude Code를 쓰지 않으면 `--no-claude`. backup 파일은 `.gitignore`에 `*.harness-backup-*`를 추가해 두면 편하다.

**지시문이 로드되는지 확인.** Harness는 에이전트가 세션 시작 시 root `AGENTS.md`/`CLAUDE.md`를 자동으로 읽어야 동작하고, 읽지 못해도 아무것도 알려주지 않는다. 설치 후 프로젝트 루트에서 새 세션을 열고, 파일을 열지 말고 지시문의 Coding Rule 6을 인용해 달라고 묻는다. 기대하는 답은 `Extract duplication on the third occurrence, not the second.`이다. 답하지 못하면 그 세션에서 Harness는 꺼져 있다. Claude Code에서는 `/memory`로 로드된 지시문 파일을 볼 수 있다. OS 임시 디렉터리 아래에 둔 프로젝트는 Claude Code에서 `CLAUDE.md`가 로드되지 않는 것이 관찰되었으니, 프로젝트는 일반 작업 폴더에 둔다.

설치 직후 project 문서는 placeholder 상태다. 프로젝트 루트에서 에이전트에게:

```text
현재 코드와 설정 파일을 근거로 .engineering/project 문서를 채워줘.
확인할 수 없는 값은 추측하지 말고 UNVERIFIED로 남겨줘.
COMMANDS.md에는 실제로 실행해 성공한 명령만 적어줘.
```

frontend/backend가 한 저장소면 한 번만 설치하고 `COMMANDS.md`에 명령별 작업 디렉터리를 적는다.

업데이트: `cd ~/harness && git pull` 후 같은 install 명령. 0.7에서 올라오는 경우는 [VERSION.md](./.engineering/team/VERSION.md)의 migration 절을 본다.

## 4. 검사

```bash
python .engineering/team/harness.py lint                      # 프로젝트 안에서 (CI에 그대로 넣는다)
python .engineering/team/harness.py lint --allow-placeholders # 문서를 채우는 동안
python ~/harness/.engineering/team/harness.py lint --project /path/to/my-project   # + 중앙 원본과의 drift
```

lint 스크립트가 snapshot에 들어 있어서 프로젝트 CI는 중앙 저장소 없이 실행할 수 있다.

| 검사 | 수준 |
|---|---|
| 필수 파일 누락 | error |
| root adapter를 직접 수정함 | error |
| `team/` 파일을 수정·추가함, 설치 버전이 다름 (중앙 checkout에서 실행 시) | error |
| project 문서의 미작성 placeholder | error |
| `DEV-*` 항목에 `risk:`가 없거나 형식이 틀림 | error |
| S1/S2 `DEV-*` 항목에 engineering review 기록이 없음 | error |
| Wiki page가 `index.md`에 없음, `sources`가 비어 있음 | error |
| Wiki `sources`의 `SRC-…`가 `MANIFEST.md`에 없음, `code:`/`doc:` 경로가 없음 | error |
| raw 파일이 `MANIFEST.md`에 없거나 내용이 바뀜 (sha256) | error |
| `AGENTS.md` 100줄 초과, team 문서의 깨진 링크 | error |
| project 문서의 깨진 링크, 완료된 plan이 `active/`에 남음 | warning |

한계: `review:`는 에이전트의 자기 신고다. lint는 기록이 있는지만 본다. 리뷰를 실제로 했는지는 검증하지 못한다.

## 5. 일상 흐름

`지식 뷰어에 그래프 탐색 화면을 추가해줘`라고 요청하면:

```text
1. 분류     FEATURE, S1 (여러 파일 + 새 화면, contract 변경 없음)
2. 읽기     COMMANDS, AGENT-NOTES, CONVENTIONS + HARNESS.md의 FEATURE 행
3. 구현     Coding Rules 13개, 기존 패턴을 따라
4. 검증     lint → test → build. 통과 전에는 리뷰로 넘어가지 않는다
            같은 실패에 수정 3회 실패 → 멈추고 TS 기록 + escalate
5. 리뷰     self review + REVIEW.md 4.1~4.10. finding을 고치면 영향받은 검증 재실행
6. 기록     DEVELOPMENT-LOG.md에 항목 추가 (risk: S1 / review: self, engineering)
```

진단에 비용이 든 장애는 `TROUBLESHOOTING.md`에, 범위 밖 문제는 `plans/TECH-DEBT.md`에 함께 남는다. S2 작업은 구현 전에 `plans/active/`에 ExecPlan을 만든다.

유지보수(code hygiene, doc gardening, wiki lint)는 사람이 요청할 때만 하고 기능 작업과 섞지 않는다.

## 6. 프로젝트만의 규칙

`.engineering/project/AGENT-NOTES.md`에 쓴다. `AGENTS.md`에 직접 쓰면 다음 install에서 사라진다(backup은 남는다).

```markdown
- 배포 전 반드시 ./scripts/preflight를 실행한다
- legacy/ 폴더는 리팩터링하지 않는다 (2026-09 폐기 예정)
```

## 7. 의도적으로 다루지 않는 것

- 에이전트 위임·오케스트레이션: 도구에 의존하게 되므로 각 도구 설정에서 한다.
- 모든 대화의 기록: 재사용 가치가 확인된 것만 남긴다. Wiki가 처음에 비어 있는 것은 정상이다.
- 세션 밖 운영 장애의 자동 수집.

## 8. 현재 상태

0.8은 0.7의 문서 30여 개와 스크립트 3개를 문서 3개와 스크립트 1개로 줄인 재구성이고, `0.8.0-rc.2`는 sample project pilot에서 드러난 공백을 보완했다. 다음은 아직 실사용으로 검증되지 않았다.

- 줄인 문서로 실제 프로젝트에서 에이전트의 준수율이 유지되는가 (0.7 pilot은 이전 구조에서 수행됨)
- LLM Wiki의 실제 Ingest/Query/promotion
- 여러 사람이 쓰는 팀에서의 장기 운영

## 9. Harness를 고칠 때

`.engineering/team/`을 고친 뒤 둘 다 실행한다. adapter를 고쳤으면 root의 사본도 같이 맞춘다(lint가 잡는다).

```bash
python .engineering/team/harness.py lint
python tests/test_harness.py
```

규칙을 문서에 더하기 전에 lint나 test로 강제할 수 있는지 먼저 본다.

`docs/harness-guide.html`은 규칙을 다시 서술한 것이므로, `.engineering/team/` 문서나 `harness.py`의 동작이 바뀌면 같은 변경에서 가이드도 고친다.
