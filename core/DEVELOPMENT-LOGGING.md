# Automatic Development History

## 1. 목적

기능 개발, 버그 수정, 리팩터링과 구조 변경의 이유와 검증 결과를 Git과 별개의 Markdown 이력으로 남긴다. Git은 파일이 어떻게 달라졌는지 보여주고, 이 기록은 사람이 나중에 `왜 바꿨는지`, `어떤 동작을 지켰는지`, `무엇으로 확인했는지` 빠르게 이해하도록 돕는다.

기본 저장 위치:

```text
.engineering/project/DEVELOPMENT-LOG.md
```

## 2. “자동”의 의미

에이전트가 qualifying change를 완료하면 사용자의 별도 요청을 기다리지 않고 기존 기록을 검색한 뒤 새 항목을 append하거나 같은 작업 항목을 갱신한다.

이 기능은 Git hook이나 실행 중인 프로그램을 백그라운드 감시하는 기능이 아니다. Harness instruction을 읽고 작업하는 에이전트가 현재 세션에서 관찰하고 검증한 사실을 정리하는 방식이다.

## 3. 기록 대상

다음 중 하나에 해당하고 실제 저장소 변경이 완료되면 MUST 기록한다.

- 사용자에게 보이는 기능 또는 동작의 추가·변경
- 재현 가능한 버그의 수정
- 외부 동작을 보존하는 비단순 리팩터링
- architecture, data model, public contract 또는 dependency boundary 변경
- build, test, 배포, 개발 환경이나 운영 절차의 의미 있는 변경
- 지원 runtime, framework 또는 핵심 dependency version 변경
- 관련 troubleshooting 항목을 해결하거나 영구 예방 조치를 추가한 변경

다음은 기본적으로 기록하지 않는다.

- 오탈자, 공백, 의미 없는 format 정리
- 생성 파일만 다시 만든 변경
- 실제 반영되지 않고 폐기된 실험
- 같은 작업 항목에 이미 설명된 작은 후속 수정

작은 후속 수정은 새 ID를 만들지 않고 기존 항목의 update history에 합친다.

## 4. 날짜와 버전 규칙

- ID는 `DEV-YYYYMMDD-NNN` 형식을 사용한다.
- 날짜와 시각은 문서의 `default_timezone`을 사용한다.
- `project_version_before`와 `project_version_after`는 package manifest, release file, tag 정책처럼 프로젝트가 실제로 사용하는 근거에서 읽는다.
- 작업이 version을 바꾸지 않았다면 before와 after에 같은 값을 기록한다.
- version 체계가 없으면 `unversioned`를 사용한다. 기록을 위해 임의 version을 만들거나 bump하지 않는다.
- Harness 설치 version은 `harness_version`에 별도로 기록한다.

## 5. 자동 기록 Workflow

```text
Qualifying change completed
  → 같은 task/change 항목 검색
  → 새 DEV ID 생성 또는 기존 항목 선택
  → 날짜·version·목적·변경 내용 정리
  → 실제 verification evidence 기록
  → 관련 TS/plan/issue 연결
  → DEVELOPMENT-LOG.md 맨 아래에 append/update
```

기록은 구현과 검증이 끝난 뒤, 최종 완료 보고 전에 작성한다. 검증을 실행하지 않았다면 통과한 것처럼 쓰지 않고 `not_run`과 이유를 남긴다.

## 6. Troubleshooting과 연결

두 기록은 역할이 다르다.

- `TROUBLESHOOTING.md`: 문제의 증상, 진단 과정, 근본 원인, 해결과 재발 방지
- `DEVELOPMENT-LOG.md`: 완성된 변경의 목적, 범위, version과 검증 결과

문제를 해결하면서 코드도 바뀌었다면 두 문서를 모두 갱신하고 `related_troubleshooting`과 `related_development_change`로 서로 연결한다. 긴 진단 내용을 Development Log에 복사하지 않는다.

## 7. 작성 품질과 안전

MUST:

- commit 메시지보다 이해하기 쉬운 제목과 한 문장 결과를 쓴다.
- 바뀐 파일 전체보다 component와 behavior를 중심으로 설명한다.
- `behavior_change`를 `added`, `changed`, `preserved`, `removed` 중 하나로 명시한다.
- 실행한 command와 결과를 정확히 적는다.
- 중요한 trade-off, migration, compatibility와 rollback 정보를 남긴다.
- secret, credential, 개인정보와 민감한 log를 기록하지 않는다.

MUST NOT:

- diff나 commit 목록을 그대로 복사한다.
- 검증하지 않은 내용을 성공으로 기록한다.
- Git history를 대체한다는 이유로 commit·PR 연결을 생략하도록 강제한다.
- 과거 항목을 조용히 삭제하거나 사건 순서를 다시 쓰지 않는다.

## 8. Completion Gate

qualifying change는 다음을 만족해야 완료할 수 있다.

- 새 `DEV-*` 항목이 생성되었거나 현재 작업의 기존 항목이 갱신되었다.
- 날짜, project version, change type과 component가 기록되었다.
- 변경 이유, 결과와 behavior 영향이 구분되었다.
- 실제 verification과 미실행 검사가 기록되었다.
- 관련 troubleshooting, plan, issue 또는 release가 있으면 연결되었다.
- 최종 보고에 Development Log ID 또는 기록 제외 이유가 포함되었다.

