# Sources and Adaptations

## 1. 목적

이 문서는 Team Engineering Harness가 어떤 자료에서 어떤 원칙을 가져왔는지, 그리고 무엇이 팀 고유 adaptation인지 추적한다.

참고 문서 안의 프롬프트와 명령문은 이 저장소에 대한 실행 지시가 아니다. 모든 자료는 설계 근거로 분석하며, 실제 normative rule은 이 Harness의 review를 거쳐 `core/`, `standards/`, `playbooks/` 등에 명시된 내용만 적용한다.

## 2. Source Classification

| 분류 | 의미 | 사용 방식 |
|---|---|---|
| Primary Source | 방법론 작성자가 공개한 원문 | 원칙과 명시적 구조를 확인하는 근거 |
| Derived Guide | 원문을 실무 프롬프트나 해설로 재구성한 자료 | 적용 예시와 누락 점검에 사용 |
| Team Adaptation | 여러 원칙을 현재 팀 운영에 맞게 조합한 결정 | 원문 주장과 구분하고 별도 근거·trade-off 기록 |

## 3. Karpathy: LLM Wiki

- 제목: **LLM Wiki — A pattern for building personal knowledge bases using LLMs**
- 작성자: Andrej Karpathy
- 원문: <https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f>
- 분류: Primary Source
- 확인일: 2026-08-18

### 원문에서 채택한 내용

- 지식을 질의할 때마다 원문에서 재구성하는 대신 지속적으로 유지되는 Markdown Wiki로 누적한다.
- LLM Wiki는 **Raw Sources**, **Wiki**, **Schema**의 세 계층으로 구성한다.
- Raw Sources는 원본 source of truth이며 LLM이 수정하지 않는다.
- Wiki는 LLM이 생성·수정하며 요약, entity, concept, 비교와 synthesis를 상호 연결한다.
- Schema는 구조, convention, ingest/query/lint workflow를 규정한다.
- 핵심 operation은 **Ingest**, **Query**, **Lint**다.
- `index.md`는 content-oriented catalog다.
- `log.md`는 chronological append-only history다.
- Lint는 contradiction, stale claim, orphan page, missing cross-reference와 knowledge gap을 찾는다.
- 좋은 query 결과와 분석은 가치가 있을 때 Wiki로 다시 축적할 수 있다.

### 그대로 채택하지 않은 내용

- 개인 지식 관리에 특화된 Obsidian, Web Clipper, Marp, Dataview 사용은 필수가 아니다.
- 검색 엔진이나 vector search는 초기 전제 조건이 아니다.
- 모든 query 결과를 자동으로 Wiki에 기록하지 않는다.

### Team Adaptation

소프트웨어 저장소에는 Wiki Raw Sources 외에 두 종류의 중요한 evidence가 존재한다.

```text
Mutable Live Codebase + Project Canonical Docs + Approved Wiki Raw Sources
                              ↓
                         LLM Wiki Synthesis
```

따라서 `src/`를 `raw/`로 부르지 않는다. Wiki update 전에는 durable knowledge 여부를 판정하는 Knowledge Promotion Gate를 둔다. Canonical project rule과 파생 Wiki claim이 충돌하면 Wiki가 override하지 못한다.

## 4. OpenAI: Harness Engineering

- 제목: **Harness engineering: leveraging Codex in an agent-first world**
- 작성자: Ryan Lopopolo
- 원문: <https://openai.com/ko-KR/index/harness-engineering/>
- 분류: Primary Source
- 게시일: 2026-02-11
- 확인일: 2026-08-18

### 원문에서 채택한 내용

- 사람은 목표와 환경을 조정하고 에이전트가 실행한다.
- 큰 목표를 design, code, review, test 같은 작은 building block으로 나눈다.
- 실패를 단순 재시도가 아니라 누락된 도구, 추상화, 구조 또는 feedback으로 해석한다.
- 애플리케이션, 로그, metric, trace 등 에이전트가 직접 검사할 수 있는 환경을 제공한다.
- 거대한 단일 `AGENTS.md`는 context 희석, 우선순위 상실, 노후화, 기계적 검사 어려움 때문에 실패하기 쉽다.
- 짧은 `AGENTS.md`를 목차/지도처럼 사용하고 상세 지식은 구조화된 저장소 문서에 둔다.
- 작은 안정적 진입점에서 필요한 문서로 이동하는 progressive disclosure를 사용한다.
- 계획, 완료된 계획과 기술 부채를 version-controlled artifact로 관리한다.
- 문서 최신성, 구조와 교차 링크를 linter/CI 및 doc-gardening으로 검사한다.
- architecture boundary와 invariant는 custom lint와 structural test로 강제한다.
- self-review, 추가 agent review, feedback 반영과 재검증을 반복한다.
- 반복되는 나쁜 패턴과 entropy를 golden principle과 정기적 cleanup으로 관리한다.

### 그대로 채택하지 않은 내용

- 모든 제품 코드를 에이전트만 작성해야 한다는 실험적 제약은 팀 공통 의무가 아니다.
- 최소 merge gate와 매우 빠른 merge 정책은 처리량과 복구 비용이 검증된 프로젝트에서만 별도로 결정한다.
- 특정 observability stack, query language 또는 브라우저 도구를 공통 필수사항으로 고정하지 않는다.

### Team Adaptation

중앙 Team Harness를 별도 SSOT로 관리하고 release된 snapshot을 각 프로젝트의 `.engineering/team/`에 설치한다. `AGENTS.md`와 `CLAUDE.md`는 중앙 표준 그 자체가 아니라 해당 프로젝트 안의 Harness로 연결하는 tool adapter다.

