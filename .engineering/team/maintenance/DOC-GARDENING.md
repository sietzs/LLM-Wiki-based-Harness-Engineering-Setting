# Documentation Gardening

## 1. 목적

Team/Project canonical docs와 실제 저장소·명령·운영 behavior의 drift를 찾아 작은 문서 수정 또는 명확한 code/task finding으로 연결한다.

Wiki의 파생 지식 건강성은 [WIKI-LINT.md](./WIKI-LINT.md)가 담당한다.

## 2. Scope

검사 대상:

- project STACK, ARCHITECTURE, CONVENTIONS, COMMANDS, CONSTRAINTS
- Harness navigation과 internal links
- README/API/setup/build/deploy/runbook
- owner, last_verified와 verification_source
- generated docs의 generation path

기본적으로 production behavior를 바꾸지 않는다. 코드가 문서와 다르면 어느 쪽이 잘못됐는지 [../core/AUTHORITY.md](../core/AUTHORITY.md)에 따라 판정한다.

## 3. Checks

- command가 clean/supported environment에서 실행되는가?
- 문서의 file/module/API/config가 실제 존재하는가?
- architecture dependency 설명과 structural reality가 일치하는가?
- 지원 runtime/dependency version이 current config와 같은가?
- user/operator behavior와 error/recovery 절차가 실제와 같은가?
- broken/redirected/orphan link가 있는가?
- owner/freshness metadata가 유효한가?
- 같은 규칙이 여러 문서에서 충돌하거나 복사되었는가?
- secret, token, 개인 절대경로와 stale temporary note가 있는가?

## 4. Workflow

1. 변경 빈도와 중요도가 높은 문서를 우선한다.
2. 각 claim의 authority와 verification source를 확인한다.
3. command/example은 가능한 범위에서 실제 실행한다.
4. 문서 defect와 code defect를 분류한다.
5. 작은 정확성 수정은 doc-only change로 만든다.
6. behavior/architecture 수정이 필요하면 별도 task와 risk tier를 만든다.
7. inbound link와 metadata를 함께 갱신한다.
8. link/Markdown/command check를 재실행한다.

## 5. Finding Classification

- **stale-doc**: code/source는 맞고 문서가 오래됨
- **suspected-code-drift**: canonical 의도와 code가 다름
- **broken-navigation**: link/index/orphan 문제
- **unverified-command**: 실행 근거가 없거나 실패
- **missing-ownership**: owner/freshness 책임 없음
- **duplicate-authority**: 동일 규칙이 여러 canonical 위치에 존재

## 6. Completion Gate

- 수정한 claim이 evidence와 일치한다.
- command/link/example 검증 상태가 사실대로 기록되었다.
- code behavior change가 doc-only diff에 섞이지 않았다.
- owner/freshness와 inbound links가 필요한 범위에서 갱신되었다.
- unresolved code drift가 별도 task로 추적된다.

## 7. Cadence

초기 권장: 격주, major release 전, tool/runtime upgrade 후. 실제 stale finding 비율로 조정한다.

## 8. Anti-patterns

- code가 현재 실행된다는 이유로 canonical architecture를 자동 변경
- 확인하지 않은 command에 last_verified 날짜만 갱신
- doc cleanup PR에 production refactor 포함
- 동일 설명을 여러 README에 복사
- Wiki synthesis를 primary source로 삼아 canonical doc 수정
