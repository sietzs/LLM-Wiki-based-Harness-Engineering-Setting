# LLM Wiki Schema

## 1. 목적

이 문서는 프로젝트 LLM Wiki의 최상위 configuration이다. Raw Sources, Wiki와 Schema의 경계, 권한, page lifecycle과 Ingest/Query/Lint operation을 정의한다.

LLM Wiki는 raw document retrieval의 대체 이름이 아니다. 새 source와 질문에서 얻은 durable knowledge를 기존 지식과 연결해 유지하는 persistent, compounding artifact다.

## 2. Three-layer Architecture

```text
Raw Sources (immutable evidence)
          │
          │ Ingest
          ▼
Wiki (derived, linked synthesis) ← Query / Knowledge Promotion
          │
          │ governed by
          ▼
Schema (structure, provenance, workflows, lint)
```

### 2.1 Raw Sources

위치: `raw/`

- 승인된 requirement, design input, incident report와 external reference snapshot
- 원문에 가장 가까운 source of truth
- 에이전트는 기존 raw 파일을 수정하거나 삭제하지 않는다.
- 정정/새 버전은 기존 파일을 덮어쓰지 않고 새 snapshot으로 추가한다.
- 모든 raw source는 `raw/MANIFEST.md`에 등록한다.

### 2.2 Wiki

위치: `wiki/`

- 에이전트가 schema 안에서 생성·수정하는 파생 지식
- 원문 요약뿐 아니라 component, concept, decision, constraint, incident와 pattern의 관계를 누적
- claim은 provenance를 통해 raw/canonical/code/execution evidence로 돌아갈 수 있어야 한다.
- Wiki는 team standard 또는 project canonical docs를 override하지 않는다.

### 2.3 Schema

위치: `SCHEMA.md`, `schema/`

- page type과 metadata
- provenance와 claim status
- ingest/query/lint workflow
- index/log update contract

Schema 변경은 모든 page 해석에 영향을 줄 수 있으므로 일반 Wiki edit와 분리해 review한다.

## 3. Software Engineering Adaptation

실제 project code와 canonical docs는 Wiki Raw Sources와 다른 evidence plane이다.

```text
Mutable Live Code ─────────────┐
Project Canonical Docs ────────┼─→ source-backed Wiki synthesis
Approved Immutable Raw ────────┘
```

- `src/`는 mutable live codebase이며 `raw/`가 아니다.
- Project Canonical Docs는 현재 따라야 할 architecture, command와 constraint를 정의한다.
- Wiki는 여러 evidence 사이의 관계와 rationale를 축적한다.
- 충돌은 `.engineering/team/core/AUTHORITY.md`를 적용한다.

## 4. Directory Contract

```text
llm-wiki/
├── SCHEMA.md
├── schema/
│   ├── PAGE-TYPES.md
│   ├── PROVENANCE.md
│   ├── INGEST.md
│   ├── QUERY.md
│   └── LINT.md
├── raw/
│   ├── README.md
│   ├── MANIFEST.md
│   ├── requirements/
│   ├── design-inputs/
│   ├── incident-reports/
│   └── external-references/
└── wiki/
    ├── README.md
    ├── index.md
    ├── log.md
    ├── _PAGE-TEMPLATE.md
    ├── architecture/
    ├── components/
    ├── decisions/
    ├── concepts/
    ├── incidents/
    ├── constraints/
    └── patterns/
```

## 5. Write Permissions

| 영역 | 기본 Agent 권한 | 허용 workflow |
|---|---|---|
| `SCHEMA.md`, `schema/` | read-only | 명시적 schema change review |
| 기존 `raw/` 파일 | read-only | 수정/삭제 금지 |
| 새 raw snapshot | 제안 가능 | 승인된 Ingest만 추가 |
| `raw/MANIFEST.md` | Ingest에서 갱신 | source 등록과 동시에 |
| `wiki/` content page | read/write | Ingest, promotion, reviewed repair |
| `wiki/index.md` | content change와 함께 갱신 | 같은 change에서 |
| `wiki/log.md` | append-only | operation마다 entry 추가 |

## 6. Page Identity

Content page는 stable `id`를 가진다.

