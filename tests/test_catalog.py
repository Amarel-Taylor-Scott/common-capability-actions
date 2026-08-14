from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_strict_catalog_validator_accepts_checked_in_projection():
    result = subprocess.run(
        [sys.executable, "scripts/validate_catalog.py"],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert "conditional secret policies" in result.stdout


def test_secret_policy_is_boolean_with_separate_condition():
    records = [
        json.loads(line)
        for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines()
        if line
    ]
    policies = [record["security_policy"] for record in records]
    assert all(isinstance(policy["secrets_required"], bool) for policy in policies)
    conditional = [policy for policy in policies if "secrets_condition" in policy]
    assert len(conditional) == 59
    assert all(policy["secrets_required"] is True for policy in conditional)
    assert all(policy["secrets_condition"].startswith("depends_on_") for policy in conditional)
