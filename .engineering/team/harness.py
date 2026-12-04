#!/usr/bin/env python3
"""Team Engineering Harness: install it into a project, or lint a project.

  python harness.py install --project PATH [--no-claude]
  python harness.py lint [--project PATH] [--allow-placeholders]

install is idempotent and is also the update: it replaces .engineering/team and
the root adapters, and only adds project-owned files that are missing.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

TEAM = Path(__file__).resolve().parent  # <repo>/.engineering/team
ROOT = TEAM.parent.parent
ADAPTERS = ("AGENTS.md", "CLAUDE.md")
PROJECT_DOCS = (
    "STACK", "ARCHITECTURE", "CONVENTIONS", "COMMANDS", "CONSTRAINTS",
    "TROUBLESHOOTING", "DEVELOPMENT-LOG", "AGENT-NOTES",
)
LEGACY_PATHS = ("plans/EXEC-PLAN.template.md", "llm-wiki/SCHEMA.md", "llm-wiki/schema")
UNMANAGED = {"INSTALLATION.yml", "__pycache__"}
RISK_REQUIRED_SINCE = "20260824"  # DEV entries older than this predate the risk field

VERSION_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)(?:-([0-9A-Za-z.-]+))?$", re.MULTILINE)
FENCE_RE = re.compile(r"^[ \t]*(`{3,}|~{3,}).*?^[ \t]*\1[ \t]*$", re.MULTILINE | re.DOTALL)
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)[^)]*\)")
DEV_ENTRY_RE = re.compile(r"^## \[(DEV-(\d{8})-\d{3})\]", re.MULTILINE)
RISK_RE = re.compile(r"^[ \t>*-]*risk:[ \t]*(S[012])[ \t]*$", re.MULTILINE)
REVIEW_RE = re.compile(r"^[ \t>*-]*review:[ \t]*(.+)$", re.MULTILINE)
LEGACY_ENGINEERING_RE = re.compile(r"^refs:.*\bE\+", re.MULTILINE)
SOURCES_RE = re.compile(r"^(?:sources|source_ids):(.*(?:\n[ \t]+-.*)*)", re.MULTILINE)
SRC_ID_RE = re.compile(r"\bSRC-\d{4}-\d+\b")
SOURCE_PATH_RE = re.compile(r"\b(?:code|doc):[ \t]*[\"']?([^\s#\"']+)")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def digest(path: Path) -> str:
    # Newlines are normalized so a CRLF checkout does not look like drift or tampering.
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def version_of(team: Path) -> str:
    path = team / "VERSION.md"
    match = VERSION_RE.search(read(path)) if path.is_file() else None
    return match.group(0) if match else ""


def version_key(version: str) -> tuple:
    major, minor, patch, pre = VERSION_RE.match(version).groups()
    # ponytail: prerelease tags compare as strings (rc.10 < rc.2); parse them if a 10th rc ever ships.
    return (int(major), int(minor), int(patch), pre is None, pre or "")


def managed_files(team: Path) -> dict[str, str]:
    return {
        path.relative_to(team).as_posix(): digest(path)
        for path in team.rglob("*")
        if path.is_file() and not UNMANAGED.intersection(path.relative_to(team).parts)
    }


# ---------------------------------------------------------------- install


def source_revision() -> str:
    try:
        result = subprocess.run(
            ["git", "-C", str(ROOT), "rev-parse", "HEAD"],
            capture_output=True, text=True, timeout=10,
        )
    except (OSError, subprocess.TimeoutExpired):
        return "unknown"
    return result.stdout.strip() if result.returncode == 0 else "unknown"


def install(project: Path, no_claude: bool) -> int:
    if not project.is_dir():
        sys.exit(f"install: project directory does not exist: {project}")
    if project == ROOT:
        sys.exit("install: the Harness cannot be installed into itself")

    engineering = project / ".engineering"
    target = engineering / "team"
    new_version = version_of(TEAM)
    old_version = version_of(target)
    if old_version and version_key(old_version) > version_key(new_version):
        sys.exit(f"install: refusing to downgrade {old_version} -> {new_version}; update this Harness checkout first")

    adapters = [name for name in ADAPTERS if not (no_claude and name == "CLAUDE.md")]
    now = datetime.now(timezone.utc)

    # Build the new snapshot beside the old one, then swap, so a failure never leaves a half-copied team/.
    stage, previous = engineering / ".team-new", engineering / ".team-old"
    for leftover in (stage, previous):
        shutil.rmtree(leftover, ignore_errors=True)
    shutil.copytree(TEAM, stage, ignore=shutil.ignore_patterns(*UNMANAGED))
    (stage / "INSTALLATION.yml").write_text(
        f"harness_version: {new_version}\n"
        f"source_revision: {source_revision()}\n"
        f"installed_at: {now:%Y-%m-%dT%H:%M:%SZ}\n"
        f"adapters: {' '.join(adapters)}\n",
        encoding="utf-8",
    )
    if target.exists():
        target.rename(previous)
    try:
        stage.rename(target)
    except OSError:
        if previous.exists():
            previous.rename(target)
        raise
    shutil.rmtree(previous, ignore_errors=True)

    for name in adapters:
        source, destination = TEAM / "adapters" / name, project / name
        if destination.exists():
            if digest(destination) == digest(source):
                continue
            backup = project / f"{name}.harness-backup-{now:%Y%m%dT%H%M%S%f}"
            shutil.copyfile(destination, backup)
            print(f"install: replaced {name}; previous content saved as {backup.name}")
        shutil.copyfile(source, destination)

    seed = TEAM / "templates" / "seed"
    for source in sorted(seed.rglob("*")):
        destination = engineering / source.relative_to(seed)
        if source.is_file() and not destination.exists():
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, destination)
            print(f"install: added {destination.relative_to(project).as_posix()}")
    for name in ("active", "completed"):
        (engineering / "plans" / name).mkdir(parents=True, exist_ok=True)

    legacy = [path for path in LEGACY_PATHS if (engineering / path).exists()]
    if legacy:
        print("install: no longer used since 0.8, safe to delete: " + ", ".join(f".engineering/{p}" for p in legacy))

    action = f"updated {old_version} -> {new_version}" if old_version else f"installed {new_version}"
    print(f"Harness {action} in {project}")
    print("Next: fill .engineering/project/*.md with verified facts, then run")
    print("  python .engineering/team/harness.py lint")
    return 0


# ------------------------------------------------------------------- lint


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []


def check_required(project: Path, report: Report) -> None:
    required = ["AGENTS.md", ".engineering/plans/TECH-DEBT.md",
                ".engineering/llm-wiki/raw/MANIFEST.md",
                ".engineering/llm-wiki/wiki/index.md", ".engineering/llm-wiki/wiki/log.md"]
    required += [f".engineering/team/{name}" for name in ("VERSION.md", "HARNESS.md", "REVIEW.md", "WIKI.md")]
    required += [f".engineering/project/{name}.md" for name in PROJECT_DOCS]
    for relative in required:
        if not (project / relative).is_file():
            report.errors.append(f"missing required file: {relative}")


def check_snapshot(team: Path, report: Report) -> None:
    """Compare an installed snapshot with the Harness this script belongs to."""
    if team.resolve() == TEAM:
        return
    installed, available = version_of(team), version_of(TEAM)
    if installed != available:
        report.errors.append(f"installed Harness {installed or '?'} differs from {available}; run harness.py install")
        return
    expected, actual = managed_files(TEAM), managed_files(team)
    for relative in sorted(expected.keys() | actual.keys()):
        if relative not in actual:
            report.errors.append(f"missing managed file: .engineering/team/{relative}")
        elif relative not in expected:
            report.errors.append(f"unmanaged file in .engineering/team: {relative}")
        elif expected[relative] != actual[relative]:
            report.errors.append(f"managed file was edited: .engineering/team/{relative}")


def check_adapters(project: Path, team: Path, report: Report) -> None:
    manifest = team / "INSTALLATION.yml"
    listed = re.search(r"^adapters:(.*)$", read(manifest), re.MULTILINE) if manifest.is_file() else None
    for name in listed.group(1).split() if listed else ADAPTERS:
        source, installed = team / "adapters" / name, project / name
        if not source.is_file() or not installed.is_file():
            report.errors.append(f"missing adapter: {name}")
        elif digest(source) != digest(installed):
            report.errors.append(f"{name} was edited; it is centrally managed (use .engineering/project/AGENT-NOTES.md)")
    agents = team / "adapters" / "AGENTS.md"
    if agents.is_file() and len(read(agents).splitlines()) > 100:
        report.errors.append("AGENTS.md exceeds 100 lines; it is a map, not a manual")


def check_links(project: Path, team: Path, report: Report) -> None:
    engineering = project / ".engineering"
    files = [project / name for name in ADAPTERS if (project / name).is_file()]
    files += sorted(engineering.rglob("*.md"))
    for path in files:
        shown = path.relative_to(project).as_posix()
        for target in LINK_RE.findall(FENCE_RE.sub("", read(path))):
            target = target.strip("<>").split("#", 1)[0]
            if not target or "{{" in target or re.match(r"[a-z][a-z0-9+.-]*:", target):
                continue
            if (path.parent / target).exists():
                continue
            # Broken links in project-owned docs do not block; in managed docs they do.
            managed = team in path.parents or path.parent == project
            (report.errors if managed else report.warnings).append(f"broken link in {shown}: {target}")


def check_placeholders(project: Path, report: Report) -> None:
    for path in sorted((project / ".engineering/project").glob("*.md")):
        match = re.search(r"{{[^{}]+}}", read(path))
        if match:
            report.errors.append(
                f"unfilled placeholder in .engineering/project/{path.name}: {match.group(0)}"
                " (fill it, write UNVERIFIED, or pass --allow-placeholders)"
            )


def check_development_log(project: Path, report: Report) -> None:
    path = project / ".engineering/project/DEVELOPMENT-LOG.md"
    if not path.is_file():
        return
    text = read(path)
    entries = list(DEV_ENTRY_RE.finditer(text))
    for index, entry in enumerate(entries):
        entry_id, date = entry.groups()
        end = entries[index + 1].start() if index + 1 < len(entries) else len(text)
        body = text[entry.end():end]
        risk = RISK_RE.search(body)
        if risk is None:
            message = f"{entry_id} has no valid risk field; write exactly one of risk: S0 | S1 | S2"
            (report.errors if date >= RISK_REQUIRED_SINCE else report.warnings).append(message)
            continue
        if risk.group(1) == "S0":
            continue
        review = REVIEW_RE.search(body)
        reviewed = (review and "engineering" in review.group(1).lower()) or LEGACY_ENGINEERING_RE.search(body)
        if not reviewed:
            report.errors.append(
                f"{entry_id} is {risk.group(1)} but records no engineering review;"
                " apply .engineering/team/REVIEW.md and write review: self, engineering"
            )


def check_plans(project: Path, report: Report) -> None:
    for path in sorted((project / ".engineering/plans/active").glob("*.md")):
        status = re.search(r"^status:[ \t]*(\S+)", read(path), re.MULTILINE)
        if status and status.group(1) in ("completed", "abandoned"):
            report.warnings.append(f"plan {path.name} is {status.group(1)}; move it to plans/completed")


def check_wiki(project: Path, report: Report) -> None:
    wiki, raw = project / ".engineering/llm-wiki/wiki", project / ".engineering/llm-wiki/raw"
    index = read(wiki / "index.md") if (wiki / "index.md").is_file() else ""
    manifest = read(raw / "MANIFEST.md") if (raw / "MANIFEST.md").is_file() else ""
    registered = set(SRC_ID_RE.findall(re.sub(r"<!--.*?-->", "", manifest, flags=re.DOTALL)))  # skip the template example
    for page in sorted(wiki.rglob("*.md")):
        relative = page.relative_to(wiki).as_posix()
        if page.name in ("index.md", "log.md", "README.md") or page.name.startswith("_"):
            continue
        if relative not in index:
            report.errors.append(f"wiki page is not listed in index.md: {relative}")
        front_matter = re.match(r"---\n(.*?)\n---", read(page).replace("\r\n", "\n"), re.DOTALL)
        sources = SOURCES_RE.search(front_matter.group(1)) if front_matter else None
        if not sources or not re.search(r"\w", sources.group(1)):
            report.errors.append(f"wiki page has no sources: {relative}")
            continue
        for source_id in sorted(set(SRC_ID_RE.findall(sources.group(1))) - registered):
            report.errors.append(f"wiki page {relative} cites {source_id}, which is not in raw/MANIFEST.md")
        for path in SOURCE_PATH_RE.findall(sources.group(1)):
            if not (project / path).exists():
                report.errors.append(f"wiki page {relative} cites a path that does not exist: {path}")

    for path in sorted(raw.rglob("*")):
        if not path.is_file() or path.name in ("MANIFEST.md", "README.md", ".gitkeep"):
            continue
        if digest(path) not in manifest:
            report.errors.append(
                f"raw file is unregistered or was modified: {path.relative_to(raw).as_posix()}"
                f" (sha256 {digest(path)}); raw files are immutable and listed in MANIFEST.md"
            )


def lint(project: Path, allow_placeholders: bool) -> int:
    if not project.is_dir():
        sys.exit(f"lint: project directory does not exist: {project}")
    team = project / ".engineering/team"
    report = Report()
    check_required(project, report)
    check_snapshot(team, report)
    check_adapters(project, team, report)
    check_links(project, team, report)
    if not allow_placeholders:
        check_placeholders(project, report)
    check_development_log(project, report)
    check_plans(project, report)
    check_wiki(project, report)

    for warning in report.warnings:
        print(f"WARNING: {warning}")
    for error in report.errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if report.errors:
        print(f"lint: FAILED ({len(report.errors)} error(s)) {project}", file=sys.stderr)
        return 1
    print(f"lint: PASS {project}")
    return 0


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")  # messages quote project text; a Windows console codepage would mangle it
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    install_parser = commands.add_parser("install", help="install or update the Harness in a project")
    install_parser.add_argument("--project", type=Path, required=True, help="project repository root")
    install_parser.add_argument("--no-claude", action="store_true", help="do not manage CLAUDE.md")
    lint_parser = commands.add_parser("lint", help="check a project that has the Harness installed")
    lint_parser.add_argument("--project", type=Path, default=ROOT, help="project root (default: the repository of this script)")
    lint_parser.add_argument("--allow-placeholders", action="store_true", help="allow unfilled project templates during setup")
    args = parser.parse_args()

    project = args.project.expanduser().resolve()
    if args.command == "install":
        return install(project, args.no_claude)
    return lint(project, args.allow_placeholders)


if __name__ == "__main__":
    raise SystemExit(main())
