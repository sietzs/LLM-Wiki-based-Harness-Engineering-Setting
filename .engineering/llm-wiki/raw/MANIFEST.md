# Raw Source Manifest

## 사용 규칙

모든 Raw Source는 stable `source_id`로 이 문서에 등록한다. 기존 entry는 history 보존을 위해 삭제하지 않는다. 정정은 새 entry와 `supersedes` 관계로 추가한다.

## Sources

<!-- 아래 template block을 source마다 복사하고 실제 값으로 교체한다. -->

```yaml
# source_id: SRC-{{YYYY}}-{{NNN}}
# title: "{{source title}}"
# source_type: requirement|design-input|incident-report|external-reference
# path: raw/{{category}}/{{filename}}
# origin: "{{URL, system, or document reference}}"
# origin_version: "{{version/date/hash}}"
# captured_at: "{{ISO-8601}}"
# approved_by: "{{role/person/policy}}"
# content_hash: "sha256:{{hash}}"
# sensitivity: public|internal|confidential|restricted
# status: active|superseded|withdrawn
# supersedes: []
# notes: "{{redaction/conversion/retention notes}}"
```

초기 template에는 등록된 source가 없다.
