# Documentation Playbook

## 1. 적용 조건

runtime behavior 변경 없이 canonical project docs, user/operator docs, Harness docs 또는 Wiki page/schema를 수정할 때 사용한다.

## 2. Classify the Document

먼저 [../standards/DOCUMENTATION-POLICY.md](../standards/DOCUMENTATION-POLICY.md)의 문서 종류를 선택한다.

- Team Standard
- Project Canonical
- Plan/Decision
- Operational Record
- Raw Source
- Wiki Synthesis
- User/Operator Docs

분류에 따라 authority, write permission과 review가 달라진다.

## 3. Workflow

### A. Identify the Reader and Decision

누가 이 문서를 언제 읽고 어떤 행동 또는 판단을 해야 하는지 정의한다.

### B. Verify the Source of Truth

code, test, command, CI, approved source 또는 policy를 실제로 확인한다. 다른 요약 문서만 보고 canonical 문서를 수정하지 않는다.

### C. Check Existing Location

새 문서를 만들기 전에 기존 canonical page, index와 inbound link를 검색한다. 중복 page보다 기존 page 갱신을 우선한다.

### D. Make the Smallest Accurate Change

- 오래된 claim을 정확히 교체
- 필요한 context와 completion condition 추가
- normative rule과 example 구분
- 불필요한 역사/장문 prompt 복제 제거

Raw Source 기존 파일은 수정하지 않는다. 정정은 새 source/version으로 추가한다.

### E. Update Navigation and Metadata

index, inbound/outbound link, owner, last_verified와 verification_source를 갱신한다. Wiki 작업이면 append-only log도 갱신한다.

### F. Verify

- internal link
- command/example 가능하면 실행
- code/schema와 일치
- duplicate/conflict 검색
- Markdown structure

## 4. Wiki-specific Rules

Wiki page는 `.engineering/llm-wiki/SCHEMA.md`와 page type/provenance 규칙을 따른다. Wiki claim이 canonical rule을 만들거나 override하지 않는다.

## 4.1 Operational Record Rules

Troubleshooting 기록은 `.engineering/team/core/TROUBLESHOOTING.md`의 trigger, deduplication, 상태와 evidence 규칙을 따른다. 확인된 과거 evidence를 조용히 다시 쓰지 않고 update history로 정정한다. Operational Record의 관찰을 근거로 normative rule을 바꿀 때는 대상 canonical 문서를 별도로 검증한다.

## 5. Completion Gate

- reader와 문서 종류가 명확하다.
- primary source 또는 실행 evidence로 정확성을 확인했다.
- 기존 canonical content와 중복·충돌하지 않는다.
- 링크, metadata와 index/log가 필요한 범위에서 갱신되었다.
- example/command의 검증 상태를 사실대로 표시했다.
- 민감 정보와 머신 고유 절대경로를 배포 문서에 넣지 않았다.
- S1 이상이면 [../review/ENGINEERING-REVIEW.md](../review/ENGINEERING-REVIEW.md)(Google Engineering Practices 기반)를 열어 4.1 Design부터 4.10 Broader Context까지 순서대로 리뷰하고, 결과 행을 검증 표에 남긴다.
- `DEVELOPMENT-LOG.md` 항목에 `risk:`와 실제 연 문서의 `refs:` 기호 줄을 남긴다. S1 이상인데 `refs`에 `E+`가 없으면 lint가 error를 낸다.

## 6. Output Summary

```text
Document class:
Source of truth checked:
Content/navigation changed:
Verification actually run:
Freshness/owner updates:
Remaining uncertainty:
```
