---
last_verified: "2026-12-04"
---

# Constraints

| ID | 제약 | 범위 | 이유·근거 | 강제 수단 |
|---|---|---|---|---|
| C-01 | 저장소에 secret, token, 개인정보를 두지 않는다 | 전체 | 공개 가능한 문서 저장소 | 리뷰 |
| C-02 | install은 프로젝트 소유 파일(`.engineering/project/`, `plans/`, `llm-wiki/`)을 수정하거나 지우지 않는다. 없는 파일만 추가한다 | `harness.py install` | 프로젝트의 누적 기록 손실 방지 | `tests/test_harness.py` |
| C-03 | 다른 내용의 adapter를 교체할 때는 반드시 backup을 남긴다 | `harness.py install` | 사용자가 직접 쓴 지침 보존 | `tests/test_harness.py` |
| C-04 | 표준 라이브러리 밖의 dependency를 추가하지 않는다 | `harness.py`, tests | clone 즉시 어느 OS에서나 실행 | 리뷰 |
| C-05 | 설치된 프로젝트의 directory·기록 형식 contract를 바꾸면 migration을 `VERSION.md`에 적는다 | `.engineering/team/` | pilot 프로젝트가 이미 사용 중 | 리뷰 |

## 건드리면 안 되는 영역

| 경로/시스템 | 제한 | 이유 |
|---|---|---|
| `LICENSE` | 수정 금지 | 소유자 결정 사항 |

## 팀 규칙의 예외

없음
