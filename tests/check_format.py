#!/usr/bin/env python3
"""Smoke-test answer format for full, quick, and ask modes.

Run from the repository root:

    python3 tests/check_format.py
    python3 tests/check_format.py --mode quick --answer answer.md
    python3 tests/check_format.py --mode ask --answer answer.md

Full and quick modes check structure only, not reasoning quality. Ask mode
checks length and question count; it intentionally has no evidence table.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = {
    "full": ROOT / "tests" / "fixtures" / "answer-sample.md",
    "quick": ROOT / "tests" / "fixtures" / "answer-quick.md",
    "ask": ROOT / "tests" / "fixtures" / "answer-ask.md",
    "followup": ROOT / "tests" / "fixtures" / "answer-followup.md",
}

FULL_CHECKS = [
    ("结论", [r"\*\*结论\*\*", r"^结论[:：]"]),
    ("边界", [r"边界\*\*[:：]", r"边界[:：]"]),
    ("状态", [r"状态"]),
    ("决策路径", [r"决策路径"]),
    ("证据链", [r"证据链"]),
    ("反例", [r"反例"]),
    ("查不到", [r"查不到"]),
    ("剩余风险", [r"剩余风险"]),
    ("下一步", [r"下一步"]),
    ("依据", [r"依据类型"]),
    ("兜底", [r"兜底"]),
]

QUICK_CHECKS = [
    ("结论", [r"\*\*结论\*\*", r"^结论[:：]"]),
    ("边界", [r"边界\*\*[:：]", r"边界[:：]"]),
    ("状态", [r"状态"]),
    ("证据链", [r"证据链"]),
    ("下一步", [r"下一步"]),
    ("依据", [r"依据类型"]),
    ("兜底", [r"兜底"]),
]

FOLLOWUP_CHECKS = [
    ("结论", [r"\*\*结论\*\*", r"^结论[:：]"]),
    ("边界", [r"边界\*\*[:：]", r"边界[:：]"]),
    ("状态", [r"状态"]),
    ("证据链", [r"证据链"]),
    ("下一步", [r"下一步"]),
]

ASK_MAX_CHARS = 220


def check_sections(text: str, checks: list[tuple[str, list[str]]]) -> list[str]:
    errors: list[str] = []
    for name, patterns in checks:
        if not any(re.search(pattern, text, re.M) for pattern in patterns):
            errors.append(f"missing: {name}")
    return errors


def check_decision_path(text: str) -> list[str]:
    match = re.search(r"决策路径(.*?)(?:\n##|\Z)", text, re.S)
    if match and not any(marker in match.group(1) for marker in ("├", "└", "→", "如果")):
        return ["decision path: no tree/if-then marker"]
    return []


def check_evidence(text: str) -> list[str]:
    evidence = re.search(r"证据链(.*?)(?:\n##|\Z)", text, re.S)
    if not evidence:
        return []
    section = evidence.group(1)
    errors: list[str] = []
    if "来源" not in section:
        errors.append("evidence chain: missing 来源")
    if not any(word in section for word in ("类型", "级别")):
        errors.append("evidence chain: missing 类型/级别")
    return errors


def check_ask(text: str) -> list[str]:
    errors: list[str] = []
    questions = text.count("？") + text.count("?")
    if not 1 <= questions <= 2:
        errors.append(f"ask: expected 1-2 questions, got {questions}")
    if len(text) > ASK_MAX_CHARS:
        errors.append(f"ask: too long ({len(text)} chars, max {ASK_MAX_CHARS})")
    return errors


def check(text: str, mode: str) -> list[str]:
    if mode == "ask":
        return check_ask(text)
    if mode == "followup":
        return check_sections(text, FOLLOWUP_CHECKS) + check_evidence(text)
    checks = FULL_CHECKS if mode == "full" else QUICK_CHECKS
    return check_sections(text, checks) + check_decision_path(text) + check_evidence(text)


def run(path: Path, mode: str) -> int:
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"FAIL: {exc}")
        return 1

    errors = check(text, mode)
    if errors:
        print(f"FAIL: {path} ({mode})")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"OK: {mode} ({path.name})")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Check answer-format markers.")
    parser.add_argument("--answer", help="answer file to check")
    parser.add_argument("--mode", choices=("full", "quick", "ask", "followup"), default="full")
    args = parser.parse_args()

    if args.answer:
        return run(Path(args.answer), args.mode)

    failures = 0
    for mode in ("full", "quick", "ask", "followup"):
        failures += run(FIXTURES[mode], mode)
    if failures:
        return 1
    print(
        f"OK: {len(FULL_CHECKS)} full / {len(QUICK_CHECKS)} quick / "
        f"ask length+questions / {len(FOLLOWUP_CHECKS)} followup"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
