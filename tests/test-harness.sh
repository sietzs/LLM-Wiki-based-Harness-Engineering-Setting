#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
HARNESS_DIR=$(CDPATH= cd -- "$SCRIPT_DIR/.." && pwd)
HARNESS_VERSION=$(awk '/^[0-9]+\.[0-9]+\.[0-9]+/{print; exit}' "$HARNESS_DIR/VERSION.md")
TEMP_ROOT=$(mktemp -d "${TMPDIR:-/tmp}/harness-test.XXXXXX")
PROJECT_DIR="$TEMP_ROOT/example-project"
trap 'rm -rf "$TEMP_ROOT"' EXIT

fail() {
  printf 'test-harness: %s\n' "$*" >&2
  exit 1
}

assert_file() {
  [[ -f "$1" ]] || fail "missing file: $1"
}

mkdir -p "$PROJECT_DIR/.git" "$PROJECT_DIR/frontend" "$PROJECT_DIR/backend"

bash -n "$HARNESS_DIR/scripts/install"
bash -n "$HARNESS_DIR/scripts/update"
"$HARNESS_DIR/scripts/lint-harness"

"$HARNESS_DIR/scripts/install" --project "$PROJECT_DIR"
assert_file "$PROJECT_DIR/AGENTS.md"
assert_file "$PROJECT_DIR/CLAUDE.md"
assert_file "$PROJECT_DIR/.engineering/team/INSTALLATION.yml"
assert_file "$PROJECT_DIR/.engineering/project/TROUBLESHOOTING.md"
assert_file "$PROJECT_DIR/.engineering/project/DEVELOPMENT-LOG.md"
assert_file "$PROJECT_DIR/.engineering/project/AGENT-NOTES.md"
assert_file "$PROJECT_DIR/.engineering/plans/EXEC-PLAN.template.md"
assert_file "$PROJECT_DIR/.engineering/llm-wiki/SCHEMA.md"
"$HARNESS_DIR/scripts/lint-harness" --project "$PROJECT_DIR" --allow-placeholders

if "$HARNESS_DIR/scripts/lint-harness" --project "$PROJECT_DIR" >/dev/null 2>&1; then
  fail "strict project lint unexpectedly accepted unresolved placeholders"
fi
find "$PROJECT_DIR/.engineering/project" -type f -name '*.md' -print0 \
  | xargs -0 perl -pi -e 's/\{\{[^{}]+\}\}/TEST_VALUE/g'
"$HARNESS_DIR/scripts/lint-harness" --project "$PROJECT_DIR"

printf '\nPROJECT_COMMAND_MARKER\n' >>"$PROJECT_DIR/.engineering/project/COMMANDS.md"
printf '\nDEVELOPMENT_HISTORY_MARKER\n' >>"$PROJECT_DIR/.engineering/project/DEVELOPMENT-LOG.md"
printf '\nPLAN_MARKER\n' >>"$PROJECT_DIR/.engineering/plans/TECH-DEBT.md"
printf '\nWIKI_MARKER\n' >>"$PROJECT_DIR/.engineering/llm-wiki/wiki/log.md"
printf '\nAGENT_NOTES_MARKER\n' >>"$PROJECT_DIR/.engineering/project/AGENT-NOTES.md"
printf '\nROOT_ADAPTER_MARKER\n' >>"$PROJECT_DIR/AGENTS.md"
perl -pi -e 's/Harness version: `[^`]+`/Harness version: `0.0.0-test`/' "$PROJECT_DIR/AGENTS.md"
printf 'TEAM_DRIFT_MARKER\n' >"$PROJECT_DIR/.engineering/team/SHOULD_BE_REMOVED"

