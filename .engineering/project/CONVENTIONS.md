---
document_type: project-canonical
owner: "harness-maintainer (개인)"
last_verified: "2026-08-29"
verification_source:
  - "기존 문서 스타일 실사 · scripts/lint-harness"
---

# Project Conventions

## 1. 목적

이 프로젝트에서 선택한 구현 관례를 기록한다. 일반적인 프로그래밍 조언을 반복하지 않고, 동등한 선택지 사이에서 일관성을 만드는 프로젝트 고유 규칙에 집중한다.

## 2. Repository Layout

| 경로 | 책임 | 허용 내용 | 금지 내용 |
|---|---|---|---|
| `core/ standards/ playbooks/ review/ verification/ maintenance/` | 하네스 규정 본문 | 규범 문서(md) | 프로젝트 사실 |
| `adapters/ templates/` | 설치 시 렌더·복사되는 원본 | 템플릿 | 완성 문서 |
| `scripts/` | install·update·lint | bash·python CLI | 규정 본문 |

파일 배치가 architecture boundary라면 [ARCHITECTURE.md](./ARCHITECTURE.md)에 정의하고 여기서는 naming/layout만 설명한다.

## 3. Naming

| 대상 | convention | 좋은 예 | 피할 예 |
|---|---|---|---|

generic `data`, `manager`, `helper`, `util`은 실제 책임을 표현할 때만 사용한다.

## 4. Error Handling

- domain error representation: 스크립트는 `die()`/exit 1 + 원인 한 줄
- boundary translation: 해당 없음 (단일 CLI 계층)
- user-facing error policy: 실패 원인과 다음 행동을 stderr 한 줄로

error를 log한 뒤 다시 던져 중복 기록하는지, 민감 정보가 노출되는지 프로젝트 실제 pattern을 명시한다.

## 5. Validation and Data Shapes


## 6. Logging and Observability


## 7. Async, Concurrency and Lifecycle


## 8. Tests


실행 명령은 [COMMANDS.md](./COMMANDS.md)에만 정의한다.

## 9. Comments and Documentation

- comment는 non-obvious 이유와 constraint를 설명한다.

## 10. Generated Code and Dependencies

- generation command: [COMMANDS.md](./COMMANDS.md)

## 11. Local Exceptions

| 규칙 | scope | reason/evidence | owner | expiry |
|---|---|---|---|---|

관찰되는 기존 위반은 자동으로 convention이 아니다. 승인된 규칙과 반복된 나쁜 패턴을 구분한다.
