# Wiki Lint

## 1. 목적

LLM Wiki의 지식 건강성을 검사한다. Product code refactor나 canonical policy 변경을 수행하는 작업이 아니다.

## 2. Scope

입력:

- `.engineering/llm-wiki/SCHEMA.md`
- `schema/` 규칙
- `wiki/index.md`, `wiki/log.md`와 Wiki pages
- provenance가 가리키는 raw/canonical/code evidence

수정 가능:

- 명백한 broken Wiki link
- index metadata와 schema-conformant Wiki content
- lint finding/status/log

수정 금지:

- 기존 raw source
- production code
- team standard와 project canonical rule의 의미

## 3. Checks

### Structural

- required frontmatter와 page type
- duplicate page ID/title
- broken link와 invalid category
- index 누락과 orphan page
- log entry format와 chronological integrity

### Provenance

- source pointer 누락 또는 존재하지 않는 target
- Wiki page만 순환 인용
- claim 범위와 source 범위 불일치
- source version/date 누락

### Freshness

- source/code가 page 이후 변경됨
- superseded source를 active claim이 계속 사용
- last_verified/updated가 policy를 초과

### Semantic Health

- 동시에 참일 수 없어 보이는 claims
- 같은 entity/concept의 중복·분산 page
- 중요한 개념인데 own page/link가 없음
- evidence가 없는 generalization
- 해결되지 않은 knowledge gap

Semantic contradiction은 모델이 자동 확정·수정하지 않고 candidate finding으로 제안한다.

## 4. Workflow

1. schema와 index를 읽는다.
2. deterministic structural/provenance check를 실행한다.
3. 변경되거나 stale 가능성이 높은 page를 우선 표본 검사한다.
4. semantic finding에 정확한 두 claim과 source를 첨부한다.
5. safe auto-fix와 review-required fix를 분리한다.
6. 수정 시 index와 append-only log를 갱신한다.
7. lint를 재실행한다.

## 5. Finding Format

```yaml
id: wiki-lint-YYYYMMDD-NNN
type: broken_link|orphan|missing_provenance|stale|contradiction|gap
status: candidate|confirmed|resolved
pages: []
evidence: []
impact: <why it matters>
recommended_action: <repair, verify, merge, split, research>
requires_human_judgment: true|false
```

## 6. Completion Gate

- deterministic errors가 해결되거나 명시적 backlog에 있음
- semantic finding이 evidence와 함께 candidate/confirmed로 구분됨
- raw/canonical/code가 무단 수정되지 않음
- index/log가 실제 Wiki 상태와 일치
- lint 결과와 미검사 범위가 기록됨

## 7. Cadence

초기에는 월 1회와 대규모 ingest 후 실행한다. page 수, stale rate와 finding 처리 비용을 근거로 조정한다.

## 8. Anti-patterns

- contradiction을 모델 판단만으로 사실 확정
- 오래되었다는 이유만으로 history 삭제
- 모든 page를 매번 rewrite해 불필요한 churn 생성
- Wiki lint 중 code refactor 수행
- index가 있다는 이유로 orphan/provenance 검사를 생략
