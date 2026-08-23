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
printf '\nROOT_ADAPTER_MARKER\n' >>"$PROJECT_DIR/AGENTS.md"
perl -pi -e 's/Harness version: `[^`]+`/Harness version: `0.0.0-test`/' "$PROJECT_DIR/AGENTS.md"
printf 'TEAM_DRIFT_MARKER\n' >"$PROJECT_DIR/.engineering/team/SHOULD_BE_REMOVED"

"$HARNESS_DIR/scripts/update" --project "$PROJECT_DIR"
grep -q 'PROJECT_COMMAND_MARKER' "$PROJECT_DIR/.engineering/project/COMMANDS.md" || fail "project docs were overwritten"
grep -q 'DEVELOPMENT_HISTORY_MARKER' "$PROJECT_DIR/.engineering/project/DEVELOPMENT-LOG.md" || fail "development history was overwritten"
grep -q 'PLAN_MARKER' "$PROJECT_DIR/.engineering/plans/TECH-DEBT.md" || fail "plans were overwritten"
grep -q 'WIKI_MARKER' "$PROJECT_DIR/.engineering/llm-wiki/wiki/log.md" || fail "Wiki was overwritten"
grep -q 'ROOT_ADAPTER_MARKER' "$PROJECT_DIR/AGENTS.md" || fail "root adapter was overwritten by default"
grep -Fq "Harness version: \`$HARNESS_VERSION\`" "$PROJECT_DIR/AGENTS.md" || fail "root adapter version marker was not synchronized"
[[ ! -e "$PROJECT_DIR/.engineering/team/SHOULD_BE_REMOVED" ]] || fail "managed team drift survived update"
"$HARNESS_DIR/scripts/lint-harness" --project "$PROJECT_DIR"

if "$HARNESS_DIR/scripts/install" --project "$PROJECT_DIR" >/dev/null 2>&1; then
  fail "a second install unexpectedly succeeded"
fi

"$HARNESS_DIR/scripts/update" --project "$PROJECT_DIR" --refresh-adapters
if grep -q 'ROOT_ADAPTER_MARKER' "$PROJECT_DIR/AGENTS.md"; then
  fail "--refresh-adapters did not replace AGENTS.md"
fi
BACKUP=$(find "$PROJECT_DIR" -maxdepth 1 -name 'AGENTS.md.harness-backup-*' -print -quit)
[[ -n "$BACKUP" ]] || fail "adapter backup was not created"
grep -q 'ROOT_ADAPTER_MARKER' "$BACKUP" || fail "adapter backup did not preserve project content"
"$HARNESS_DIR/scripts/lint-harness" --project "$PROJECT_DIR"

printf 'test-harness: PASS\n'
