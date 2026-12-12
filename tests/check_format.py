#!/usr/bin/env python3
"""Smoke-test the answer format. Not an LLM judge.

Covers full and compact reports. Ask-first replies intentionally have no
evidence table, so run this only on recommendation answers.

Run from the repository root:

    python3 tests/check_format.py
    python3 tests/check_format.py --answer answer.md
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT = ROOT / "tests" / "fixtures" / "answer-sample.md"

CHECKS = [
    ("结论", [r"\*\*结论\*\*", r"^结论[:：]"]),
    ("边界", [r"边界[:：]"]),
    ("状态", [r"状态"]),
    ("决策路径", [r"决策路径"]),
    ("证据链", [r"证据链"]),
    ("反例", [r"反例"]),
    ("查不到", [r"查不到"]),
    ("剩余风险", [r"剩余风险"]),
    ("下一步", [r"下一步"]),
]


def check(text: str) -> list[str]:
    errors: list[str] = []
    for name, patterns in CHECKS:
        if not any(re.search(pattern, text, re.M) for pattern in patterns):
            errors.append(f"missing: {name}")

    match = re.search(r"决策路径(.*?)(?:\n##|\Z)", text, re.S)
    if match and not any(marker in match.group(1) for marker in ("├", "└", "→", "如果")):
        errors.append("decision path: no tree/if-then marker")

    evidence = re.search(r"证据链(.*?)(?:\n##|\Z)", text, re.S)
    if evidence:
        section = evidence.group(1)
        if "来源" not in section:
            errors.append("evidence chain: missing 来源")
        if not any(word in section for word in ("类型", "级别")):
            errors.append("evidence chain: missing 类型/级别")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Check answer-format markers.")
    parser.add_argument("--answer", help="answer file to check")
    args = parser.parse_args()

    path = Path(args.answer) if args.answer else DEFAULT
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"FAIL: {exc}")
        return 1

    errors = check(text)
    if errors:
        print(f"FAIL: {path}")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"OK: {len(CHECKS)} format checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
