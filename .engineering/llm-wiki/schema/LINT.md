# LLM Wiki Lint

## 1. 목적

Wiki의 structure, provenance, navigation, freshness와 semantic health를 검사한다. 이 schema는 검사 기준을 정의하고, 실제 운영 cadence는 `.engineering/team/maintenance/WIKI-LINT.md`를 따른다.

## 2. Lint Classes

### Deterministic

자동 판정 가능:

- required path/file 존재
- frontmatter schema와 page type
- duplicate ID
- broken internal link
- missing index entry
- orphan content page
- invalid source ID/path
- log heading format
- raw manifest/path/hash mismatch

### Evidence-based Heuristic

자동 candidate 제안 가능, review 필요:

- source revision 이후 related code 변경
- last updated가 freshness threshold 초과
- 매우 유사한 duplicate page
- claim에 citation이 부족해 보임
- hub/page link 불균형

### Semantic

사람 판단 필요:

- 실제 contradiction
- source가 claim을 충분히 지지하는지
- 새 concept/page 필요성
- outdated vs historically valid 구분
- inference의 타당성

## 3. Required Checks

### Structure

- SCHEMA/schema files 존재
- raw categories와 MANIFEST 존재
- wiki index/log/template 존재
- content path와 page_type 일치
- stable ID와 status 유효

### Navigation

- 모든 active content page가 index에 등록
- index link target 존재
- active page에 최소 하나의 meaningful inbound/outbound relationship 또는 명시적 standalone reason
- superseded page가 successor를 가리킴

### Provenance

- source ID가 manifest에 존재
- code/doc path pointer가 유효
- primary evidence 없는 circular Wiki citation 없음
- numeric/contract/root-cause claim에 citation 존재
- source scope/version과 claim이 일치

### Freshness

- related source supersession
- code/config/contract revision drift
- owner/updated metadata
- stale/candidate status가 index에 반영

### Semantic Health

- contradictory active claims
- duplicated subject
- missing relation
- unsupported generalization
- unresolved high-impact question/gap

## 4. Finding Format

```yaml
id: WIKI-LINT-{{YYYYMMDD-NNN}}
class: deterministic|heuristic|semantic
type: <broken-link/orphan/provenance/stale/contradiction/gap/...>
status: candidate|confirmed|resolved|accepted
severity: blocker|warning|info
pages: []
sources: []
evidence: <exact check/claims>
recommended_action: <repair/review/research/merge/split>
owner: <role>
```

## 5. Safe Auto-fixes

조건부 허용:

- 명백한 relative link 경로 보정
- content 변경에 이미 포함된 index metadata 동기화
- deterministic ordering/format
- schema가 요구하는 누락 없는 derived field

자동 수정 금지:

- contradiction resolution
- claim 의미 변경
- raw source 수정/삭제
- canonical project rule 수정
- page merge/split의 semantic 판단

## 6. Repair Workflow

1. lint finding을 reproduce한다.
2. authority와 underlying source를 확인한다.
3. smallest Wiki-only repair를 제안한다.
4. semantic 변경은 review한다.
5. page/index/log를 atomic update한다.
6. deterministic lint를 재실행한다.
7. finding status와 resolution evidence를 기록한다.

## 7. Health Report

```text
Pages scanned:
Raw sources checked:
Deterministic failures:
Heuristic candidates:
Semantic review items:
Auto-fixes applied:
Unscanned/unsupported areas:
```

숫자 감소만 목표로 삼지 않는다. finding을 숨기거나 page를 삭제해 health score를 개선하지 않는다.

## 8. Completion Gate

- deterministic blocker 해결 또는 명시적 accepted exception
- semantic candidate와 confirmed finding 구분
- raw/canonical/code 무단 수정 없음
- repair 후 index/log 일치
- unscanned 범위와 tool limitation 공개
