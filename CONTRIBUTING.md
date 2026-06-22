# Contributing

This repo catalogs repeatable worker / cloud-function / Kubernetes / MCP /
LLM-tool / LLM-skill / browser-worker / workflow / ETL **capability actions**.
It is evidence-first: every catalog entry carries source URLs, discovery is not
trust, and candidates are not active capabilities.

## Adding / updating catalog entries

- Catalog data lives in `catalog/*.json`; human-readable write-ups in
  `reports/*.md`; schemas in `schemas/`. Generator scripts are in `.agent/`.
- Every entry must cite **source URLs** and stay descriptive — do not add code
  that runs cloud resources, containers, paid APIs, or untrusted payloads.
- `catalog/*.json` must be valid JSON (CI validates this).

## Pull requests

Fork, branch, add/update entries with sources, ensure `catalog/*.json` parses,
and open a PR describing the vertical(s) and sources you added.
