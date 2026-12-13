#!/usr/bin/env python3
"""Validate decision cases, and optionally check an answer against one case.

Run from the repository root:

    python3 tests/check_cases.py
    python3 tests/check_cases.py --answer C07 answer.txt

Stdlib only. The answer check is a keyword smoke test, not a judge.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CASES = ROOT / "tests" / "cases" / "cases.json"
EXITS = {"能买", "不能买", "能买待核", "不必买", "范围外", "待澄清"}


def load_cases() -> list[dict]:
    data = json.loads(CASES.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("cases.json must be a JSON list")
    return data


def validate(cases: list[dict]) -> list[str]:
    errors: list[str] = []
    if not 6 <= len(cases) <= 24:
        errors.append(f"cases.json: expected 6-24 cases, got {len(cases)}")

    seen: set[str] = set()
    for index, case in enumerate(cases, 1):
        prefix = f"case #{index}"
        if not isinstance(case, dict):
            errors.append(f"{prefix}: must be an object")
            continue

        case_id = case.get("id")
        if not isinstance(case_id, str) or not re.fullmatch(r"C\d{2}", case_id):
            errors.append(f"{prefix}: id must look like C01")
        elif case_id in seen:
            errors.append(f"{prefix}: duplicate id {case_id}")
        else:
            seen.add(case_id)

        for key in ("title", "input", "why"):
            value = case.get(key)
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{prefix}: {key} must be a non-empty string")

        if case.get("expected_exit") not in EXITS:
            errors.append(f"{prefix}: expected_exit must be one of {sorted(EXITS)}")

        for key in ("expected_signals", "boundary_signals"):
            value = case.get(key)
            if not isinstance(value, list) or not value:
                errors.append(f"{prefix}: {key} must be a non-empty list")
            elif not all(isinstance(item, str) and item.strip() for item in value):
                errors.append(f"{prefix}: {key} must contain non-empty strings")

        forbidden = case.get("forbidden_signals", [])
        if not isinstance(forbidden, list):
            errors.append(f"{prefix}: forbidden_signals must be a list")
        elif not all(isinstance(item, str) and item.strip() for item in forbidden):
            errors.append(f"{prefix}: forbidden_signals must contain non-empty strings")

        max_chars = case.get("max_chars")
        if max_chars is not None and (
            not isinstance(max_chars, int) or isinstance(max_chars, bool) or max_chars <= 0
        ):
            errors.append(f"{prefix}: max_chars must be a positive integer")

    return errors


def check_answer(cases: list[dict], case_id: str, answer_path: str) -> int:
    case = next((item for item in cases if item.get("id") == case_id), None)
    if case is None:
        print(f"FAIL: unknown case {case_id}")
        return 1

    try:
        text = Path(answer_path).read_text(encoding="utf-8")
    except OSError as exc:
        print(f"FAIL: {exc}")
        return 1

    missing = [signal for signal in case["expected_signals"] if signal not in text]
    missing_boundary = [signal for signal in case["boundary_signals"] if signal not in text]
    forbidden = [signal for signal in case.get("forbidden_signals", []) if signal in text]
    max_chars = case.get("max_chars")
    too_long = bool(max_chars and len(text) > max_chars)

    if missing or forbidden or too_long:
        print(f"FAIL {case_id}")
        if missing:
            print(f"- missing expected signals: {missing}")
        if forbidden:
            print(f"- forbidden signals: {forbidden}")
        if too_long:
            print(f"- answer too long: {len(text)} chars (max {max_chars})")
        if missing_boundary:
            print(f"- missing boundary signals (warn): {missing_boundary}")
        return 1

    print(f"PASS {case_id}")
    if missing_boundary:
        print(f"- boundary signals not found (warn): {missing_boundary}")
    return 0


def check_fixtures(cases: list[dict]) -> int:
    """Run keyword smoke tests for cases that have a fixture answer."""
    failures = 0
    for case in cases:
        path = ROOT / "tests" / "fixtures" / f"answer-{case['id'].lower()}.md"
        if path.exists():
            failures += check_answer(cases, case["id"], str(path))
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate decision cases.")
    parser.add_argument(
        "--answer",
        nargs=2,
        metavar=("CASE_ID", "FILE"),
        help="check an answer file against one case",
    )
    args = parser.parse_args()

    try:
        cases = load_cases()
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"FAIL: {exc}")
        return 1

    errors = validate(cases)
    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    if not args.answer:
        fixture_failures = check_fixtures(cases)
        if fixture_failures:
            return 1
        print(f"OK: {len(cases)} cases")
        return 0

    case_id, answer_path = args.answer
    return check_answer(cases, case_id, answer_path)


if __name__ == "__main__":
    sys.exit(main())
