# Agent Adapters

## 목적

이 디렉터리는 중앙 Team Engineering Harness를 실제 프로젝트의 코딩 에이전트 진입점으로 연결하는 얇은 adapter template을 제공한다.

Adapter는 팀 표준 자체가 아니다. 실제 규칙은 프로젝트에 설치된 `.engineering/team/`과 `.engineering/project/`에 있다.

## Templates

- `AGENTS.template.md` → 프로젝트 root `AGENTS.md`
- `CLAUDE.template.md` → 프로젝트 root `CLAUDE.md`
- `OTHER-AGENT.template.md` → Cursor, Copilot 또는 향후 agent의 instruction 형식에 맞게 변환

## Automated Installation

프로젝트 저장소에는 다음 명령으로 설치한다.

```bash
./scripts/install --project "/absolute/path/to/project"
```

설치 후 project template을 검증된 사실로 채우고 검사한다.

```bash
./scripts/lint-harness --project "/absolute/path/to/project"
```

중앙 release를 갱신한 뒤에는 project-owned 기록을 보존하는 update를 사용한다.

```bash
./scripts/update --project "/absolute/path/to/project"
```

## Manual Installation Contract

script를 실행할 수 없는 환경에서만 다음 순서를 수동으로 적용한다.

1. release된 Harness의 `VERSION.md`, `core/`, `standards/`, `playbooks/`, `verification/`, `review/`, `maintenance/`를 프로젝트 `.engineering/team/`에 복사한다. 원본 revision도 version lock에 기록한다.
2. `templates/project/*.template.md`를 `.engineering/project/` 아래 실제 이름에서 `.template`을 제거해 복사하고 검증된 프로젝트 사실로 채운다. `TROUBLESHOOTING.template.md`와 `DEVELOPMENT-LOG.template.md`도 각각 실제 누적 문서로 설치한다.
3. `templates/plans/`를 `.engineering/plans/`의 초기 template/register로 복사한다.
4. `templates/llm-wiki/`를 `.engineering/llm-wiki/`로 복사한다.
5. `AGENTS.template.md`를 root `AGENTS.md`로 복사하고 placeholder를 치환한다.
6. Claude Code를 사용하면 `CLAUDE.template.md`를 root `CLAUDE.md`로 복사한다.
7. 상대 링크, placeholder, project commands와 adapter line count를 검증한다.

## Managed vs Project-owned Areas

| 대상 | 소유자 | 업데이트 규칙 |
|---|---|---|
| root `AGENTS.md` 전체 | 중앙 template | update가 교체 (변경 시 timestamp backup) |
| root `CLAUDE.md` 전체 | 중앙 template | update가 교체 (변경 시 timestamp backup) |
| `.engineering/project/AGENT-NOTES.md` | 프로젝트 | 프로젝트 커스텀 규칙; update가 덮어쓰지 않음 |
| `.engineering/team/` | 중앙 Harness snapshot | 프로젝트에서 직접 수정 금지 |
| `.engineering/project/` | 프로젝트 | 중앙 update가 덮어쓰지 않음 |
| `.engineering/project/TROUBLESHOOTING.md` | 프로젝트 agent/팀 | qualifying failure에서 자동 append/update, 중앙 update가 덮어쓰지 않음 |
| `.engineering/project/DEVELOPMENT-LOG.md` | 프로젝트 agent/팀 | qualifying change 완료 시 자동 append/update, 중앙 update가 덮어쓰지 않음 |
| `.engineering/plans/` | 프로젝트 작업 | 보존 |
| `.engineering/llm-wiki/` | 프로젝트 knowledge workflow | raw immutability를 지키며 보존 |

## Adapter Quality Gate

- 100줄 이하이며 권장 30~80줄
- 전체 standard, playbook 또는 review checklist를 복사하지 않음
- 상대경로만으로 설치된 Harness에 도달
- task type/risk tier와 minimal context 획득 방법이 명확
- deterministic verification → semantic review 순서를 명시
- qualifying failure를 automatic troubleshooting workflow로 route
- qualifying completed change를 automatic development history workflow로 route
- `.engineering/team/`과 기존 Wiki raw의 read-only 경계를 명시
- 완료 보고 조건과 escalation boundary를 가리킴

## Update Rule

adapter에서 반복되는 실패가 발견되어도 즉시 문장을 추가하지 않는다. 먼저 다음을 판단한다.

- routing 문제 → `core/TASK-ROUTING.md`
- risk 문제 → `core/RISK-TIERS.md`
- 품질 기준 → `standards/`
- task 절차 → `playbooks/`
- 반복 invariant → lint/test/tool

Adapter에는 모든 task에 항상 필요한 routing 정보와 hard boundary만 남긴다.
