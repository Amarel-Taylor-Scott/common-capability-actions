#!/usr/bin/env python3
"""Strict schema and projection validation for the capability catalogue."""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry
from referencing import Resource


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_ROOT = ROOT / "schemas"
CATALOG_ROOT = ROOT / "catalog"
CONDITION_RE = re.compile(r"^depends_on_[a-z0-9_]+$")


def _schemas() -> tuple[dict[str, object], Registry]:
    values = [
        json.loads(path.read_text(encoding="utf-8"))
        for path in sorted(SCHEMA_ROOT.glob("*.schema.json"))
    ]
    registry = Registry().with_resources(
        (str(value["$id"]), Resource.from_contents(value)) for value in values
    )
    action = next(
        value for value in values if str(value.get("$id", "")).endswith("CapabilityAction.v1.schema.json")
    )
    return action, registry


def validate() -> list[str]:
    problems: list[str] = []
    for path in sorted((*CATALOG_ROOT.rglob("*.json"), *SCHEMA_ROOT.rglob("*.json"))):
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            problems.append(f"{path.relative_to(ROOT)}: invalid JSON: {exc}")

    action_schema, registry = _schemas()
    validator = Draft202012Validator(
        action_schema,
        registry=registry,
        format_checker=FormatChecker(),
    )
    jsonl_path = CATALOG_ROOT / "capability-actions.jsonl"
    raw = jsonl_path.read_text(encoding="utf-8")
    if raw and not raw.endswith("\n"):
        problems.append("catalog/capability-actions.jsonl: missing final newline")
    records: list[dict[str, object]] = []
    for line_number, line in enumerate(raw.splitlines(), start=1):
        try:
            value = json.loads(line)
        except json.JSONDecodeError as exc:
            problems.append(f"catalog/capability-actions.jsonl:{line_number}: {exc}")
            continue
        if not isinstance(value, dict):
            problems.append(f"catalog/capability-actions.jsonl:{line_number}: expected object")
            continue
        errors = sorted(validator.iter_errors(value), key=lambda error: tuple(error.path))
        problems.extend(
            f"catalog/capability-actions.jsonl:{line_number}:{'/'.join(map(str, error.path))}: {error.message}"
            for error in errors
        )
        policy = value.get("security_policy")
        if isinstance(policy, dict):
            condition = policy.get("secrets_condition")
            if condition is not None:
                if not isinstance(condition, str) or not CONDITION_RE.fullmatch(condition):
                    problems.append(
                        f"catalog/capability-actions.jsonl:{line_number}: invalid secrets_condition"
                    )
                if policy.get("secrets_required") is not True:
                    problems.append(
                        f"catalog/capability-actions.jsonl:{line_number}: conditional secrets require secrets_required=true"
                    )
        scores = value.get("scores")
        fit = value.get("teleon_fit_score")
        if isinstance(scores, dict) and all(isinstance(item, int) for item in scores.values()):
            if fit != sum(scores.values()):
                problems.append(
                    f"catalog/capability-actions.jsonl:{line_number}: teleon_fit_score does not equal score sum"
                )
        records.append(value)

    ids = [str(value.get("action_id", "")) for value in records]
    if len(ids) != len(set(ids)):
        problems.append("catalog/capability-actions.jsonl: duplicate action_id")
    if ids != sorted(ids):
        problems.append("catalog/capability-actions.jsonl: records are not ordered by action_id")

    csv_path = CATALOG_ROOT / "capability-actions.csv"
    with csv_path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    csv_ids = [row.get("action_id", "") for row in rows]
    if csv_ids != ids:
        problems.append("catalog/capability-actions.csv: action_id projection differs from JSONL")
    by_id = {str(value["action_id"]): value for value in records if "action_id" in value}
    for line_number, row in enumerate(rows, start=2):
        record = by_id.get(row.get("action_id", ""))
        if record is None:
            continue
        expected = {
            "display_name": str(record.get("display_name", "")),
            "category": str(record.get("category", "")),
            "teleon_fit_score": str(record.get("teleon_fit_score", "")),
            "primary_runtime": str((record.get("runtime_classes") or [""])[0]),
            "source_count": str(len(record.get("source_urls") or [])),
        }
        for field, value in expected.items():
            if row.get(field) != value:
                problems.append(
                    f"catalog/capability-actions.csv:{line_number}: {field} projection mismatch"
                )
    return problems


def main() -> int:
    problems = validate()
    if problems:
        print("catalog validation failed:", file=sys.stderr)
        for problem in problems:
            print(f"- {problem}", file=sys.stderr)
        return 1
    line_count = sum(1 for line in (CATALOG_ROOT / "capability-actions.jsonl").read_text().splitlines() if line)
    condition_count = sum(
        1
        for line in (CATALOG_ROOT / "capability-actions.jsonl").read_text().splitlines()
        if "secrets_condition" in line
    )
    print(f"validated {line_count} capability actions ({condition_count} conditional secret policies)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
