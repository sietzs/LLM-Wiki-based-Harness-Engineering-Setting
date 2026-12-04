---
last_verified: "{{YYYY-MM-DD}}"  # 이 문서를 code와 마지막으로 대조한 날짜. 전부 검증했다는 뜻이 아니다.
---

# Stack

실제로 지원·검증된 기술과 version 경계만 적는다. 확인하지 못한 값은 추측하지 말고 `UNVERIFIED`로 둔다. dependency 전체 목록을 복사하지 않는다.

| 영역 | 기술 | 지원 version | 근거 (파일·CI) |
|---|---|---|---|
| Language/runtime | {{기술}} | {{version}} | {{manifest 또는 CI 설정 경로}} |
| Framework | {{기술}} | {{version}} | {{근거}} |
| Data/infra | {{기술 또는 없음}} | {{version}} | {{근거}} |
| Test | {{기술}} | {{version}} | {{근거}} |

## 지원 환경

{{local / CI / staging / production 중 실제로 쓰는 환경과 차이}}

## 외부 서비스

{{서비스, 용도, 실패 시 동작. secret 값은 적지 않는다. 없으면 "없음"}}
