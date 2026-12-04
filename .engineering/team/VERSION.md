# Harness Version

```text
0.8.0-rc.2
```

## Versioning

- **MAJOR**: 설치된 프로젝트에 migration이 필요한 directory·lifecycle contract 변경
- **MINOR**: 호환되는 규칙·gate·lint 추가. 문구가 작아도 완료 조건이나 강제 수준을 바꾸면 MINOR 이상
- **PATCH**: 의미를 바꾸지 않는 설명 보정
- **rc**: 실제 프로젝트 pilot 전 단계

## History

| Version | 내용 |
|---|---|
| `0.8.0-rc.2` | sample project pilot 반영: S0 기록 기준을 `AGENTS.md`에 요약, 달성 불가 시 즉시 `blocked`, S2를 기존 contract 변경으로 한정, raw ID·ingest 규칙 보강, Wiki `sources`의 SRC ID·경로 존재 lint, template 정리(COMMANDS, EXEC-PLAN, TECH-DEBT·MANIFEST 표). |
| `0.8.0-rc.1` | 핵심만 남긴 재구성. team 문서 30여 개 → `HARNESS.md`, `REVIEW.md`, `WIKI.md`. install·update·lint → `harness.py` 하나(Python만 필요, snapshot에 포함되어 프로젝트 CI에서 실행 가능). 중앙 저장소가 곧 기준 설치본이라 중복 사본 없음. Wiki를 flat page + 기계 검사(orphan, sources, raw hash)로 단순화. `refs` 기호 줄을 `review:` 한 줄로 대체. lint 우회 3건 수정. |
| `0.7.0-rc.1` | Coding Rules 인라인, 검증·리뷰 루프 3회 상한 |
| `0.6.0-rc.1` | adapter 중앙 소유(`AGENT-NOTES.md` 분리), engineering review 참조 강제, plan lifecycle 검사 |
| `0.5.0-rc.1` | `risk`·review 기록의 기계 검사 |
| `0.3.0-rc.1` | 자동 install/update/lint, CI, development history |
| `0.2.0-rc.1` | LLM Wiki, knowledge promotion, automatic troubleshooting |
| `0.1.0` | lifecycle, risk tier, review gate |

## 0.7 → 0.8 Migration

`python <harness>/.engineering/team/harness.py install --project <project>` 한 번이면 된다. `.engineering/project/`, plans, Wiki의 내용은 보존된다.

- `.engineering/plans/EXEC-PLAN.template.md`, `.engineering/llm-wiki/SCHEMA.md`, `.engineering/llm-wiki/schema/`는 더 이상 쓰지 않는다. 지워도 된다(install이 알려준다).
- 기존 `DEVELOPMENT-LOG.md` 항목은 그대로 유효하다(`refs`의 `E+`를 engineering review로 인정). 새 항목은 `review:` 줄을 쓴다. 문서 상단의 옛 형식 안내는 새 template(`.engineering/team/templates/seed/project/DEVELOPMENT-LOG.md`)으로 바꾸면 된다.
- project 문서에 남은 옛 team 문서 링크는 lint가 warning으로 알려준다.
- Wiki page의 `source_ids`는 `sources`와 같게 취급한다.