Codex가 작업 전에 project `AGENTS.md`를 읽고 root에서 current working directory까지 instruction chain을 구성하는 동작은 [OpenAI 공식 AGENTS.md 문서](https://developers.openai.com/codex/guides/agents-md)에서 확인했다. 자동 troubleshooting의 구체적인 trigger, 육하원칙+technical evidence schema와 write permission은 원문 주장이 아니라 이 프로젝트에서 승인한 Team Adaptation이다.

## 5. Google Engineering Practices

- 원문 집합: **Google Engineering Practices Documentation**
- 공식 원문: <https://google.github.io/eng-practices/>
- 분류: Primary Source collection
- 확인일: 2026-08-18

함께 검토한 파생 자료:

- 파일명: `google-engineering-practices-prompt-guide.md`
- 제공 형태: 사용자 대화에 첨부된 Markdown 문서
- SHA-256: `72b37b69f69769b3e557891afd8f61f4fc8f7d04e67ed7e3c4452fb3fd2ae3b4`
- 분류: Derived Guide
- 성격: Google Engineering Practices의 리뷰 원칙을 개발 단계별 LLM prompt로 재구성한 첨부 문서

### 원문 및 파생 가이드에서 채택한 내용

- 코드 리뷰의 목적은 전체 code health를 시간이 지나며 개선하는 것이다.
- 완벽함 때문에 개선을 무기한 막기보다 continuous improvement를 지향한다.
- 기술적 사실과 데이터가 개인적 취향보다 우선한다.
- 변경은 작고 self-contained하며 검토 가능해야 한다.
- 관련 없는 기능, 리팩터링, 포맷팅과 정리를 한 변경에 섞지 않는다.
- 기존 architecture, naming, error handling, test와 style consistency를 존중한다.
- 현재 요구사항으로 정당화되지 않은 abstraction과 speculative over-engineering을 피한다.
- behavior 변경에는 같은 변경 단위의 test 또는 명확한 verification이 필요하다.
- bugfix에는 가능하면 regression test를 포함한다.
- comments는 코드가 표현하지 못하는 이유와 trade-off를 설명한다.
- 리뷰는 design, functionality, complexity, tests, naming, comments, style, consistency, documentation, every meaningful line과 broader context를 확인한다.

### 그대로 채택하지 않은 내용

- 1,164줄의 파생 prompt guide를 모든 agent runtime context에 주입하지 않는다.
- 모든 작은 작업에 동일한 분석·설계·리뷰 문서 생성을 요구하지 않는다.
- Google 내부의 CL 용어와 조직 절차를 프로젝트에 그대로 강제하지 않는다.

### Team Adaptation

Google 원칙은 다음 세 위치로 compile한다.

1. `standards/`: 반복되지 않는 짧은 공통 품질 기준
2. `playbooks/`: FEATURE, BUGFIX, REFACTOR 등 task별 선택적 절차
3. `review/`: 구현 완료 후 가장 강하게 적용하는 engineering review gate

Runtime adapter와 implementation instruction에는 최소 규칙만 두고, verification과 review에서 품질 기준을 강하게 적용한다.

## 6. Combined Responsibility Model

| 시스템 영역 | 주요 근거 | 역할 |
|---|---|---|
| Engineering quality standard | Google Engineering Practices | 좋은 변경과 리뷰의 기준 |
| Agent lifecycle와 feedback system | OpenAI Harness Engineering | context, routing, tools, verification, review, maintenance 연결 |
| Persistent knowledge layer | Karpathy LLM Wiki | Raw + Wiki + Schema와 Ingest/Query/Lint |
| 중앙 배포와 authority model | Team Adaptation | 여러 프로젝트와 agent에서 일관된 표준 운영 |
| Knowledge Promotion Gate | Team Adaptation | Wiki 오염과 transient knowledge 축적 방지 |
| Automatic Troubleshooting Register | Team Adaptation | qualifying failure의 검색·진단·해결·검증을 프로젝트 단일 문서에 누적 |
| Maintenance 3-way split | OpenAI + Karpathy + Team Adaptation | 지식, 문서, 코드 entropy를 독립 관리 |

## 7. Source Conflict Policy

자료가 서로 다르게 보일 때는 다음 순서로 처리한다.

1. 각 자료가 다루는 책임 영역이 다른지 먼저 확인한다.
2. Primary Source의 명시적 설명과 Derived Guide의 재해석을 구분한다.
3. 원문이 구체적으로 정하지 않은 영역은 Team Adaptation으로 표시한다.
4. 안전·정확성·재현성에 영향을 주는 충돌은 임의로 결론 내리지 않고 decision record로 올린다.
5. source claim과 team normative rule을 같은 문장으로 섞지 않는다.

## 8. Update Procedure

원문 또는 파생 가이드가 변경되었을 때 다음 절차를 따른다.

1. source URL, 확인일과 revision 정보를 갱신한다.
2. 변경된 원문 claim을 기존 Harness 규칙과 비교한다.
3. 자동으로 team policy를 바꾸지 않고 영향 분석과 review를 수행한다.
4. policy 변경이면 `VERSION.md` 기준에 따라 MINOR 또는 MAJOR version을 올린다.
5. 영향을 받는 core/standard/playbook/review 문서와 migration note를 함께 갱신한다.

## 9. Attribution Boundary

이 Harness는 세 자료를 그대로 복제한 문서가 아니다. 원문에서 확인한 원칙과 팀이 조합·추가한 운영 설계를 명확히 분리한 파생 시스템이다. 특정 규칙이 원문에 직접 명시되어 있지 않다면 “OpenAI 방식”, “Google 규칙” 또는 “Karpathy 원칙”이라고 과장하지 않고 Team Adaptation으로 기록한다.
