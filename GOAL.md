# Common Capability Actions - Side-Agent Research Goal

Search the public web and GitHub for common repeatable actions that companies,
AI agents, cloud systems, K8s workers, serverless functions, MCP tools, LLM
tools, and LLM skills perform repeatedly.

Build and maintain a standalone catalog in this repo:

```text
common-capability-actions
```

Each loop cycle should research one slice, add or improve 10-25 source-backed
`CapabilityAction` entries, update schemas/catalogs/reports/sources/quarantine,
append a receipt to `.agent/research-log.md`, and stop after one completed
batch.

Current loop command:

```text
/loop 1800 /goal follow docs/architecture/common-capability-actions-side-agent-prompt.md for 5 days. Continue building /home/username/code_projects/common-capability-actions. Each cycle: research one slice, add or improve 10-25 source-backed CapabilityAction entries, update schemas/catalogs/reports/sources/quarantine, preserve all existing data, do not install packages, do not use secrets, do not run cloud/container resources, do not call paid APIs, and stop after one completed batch.
```

## Constraints

- Do not modify production AI Done Right, Teleon, Baltor, or Open*Hub systems.
- Do not install packages.
- Do not run cloud resources.
- Do not run containers.
- Do not use secrets.
- Do not call paid APIs.
- Do not execute untrusted code.
- Do not scrape private systems.
- Do not prune or delete existing capture artifacts.
- Do not recommend shared-key, bypass, reverse-engineered, or illegitimate LLM
  endpoints.

## Core Laws

- Discovery is not trust.
- Output is not truth.
- Candidate is not active.
- Tools do not equal capability.
- Benchmark result is evidence, not promotion authority.
- CapabilityTask stays stable; implementation and runtime may change behind
  evidence and policy gates.

## First Slice

Cloud functions and Kubernetes workers.

Target patterns:

- webhook handler
- scheduled refresh
- queue consumer
- file processor
- document processor
- browser render worker
- API polling worker
- status checker
- ETL transformer
- embedding/index refresh
- log processor
- alert handler
- report generator
- retry/DLQ worker
- human approval router
