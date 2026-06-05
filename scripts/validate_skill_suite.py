#!/usr/bin/env python3
"""Validate the blog-skill suite structure and routing contracts."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path


DEFAULT_REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SKILLS_DIR = DEFAULT_REPO_ROOT / ".agents" / "skills"
REQUIRED_CONTRACT_FIELDS = (
    "Inputs:",
    "Outputs:",
    "Boundaries:",
    "Success gate:",
    "If gate fails:",
)
REQUIRED_SKILLS = {
    "search-blog-theme",
    "find-style-references",
    "make-personal-site",
    "copy-website-style",
    "personalize-site",
    "add-blog-posts",
    "edit-site-part",
    "review-static-site",
    "publish-static-site",
    "build-personal-site",
    "from-idea-to-personal-site",
}
LEGACY_SKILL_NAMES = {
    "blog-publisher",
    "blog-content-transfer",
}
EXPECTED_FIXTURES = {
    "valid-static-site",
    "root-absolute-broken-site",
    "privacy-leak-site",
}
REFERENCE_RE = re.compile(r"`(references/[^`]+)`|`(scripts/[^`]+)`")
CHILD_SKILL_RE = re.compile(r"`([a-z0-9][a-z0-9-]{1,63})`")


@dataclass
class Issue:
    level: str
    path: str
    message: str


@dataclass
class Report:
    errors: list[Issue] = field(default_factory=list)
    warnings: list[Issue] = field(default_factory=list)

    def error(self, path: Path | str, message: str) -> None:
        self.errors.append(Issue("error", str(path), message))

    def warning(self, path: Path | str, message: str) -> None:
        self.warnings.append(Issue("warning", str(path), message))


def parse_frontmatter(text: str) -> tuple[dict[str, str], str | None]:
    if not text.startswith("---\n"):
        return {}, "missing YAML frontmatter"
    end = text.find("\n---", 4)
    if end == -1:
        return {}, "unterminated YAML frontmatter"
    raw = text[4:end].strip().splitlines()
    data: dict[str, str] = {}
    for line in raw:
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip("\"'")
    return data, None


def iter_skill_dirs(skills_dir: Path) -> list[Path]:
    return sorted(path for path in skills_dir.iterdir() if path.is_dir())


def check_reference_paths(skill_dir: Path, text: str, report: Report) -> None:
    for match in REFERENCE_RE.finditer(text):
        rel = next(group for group in match.groups() if group)
        target = skill_dir / rel
        if not target.exists():
            report.error(skill_dir.name, f"referenced resource does not exist: {rel}")


def check_child_skill_refs(skill_dir: Path, text: str, skill_names: set[str], report: Report) -> None:
    for name in sorted(set(CHILD_SKILL_RE.findall(text))):
        if name in LEGACY_SKILL_NAMES:
            report.error(skill_dir.name, f"legacy skill reference remains: {name}")
        if name.endswith(".html") or name.endswith(".json") or name.endswith(".css") or name.endswith(".js"):
            continue
        if name in {
            "utf-8",
            "root-absolute",
            "page-relative",
            "file",
            "http-server",
            "no-framework",
            "one-click",
            "static-html",
            "github-pages",
            "cloudflare-pages",
            "direct-upload",
            "build-command",
            "output-directory",
            "publish-directory",
            "custom-domain",
            "server-root-only",
        }:
            continue
        if name.endswith("-site") or name.endswith("-posts") or name.endswith("-theme"):
            if name not in skill_names:
                report.warning(skill_dir.name, f"possible missing child skill reference: {name}")


def validate_skill(skill_dir: Path, skill_names: set[str], report: Report, max_lines: int) -> None:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        report.error(skill_dir.name, "missing SKILL.md")
        return

    text = skill_md.read_text(encoding="utf-8")
    frontmatter, fm_error = parse_frontmatter(text)
    if fm_error:
        report.error(skill_md, fm_error)
    else:
        name = frontmatter.get("name")
        description = frontmatter.get("description")
        if name != skill_dir.name:
            report.error(skill_md, f"frontmatter name {name!r} does not match folder name")
        if not description or len(description) < 40:
            report.error(skill_md, "description missing or too short for reliable triggering")

    if "## Contract" not in text:
        report.error(skill_md, "missing ## Contract section")
    for field_name in REQUIRED_CONTRACT_FIELDS:
        if field_name not in text:
            report.error(skill_md, f"missing contract field: {field_name}")

    if "[TODO" in text or "TODO:" in text:
        report.error(skill_md, "TODO template text remains")
    for legacy in LEGACY_SKILL_NAMES:
        if legacy in text:
            report.error(skill_md, f"legacy skill name remains: {legacy}")

    line_count = len(text.splitlines())
    if line_count > max_lines:
        report.warning(skill_md, f"long skill body ({line_count} lines); consider moving detail to references/")

    openai_yaml = skill_dir / "agents" / "openai.yaml"
    if not openai_yaml.exists():
        report.error(skill_dir.name, "missing agents/openai.yaml")

    check_reference_paths(skill_dir, text, report)
    check_child_skill_refs(skill_dir, text, skill_names, report)


def infer_repo_root(skills_dir: Path) -> Path:
    skills_dir = skills_dir.resolve()
    if skills_dir.name == "skills" and skills_dir.parent.name == ".agents":
        return skills_dir.parent.parent
    return DEFAULT_REPO_ROOT


def validate_fixtures(repo_root: Path, report: Report) -> None:
    fixtures_root = repo_root / "tests" / "fixtures"
    if not fixtures_root.exists():
        report.error(fixtures_root, "fixtures directory missing")
        return

    for name in sorted(EXPECTED_FIXTURES):
        fixture = fixtures_root / name
        if not fixture.exists():
            report.error(fixtures_root, f"expected fixture missing: {name}")
            continue
        if not (fixture / "index.html").exists():
            report.error(fixture, "fixture missing index.html")


def validate_suite(skills_dir: Path, max_lines: int) -> Report:
    report = Report()
    if not skills_dir.exists():
        report.error(skills_dir, "skills directory does not exist")
        return report

    skill_dirs = iter_skill_dirs(skills_dir)
    skill_names = {path.name for path in skill_dirs}

    missing = REQUIRED_SKILLS - skill_names
    for name in sorted(missing):
        report.error(skills_dir, f"required skill missing: {name}")

    for skill_dir in skill_dirs:
        validate_skill(skill_dir, skill_names, report, max_lines)

    review_script = skills_dir / "review-static-site" / "scripts" / "static_site_check.py"
    if not review_script.exists():
        report.error(review_script, "review-static-site audit script missing")

    publish_refs = skills_dir / "publish-static-site" / "references"
    for filename in ("path-strategy.md", "cloudflare-pages.md", "github-pages.md", "netlify.md", "vercel.md"):
        if not (publish_refs / filename).exists():
            report.error(publish_refs, f"publish reference missing: {filename}")

    validate_fixtures(infer_repo_root(skills_dir), report)

    return report


def emit(report: Report) -> None:
    print(f"Errors: {len(report.errors)}")
    for issue in report.errors:
        print(f"  - {issue.path}: {issue.message}")
    print(f"Warnings: {len(report.warnings)}")
    for issue in report.warnings:
        print(f"  - {issue.path}: {issue.message}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate the blog-skill suite.")
    parser.add_argument("--skills-dir", type=Path, default=DEFAULT_SKILLS_DIR)
    parser.add_argument("--max-lines", type=int, default=420)
    parser.add_argument("--strict", action="store_true", help="Exit non-zero on warnings as well as errors.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    report = validate_suite(args.skills_dir.resolve(), args.max_lines)
    emit(report)
    if report.errors or (args.strict and report.warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
