# Troubleshooting

재현과 진단에 비용이 들었거나 다시 일어날 수 있는 기술 문제의 기록이다. 기록 조건과 규칙은 `.engineering/team/HARNESS.md` 7.1절에 있다. 새 항목을 만들기 전에 error signature와 component로 이 문서를 검색하고, 같은 원인이면 기존 항목을 갱신한다. 새 항목은 맨 아래에 추가한다.

## 항목 형식

````markdown
## [TS-YYYYMMDD-NNN] 증상이 드러나는 제목

- status: investigating | mitigated | monitoring | resolved | blocked
- component: repository-relative path 또는 module
- environment: local | ci | staging | production
- signature: 검색 가능한 핵심 오류 문구 (secret와 변하는 값 제거)
- 무엇을: 기대와 달랐던 증상과 영향
- 언제·어디서: 발생 조건과 탐지 시점
- 왜: 확인된 근본 원인. 미확정이면 "가설: …" 또는 "조사 중"
- 어떻게: 해결 또는 workaround
- 검증: 실제 실행한 명령과 결과
- 재발 방지: 추가한 test·lint·문서. 없으면 "없음"
- links: DEV-…, issue, PR | none

### 진단 기록

- YYYY-MM-DD — 가설, 실행한 명령·실험, 관찰, 결론
````

## 기록

<!-- 새 항목은 이 아래에 추가한다. -->
