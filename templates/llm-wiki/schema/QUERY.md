# Query Workflow

## 1. 목적

전체 raw/Wiki를 매번 다시 읽지 않고, `wiki/index.md`에서 관련 누적 지식을 선택하고 필요한 source를 검증해 질문에 답한다.

## 2. Query Contract

질문 시작 시 식별:

- 사용자의 실제 decision/outcome
- 필요한 최신성·정확성 수준
- project version/environment/time scope
- canonical rule, actual behavior, history/synthesis 중 어떤 답이 필요한지

## 3. Workflow

### Step 1. Check Authority Need

현재 명령, architecture constraint 또는 actual behavior가 질문이면 Project Canonical Docs와 code/test가 우선이다. Wiki는 navigation과 rationale로 사용한다.

### Step 2. Read Index First

`wiki/index.md`의 category, summary, status, updated와 source 정보를 보고 candidate page를 고른다.

### Step 3. Select Minimal Pages

일반적으로 1~몇 개 page부터 시작한다. 질문과 직접 관련 없는 category를 preload하지 않는다.

### Step 4. Follow Relationships Deliberately

결정, component, incident 또는 constraint 관계가 답에 필요할 때만 link를 따라간다. graph traversal 자체가 목적이 아니다.

### Step 5. Verify Critical Claims

중요한 architecture/contract/number/date/root cause는 provenance source를 실제 확인한다. stale/candidate/contradicted page는 확정 사실처럼 사용하지 않는다.

### Step 6. Expand to Raw/Code When Needed

다음 경우 source로 내려간다.

- 고위험 decision
- Wiki freshness 불확실
- conflicting claims
- exact quote/contract/version 필요
- actual runtime behavior 질문

### Step 7. Synthesize Answer

구분:

- confirmed facts
- derived inference
- unresolved contradiction/question
- applicability scope와 date/version

### Step 8. Decide Output and Promotion

답변은 대화, Markdown analysis, comparison, plan 등 질문에 맞게 제공한다. durable한 새 synthesis가 생겼어도 자동 기록하지 않고 `.engineering/team/core/KNOWLEDGE-PROMOTION.md`를 적용한다.

## 4. Query Modes

### Lookup

하나의 component/decision/constraint에 대한 현재 summary. Index → page → critical source 확인.

### Cross-source Synthesis

여러 page/source의 관계, 변화 또는 trade-off 분석. claim별 provenance와 inference 구분 필수.

### Historical

“언제 무엇을 왜 알게 되었는가”. `wiki/log.md`, decision/incident page와 supersession history를 사용한다.

### Gap Analysis

알려진 page와 source를 기준으로 모순, 누락 evidence와 조사 질문을 제안한다. absence of page를 absence of fact로 단정하지 않는다.

## 5. Citation in Answers

가능하면 repo-relative source/page link와 정확한 section/symbol을 사용한다. Wiki page를 cited source로 사용할 때도 중요한 claim은 underlying provenance를 제시한다.

## 6. Stale and Contradicted Knowledge

- stale: 사용 전 source/code 재검증
- candidate: 확정과 가설 분리
- contradicted: 양쪽 claim/evidence와 resolution 필요성 제시
- superseded: historical 질문 외에는 active successor 사용

## 7. Query Log

모든 단순 질문을 log에 기록하지 않는다. 다음 경우에만 append한다.

- durable synthesis가 Wiki에 승격됨
- contradiction/gap이 새 finding으로 등록됨
- 중요한 project decision을 위해 source set을 확정함
- 반복 query가 index/schema 개선을 요구함

## 8. Completion Gate

- index-first와 minimal page selection을 사용함
- 질문의 authority type을 구분함
- critical claim source를 필요한 깊이로 확인함
- fact/inference/uncertainty를 구분함
- scope와 freshness를 공개함
- Wiki write가 있으면 promotion/index/log/lint를 완료함

## 9. Anti-patterns

- 전체 Wiki/raw를 매 질문마다 읽기
- search hit 수를 truth ranking으로 사용
- Wiki summary를 public contract의 유일한 근거로 사용
- query answer를 자동으로 새 page로 저장
- source에 없는 연결을 confidence만으로 확정
