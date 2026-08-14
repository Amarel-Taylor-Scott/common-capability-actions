# Common Capability Actions

This side repo catalogs repeatable worker, cloud-function, Kubernetes, MCP,
LLM-tool, LLM-skill, browser-worker, workflow, and ETL actions that could later
become Teleon `CapabilityTask` candidates or Open*Hub artifacts.

The repo is evidence-first:

- every catalog entry carries source URLs
- discovery is not trust
- candidates are not active capabilities
- no cloud resources, containers, secrets, paid APIs, or untrusted code are run
- promotion into Teleon requires separate harnesses, policy gates, receipts,
  and human approval

Current first slice:

```text
cloud functions + Kubernetes workers
```

Primary artifacts:

- `GOAL.md`: side-agent operating goal
- `catalog/capability-actions.jsonl`: source-backed action catalog
- `schemas/CapabilityAction.v1.schema.json`: catalog schema
- `reports/`: ranked findings and pattern summaries
- `sources/`: source ledger and notes
- `.agent/`: loop state, receipts, and blocker ledger

Validate every schema, JSONL record, conditional secret policy, score total,
ordering invariant, and CSV projection locally:

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_catalog.py
pytest -q
```

`security_policy.secrets_required` is always boolean. Conditional availability
is represented separately as `secrets_condition` using the constrained
`depends_on_<condition>` vocabulary; a condition implies
`secrets_required: true`.