```yaml
id: component-subscription-registry
page_type: component
title: Subscription Registry
status: active
created: 2026-08-19
updated: 2026-08-19
owners:
  - platform-team
tags:
  - websocket
  - lifecycle
source_ids:
  - SRC-2026-001
```

규칙:

- `id`는 소문자 kebab-case이며 rename 후에도 가능한 한 유지한다.
- path는 page type 디렉터리와 일치한다.
- title은 사람이 읽는 현재 이름이다.
- entity 이름 변경만으로 새 page를 만들지 않는다.
- `index.md`, `log.md`, `README.md`, `_PAGE-TEMPLATE.md`는 content page metadata 대상이 아니다.

## 7. Page Status

- `active`: 현재 evidence와 일치하는 usable synthesis
- `candidate`: 추가 확인 또는 review가 필요한 claim 포함
- `stale`: source/code 변화로 최신성을 보장하지 못함
- `contradicted`: 상충 evidence가 확인되었으나 resolution 전
- `superseded`: 새 page/decision이 대체했으며 history로 보존
- `archived`: 더 이상 active navigation 대상이 아니나 기록 보존

상태 변경은 `wiki/log.md`에 이유와 evidence를 기록한다.

## 8. Required Content Properties

모든 content page는:

- 한 가지 명확한 subject와 page type을 가진다.
- summary에서 현재 이해와 범위를 짧게 설명한다.
- 중요한 claim에 provenance를 연결한다.
- related pages를 실제 관계 설명과 함께 링크한다.
- uncertainty, contradiction와 stale risk를 숨기지 않는다.
- source text를 길게 복사하지 않고 pointer + synthesis를 제공한다.

세부 필드는 [schema/PAGE-TYPES.md](./schema/PAGE-TYPES.md)를 따른다.

## 9. Operations

### Ingest

새 raw source를 승인·등록하고 key claim을 기존 Wiki와 reconcile한다. [schema/INGEST.md](./schema/INGEST.md)

### Query

`index.md`에서 관련 page를 선택하고 source를 검증해 답한다. durable한 새 synthesis는 별도 promotion gate를 거친다. [schema/QUERY.md](./schema/QUERY.md)

### Lint

structure, provenance, freshness, contradiction, orphan와 gap을 검사한다. [schema/LINT.md](./schema/LINT.md)

## 10. Atomic Update Contract

하나의 Wiki content 변경은 가능한 한 같은 change에서 다음을 완료한다.

1. content page 생성/수정
2. related page의 필요한 cross-link 갱신
3. `wiki/index.md` catalog 갱신
4. `wiki/log.md` append
5. provenance와 link lint

부분 실패 시 index/log만 앞서 반영하지 않는다. Git diff에서 한 operation으로 review 가능해야 한다.

## 11. Index and Log

### `wiki/index.md`

현재 Wiki content를 찾기 위한 content-oriented catalog다.

- page type별 link
- 한 줄 summary
- status, updated와 주요 source
- query가 시작하는 첫 위치

### `wiki/log.md`

Wiki가 언제 왜 바뀌었는지 남기는 chronological append-only history다.

- ingest, promotion, lint, repair, status change
- 기존 entry 수정/재정렬 금지
- 단순 Unix 도구로 검색 가능한 heading 형식

Index를 history로, log를 현재 catalog로 사용하지 않는다.

## 12. Authority and Contradictions

- Wiki claim이 canonical project rule과 다르면 canonical을 자동 변경하지 않는다.
- actual code가 canonical doc과 다르면 어느 쪽이 defect/stale인지 판정한다.
- 의미론적 contradiction은 모델 단독 판단으로 확정하지 않는다.
- confirmed conflict는 page status, exact claims, provenance와 owner decision을 기록한다.

## 13. Privacy and Security

- secret, credential, access token을 Raw/Wiki에 저장하지 않는다.
- 개인정보와 고객 데이터는 목적에 필요한 최소 범위만, 프로젝트 정책에 따라 처리한다.
- log/incident source snapshot 전 redaction과 보존 정책을 확인한다.
- 외부 source의 license/copyright와 내부 배포 권한을 확인한다.

## 14. Completion Gate for Wiki Changes

- schema와 page type 준수
- source/claim provenance 유효
- unsupported generalization 없음
- canonical authority와 충돌 처리됨
- index와 append-only log 갱신
- broken/orphan link 없음
- raw source 기존 파일 무변경
