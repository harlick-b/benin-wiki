#!/usr/bin/env python3
"""Local wiki quality checks for Benin Gov Wiki.

The checks are intentionally conservative and read-only. They do not use the
network and never modify project files.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[2]
WIKI_ROOT = ROOT / "wiki"

REQUIRED_FRONTMATTER = {
    "sensitivity",
    "source_classification",
    "verification_status",
    "public_reuse",
}
SOURCE_CLASSIFICATIONS = {
    "PUBLIC_SOURCE",
    "EARLY_SIGNAL",
    "INTERNAL_CONTEXT",
    "INTERNAL_ANALYSIS",
    "CONFIDENTIAL_CACTUCE",
    "RESTRICTED",
}
VERIFICATION_STATUSES = {
    "pending",
    "partially_verified",
    "verified",
    "outdated",
    "rejected",
}
OPPORTUNITY_LIFECYCLES = {
    "detected",
    "under_review",
    "qualified",
    "proposal_candidate",
    "contact_strategy",
    "dismissed",
    "expired",
    "won",
    "lost",
}
PUBLIC_OUTPUT_DIRS = (
    WIKI_ROOT / "editorial" / "published",
    WIKI_ROOT / "editorial" / "source-packs",
    ROOT / "outputs",
)


@dataclass
class Finding:
    level: str
    path: Path
    message: str

    def render(self) -> str:
        rel = self.path.relative_to(ROOT)
        return f"{self.level}: {rel}: {self.message}"


@dataclass
class MarkdownPage:
    path: Path
    text: str
    frontmatter: dict[str, str] | None
    body: str


def markdown_files() -> list[Path]:
    return sorted(WIKI_ROOT.rglob("*.md"))


def load_page(path: Path) -> MarkdownPage:
    text = path.read_text(encoding="utf-8")
    frontmatter = parse_frontmatter(text)
    body = text
    if frontmatter is not None:
        end = text.find("\n---", 3)
        if end != -1:
            body = text[end + 4 :]
    return MarkdownPage(path=path, text=text, frontmatter=frontmatter, body=body)


def parse_frontmatter(text: str) -> dict[str, str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    frontmatter_text = text[4:end]
    data: dict[str, str] = {}
    for raw_line in frontmatter_text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def is_template(page: MarkdownPage) -> bool:
    return "_templates" in page.path.parts


def check_frontmatter(page: MarkdownPage) -> list[Finding]:
    findings: list[Finding] = []
    if page.frontmatter is None:
        return [Finding("ERROR", page.path, "missing frontmatter block")]

    for key in sorted(REQUIRED_FRONTMATTER):
        if key not in page.frontmatter:
            findings.append(Finding("ERROR", page.path, f"missing `{key}`"))

    source_classification = page.frontmatter.get("source_classification", "")
    if source_classification and source_classification not in SOURCE_CLASSIFICATIONS:
        findings.append(
            Finding("ERROR", page.path, f"unknown source_classification `{source_classification}`")
        )

    verification_status = page.frontmatter.get("verification_status", "")
    if verification_status and verification_status not in VERIFICATION_STATUSES:
        findings.append(Finding("ERROR", page.path, f"unknown verification_status `{verification_status}`"))

    lifecycle = page.frontmatter.get("lifecycle_status", "")
    if lifecycle and lifecycle not in OPPORTUNITY_LIFECYCLES:
        findings.append(Finding("ERROR", page.path, f"unknown opportunity lifecycle_status `{lifecycle}`"))

    for match in re.finditer(r"(?m)^lifecycle_status:\s*([A-Za-z0-9_-]+)\s*$", page.text):
        value = match.group(1)
        if value and value not in OPPORTUNITY_LIFECYCLES:
            findings.append(Finding("ERROR", page.path, f"unknown opportunity lifecycle_status `{value}`"))

    return findings


def check_seed(page: MarkdownPage) -> list[Finding]:
    if page.frontmatter is None:
        return []
    created_from = page.frontmatter.get("created_from", "")
    is_seed = "datawarehouse_v2.html" in page.text or "raw/internal/seed-maps/" in created_from
    if not is_seed:
        return []

    findings = []
    if page.frontmatter.get("verification_status") != "pending":
        findings.append(Finding("ERROR", page.path, "seed-derived page must keep verification_status: pending"))
    if page.frontmatter.get("public_verification_status", "pending") != "pending":
        findings.append(Finding("ERROR", page.path, "seed-derived page must keep public_verification_status: pending"))
    return findings


def has_source_reference(page: MarkdownPage) -> bool:
    source_patterns = (
        r"(?im)^## Sources\b",
        r"(?im)^## Source\b",
        r"(?im)^## Source Notes\b",
        r"(?im)^## Included Sources\b",
        r"(?im)^- \[.+\]\(.+\)",
        r"raw/",
        r"data/registries/",
        r"http://",
        r"https://",
    )
    return any(re.search(pattern, page.body) for pattern in source_patterns)


def check_sources(page: MarkdownPage) -> list[Finding]:
    if page.frontmatter is None:
        return []
    findings: list[Finding] = []
    status = page.frontmatter.get("verification_status", "")
    if status == "verified" and not has_source_reference(page):
        findings.append(Finding("ERROR", page.path, "page marked verified without source reference"))
    if status in {"pending", "partially_verified"} and not is_template(page):
        findings.append(Finding("WARN", page.path, f"source is not fully verified: {status}"))
    return findings


def check_opportunity(page: MarkdownPage) -> list[Finding]:
    if page.frontmatter is None:
        return []
    entity_type = page.frontmatter.get("entity_type", "")
    is_opportunity = entity_type == "opportunity" or "wiki/opportunities" in page.path.as_posix()
    if not is_opportunity:
        return []
    if "mapped_capabilities" not in page.text and "capabilities-map" not in page.text:
        return [Finding("ERROR", page.path, "opportunity missing mapped capability reference")]
    return []


def check_signal(page: MarkdownPage) -> list[Finding]:
    if page.frontmatter is None or page.frontmatter.get("entity_type") != "signal":
        return []
    findings: list[Finding] = []
    if not re.search(r"actor_ids:|Related Actors|Linked Actors|linked_actor", page.text, re.I):
        findings.append(Finding("ERROR", page.path, "signal missing actor linkage"))
    if not re.search(r"source_id:|## Source\b|## Sources\b|manual_intake_id:|raw_path:", page.text, re.I):
        findings.append(Finding("ERROR", page.path, "signal missing source linkage"))
    return findings


def is_public_output(path: Path) -> bool:
    return any(path.is_relative_to(public_dir) for public_dir in PUBLIC_OUTPUT_DIRS)


def policy_only_confidential_line(line: str) -> bool:
    lowered = line.lower()
    return any(token in lowered for token in ("exclude", "unless explicitly approved", "must not", "keep it out"))


def check_confidential(page: MarkdownPage) -> list[Finding]:
    findings: list[Finding] = []
    if not is_public_output(page.path):
        return findings

    if page.frontmatter is not None:
        for key in ("source_classification", "sensitivity"):
            if page.frontmatter.get(key) in {"CONFIDENTIAL_CACTUCE", "RESTRICTED"}:
                findings.append(Finding("ERROR", page.path, f"public output has {key}: {page.frontmatter[key]}"))

    for line_number, line in enumerate(page.text.splitlines(), start=1):
        if ("CONFIDENTIAL_CACTUCE" in line or "RESTRICTED" in line) and not policy_only_confidential_line(line):
            findings.append(
                Finding("ERROR", page.path, f"confidential/restricted marker in public output line {line_number}")
            )
    return findings


def check_links(page: MarkdownPage) -> list[Finding]:
    findings: list[Finding] = []
    for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", page.text):
        target = match.group(1).strip()
        if not target or target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        target = target.split("#", 1)[0]
        if not target:
            continue
        resolved = (page.path.parent / target).resolve()
        try:
            resolved.relative_to(ROOT)
        except ValueError:
            findings.append(Finding("ERROR", page.path, f"link escapes repository: {target}"))
            continue
        if not resolved.exists():
            findings.append(Finding("ERROR", page.path, f"broken wiki link: {target}"))
    return findings


def run_checks(selected: set[str]) -> list[Finding]:
    pages = [load_page(path) for path in markdown_files()]
    findings: list[Finding] = []
    for page in pages:
        if "wiki" in selected:
            findings.extend(check_frontmatter(page))
            findings.extend(check_opportunity(page))
            findings.extend(check_signal(page))
        if "sources" in selected:
            findings.extend(check_sources(page))
        if "confidential" in selected:
            findings.extend(check_confidential(page))
        if "seed" in selected:
            findings.extend(check_seed(page))
        if "links" in selected:
            findings.extend(check_links(page))
    return findings


def command_to_checks(command: str) -> set[str]:
    if command == "all":
        return {"wiki", "sources", "confidential", "seed", "links"}
    return {command}


def print_findings(findings: Iterable[Finding]) -> tuple[int, int]:
    errors = 0
    warnings = 0
    for finding in findings:
        print(finding.render())
        if finding.level == "ERROR":
            errors += 1
        else:
            warnings += 1
    print(f"Summary: {errors} error(s), {warnings} warning(s)")
    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description="Run local Benin Gov Wiki quality checks.")
    parser.add_argument(
        "command",
        choices=["all", "wiki", "sources", "confidential", "seed", "links"],
        nargs="?",
        default="all",
    )
    args = parser.parse_args()
    findings = run_checks(command_to_checks(args.command))
    errors, _warnings = print_findings(findings)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
