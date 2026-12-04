---
last_verified: "{{YYYY-MM-DD}}"  # 이 문서를 code와 마지막으로 대조한 날짜. 전부 검증했다는 뜻이 아니다.
---

# Commands

에이전트가 검증에 쓰는 명령의 유일한 권위다. **실제로 실행해 성공한 명령만** 적는다. 프로젝트에 없는 단계는 행을 지우고 표 아래에 "없음"으로 적는다. secret 값은 적지 않는다.

| 목적 | 작업 디렉터리 | 명령 | 부작용 | 확인일 |
|---|---|---|---|---|
| setup | `{{dir}}` | `{{command}}` | {{없음 또는 설명}} | {{date}} |
| format check | `{{dir}}` | `{{command}}` | 없음 | {{date}} |
| lint | `{{dir}}` | `{{command}}` | 없음 | {{date}} |
| typecheck/compile | `{{dir}}` | `{{command}}` | 없음 | {{date}} |
| test (전체) | `{{dir}}` | `{{command}}` | {{설명}} | {{date}} |
| test (하나만) | `{{dir}}` | `{{command with pattern}}` | {{설명}} | {{date}} |
| build | `{{dir}}` | `{{command}}` | {{산출물}} | {{date}} |
| run | `{{dir}}` | `{{command}}` | {{port 등}} | {{date}} |
| harness lint | `.` | `python .engineering/team/harness.py lint` (문서를 다 채운 뒤 실행) | 없음 | {{date}} |

없음: {{프로젝트에 없는 단계. 없으면 이 줄을 지운다}}

## 위험한 명령

{{데이터 삭제, migration, 배포처럼 되돌릴 수 없거나 외부에 영향을 주는 명령과 실행 조건. 없으면 "없음"}}

## 알려진 제한

{{특정 환경에서 실패하는 명령, 느린 test, flaky test. 없으면 "없음"}}
