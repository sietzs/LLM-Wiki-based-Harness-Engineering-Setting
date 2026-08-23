# Wiki

## 목적

이 디렉터리는 Raw Sources, Project Canonical Docs, live code와 검증 결과를 바탕으로 에이전트가 유지하는 persistent synthesis다.

## Start Here

Query는 항상 [index.md](./index.md)에서 시작한다. 최근 변경 history가 필요한 경우에만 [log.md](./log.md)를 읽는다.

새 page는 [_PAGE-TEMPLATE.md](./_PAGE-TEMPLATE.md)를 복사하고 [../schema/PAGE-TYPES.md](../schema/PAGE-TYPES.md)와 [../schema/PROVENANCE.md](../schema/PROVENANCE.md)를 적용한다.

## Categories

- `architecture/`: 여러 component를 가로지르는 구조와 flow synthesis
- `components/`: component 책임, contract, state와 관계
- `decisions/`: 승인 decision의 context, rationale와 consequence
- `concepts/`: 프로젝트 고유 domain/technical concept
- `incidents/`: source-backed incident root cause와 prevention
- `constraints/`: 제약의 배경, 영향과 control synthesis
- `patterns/`: 반복 검증된 project-specific pattern과 trade-off

## Write Rules

- Schema operation 또는 Knowledge Promotion Gate 없이 자동 작성하지 않는다.
- 중요한 claim은 underlying primary evidence를 가진다.
- Wiki가 canonical rule을 새로 만들거나 override하지 않는다.
- 기존 page update를 새 page 생성보다 우선한다.
- content 변경과 index/log 갱신을 같은 change에서 수행한다.
- uncertainty, stale와 contradiction을 숨기지 않는다.

## Infrastructure Files

다음은 content page가 아니며 일반 page frontmatter를 사용하지 않는다.

- `README.md`
- `index.md`
- `log.md`
- `_PAGE-TEMPLATE.md`