"$HARNESS_DIR/scripts/update" --project "$PROJECT_DIR"
grep -q 'PROJECT_COMMAND_MARKER' "$PROJECT_DIR/.engineering/project/COMMANDS.md" || fail "project docs were overwritten"
grep -q 'DEVELOPMENT_HISTORY_MARKER' "$PROJECT_DIR/.engineering/project/DEVELOPMENT-LOG.md" || fail "development history was overwritten"
grep -q 'PLAN_MARKER' "$PROJECT_DIR/.engineering/plans/TECH-DEBT.md" || fail "plans were overwritten"
grep -q 'WIKI_MARKER' "$PROJECT_DIR/.engineering/llm-wiki/wiki/log.md" || fail "Wiki was overwritten"
grep -q 'AGENT_NOTES_MARKER' "$PROJECT_DIR/.engineering/project/AGENT-NOTES.md" || fail "AGENT-NOTES.md was overwritten by update"
if grep -q 'ROOT_ADAPTER_MARKER' "$PROJECT_DIR/AGENTS.md"; then
  fail "centrally managed AGENTS.md was not replaced by default update"
fi
grep -Fq "Harness version: \`$HARNESS_VERSION\`" "$PROJECT_DIR/AGENTS.md" || fail "replaced adapter does not carry the current version"
grep -q 'AGENT-NOTES.md' "$PROJECT_DIR/AGENTS.md" || fail "replaced adapter does not route to AGENT-NOTES.md"
BACKUP=$(find "$PROJECT_DIR" -maxdepth 1 -name 'AGENTS.md.harness-backup-*' -print -quit)
[[ -n "$BACKUP" ]] || fail "adapter backup was not created on replacement"
grep -q 'ROOT_ADAPTER_MARKER' "$BACKUP" || fail "adapter backup did not preserve previous content"
[[ ! -e "$PROJECT_DIR/.engineering/team/SHOULD_BE_REMOVED" ]] || fail "managed team drift survived update"
"$HARNESS_DIR/scripts/lint-harness" --project "$PROJECT_DIR"

# 동일 내용 재실행: backup이 또 생기면 안 된다
BACKUP_COUNT_BEFORE=$(find "$PROJECT_DIR" -maxdepth 1 -name 'AGENTS.md.harness-backup-*' | wc -l)
"$HARNESS_DIR/scripts/update" --project "$PROJECT_DIR" >/dev/null
BACKUP_COUNT_AFTER=$(find "$PROJECT_DIR" -maxdepth 1 -name 'AGENTS.md.harness-backup-*' | wc -l)
[[ "$BACKUP_COUNT_BEFORE" == "$BACKUP_COUNT_AFTER" ]] || fail "identical adapter content still produced a new backup"

if "$HARNESS_DIR/scripts/install" --project "$PROJECT_DIR" >/dev/null 2>&1; then
  fail "a second install unexpectedly succeeded"
fi

# --keep-adapters: 내용 보존 + 버전 marker만 동기화
printf '\nKEEP_MARKER\n' >>"$PROJECT_DIR/AGENTS.md"
perl -pi -e 's/Harness version: `[^`]+`/Harness version: `0.0.0-test`/' "$PROJECT_DIR/AGENTS.md"
"$HARNESS_DIR/scripts/update" --project "$PROJECT_DIR" --keep-adapters
grep -q 'KEEP_MARKER' "$PROJECT_DIR/AGENTS.md" || fail "--keep-adapters did not preserve adapter content"
grep -Fq "Harness version: \`$HARNESS_VERSION\`" "$PROJECT_DIR/AGENTS.md" || fail "--keep-adapters did not sync the version marker"

# 다음 기본 update가 커스텀을 backup 후 교체하는지
"$HARNESS_DIR/scripts/update" --project "$PROJECT_DIR" >/dev/null
if grep -q 'KEEP_MARKER' "$PROJECT_DIR/AGENTS.md"; then
  fail "default update did not reclaim the centrally managed adapter"
fi
"$HARNESS_DIR/scripts/lint-harness" --project "$PROJECT_DIR"

# update가 새 project template(AGENT-NOTES)을 없는 설치본에 추가하는지
rm "$PROJECT_DIR/.engineering/project/AGENT-NOTES.md"
"$HARNESS_DIR/scripts/update" --project "$PROJECT_DIR" >/dev/null
assert_file "$PROJECT_DIR/.engineering/project/AGENT-NOTES.md"

printf 'test-harness: PASS\n'
