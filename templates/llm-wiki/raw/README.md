# Raw Sources

## 목적

이 디렉터리는 LLM Wiki가 근거로 사용하는 승인된 원본 snapshot을 보관한다. Raw Sources는 Wiki synthesis보다 상위의 evidence이며 기존 파일은 에이전트 read-only다.

## Categories

- `requirements/`: 승인 요구사항, acceptance criteria, 정책 snapshot
- `design-inputs/`: 승인된 외부 설계 자료와 architecture input
- `incident-reports/`: 원본 incident/postmortem/timeline 자료
- `external-references/`: 외부 문서, 표준, article의 허용된 snapshot 또는 pointer

Project source code는 이 디렉터리에 복사하지 않는다. Code는 mutable live evidence이며 path/revision으로 provenance를 연결한다.

## Immutability Rules

- 기존 파일 수정·삭제 금지
- upstream 정정은 새 snapshot으로 추가
- supersedes 관계는 [MANIFEST.md](./MANIFEST.md)에 기록
- format 변환 시 원본/변환본 관계와 hash 기록
- 승인되지 않은 chat, 임시 log와 generated summary를 raw로 등록하지 않음

## Approved Ingest Only

새 source 추가 전 확인:

- origin과 version
- ingest authority/approval
- sensitivity, copyright와 retention
- duplicate/hash
- redaction 필요성

상세 workflow는 [../schema/INGEST.md](../schema/INGEST.md)를 따른다.

## Naming

```text
<category>/<YYYY-MM-DD>-<short-title>-<source-id>.<ext>
```

파일명은 편의를 위한 것이며 최종 metadata authority는 MANIFEST다.

## Prohibited Content

- secret, credential, access token
- 승인되지 않은 개인정보/고객 데이터
- 출처를 알 수 없는 copy/paste
- LLM이 작성한 Wiki page 또는 query answer
- mutable build artifact와 임시 debug output
