#!/usr/bin/env python3
"""Regression test: install into a temporary project, then exercise lint. Run: python tests/test_harness.py"""

from __future__ import annotations

import hashlib
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOL = ROOT / ".engineering/team/harness.py"


def run(*args: str, ok: bool = True) -> str:
    result = subprocess.run(
        [sys.executable, str(TOOL), *args],
        capture_output=True, text=True, encoding="utf-8", timeout=120,
    )
    output = result.stdout + result.stderr
    assert (result.returncode == 0) == ok, f"harness.py {' '.join(args)} -> exit {result.returncode}\n{output}"
    return output


def append(path: Path, text: str) -> None:
    with path.open("a", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def backups(project: Path) -> list[Path]:
    return sorted(project.glob("AGENTS.md.harness-backup-*"))


def main() -> None:
    run("lint")  # the central repository is itself a valid installation

    with tempfile.TemporaryDirectory(prefix="harness-test-") as temp:
        project = Path(temp) / "example-project"
        project.mkdir()
        p = lambda *parts: project.joinpath(".engineering", *parts)  # noqa: E731
        lint = lambda *extra, ok=True: run("lint", "--project", str(project), *extra, ok=ok)  # noqa: E731
        install = lambda *extra, ok=True: run("install", "--project", str(project), *extra, ok=ok)  # noqa: E731

        # --- fresh install
        (project / "AGENTS.md").write_text("PRE-EXISTING PROJECT INSTRUCTIONS\n", encoding="utf-8")
        install()
        for relative in ("team/HARNESS.md", "team/harness.py", "team/INSTALLATION.yml",
                         "project/COMMANDS.md", "project/AGENT-NOTES.md", "plans/TECH-DEBT.md",
                         "llm-wiki/raw/MANIFEST.md", "llm-wiki/wiki/index.md"):
            assert p(relative).is_file(), f"missing after install: {relative}"
        assert p("plans/active").is_dir() and (project / "CLAUDE.md").is_file()
        assert "PRE-EXISTING" in read(backups(project)[0]), "a pre-existing AGENTS.md must be backed up"

        # --- placeholders
        lint("--allow-placeholders")
        assert "unfilled placeholder" in lint(ok=False)
        for path in p("project").glob("*.md"):
            path.write_text(re.sub(r"{{[^{}]+}}", "TEST_VALUE", read(path)), encoding="utf-8")
        lint()

        # --- the installed copy can lint itself (project CI needs no central checkout)
        result = subprocess.run([sys.executable, str(p("team/harness.py")), "lint"],
                                capture_output=True, text=True, encoding="utf-8", timeout=120)
        assert result.returncode == 0, result.stdout + result.stderr

        # --- drift and tampering are detected, then repaired by install; project files survive
        owned = ("project/COMMANDS.md", "project/DEVELOPMENT-LOG.md", "project/AGENT-NOTES.md",
                 "plans/TECH-DEBT.md", "llm-wiki/wiki/log.md")
        for relative in owned:
            append(p(relative), "\nOWNED_MARKER\n")
        append(project / "AGENTS.md", "\nLOCAL_EDIT\n")
        p("team/EXTRA.md").write_text("drift\n", encoding="utf-8")
        append(p("team/HARNESS.md"), "\nlocal rule\n")
        p("project/STACK.md").unlink()
        output = lint(ok=False)
        for expected in ("AGENTS.md was edited", "unmanaged file", "managed file was edited", "missing required file"):
            assert expected in output, f"lint did not report: {expected}\n{output}"

        before = len(backups(project))
        install()
        for relative in owned:
            assert "OWNED_MARKER" in read(p(relative)), f"install overwrote project-owned {relative}"
        assert "LOCAL_EDIT" not in read(project / "AGENTS.md")
        assert len(backups(project)) == before + 1 and "LOCAL_EDIT" in read(backups(project)[-1])
        assert not p("team/EXTRA.md").exists() and "local rule" not in read(p("team/HARNESS.md"))
        assert p("project/STACK.md").is_file(), "install must restore a missing project template"
        lint("--allow-placeholders")

        install()  # idempotent: identical adapters produce no new backup
        assert len(backups(project)) == before + 1

        # --- development log: risk and review cannot be skipped
        log = p("project/DEVELOPMENT-LOG.md")
        clean = read(log)
        cases = {
            "\n## [DEV-20261204-001] no review\n\n- risk: S2\n": "records no engineering review",
            "\n## [DEV-20261204-001] self only\n\n- risk: S1\n- review: self\n": "records no engineering review",
            "\n## [DEV-20261204-001] template left as is\n\n- risk: S0|S1|S2\n- review: self, engineering\n": "no valid risk",
            "\n## [DEV-20261204-001] no risk\n\n- review: self, engineering\n": "no valid risk",
        }
        for entry, expected in cases.items():
            log.write_text(clean + entry, encoding="utf-8")
            assert expected in lint("--allow-placeholders", ok=False), f"lint accepted:{entry}"
        log.write_text(
            clean
            + "\n## [DEV-20261204-001] new format\n\n- risk: S2\n- review: self, engineering, architecture\n"
            + "\n## [DEV-20261204-002] trivial\n\n- risk: S0\n- review: self\n"
            + '\n## [DEV-20261204-003] legacy 0.7 entry\n\n```yaml\nrisk: S1\nrefs: "R+ K+ E+ | c+"\n```\n'
            + "\n## [DEV-20260101-001] predates the risk field\n",
            encoding="utf-8",
        )
        assert "DEV-20260101-001 has no valid risk" in lint("--allow-placeholders")  # warning only

        # --- plans
        p("plans/active/2026-12-04-done.md").write_text("---\nstatus: completed\n---\n", encoding="utf-8")
        assert "move it to plans/completed" in lint("--allow-placeholders")

        # --- wiki: orphan pages, missing or unresolvable sources, unregistered or modified raw files
        page = p("llm-wiki/wiki/registry.md")
        front = "---\ntype: component\nstatus: active\n{}\n---\n# Registry\n"
        page.write_text(front.format("sources: []"), encoding="utf-8")
        output = lint("--allow-placeholders", ok=False)
        assert "not listed in index.md" in output and "has no sources" in output
        append(p("llm-wiki/wiki/index.md"), "| [Registry](./registry.md) | component | r | active | 2026-12-04 |\n")
        page.write_text(front.format("sources:\n  - SRC-2026-001"), encoding="utf-8")
        assert "SRC-2026-001, which is not in raw/MANIFEST.md" in lint("--allow-placeholders", ok=False)
        page.write_text(front.format("sources:\n  - code: src/missing.py#Registry"), encoding="utf-8")
        assert "path that does not exist: src/missing.py" in lint("--allow-placeholders", ok=False)

        raw = p("llm-wiki/raw/2026-12-04-requirements.md")
        raw.write_text("original\n", encoding="utf-8")
        assert "unregistered or was modified" in lint("--allow-placeholders", ok=False)
        sha = hashlib.sha256(b"original\n").hexdigest()
        append(p("llm-wiki/raw/MANIFEST.md"), f"| SRC-2026-001 | {raw.name} | test | 2026-12-04 | {sha} | active |\n")
        page.write_text(front.format("sources:\n  - SRC-2026-001\n  - doc: .engineering/project/STACK.md#Stack"), encoding="utf-8")
        lint("--allow-placeholders")
        page.write_text(front.format("sources:\n  - code: \"AGENTS.md\"\n  - doc: '.engineering/project/STACK.md#Stack'"), encoding="utf-8")
        lint("--allow-placeholders")  # quoted paths
        page.write_text(front.format("source_ids: [SRC-2026-001]"), encoding="utf-8")  # legacy 0.7 field
        lint("--allow-placeholders")
        raw.write_text("tampered\n", encoding="utf-8")
        assert "unregistered or was modified" in lint("--allow-placeholders", ok=False)
        raw.write_text("original\n", encoding="utf-8")

        # --- guards
        assert "into itself" in run("install", "--project", str(ROOT), ok=False)
        version = p("team/VERSION.md")
        version.write_text(read(version).replace("0.8.0-rc.2", "99.0.0"), encoding="utf-8")
        assert "refusing to downgrade" in install(ok=False)

        # --- --no-claude leaves CLAUDE.md alone
        other = Path(temp) / "no-claude"
        other.mkdir()
        run("install", "--project", str(other), "--no-claude")
        assert not (other / "CLAUDE.md").exists()
        run("lint", "--project", str(other), "--allow-placeholders")

    print("test_harness: PASS")


if __name__ == "__main__":
    main()
