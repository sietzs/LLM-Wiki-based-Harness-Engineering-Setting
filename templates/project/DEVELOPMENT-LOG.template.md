---
document_type: development-history
owner: "{{REQUIRED: team or role}}"
default_timezone: "{{REQUIRED: timezone, for example Asia/Seoul or UTC}}"
last_reviewed: "{{REQUIRED: YYYY-MM-DD}}"
---

# Project Development Log

## 1. 이 문서의 역할

기능 개발, 버그 수정, 리팩터링과 구조 변경을 날짜와 version 순서로 누적한다. Git이 파일 단위 변경을 보여준다면, 이 문서는 변경의 이유와 검증 결과를 사람이 빠르게 이해할 수 있게 정리한다.

에이전트는 [Automatic Development History](../team/core/DEVELOPMENT-LOGGING.md)의 기록 조건을 만족하면 별도 요청 없이 이 문서의 마지막에 항목을 추가하거나 현재 작업 항목을 갱신한다.

## 2. 빠른 검색

새 항목을 만들기 전에 날짜, component, version, task ID와 제목을 검색한다.

```bash
rg -n "<DEV-ID|version|component|task>" .engineering/project/DEVELOPMENT-LOG.md
```

## 3. 작성 규칙

- ID: `DEV-YYYYMMDD-NNN`
- 정렬: 오래된 항목부터 작성하고 새 항목은 문서 맨 아래에 추가
- version: 실제 project version을 사용하며 없으면 `unversioned`
- 같은 작업의 작은 후속 변경: 기존 항목의 `Update History`에 추가
- 검증하지 않은 항목: `not_run`과 이유를 명시
- 관련 장애: `TS-*` ID로 연결하고 진단 내용을 중복 복사하지 않음

## 4. 항목 Template

````markdown
## [DEV-YYYYMMDD-NNN] 사람이 이해하기 쉬운 변경 제목

### 한눈에 보기

| 항목 | 내용 |
|---|---|
| 날짜 | YYYY-MM-DD HH:mm TZ |
| 버전 | `before` → `after` 또는 `unversioned` |
| 종류 | feature / bugfix / refactor / architecture / test / docs / tooling / maintenance |
| 영역 | frontend, backend, API, database처럼 찾기 쉬운 component |
| 결과 | 이번 변경으로 달라졌거나 그대로 보존된 핵심 동작 한 문장 |

### Metadata

```yaml
id: DEV-YYYYMMDD-NNN
recorded_at: YYYY-MM-DD HH:mm TZ
change_type: feature|bugfix|refactor|architecture|test|docs|tooling|maintenance
status: completed|partial|rolled_back
component:
  - repository-relative/component
behavior_change: added|changed|preserved|removed
project_version_before: version|unversioned
project_version_after: version|unversioned
version_source: package.json|pyproject.toml|VERSION|tag-policy|none
harness_version: installed-version
related_task:
  - issue|plan|PR|commit|none
related_troubleshooting:
  - TS-YYYYMMDD-NNN|none
tags:
  - searchable-tag
```

### 왜 바꿨나요?

사용자 문제, 기술 부채 또는 변경 목적을 두세 문장으로 설명한다.

### 무엇이 바뀌었나요?

- component와 책임 단위의 핵심 변경
- 호환성, migration 또는 설정 변화
- 리팩터링이면 보존한 외부 동작

### 어떻게 확인했나요?

| 검증 | command/evidence | 결과 |
|---|---|---|
| targeted | `exact command` | passed / failed / not_run |
| broader | `exact command` | passed / failed / not_run |
| review | self / engineering review evidence | passed / findings |

실행하지 않은 검사는 이유와 남은 위험을 함께 적는다.

### 결정과 남은 일

- 주요 결정·trade-off:
- 남은 위험:
- 후속 작업:

### Update History

- YYYY-MM-DD HH:mm TZ — 최초 작성, 검증 결과와 상태 기록
````

## 5. Development History

<!-- 새 항목은 이 아래에 추가한다. -->

