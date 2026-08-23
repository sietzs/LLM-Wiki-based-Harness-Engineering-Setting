# Provenance Policy

## 1. 목적

Wiki claim이 어떤 원본, canonical 문서, 코드 또는 실행 결과에서 나왔는지 재구성할 수 있게 한다. Provenance는 신뢰 점수 장식이 아니라 claim 검증과 stale detection을 위한 pointer다.

## 2. Source Classes

| Class | 예 | ID/pointer |
|---|---|---|
| Raw Source | 승인 requirement, incident, external snapshot | `SRC-YYYY-NNN` + raw path |
| Project Canonical | ARCHITECTURE, COMMANDS, CONSTRAINTS | repo-relative path + section + revision |
| Live Code | implementation/schema/config | repo-relative path + symbol/line + revision |
| Test/Execution | test, command result, metric/trace | command/artifact + environment + revision/time |
| Team Standard | core/standard policy | installed Harness version + path |

다른 Wiki page는 navigation/supporting synthesis일 수 있지만 primary evidence를 대체하지 않는다.

## 3. Raw Source Registration

`raw/MANIFEST.md` entry는 다음을 포함한다.

```yaml
source_id: SRC-2026-001
title: <source title>
source_type: requirement|design-input|incident-report|external-reference
path: raw/<category>/<file>
origin: <URL/system/document reference>
origin_version: <version/date/hash if available>
captured_at: <ISO date/time>
approved_by: <role/person/policy>
content_hash: <sha256 or repository revision>
sensitivity: public|internal|confidential|restricted
supersedes: []
```

## 4. Claim-level Citation

중요한 claim 바로 뒤에 stable footnote를 사용한다.

```markdown
Subscription cleanup의 owner는 session lifecycle handler다.[^code-cleanup-owner]

[^code-cleanup-owner]: Code: `src/.../SessionHandler.ts#close`, revision `abc123`; verified by `test-unit ...`, 2026-08-19.
```

Raw source:

```markdown
승인된 요구사항은 disconnect 후 외부 subscription 해제를 요구한다.[^req-disconnect]

[^req-disconnect]: Raw `SRC-2026-004`, `raw/requirements/2026-08-...md`, section “Cleanup”.
```

## 5. Citation Granularity

Citation이 필요한 내용:

- architecture/contract/constraint claim
- incident root cause와 영향
- 숫자, 날짜, version, 성능/SLO
- 특정 component responsibility
- decision과 rationale
- source 간 contradiction

일반적인 navigation 문장과 page 자체의 명시적 의견에는 매 문장 citation이 필요하지 않지만, evidence와 interpretation을 구분한다.

## 6. Scope and Time

Source가 말하는 범위를 claim이 넓히지 않는다.

기록:

- 적용 version/revision
- environment
- 관찰 시점
- component/user/data scope
- known exceptions

“이 test에서 확인됨”을 “항상 안전함”으로 일반화하지 않는다.

## 7. Derived Synthesis

여러 source에서 새 synthesis를 만들 때:

1. 각 source claim을 분리한다.
2. 공통점, 차이, 시간 순서를 명시한다.
3. inference는 `Inference:` 또는 candidate status로 표시한다.
4. 반대 evidence와 uncertainty를 포함한다.
5. 사람이 결정해야 할 semantic conclusion을 자동 확정하지 않는다.

## 8. Code Provenance and Staleness

line number만으로 provenance를 고정하지 않는다. 가능한 경우 path + symbol + revision을 함께 기록한다.

관련 code가 변경되면 page가 자동으로 틀렸다고 확정하지 않지만 stale candidate가 된다. Lint는 source revision 이후 변경을 찾아 재검토 대상으로 올린다.

## 9. Invalid Provenance

- 존재하지 않거나 접근 불가능한 source
- 다른 Wiki page만 연쇄적으로 가리키고 원 evidence 없음
- chat summary를 승인 requirement로 취급
- 모델이 만든 confidence score만 기록
- source title만 있고 path/version/section 없음
- 한 source가 page 전체를 뒷받침한다고 포괄적으로 주장

## 10. Redaction and Sensitive Evidence

원문에 secret/PII가 있으면 승인된 redacted snapshot을 만들고 redaction 사실과 owner를 manifest에 기록한다. Wiki에 민감 원문을 복사하지 않고 접근 통제된 source pointer를 사용한다.

## 11. Provenance Review Gate

- source가 존재하고 올바른 class/authority다.
- claim과 source의 scope/time이 맞다.
- revision/version/section으로 재확인 가능하다.
- inference와 source fact가 구분된다.
- superseded/stale source가 active claim을 조용히 지지하지 않는다.
- sensitive data policy를 준수한다.
