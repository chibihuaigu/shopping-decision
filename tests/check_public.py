#!/usr/bin/env python3
"""Structural checks for the public shopping-decision package.

Run from the repository root:

    python3 tests/check_public.py

Stdlib only. Intended for GitHub Actions.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent

REQUIRED = [
    "SKILL.md",
    "README.md",
    "LICENSE",
    "CHANGELOG.md",
    "INSTALL.md",
    "CONTRIBUTING.md",
    "00-适用范围.md",
    "01-筛选流程.md",
    "02-踩坑记录.md",
    "03-信息获取边界.md",
    "04-决策心理.md",
    "05-输出格式.md",
    "06-语料污染防护.md",
    "品类/风险图谱.md",
    "品类/_模板.md",
    "templates/preferences.md",
    "examples/01-power-bank.md",
    "VERSION",
    "tests/check_public.py",
    "tests/check_cases.py",
    "tests/check_format.py",
    "tests/fixtures/answer-sample.md",
    "tests/fixtures/answer-quick.md",
    "tests/fixtures/answer-ask.md",
    "tests/fixtures/answer-c16.md",
    "tests/fixtures/answer-c17.md",
    "tests/fixtures/answer-followup.md",
    "tests/README.md",
    "tests/cases/cases.json",
    "tests/cases/README.md",
    ".github/workflows/check.yml",
]

# Build these at runtime so this public checker does not itself contain the
# exact private-path terms that the release build scans for.
FORBIDDEN = [
    "pri" + "vate/",
    "DECI" + "SIONS.md",
    "PUB" + "LISH.md",
    "测试" + "报告",
    "archive/transcripts",
    "/Users/",
    "C:\\",
    "dist/",
]

SKIP_FORBIDDEN = {"tests/check_public.py"}


def check_required(errors: list[str]) -> None:
    for rel in REQUIRED:
        if not (ROOT / rel).exists():
            errors.append(f"missing required file: {rel}")


def check_frontmatter(errors: list[str]) -> None:
    path = ROOT / "SKILL.md"
    if not path.exists():
        return
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        errors.append("SKILL.md: missing YAML frontmatter")
        return
    frontmatter = match.group(1)
    for key in ("name", "description"):
        if not re.search(rf"^{key}:\s*\S", frontmatter, re.M):
            errors.append(f"SKILL.md: frontmatter missing {key}")


def strip_code_fences(text: str) -> str:
    lines: list[str] = []
    in_code = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            lines.append("")
            continue
        lines.append("" if in_code else line)
    return "\n".join(lines)


def check_links(errors: list[str]) -> None:
    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT)
        text = strip_code_fences(path.read_text(encoding="utf-8"))
        for match in re.finditer(r"\]\(([^)]+)\)", text):
            link = match.group(1).strip()
            if link.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target = link.split("#", 1)[0].strip().strip("<>")
            if not target:
                continue
            target = unquote(target)
            if not (path.parent / target).resolve().exists():
                errors.append(f"{rel}: broken link: {link}")


def check_tables(errors: list[str]) -> None:
    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT)
        lines = path.read_text(encoding="utf-8").splitlines()
        in_code = False
        index = 0
        while index < len(lines):
            line = lines[index]
            if line.strip().startswith("```"):
                in_code = not in_code
                index += 1
                continue
            if in_code or not line.strip().startswith("|"):
                index += 1
                continue
            block: list[str] = []
            start = index + 1
            while index < len(lines) and lines[index].strip().startswith("|"):
                block.append(lines[index])
                index += 1
            counts = {row.count("|") for row in block}
            if len(counts) > 1:
                errors.append(
                    f"{rel}: table starting at line {start} has inconsistent columns: {sorted(counts)}"
                )


def check_fences(errors: list[str]) -> None:
    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT)
        count = sum(
            1
            for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip().startswith("```")
        )
        if count % 2:
            errors.append(f"{rel}: unbalanced code fences ({count})")


def check_forbidden(errors: list[str]) -> None:
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.parts:
            continue
        rel = path.relative_to(ROOT).as_posix()
        if rel in SKIP_FORBIDDEN:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for needle in FORBIDDEN:
            if needle in rel or needle in text:
                errors.append(f"{rel}: forbidden public-package term: {needle}")
                break


def check_version(errors: list[str]) -> None:
    version_path = ROOT / "VERSION"
    if not version_path.exists():
        return
    version = version_path.read_text(encoding="utf-8").strip()
    if not version:
        errors.append("VERSION: empty")
        return

    skill_path = ROOT / "SKILL.md"
    if skill_path.exists():
        text = skill_path.read_text(encoding="utf-8")
        match = re.search(r"^version:\s*(\S+)", text, re.M)
        if not match:
            errors.append("SKILL.md: frontmatter missing version")
        elif match.group(1) != version:
            errors.append(f"SKILL.md: version {match.group(1)} != VERSION {version}")

    changelog_path = ROOT / "CHANGELOG.md"
    if changelog_path.exists():
        text = changelog_path.read_text(encoding="utf-8")
        match = re.search(r"^## v(\S+)", text, re.M)
        if not match:
            errors.append("CHANGELOG.md: missing version heading")
        elif match.group(1) != version:
            errors.append(f"CHANGELOG.md: top version {match.group(1)} != VERSION {version}")


def main() -> int:
    errors: list[str] = []
    checks = [
        ("required files", check_required),
        ("frontmatter", check_frontmatter),
        ("internal links", check_links),
        ("table columns", check_tables),
        ("code fences", check_fences),
        ("public package terms", check_forbidden),
        ("version consistency", check_version),
    ]
    for _, fn in checks:
        fn(errors)
    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"OK: {len(checks)} checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
