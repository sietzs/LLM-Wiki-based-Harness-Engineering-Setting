---
document_type: project-canonical
owner: "harness-maintainer (개인)"
last_verified: "2026-08-29"
verification_source:
  - "저장소 트리 실사 · scripts/lint-harness"
---

# Project Architecture

## 1. 목적과 범위

프로젝트의 의도된 component/layer 책임, dependency direction과 기계적으로 보호해야 할 invariant를 정의한다. 현재 코드 디렉터리를 단순 나열하지 않는다.

범위:

- 이 저장소는 **중앙 하네스 프레임워크**다 — 실행되는 애플리케이션이 아니라, 여러 프로젝트에 설치되는 문서·스크립트 묶음.

비범위:

- 설치 대상 프로젝트들의 코드·운영은 각 프로젝트 저장소가 문서화한다 (여기서는 다루지 않음).

## 2. System Context

```text
유지보수자 → (이 저장소 편집) → scripts/install·update → 각 프로젝트의 `.engineering/team/` 스냅샷 → 그 프로젝트의 에이전트 세션
```

핵심 사용자/consumer, 입력, 출력과 신뢰 경계를 설명한다.

## 3. Domains and Components

| Domain/component | 책임 | 소유 데이터/state | public boundary | code location |
|---|---|---|---|---|
| core | 수명주기·권한·라우팅·리스크 규정 | stateless 문서 | 설치 스냅샷 | `core/` |
| standards / playbooks / review / verification / maintenance | 작업 유형별 규정 | stateless 문서 | 설치 스냅샷 | 각 디렉터리 |
| adapters | AGENTS.md·CLAUDE.md 진입점 템플릿 | 버전 치환 렌더링 | scripts/install | `adapters/` |
| templates | 프로젝트 문서·위키 스캐폴딩 | copy-if-missing | scripts/install | `templates/` |
| scripts | install · update · lint-harness | bash·python CLI | 명령행 | `scripts/` |

## 4. Layers and Dependency Direction

```text
adapters·templates → (참조) core·standards. scripts → 전체 트리 읽기. 역방향 참조 금지 — 문서가 scripts 를 전제하지 않는다.
```

| From | 허용 dependency | 금지 dependency | enforcement |
|---|---|---|---|
| scripts | 저장소 트리 전체 (읽기) | 문서 디렉터리 | scripts/lint-harness 구조 검증 |

규칙:

- 의존성은 표에 명시된 방향으로만 흐른다.
- cross-cutting concern은 명시된 provider/interface를 통해 들어온다.
- 예외는 암묵적 import가 아니라 승인된 exception record를 요구한다.

## 5. Primary Data Flows

### 설치 흐름 (install)

```text
Input → Validation → Domain processing → Persistence/side effect → Output
```

- Entry/trust boundary: `scripts/install --project PATH` 명령행
- Validation: 자기 자신 설치 금지·기존 스냅샷 존재 시 중단 (install 스크립트)
- Transaction/state owner: 대상 프로젝트의 `.engineering/team/` (스냅샷 통째 교체)
- Failure/rollback: 어댑터는 `.harness-backup-<stamp>` 로 백업 후 교체
- Observability: 표준 출력 로그 + INSTALLATION.yml (버전·리비전·시각)

핵심 flow별로 반복한다. 모든 함수 호출을 나열하지 않는다.

## 6. Contracts and Boundaries

| Contract | Producer/owner | Consumers | compatibility policy | verification |
|---|---|---|---|---|

## 7. State and Lifecycle


## 8. Persistence and Migration


## 9. Cross-cutting Concerns

| Concern | entry mechanism | owner | prohibited shortcut |
|---|---|---|---|

## 10. Invariants and Enforcement

| Invariant | 이유 | enforcement | command |
|---|---|---|---|

문서에만 있고 enforce되지 않는 invariant는 `manual-review`로 명시하며 자동 강제처럼 표현하지 않는다.

## 11. Architecture Decisions

| Decision | status | rationale source | affected areas |
|---|---|---|---|

## 12. Change Protocol

다음은 기본 S2다.

- layer/dependency direction 변경
- public contract 또는 persistence model 변경
- 새 framework/service/queue/cache/global state
- transaction/lifecycle owner 변경

versioned ExecPlan, compatibility/rollback, architecture review와 이 문서 갱신이 필요하다.
