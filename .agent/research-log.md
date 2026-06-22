# Research Log

## 2026-06-09T15:05:00Z - Batch 1

Cycle status: complete for one bounded batch.

Research slice selected: cloud functions + Kubernetes workers.

Sources searched:

- AWS Lambda official docs and examples
- Google Cloud Functions and Cloud Run Jobs docs
- Azure Functions triggers, bindings, and samples
- Kubernetes Job and CronJob docs
- KEDA ScaledJob docs
- Knative Functions docs
- Dapr Workflow docs

New actions added: 31.

Existing actions improved: 0.

Quarantine items added: 0.

Top Teleon candidates:

- `function.queue_message_consumer`
- `function.scheduled_refresh`
- `function.http_webhook_ingest`
- `k8s.retry_dlq_worker`
- `function.event_bus_router`
- `k8s.human_approval_router`
- `workflow.durable_multi_step_task`

Top quick demos:

- `function.health_check_status_poll`
- `function.scheduled_refresh`
- `function.http_webhook_ingest`
- `function.queue_message_consumer`
- `function.image_thumbnail_processor`

Honest gaps:

- Catalog entries are source-backed research candidates, not runnable adapters.
- No JSON Schema validation package was installed.
- No provider-specific code was executed.
- The next cycle should add MCP/read-only tool cards and stronger source
  coverage from official MCP and agent-framework repos.

Next research slice: MCP tools and read-only agent tool interfaces.

## 2026-06-09T15:10:00Z - Side-Agent Reconciliation

Hilbert reported Batch 1 complete with 25 action entries and 4 quarantine
items. The main workspace already contained 31 canonical source-backed entries,
so the larger local catalog was preserved.

Merged from Hilbert report:

- Added 4 quarantine exclusions for shared-key LLM endpoints, paywall/private
  scraping, destructive infrastructure automation without approval, and
  secret-logging demos.
- Added `catalog/alias-map.json` to map Hilbert's reported action IDs onto the
  canonical local action IDs.

No entries were deleted.

## 2026-06-09T15:20:00Z - Starting Places Research

Added a starting-place source map for the next 5-day loop cycles.

Files added:

- `sources/starting-places.json`
- `reports/starting-places.md`

Files updated:

- `sources/sources.bib.json`
- `sources/source-notes.md`
- `.agent/research-state.json`

Internal workspace note:

- `START-HERE-CLAUDE-CODE.md`, `products.js`, `BACKEND-STACK.md`,
  `POSITIONING-AUDIT.md`, `HANDOFF.md`, and `CLAUDE-CODE.md` were not found at
  the inspected workspace depth, so the side repo uses the current Teleon
  architecture docs and local catalog as internal seeds.

Next recommended batch: MCP Registry and read-only agent-facing worker wrappers.

## 2026-06-09T15:35:00Z - Batch 2

Cycle status: complete for one bounded batch.

Research slice selected: MCP Registry and read-only agent-facing worker
wrappers.

Sources searched:

- MCP Registry about page and hosted registry reference
- MCP Registry terms of service
- MCP tools specification
- MCP resources specification
- MCP prompts specification
- MCP stdio and Streamable HTTP transport specification
- MCP HTTP authorization specification
- MCP schema reference
- `modelcontextprotocol/servers`

New actions added: 21.

Existing actions improved:

- Updated `catalog/mcp-patterns.json`.
- Updated MCP, top-20, top-50, quick-demo, quarantine, source, and executive
  reports.

Quarantine items added: 5.

Top findings:

- MCP Registry metadata is a high-yield discovery surface, but registry
  presence must not imply trust.
- Tool visibility policy, schema validation, transport checks, authorization
  checks, and invocation receipts should be first-class CapabilityActions.
- Read-only adapter cards are useful as a safe bridge before exposing filesystem,
  GitHub, database, browser, search, or issue-tracker tools.

Top Teleon candidates:

- `mcp.tool_visibility_policy_check`
- `mcp.tool_schema_contract_validate`
- `mcp.invocation_receipt_writer`
- `mcp.tool_conformance_smoke_test`
- `mcp.transport_security_check`
- `mcp.resource_read_receipt`

Top quick demos:

- `mcp.server_manifest_schema_validate`
- `mcp.tool_schema_contract_validate`
- `mcp.tool_list_snapshot`
- `mcp.tool_visibility_policy_check`
- `mcp.transport_security_check`

Honest gaps:

- No MCP server was installed or invoked.
- No registry API was called from local code.
- Entries are source-backed candidate actions, not production adapters.

Next research slice: n8n workflow templates and common business automation
patterns.

## 2026-06-09T15:33:17Z - Batch 3

Cycle status: complete for one bounded batch.

Research slice selected: n8n workflow templates and common business automation
patterns.

Sources searched:

- n8n workflow-template documentation
- n8n public workflow-template pages
- Zapier public workflow-template catalog
- Representative Zapier lead-capture and lead-enrichment templates

New actions added: 20.

Existing actions improved:

- Updated `catalog/workflow-patterns.json`.
- Updated workflow, top-20, top-50, quick-demo, source, and executive reports.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.

Quarantine items added: 0.

Top findings:

- Workflow-template libraries are strong discovery surfaces for recurring
  business actions, not implementation trust sources.
- Lead enrichment, support intake, invoice operations, payment recovery, RAG
  document intake, social publishing, spreadsheet transforms, and retry/backoff
  all map cleanly into Teleon CapabilityActions.
- Many templates imply human approval boundaries before external side effects
  such as sending email, writing CRM records, publishing posts, or changing
  payment state.

Top Teleon candidates:

- `workflow.api_retry_backoff_alert`
- `workflow.invoice_lifecycle_reminders`
- `workflow.payment_failure_recovery`
- `workflow.support_ticket_from_slack`
- `workflow.invoice_extract_approval`
- `workflow.spreadsheet_record_transform`
- `workflow.template_source_registry`
- `workflow.lead_capture_to_crm`

Top quick demos:

- `workflow.template_source_registry`
- `workflow.spreadsheet_record_transform`
- `workflow.api_retry_backoff_alert`
- `workflow.support_ticket_from_slack` with fixture messages
- `workflow.invoice_extract_approval` with fixture PDFs/emails

Honest gaps:

- No workflow template was installed, imported, invoked, or executed.
- No credentials, paid APIs, cloud resources, containers, or production systems
  were used.
- Entries are source-backed candidate actions; adapters and harnesses still
  need separate implementation.

Next research slice: schema-bound agent and tool ecosystems.

## 2026-06-09T15:46:39Z - Batch 4

Cycle status: complete for one bounded batch.

Research slice selected: schema-bound agent and tool ecosystems.

Sources searched:

- PydanticAI toolsets and output validation docs
- BAML reference, CLI test, and retry-policy docs
- Instructor structured-output README
- LangGraph overview and workflow/agent docs
- Haystack ComponentTool, PipelineTool, and Toolset docs
- Semantic Kernel plugin and component docs
- Claude Code skills and Agent SDK skills docs
- Google ADK overview and function-tool docs
- Atomic Agents tools guide

New actions added: 20.

Existing actions improved:

- Updated `catalog/llm-skill-patterns.json`.
- Updated LLM-skill, top-20, top-50, quick-demo, source, and executive reports.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.

Quarantine items added: 0.

Top findings:

- Structured output is a reusable validation boundary, not just a prompt style.
- Tool visibility, tool metadata, and approval gates should be first-class
  CapabilityActions before any agent gets a broad tool menu.
- Skills need packaging, frontmatter linting, allowed/disallowed tool checks,
  and dynamic-context receipts to be safe and context-efficient.
- Graph workflows need state contract validation, checkpoint receipts, and
  explicit human-interrupt semantics before promotion.
- Function, component, pipeline, and plugin wrappers are candidate tool
  contracts until schema, side effects, provenance, and policy are checked.

Top Teleon candidates:

- `llm.structured_output_validate`
- `agent.toolset_visibility_filter`
- `skill.allowed_tools_policy_check`
- `llm.validation_retry_receipt`
- `agent.tool_approval_gate`
- `skill.manifest_lint`
- `llm.schema_portability_check`
- `agent.function_tool_signature_extract`
- `skill.dynamic_context_injection_receipt`

Top quick demos:

- `llm.structured_output_validate` with fixture JSON and schemas
- `skill.manifest_lint` with fixture `SKILL.md` directories
- `skill.allowed_tools_policy_check` with fixture frontmatter
- `agent.function_tool_signature_extract` with fixture Python functions
- `agent.graph_state_contract_validate` with fixture graph specs

Honest gaps:

- No package was installed.
- No framework, skill, plugin, or tool was invoked.
- No provider, cloud, container, paid API, or secret was used.
- Entries are source-backed candidate actions; adapters and harnesses still
  need separate implementation.

Next research slice: document processing and RAG ingestion repos.

## 2026-06-09T16:02:35Z - Batch 5

Cycle status: complete for one bounded batch.

Research slice selected: document processing and RAG ingestion repos.

Sources searched:

- Microsoft MarkItDown repository
- Docling documentation and repository
- Unstructured partitioning documentation
- Apache Tika and Tika Server documentation
- LangChain RAG documentation
- LlamaIndex loading and ingestion pipeline documentation
- Haystack indexing pipeline documentation
- Chroma collection add-data documentation
- Qdrant collections, points, and payload documentation
- Milvus insert/upsert/delete documentation
- LanceDB search documentation
- Ragas available metrics documentation
- DeepEval faithfulness metric documentation
- OWASP GenAI LLM01 prompt-injection guidance

New actions added: 20.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/document-rag-patterns.md`.
- Updated `reports/executive-summary.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 0.

Top findings:

- Document ingestion should be decomposed into parser routing, conversion,
  layout parsing, metadata receipts, hierarchy-preserving chunking, poisoning
  scans, embedding, vector upsert, access-policy filtering, and retrieval evals.
- Stable chunk/vector IDs and source-handle coverage are stronger
  standardization targets than any specific vector database.
- Citation source-handle checking and index access-policy filtering should be
  promotion gates before multi-tenant RAG workflows are considered reliable.
- RAG eval packs need to be first-class harness artifacts, not ad hoc notebooks.
- Ingestion poisoning scans are a safe pre-index boundary for hostile or
  externally sourced documents.

Top Teleon candidates:

- `rag.vector_upsert_with_ids`
- `rag.citation_source_handle_check`
- `rag.index_access_policy_filter`
- `document.metadata_extract_receipt`
- `document.chunk_hierarchy_preserve`
- `rag.retrieval_eval_pack`
- `document.markdown_convert_receipt`
- `rag.embedding_batch_job`
- `rag.ingestion_poisoning_scan`

Top quick demos:

- `document.metadata_extract_receipt` with fixture files and content hashes
- `document.markdown_convert_receipt` with local fixture documents
- `document.chunk_hierarchy_preserve` with fixture Markdown/PDF-derived blocks
- `rag.citation_source_handle_check` with synthetic retrieved chunks
- `rag.index_access_policy_filter` with fixture payload metadata

Honest gaps:

- No package was installed.
- No parser, vector database, OCR engine, evaluator, cloud resource, container,
  paid API, secret, or untrusted code was used.
- Entries are source-backed candidate actions; adapters, fixture corpora,
  benchmarks, vector-store harnesses, and policy tests still need separate
  implementation.

Next research slice: official free/limited LLM endpoint due diligence with
quarantine.

## 2026-06-09T16:11:45Z - Batch 6

Cycle status: complete for one bounded batch.

Research slice selected: official free/limited LLM endpoint due diligence with
quarantine.

Sources searched:

- GitHub Models billing, responsible-use, and model catalog docs
- GroqCloud rate-limit, OpenAI compatibility, and data-use docs
- Gemini API rate-limit, terms, and OpenAI compatibility docs
- Mistral rate-limit tier and legal docs
- Cerebras rate-limit docs
- Cloudflare Workers AI overview and pricing docs
- OpenRouter rate-limit docs
- Hugging Face Inference Providers pricing docs
- NVIDIA Build and NIM LLM API docs
- Together AI billing docs
- Fireworks pricing and adaptive rate-limit docs
- `mnfst/awesome-free-llm-apis` and `cheahjs/free-llm-api-resources` as
  discovery-only seeds

New actions added: 15.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/llm-endpoint-due-diligence.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 4.

Top findings:

- "Free" is not a single state. It can mean included free usage, unpaid quota,
  trial credits, daily allocation, free model variants, prepaid required, or
  prototype-only access.
- Rate limits should be normalized as endpoint capability data, including RPM,
  RPD, TPM, credits, daily allocation, reset behavior, and provider-specific
  header fields.
- Official provider docs are the authority. Curated free-LLM lists are useful
  discovery seeds only.
- Route governance needs budget guards, prototype-only gates, terms/data-use
  snapshots, and auditable fallback receipts before agents can use endpoint
  arbitrage safely.
- Together AI is currently paid-required by official docs and should not be
  represented as free by default.

Top Teleon candidates:

- `llm.official_free_tier_verify`
- `llm.provider_rate_limit_profile`
- `llm.free_tier_budget_guard`
- `llm.free_endpoint_quarantine_triage`
- `llm.model_catalog_snapshot`
- `llm.provider_terms_data_use_snapshot`
- `llm.multi_provider_fallback_receipt`
- `llm.prototype_only_route_gate`

Top quick demos:

- `llm.official_free_tier_verify` with provider-doc fixtures
- `llm.provider_rate_limit_profile` with fixture rate-limit tables
- `llm.free_tier_budget_guard` with fixture route policies
- `llm.free_endpoint_quarantine_triage` with curated-list fixture claims
- `llm.openai_compatibility_lint` with fixture adapter configs

Honest gaps:

- No provider API was called.
- No API key, secret, paid API, cloud resource, container, or untrusted code was
  used.
- Entries are source-backed candidate actions; live quota/header probes,
  endpoint adapters, route benchmarks, and model eval harnesses still need
  separate implementation and approval.

Next research slice: domain-specific business worker actions for finance,
legal, healthcare admin, logistics, support, and GTM operations.

## Batch 7 - Domain business worker actions

Completed: `2026-06-09T16:19:43Z`

Research slice: domain-specific business worker actions for finance, legal,
healthcare admin, logistics, support, and GTM operations.

New actions added: 20.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/domain-business-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Finance, legal, healthcare, support, logistics, trade, and GTM workflows share
  the same runtime shapes as earlier batches: webhook intake, source refresh,
  queue reconciliation, evidence packing, durable workflow, and human review.
- The highest-risk side effects are financial mutation, PHI movement, legal
  action, sanctions decisions, customs filing, external support replies, and
  CRM merge/create decisions.
- Domain workers should become Teleon CapabilityActions with source handles,
  idempotency keys, redacted receipts, and explicit boundary approvals.

Current counts:

- CapabilityAction entries: `147`
- Quarantine items: `18`
- Source registry entries: `167`

Honest gaps:

- No provider API was called.
- No API key, secret, paid API, cloud resource, container, or untrusted code was used.
- Entries are source-backed candidate actions; live connectors and conformance
  harnesses still need separate implementation and approval.

Next research slice: DevOps, security, and compliance worker actions across
CI/CD, incident response, vulnerability management, audit evidence, and cloud
posture.

## Batch 8 - DevOps security compliance worker actions

Completed: `2026-06-09T16:28:30Z`

Research slice: DevOps, security, and compliance worker actions across CI/CD,
incident response, vulnerability management, audit evidence, and cloud posture.

New actions added: 21.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/devops-security-compliance-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- CI/CD, vulnerability, audit, cloud posture, Kubernetes policy, and incident
  workflows share earlier runtime shapes: webhook intake, queue normalization,
  source refresh, evidence packs, dry-run gates, and approval waits.
- The strongest safety boundary is between read-only evidence and side effects:
  deploy/rollback, IAM expansion, alert suppression, secret exposure, and
  admission enforcement require explicit approval.

Current counts:

- CapabilityAction entries: `168`
- Quarantine items: `23`
- Source registry entries: `202`

Honest gaps:

- No provider API was called.
- No API key, secret, paid API, cloud resource, container, or untrusted code was used.
- No scanner, admission controller, incident system, cluster, or cloud account
  was installed, executed, or queried.

Next research slice: data engineering, warehouse, ELT, reverse-ETL, data quality,
lineage, and analytics worker actions.

## Batch 9 - Data engineering analytics worker actions

Completed: `2026-06-09T16:41:51Z`

Research slice: data engineering, warehouse, ELT, reverse-ETL, data quality,
lineage, and analytics worker actions.

New actions added: 20.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/data-engineering-analytics-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Data pipelines repeat the same worker shapes: catalog snapshot, incremental
  state receipt, CDC lag monitor, schema-drift detector, artifact parser,
  checkpoint runner, lineage capture, cost guard, dry-run planner, and
  reverse-ETL gate.
- The key boundary is stateful/destructive data movement: cursor reset, full
  refresh, schema alter/drop, PII sync, destination deletion, and unbounded
  warehouse queries require policy and review.

Current counts:

- CapabilityAction entries: `188`
- Quarantine items: `28`
- Source registry entries: `235`

Honest gaps:

- No provider API was called.
- No API key, secret, paid API, cloud resource, container, or untrusted code was used.
- No connector, warehouse, orchestrator, catalog, data-quality engine, reverse-ETL
  tool, or analytics tool was installed, executed, or queried.

Next research slice: AI operations, model evaluation, prompt/version
management, human review, labeling, feedback, and agent-eval worker actions.

## Batch 10 - AI operations evaluation worker actions

Completed: `2026-06-09T16:50:26Z`

Research slice: AI operations, model evaluation, prompt/version management,
human review, labeling, feedback, and agent-eval worker actions.

New actions added: 20.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/ai-operations-evaluation-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- AI ops repeats the same worker shapes: dataset snapshot, eval schema
  validation, experiment receipt, trace capture, prompt version snapshot,
  release gate, feedback ingest, annotation route, red-team suite, and safety
  policy gate.
- The key boundary is promotion and exposure: prompt/model/agent promotion,
  LLM-as-judge authority, trace export, red-team execution, and sensitive human
  review all require policy and approval.

Current counts:

- CapabilityAction entries: `208`
- Quarantine items: `33`
- Source registry entries: `259`

Honest gaps:

- No provider API was called.
- No API key, secret, paid API, cloud resource, container, or untrusted code was used.
- No eval engine, label tool, prompt registry, trace system, model registry, or
  red-team tool was installed, executed, or queried.

Next research slice: product analytics, experimentation, feature flags,
personalization, recommendation, notifications, and growth worker actions.

## Batch 11 - Browser automation and web extraction worker actions

Completed: `2026-06-09T17:04:11Z`

Research slice: browser automation, public-page crawling, rendered extraction,
visual QA, crawl governance, screenshot/trace receipts, and continuous
rendered-page monitoring.

New actions added: 21.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/browser-automation-web-extraction-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Browser workers need artifact receipts: viewport, browser version, wait
  policy, DOM hash, screenshot hash, network summary, trace hash, and redaction
  status.
- Always-on page monitoring should split static fetch, rendered snapshot,
  visual diff, live-stream capture, crawl policy, and rate limiting into
  separate reusable capabilities.
- Browser side effects require dry-run, no-submit, fixture, mocked-network, and
  human-approval gates before real submits, downloads, account changes, emails,
  or payments.

Current counts:

- CapabilityAction entries: `229`
- Quarantine items: `38`
- Source registry entries: `280`

Honest gaps:

- No browser, crawler, accessibility engine, Lighthouse runner, WebDriver, or
  DevTools process was installed or executed.
- No public website was crawled by a local script.
- No cookies, credentials, sessions, paid APIs, cloud resources, containers, or
  untrusted code were used.

Next research slice: product analytics, experimentation, feature flags,
personalization, recommendation, notifications, and growth worker actions.

## Batch 12 - Product analytics and growth worker actions

Completed: `2026-06-09T17:25:00Z`

Research slice: product analytics, experimentation, feature flags,
notifications, personalization, recommendation, and growth worker actions.

New actions added: 21.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Added `catalog/product-growth-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/product-analytics-growth-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Feature-flag and remote-config work should split evaluation, snapshot,
  rollout-policy, stale-review, and approval into separate reusable actions.
- Experiments need assignment, exposure, guardrail metric, SRM, and decision
  pack receipts before any agent recommends stop, ship, ramp, or rollback.
- Notification and audience-sync workers need consent, preference, suppression,
  frequency-cap, and destination allowlist gates before any real send or export.
- Recommendation workers need approved dataset versions, candidate manifests,
  filter policies, feedback ingestion, and attribution receipts.

Current counts:

- CapabilityAction entries: `250`
- Quarantine items: `43`
- Source registry entries: `293`

Honest gaps:

- No analytics, flag, notification, recommendation, cloud, K8s, or paid
  provider APIs were called.
- No production cohorts, notifications, experiments, flags, or recommendations
  were modified.

Next research slice: billing, payments, subscriptions, entitlements, metering,
usage-based pricing, and revenue operations worker actions.

## Batch 13 - Billing, metering, entitlements, and revenue operations worker actions

Completed: `2026-06-09T19:31:10Z`

Research slice: billing, payments, subscriptions, entitlements, metering,
usage-based pricing, tax readiness, revenue recognition, and revenue operations
worker actions.

New actions added: 22.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/billing-revenue-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/billing-revenue-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Billing event ingestion must verify authenticity, dedupe, persist, and handle
  out-of-order delivery before downstream access or money mutations.
- Usage metering needs idempotency, timestamp windows, cardinality limits,
  preaggregation, rate-limit handling, and meter-error routes.
- Entitlements should be reconciled from verified billing state before feature
  access is granted or revoked.
- Revenue, tax, payouts, disputes, credits, and billing migrations require
  evidence packets and human approval boundaries.

Current counts:

- CapabilityAction entries: `272`
- Quarantine items: `48`
- Source registry entries: `309`

Honest gaps:

- No billing provider, payment processor, tax, revenue-recognition, cloud,
  K8s, accounting, or paid APIs were called.
- No customer, subscription, invoice, payment, entitlement, tax, payout, or
  accounting records were modified.

Next research slice: identity, auth, permissions, RBAC, SCIM, audit trails,
tenant isolation, secrets, and access-governance worker actions.

## Batch 14 - Identity, access, RBAC, SCIM, audit, and secrets worker actions

Completed: `2026-06-09T19:40:35Z`

Research slice: identity, auth, permissions, RBAC, SCIM, audit trails, tenant
isolation, secrets, and access-governance worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/identity-access-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/identity-access-governance-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- OAuth/OIDC callbacks, JWT validation, and JWKS freshness should be separate
  deterministic capabilities with denial receipts, not prompt-only reasoning.
- SCIM user and group lifecycle changes must preserve source authority,
  resource versions, access-impact diffs, and review routes for destructive
  updates.
- Permission decisions, tenant-boundary checks, RBAC snapshots, and K8s RBAC
  dry-runs are reusable gates that map directly to Teleon CapabilityTasks.
- Secrets work should be metadata-first and proposal-first; agents should not
  export raw secrets or rotate/revoke credentials without owner approval,
  dependency evidence, and backout plans.

Current counts:

- CapabilityAction entries: `296`
- Quarantine items: `53`
- Source registry entries: `332`

Honest gaps:

- No identity provider, cloud IAM, K8s cluster, Vault server, GitHub API,
  SCIM endpoint, OAuth endpoint, audit-log API, or paid API was called.
- No accounts, groups, roles, tokens, sessions, secrets, policies, clusters, or
  access grants were created, modified, revoked, exported, or deleted.

Next research slice: privacy, data governance, retention, DLP, consent
enforcement, and cross-border data worker actions.

## Batch 15 - Privacy, data governance, retention, DLP, consent, and cross-border worker actions

Completed: `2026-06-09T19:48:27Z`

Research slice: privacy, data governance, retention, DLP, consent enforcement,
and cross-border data worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/privacy-governance-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/privacy-data-governance-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Consent, GPC, opt-out, and tag firing need durable preference receipts and
  purpose-specific enforcement gates.
- DSAR access, deletion, correction, and breach workflows should start with
  case, verification, source inventory, deadline, and custody receipts.
- Retention and deletion automation must account for legal holds, WORM/object
  locks, retention labels, lifecycle rules, dry-runs, and approval gates.
- DLP classification and PII redaction should preserve detector versions,
  transform policies, hashes, counts, and review routes without logging raw
  sensitive values.
- Dataset access, training-data use, and cross-border transfer should be
  purpose-bound and lineage-aware.

Current counts:

- CapabilityAction entries: `321`
- Quarantine items: `58`
- Source registry entries: `354`

Honest gaps:

- No cloud provider, identity provider, warehouse, browser, DLP engine,
  consent platform, privacy platform, K8s cluster, paid API, or legal system
  was called.
- No user data, personal data, cookie preference, consent state, DSAR case,
  dataset, retention policy, legal hold, object, file, model-training dataset,
  or privacy notice was created, modified, transferred, exported, deleted, or
  redacted.
- Legal and regulatory sources were used as public context for candidate
  capability design, not as legal advice or proof of compliance.

Next research slice: observability, SRE automation, cost controls, capacity
planning, reliability scoring, and runtime optimization worker actions.

## Batch 16 - Observability, SRE, cost, capacity, and runtime optimization worker actions

Completed: `2026-06-09T19:58:14Z`

Research slice: observability, SRE automation, cost controls, capacity
planning, reliability scoring, and runtime optimization worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/observability-sre-cost-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/observability-sre-cost-runtime-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- SLO, alert, incident, and telemetry evidence should gate runtime routing,
  canary promotion, scaling, and production remediation.
- K8s/HPA/KEDA/resource changes need proposal packets with SLO, owner, cost,
  rollback, and metric freshness evidence.
- Budget, forecast, namespace cost allocation, CI runner usage, and
  unused-resource recommendations should act as guardrails for agent-initiated
  work.
- Incident and postmortem automation should compile source-handled evidence
  before summarizing root cause or assigning remediation.
- Canary and runtime promotion should deny or hold when telemetry is stale,
  SLO burn is high, rollback is unready, cost regresses, or permissions expand.

Current counts:

- CapabilityAction entries: `346`
- Quarantine items: `63`
- Source registry entries: `372`

Honest gaps:

- No cloud provider, observability backend, alerting system, billing account,
  Kubernetes cluster, queue, CI runner, dashboard, incident system, paid API,
  browser, container, or runtime was called.
- No alert was paged or suppressed, no budget was modified, no K8s resource was
  scaled, no workload was deployed, no logs/traces/metrics were changed, and no
  production system was touched.

Next research slice: platform reliability harnesses, rollback automation,
chaos/resilience checks, disaster recovery, backup validation, and release
governance worker actions.

## Batch 17 - Reliability, rollback, chaos, backup, DR, and release governance worker actions

Completed: `2026-06-09T20:05:58Z`

Research slice: platform reliability harnesses, rollback automation,
chaos/resilience checks, disaster recovery, backup validation, and release
governance worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/reliability-release-dr-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/reliability-release-dr-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Release and rollback actions should be proposal-first when they can affect
  live traffic, data, configs, feature flags, or GitOps state.
- Reliability assertions need current probe, PDB, topology, backup, restore,
  RPO/RTO, and failover evidence.
- Chaos experiments need blast radius, steady-state hypotheses, stop
  conditions, and owner approval.
- Backup readiness requires restore-test evidence, not policy existence alone.

Current counts:

- CapabilityAction entries: `371`
- Quarantine items: `68`
- Source registry entries: `395`

Honest gaps:

- No cloud provider, backup system, GitHub environment, GitOps controller,
  Kubernetes cluster, chaos engine, database, Helm release, feature flag, DNS
  provider, region failover, container, paid API, browser, or runtime was
  called.

Next research slice: data protection, secrets rotation, certificate lifecycle,
key management, policy enforcement, and security operations worker actions.

## Batch 18 - Data protection, secrets, certificates, KMS, policy, and SecOps worker actions

Completed: `2026-06-09T20:14:19Z`

Research slice: data protection, secrets rotation, certificate lifecycle, key
management, policy enforcement, and security operations worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/data-protection-security-ops-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/data-protection-security-ops-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Secrets and keys must be represented with handles, hashes, versions, lease
  states, and receipts rather than plaintext values.
- KMS and certificate lifecycle changes need dependency, policy, owner,
  rollback, issuer, and approval evidence.
- Admission policy bundles require tests, match-scope review, exception
  governance, and failure-mode checks.
- Runtime security response should start with evidence packets and containment
  dry-runs before destructive actions.

Current counts:

- CapabilityAction entries: `396`
- Quarantine items: `73`
- Source registry entries: `418`

Honest gaps:

- No cloud provider, secret manager, key vault, KMS, certificate authority,
  GitHub alert, Kubernetes cluster, admission controller, runtime detector,
  incident system, paid API, browser, container, or runtime was called.

Next research slice: networking, service mesh, API gateways, traffic policy,
DNS, ingress, egress, firewall, and connectivity worker actions.

## Batch 19 - Networking, service mesh, gateways, DNS, firewall, and connectivity worker actions

Completed: `2026-06-09T20:21:01Z`

Research slice: networking, service mesh, API gateways, traffic policy, DNS,
ingress, egress, firewall, and connectivity worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/networking-connectivity-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/networking-connectivity-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Public route exposure needs layered evidence across DNS, TLS, ingress,
  gateway, WAF, backend health, route ownership, and rollback.
- DNS and ExternalDNS automation should be dry-run and owner-scoped before any
  provider mutation.
- Firewall, security group, NACL, NetworkPolicy, and Cilium policy changes need
  baseline diffs, least-privilege checks, selector analysis, and owner review.
- Mesh traffic and egress changes need route analysis, mTLS/TLS evidence, SLO
  context, allowlists, and rollback plans.

Current counts:

- CapabilityAction entries: `421`
- Quarantine items: `78`
- Source registry entries: `440`

Honest gaps:

- No cloud provider, DNS provider, Kubernetes cluster, Gateway API controller,
  ingress controller, service mesh, API gateway, firewall, WAF, load balancer,
  proxy, paid API, browser, container, or runtime was called.

Next research slice: storage, object lifecycle, database maintenance, cache
operations, search indexes, replication, and stateful platform worker actions.

## Batch 20 - Storage, database, cache, search, and stateful platform worker actions

Completed: `2026-06-09T20:42:09Z`

Research slice: storage, object lifecycle, database maintenance, cache
operations, search indexes, replication, and stateful platform worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/storage-stateful-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/storage-stateful-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Lifecycle, TTL, and bulk object operations need owner, manifest, dry-run,
  retention, versioning, legal hold, and restore evidence.
- Stateful Kubernetes changes need PV/PVC binding, reclaim policy,
  VolumeSnapshot readiness, StatefulSet ordinal identity, and rollout evidence.
- Database maintenance should be gated by lock, disk, backup, restore,
  wraparound, index, and workload receipts.
- Cache and search lifecycle changes need durability, eviction, snapshot,
  version compatibility, rollover, delete phase, and restore-target receipts.

Current counts:

- CapabilityAction entries: `446`
- Quarantine items: `83`
- Source registry entries: `462`

Honest gaps:

- No cloud provider, object store, Kubernetes cluster, database, cache, search
  cluster, paid API, browser, container, or runtime was called.

Next research slice: message queues, streams, event buses, pub/sub, CDC,
webhooks, and event-driven worker actions.

## Batch 21 - Queues, streams, event buses, CDC, webhooks, and event-driven worker actions

Completed: `2026-06-09T20:58:44Z`

Research slice: message queues, streams, event buses, pub/sub, CDC, webhooks,
and event-driven worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/event-driven-worker-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/event-driven-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Queue and stream workers need ack, retry, DLQ, replay, ordering, lag, and
  idempotency receipts before runtime or routing changes.
- Event bus rules need precise filters, target permissions, and loop guards.
- Webhooks need signature validation, replay windows, delivery deduplication,
  fast acknowledgements, and DLQ handoff.
- CDC connectors and outbox routers need offset, snapshot, WAL lag, schema,
  route, CloudEvents, and consumer impact evidence.
- Event-driven autoscaling needs backlog history, fallback, poison-message
  risk, cold-start behavior, batch size, and downstream capacity receipts.

Current counts:

- CapabilityAction entries: `471`
- Quarantine items: `88`
- Source registry entries: `497`

Honest gaps:

- No cloud provider, queue, stream, broker, event bus, webhook endpoint, CDC
  connector, Kubernetes cluster, Lambda function, paid API, browser, container,
  or runtime was called.

Next research slice: workflow engines, durable orchestration, sagas, human
approvals, scheduled jobs, and long-running process worker actions.

## Batch 22 - Durable workflows, schedules, sagas, approvals, and long-running workers

Completed: `2026-06-09T21:32:18Z`

Research slice: workflow engines, durable orchestration, sagas, human approvals, scheduled jobs, and long-running process worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/durable-workflow-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/durable-workflow-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Durable workflow replay and history semantics are the main safety boundary
  for long-running agent work.
- Human approval and callback waits need timeout, identity, correlation,
  escalation, and token-custody receipts.
- Scheduled jobs and backfills need overlap, missed-run, timezone, lock,
  idempotency, and downstream-capacity evidence.
- Long-running workers need bounded ack, retry, timeout, flow control,
  checkpoint, queue, and failure-log semantics.

Current counts:

- CapabilityAction entries: `496`
- Quarantine items: `93`
- Source registry entries: `531`

Honest gaps:

- No cloud provider, scheduler, workflow engine, Kubernetes cluster, queue,
  worker, browser, container, paid API, secret, or runtime was called.

Next research slice: AI agent orchestration, tool-use routing, multi-agent handoffs, memory/state workers, eval loops, and agent runtime control-plane actions.

## Batch 23 - Agent orchestration, tool routing, memory, eval loops, and runtime control

Completed: `2026-06-09T22:06:11Z`

Research slice: AI agent orchestration, tool-use routing, multi-agent handoffs, memory/state workers, eval loops, and agent runtime control-plane actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/agent-runtime-control-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/agent-runtime-control-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Agent runs need trace, handoff, tool-call, memory, guardrail, and eval
  receipts before promotion.
- MCP tools and resources need schema, root-scope, authorization, confirmation,
  timeout, output validation, and audit controls.
- Agent memory/checkpoints need tenant scope, redaction, retention, resume
  cursor, and freshness policy.
- Multi-agent loops need explicit stop conditions, turn budgets, handoff
  contracts, and human input receipts.
- Model gateways need per-agent keys, model access, budgets, guardrails, spend
  tracking, and route receipts.

Current counts:

- CapabilityAction entries: `521`
- Quarantine items: `98`
- Source registry entries: `572`

Honest gaps:

- No model provider, agent framework, MCP server, gateway, evaluator, browser,
  container, cloud resource, paid API, secret, or runtime was called.

Next research slice: browser automation agents, computer-use workers, UI testing, visual QA, scraping governance, and web interaction runtime actions.

## Batch 24 - Browser automation, computer use, crawler governance, and visual QA

Completed: `2026-06-09T22:42:31Z`

Research slice: browser automation agents, computer-use workers, UI testing, visual QA, scraping governance, and web interaction runtime actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/browser-computer-use-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/browser-computer-use-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Browser actions need actionability, selector, target, screenshot, trace,
  and network receipts before promotion.
- Computer-use loops need screenshot/action ordering, domain/action allowlists,
  isolated runtimes, prompt-injection gates, and human approval classes.
- Authenticated browser state, recordings, and CDP endpoints are sensitive
  runtime boundaries.
- Crawler workers need queue persistence, deduplication, retry/DLQ, politeness,
  and source-item schema receipts.

Current counts:

- CapabilityAction entries: `546`
- Quarantine items: `103`
- Source registry entries: `592`

Honest gaps:

- No browser, crawler, website, account, profile, model provider, cloud
  browser, container, cloud resource, paid API, or computer-use runtime was
  called.

Next research slice: document intelligence, multimodal extraction, OCR, PDF/table/image workers, and evidence-backed document processing actions.

## Batch 25 - Document intelligence, OCR, PDF/table/image workers, and evidence-backed processing

Completed: `2026-06-09T23:17:44Z`

Research slice: document intelligence, multimodal extraction, OCR, PDF/table/image workers, and evidence-backed document processing actions.

New actions added: 24.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/document-intelligence-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/document-intelligence-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Document processing should emit source hash, page/region provenance,
  confidence, converter/model version, and quality routing receipts.
- Table extraction needs parsing reports, cell provenance, schema checks, and
  human review for low confidence or conflicting totals.
- OCR needs language/script, preprocessing, page segmentation, confidence, and
  text-layer status receipts.
- Managed document-AI services should be optional adapters behind privacy,
  billing, retention, residency, model-version, and approval gates.

Current counts:

- CapabilityAction entries: `570`
- Quarantine items: `108`
- Source registry entries: `610`

Honest gaps:

- No package, document processor, OCR engine, model provider, cloud document
  API, container, paid API, secret, or production document was called.

Next research slice: knowledge graph, entity resolution, reconciliation, source authority, and context-quality worker actions.

## Batch 26 - Knowledge graph, entity resolution, reconciliation, source authority, and context quality

Completed: `2026-06-09T23:52:38Z`

Research slice: knowledge graph, entity resolution, reconciliation, source authority, and context-quality worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/knowledge-graph-reconciliation-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/knowledge-graph-reconciliation-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Graph claims need named scopes, source handles, provenance, validation, and
  query receipts before they should influence downstream agent decisions.
- Entity resolution should be decomposed into candidate blocking, probability
  scoring, comparison features, active-learning labels, merge/split review,
  rollback, and human approval.
- Metadata catalogs and lineage standards are natural Teleon source systems for
  assets, jobs, runs, relationships, owners, quality state, and impact analysis.
- Context freshness needs supersession receipts that preserve stale warnings,
  conflicting sources, and provenance instead of overwriting old context.

Current counts:

- CapabilityAction entries: `596`
- Quarantine items: `113`
- Source registry entries: `631`

Honest gaps:

- No package, graph database, entity-resolution library, metadata catalog,
  data-quality engine, browser, container, paid API, secret, or production
  dataset was called.

Next research slice: search, crawling, retrieval, indexing, and source-monitoring worker actions.

## Batch 27 - Search, crawling, retrieval, indexing, and source monitoring

Completed: `2026-06-10T00:19:42Z`

Research slice: search, crawling, retrieval, indexing, and source-monitoring worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/search-crawl-retrieval-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/search-crawl-retrieval-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Source monitoring should emit freshness, validator, diff, and supersession
  receipts before refreshing context or indexes.
- Crawlers need robots, sitemap, user-agent, domain-budget, retry, and DLQ
  receipts before expanding a frontier.
- Search and vector indexes need schema, analyzer, ranking, embedding,
  dimension, payload-filter, and retrieval-eval receipts before promotion.
- Archive captures are historical evidence and need crawl ID, timestamp,
  digest, WARC path, and archived/current markers.

Current counts:

- CapabilityAction entries: `621`
- Quarantine items: `118`
- Source registry entries: `655`

Honest gaps:

- No package, crawler, browser, search engine, vector store, model provider,
  archive service, container, paid API, secret, or production source was called.

Next research slice: observability, evals, benchmark, incident, telemetry, and runtime-health worker actions.

## Batch 28 - Observability, evals, benchmark, incident, telemetry, and runtime health

Completed: `2026-06-10T00:43:18Z`

Research slice: observability, evals, benchmark, incident, telemetry, and runtime-health worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/observability-eval-runtime-health-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/observability-eval-runtime-health-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Telemetry needs pipeline-health receipts before it can become promotion evidence.
- Runtime readiness should combine probes, events, dependencies, SLOs, and rollback routes.
- Benchmark and eval gates require comparable baselines, environments, datasets, thresholds, and failures.
- Incident communication and escalation need owner, approval, impact, and publication receipts.

Current counts:

- CapabilityAction entries: `646`
- Quarantine items: `123`
- Source registry entries: `676`

Honest gaps:

- No observability backend, Kubernetes cluster, benchmark tool, eval system,
  incident system, status page, CI runner, cloud resource, paid API, secret,
  browser, container, or production system was called.

Next research slice: identity, access, secrets, policy, compliance, and security-review worker actions.

## Batch 29 - Identity, access, secrets, policy, compliance, and security review

Completed: `2026-06-10T01:06:24Z`

Research slice: identity, access, secrets, policy, compliance, and security-review worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/identity-policy-compliance-security-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/identity-policy-compliance-security-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Identity and secret workflows should expose decisions, not raw sensitive material.
- Authorization policies need schemas, tests, determining-policy receipts, and review gates.
- Least-privilege recommendations should remain proposal-first with owner approval.
- Compliance and supply-chain evidence must be digest/source/control scoped.

Current counts:

- CapabilityAction entries: `671`
- Quarantine items: `128`
- Source registry entries: `703`

Honest gaps:

- No identity provider, policy engine, cloud IAM, secret manager, Vault server,
  SOPS file, External Secrets controller, compliance tool, supply-chain service,
  cloud resource, paid API, secret, browser, container, or production system
  was called.

Next research slice: finance, billing, payments, invoicing, tax, procurement, and accounting worker actions.

## Batch 30 - Finance, billing, payments, invoicing, tax, procurement, and accounting

Completed: `2026-06-10T01:31:52Z`

Research slice: finance, billing, payments, invoicing, tax, procurement, and accounting worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/finance-procurement-accounting-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/finance-procurement-accounting-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Finance automation should be proposal-first when money, tax, bank, vendor, or GL state can change.
- Procurement and AP are naturally decomposable into requisition, PO, receipt, invoice, approval, payment, and reconciliation capabilities.
- Tax and e-invoicing tasks need official source, jurisdiction, threshold/form, and validation receipts.
- Finance summaries need assumptions, freshness, materiality, definition versions, and source lineage.

Current counts:

- CapabilityAction entries: `696`
- Quarantine items: `133`
- Source registry entries: `721`

Honest gaps:

- No finance system, bank connection, payment API, procurement platform, tax
  service, accounting ledger, cloud resource, paid API, secret, browser,
  container, or production financial data was called.

Next research slice: sales, marketing, CRM, growth, customer-success, and revenue-operations worker actions.

## Batch 31 - Sales, marketing, CRM, customer success, and revops

Completed: `2026-06-10T02:24:11Z`

Research slice: sales, marketing, CRM, growth, customer-success, and revenue-operations worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/sales-marketing-crm-success-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/sales-marketing-crm-success-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- CRM mutations need preflight, diff, owner, idempotency, and approval receipts.
- Marketing activation needs consent, suppression, frequency, destination, and policy gates.
- Customer success summaries need source lineage, freshness, metric definitions, and human review.
- Revenue operations maps cleanly into routing, attribution, territory, forecast, and SLA capabilities.

Current counts:

- CapabilityAction entries: `721`
- Quarantine items: `138`
- Source registry entries: `739`

Honest gaps:

- No CRM, marketing system, ad platform, support system, customer data, cloud
  resource, paid API, secret, browser, container, or production account was
  called.

Next research slice: HR, recruiting, payroll, workforce, learning, and people-ops worker actions.

## Batch 32 - HR, recruiting, payroll, workforce, learning, and people-ops

Completed: `2026-06-10T03:08:44Z`

Research slice: HR, recruiting, payroll, workforce, learning, and people-ops worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/hr-recruiting-payroll-peopleops-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/hr-recruiting-payroll-peopleops-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `use-cases/hr-payroll.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- People-impacting actions should be source-backed, minimized, retention-aware, and review-first.
- Recruiting and ATS workflows decompose cleanly into requisition, posting, candidate, interview, scorecard, offer, and disposition capabilities.
- HRIS events should drive SCIM provisioning and offboarding receipts, not direct unreviewed access changes.
- Payroll, leave, tax, wage/hour, demographic, resume, and performance data require stricter privacy and compliance boundaries.

Current counts:

- CapabilityAction entries: `746`
- Quarantine items: `143`
- Source registry entries: `757`

Honest gaps:

- No ATS, HRIS, payroll, identity provider, LMS, calendar, government service,
  cloud resource, paid API, secret, browser, container, or production people
  data was called.

Next research slice: legal, contracts, procurement-adjacent operations, corporate governance, and board-ops worker actions.

## Batch 33 - Legal, contracts, procurement-adjacent, corporate governance, and board-ops

Completed: `2026-06-10T03:43:17Z`

Research slice: legal, contracts, procurement-adjacent operations, corporate governance, and board-ops worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/legal-contracts-governance-boardops-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/legal-contracts-governance-boardops-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `use-cases/legal-compliance.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Legal and governance automation should emit evidence packets, review queues, and custody receipts rather than final legal advice.
- E-signature actions need signer authority, template version, field map, message, test-mode, and approval checks.
- Board and corporate-governance workflows need meeting, document, resolution, registry, role, and filing source handles.
- Procurement-adjacent legal work connects contracts to POs, public contract records, suppliers, and license obligations.

Current counts:

- CapabilityAction entries: `771`
- Quarantine items: `148`
- Source registry entries: `769`

Honest gaps:

- No e-signature provider, legal matter system, document store, legal hold
  system, company registry, SEC endpoint, procurement system, cloud resource,
  paid API, secret, browser, container, or production legal/board data was
  called.

Next research slice: insurance, risk, claims, underwriting, real estate, facilities, and asset-management worker actions.

## Batch 34 - Insurance, risk, claims, real estate, facilities, and asset management

Completed: `2026-06-10T04:18:00Z`

Research slice: insurance, risk, claims, underwriting, real estate, facilities, and asset-management worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/insurance-risk-realestate-facilities-asset-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/insurance-risk-realestate-facilities-asset-worker-actions.md`.
- Added `use-cases/risk-insurance-real-estate-facilities.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Insurance actions should become evidence packets and approval gates, not autonomous coverage, reserve, payout, denial, or underwriting decisions.
- Hazard/risk workflows need source freshness, geocode precision, time windows, and event status receipts.
- Real estate and mortgage workers must preserve data-license and standards-version evidence.
- Facilities and asset workflows need work orders, safety constraints, maintenance proof, environmental/safety source handles, and custody receipts.

Current counts:

- CapabilityAction entries: `796`
- Quarantine items: `153`
- Source registry entries: `783`

Honest gaps:

- No insurer system, claims system, MLS, mortgage system, ENERGY STAR account,
  EPA/OSHA production workflow, Snipe-IT instance, cloud resource, paid API,
  secret, browser, container, or production property, claim, worker, facility,
  or asset data was called.

Next research slice: manufacturing, supply chain, warehouse, field service, fleet, and IoT worker actions.

## Batch 35 - Manufacturing, supply chain, warehouse, field service, fleet, and IoT

Completed: `2026-06-10T04:58:00Z`

Research slice: manufacturing, supply chain, warehouse, field service, fleet, and IoT worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/manufacturing-supplychain-fleet-iot-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/manufacturing-supplychain-fleet-iot-worker-actions.md`.
- Added `use-cases/manufacturing-supply-chain-fleet-iot.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Physical operations need read-only evidence packets and approval gates before control-plane, production, warehouse, fleet, or field-service actions.
- EPCIS/CBV creates strong reusable contracts for traceability, recall, disposition, warehouse, and returnable-asset workflows.
- Industrial telemetry workers need device identity, stream freshness, quality flags, sequence/session evidence, and safety/change-control boundaries.
- Fleet and field-service workflows need route geometry, stale markers, skill/parts readiness, and work-order receipts before customer promises.

Current counts:

- CapabilityAction entries: `821`
- Quarantine items: `158`
- Source registry entries: `794`

Honest gaps:

- No MQTT broker, OPC UA server, MTConnect agent, warehouse system, ERP, fleet
  provider, field-service system, IoT platform, cloud resource, paid API,
  secret, browser, container, machine, PLC, vehicle, robot, or production
  operation was called.

Next research slice: retail, ecommerce, marketplace, merchandising, returns, and omnichannel operations worker actions.

## Batch 36 - Retail, ecommerce, marketplace, merchandising, returns, and omnichannel

Completed: `2026-06-10T05:34:00Z`

Research slice: retail, ecommerce, marketplace, merchandising, returns, and omnichannel operations worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/retail-ecommerce-marketplace-omnichannel-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/retail-ecommerce-marketplace-omnichannel-worker-actions.md`.
- Added `use-cases/retail-ecommerce-marketplace-omnichannel.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Commerce mutations need approval gates because they can change public offers, charge customers, alter financial records, or trigger fulfillment promises.
- Product and marketplace workers need SKU/GTIN/identifier, structured-data, feed, policy, and channel-scope receipts.
- Omnichannel inventory and order workers need location, channel, reservation, refund, tax, and customer-data minimization evidence.
- Webhook/event workers need idempotency and replay receipts before downstream side effects.

Current counts:

- CapabilityAction entries: `846`
- Quarantine items: `163`
- Source registry entries: `812`

Honest gaps:

- No Shopify, BigCommerce, Amazon SP-API, eBay, Square, Stripe, Google
  Merchant, marketplace, POS, payment, refund, listing, inventory, cloud
  resource, paid API, secret, browser, container, order, customer, or product
  account was called.

Next research slice: travel, hospitality, reservations, ticketing, events, and guest operations worker actions.

## Batch 37 - Travel, hospitality, reservations, ticketing, events, and guest operations

Completed: `2026-06-10T06:08:00Z`

Research slice: travel, hospitality, reservations, ticketing, events, and guest operations worker actions.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/travel-hospitality-ticketing-guestops-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/travel-hospitality-ticketing-guestops-worker-actions.md`.
- Added `use-cases/travel-hospitality-ticketing-guestops.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Travel bookings, ticket holds, ticket commits, payment captures, refunds, room inventory changes, and calendar updates need approval gates.
- Flight and hotel availability are freshness-sensitive and must carry source timestamp, rules, time zone, and expiration/hold markers.
- Guest/traveler/attendee context requires data minimization, consent/scope, retention, and accessibility/privacy markers.
- Ticketing workflows need scarce-inventory cleanup, polling, hold expiry, fees, delivery, transfer, and refund policy receipts.

Current counts:

- CapabilityAction entries: `871`
- Quarantine items: `168`
- Source registry entries: `829`

Honest gaps:

- No IATA, Amadeus, Mews, Oracle Hospitality, Google Hotel, Ticketmaster,
  Google Calendar, Stripe, hotel PMS, booking engine, airline, restaurant,
  venue, ticketing, payment, refund, cloud resource, paid API, secret, browser,
  container, traveler, guest, attendee, or reservation account was called.

Next research slice: education, campus operations, student services, grants, research administration, and academic workflows.

## Batch 38 - Education, campus operations, grants, research administration, and academic workflows

Completed: `2026-06-10T06:52:00Z`

Research slice: education, campus operations, student services, grants, research administration, and academic workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/education-campus-grants-research-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/education-campus-grants-research-worker-actions.md`.
- Added `use-cases/education-campus-grants-research.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Roster, gradebook, LTI, account, guardian, and student-record operations need
  explicit approval and FERPA-aware evidence gates.
- Learning analytics and early-warning signals should be minimized, explainable,
  and reviewed before student-facing or advisor-facing action.
- Grants.gov submissions and institutional certificates/signatures must be
  treated as high-risk external commitments.
- ORCID, DOI, ROR, award, and institution/public-data joins need identifier
  confidence and provenance receipts.

Current counts:

- CapabilityAction entries: `896`
- Quarantine items: `173`
- Source registry entries: `848`

Honest gaps:

- No Google Workspace, Microsoft Graph, Canvas, Moodle, Ed-Fi, Grants.gov, NIH,
  ORCID, Crossref, DataCite, ROR, OpenAlex, College Scorecard, IPEDS, cloud
  resource, paid API, secret, browser, container, student, guardian, researcher,
  grant, LMS, SIS, or campus account was called.

Next research slice: media, publishing, creator ops, content provenance, rights, moderation, and editorial workflows.

## Batch 39 - Media, publishing, creator ops, content provenance, rights, moderation, and editorial workflows

Completed: `2026-06-10T07:42:00Z`

Research slice: media, publishing, creator ops, content provenance, rights, moderation, and editorial workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/media-publishing-creator-provenance-rights-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/media-publishing-creator-provenance-rights-worker-actions.md`.
- Added `use-cases/media-publishing-creator-provenance-rights.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- CMS publishing, content status, slug/canonical, embargo, and scheduled
  release operations need explicit approval, preview, revision, and rollback
  receipts.
- Media rights and provenance should preserve hashes, source URLs, IPTC, C2PA,
  schema.org, Creative Commons, license, credit, and derivative relationships.
- Video metadata, captions, thumbnails, and creator calendars need reviewable
  platform-specific packets before publication or rescheduling.
- Moderation and SafeSearch outputs should feed queues and decision packets,
  not direct autonomous account, report, comment, or publishing actions.

Current counts:

- CapabilityAction entries: `921`
- Quarantine items: `178`
- Source registry entries: `871`

Honest gaps:

- No WordPress, Ghost, Contentful, Sanity, YouTube, Vimeo, Google Cloud Vision,
  Mastodon, ActivityPub server, CMS, video account, moderation account, cloud
  resource, paid API, secret, browser, container, media asset, copyright claim,
  or publishing account was called.

Next research slice: energy, utilities, climate, grid operations, sustainability, and environmental compliance workflows.

## Batch 40 - Energy, utilities, climate, grid operations, sustainability, and environmental compliance workflows

Completed: `2026-06-09T23:09:00Z`

Research slice: energy, utilities, climate, grid operations, sustainability, and environmental compliance workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/energy-utilities-climate-environment-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/energy-utilities-climate-environment-worker-actions.md`.
- Added `use-cases/energy-utilities-climate-environment.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Utility usage data must be scoped by customer authorization, meter, service
  type, time window, units, revocation, and audit receipts.
- Demand response, reliability, and critical infrastructure actions need
  operator approval and cannot be driven directly by public data snapshots or
  model reasoning.
- GHG, Scope 2, REC, and green-power claims need factor-year, method,
  instrument, ownership, vintage, retirement, and double-counting evidence.
- Environmental compliance workflows need facility IDs, program scope,
  pollutants/parameters, thresholds, quality markers, timestamps, and review.

Current counts:

- CapabilityAction entries: `946`
- Quarantine items: `183`
- Source registry entries: `891`

Honest gaps:

- No EIA, NOAA, NASA, NREL, EPA, ENERGY STAR, Green Button, OpenADR, NERC,
  Elexon, USGS, GHG Protocol, utility account, customer meter, grid,
  demand-response resource, facility, permit, cloud resource, paid API, secret,
  browser, container, or compliance system was called.

Next research slice: agriculture, food systems, land use, forestry, water management, and natural-resource operations workflows.

## Batch 41 - Agriculture, food systems, land use, forestry, water management, and natural-resource operations workflows

Completed: `2026-06-09T23:16:00Z`

Research slice: agriculture, food systems, land use, forestry, water management, and natural-resource operations workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/agriculture-food-land-forestry-water-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/agriculture-food-land-forestry-water-worker-actions.md`.
- Added `use-cases/agriculture-food-land-forestry-water.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Crop, soil, irrigation, fire, land-cover, and water-management recommendations
  need geography, time, units, confidence, rights/scope, and human review.
- Food recall workflows need lot trace, supplier, distribution, classification,
  inventory match, and reviewer evidence before operational action.
- Remote-sensing and biodiversity data should feed evidence packets, not
  direct field or conservation decisions.
- Water quality and watershed workflows need station coverage, provider,
  parameter, unit, HUC/geometry, data profile, and quality receipts.

Current counts:

- CapabilityAction entries: `971`
- Quarantine items: `188`
- Source registry entries: `910`

Honest gaps:

- No USDA, FDA, USFS, USGS, NASA, LANDFIRE, GBIF, WQP, EPA WATERS, FAOSTAT,
  farm, field, supplier, food safety, forest, water-rights, protected-land,
  cloud resource, paid API, secret, browser, container, or operational
  natural-resource system was called.

Next research slice: telecommunications, media delivery, edge networks, CDN, streaming operations, and communications compliance workflows.

## Batch 42 - Telecommunications, media delivery, edge networks, CDN, streaming operations, and communications compliance workflows

Completed: `2026-06-09T23:23:00Z`

Research slice: telecommunications, media delivery, edge networks, CDN, streaming operations, and communications compliance workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/telecom-cdn-streaming-compliance-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/telecom-cdn-streaming-compliance-worker-actions.md`.
- Added `use-cases/telecom-cdn-streaming-compliance.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- CDN purge, invalidation, edge deployment, route shift, and firewall changes
  need path/scope, idempotency, cache semantics, blast-radius, rollback, and
  approval receipts.
- Streaming manifests, low-latency delivery, ad markers, and player QoE need
  standards-aware validation before live or customer-facing delivery changes.
- WebRTC and player telemetry should be normalized with schema, sampling,
  privacy, device, region, and threshold context before incident claims.
- Messaging and communications compliance need consent, opt-out, sender, use
  case, provider authority, filing status, and human-review evidence.

Current counts:

- CapabilityAction entries: `996`
- Quarantine items: `193`
- Source registry entries: `931`

Honest gaps:

- No AWS, Cloudflare, Fastly, Google Cloud, Azure, Apple, Twilio, FCC, GSMA,
  CDN, edge network, streaming service, messaging account, telephone number,
  communications provider, cloud resource, paid API, secret, browser,
  container, or production delivery system was called.

Next research slice: gaming, interactive entertainment, app stores, digital goods, virtual worlds, and live operations workflows.

## Batch 43 - Gaming, interactive entertainment, app stores, digital goods, virtual worlds, and live operations workflows

Completed: `2026-06-09T23:33:00Z`

Research slice: gaming, interactive entertainment, app stores, digital goods, virtual worlds, and live operations workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/gaming-appstores-digitalgoods-liveops-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/gaming-appstores-digitalgoods-liveops-worker-actions.md`.
- Added `use-cases/gaming-appstores-digitalgoods-liveops.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- App-store publishing requires transactional edit/build/listing/rating/rollout
  receipts and owner approval.
- Digital goods and player economies require store receipts, catalog state,
  entitlement truth, inventory diffs, fraud/reversal markers, and support
  evidence.
- LiveOps changes need staged rollout, segment scope, guardrails, telemetry,
  rollback, and player-impact review.
- UGC, community apps, streams, virtual-world assets, XR features, and age
  ratings need moderation, permission, provenance, rights, and compliance
  receipts.

Current counts:

- CapabilityAction entries: `1021`
- Quarantine items: `198`
- Source registry entries: `952`

Honest gaps:

- No Apple, Google Play, Steamworks, PlayFab, Unity, Epic, Roblox, Discord,
  Twitch, Khronos, W3C, IARC, ESRB, app store, game backend, player, purchase,
  inventory, release, build, community, virtual-world, XR, cloud resource, paid
  API, secret, browser, container, or production game system was called.

Next research slice: public sector, civic services, permitting, elections, emergency management, and grants administration workflows.

## Batch 44 - Public sector, civic services, permitting, elections, emergency management, and grants administration workflows

Completed: `2026-06-09T23:51:55Z`

Research slice: public sector, civic services, permitting, elections, emergency management, and grants administration workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/public-sector-civic-grants-emergency-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/public-sector-civic-grants-emergency-worker-actions.md`.
- Added `use-cases/public-sector-civic-grants-emergency.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Public-sector workflows need official source handles, jurisdiction/program
  scope, legal status, freshness, retention, and approval receipts.
- Grants and procurement workflows require SAM entity status, active exclusion
  screening, eligibility, deadline, award, reporting, and audit evidence.
- Election and emergency workflows are high-risk and require authority,
  geography, accessibility/language access, incident severity, freshness, and
  human approval.
- Civic services and open-data publication need privacy, geocoding,
  jurisdiction, resident impact, accessibility, and dataset metadata checks.

Current counts:

- CapabilityAction entries: `1046`
- Quarantine items: `203`
- Source registry entries: `971`

Honest gaps:

- No Grants.gov, SAM.gov, USAspending, Regulations.gov, Federal Register,
  Login.gov, Vote.gov, EAC, CISA, NWS, Open311, Census, Data.gov, FedRAMP,
  FEMA, election system, emergency alert, civic case, permit system, grant
  system, procurement system, cloud resource, paid API, secret, browser,
  container, or production public-sector system was called.

Next research slice: education, workforce development, credentialing, admissions, student services, and learning operations workflows.

## Batch 45 - Education, workforce development, credentialing, admissions, student services, and learning operations workflows

Completed: `2026-06-09T23:55:40Z`

Research slice: education, workforce development, credentialing, admissions, student services, and learning operations workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/education-workforce-credentialing-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/education-workforce-credentialing-worker-actions.md`.
- Added `use-cases/education-workforce-credentialing.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Student data workflows need roster, role, tenant, consent, FERPA/privacy,
  source-system, and audit receipts.
- Learning integrations need launch scopes, admin consent, permissions,
  pagination/throttling, token boundaries, and rollback evidence.
- Digital credentials and learner records need issuer authority, criteria,
  evidence, proofs, framework alignment, and release basis.
- Admissions, workforce, and financial-aid recommendations must preserve
  metric provenance, aggregate-data limits, update dates, and human review.

Current counts:

- CapabilityAction entries: `1071`
- Quarantine items: `208`
- Source registry entries: `991`

Honest gaps:

- No Ed-Fi, CEDS, 1EdTech, Google Classroom, Microsoft Graph, Canvas, Moodle,
  NCES, College Scorecard, Student Privacy, Credential Engine, O*NET,
  CareerOneStop, ADL, Federal Student Aid, LMS, SIS, LRS, credential registry,
  admissions system, financial-aid system, cloud resource, paid API, secret,
  browser, container, or production education/workforce system was called.

Next research slice: scientific research, labs, grants, clinical studies, instrumentation, and research data management workflows.

## Batch 46 - Scientific research, labs, grants, clinical studies, instrumentation, and research data management workflows

Completed: `2026-06-10T00:05:49Z`

Research slice: scientific research, labs, grants, clinical studies, instrumentation, and research data management workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/scientific-research-labs-clinical-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/scientific-research-labs-clinical-worker-actions.md`.
- Added `use-cases/scientific-research-labs-clinical.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Research data workflows need DMS, FAIR, repository, DOI, access-level,
  license, provenance, and public-access receipts.
- Lab workflows need sample identity, custody, calibration, accreditation,
  protocol, QC, and accession receipts.
- Clinical-study workflows need responsible-party, sponsor, policy, registry,
  FHIR, CDISC, result-section, and reviewer receipts.
- Public research datasets are useful agent inputs, but they need timestamps,
  disclaimers, query receipts, and qualified review boundaries.

Current counts:

- CapabilityAction entries: `1096`
- Quarantine items: `213`
- Source registry entries: `1014`

Honest gaps:

- No ClinicalTrials.gov, CDISC, HL7, NCBI, NIH, NSF, DataCite, Zenodo,
  RO-Crate, CWL, CFF, openFDA, protocols.io, NIST, repository, LIMS,
  clinical system, lab instrument, cloud resource, paid API, secret, browser,
  container, or production research system was called.

Next research slice: research compute, HPC, notebooks, bioinformatics, ML experiments, simulation, and artifact provenance workflows.

## Batch 47 - Research compute, HPC, notebooks, bioinformatics, ML experiments, simulation, and artifact provenance workflows

Completed: `2026-06-10T00:40:10Z`

Research slice: research compute, HPC, notebooks, bioinformatics, ML experiments, simulation, and artifact provenance workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/research-compute-hpc-ml-artifacts-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/research-compute-hpc-ml-artifacts-worker-actions.md`.
- Added `use-cases/research-compute-hpc-ml-artifacts.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Notebook-to-production workflows need parameter, dependency, runtime, output,
  lineage, test, rollback, and owner-approval receipts.
- HPC and distributed compute jobs need account, quota, resource, checkpoint,
  retry, environment, and failure-state receipts.
- ML and simulation comparisons need dataset, parameter, seed, metric,
  artifact, lineage, and environment receipts.
- Artifact provenance should be represented through interoperable receipts such
  as OpenLineage, W3C PROV, OCI digests, CycloneDX SBOMs, and CFF metadata.

Current counts:

- CapabilityAction entries: `1121`
- Quarantine items: `218`
- Source registry entries: `1035`

Honest gaps:

- No Jupyter, Papermill, MLflow, Kubeflow, Nextflow, nf-core, Snakemake, WDL
  engine, Slurm, Lmod, MPI, Dask, Ray, PyTorch, TensorFlow, OpenLineage
  backend, OCI registry, Bioconda, DVC, Kubernetes, cloud resource, paid API,
  secret, browser, container, GPU, or production compute system was called.

Next research slice: AI governance, model risk, benchmark operations, eval harnesses, red-team review, and deployment approval workflows.

## Batch 48 - AI governance, model risk, benchmark operations, eval harnesses, red-team review, and deployment approval workflows

Completed: `2026-06-10T00:49:24Z`

Research slice: AI governance, model risk, benchmark operations, eval harnesses, red-team review, and deployment approval workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/ai-governance-eval-risk-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/ai-governance-eval-risk-worker-actions.md`.
- Added `use-cases/ai-governance-eval-risk.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- AI release workflows need model/system cards, eval bundles, risk registers,
  red-team findings, monitoring thresholds, rollback paths, and human approvals.
- Eval evidence needs dataset lineage, run configuration, failed samples,
  scorer behavior, benchmark versions, and metric caveats.
- Red-team findings should become repeatable regression suites and mapped
  techniques with mitigations and residual-risk decisions.
- Model risk and supplier due diligence need independent challenge, provenance,
  license, validation, limitations, monitoring, and issue tracking.

Current counts:

- CapabilityAction entries: `1146`
- Quarantine items: `223`
- Source registry entries: `1054`

Honest gaps:

- No NIST, ISO, EUR-Lex, Federal Reserve, OWASP, MITRE, OpenAI, Inspect,
  HELM, MLCommons, Hugging Face, Fairlearn, AIF360, ART, MLflow, OpenLineage,
  benchmark system, model registry, eval runner, red-team harness, cloud
  resource, paid API, secret, browser, container, GPU, or production AI system
  was called.

Next research slice: privacy engineering, data protection, consent, identity, access governance, and records retention workflows.

## Batch 49 - Privacy engineering, data protection, consent, identity, access governance, and records retention workflows

Completed: `2026-06-10T00:57:00Z`

Research slice: privacy engineering, data protection, consent, identity, access governance, and records retention workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/privacy-identity-records-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/privacy-identity-records-worker-actions.md`.
- Added `use-cases/privacy-identity-records.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Privacy workflows need purpose, lawful basis, minimization, retention,
  consent/preference, identity verification, and downstream propagation
  receipts.
- Identity workflows need assurance level, issuer/audience, scopes, claims,
  federation metadata, authenticators, provisioning state, and policy versions.
- Records workflows need schedule, disposition authority, legal hold, transfer
  or deletion proof, owner review, and retention conflict evidence.
- Control status should be represented through audit and OSCAL-like evidence,
  not prose-only claims.

Current counts:

- CapabilityAction entries: `1171`
- Quarantine items: `228`
- Source registry entries: `1069`

Honest gaps:

- No NIST, GDPR/EUR-Lex, CPPA, HHS, NARA, OAuth, OIDC, SCIM, SAML, WebAuthn,
  GPC, Kantara, ISO, OPA, OSCAL, identity provider, access system, records
  system, cloud resource, paid API, secret, browser, container, or production
  privacy/identity/records system was called.

Next research slice: security operations, vulnerability management, incident response, resilience, backup, and disaster recovery workflows.

## Batch 50 - Security operations, vulnerability management, incident response, resilience, backup, and disaster recovery workflows

Completed: `2026-06-10T01:04:24Z`

Research slice: security operations, vulnerability management, incident response, resilience, backup, and disaster recovery workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/security-ops-resilience-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/security-ops-resilience-worker-actions.md`.
- Added `use-cases/security-ops-resilience.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Security operations need log-source, detection-rule, event-normalization,
  ATT&CK mapping, threat-intel, triage, and forensic receipts.
- Vulnerability workflows need CVE/NVD/KEV/EPSS/CVSS/CSAF/VEX/OSV evidence,
  asset applicability, owner/deadline/exception state, and closure verification.
- Containment, isolation, revocation, and recovery are approval-gated actions
  because they can disrupt business or destroy evidence.
- Backup, ransomware readiness, and disaster recovery claims need restore tests,
  runbook exercises, RTO/RPO validation, and corrective-action ownership.

Current counts:

- CapabilityAction entries: `1196`
- Quarantine items: `233`
- Source registry entries: `1092`

Honest gaps:

- No NIST, CISA, NVD, CVE, FIRST, OASIS, MITRE, Sigma, YARA, OCSF, OSV,
  OpenVEX, CycloneDX, SIEM, EDR, scanner, backup system, DR system, cloud
  resource, paid API, secret, browser, container, exploit, payload, or
  production security system was called.

Next research slice: secure SDLC, software supply chain, artifact signing, release engineering, dependency governance, and provenance workflows.

## Batch 51 - Secure SDLC, software supply chain, artifact signing, release engineering, dependency governance, and provenance workflows

Completed: `2026-06-10T01:11:37Z`

Research slice: secure SDLC, software supply chain, artifact signing, release engineering, dependency governance, and provenance workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/secure-sdlc-supply-chain-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/secure-sdlc-supply-chain-worker-actions.md`.
- Added `use-cases/secure-sdlc-supply-chain.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Release workflows need SBOMs, vulnerability/license state, provenance,
  signatures, immutable digests, rollback plans, and owner approvals.
- Dependency workflows need inventory, affected ranges, fixed versions,
  reachability, VEX/advisory status, license policy, and update policy.
- Signing evidence must preserve subject digest, signer identity, issuer,
  certificate, transparency-log inclusion, and verification policy.
- Secure SDLC gates should record source-backed evidence for design, code
  review, SAST, secret scanning, and release checklists.

Current counts:

- CapabilityAction entries: `1221`
- Quarantine items: `238`
- Source registry entries: `1111`

Honest gaps:

- No NIST, SLSA, in-toto, Sigstore, SPDX, CycloneDX, OCI, GitHub, Renovate,
  OpenSSF, OSV, OpenVEX, CSAF, CISA, OWASP, npm, PyPI, package manager,
  registry, repository, CI/CD system, scanner, signing service, cloud resource,
  paid API, secret, browser, container, or production release system was called.

Next research slice: observability, telemetry, SLOs, incident analytics, cost governance, and runtime optimization workflows.

## Batch 52 - Observability, telemetry, SLOs, incident analytics, cost governance, and runtime optimization workflows

Completed: `2026-06-10T01:19:27Z`

Research slice: observability, telemetry, SLOs, incident analytics, cost governance, and runtime optimization workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/observability-cost-runtime-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/observability-cost-runtime-worker-actions.md`.
- Added `use-cases/observability-cost-runtime.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Alerting and SLO changes need owner, runbook, expiry, query, burn-rate,
  missing-data, and incident-impact receipts.
- Telemetry pipelines need signal, collector, semantic-convention, trace,
  privacy, and retention evidence before routing or indexing changes.
- Cost governance needs allocation, ownership, shared/idle treatment, anomaly
  confidence, and reliability context.
- Runtime optimization needs usage, saturation, SLO, budget, quota, rollout,
  and rollback receipts before resource or scaling changes.

Current counts:

- CapabilityAction entries: `1246`
- Quarantine items: `243`
- Source registry entries: `1126`

Honest gaps:

- No OpenTelemetry, Prometheus, OpenSLO, OpenMetrics, Grafana, CloudEvents,
  OpenCost, FinOps, Kubernetes, KEDA, NIST, OpenLineage, observability backend,
  metrics database, tracing system, profiling system, billing system, cluster,
  cloud resource, paid API, secret, browser, container, or production runtime
  system was called.

Next research slice: platform engineering, internal developer platforms, golden paths, service catalogs, scorecards, and developer experience workflows.

## Batch 53 - Platform engineering, internal developer platforms, golden paths, service catalogs, scorecards, and developer experience workflows

Completed: `2026-06-10T01:19:27Z`

Research slice: platform engineering, internal developer platforms, golden paths, service catalogs, scorecards, and developer experience workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/platform-engineering-devex-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/platform-engineering-devex-worker-actions.md`.
- Added `use-cases/platform-engineering-devex.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Golden paths need owner, template, dry-run, docs, security, runtime, cost,
  and adoption receipts.
- Service catalogs need fresh ownership, lifecycle, API, docs, runtime, and
  scorecard evidence before they are treated as operational truth.
- Developer productivity metrics need source receipts, scope, caveats, and
  anti-misuse boundaries.
- Platform engineering should be measured as productized capability delivery,
  not generic tool sprawl.

Current counts:

- CapabilityAction entries: `1271`
- Quarantine items: `248`
- Source registry entries: `1141`

Honest gaps:

- No Backstage, GitHub, DORA/Four Keys, devcontainer runtime, OpenAPI/AsyncAPI
  validator, Kubernetes, OpenTelemetry, OpenSLO, SLSA, NIST, OpenCost, FinOps,
  portal, repository, CI/CD system, cluster, cloud resource, paid API, secret,
  browser, container, or production platform system was called.

Next research slice: AI agent operations, tool governance, prompt lifecycle, autonomous workflow controls, and human approval workflows.

## Batch 54 - AI agent operations, tool governance, prompt lifecycle, autonomous workflow controls, and human approval workflows

Completed: `2026-06-10T01:40:26Z`

Research slice: AI agent operations, tool governance, prompt lifecycle, autonomous workflow controls, and human approval workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/agent-ops-tool-governance-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/agent-ops-tool-governance-worker-actions.md`.
- Added `use-cases/agent-ops-tool-governance.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- MCP tools, resources, prompts, authorization, sampling, and elicitation need
  explicit evidence before agents use them as trusted capabilities.
- Claude Code permissions, hooks, subagents, and skills become safer when
  modeled as reusable CapabilityActions with policy and eval receipts.
- Human approval should be a typed interrupt/elicitation contract with resume,
  timeout, edit/reject, and audit semantics.
- Autonomous loops need budget guards, stop conditions, retry/DLQ behavior,
  trace receipts, and escalation rules.

Current counts:

- CapabilityAction entries: `1296`
- Quarantine items: `253`
- Source registry entries: `1158`

Honest gaps:

- No MCP server, Claude Code runtime, LangGraph graph, Temporal worker,
  prompt/eval service, Langfuse instance, shell/browser automation, paid API,
  secret, cloud resource, container, or production agent system was called.

Next research slice: workflow automation templates, integration platforms, no-code agent workflows, and business process automation workflows.

## Batch 55 - Workflow automation templates, integration platforms, no-code agent workflows, and business process automation workflows

Completed: `2026-06-10T01:48:39Z`

Research slice: workflow automation templates, integration platforms, no-code agent workflows, and business process automation workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/workflow-automation-integration-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/workflow-automation-integration-worker-actions.md`.
- Added `use-cases/workflow-automation-integration.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- No-code templates need owner, credential, trigger, action, side-effect,
  test, rollback, and adoption receipts before standardization.
- Connectors need manifests that expose triggers, actions, auth scopes, rate
  limits, side effects, and supported objects.
- Business process automation needs exception paths, human approvals, replay,
  error routing, partial-failure handling, and process conformance evidence.
- No-code AI steps need prompt/tool/memory/output-schema and downstream
  side-effect gates.

Current counts:

- CapabilityAction entries: `1321`
- Quarantine items: `258`
- Source registry entries: `1183`

Honest gaps:

- No workflow platform, connector, cloud resource, paid API, secret, browser,
  container, or production workflow system was called.

Next research slice: data integration connectors, ETL and ELT pipelines, reverse ETL, CDC, sync reliability, and data quality workflows.

## Batch 56 - Data integration connectors, ETL and ELT pipelines, reverse ETL, CDC, sync reliability, and data quality workflows

Completed: `2026-06-10T01:57:51Z`

Research slice: data integration connectors, ETL and ELT pipelines, reverse ETL, CDC, sync reliability, and data quality workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/data-integration-quality-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/data-integration-quality-worker-actions.md`.
- Added `use-cases/data-integration-quality.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Connector manifests, selected schemas, credentials, sync modes, and state are
  the basic evidence layer for data movement.
- Incremental sync and CDC reliability hinges on cursor, snapshot, offset,
  heartbeat, lag, and replay receipts.
- Reverse ETL needs merge keys, consent/suppression, PII mapping, and
  destination overwrite policy before it becomes an agent action.
- Data quality, freshness, lineage, and metadata ingestion receipts should gate
  downstream agent and workflow use of datasets.

Current counts:

- CapabilityAction entries: `1346`
- Quarantine items: `263`
- Source registry entries: `1204`

Honest gaps:

- No data platform, connector, warehouse, stream, cloud resource, paid API,
  secret, browser, container, or production data system was called.

Next research slice: knowledge management, document repositories, enterprise search, RAG operations, semantic indexing, and retrieval quality workflows.

## Batch 57 - Knowledge management, document repositories, enterprise search, RAG operations, semantic indexing, and retrieval quality workflows

Completed: `2026-06-10T02:06:07Z`

Research slice: knowledge management, document repositories, enterprise search, RAG operations, semantic indexing, and retrieval quality workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/knowledge-rag-retrieval-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/knowledge-rag-retrieval-worker-actions.md`.
- Added `use-cases/knowledge-rag-retrieval.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Enterprise knowledge ingestion needs manifests, ACL inheritance, deltas,
  tombstones, extraction receipts, and source visibility before indexing.
- Semantic indexing changes need embedding/model/schema compatibility and
  backfill receipts.
- Retrieval quality should be promoted only through judgments, eval datasets,
  Ragas-style metric reports, citation checks, and feedback review.
- RAG context packs should preserve source handles, visibility filters,
  citations, exclusions, token budget, and unsupported-claim checks.

Current counts:

- CapabilityAction entries: `1371`
- Quarantine items: `268`
- Source registry entries: `1227`

Honest gaps:

- No knowledge repository, search engine, vector DB, RAG stack, cloud resource,
  paid API, secret, browser, container, or production knowledge system was
  called.

Next research slice: customer support knowledge bases, help centers, ticket deflection, support QA, escalation, and customer-success workflows.

## Batch 58 - Customer support knowledge bases, help centers, ticket deflection, support QA, escalation, and customer-success workflows

Completed: `2026-06-10T02:14:12Z`

Research slice: customer support knowledge bases, help centers, ticket deflection, support QA, escalation, and customer-success workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/support-customer-success-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/support-customer-success-worker-actions.md`.
- Added `use-cases/support-customer-success.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Help-center and macro content needs freshness, visibility, locale, citation,
  and owner receipts before customer-facing use.
- Ticket automation needs intake, classification, routing, SLA, escalation,
  duplicate, root-cause, and audit receipts.
- External customer replies, refunds, returns, and incident messages need
  approval, policy, source, and authority receipts.
- Support QA and customer-success signals need caveats and reviewer evidence
  before driving coaching or revenue workflows.

Current counts:

- CapabilityAction entries: `1396`
- Quarantine items: `273`
- Source registry entries: `1250`

Honest gaps:

- No support platform, customer-success system, cloud resource, paid API,
  secret, browser, container, or production customer system was called.

Next research slice: sales operations, revenue operations, account research, prospecting, enrichment, CRM hygiene, and pipeline workflows.

## Batch 59 - Sales operations, revenue operations, account research, prospecting, enrichment, CRM hygiene, and pipeline workflows

Completed: `2026-06-10T02:24:19Z`

Research slice: sales operations, revenue operations, account research, prospecting, enrichment, CRM hygiene, and pipeline workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/sales-revops-pipeline-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/sales-revops-pipeline-worker-actions.md`.
- Added `use-cases/sales-revops-pipeline.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Prospecting needs provenance, consent, opt-out, suppression, owner, and
  approval receipts before external outreach.
- CRM hygiene depends on duplicate, merge, association, field mapping, owner,
  activity-history, and rollback evidence.
- Pipeline actions need stage criteria, required fields, activity recency,
  owner review, forecast caveats, and change history.
- Intent, ICP, attribution, and account signals should remain evidence, not
  automatic truth or automatic permission to contact.

Current counts:

- CapabilityAction entries: `1421`
- Quarantine items: `278`
- Source registry entries: `1267`

Honest gaps:

- No sales/revenue platform, enrichment provider, cloud resource, paid API,
  secret, browser, container, or production CRM system was called.

Next research slice: marketing operations, campaigns, attribution, lifecycle messaging, consent, analytics, and growth experimentation workflows.

## Batch 60 - Marketing operations, campaigns, attribution, lifecycle messaging, consent, analytics, and growth experimentation workflows

Completed: `2026-06-10T02:35:29Z`

Research slice: marketing operations, campaigns, attribution, lifecycle messaging, consent, analytics, and growth experimentation workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/marketing-growth-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/marketing-growth-worker-actions.md`.
- Added `use-cases/marketing-growth.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Marketing sends and lifecycle activations need consent, suppression,
  unsubscribe, deletion, bounce, complaint, fatigue, quiet-hour, owner, and
  approval receipts before action.
- Tracking and conversion payloads need event schemas, identity policy,
  consent state, dedupe keys, timestamps, destination validation, and retry
  evidence.
- Attribution, campaign performance, cohorts, and experiments need source
  windows, metric definitions, assignment integrity, holdouts, and caveats.
- Growth hypotheses should become governed backlog items before experiments or
  rollout changes are launched.

Current counts:

- CapabilityAction entries: `1446`
- Quarantine items: `283`
- Source registry entries: `1289`

Honest gaps:

- No marketing platform, analytics provider, ad platform, experimentation
  platform, cloud resource, paid API, secret, browser, container, or production
  system was called.

Next research slice: product analytics, onboarding, activation funnels, feature adoption, in-app messaging, retention, and product-led growth workflows.

## Batch 61 - Product analytics, onboarding, activation funnels, feature adoption, in-app messaging, retention, and product-led growth workflows

Completed: `2026-06-10T02:44:13Z`

Research slice: product analytics, onboarding, activation funnels, feature adoption, in-app messaging, retention, and product-led growth workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/product-growth-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/product-growth-worker-actions.md`.
- Added `use-cases/product-growth.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Product analytics require event taxonomy, identity, group/account rollup,
  source query, and privacy receipts before agents interpret metrics.
- Feature flags, remote config, and experiments need owner, environment,
  guardrail, exposure, rollback, and approval receipts before product changes.
- In-app nudges, tours, surveys, and upgrade prompts need eligibility,
  frequency, suppression, copy, and user-visible state receipts.
- PLG workflows should tie activation, retention, adoption, churn, PQLs,
  experiments, and release impact into one governed operating-review loop.

Current counts:

- CapabilityAction entries: `1471`
- Quarantine items: `288`
- Source registry entries: `1309`

Honest gaps:

- No product analytics platform, feature flag platform, experimentation
  platform, cloud resource, paid API, secret, browser, container, or production
  system was called.

Next research slice: billing, subscription, entitlement, usage metering, pricing, invoicing, and revenue retention workflows.

## Batch 62 - Billing, subscription, entitlement, usage metering, pricing, invoicing, and revenue retention workflows

Completed: `2026-06-10T02:51:04Z`

Research slice: billing, subscription, entitlement, usage metering, pricing, invoicing, and revenue retention workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/billing-subscription-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/billing-subscription-worker-actions.md`.
- Added `use-cases/billing-subscription.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Billing changes need financial owner review, invoice impact, customer-safe
  state, and audit receipts before mutation.
- Entitlements should be provisioned from active billing/product-access truth,
  then audited for drift against user/account mappings.
- Usage-based billing requires idempotency, meter mapping, period scope,
  raw-event reconciliation, and variance handling.
- Revenue recovery needs payment/invoice state, retry/grace policies, and
  customer-safe messaging before dunning or access changes.

Current counts:

- CapabilityAction entries: `1496`
- Quarantine items: `293`
- Source registry entries: `1330`

Honest gaps:

- No billing provider, payment platform, cloud resource, paid API, secret,
  browser, container, or production system was called.

Next research slice: procurement, vendor management, spend approvals, purchase orders, contracts, and accounts payable workflows.

## Batch 63 - Procurement, vendor management, spend approvals, purchase orders, contracts, and accounts payable workflows

Completed: `2026-06-10T02:58:05Z`

Research slice: procurement, vendor management, spend approvals, purchase orders, contracts, and accounts payable workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/procurement-ap-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/procurement-ap-worker-actions.md`.
- Added `use-cases/procurement-ap.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Vendor master and payment-detail changes need identity, tax, duplicate,
  risk, callback, payment-boundary, owner, and approval receipts.
- Spend commitments need budget, quote/contract, policy route, supplier, PO,
  and approver evidence before external commitment.
- AP automation needs extraction confidence, duplicate invoice checks, coding,
  PO/receipt matching, approval route, payment boundary, and final
  authorization.
- Contract/SOW workflows need signature status, terms, renewal windows,
  milestones, legal route, and procurement linkage.

Current counts:

- CapabilityAction entries: `1521`
- Quarantine items: `298`
- Source registry entries: `1351`

Honest gaps:

- No procurement, AP, ERP, contract, cloud resource, paid API, secret, browser,
  container, or production system was called.

Next research slice: inventory, warehouse operations, order fulfillment, returns, logistics, and supply-chain exception workflows.

## Batch 64 - Inventory, warehouse operations, order fulfillment, returns, logistics, and supply-chain exception workflows

Completed: `2026-06-10T03:05:43Z`

Research slice: inventory, warehouse operations, order fulfillment, returns, logistics, and supply-chain exception workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/inventory-logistics-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/inventory-logistics-worker-actions.md`.
- Added `use-cases/inventory-logistics.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Inventory changes need SKU/location/source-of-truth receipts, reserved and
  committed quantity context, valuation impact, and owner approval.
- Fulfillment needs order hold, allocation, address, carrier, label, and
  exception receipts before pick/pack/ship action.
- Returns and refunds should stay gated by policy, item condition, disposition,
  restock/quarantine, payment state, and approver review.
- Logistics exceptions need verified carrier events, order/customer linkage,
  ETA, owner, and safe escalation before reshipment, refund, or messaging.

Current counts:

- CapabilityAction entries: `1546`
- Quarantine items: `303`
- Source registry entries: `1369`

Honest gaps:

- No inventory, warehouse, order, returns, carrier, cloud resource, paid API,
  secret, browser, container, or production system was called.

Next research slice: manufacturing, work orders, maintenance, quality control, field service, and asset operations workflows.

## Batch 65 - Manufacturing, work orders, maintenance, quality control, field service, and asset operations workflows

Completed: `2026-06-10T03:13:19Z`

Research slice: manufacturing, work orders, maintenance, quality control, field service, and asset operations workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/manufacturing-assets-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/manufacturing-assets-worker-actions.md`.
- Added `use-cases/manufacturing-assets.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Manufacturing release/completion needs BOM, routing, material, capacity,
  quality, safety, and traceability receipts.
- Quality closure needs inspection plans, measurement data, calibrated tools,
  containment, root cause, CAPA, and verification.
- Maintenance and field-service execution need asset, priority, lockout/safety,
  parts, technician skill, customer evidence, and closure receipts.
- Asset lifecycle decisions need maintenance history, downtime, cost, warranty,
  and replacement evidence.

Current counts:

- CapabilityAction entries: `1571`
- Quarantine items: `308`
- Source registry entries: `1394`

Honest gaps:

- No manufacturing, CMMS/EAM, field-service, quality, cloud resource, paid API,
  secret, browser, container, or production system was called.

Next research slice: facilities, workplace operations, physical security, visitor management, access control, and environmental health and safety workflows.

## Batch 66 - Facilities, workplace operations, physical security, visitor management, access control, and environmental health and safety workflows

Completed: `2026-06-10T03:20:49Z`

Research slice: facilities, workplace operations, physical security, visitor management, access control, and environmental health and safety workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/facilities-security-ehs-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/facilities-security-ehs-worker-actions.md`.
- Added `use-cases/facilities-security-ehs.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Workplace operations need space, capacity, booking, check-in, accessibility,
  privacy, sensor, and owner receipts.
- Physical access changes need identity, host/manager/security approvals,
  least privilege, expiry, revocation, and access-review receipts.
- Physical-security cases need verified events, privacy scope, evidence
  retention, chain-of-custody, and response ownership.
- EHS workflows need inspection, hazard, corrective action, training, PPE,
  recordability, deadline, and verification receipts.

Current counts:

- CapabilityAction entries: `1596`
- Quarantine items: `313`
- Source registry entries: `1419`

Honest gaps:

- No facilities, access control, EHS, cloud resource, paid API, secret,
  browser, container, or production system was called.

Next research slice: education, learning operations, admissions, student support, credentialing, and academic administration workflows.

## Batch 67 - Education, learning operations, admissions, student support, credentialing, and academic administration workflows

Completed: `2026-06-10T03:28:22Z`

Research slice: education, learning operations, admissions, student support, credentialing, and academic administration workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/education-learning-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/education-learning-worker-actions.md`.
- Added `use-cases/education-learning.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- SIS/LMS/course automation needs authoritative source, term, identity,
  enrollment role/state, reconciliation, and privacy receipts.
- Gradebook, advising, accommodations, integrity, and support workflows need
  FERPA-aware evidence and authorized recipient review.
- Admissions workflows need identity, program/term, checklist, evaluator,
  reviewer, conditions, and release authorization.
- Credentials need issuer, holder, evidence, proof/status, expiration,
  revocation, and privacy receipts.

Current counts:

- CapabilityAction entries: `1621`
- Quarantine items: `318`
- Source registry entries: `1441`

Honest gaps:

- No LMS, SIS, admissions, credentialing, cloud resource, paid API, secret,
  browser, container, or production system was called.

Next research slice: public sector, benefits administration, permitting, grants, inspections, civic services, and government casework workflows.

## Batch 68 - Public sector, benefits administration, permitting, grants, inspections, civic services, and government casework workflows

Completed: `2026-06-10T03:40:24Z`

Research slice: public sector, benefits administration, permitting, grants, inspections, civic services, and government casework workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/public-sector-benefits-permitting-grants-civic-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/public-sector-benefits-permitting-grants-civic-worker-actions.md`.
- Added `use-cases/public-sector-benefits-permitting-grants-civic.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Public-sector action needs source authority and jurisdiction receipts before
  records are changed or public communications are sent.
- Benefits, claims, FOIA, identity, and casework actions need consent,
  privacy, authorized-recipient, retention, appeal, and evidence receipts.
- Grants and procurement need opportunity, SAM entity, award, subrecipient,
  vendor, cost, and performance-report receipts.
- Permits, inspections, violations, and civic services need address/parcel,
  GIS, code/SLA, evidence, owner, reinspection, and resident-notice receipts.

Current counts:

- CapabilityAction entries: `1646`
- Quarantine items: `323`
- Source registry entries: `1462`

Honest gaps:

- No government, healthcare, grant, procurement, permitting, civic, FOIA,
  cloud resource, paid API, secret, browser, container, or production system
  was called.

Next research slice: nonprofit, philanthropy, fundraising, donor operations, program delivery, impact reporting, and volunteer coordination workflows.

## Batch 69 - Nonprofit, philanthropy, fundraising, donor operations, program delivery, impact reporting, and volunteer coordination workflows

Completed: `2026-06-10T03:48:49Z`

Research slice: nonprofit, philanthropy, fundraising, donor operations, program delivery, impact reporting, and volunteer coordination workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/nonprofit-philanthropy-fundraising-program-impact-volunteer-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/nonprofit-philanthropy-fundraising-program-impact-volunteer-worker-actions.md`.
- Added `use-cases/nonprofit-philanthropy-fundraising-program-impact-volunteer.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Donor operations need CRM, payment, contact preference, accounting, tax, and
  attribution receipts before outreach or receipt issuance.
- Program delivery needs consent, eligibility, capacity, case/referral, and
  service-delivery receipts before beneficiary routing or reporting.
- Volunteer coordination needs training/background, role requirement,
  supervisor, shift, hours, and safety receipts.
- Impact reporting needs source evidence, limitations, rights/license, privacy
  consent, and approver receipts.

Current counts:

- CapabilityAction entries: `1671`
- Quarantine items: `328`
- Source registry entries: `1485`

Honest gaps:

- No nonprofit CRM, fundraising, payment, volunteer, messaging, ad, cloud
  resource, paid API, secret, browser, container, or production system was
  called.

Next research slice: media, entertainment, creator economy, publishing operations, rights management, audience analytics, and community moderation workflows.

## Batch 70 - Media, entertainment, creator economy, publishing operations, rights management, audience analytics, and community moderation workflows

Completed: `2026-06-10T03:56:44Z`

Research slice: media, entertainment, creator economy, publishing operations, rights management, audience analytics, and community moderation workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/media-creator-publishing-rights-analytics-moderation-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/media-creator-publishing-rights-analytics-moderation-worker-actions.md`.
- Added `use-cases/media-creator-publishing-rights-analytics-moderation.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Creator economy automation needs payout, entitlement, sponsorship,
  platform-policy, benefit, refund, and support receipts.
- Publishing automation needs feed, canonical, embargo, correction,
  provenance, paywall, syndication, and partner delivery receipts.
- Rights automation needs C2PA, IPTC, ISRC, DDEX, DMCA, claim, license,
  territory, attribution, and deadline receipts.
- Analytics and moderation automation need metric/dimension definitions,
  privacy thresholds, measurement caveats, rule evidence, permission scope,
  appeal paths, and reviewer decisions.

Current counts:

- CapabilityAction entries: `1696`
- Quarantine items: `333`
- Source registry entries: `1507`

Honest gaps:

- No media platform, creator platform, payment provider, analytics provider,
  community platform, cloud resource, paid API, secret, browser, container, or
  production system was called.

Next research slice: real estate, property management, construction operations, facilities maintenance, tenant services, and asset lifecycle workflows.

## Batch 71 - Real estate, property management, construction operations, facilities maintenance, tenant services, and asset lifecycle workflows

Completed: `2026-06-10T04:05:43Z`

Research slice: real estate, property management, construction operations, facilities maintenance, tenant services, and asset lifecycle workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/realestate-property-construction-facilities-tenant-asset-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/realestate-property-construction-facilities-tenant-asset-worker-actions.md`.
- Added `use-cases/realestate-property-construction-facilities-tenant-asset.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Property and tenant operations need fair-housing, lease/deadline, privacy,
  source authority, owner/broker, and financial receipts.
- Construction operations need project/version, reviewer, scope, cost,
  schedule, safety, distribution, and closeout receipts.
- Facilities operations need semantic point/equipment mapping, OT/security,
  occupant, calibration, and owner receipts.
- Asset lifecycle operations need identity, warranty, custody, condition, risk,
  cost, compliance, and capex approval receipts.

Current counts:

- CapabilityAction entries: `1721`
- Quarantine items: `338`
- Source registry entries: `1529`

Honest gaps:

- No property, construction, facilities, OT, cloud resource, paid API, secret,
  browser, container, or production system was called.

Next research slice: transportation, mobility, transit operations, fleet services, parking, tolling, route planning, and micromobility workflows.

## Batch 72 - Transportation, mobility, transit operations, fleet services, parking, tolling, route planning, and micromobility workflows

Completed: `2026-06-10T04:19:31Z`

Research slice: transportation, mobility, transit operations, fleet services, parking, tolling, route planning, and micromobility workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/transportation-mobility-transit-fleet-parking-tolling-micromobility-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/transportation-mobility-transit-fleet-parking-tolling-micromobility-worker-actions.md`.
- Added `use-cases/transportation-mobility-transit-fleet-parking-tolling-micromobility.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Transit operations need feed version, realtime timestamp, service-impact,
  accessibility, fare, public-notice, and agency approval receipts.
- Micromobility and curb operations need policy, geofence, availability,
  aggregation, retention, privacy, operator, and safety receipts.
- Parking, tolling, traffic, roadwork, and route operations need geometry,
  tariff/rule source, validity window, vehicle class, uncertainty, and
  traveler-safety receipts.
- Fleet and EV charging operations need vehicle identity, recall/safety hold,
  driver HOS, station health, roaming/tariff, emissions method, and compliance
  receipts.

Current counts:

- CapabilityAction entries: `1746`
- Quarantine items: `343`
- Source registry entries: `1553`

Honest gaps:

- No transportation provider, transit agency, vehicle, charging station, cloud
  resource, paid API, secret, browser, container, or production system was
  called.

Next research slice: banking, lending, credit, treasury, payments risk, consumer finance, and financial operations workflows.

## Batch 73 - Banking, lending, credit, treasury, payments risk, consumer finance, and financial operations workflows

Completed: `2026-06-10T04:28:14Z`

Research slice: banking, lending, credit, treasury, payments risk, consumer finance, and financial operations workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/banking-lending-credit-treasury-payments-risk-consumer-finance-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/banking-lending-credit-treasury-payments-risk-consumer-finance-worker-actions.md`.
- Added `use-cases/banking-lending-credit-treasury-payments-risk-consumer-finance.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Banking onboarding and monitoring need identity, ownership, sanctions,
  BSA/AML, source-version, risk-tier, and reviewer receipts.
- Money movement needs authorization, rail/cutoff, dual control, sanctions,
  duplicate checks, reconciliation, and release receipts.
- Credit and lending need permissible purpose, disclosures, adverse action,
  fair-lending, HMDA, ATR/QM, consumer-report, and exception receipts.
- Treasury needs balance freshness, institution source, concentration,
  deposit-coverage caveats, FX rate source, restricted cash, and assumptions.

Current counts:

- CapabilityAction entries: `1771`
- Quarantine items: `348`
- Source registry entries: `1577`

Honest gaps:

- No bank, credit bureau, payment network, ACH operator, FedNow/Fedwire
  participant, card network, treasury system, cloud resource, paid API, secret,
  browser, container, or production financial system was called.

Next research slice: tax, payroll compliance, statutory reporting, equity compensation, close management, and audit workflows.

## Batch 74 - Tax, payroll compliance, statutory reporting, equity compensation, close management, and audit workflows

Completed: `2026-06-10T04:40:05Z`

Research slice: tax, payroll compliance, statutory reporting, equity compensation, close management, and audit workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/tax-payroll-statutory-equity-close-audit-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/tax-payroll-statutory-equity-close-audit-worker-actions.md`.
- Added `use-cases/tax-payroll-statutory-equity-close-audit.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Tax workflows need form/version, period, taxpayer/entity, payment/filing,
  recipient, and reviewer receipts.
- Payroll workflows need employee scope, effective date, wage-hour,
  work-authorization, deduction-limit, work-location, and privacy receipts.
- Statutory and equity workflows need filer/entity, taxonomy, package,
  transaction, FMV/price, threshold, signer, deadline, and legal/tax review.
- Close and audit workflows need period, population, source support,
  preparer/reviewer, materiality, exception, remediation, and chain of custody.

Current counts:

- CapabilityAction entries: `1796`
- Quarantine items: `353`
- Source registry entries: `1598`

Honest gaps:

- No IRS, SSA, DOL, USCIS, E-Verify, HMRC, SEC, IFRS, ESMA, PCAOB, GAO,
  payroll provider, tax-filing provider, equity admin, statutory filing
  system, audit system, cloud resource, paid API, secret, browser, container,
  or production finance system was called.

Next research slice: insurance claims, underwriting, actuarial, benefits administration, reinsurance, risk pooling, and broker operations workflows.

## Batch 75 - Insurance claims, underwriting, actuarial, benefits administration, reinsurance, risk pooling, and broker operations workflows

Completed: `2026-06-10T04:47:11Z`

Research slice: insurance claims, underwriting, actuarial, benefits administration, reinsurance, risk pooling, and broker operations workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/insurance-claims-underwriting-actuarial-benefits-reinsurance-broker-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/insurance-claims-underwriting-actuarial-benefits-reinsurance-broker-worker-actions.md`.
- Added `use-cases/insurance-claims-underwriting-actuarial-benefits-reinsurance-broker.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Policy and broker workflows need policy term, filed-form authority, effective
  date, coverage/limit/premium, producer authority, license, and approval
  receipts.
- Claims and benefits workflows need coverage, claimant/member, source event,
  medical/claim evidence, appeal deadline, privacy, and reviewer receipts.
- Underwriting and actuarial workflows need exposure, loss history, assumptions,
  approved factors, model inputs, valuation date, method, sensitivity, and
  signoff receipts.
- Reinsurance and solvency workflows need treaty, bordereau, attachment,
  retention, gross/ceded basis, recoverable aging, collateral, credit risk, and
  admissibility receipts.

Current counts:

- CapabilityAction entries: `1821`
- Quarantine items: `358`
- Source registry entries: `1619`

Honest gaps:

- No insurer, broker, producer, claims system, health plan, EDI gateway,
  reinsurance system, regulator portal, benefits administrator, actuarial
  model, cloud resource, paid API, secret, browser, container, or production
  insurance system was called.

Next research slice: environmental, climate risk, carbon accounting, sustainability reporting, water, waste, and ESG operations workflows.

## Batch 76 - Environmental, climate risk, carbon accounting, sustainability reporting, water, waste, and ESG operations workflows

Completed: `2026-06-10T04:59:12Z`

Research slice: environmental, climate risk, carbon accounting, sustainability reporting, water, waste, and ESG operations workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/environmental-climate-carbon-water-waste-esg-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/environmental-climate-carbon-water-waste-esg-worker-actions.md`.
- Added `use-cases/environmental-climate-carbon-water-waste-esg.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Carbon workflows need boundary, scope/category, activity data, factor source,
  method version, instrument ownership/retirement, target, and approval
  receipts.
- ESG and sustainability disclosure workflows need entity, period, topic,
  materiality, datapoint lineage, source system, assurance status, and
  governance receipts.
- Environmental compliance and waste workflows need facility IDs,
  program/permit source, reporting year, chemical/waste code, manifest/release
  status, quantity/unit, and authorized reviewer receipts.
- Water and climate-risk workflows need station/facility/system IDs, parameter,
  timestamp/period, method, geocode, hazard/scenario source, time horizon,
  uncertainty, and decision receipts.

Current counts:

- CapabilityAction entries: `1846`
- Quarantine items: `363`
- Source registry entries: `1642`

Honest gaps:

- No EPA, GHG Protocol, USGS, Water Quality Portal, ENERGY STAR, IFRS, GRI,
  EFRAG, TCFD, SBTi, PCAF, FEMA, NOAA, cloud resource, paid API, secret,
  browser, container, or production ESG/environmental system was called.

Next research slice: food safety, agriculture compliance, farm operations, traceability, animal health, nutrition, and supply-chain quality workflows.

## Batch 77 - Food safety, agriculture compliance, farm operations, traceability, animal health, nutrition, and supply-chain quality workflows

Completed: `2026-06-10T05:08:12Z`

Research slice: food safety, agriculture compliance, farm operations, traceability, animal health, nutrition, and supply-chain quality workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/food-agriculture-traceability-animal-nutrition-quality-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/food-agriculture-traceability-animal-nutrition-quality-worker-actions.md`.
- Added `use-cases/food-agriculture-traceability-animal-nutrition-quality.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Food safety workflows need product, lot, facility, hazard, control,
  monitoring, deviation, corrective action, verification, distribution, and
  approval receipts.
- Traceability workflows need lot codes, CTE/KDE fields, EPCIS event type,
  business step, disposition, location, event time, transformation, and source
  receipts.
- Agriculture and farm workflows need operation, field, commodity, audit scope,
  certification, pesticide label, restricted-entry interval, market basis, and
  reviewer receipts.
- Animal health workflows need official ID, premises, species, movement,
  certificate, test/sample, contact history, veterinary/public authority, and
  disease-response receipts.

Current counts:

- CapabilityAction entries: `1871`
- Quarantine items: `368`
- Source registry entries: `1665`

Honest gaps:

- No FDA, USDA, FSIS, AMS, APHIS, FNS, EPA, CDC, GS1, Codex, cloud resource,
  paid API, secret, browser, container, food facility, farm system, animal
  health system, label system, or production quality system was called.

Next research slice: restaurant, grocery retail, foodservice, kitchen production, menu allergen, and cold-chain fulfillment workflows.

## Batch 78 - Restaurant, grocery retail, foodservice, kitchen production, menu allergen, and cold-chain fulfillment workflows

Completed: `2026-06-10T05:16:43Z`

Research slice: restaurant, grocery retail, foodservice, kitchen production, menu allergen, and cold-chain fulfillment workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/restaurant-grocery-foodservice-menu-coldchain-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/restaurant-grocery-foodservice-menu-coldchain-worker-actions.md`.
- Added `use-cases/restaurant-grocery-foodservice-menu-coldchain.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Restaurant workflows need establishment, shift, person-in-charge, employee
  health, product/batch, time, temperature, corrective action, and reviewer
  receipts.
- Grocery retail workflows need recall notice, product identifier, lot/date
  code, store scan, backroom/shelf state, date mark, shelf-life, sanitation,
  allergen, and completion receipts.
- Menu workflows need recipe version, ingredient/supplier change, allergen and
  cross-contact state, nutrition basis, serving/portion, customer-facing
  channel, effective date, and approval receipts.
- Foodservice and fulfillment workflows need event/order, route/staging time,
  hot/cold holding unit, packaging, sensor/temperature, handoff, and disposition
  receipts.

Current counts:

- CapabilityAction entries: `1896`
- Quarantine items: `373`
- Source registry entries: `1680`

Honest gaps:

- No FDA, USDA, FSIS, FoodSafety.gov, CDC, GS1, FoodData Central, cloud
  resource, paid API, secret, browser, container, restaurant, grocery store,
  POS, menu, delivery, kitchen, cold-chain sensor, or production foodservice
  system was called.

Next research slice: hospitality operations, hotel facilities, guest experience, event venues, spa/wellness, and travel service workflows.

## Batch 79 - Hospitality operations, hotel facilities, guest experience, event venues, spa/wellness, and travel service workflows

Completed: `2026-06-10T05:25:12Z`

Research slice: hospitality operations, hotel facilities, guest experience, event venues, spa/wellness, and travel service workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/hospitality-hotel-event-spa-travel-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/hospitality-hotel-event-spa-travel-worker-actions.md`.
- Added `use-cases/hospitality-hotel-event-spa-travel.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Hotel workflows need property, room, accessibility, safety, fee, payment,
  maintenance, water, IAQ, pest, turnover, and guest-impact receipts.
- Guest workflows need purpose, privacy scope, payment separation, complaint,
  incident, custody, health/wellness, and authorized-recipient receipts.
- Event workflows need capacity, egress, accessible seating, assistive
  listening, ticket-fee, weather/security trigger, communication, and approval
  receipts.
- Travel workflows need destination/date scope, source timestamp, carrier policy,
  eligibility, communication status, and privacy receipts.

Current counts:

- CapabilityAction entries: `1921`
- Quarantine items: `378`
- Source registry entries: `1701`

Honest gaps:

- No ADA/DOJ, FEMA/USFA, FTC, PCI, OSHA, EPA, CDC, State Department, DOT, TSA,
  OpenTravel, NIST, ENERGY STAR, NFPA, CPSC, cloud resource, paid API, secret,
  browser, container, hotel PMS, payment system, event ticketing system, spa
  system, travel system, or production hospitality system was called.

Next research slice: consumer services, field service, repair dispatch, appointments, subscriptions, warranties, and returns workflows.

## Batch 80 - Consumer services, field service, repair dispatch, appointments, subscriptions, warranties, and returns workflows

Completed: `2026-06-10T05:33:29Z`

Research slice: consumer services, field service, repair dispatch, appointments, subscriptions, warranties, and returns workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/consumer-fieldservice-repair-subscription-warranty-returns-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/consumer-fieldservice-repair-subscription-warranty-returns-worker-actions.md`.
- Added `use-cases/consumer-fieldservice-repair-subscription-warranty-returns.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Consumer service workflows need customer identity, purpose, consent/contact
  channel, time window, service scope, fee/cancellation caveat, and reviewer
  receipts.
- Field-service workflows need work order, asset, route, qualified technician,
  hazard/PPE/certification, safety control, completion, and customer signoff
  receipts.
- Repair and warranty workflows need diagnosis, estimate, authorization,
  product/serial, proof of purchase, warranty terms, recall status, remedy, and
  privacy receipts.
- Subscription and returns workflows need material terms, recurring charge,
  consent, cancellation path, order/shipment promise, delay notice, refund,
  charge, RMA, and remedy receipts.

Current counts:

- CapabilityAction entries: `1946`
- Quarantine items: `383`
- Source registry entries: `1722`

Honest gaps:

- No FTC, CPSC, NHTSA, EPA, OSHA, FCC, CFPB, USPS, NIST, PCI, cloud resource,
  paid API, secret, browser, container, field service platform, subscription
  billing system, repair system, payment processor, RMA system, or production
  consumer-service system was called.

Next research slice: home services, utilities customer operations, telecom and cable support, broadband installs, smart home, and residential safety workflows.

## Batch 81 - Home services, utilities, telecom, smart-home, and residential safety workflows

Completed: `2026-06-10T05:47:31Z`

Research slice: home services, utilities customer operations, telecom and cable support, broadband installs, smart home, and residential safety workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/home-utilities-telecom-smarthome-residential-safety-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/home-utilities-telecom-smarthome-residential-safety-worker-actions.md`.
- Added `use-cases/home-utilities-telecom-smarthome-residential-safety.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Home-service workflows need service address, scope, estimate, fee,
  cancellation/cooling-off caveat, access window, hazard context, and customer
  authorization receipts.
- Utility workflows need account, service address, outage/meter/bill evidence,
  notice window, payment/credit status, source policy, and communication
  receipts.
- Telecom workflows need identity/auth, CPNI scope, broadband label, service
  address, equipment serial, plan terms, porting authorization, and emergency
  communication receipts.
- Smart-home and residential safety workflows need device identity, owner
  account, firmware/security baseline, recording/privacy status, recall/remedy
  state, hazard/test evidence, and user approval receipts.

Current counts:

- CapabilityAction entries: `1971`
- Quarantine items: `388`
- Source registry entries: `1738`

Honest gaps:

- No FCC, FTC, EPA, DOE, ENERGY STAR, Ready.gov, USFA, CPSC, OSHA, NIST, PCI,
  CFPB, cloud resource, paid API, secret, browser, container, utility, telecom
  provider, broadband provider, contractor platform, smart-home account, payment
  processor, or production residential-safety system was called.

Next research slice: local commerce, marketplace services, classifieds, bookings, memberships, loyalty, and merchant operations workflows.

## Batch 82 - Local commerce, marketplace, bookings, memberships, loyalty, and merchant operations workflows

Completed: `2026-06-10T05:55:56Z`

Research slice: local commerce, marketplace services, classifieds, bookings, memberships, loyalty, and merchant operations workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/local-commerce-marketplace-bookings-memberships-loyalty-merchant-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/local-commerce-marketplace-bookings-memberships-loyalty-merchant-worker-actions.md`.
- Added `use-cases/local-commerce-marketplace-bookings-memberships-loyalty-merchant.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Local-commerce workflows need ownership, location, profile, hours,
  name/address/phone, review, price/fee, availability, disclosure, and
  publication receipts.
- Marketplace and classified workflows need seller identity, listing/category,
  prohibited-item screen, contact channel, buyer/seller message scope, payment
  safety, and approval receipts.
- Booking and event workflows need service/event, slot/capacity, timezone,
  customer, fee/deposit/no-show/refund terms, payment authorization, and
  communication receipts.
- Membership, loyalty, gift-card, POS, refund, dispute, chargeback, and payout
  workflows need member/customer, merchant/location, order/payment, consent,
  terms, balance, evidence, PCI boundary, and reviewer receipts.

Current counts:

- CapabilityAction entries: `1996`
- Quarantine items: `393`
- Source registry entries: `1755`

Honest gaps:

- No Google, Yelp, Schema.org, Square, Stripe, Calendly, Eventbrite, Mailchimp,
  Twilio, Meta, FTC, PCI, NIST, cloud resource, paid API, secret, browser,
  container, marketplace, booking platform, loyalty system, POS, payment
  processor, or production merchant system was called.

Next research slice: small business licensing, local permits, inspections, tax registration, storefront compliance, and economic-development workflows.

## Batch 83 - Small business licensing, permits, tax registration, storefront compliance, and economic-development workflows

Completed: `2026-06-10T06:04:50Z`

Research slice: small business licensing, local permits, inspections, tax registration, storefront compliance, and economic-development workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/small-business-licensing-permits-tax-storefront-economic-development-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/small-business-licensing-permits-tax-storefront-economic-development-worker-actions.md`.
- Added `use-cases/small-business-licensing-permits-tax-storefront-economic-development.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Formation and tax workflows need entity, jurisdiction, owner/responsible
  party, BOI, EIN, tax type, filing cadence, sensitive-data scope, and approval
  receipts.
- Permit and storefront workflows need location, activity/use, jurisdiction,
  permit type, application state, accessibility, occupancy, insurance, and local
  authority caveat receipts.
- Inspection workflows need site, occupancy/use, code/source, violation,
  corrective action, owner, evidence, reinspection, and closure receipts.
- Economic-development workflows need business stage/location, program/source,
  eligibility, geography, deadline, UEI/SAM status, sensitive-data scope, and
  review receipts.

Current counts:

- CapabilityAction entries: `2021`
- Quarantine items: `398`
- Source registry entries: `1775`

Honest gaps:

- No SBA, IRS, FinCEN, USPTO, DOL, OSHA, ADA, Access Board, ICC, NFPA, FDA,
  TTB, Ready.gov, Census, EDA, Grants.gov, SAM.gov, cloud resource, paid API,
  secret, browser, container, tax system, business registry, permitting portal,
  inspection system, grant system, or production storefront system was called.

Next research slice: professional services, agencies, consultants, client intake, proposals, scopes, retainers, and practice operations workflows.

## Batch 84 - Professional services, agencies, consultants, proposals, retainers, and practice operations workflows

Completed: `2026-06-10T06:12:27Z`

Research slice: professional services, agencies, consultants, client intake, proposals, scopes, retainers, and practice operations workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/professional-services-agency-consulting-practice-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/professional-services-agency-consulting-practice-worker-actions.md`.
- Added `use-cases/professional-services-agency-consulting-practice.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Intake and access workflows need identity, consent, party/matter scope,
  conflict status, confidentiality, authorized recipients, and access receipts.
- Proposal and delivery workflows need assumptions, exclusions, deliverables,
  acceptance criteria, timelines, dependencies, change control, signature, and
  approval receipts.
- Billing workflows need client/project, time or line evidence, rate,
  authorization, tax/payment route, retainer balance, and approval receipts.
- Agency, consulting, and practice workflows need claims/disclosures, rights,
  budget caps, source metrics, evidence, peer review, redaction, retention, and
  offboarding receipts.

Current counts:

- CapabilityAction entries: `2046`
- Quarantine items: `403`
- Source registry entries: `1787`

Honest gaps:

- No HubSpot, Salesforce, Clio, Docusign, QuickBooks, Xero, Stripe, Google,
  Microsoft, Slack, Asana, monday.com, Harvest, Toggl, PMI, ABA, Meta, NIST,
  PCI, FTC, ISO, cloud resource, paid API, secret, browser, container, CRM,
  billing system, practice-management system, project-management system, ad
  platform, or production client system was called.

Next research slice: personal services, wellness providers, salons, fitness, coaching, classes, and appointment-based local service workflows.

## Batch 85 - Personal services, wellness, salons, fitness, coaching, classes, and appointment-based service workflows

Completed: `2026-06-10T06:20:23Z`

Research slice: personal services, wellness providers, salons, fitness, coaching, classes, and appointment-based local service workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/personal-services-wellness-salon-fitness-coaching-classes-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/personal-services-wellness-salon-fitness-coaching-classes-worker-actions.md`.
- Added `use-cases/personal-services-wellness-salon-fitness-coaching-classes.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Personal-service workflows need identity, contact consent, sensitive-data
  scope, booking terms, guardian/release state, client-note retention, and
  payment boundary receipts.
- Salon workflows need product labels, SDS/warnings, sanitation logs, provider
  license status, client history, contraindications, consent, and aftercare
  receipts.
- Fitness and class workflows need capacity, attendance, waiver/readiness,
  equipment hazards, accessibility, package/subscription state, and
  cancellation/credit receipts.
- Wellness and coaching workflows need claim substantiation, limitations,
  consent, referral/escalation, session goals, progress scope, and reviewer
  receipts.

Current counts:

- CapabilityAction entries: `2071`
- Quarantine items: `408`
- Source registry entries: `1791`

Honest gaps:

- No Square, Calendly, Stripe, Google, Twilio, Mailchimp, Schema.org, FTC, FDA,
  CDC, OSHA, ADA, Access Board, SBA, CPSC, NIST, PCI, cloud resource, paid API,
  secret, browser, container, appointment platform, salon system, fitness
  system, wellness system, POS, payment processor, or production
  personal-service system was called.

Next research slice: childcare, camps, youth programs, tutoring centers, after-school programs, and family-service workflows.

## Batch 86 - Childcare, camps, youth programs, tutoring, after-school, and family-service workflows

Completed: `2026-06-10T06:38:46Z`

Research slice: childcare, camps, youth programs, tutoring centers, after-school programs, and family-service workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/childcare-camps-youth-tutoring-afterschool-family-services-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/childcare-camps-youth-tutoring-afterschool-family-services-worker-actions.md`.
- Added `use-cases/childcare-camps-youth-tutoring-afterschool-family-services.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Childcare workflows need license, ratio, guardian, pickup, health, attendance,
  incident, meal, safe-sleep, playground, emergency, and notification receipts.
- Camp and youth workflows need roster, permission, transportation, activity,
  water safety, staff/volunteer screening, privacy/media, behavior, bullying,
  field-trip, and escalation receipts.
- Tutoring and after-school workflows need student privacy, guardian consent,
  learning plans, progress, accommodations, pickup, snack/allergy, and family
  notification receipts.
- Family-service workflows need consent, authorized recipient, mandatory
  reporting caveat, case-note retention, source evidence, subsidy eligibility,
  and payment-boundary receipts.

Current counts:

- CapabilityAction entries: `2096`
- Quarantine items: `413`
- Source registry entries: `1806`

Honest gaps:

- No ChildCare.gov, ACF, Head Start, CDC, CPSC, NHTSA, USDA FNS, FTC,
  StopBullying.gov, Child Welfare Information Gateway, Student Privacy/FERPA,
  Square, Stripe, Google Calendar, Twilio, NIST, FEMA, Ready.gov, ADA, Access
  Board, cloud resource, paid API, secret, browser, container, childcare
  system, camp system, youth program system, tutoring system, after-school
  platform, family-service case system, POS, payment processor, or production
  education/family-service system was called.

Next research slice: pet services, veterinary-adjacent care, grooming, boarding, training, and animal welfare workflows.

## Batch 87 - Pet services, veterinary-adjacent care, grooming, boarding, training, and animal welfare workflows

Completed: `2026-06-10T06:46:50Z`

Research slice: pet services, veterinary-adjacent care, grooming, boarding, training, and animal welfare workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/pet-services-veterinary-grooming-boarding-training-animal-welfare-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/pet-services-veterinary-grooming-boarding-training-animal-welfare-worker-actions.md`.
- Added `use-cases/pet-services-veterinary-grooming-boarding-training-animal-welfare.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Pet-service workflows need owner, pet, vaccination, consent, care instruction,
  payment, microchip, and notification receipts.
- Grooming workflows need coat/skin, product label/SDS, species/age caveats,
  restraint/stress, PPE, injury, owner-notice, and welfare receipts.
- Boarding workflows need vaccination eligibility, kennel assignment, cleaning,
  observation, emergency veterinary authority, authorized pickup, and release
  receipts.
- Training, service-animal, travel, and welfare workflows need behavior risk,
  waivers, legal boundaries, travel-source evidence, quarantine, adoption fit,
  foster placement, and approval receipts.

Current counts:

- CapabilityAction entries: `2121`
- Quarantine items: `418`
- Source registry entries: `1823`

Honest gaps:

- No CDC, USDA APHIS, FDA, AVMA, ADA, DOT, EPA, Square, Stripe, Google
  Calendar, Twilio, NIST, OSHA, FEMA, Ready.gov, cloud resource, paid API,
  secret, browser, container, pet-service system, grooming system, boarding
  system, training system, shelter/rescue system, veterinary system, POS,
  payment processor, or production animal-care system was called.

Next research slice: automotive services, repair shops, dealerships, fleet maintenance, inspection, and roadside workflows.

## Batch 88 - Automotive services, repair shops, dealerships, fleet maintenance, inspection, and roadside workflows

Completed: `2026-06-10T06:55:08Z`

Research slice: automotive services, repair shops, dealerships, fleet maintenance, inspection, and roadside workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/automotive-repair-dealership-fleet-inspection-roadside-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/automotive-repair-dealership-fleet-inspection-roadside-worker-actions.md`.
- Added `use-cases/automotive-repair-dealership-fleet-inspection-roadside.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Automotive service workflows need VIN, mileage, recall, estimate,
  authorization, fee, warranty, privacy, and release receipts.
- Repair-shop workflows need technician, vehicle state, high-voltage,
  lockout/tagout, tire, refrigerant, SDS/PPE, disposal, and road-test receipts.
- Dealership workflows need Buyers Guide, odometer/title, price, fee, trade-in,
  finance, adverse-action, test-drive, and privacy receipts.
- Fleet and roadside workflows need PM, DVIR, periodic inspection, defect
  repair, EV charging, emissions, location, ETA, dispatch, and completion
  receipts.

Current counts:

- CapabilityAction entries: `2146`
- Quarantine items: `423`
- Source registry entries: `1833`

Honest gaps:

- No NHTSA, FMCSA, eCFR, EPA, OSHA, FTC, CFPB, Square, Stripe, Twilio, Google
  Calendar, NIST, NREL, Ready.gov, cloud resource, paid API, secret, browser,
  container, automotive service system, repair shop system, dealership system,
  fleet system, inspection platform, roadside dispatch system, POS, payment
  processor, or production vehicle system was called.

Next research slice: parking, mobility hubs, car wash, fueling, EV charging, tolling, and curbside service workflows.

## Batch 89 - Parking, mobility hubs, car wash, fueling, EV charging, tolling, and curbside service workflows

Completed: `2026-06-10T07:03:30Z`

Research slice: parking, mobility hubs, car wash, fueling, EV charging, tolling, and curbside service workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/parking-mobility-carwash-fueling-evcharging-tolling-curbside-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/parking-mobility-carwash-fueling-evcharging-tolling-curbside-worker-actions.md`.
- Added `use-cases/parking-mobility-carwash-fueling-evcharging-tolling-curbside.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Parking workflows need facility, vehicle/plate, permit/session, rate, fee,
  access, citation, appeal, accessibility, incident, and subscription receipts.
- Mobility and curbside workflows need operator, asset, station, policy, route,
  accessibility, feed freshness, right-of-way, location, and privacy receipts.
- Car wash and fueling workflows need vehicle/customer, claim, SDS/PPE,
  wastewater/stormwater, tank, spill, delivery, payment, and dispute receipts.
- EV charging and tolling workflows need station/session/CDR, tariff, idle fee,
  accessibility, payment, roaming, invoice, transponder/plate, appeal, and
  notice receipts.

Current counts:

- CapabilityAction entries: `2171`
- Quarantine items: `428`
- Source registry entries: `1838`

Honest gaps:

- No APDS, OMF, GBFS, TOMP, OCPP, OCPI, Access Board, FHWA, NREL, EPA, OSHA,
  FTC, PCI, Stripe, Square, Google Maps, Twilio, ADA, NIST, cloud resource,
  paid API, secret, browser, container, parking system, mobility platform, car
  wash system, fueling system, EV charging network, tolling system, curbside
  platform, POS, payment processor, or production mobility system was called.

Next research slice: laundry, dry cleaning, textile services, uniforms, lockers, and local pickup-delivery workflows.

## Batch 90 - Laundry, dry cleaning, textile services, uniforms, lockers, and local pickup-delivery workflows

Completed: `2026-06-10T07:12:42Z`

Research slice: laundry, dry cleaning, textile services, uniforms, lockers, and local pickup-delivery workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/laundry-drycleaning-textile-uniform-locker-pickupdelivery-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/laundry-drycleaning-textile-uniform-locker-pickupdelivery-worker-actions.md`.
- Added `use-cases/laundry-drycleaning-textile-uniform-locker-pickupdelivery.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Laundry and dry-cleaning workflows need customer, item, care-label, condition,
  chemical, solvent, SDS/PPE, consent, price, claim, and refund receipts.
- Textile and healthcare linen workflows need infection-control, biohazard,
  chain-of-custody, inventory, repair, and privacy receipts.
- Uniform workflows need employee/customer, item ID, size/fit, role, PPE/care
  limits, contamination, retirement, issue/return, and approval receipts.
- Locker and pickup-delivery workflows need access-token, expiration, address
  scope, route, proof, driver handoff, authorized recipient, and privacy
  receipts.

Current counts:

- CapabilityAction entries: `2196`
- Quarantine items: `433`
- Source registry entries: `1844`

Honest gaps:

- No FTC, CPSC, CDC, OSHA, EPA, eCFR, Square, Stripe, PCI, Google Routes,
  Twilio, NIST, ADA, Access Board, GS1, USPS, cloud resource, paid API,
  secret, browser, container, laundry system, dry-cleaning system, textile
  plant, uniform platform, smart locker system, delivery platform, POS, payment
  processor, or production garment/textile system was called.

Next research slice: personal storage, self-storage, moving services, packing, relocation, and local logistics workflows.

## Batch 91 - Personal storage, self-storage, moving services, packing, relocation, and local logistics workflows

Completed: `2026-06-10T07:21:15Z`

Research slice: personal storage, self-storage, moving services, packing, relocation, and local logistics workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/selfstorage-moving-packing-relocation-local-logistics-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/selfstorage-moving-packing-relocation-local-logistics-worker-actions.md`.
- Added `use-cases/selfstorage-moving-packing-relocation-local-logistics.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Self-storage workflows need tenant, unit, terms, gate/access, prohibited item,
  billing, notice, lock-cut, insurance, fire/life-safety, and claim receipts.
- Moving workflows need mover registration, estimate, bill of lading, inventory,
  valuation, high-value item, route, delivery window, storage-in-transit, and
  damage/loss receipts.
- Packing workflows need item IDs, boxes, labels, photos, fragile/hazmat
  caveats, custody events, and customer acknowledgement receipts.
- Relocation and local logistics workflows need address authorization,
  accommodation, route, driver, access instruction, proof, recipient, and
  privacy receipts.

Current counts:

- CapabilityAction entries: `2221`
- Quarantine items: `438`
- Source registry entries: `1852`

Honest gaps:

- No Self Storage Association, FMCSA, USPS, OSHA, EPA, FEMA, Ready.gov, NFPA,
  ADA, Access Board, FTC, CFPB, Stripe, PCI, Square, Google Routes, Twilio,
  NIST, GS1, cloud resource, paid API, secret, browser, container,
  self-storage system, mover platform, packing system, relocation system, local
  logistics system, POS, payment processor, or production moving/storage system
  was called.

Next research slice: home organization, junk removal, donation pickup, recycling, resale, and circular-commerce workflows.

## Batch 92 - Home organization, junk removal, donation pickup, recycling, resale, and circular-commerce workflows

Completed: `2026-06-10T07:32:49Z`

Research slice: home organization, junk removal, donation pickup, recycling, resale, and circular-commerce workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/home-organization-junk-removal-donation-recycling-resale-circular-commerce-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/home-organization-junk-removal-donation-recycling-resale-circular-commerce-worker-actions.md`.
- Added `use-cases/home-organization-junk-removal-donation-recycling-resale-circular-commerce.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Home organization workflows need authorization, item categories,
  sensitive-data screens, hazardous-item caveats, destination, and safety-path
  receipts.
- Junk removal workflows need quote, route, labor-safety, refrigerant,
  construction-debris, mattress/pest, e-waste/privacy, and disposal receipts.
- Donation workflows need charity eligibility, donor acknowledgement, item
  condition, tax-document caveat, route handoff, and communication receipts.
- Recycling, resale, and circular-commerce workflows need material stream,
  contamination, battery/e-waste, recall, condition disclosure, payment/refund,
  pickup safety, repair provenance, and impact diversion receipts.

Current counts:

- CapabilityAction entries: `2246`
- Quarantine items: `443`
- Source registry entries: `1860`

Honest gaps:

- No EPA, CPSC, IRS, FTC, OSHA, CDC, Stripe, Square, Twilio, Google Routes,
  NIST, GS1, PCI, cloud resource, paid API, secret, browser, container, home
  organization system, junk removal platform, donation platform, recycling
  facility, resale marketplace, POS, payment processor, messaging system, route
  system, or production circular-commerce system was called.

Next research slice: micro-retail, kiosks, vending, pop-ups, farmers markets, and temporary commerce workflows.

## Batch 93 - Micro-retail, kiosks, vending, pop-ups, farmers markets, and temporary commerce workflows

Completed: `2026-06-10T07:41:08Z`

Research slice: micro-retail, kiosks, vending, pop-ups, farmers markets, and temporary commerce workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/microretail-kiosks-vending-popups-farmersmarkets-temporary-commerce-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/microretail-kiosks-vending-popups-farmersmarkets-temporary-commerce-worker-actions.md`.
- Added `use-cases/microretail-kiosks-vending-popups-farmersmarkets-temporary-commerce.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Micro-retail workflows need permit, location, price/fee, POS, cash drawer,
  sales tax, payment, inventory, and receipt archives.
- Kiosk and vending workflows need accessibility, privacy, device-health,
  offline-order, label, allergen, temperature, recall, refund, and restock
  receipts.
- Pop-up and temporary food workflows need event permit, site plan, sanitation,
  power/fire/weather, heat, emergency, tax reporting, and cleanup receipts.
- Farmers market and temporary multivendor workflows need vendor application,
  stall assignment, SNAP/EBT authorization, eligible item, produce origin,
  sample/allergen, organic claim, settlement, payout, and dispute receipts.

Current counts:

- CapabilityAction entries: `2271`
- Quarantine items: `448`
- Source registry entries: `1869`

Honest gaps:

- No USDA, FDA, IRS, eCFR, FTC, SBA, OSHA, ADA, Access Board, NFPA, CDC,
  Stripe, Square, Twilio, Google Routes, NIST, GS1, PCI, cloud resource, paid
  API, secret, browser, container, POS, kiosk, vending machine, farmers market
  system, SNAP/EBT system, food booth system, payment processor, route system,
  or production temporary-commerce system was called.

Next research slice: creator merch, print-on-demand, drops, limited editions, digital collectibles, and fan commerce workflows.

## Batch 94 - Creator merch, print-on-demand, drops, limited editions, digital collectibles, and fan commerce workflows

Completed: `2026-06-10T07:49:02Z`

Research slice: creator merch, print-on-demand, drops, limited editions, digital collectibles, and fan commerce workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/creator-merch-print-on-demand-drops-limited-editions-digital-collectibles-fan-commerce-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/creator-merch-print-on-demand-drops-limited-editions-digital-collectibles-fan-commerce-worker-actions.md`.
- Added `use-cases/creator-merch-print-on-demand-drops-limited-editions-digital-collectibles-fan-commerce.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Creator merch workflows need IP, trademark, endorsement, review/testimonial,
  product-page accessibility, fan-data consent, and marketing disclosure
  receipts.
- Print-on-demand workflows need artwork preflight, variant catalog, production
  routing, quality evidence, reprint/refund, fulfillment, and delay-notice
  receipts.
- Drops and limited editions need queue, inventory allocation, presale delivery,
  anti-bot/fraud, scarcity claim, edition numbering, authenticity, provenance,
  and secondary resale receipts.
- Digital collectibles and fan commerce need metadata rights, wallet/payment,
  tax/digital-asset, royalty/payout, token-gated entitlement, reveal/rarity,
  membership, discount, return, and dispute receipts.

Current counts:

- CapabilityAction entries: `2296`
- Quarantine items: `453`
- Source registry entries: `1879`

Honest gaps:

- No Copyright Office, USPTO, FTC, IRS, SEC, W3C, Shopify, Stripe, Square,
  Twilio, NIST, GS1, USPS, CPSC, PCI, cloud resource, paid API, secret,
  browser, container, merch store, print-on-demand vendor, drop platform,
  marketplace, wallet, token contract, payment processor, fulfillment system,
  messaging system, or production fan-commerce system was called.

Next research slice: live events, ticketing, venues, fan meetups, concessions, and event operations workflows.

## Batch 95 - Live events, ticketing, venues, fan meetups, concessions, and event operations workflows

Completed: `2026-06-10T07:59:17Z`

Research slice: live events, ticketing, venues, fan meetups, concessions, and event operations workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/live-events-ticketing-venues-fan-meetups-concessions-event-operations-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/live-events-ticketing-venues-fan-meetups-concessions-event-operations-worker-actions.md`.
- Added `use-cases/live-events-ticketing-venues-fan-meetups-concessions-event-operations.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Live event workflows need permit, site plan, capacity, egress, weather, power,
  emergency, staffing, accessibility, accommodation, and communication receipts.
- Ticketing workflows need price/fee, seat inventory, accessible-seat,
  refund/exchange, presale/waitlist, payment, fraud, and dispute receipts.
- Venue and fan meetup workflows need entry policy, incident, lost-found,
  credential, VIP check-in, photo release, guardian consent, harassment, and
  safety-escalation receipts.
- Concessions and event operations need allergen, temperature, POS refund,
  load-in/out, settlement, tax, payout, and reconciliation receipts.

Current counts:

- CapabilityAction entries: `2321`
- Quarantine items: `458`
- Source registry entries: `1884`

Honest gaps:

- No ADA, Access Board, FEMA, Ready.gov, OSHA, NFPA, SBA, FTC, IRS, FDA, CDC,
  Stripe, Square, Google Routes, Twilio, NIST, GS1, PCI, cloud resource, paid
  API, secret, browser, container, ticketing platform, venue system,
  access-control system, concession system, payment processor, route system,
  messaging system, or production event-operations system was called.

Next research slice: fitness studios, gyms, memberships, classes, personal training, and wellness events workflows.

## Batch 96 - Fitness studios, gyms, memberships, classes, personal training, and wellness events workflows

Completed: `2026-06-10T08:06:56Z`

Research slice: fitness studios, gyms, memberships, classes, personal training, and wellness events workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/fitness-studios-gyms-memberships-classes-personal-training-wellness-events-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/fitness-studios-gyms-memberships-classes-personal-training-wellness-events-worker-actions.md`.
- Added `use-cases/fitness-studios-gyms-memberships-classes-personal-training-wellness-events.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Fitness facilities need accessibility, equipment, recall, cleaning,
  disinfectant, emergency, incident, heat, weather, pool/sauna, capacity, and
  safety receipts.
- Gym and membership workflows need entitlement, check-in, guardian, privacy,
  recurring billing, cancellation, refund, fee, waiver, chargeback, and revenue
  receipts.
- Class and personal training workflows need schedule, waitlist, attendance,
  instructor, readiness, goal, progress, injury, referral, messaging consent,
  and privacy receipts.
- Wellness event workflows need health-claim, supplement, endorsement,
  testimonial, substantiation, member media, and reviewer receipts.

Current counts:

- CapabilityAction entries: `2346`
- Quarantine items: `463`
- Source registry entries: `1889`

Honest gaps:

- No ODPHP, CDC, FDA, ADA, Access Board, NFPA, OSHA, Ready.gov, FTC, IRS,
  Stripe, Square, Twilio, NIST, PCI, CPSC, cloud resource, paid API, secret,
  browser, container, fitness studio, gym access system, booking system,
  personal training system, membership billing system, pool/aquatics system,
  payment processor, messaging system, or production wellness system was
  called.

Next research slice: beauty salons, spas, medspas, aesthetics, booking, retail, and treatment workflows.

## Batch 97 - Beauty salons, spas, medspas, aesthetics, booking, retail, and treatment workflows

Completed: `2026-06-10T08:14:43Z`

Research slice: beauty salons, spas, medspas, aesthetics, booking, retail, and treatment workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/beauty-salons-spas-medspas-aesthetics-booking-retail-treatment-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/beauty-salons-spas-medspas-aesthetics-booking-retail-treatment-worker-actions.md`.
- Added `use-cases/beauty-salons-spas-medspas-aesthetics-booking-retail-treatment.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Beauty workflows need client consent, privacy, cosmetic label, allergy,
  photo/testimonial, recurring package, fee, and message-consent receipts.
- Salon workflows need booking, no-show, provider scope, sanitation, tool,
  chemical/SDS, PPE, minor guardian, and refund receipts.
- Spa workflows need treatment intake, contraindication, water sanitation,
  bodywork boundary, package/gift card, retail, commission, and payment
  receipts.
- Medspa and aesthetics workflows need provider scope, device/product source,
  consent, bloodborne/infection control, PPE, aftercare, adverse-event,
  health-claim, before/after, and reviewer receipts.

Current counts:

- CapabilityAction entries: `2371`
- Quarantine items: `468`
- Source registry entries: `1894`

Honest gaps:

- No FDA, FTC, OSHA, CDC, ADA, Access Board, Square, Stripe, Twilio, NIST, PCI,
  CPSC, cloud resource, paid API, secret, browser, container, salon system, spa
  system, medspa system, booking system, treatment system, payment processor,
  messaging system, retail system, device, product, or production aesthetics
  system was called.

Next research slice: home health, elder care, caregiving, care coordination, and patient-family support workflows.

## Batch 98 - Home health, elder care, caregiving, care coordination, and patient-family support workflows

Completed: `2026-06-10T08:25:27Z`

Research slice: home health, elder care, caregiving, care coordination, and patient-family support workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/home-health-elder-care-caregiving-care-coordination-patient-family-support-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/home-health-elder-care-caregiving-care-coordination-patient-family-support-worker-actions.md`.
- Added `use-cases/home-health-elder-care-caregiving-care-coordination-patient-family-support.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Home health workflows need eligibility, provider order, care-plan, visit,
  clinical note, medication, coverage, supply, worker-safety, and HIPAA receipts.
- Elder care workflows need fall-risk, safeguarding, advance-care, cognitive
  risk, wandering, caregiver/family, privacy, and human-review receipts.
- Caregiving workflows need referral, respite, task handoff, training, hygiene,
  meal, communication, and authorization receipts.
- Care coordination and patient-family workflows need appointment, transport,
  discharge, record access, medication pickup, monitoring alert, family update,
  portal access, crisis, goals-of-care, billing, and coverage receipts.

Current counts:

- CapabilityAction entries: `2396`
- Quarantine items: `473`
- Source registry entries: `1909`

Honest gaps:

- No Medicare, HHS, ACL, CDC, MedlinePlus, OSHA, AHRQ, CMS, SAMHSA, FCC,
  Twilio, Google Routes, NIST, Stripe, Square, cloud resource, paid API, secret,
  browser, container, EHR, home health agency, caregiver portal, remote
  monitoring system, medication system, billing system, route system, messaging
  system, or production care-coordination system was called.

Next research slice: mental health, therapy, coaching, peer support, crisis routing, and behavioral-care workflows.

## Batch 99 - Mental health, therapy, coaching, peer support, crisis routing, and behavioral-care workflows

Completed: `2026-06-10T08:33:57Z`

Research slice: mental health, therapy, coaching, peer support, crisis routing, and behavioral-care workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/mental-health-therapy-coaching-peer-support-crisis-routing-behavioral-care-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/mental-health-therapy-coaching-peer-support-crisis-routing-behavioral-care-worker-actions.md`.
- Added `use-cases/mental-health-therapy-coaching-peer-support-crisis-routing-behavioral-care.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Mental-health and therapy workflows need consent, non-diagnostic caveats,
  provider review, record-scope boundaries, HIPAA privacy/security, coverage,
  messaging, and escalation receipts.
- Coaching workflows need non-clinical scope, claims substantiation, testimonial
  release, subscription/cancellation, refund, privacy, and marketing-review
  receipts.
- Peer-support workflows need consent, peer/lived-experience boundaries,
  confidentiality, recovery-resource, supervisor, and escalation receipts.
- Crisis-routing workflows need 988/911 boundary, imminent-risk caveat,
  human-review owner, safety-plan handoff, Part 2
  confidentiality, and routing receipts.

Current counts:

- CapabilityAction entries: `2421`
- Quarantine items: `478`
- Source registry entries: `1920`

Honest gaps:

- No SAMHSA, HHS, FCC, Medicare, NIMH, CDC, FTC, Twilio, NIST, Stripe, Square,
  cloud resource, paid API, secret, browser, container, EHR, therapy practice
  system, telehealth platform, crisis line, peer support system, coaching
  platform, payment system, messaging system, or production behavioral-care
  system was called.

Next research slice: community social services, shelters, benefits navigation, case management, and resource referral workflows.

## Batch 100 - Community social services, shelters, benefits navigation, case management, and resource referral workflows

Completed: `2026-06-10T08:41:31Z`

Research slice: community social services, shelters, benefits navigation, case management, and resource referral workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/community-social-services-shelters-benefits-case-management-resource-referral-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/community-social-services-shelters-benefits-case-management-resource-referral-worker-actions.md`.
- Added `use-cases/community-social-services-shelters-benefits-case-management-resource-referral.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Community-service workflows need consent, data-scope, household, income,
  housing, health, location, referral, and privacy receipts.
- Shelter and homelessness workflows need coordinated-entry, HMIS, safety,
  safe-contact, confidential-location, household, eligibility, and human-review
  receipts.
- Benefits navigation workflows need official program source, state/local
  caveats, document checklists, household facts, privacy boundaries, and review
  receipts.
- Case-management and resource-referral workflows need warm-handoff,
  closed-loop status, source timestamp, provider, follow-up, and client consent
  receipts.

Current counts:

- CapabilityAction entries: `2446`
- Quarantine items: `483`
- Source registry entries: `1940`

Honest gaps:

- No USA.gov, Benefits.gov, HUD, USDA, Medicaid, SSA, VA, FEMA, IRS, ACF,
  SAMHSA, 211, HHS, NIST, Twilio, cloud resource, paid API, secret, browser,
  container, HMIS, shelter management system, benefits eligibility system,
  case-management system, resource directory, payment system, messaging system,
  or production social-services system was called.

Next research slice: public health outreach, immunization, screening, community clinics, and prevention workflows.

## Batch 101 - Public health outreach, immunization, screening, community clinics, and prevention workflows

Completed: `2026-06-10T08:48:22Z`

Research slice: public health outreach, immunization, screening, community clinics, and prevention workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/public-health-immunization-screening-community-clinics-prevention-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/public-health-immunization-screening-community-clinics-prevention-worker-actions.md`.
- Added `use-cases/public-health-immunization-screening-community-clinics-prevention.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Public-health outreach workflows need source, consent, language-access,
  opt-out, privacy, and accessibility receipts.
- Immunization workflows need CDC schedule, VIS, consent, roster, vaccine
  location, lot/storage, reminder, and reviewer receipts.
- Screening workflows need non-diagnostic caveats, clinic handoffs, result
  boundaries, confidential contact, privacy, and follow-up receipts.
- Community clinic and prevention workflows need HRSA source, service area,
  sliding-fee, uninsured intake, mobile-clinic, 340B/program-boundary, and
  sensitive prevention referral receipts.

Current counts:

- CapabilityAction entries: `2471`
- Quarantine items: `488`
- Source registry entries: `1960`

Honest gaps:

- No CDC, Vaccines.gov, HRSA, HHS, NIST, Twilio, cloud resource, paid API,
  secret, browser, container, immunization registry, EHR, lab system, community
  clinic system, vaccine inventory system, public health outreach platform,
  payment system, messaging system, or production prevention system was called.

Next research slice: pharmacy, medication access, prescriptions, prior authorization, and adherence workflows.

## Batch 102 - Pharmacy, medication access, prescriptions, prior authorization, and adherence workflows

Completed: `2026-06-10T08:55:55Z`

Research slice: pharmacy, medication access, prescriptions, prior authorization, and adherence workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/pharmacy-medication-access-prescriptions-prior-authorization-adherence-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/pharmacy-medication-access-prescriptions-prior-authorization-adherence-worker-actions.md`.
- Added `use-cases/pharmacy-medication-access-prescriptions-prior-authorization-adherence.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Pharmacy workflows need prescription, patient identity, NDC, label, RxNorm,
  pharmacist-review, privacy, and safety receipts.
- Medication-access workflows need coverage, prior-auth, appeal, Part D,
  Medicaid, 340B, Extra Help, document-scope, and payer-source receipts.
- Prescription workflows need refill, renewal, transfer, controlled-substance,
  generic substitution, prescriber/pharmacist owner, and authorization receipts.
- Adherence workflows need opt-in messaging, no-sensitive-content boundaries,
  missed-dose caveats, escalation owner, and source-backed follow-up receipts.

Current counts:

- CapabilityAction entries: `2496`
- Quarantine items: `493`
- Source registry entries: `1978`

Honest gaps:

- No FDA, DailyMed, NLM, MedlinePlus, DEA, CDC, Medicare, Medicaid,
  HealthCare.gov, HRSA, HHS, NIST, Twilio, cloud resource, paid API, secret,
  browser, container, pharmacy management system, e-prescribing network, claims
  switch, payer portal, EHR, drug inventory system, messaging system, or
  production medication-access system was called.

Next research slice: laboratory diagnostics, imaging, clinical orders, results, referrals, and care operations workflows.

## Batch 103 - Laboratory diagnostics, imaging, clinical orders, results, referrals, and care operations workflows

Completed: `2026-06-10T09:02:57Z`

Research slice: laboratory diagnostics, imaging, clinical orders, results, referrals, and care operations workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/laboratory-diagnostics-imaging-clinical-orders-results-referrals-care-ops-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/laboratory-diagnostics-imaging-clinical-orders-results-referrals-care-ops-worker-actions.md`.
- Added `use-cases/laboratory-diagnostics-imaging-clinical-orders-results-referrals-care-ops.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Laboratory workflows need order, specimen, accession, CLIA/QC, critical-value,
  reference-range, sendout, patient-access, and privacy receipts.
- Imaging workflows need appropriateness, prior authorization, safety screens,
  contrast/radiation/MRI caveats, incidental finding, and image-release receipts.
- Clinical order workflows need ordering-provider identity, protocol/version,
  downstream impact, patient instruction, security, and notice receipts.
- Results and referral workflows need abnormal-result follow-up, correction,
  FHIR exchange, record scope, specialist handoff, closed-loop status, care-gap,
  and patient communication receipts.

Current counts:

- CapabilityAction entries: `2521`
- Quarantine items: `498`
- Source registry entries: `1993`

Honest gaps:

- No CMS, Medicare, MedlinePlus, CDC, LOINC, HL7, ONC, FDA, ACR, RadiologyInfo,
  HealthCare.gov, HHS, OSHA, NIST, Twilio, cloud resource, paid API, secret,
  browser, container, LIMS, LIS, RIS, PACS, EHR, imaging scheduler, lab
  instrument, payer portal, referral network, messaging system, or production
  care-operations system was called.

Next research slice: dental, oral health, orthodontics, benefits, treatment plans, and recall workflows.

## Batch 104 - Dental, oral health, orthodontics, benefits, treatment plans, and recall workflows

Completed: `2026-06-10T09:14:24Z`

Research slice: dental, oral health, orthodontics, benefits, treatment plans, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/dental-oral-health-orthodontics-benefits-treatment-plans-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/dental-oral-health-orthodontics-benefits-treatment-plans-recall-worker-actions.md`.
- Added `use-cases/dental-oral-health-orthodontics-benefits-treatment-plans-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Dental workflows need intake, consent, radiograph, infection-control,
  restorative, material-risk, referral, emergency, preestimate, and clinician
  review receipts.
- Oral-health workflows need prevention, sealant/fluoride, periodontal,
  oral-cancer, pregnancy, tobacco, source, plain-language, referral, and
  follow-up receipts.
- Orthodontic workflows need consult records, consent, appliance milestone,
  retainer recall, progress-photo privacy, device, and reviewer receipts.
- Dental benefits and recall workflows need payer/source, plan/service scope,
  estimate, financial consent, authorized-recipient, opt-out, no-sensitive-copy,
  appointment, and message receipts.

Current counts:

- CapabilityAction entries: `2546`
- Quarantine items: `503`
- Source registry entries: `2009`

Honest gaps:

- No CDC, NIDCR, FDA, MedlinePlus, Medicaid, Medicare, HealthCare.gov, OSHA,
  HHS, NIST, Twilio, cloud resource, paid API, secret, browser, container,
  dental practice-management system, EHR, imaging system, payer portal,
  benefits platform, messaging system, orthodontic lab, financing portal, or
  production dental/oral-health system was called.

Next research slice: vision, optometry, ophthalmology, eye exams, eyewear, benefits, and recall workflows.

## Batch 105 - Vision, optometry, ophthalmology, eye exams, eyewear, benefits, and recall workflows

Completed: `2026-06-10T09:22:03Z`

Research slice: vision, optometry, ophthalmology, eye exams, eyewear, benefits, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/vision-optometry-ophthalmology-eye-exams-eyewear-benefits-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/vision-optometry-ophthalmology-eye-exams-eyewear-benefits-recall-worker-actions.md`.
- Added `use-cases/vision-optometry-ophthalmology-eye-exams-eyewear-benefits-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Vision workflows need intake, screening, exam, prescription, eyewear, contact
  lens, medical-device, condition, referral, and clinician review receipts.
- Ophthalmology workflows need dilation, retinal/teleophthalmology image,
  surgery prior authorization, postop, release, security, exchange, and privacy
  receipts.
- Benefits and eyewear workflows need payer/source, plan/service scope,
  prescription verification, order state, coverage caveat, financial consent,
  and receipt.
- Recall workflows need due status, authorized recipient, opt-out,
  no-sensitive-copy, appointment scope, and message receipts.

Current counts:

- CapabilityAction entries: `2571`
- Quarantine items: `508`
- Source registry entries: `2029`

Honest gaps:

- No CDC, NEI, FDA, FTC, MedlinePlus, Medicaid, Medicare, HealthCare.gov, CMS,
  OSHA, HHS, NIST, Twilio, HL7, cloud resource, paid API, secret, browser,
  container, optometry practice-management system, EHR, imaging system, payer
  portal, benefits platform, eyewear lab, contact lens seller, messaging
  system, or production vision/ophthalmology system was called.

Next research slice: audiology, hearing aids, ENT referrals, hearing benefits, and recall workflows.

## Batch 106 - Audiology, hearing aids, ENT referrals, hearing benefits, and recall workflows

Completed: `2026-06-10T09:29:18Z`

Research slice: audiology, hearing aids, ENT referrals, hearing benefits, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/audiology-hearing-aids-ent-referrals-hearing-benefits-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/audiology-hearing-aids-ent-referrals-hearing-benefits-recall-worker-actions.md`.
- Added `use-cases/audiology-hearing-aids-ent-referrals-hearing-benefits-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Audiology workflows need intake, screening, audiogram, test scope,
  interpretation, referral, noise exposure, pediatric, urgent triage, and
  clinician review receipts.
- Hearing-aid workflows need device/source, OTC eligibility, red-flag review,
  fitting, orientation, adjustment, repair, supplies, and patient education
  receipts.
- Cochlear and ENT workflows need implanted-device caveats, specialist review,
  mapping, balance/dizziness symptom scope, record-sharing, and referral
  receipts.
- Benefits and recall workflows need payer/source, plan/service scope, device
  coverage caveat, financial consent, authorized-recipient, opt-out,
  no-sensitive-copy, appointment, and message receipts.

Current counts:

- CapabilityAction entries: `2596`
- Quarantine items: `513`
- Source registry entries: `2049`

Honest gaps:

- No NIDCD, FDA, CDC, NIOSH, OSHA, MedlinePlus, Medicare, Medicaid,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, audiology practice-management system, EHR, audiometer, hearing-aid
  programming system, device vendor, payer portal, benefits platform, messaging
  system, cochlear implant clinic, ENT practice, or production hearing-care
  system was called.

Next research slice: durable medical equipment, prosthetics, orthotics, mobility aids, benefits, repair, and recall workflows.

## Batch 107 - Durable medical equipment, prosthetics, orthotics, mobility aids, benefits, repair, and recall workflows

Completed: `2026-06-10T09:36:55Z`

Research slice: durable medical equipment, prosthetics, orthotics, mobility aids, benefits, repair, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/durable-medical-equipment-prosthetics-orthotics-mobility-aids-benefits-repair-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/durable-medical-equipment-prosthetics-orthotics-mobility-aids-benefits-repair-recall-worker-actions.md`.
- Added `use-cases/durable-medical-equipment-prosthetics-orthotics-mobility-aids-benefits-repair-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- DME workflows need order, medical necessity, documentation, supplier,
  delivery, setup, safety, rental, repair, recall, and privacy receipts.
- Prosthetic workflows need functional goals, prosthetist review, fit/delivery,
  repair/replacement, device identity, and benefit receipts.
- Orthotic and mobility workflows need diagnosis/function scope, fitting,
  prescriber/certifier scope, home-use, safety, and clinician review receipts.
- Benefits and recall workflows need payer/source, device/service scope,
  supplier documentation, financial consent, authorized-recipient, opt-out,
  no-sensitive-copy, and message receipts.

Current counts:

- CapabilityAction entries: `2621`
- Quarantine items: `518`
- Source registry entries: `2064`

Honest gaps:

- No Medicare, Medicaid, HealthCare.gov, FDA, MedlinePlus, HHS, NIST, Twilio,
  cloud resource, paid API, secret, browser, container, DME supplier system,
  EHR, prosthetics lab, orthotics lab, payer portal, benefits platform, device
  recall feed, logistics system, messaging system, or production
  DME/prosthetics/orthotics/mobility system was called.

Next research slice: home infusion, oxygen, respiratory therapy, sleep therapy, supplies, benefits, and recall workflows.

## Batch 108 - Home infusion, oxygen, respiratory therapy, sleep therapy, supplies, benefits, and recall workflows

Completed: `2026-06-10T09:43:56Z`

Research slice: home infusion, oxygen, respiratory therapy, sleep therapy, supplies, benefits, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/home-infusion-oxygen-respiratory-therapy-sleep-therapy-supplies-benefits-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/home-infusion-oxygen-respiratory-therapy-sleep-therapy-supplies-benefits-recall-worker-actions.md`.
- Added `use-cases/home-infusion-oxygen-respiratory-therapy-sleep-therapy-supplies-benefits-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Home-infusion workflows need therapy order, drug/supply, access-device,
  nursing visit, delivery, adverse-event, and privacy receipts.
- Oxygen and respiratory workflows need prescription, medical necessity, setup,
  safety, caregiver instruction, device, monitoring, emergency, and clinician
  review receipts.
- Sleep-therapy workflows need device, mask/supply, adherence, referral, recall,
  payer, and messaging receipts.
- Benefits and recall workflows need payer/source, device/service/supply scope,
  supplier documentation, financial consent, authorized-recipient, opt-out,
  no-sensitive-copy, and message receipts.

Current counts:

- CapabilityAction entries: `2646`
- Quarantine items: `523`
- Source registry entries: `2076`

Honest gaps:

- No CMS, Medicare, Medicaid, HealthCare.gov, FDA, CDC, MedlinePlus, HHS, NIST,
  Twilio, cloud resource, paid API, secret, browser, container, home-infusion
  pharmacy, respiratory DME supplier, EHR, oxygen supplier, ventilator
  monitoring system, PAP adherence system, payer portal, benefits platform,
  medical-device recall feed, logistics system, messaging system, or production
  respiratory/home-infusion system was called.

Next research slice: wound care, ostomy, incontinence, skin integrity, supplies, benefits, and recall workflows.

## Batch 109 - Wound care, ostomy, incontinence, skin integrity, supplies, benefits, and recall workflows

Completed: `2026-06-10T09:50:40Z`

Research slice: wound care, ostomy, incontinence, skin integrity, supplies, benefits, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/wound-care-ostomy-incontinence-skin-integrity-supplies-benefits-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/wound-care-ostomy-incontinence-skin-integrity-supplies-benefits-recall-worker-actions.md`.
- Added `use-cases/wound-care-ostomy-incontinence-skin-integrity-supplies-benefits-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Wound workflows need assessment, measurement, photo, dressing, device therapy,
  infection, referral, home-health, supply, and clinician review receipts.
- Ostomy workflows need education, pouching fit, peristomal skin, leakage,
  supply schedule, privacy, and escalation receipts.
- Incontinence and skin-integrity workflows need sensitive intake, device/supply,
  moisture, pressure-risk, repositioning, barrier-product, caregiver, and
  privacy receipts.
- Benefits and recall workflows need payer/source, wound/supply/device scope,
  supplier documentation, financial consent, authorized-recipient, opt-out,
  no-sensitive-copy, and message receipts.

Current counts:

- CapabilityAction entries: `2671`
- Quarantine items: `528`
- Source registry entries: `2086`

Honest gaps:

- No Medicare, Medicaid, HealthCare.gov, FDA, MedlinePlus, CDC, HHS, NIST,
  Twilio, cloud resource, paid API, secret, browser, container, wound-care
  system, ostomy supplier, catheter supplier, DME supplier, EHR, home-health
  agency system, payer portal, benefits platform, medical-device recall feed,
  messaging system, or production wound/ostomy/incontinence system was called.

Next research slice: rehabilitation therapy, physical therapy, occupational therapy, speech therapy, benefits, authorization, and recall workflows.

## Batch 110 - Rehabilitation therapy, physical therapy, occupational therapy, speech therapy, benefits, authorization, and recall workflows

Completed: `2026-06-10T09:58:08Z`

Research slice: rehabilitation therapy, physical therapy, occupational therapy, speech therapy, benefits, authorization, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/rehabilitation-therapy-physical-occupational-speech-benefits-authorization-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/rehabilitation-therapy-physical-occupational-speech-benefits-authorization-recall-worker-actions.md`.
- Added `use-cases/rehabilitation-therapy-physical-occupational-speech-benefits-authorization-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Rehabilitation workflows need referral, plan-of-care, functional status,
  home program, progress, discharge, visit, and privacy receipts.
- PT workflows need mobility, fall-risk, postop restriction, equipment,
  precaution, and therapist review receipts.
- OT workflows need ADL/IADL, home safety, device/splint, cognition, work-task,
  caregiver, and privacy receipts.
- SLP workflows need swallowing safety, communication goals,
  cognitive-linguistic function, voice, AAC device, and clinician review
  receipts.
- Benefits and authorization workflows need payer/source, discipline/service
  scope, visit evidence, plan-of-care, financial consent, authorized-recipient,
  opt-out, no-sensitive-copy, and message receipts.

Current counts:

- CapabilityAction entries: `2696`
- Quarantine items: `533`
- Source registry entries: `2097`

Honest gaps:

- No Medicare, Medicaid, HealthCare.gov, CDC, MedlinePlus, FDA, HHS, NIST,
  Twilio, cloud resource, paid API, secret, browser, container, therapy EMR,
  rehab practice-management system, home-health agency system, payer portal,
  authorization platform, DME supplier, messaging system, or production
  rehabilitation/PT/OT/SLP system was called.

Next research slice: behavioral health medication management, psychiatry, therapy, crisis follow-up, benefits, authorization, and recall workflows.

## Batch 111 - Behavioral health medication management, psychiatry, therapy, crisis follow-up, benefits, authorization, and recall workflows

Completed: `2026-06-10T10:08:55Z`

Research slice: behavioral health medication management, psychiatry, therapy, crisis follow-up, benefits, authorization, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/behavioral-health-medication-management-psychiatry-therapy-crisis-benefits-authorization-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/behavioral-health-medication-management-psychiatry-therapy-crisis-benefits-authorization-recall-worker-actions.md`.
- Added `use-cases/behavioral-health-medication-management-psychiatry-therapy-crisis-benefits-authorization-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Behavioral-health workflows need consent, risk, escalation, privacy,
  authorized-recipient, treatment-plan, and clinician review receipts.
- Psychiatry workflows need medication-list, side-effect, lab-monitoring,
  controlled-substance, prescriber-review, and drug-safety receipts.
- Therapy workflows need treatment-plan, progress-note, session, group privacy,
  discharge, no-sensitive-content messaging, and therapist receipts.
- Substance-use workflows need consent, Part 2/confidentiality, support-plan,
  medication, relapse-prevention, referral, and clinician review receipts.
- Benefits, authorization, parity, crisis, and recall workflows need
  payer/source, service/medication/device scope, financial consent, authorized
  recipient, opt-out, and receipt-backed notices.

Current counts:

- CapabilityAction entries: `2721`
- Quarantine items: `538`
- Source registry entries: `2110`

Honest gaps:

- No SAMHSA, 988, NIMH, MedlinePlus, Medicare, Medicaid, HHS, HealthCare.gov,
  HIPAA, NIST, Twilio, FDA, DEA, cloud resource, paid API, secret, browser,
  container, EHR, practice-management system, payer portal, authorization
  platform, messaging platform, crisis system, pharmacy system, or production
  behavioral-health system was called.

Next research slice: pharmacy clinical services, immunizations, medication synchronization, adherence, benefits, prior authorization, and recall workflows.

## Batch 112 - Pharmacy clinical services, immunizations, medication synchronization, adherence, benefits, authorization, and recall workflows

Completed: `2026-06-10T10:16:24Z`

Research slice: pharmacy clinical services, immunizations, medication synchronization, adherence, benefits, prior authorization, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/pharmacy-clinical-services-immunizations-medication-synchronization-adherence-benefits-authorization-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/pharmacy-clinical-services-immunizations-medication-synchronization-adherence-benefits-authorization-recall-worker-actions.md`.
- Added `use-cases/pharmacy-clinical-services-immunizations-medication-synchronization-adherence-benefits-authorization-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Pharmacy clinical workflows need medication-list, indication, REMS,
  pharmacist-review, prescriber-handoff, consent, and counseling receipts.
- Immunization workflows need schedule, VIS, guardian consent, VFC,
  cold-chain, quarantine, adverse-event, and reporting-context receipts.
- Medication synchronization workflows need days-supply, refill-date, shortage,
  payer, patient-consent, pickup/delivery, and message-boundary receipts.
- Adherence workflows need days-covered, refill-history, barrier,
  nonadherence-risk, pharmacist-review, and prescriber-routing receipts.
- Benefit, authorization, exception, and recall workflows need payer/source,
  drug/product, evidence, appeal, fill-match, authorized-recipient, opt-out, and
  pharmacist-review receipts.

Current counts:

- CapabilityAction entries: `2746`
- Quarantine items: `543`
- Source registry entries: `2115`

Honest gaps:

- No CDC, VAERS, FDA, DailyMed, RxNorm, MedlinePlus, Medicare, Medicaid,
  HealthCare.gov, HHS, NIST, Twilio, cloud resource, paid API, secret, browser,
  container, pharmacy system, EHR, e-prescribing network, payer portal,
  authorization platform, vaccine registry, messaging platform, or production
  pharmacy system was called.

Next research slice: specialty pharmacy, infusion pharmacy, pharmacogenomics, home delivery, cold chain, benefits, authorization, and recall workflows.

## Batch 113 - Specialty pharmacy, infusion pharmacy, pharmacogenomics, home delivery, cold chain, benefits, authorization, and recall workflows

Completed: `2026-06-10T10:25:53Z`

Research slice: specialty pharmacy, infusion pharmacy, pharmacogenomics, home delivery, cold chain, benefits, authorization, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/specialty-pharmacy-infusion-pharmacogenomics-home-delivery-cold-chain-benefits-authorization-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/specialty-pharmacy-infusion-pharmacogenomics-home-delivery-cold-chain-benefits-authorization-recall-worker-actions.md`.
- Added `use-cases/specialty-pharmacy-infusion-pharmacogenomics-home-delivery-cold-chain-benefits-authorization-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Specialty pharmacy workflows need therapy, REMS, limited-distribution,
  adverse-event, shortage, biosimilar, pharmacist, prescriber, and counseling
  receipts.
- Home infusion workflows need order, plan-of-care, compounding, hazardous
  handling, line supply, training, reaction, clinician-escalation, and release
  receipts.
- Pharmacogenomics workflows need consent, biomarker, drug-label, genetic
  privacy, family implication, and clinician-review receipts.
- Home-delivery and cold-chain workflows need identity, authorized-recipient,
  product, temperature, chain-of-custody, returned-product, and disposition
  receipts.
- Specialty benefits, authorization, and recall workflows need payer/source,
  therapy/product scope, evidence, appeal, fill/shipment match, financial
  consent, pharmacist review, and message receipts.

Current counts:

- CapabilityAction entries: `2771`
- Quarantine items: `548`
- Source registry entries: `2120`

Honest gaps:

- No CMS, FDA, DailyMed, RxNorm, Medicare, Medicaid, HealthCare.gov, CDC, HHS,
  NIST, Twilio, cloud resource, paid API, secret, browser, container,
  specialty pharmacy system, infusion pharmacy system, EHR, e-prescribing
  network, payer portal, authorization platform, cold-chain logger, courier
  system, genetic testing system, messaging platform, or production pharmacy
  system was called.

Next research slice: long-term care pharmacy, hospice pharmacy, correctional pharmacy, medication administration, dispensing, benefits, authorization, and recall workflows.

## Batch 114 - Long-term care pharmacy, hospice pharmacy, correctional pharmacy, medication administration, dispensing, benefits, authorization, and recall workflows

Completed: `2026-06-10T10:32:48Z`

Research slice: long-term care pharmacy, hospice pharmacy, correctional pharmacy, medication administration, dispensing, benefits, authorization, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/long-term-care-hospice-correctional-medication-administration-dispensing-benefits-authorization-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/long-term-care-hospice-correctional-medication-administration-dispensing-benefits-authorization-recall-worker-actions.md`.
- Added `use-cases/long-term-care-hospice-correctional-medication-administration-dispensing-benefits-authorization-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- LTC pharmacy workflows need resident, facility, regimen, consultant review,
  psychotropic, controlled-substance, emergency-kit, and pharmacist receipts.
- Hospice pharmacy workflows need plan-of-care, symptom, opioid, bowel regimen,
  deprescribing, caregiver, after-hours delivery, and clinician receipts.
- Correctional pharmacy workflows need custody-context, medication continuity,
  keep-on-person, directly observed therapy, release transition, and clinician
  review receipts.
- Medication administration and dispensing workflows need order, MAR, dose,
  double-check, unit-dose, controlled-substance, lot, recall, DSCSA, custody,
  and reviewer receipts.
- Benefits, authorization, and recall workflows need payer/source, stay,
  hospice relatedness, formulary, appeal evidence, affected resident,
  authorized-recipient, opt-out, and message receipts.

Current counts:

- CapabilityAction entries: `2796`
- Quarantine items: `553`
- Source registry entries: `2126`

Honest gaps:

- No CMS, Medicare, Medicaid, BOP, DEA, FDA, DailyMed, RxNorm, CDC,
  HealthCare.gov, HHS, NIST, Twilio, cloud resource, paid API, secret, browser,
  container, LTC pharmacy system, hospice pharmacy system, correctional health
  system, eMAR, EHR, e-prescribing network, payer portal, authorization
  platform, dispensing system, inventory system, messaging platform, or
  production pharmacy system was called.

Next research slice: hospital pharmacy, emergency department pharmacy, perioperative pharmacy, medication reconciliation, dispensing, benefits, authorization, and recall workflows.

## Batch 115 - Hospital pharmacy, emergency department pharmacy, perioperative pharmacy, medication reconciliation, dispensing, benefits, authorization, and recall workflows

Completed: `2026-06-10T10:39:42Z`

Research slice: hospital pharmacy, emergency department pharmacy, perioperative pharmacy, medication reconciliation, dispensing, benefits, authorization, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/hospital-emergency-perioperative-medication-reconciliation-dispensing-benefits-authorization-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/hospital-emergency-perioperative-medication-reconciliation-dispensing-benefits-authorization-recall-worker-actions.md`.
- Added `use-cases/hospital-emergency-perioperative-medication-reconciliation-dispensing-benefits-authorization-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Hospital pharmacy workflows need admission history, stewardship, renal dose,
  therapeutic monitoring, high-alert, shortage, pharmacist, and prescriber
  review receipts.
- ED pharmacy workflows need emergency, time-critical, overdose, EMTALA,
  transfer, last-dose, and handoff receipts.
- Perioperative workflows need procedure, anticoagulant, prophylaxis,
  anesthesia med-rec, pain transition, controlled-substance, surgeon/prescriber,
  and timing receipts.
- Medication reconciliation and dispensing workflows need source-confidence,
  normalized drug identity, discrepancy-owner, order, bin, ADC override, IV
  batch, custody, and reviewer receipts.
- Hospital benefits, authorization, and recall workflows need admission status,
  site of care, payer/source, drug/product, evidence, appeal, affected
  patient/inventory, authorized-recipient, opt-out, and message receipts.

Current counts:

- CapabilityAction entries: `2821`
- Quarantine items: `558`
- Source registry entries: `2134`

Honest gaps:

- No AHRQ, CDC, CMS, Medicare, Medicaid, HealthCare.gov, FDA, DailyMed, RxNorm,
  DEA, HHS, NIST, Twilio, cloud resource, paid API, secret, browser, container,
  hospital pharmacy system, ED system, surgery system, anesthesia system, eMAR,
  EHR, e-prescribing network, payer portal, authorization platform, dispensing
  cabinet, IV workflow system, inventory system, messaging platform, or
  production pharmacy system was called.

Next research slice: ambulatory clinic pharmacy, primary care medication management, transitions of care, remote monitoring, benefits, authorization, and recall workflows.

## Batch 116 - Ambulatory clinic pharmacy, primary care medication management, transitions of care, remote monitoring, benefits, authorization, and recall workflows

Completed: `2026-06-10T10:46:46Z`

Research slice: ambulatory clinic pharmacy, primary care medication management, transitions of care, remote monitoring, benefits, authorization, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/ambulatory-primarycare-transitions-remote-monitoring-benefits-authorization-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/ambulatory-primarycare-transitions-remote-monitoring-benefits-authorization-recall-worker-actions.md`.
- Added `use-cases/ambulatory-primarycare-transitions-remote-monitoring-benefits-authorization-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Ambulatory pharmacy workflows need medication-list, protocol, stewardship,
  lab, immunization, consent, pharmacist, and prescriber receipts.
- Primary-care medication workflows need chronic-care plan, condition,
  monitoring, deprescribing, adherence, barrier, consent, and message receipts.
- Transition workflows need discharge, ED, referral, medication discrepancy,
  last-dose, owner, authorized-recipient, and handoff receipts.
- Remote monitoring workflows need device/source, data-quality, threshold,
  reading, telehealth, privacy/security, and reviewer receipts.
- Ambulatory benefits, authorization, and recall workflows need payer/source,
  site of care, quantity, evidence, affected patient/product, financial consent,
  authorized-recipient, opt-out, and pharmacist-review receipts.

Current counts:

- CapabilityAction entries: `2846`
- Quarantine items: `563`
- Source registry entries: `2138`

Honest gaps:

- No AHRQ, CDC, FDA, DailyMed, RxNorm, Medicare, Medicaid, HealthCare.gov, DEA,
  HHS, NIST, Twilio, cloud resource, paid API, secret, browser, container,
  ambulatory pharmacy system, primary-care EHR, remote-monitoring platform,
  device cloud, payer portal, authorization platform, dispensing system,
  messaging platform, or production pharmacy system was called.

Next research slice: community pharmacy, retail pharmacy, mail-order pharmacy, medication access, adherence, benefits, authorization, and recall workflows.

## Batch 117 - Community pharmacy, retail pharmacy, mail-order pharmacy, medication access, adherence, benefits, authorization, and recall workflows

Completed: `2026-06-10T10:53:18Z`

Research slice: community pharmacy, retail pharmacy, mail-order pharmacy, medication access, adherence, benefits, authorization, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/community-retail-mailorder-medication-access-adherence-benefits-authorization-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/community-retail-mailorder-medication-access-adherence-benefits-authorization-recall-worker-actions.md`.
- Added `use-cases/community-retail-mailorder-medication-access-adherence-benefits-authorization-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Community pharmacy workflows need prescription, patient match, counseling,
  allergy/interaction, controlled-substance, antibiotic, vaccine, OTC,
  adverse-event, and pharmacist receipts.
- Retail workflows need payer reject, product/NDC, shortage, substitution,
  disposal/take-back, inventory, and pharmacist-review receipts.
- Mail-order workflows need identity, address, shipment, product, temperature,
  delivery exception, consent, authorized-recipient, and release receipts.
- Medication access and adherence workflows need eligibility, payer, copay,
  bridge supply, refill gap, synchronization, pickup, consent, and message
  receipts.
- Retail benefits, authorization, and recall workflows need payer/source,
  formulary, appeal, drug/product, lot/fill match, authorized-recipient,
  opt-out, and pharmacist-review receipts.

Current counts:

- CapabilityAction entries: `2871`
- Quarantine items: `568`
- Source registry entries: `2138`

Honest gaps:

- No FDA, DailyMed, RxNorm, MedlinePlus, DEA, CDC, Medicare, Medicaid,
  HealthCare.gov, HHS, NIST, Twilio, cloud resource, paid API, secret, browser,
  container, community pharmacy system, retail pharmacy system, mail-order
  pharmacy system, payer portal, authorization platform, dispensing system,
  inventory system, shipping system, messaging platform, or production pharmacy
  system was called.

Next research slice: dental pharmacy, oral surgery medications, orthodontic medication support, benefits, authorization, dispensing, adverse-event, and recall workflows.

## Batch 118 - Dental pharmacy, oral surgery medications, orthodontic medication support, benefits, authorization, dispensing, adverse-event, and recall workflows

Completed: `2026-06-10T10:59:56Z`

Research slice: dental pharmacy, oral surgery medications, orthodontic medication support, benefits, authorization, dispensing, adverse-event, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/dental-pharmacy-oral-surgery-orthodontic-medication-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/dental-pharmacy-oral-surgery-orthodontic-medication-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/dental-pharmacy-oral-surgery-orthodontic-medication-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Dental pharmacy workflows need medical-history, anesthetic, antibiotic,
  analgesic, fluoride, sedation, allergy, and dentist/pharmacist review
  receipts.
- Oral-surgery medication workflows need procedure, pain, antibiotic,
  controlled-substance, dry-socket, implant, follow-up, and review receipts.
- Orthodontic support workflows need appliance, aligner, irritation, urgent
  escalation, medication caveat, authorized-recipient, and message receipts.
- Dental dispensing and adverse-event workflows need product, kit, custody,
  prescription handoff, event timing, FDA reporting context, and clinician
  review receipts.
- Dental benefits, authorization, and recall workflows need payer/source,
  procedure/product scope, affected patient match, authorized recipient,
  opt-out, and receipt-backed notices.

Current counts:

- CapabilityAction entries: `2896`
- Quarantine items: `573`
- Source registry entries: `2138`

Honest gaps:

- No CDC, FDA, DailyMed, RxNorm, MedlinePlus, DEA, Medicaid, Medicare,
  HealthCare.gov, HHS, NIST, Twilio, cloud resource, paid API, secret, browser,
  container, dental practice-management system, oral surgery system,
  orthodontic system, pharmacy system, payer portal, authorization platform,
  dispensing system, inventory system, messaging platform, or production
  dental/pharmacy system was called.

Next research slice: vision pharmacy, ophthalmic medications, optometry medication support, optical benefits, authorization, dispensing, adverse-event, and recall workflows.

## Batch 119 - Vision pharmacy, ophthalmic medications, optometry medication support, optical benefits, authorization, dispensing, adverse-event, and recall workflows

Completed: `2026-06-10T11:13:49Z`

Research slice: vision pharmacy, ophthalmic medications, optometry medication support, optical benefits, authorization, dispensing, adverse-event, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/vision-pharmacy-ophthalmic-optometry-optical-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/vision-pharmacy-ophthalmic-optometry-optical-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/vision-pharmacy-ophthalmic-optometry-optical-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Vision pharmacy workflows need eye-medication, product, allergy, symptom,
  adherence, condition, and optometrist/ophthalmologist/pharmacist review
  receipts.
- Ophthalmic procedure workflows need cataract, infection, steroid-monitoring,
  retinal, pediatric, consent, guardian, and reminder-message receipts.
- Optometry and optical dispensing workflows need contact-lens, red-eye,
  myopia, diabetic-eye, low-vision, sample-custody, storage, expiry, and product
  safety receipts.
- Vision adverse-event and recall workflows need FDA source, product/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  review receipts.
- Vision benefit and authorization workflows need payer/source, product/service,
  clinical-evidence, financial-consent, and authorization receipts.

Current counts:

- CapabilityAction entries: `2921`
- Quarantine items: `578`
- Source registry entries: `2138`

Honest gaps:

- No CDC, NEI, FDA, FTC, DailyMed, RxNorm, MedlinePlus, Medicaid, Medicare,
  HealthCare.gov, CMS, HHS, NIST, Twilio, cloud resource, paid API, secret,
  browser, container, eye-care EHR, optometry system, ophthalmology system,
  optical dispensing system, pharmacy system, payer portal, authorization
  platform, inventory system, messaging platform, or production vision/pharmacy
  system was called.

Next research slice: audiology pharmacy, otic medications, ENT medication support, hearing benefits, authorization, dispensing, adverse-event, and recall workflows.

## Batch 120 - Audiology pharmacy, otic medications, ENT medication support, hearing benefits, authorization, dispensing, adverse-event, and recall workflows

Completed: `2026-06-10T11:20:51Z`

Research slice: audiology pharmacy, otic medications, ENT medication support, hearing benefits, authorization, dispensing, adverse-event, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/audiology-pharmacy-otic-ent-hearing-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/audiology-pharmacy-otic-ent-hearing-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/audiology-pharmacy-otic-ent-hearing-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Audiology pharmacy workflows need medication, hearing-change, tinnitus,
  vertigo, ototoxicity, urgency, and clinician/pharmacist review receipts.
- Otic medication workflows need condition, age/caregiver, administration,
  antibiotic stewardship, follow-up, and reviewer receipts.
- ENT medication workflows need symptom, procedure, device, implanted-device,
  authorized-recipient, specialist-review, and message receipts.
- Hearing dispensing and adverse-event workflows need product, device, storage,
  expiry, severity, FDA reporting context, and reviewer receipts.
- Hearing benefit, authorization, and recall workflows need payer/source,
  product/service, clinical evidence, affected-patient match, financial consent,
  authorized recipient, opt-out, and notice receipts.

Current counts:

- CapabilityAction entries: `2946`
- Quarantine items: `583`
- Source registry entries: `2138`

Honest gaps:

- No NIDCD, FDA, DailyMed, RxNorm, MedlinePlus, CDC, Medicare, Medicaid,
  HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, audiology EHR, ENT system, hearing-aid dispensing system, cochlear
  implant system, pharmacy system, payer portal, authorization platform,
  inventory system, messaging platform, or production audiology/pharmacy system
  was called.

Next research slice: sleep medicine pharmacy, PAP equipment medication support, respiratory sleep benefits, authorization, dispensing, adverse-event, and recall workflows.

## Batch 121 - Sleep medicine pharmacy, PAP equipment medication support, respiratory sleep benefits, authorization, dispensing, adverse-event, and recall workflows

Completed: `2026-06-10T11:28:14Z`

Research slice: sleep medicine pharmacy, PAP equipment medication support, respiratory sleep benefits, authorization, dispensing, adverse-event, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/sleep-pharmacy-pap-respiratory-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/sleep-pharmacy-pap-respiratory-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/sleep-pharmacy-pap-respiratory-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Sleep medicine pharmacy workflows need medication, sedation, respiratory
  depression, nocturnal oxygen, adherence, and sleep-clinician/pharmacist review
  receipts.
- PAP support workflows need order, setup, mask, humidification, dryness,
  congestion, cleaning-product, compatibility, usage-data, privacy, and supplier
  receipts.
- CPAP/BiPAP dispensing and resupply workflows need device, accessory,
  replacement schedule, education, supplier, and message receipts.
- Sleep benefits and authorization workflows need payer/source, trial,
  adherence, sleep-study, clinical-evidence, financial-consent, and submission
  receipts.
- PAP adverse-event and recall workflows need device/source, severity, FDA
  reporting context, affected-patient match, authorized-recipient, opt-out, and
  clinician review receipts.

Current counts:

- CapabilityAction entries: `2971`
- Quarantine items: `588`
- Source registry entries: `2138`

Honest gaps:

- No MedlinePlus, DailyMed, RxNorm, FDA, Medicare, Medicaid, HealthCare.gov,
  CMS, HHS, Twilio, cloud resource, paid API, secret, browser, container,
  sleep-lab system, PAP vendor system, DME supplier system, respiratory therapy
  system, pharmacy system, payer portal, authorization platform,
  device-monitoring platform, inventory system, messaging platform, or
  production sleep/pharmacy system was called.

Next research slice: renal pharmacy, dialysis medications, ESRD benefits, authorization, dispensing, adverse-event, and recall workflows.

## Batch 122 - Renal pharmacy, dialysis medications, ESRD benefits, authorization, dispensing, adverse-event, and recall workflows

Completed: `2026-06-10T11:35:27Z`

Research slice: renal pharmacy, dialysis medications, ESRD benefits, authorization, dispensing, adverse-event, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/renal-pharmacy-dialysis-esrd-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/renal-pharmacy-dialysis-esrd-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/renal-pharmacy-dialysis-esrd-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Renal pharmacy workflows need medication, kidney-function, lab, renal-dose,
  electrolyte, anemia, mineral-bone, and nephrology/pharmacist review receipts.
- Dialysis medication workflows need modality, session, access, antibiotic,
  anticoagulation, hypotension, peritonitis, solution, catheter, and urgency
  receipts.
- ESRD and transplant workflows need phosphate binder, ESA, transplant,
  immunosuppression, drug-interaction, storage, supply, and reviewer receipts.
- Renal adverse-event and recall workflows need FDA source, drug/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  review receipts.
- Renal benefit and authorization workflows need payer/source, modality/service,
  product, clinical evidence, financial-consent, and authorization receipts.

Current counts:

- CapabilityAction entries: `2996`
- Quarantine items: `593`
- Source registry entries: `2149`

Honest gaps:

- No NIDDK, MedlinePlus, DailyMed, RxNorm, FDA, Medicare, Medicaid,
  HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, dialysis clinic system, nephrology EHR, transplant system,
  pharmacy system, payer portal, authorization platform, device inventory
  system, supply logistics system, messaging platform, or production
  renal/pharmacy system was called.

Next research slice: oncology pharmacy, chemotherapy support medications, infusion benefits, authorization, dispensing, adverse-event, and recall workflows.

## Batch 123 - Oncology pharmacy, chemotherapy support medications, infusion benefits, authorization, dispensing, adverse-event, and recall workflows

Completed: `2026-06-10T11:42:19Z`

Research slice: oncology pharmacy, chemotherapy support medications, infusion benefits, authorization, dispensing, adverse-event, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/oncology-pharmacy-chemotherapy-infusion-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/oncology-pharmacy-chemotherapy-infusion-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/oncology-pharmacy-chemotherapy-infusion-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Oncology pharmacy workflows need regimen, medication, side-effect, lab,
  infection-risk, cytopenia, neuropathy, and oncology/pharmacist review
  receipts.
- Chemotherapy workflows need regimen, cycle, premedication, hazardous-drug,
  extravasation, port/catheter, infusion-reaction, and urgent escalation
  receipts.
- Cancer support workflows need immunotherapy, targeted therapy, hormone
  therapy, interaction, adherence, REMS/Medication Guide, cold-chain, and
  dispensing receipts.
- Oncology adverse-event and recall workflows need FDA source, product/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  review receipts.
- Oncology benefit and authorization workflows need payer/source, regimen,
  site-of-care, product, clinical evidence, financial-consent, and authorization
  receipts.

Current counts:

- CapabilityAction entries: `3021`
- Quarantine items: `598`
- Source registry entries: `2156`

Honest gaps:

- No NCI, CDC/NIOSH, FDA, DailyMed, RxNorm, MedlinePlus, CMS, Medicare,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, oncology EHR, infusion center system, chemotherapy compounding
  system, specialty pharmacy system, payer portal, authorization platform,
  hazardous-drug inventory system, device inventory system, messaging platform,
  or production oncology/pharmacy system was called.

Next research slice: cardiology pharmacy, anticoagulation medications, cardiac device benefits, authorization, dispensing, adverse-event, and recall workflows.

## Batch 124 - Cardiology pharmacy, anticoagulation medications, cardiac device benefits, authorization, dispensing, adverse-event, and recall workflows

Completed: `2026-06-10T11:51:57Z`

Research slice: cardiology pharmacy, anticoagulation medications, cardiac device benefits, authorization, dispensing, adverse-event, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/cardiology-pharmacy-anticoagulation-cardiac-device-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/cardiology-pharmacy-anticoagulation-cardiac-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/cardiology-pharmacy-anticoagulation-cardiac-device-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Cardiology pharmacy workflows need cardiac condition, medication, lab,
  symptom, stroke-risk, blood-pressure, and cardiology/pharmacist review
  receipts.
- Anticoagulation workflows need indication, INR/lab, procedure, missed-dose,
  bleeding, thromboembolism, urgent escalation, and message receipts.
- Cardiac device workflows need pacemaker, ICD, stent, valve, home-use monitor,
  device/source, antithrombotic, and care-team handoff receipts.
- Cardiology adverse-event and recall workflows need FDA source, drug/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  review receipts.
- Cardiology benefit and authorization workflows need payer/source, service,
  medication/device, clinical evidence, financial-consent, and authorization
  receipts.

Current counts:

- CapabilityAction entries: `3046`
- Quarantine items: `603`
- Source registry entries: `2163`

Honest gaps:

- No NHLBI, MedlinePlus, DailyMed, RxNorm, FDA, Medicare, HealthCare.gov, CMS,
  HHS, Twilio, cloud resource, paid API, secret, browser, container, cardiology
  EHR, anticoagulation clinic system, cardiac device system, pharmacy system,
  payer portal, authorization platform, device inventory system, monitoring
  platform, messaging platform, or production cardiology/pharmacy system was
  called.

Next research slice: endocrinology pharmacy, diabetes medications, CGM and pump benefits, authorization, dispensing, adverse-event, and recall workflows.

## Batch 125 - Endocrinology pharmacy, diabetes medications, CGM and pump benefits, authorization, dispensing, adverse-event, and recall workflows

Completed: `2026-06-10T12:00:06Z`

Research slice: endocrinology pharmacy, diabetes medications, CGM and pump benefits, authorization, dispensing, adverse-event, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/endocrinology-pharmacy-diabetes-medications-cgm-pump-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/endocrinology-pharmacy-diabetes-medications-cgm-pump-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/endocrinology-pharmacy-diabetes-medications-cgm-pump-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Diabetes medication workflows need patient, diabetes type, medication,
  glucose event, insulin product, care-team review, and message receipts.
- CGM and insulin pump workflows need device, data range, alert, caregiver,
  prescription, supplier, privacy, and clinician-review receipts.
- Diabetes dispensing workflows need insulin storage, monitoring supply,
  product, education, quantity, payer, and authorized-recipient receipts.
- Diabetes benefits and authorization workflows need payer/source, DME, DSMES,
  drug, indication evidence, supplier, provider order, and financial-consent
  receipts.
- Diabetes adverse-event and recall workflows need FDA source, product/device,
  affected-patient match, glucose-severity caveat, authorized recipient,
  opt-out, and clinician/pharmacist-review receipts.

Current counts:

- CapabilityAction entries: `3071`
- Quarantine items: `608`
- Source registry entries: `2173`

Honest gaps:

- No NIDDK, CDC, MedlinePlus, DailyMed, RxNorm, FDA, Medicare, HealthCare.gov,
  CMS, HHS, Twilio, cloud resource, paid API, secret, browser, container,
  endocrinology EHR, pharmacy system, CGM platform, insulin pump platform, payer
  portal, authorization platform, device inventory system, messaging platform,
  or production diabetes-care system was called.

Next research slice: respiratory pharmacy, asthma and COPD medications, nebulizer and oxygen benefits, authorization, dispensing, adverse-event, and recall workflows.

## Batch 126 - Respiratory pharmacy, asthma and COPD medications, nebulizer and oxygen benefits, authorization, dispensing, adverse-event, and recall workflows

Completed: `2026-06-10T12:07:35Z`

Research slice: respiratory pharmacy, asthma and COPD medications, nebulizer and oxygen benefits, authorization, dispensing, adverse-event, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/respiratory-pharmacy-asthma-copd-nebulizer-oxygen-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/respiratory-pharmacy-asthma-copd-nebulizer-oxygen-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/respiratory-pharmacy-asthma-copd-nebulizer-oxygen-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Respiratory medication workflows need patient, condition, medication, symptom,
  rescue-use, maintenance-adherence, acute-course, care-team review, and message
  receipts.
- Inhaler, nebulizer, and oxygen workflows need device, technique, education,
  oxygen/fire-safety, caregiver, supplier, and reviewer receipts.
- Respiratory benefits and authorization workflows need payer/source, equipment,
  medication, diagnosis evidence, supplier, prior-therapy, and financial-consent
  receipts.
- Respiratory adverse-event and recall workflows need FDA source,
  product/device, affected-patient match, severity, authorized recipient,
  opt-out, and clinician/pharmacist-review receipts.

Current counts:

- CapabilityAction entries: `3096`
- Quarantine items: `613`
- Source registry entries: `2177`

Honest gaps:

- No NHLBI, CDC, MedlinePlus, DailyMed, RxNorm, FDA, Medicare, HealthCare.gov,
  CMS, HHS, Twilio, cloud resource, paid API, secret, browser, container,
  respiratory EHR, pharmacy system, nebulizer platform, oxygen supplier system,
  payer portal, authorization platform, device inventory system, messaging
  platform, or production respiratory-care system was called.

Next research slice: gastroenterology pharmacy, GERD and IBD medications, enteral nutrition benefits, authorization, dispensing, adverse-event, and recall workflows.

## Batch 127 - Gastroenterology pharmacy, GERD and IBD medications, enteral nutrition benefits, authorization, dispensing, adverse-event, and recall workflows

Completed: `2026-06-10T12:15:15Z`

Research slice: gastroenterology pharmacy, GERD and IBD medications, enteral nutrition benefits, authorization, dispensing, adverse-event, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/gastroenterology-pharmacy-gerd-ibd-enteral-nutrition-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/gastroenterology-pharmacy-gerd-ibd-enteral-nutrition-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/gastroenterology-pharmacy-gerd-ibd-enteral-nutrition-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- GERD and IBD medication workflows need patient, diagnosis, symptom, flare,
  medication, immunosuppression, care-team review, and message receipts.
- Enteral nutrition workflows need diagnosis, route, formula, quantity, feeding
  tube, supplier, caregiver education, payer, and reviewer receipts.
- GI dispensing, benefits, and authorization workflows need product, diagnosis,
  prior therapy, duration, formula/supply, site-of-care, financial-consent, and
  payer receipts.
- GI adverse-event and recall workflows need FDA source, product/device,
  affected-patient match, severity, authorized-recipient, opt-out, and
  clinician/pharmacist-review receipts.

Current counts:

- CapabilityAction entries: `3121`
- Quarantine items: `618`
- Source registry entries: `2188`

Honest gaps:

- No NIDDK, MedlinePlus, DailyMed, RxNorm, FDA, CMS, HealthCare.gov, HHS,
  Twilio, cloud resource, paid API, secret, browser, container,
  gastroenterology EHR, pharmacy system, infusion platform, enteral nutrition
  supplier system, payer portal, authorization platform, device inventory
  system, messaging platform, or production GI-care system was called.

Next research slice: neurology pharmacy, seizure and migraine medications, infusion and device benefits, authorization, dispensing, adverse-event, and recall workflows.

## Batch 128 - Neurology pharmacy, seizure and migraine medications, infusion and device benefits, authorization, dispensing, adverse-event, and recall workflows

Completed: `2026-06-10T12:22:42Z`

Research slice: neurology pharmacy, seizure and migraine medications, infusion and device benefits, authorization, dispensing, adverse-event, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/neurology-pharmacy-seizure-migraine-infusion-device-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/neurology-pharmacy-seizure-migraine-infusion-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/neurology-pharmacy-seizure-migraine-infusion-device-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Seizure medication workflows need patient, seizure type, medication,
  adherence, monitoring, pregnancy-risk, rescue-plan, event, urgency, and
  neurology/pharmacist-review receipts.
- Migraine workflows need acute/preventive medication, headache frequency,
  triptan use, CGRP schedule, medication-overuse, red-flag, care-team, and
  message receipts.
- Neurology device and infusion workflows need device, pump, product, supplier,
  indication, storage, caregiver education, coverage, and reviewer receipts.
- Neurology benefit, authorization, adverse-event, and recall workflows need
  payer/source, diagnosis, prior therapy, product/device, severity,
  affected-patient match, authorized-recipient, opt-out, and clinician-review
  receipts.

Current counts:

- CapabilityAction entries: `3146`
- Quarantine items: `623`
- Source registry entries: `2199`

Honest gaps:

- No NINDS, CDC, MedlinePlus, DailyMed, RxNorm, FDA, Medicare, HealthCare.gov,
  CMS, HHS, Twilio, cloud resource, paid API, secret, browser, container,
  neurology EHR, pharmacy system, infusion platform, device platform, payer
  portal, authorization platform, device inventory system, messaging platform,
  or production neurology-care system was called.

Next research slice: rheumatology pharmacy, autoimmune medications, infusion and injection benefits, authorization, dispensing, adverse-event, and recall workflows.

## Batch 129 - Rheumatology pharmacy, autoimmune medications, infusion and injection benefits, authorization, dispensing, adverse-event, and recall workflows

Completed: `2026-06-10T12:29:52Z`

Research slice: rheumatology pharmacy, autoimmune medications, infusion and injection benefits, authorization, dispensing, adverse-event, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/rheumatology-pharmacy-autoimmune-infusion-injection-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/rheumatology-pharmacy-autoimmune-infusion-injection-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/rheumatology-pharmacy-autoimmune-infusion-injection-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Rheumatology medication workflows need patient, diagnosis, medication,
  immunosuppression, lab, flare, pregnancy, infection-risk, eye-monitoring, and
  rheumatology/pharmacist-review receipts.
- Infusion and injection workflows need biologic product, site-of-care,
  injection training, cold-chain, storage, infusion reaction, supplier, and
  reviewer receipts.
- Rheumatology benefit and authorization workflows need payer/source, diagnosis,
  prior DMARD evidence, benefit channel, site-of-care, product, and
  financial-consent receipts.
- Rheumatology adverse-event and recall workflows need FDA source, product or
  device, affected-patient match, severity, authorized-recipient, opt-out, and
  clinician/pharmacist-review receipts.

Current counts:

- CapabilityAction entries: `3171`
- Quarantine items: `628`
- Source registry entries: `2211`

Honest gaps:

- No NIAMS, MedlinePlus, DailyMed, RxNorm, FDA, Medicare, HealthCare.gov, CMS,
  HHS, Twilio, cloud resource, paid API, secret, browser, container,
  rheumatology EHR, pharmacy system, infusion platform, injection training
  system, payer portal, authorization platform, inventory system, messaging
  platform, or production rheumatology-care system was called.

Next research slice: dermatology pharmacy, psoriasis and acne medications, biologic and light-therapy benefits, authorization, dispensing, adverse-event, and recall workflows.

## Batch 130 - Dermatology pharmacy, psoriasis and acne medications, biologic and light-therapy benefits, authorization, dispensing, adverse-event, and recall workflows

Completed: `2026-06-10T12:37:45Z`

Research slice: dermatology pharmacy, psoriasis and acne medications, biologic and light-therapy benefits, authorization, dispensing, adverse-event, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/dermatology-pharmacy-psoriasis-acne-biologic-light-therapy-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/dermatology-pharmacy-psoriasis-acne-biologic-light-therapy-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/dermatology-pharmacy-psoriasis-acne-biologic-light-therapy-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Dermatology medication workflows need patient, diagnosis, site, topical,
  systemic, isotretinoin, REMS, pregnancy-risk, lab, education, and reviewer
  receipts.
- Biologic workflows need product, injection/infusion route, schedule,
  infection-risk, cold-chain, delivery, and reviewer receipts.
- Light-therapy workflows need diagnosis, photosensitivity, device/source,
  burn-risk, setting, payer, and training receipts.
- Dermatology authorization, adverse-event, and recall workflows need payer,
  prior therapy, REMS, product/device, severity, affected-patient match,
  authorized-recipient, opt-out, and clinician/pharmacist-review receipts.

Current counts:

- CapabilityAction entries: `3196`
- Quarantine items: `633`
- Source registry entries: `2221`

Honest gaps:

- No NIAMS, MedlinePlus, DailyMed, RxNorm, FDA, HealthCare.gov, CMS, HHS,
  Twilio, cloud resource, paid API, secret, browser, container, dermatology EHR,
  pharmacy system, REMS system, phototherapy system, biologic delivery platform,
  payer portal, authorization platform, inventory system, messaging platform, or
  production dermatology-care system was called.

Next research slice: ophthalmology pharmacy, glaucoma and retinal medications, injection and device benefits, authorization, dispensing, adverse-event, and recall workflows.

## Batch 131 - Ophthalmology pharmacy, glaucoma and retinal medications, injection and device benefits, authorization, dispensing, adverse-event, and recall workflows

Completed: `2026-06-10T12:45:30Z`

Research slice: ophthalmology pharmacy, glaucoma and retinal medications, injection and device benefits, authorization, dispensing, adverse-event, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/ophthalmology-pharmacy-glaucoma-retinal-injection-device-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/ophthalmology-pharmacy-glaucoma-retinal-injection-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/ophthalmology-pharmacy-glaucoma-retinal-injection-device-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Glaucoma workflows need patient, eye, laterality, drop product, adherence,
  intraocular-pressure, technique, education, and eye-care/pharmacist-review
  receipts.
- Retinal workflows need AMD/diabetic-retinopathy diagnosis, injection drug,
  interval, laterality, OCT/exam date, urgent symptom, and retina-clinic
  receipts.
- Ophthalmology device and cold-chain workflows need device identity, source,
  reading/image date, privacy, product, temperature, delivery, and reviewer
  receipts.
- Ophthalmology benefit, authorization, adverse-event, and recall workflows need
  payer/source, diagnosis, prior therapy, product/device, severity,
  affected-patient match, authorized-recipient, opt-out, and clinician-review
  receipts.

Current counts:

- CapabilityAction entries: `3221`
- Quarantine items: `638`
- Source registry entries: `2229`

Honest gaps:

- No NEI, CDC, MedlinePlus, DailyMed, RxNorm, FDA, Medicare, HealthCare.gov,
  CMS, HHS, Twilio, cloud resource, paid API, secret, browser, container,
  ophthalmology EHR, pharmacy system, retina clinic system, device platform,
  payer portal, authorization platform, inventory system, messaging platform, or
  production eye-care system was called.

Next research slice: urology pharmacy, BPH and overactive bladder medications, catheter and device benefits, authorization, dispensing, adverse-event, and recall workflows.

## Batch 132 - Urology pharmacy, BPH and overactive bladder medications, catheter and device benefits, authorization, dispensing, adverse-event, and recall workflows

Completed: `2026-06-10T12:58:11Z`

Research slice: urology pharmacy, BPH and overactive bladder medications, catheter and device benefits, authorization, dispensing, adverse-event, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/urology-pharmacy-bph-oab-catheter-device-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/urology-pharmacy-bph-oab-catheter-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/urology-pharmacy-bph-oab-catheter-device-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- BPH workflows need diagnosis, medication, prostate/source, retention,
  dizziness/fall-risk, adherence, and pharmacist/urology-review receipts.
- Overactive-bladder workflows need symptom, incontinence, anticholinergic,
  blood-pressure, UTI-ruleout, authorized-recipient, and care-team receipts.
- Catheter and device workflows need device identity, catheter type, quantity,
  compatibility, storage, lot/expiry, infection-symptom, supplier, and reviewer
  receipts.
- Benefit, authorization, adverse-event, and recall workflows need payer/source,
  DME/device, product, prior therapy, severity, affected-patient match,
  authorized-recipient, opt-out, and human-review receipts.

Current counts:

- CapabilityAction entries: `3246`
- Quarantine items: `643`
- Source registry entries: `2237`

Honest gaps:

- No NIDDK, MedlinePlus, DailyMed, RxNorm, FDA, Medicare, HealthCare.gov, CMS,
  HHS, Twilio, cloud resource, paid API, secret, browser, container, urology
  EHR, pharmacy system, catheter supplier, device platform, payer portal,
  authorization platform, inventory system, messaging platform, or production
  care system was called.

Next research slice: menopause and reproductive endocrinology pharmacy, hormone medications, fertility and device benefits, authorization, dispensing, adverse-event, and recall workflows.

## Batch 133 - Menopause and reproductive endocrinology pharmacy, hormone medications, fertility and device benefits, authorization, dispensing, adverse-event, and recall workflows

Completed: `2026-06-10T13:05:07Z`

Research slice: menopause and reproductive endocrinology pharmacy, hormone medications, fertility and device benefits, authorization, dispensing, adverse-event, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/menopause-reproductive-endocrinology-pharmacy-hormone-fertility-device-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/menopause-reproductive-endocrinology-pharmacy-hormone-fertility-device-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/menopause-reproductive-endocrinology-pharmacy-hormone-fertility-device-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Menopause workflows need symptom, hormone product, route, duration, risk,
  lab-monitoring, bleeding, adherence, education, and clinician/pharmacist
  review receipts.
- Fertility medication workflows need infertility diagnosis, cycle, medication,
  lab timing, injection training, pregnancy-risk, multiple-pregnancy, OHSS, and
  reproductive-endocrinology review receipts.
- ART and fertility-device workflows need device identity, cycle day, clinic
  source, consent, custody, storage owner, authorized recipient, and privacy
  receipts.
- Benefit, authorization, adverse-event, and recall workflows need payer/source,
  product/device, prior therapy, service scope, severity, affected-patient
  match, authorized-recipient, opt-out, and human-review receipts.

Current counts:

- CapabilityAction entries: `3271`
- Quarantine items: `648`
- Source registry entries: `2250`

Honest gaps:

- No OWH, MedlinePlus, NICHD, CDC, FDA, DailyMed, RxNorm, HealthCare.gov, CMS,
  HHS, Twilio, cloud resource, paid API, secret, browser, container,
  reproductive endocrinology EHR, pharmacy system, fertility clinic system, ART
  lab, device platform, payer portal, authorization platform, inventory system,
  messaging platform, or production care system was called.

Next research slice: transplant pharmacy, immunosuppressants, specialty benefits, authorization, dispensing, adverse-event, infection-risk, and recall workflows.

## Batch 134 - Transplant pharmacy, immunosuppressants, specialty benefits, authorization, dispensing, adverse-event, infection-risk, and recall workflows

Completed: `2026-06-10T13:11:44Z`

Research slice: transplant pharmacy, immunosuppressants, specialty benefits, authorization, dispensing, adverse-event, infection-risk, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/transplant-pharmacy-immunosuppressants-specialty-benefits-authorization-dispensing-adverse-event-infection-risk-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/transplant-pharmacy-immunosuppressants-specialty-benefits-authorization-dispensing-adverse-event-infection-risk-recall-worker-actions.md`.
- Added `use-cases/transplant-pharmacy-immunosuppressants-specialty-benefits-authorization-dispensing-adverse-event-infection-risk-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Transplant immunosuppressant workflows need patient, organ, regimen, center,
  product/formulation, lab timing, therapeutic monitoring, reviewer, and
  transplant-team receipts.
- Infection-risk workflows need symptom, immunosuppression, urgency,
  vaccine/live-vaccine boundary, education, authorized recipient, and escalation
  receipts.
- Specialty dispensing workflows need refill continuity, delivery, missed-dose,
  product, owner, authorized recipient, no-sensitive-content message, and
  pharmacist-review receipts.
- Benefit, authorization, adverse-event, and recall workflows need payer/source,
  transplant scope, product/formulation, prior therapy, severity,
  affected-patient match, authorized-recipient, opt-out, and human-review
  receipts.

Current counts:

- CapabilityAction entries: `3296`
- Quarantine items: `653`
- Source registry entries: `2259`

Honest gaps:

- No NIDDK, MedlinePlus, Medicare, HRSA, OPTN, DailyMed, RxNorm, FDA,
  HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, transplant EHR, specialty pharmacy system, transplant center
  system, lab system, payer portal, authorization platform, inventory system,
  messaging platform, or production care system was called.

Next research slice: rare disease specialty pharmacy, orphan drugs, genetic testing benefits, authorization, dispensing, adverse-event, access support, and recall workflows.

## Batch 135 - Rare disease specialty pharmacy, orphan drugs, genetic testing benefits, authorization, dispensing, adverse-event, access support, and recall workflows

Completed: `2026-06-10T13:19:01Z`

Research slice: rare disease specialty pharmacy, orphan drugs, genetic testing benefits, authorization, dispensing, adverse-event, access support, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/rare-disease-specialty-pharmacy-orphan-drugs-genetic-testing-benefits-authorization-dispensing-adverse-event-access-support-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/rare-disease-specialty-pharmacy-orphan-drugs-genetic-testing-benefits-authorization-dispensing-adverse-event-access-support-recall-worker-actions.md`.
- Added `use-cases/rare-disease-specialty-pharmacy-orphan-drugs-genetic-testing-benefits-authorization-dispensing-adverse-event-access-support-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Rare disease workflows need diagnosis, phenotype, product, indication,
  designation, approval/label, trial, shortage, access, consent, and reviewer
  receipts.
- Genetic testing workflows need test, registry, sample custody, result,
  variant, counseling, authorized-recipient, and privacy receipts.
- Access and benefit workflows need product/device, investigational-use,
  humanitarian-use, eligibility, payer, financial-consent, physician/reviewer,
  and coverage receipts.
- Adverse-event and recall workflows need FDA/source, product/device, severity,
  affected-patient match, authorized-recipient, opt-out, and human-review
  receipts.

Current counts:

- CapabilityAction entries: `3321`
- Quarantine items: `658`
- Source registry entries: `2266`

Honest gaps:

- No NIH/GARD, FDA, MedlinePlus, NCBI GTR, ClinicalTrials.gov, DailyMed,
  RxNorm, HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret,
  browser, container, specialty pharmacy system, genetics clinic system, lab
  system, payer portal, authorization platform, trial matching platform,
  manufacturer assistance system, messaging platform, or production care system
  was called.

Next research slice: pediatric specialty pharmacy, weight-based dosing, specialty benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows.

## Batch 136 - Pediatric specialty pharmacy, weight-based dosing, specialty benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows

Completed: `2026-06-10T13:26:09Z`

Research slice: pediatric specialty pharmacy, weight-based dosing, specialty benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/pediatric-specialty-pharmacy-weight-based-dosing-specialty-benefits-authorization-dispensing-adverse-event-caregiver-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/pediatric-specialty-pharmacy-weight-based-dosing-specialty-benefits-authorization-dispensing-adverse-event-caregiver-messaging-recall-worker-actions.md`.
- Added `use-cases/pediatric-specialty-pharmacy-weight-based-dosing-specialty-benefits-authorization-dispensing-adverse-event-caregiver-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Pediatric dosing workflows need current age, weight, unit, date, BSA,
  concentration, formulation, labs, caregiver education, and pharmacist-review
  receipts.
- Caregiver messaging workflows need caregiver authority, school recipient,
  no-sensitive-content boundary, urgency, opt-out, and timestamp receipts.
- Pediatric specialty workflows need diagnosis, age/weight, genotype/device,
  product, training, benefit, authorization, payer, and specialist-review
  receipts.
- Adverse-event, vaccine cold-chain, and recall workflows need FDA/CDC source,
  product/device, lot, temperature, severity, affected-child match, caregiver
  recipient, opt-out, and human-review receipts.

Current counts:

- CapabilityAction entries: `3346`
- Quarantine items: `663`
- Source registry entries: `2273`

Honest gaps:

- No MedlinePlus, FDA, CDC, NHLBI, NCI, DailyMed, RxNorm, HealthCare.gov, CMS,
  HHS, Twilio, cloud resource, paid API, secret, browser, container, pediatric
  EHR, specialty pharmacy system, school system, vaccine registry, lab system,
  payer portal, authorization platform, inventory system, messaging platform, or
  production care system was called.

Next research slice: geriatric pharmacy, polypharmacy, deprescribing, fall-risk, benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows.

## Batch 137 - Geriatric pharmacy, polypharmacy, deprescribing, fall-risk, benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows

Completed: `2026-06-10T13:33:19Z`

Research slice: geriatric pharmacy, polypharmacy, deprescribing, fall-risk, benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/geriatric-pharmacy-polypharmacy-deprescribing-fall-risk-benefits-authorization-dispensing-adverse-event-caregiver-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/geriatric-pharmacy-polypharmacy-deprescribing-fall-risk-benefits-authorization-dispensing-adverse-event-caregiver-messaging-recall-worker-actions.md`.
- Added `use-cases/geriatric-pharmacy-polypharmacy-deprescribing-fall-risk-benefits-authorization-dispensing-adverse-event-caregiver-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Geriatric medication workflows need active-list, age, lab, symptom, timeline,
  risk, goal-of-care, caregiver authority, and pharmacist/care-team review
  receipts.
- Polypharmacy and deprescribing workflows need source, drug/class, indication,
  duplicate therapy, withdrawal, fall/cognition, and prescriber-review receipts.
- Fall-risk workflows need fall event, timing, vitals, orthostasis,
  hypoglycemia, urgency, recipient, and post-fall handoff receipts.
- Benefit, authorization, adverse-event, caregiver messaging, and recall
  workflows need plan/source, payer, product/device, severity, affected-patient
  match, caregiver authority, opt-out, and human-review receipts.

Current counts:

- CapabilityAction entries: `3371`
- Quarantine items: `668`
- Source registry entries: `2275`

Honest gaps:

- No NIA, MedlinePlus, CDC, ACL, Medicare, DailyMed, RxNorm, FDA,
  HealthCare.gov, CMS, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, geriatric EHR, pharmacy system, caregiver portal, payer portal,
  authorization platform, home-health system, inventory system, messaging
  platform, or production care system was called.

Next research slice: palliative care pharmacy, hospice medications, symptom control, benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows.

## Batch 138 - Palliative care pharmacy, hospice medications, symptom control, benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows

Completed: `2026-06-10T13:40:10Z`

Research slice: palliative care pharmacy, hospice medications, symptom control, benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/palliative-care-pharmacy-hospice-medications-symptom-control-benefits-authorization-dispensing-adverse-event-caregiver-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/palliative-care-pharmacy-hospice-medications-symptom-control-benefits-authorization-dispensing-adverse-event-caregiver-messaging-recall-worker-actions.md`.
- Added `use-cases/palliative-care-pharmacy-hospice-medications-symptom-control-benefits-authorization-dispensing-adverse-event-caregiver-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Palliative medication workflows need diagnosis, goals of care, symptom,
  product, benefit-burden, caregiver, and care-team/pharmacist review receipts.
- Symptom-control workflows need pain, dyspnea, nausea, constipation, delirium,
  terminal secretions, opioid exposure, urgency, and reviewer receipts.
- Opioid safety workflows need dose, frequency, renal/hepatic context,
  sedation/respiratory risk, naloxone education, caregiver recipient, and
  prescriber/pharmacist review receipts.
- Benefit, authorization, adverse-event, caregiver messaging, and recall
  workflows need hospice relatedness, service scope, payer, product/device,
  severity, affected-patient match, caregiver authority, opt-out, and
  human-review receipts.

Current counts:

- CapabilityAction entries: `3396`
- Quarantine items: `673`
- Source registry entries: `2285`

Honest gaps:

- No MedlinePlus, NCI, NIA, Medicare, CMS, FDA, DailyMed, RxNorm,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, palliative EHR, hospice system, pharmacy system, caregiver portal,
  payer portal, authorization platform, home-infusion system, inventory system,
  messaging platform, or production care system was called.

Next research slice: behavioral health pharmacy, psychiatric medications, substance-use treatment medications, benefits, authorization, dispensing, adverse-event, crisis messaging, and recall workflows.

## Batch 139 - Behavioral health pharmacy, psychiatric medications, substance-use treatment medications, benefits, authorization, dispensing, adverse-event, crisis messaging, and recall workflows

Completed: `2026-06-10T13:54:40Z`

Research slice: behavioral health pharmacy, psychiatric medications, substance-use treatment medications, benefits, authorization, dispensing, adverse-event, crisis messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/behavioral-health-pharmacy-psychiatric-substance-use-medications-benefits-authorization-dispensing-adverse-event-crisis-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/behavioral-health-pharmacy-psychiatric-substance-use-medications-benefits-authorization-dispensing-adverse-event-crisis-messaging-recall-worker-actions.md`.
- Added `use-cases/behavioral-health-pharmacy-psychiatric-substance-use-medications-benefits-authorization-dispensing-adverse-event-crisis-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Behavioral-health pharmacy workflows need diagnosis, medication history,
  treatment goal, privacy, controlled-substance, lab, symptom, and
  clinician/pharmacist-review receipts.
- Psychiatric medication safety workflows need antidepressant watch periods,
  suicidality boundaries, serotonin interaction, metabolic monitoring,
  clozapine ANC and serious-symptom routing, lithium levels/toxicity, valproate
  risk, stimulant monitoring, and benzodiazepine taper receipts.
- Substance-use medication workflows need OUD/AUD treatment, buprenorphine,
  methadone, naloxone, naltrexone, controlled-substance, program handoff,
  caregiver-recipient, and pharmacist/prescriber-review receipts.
- Crisis, benefit, authorization, adverse-event, and recall workflows need
  emergency boundaries, 988/crisis-resource handoff, authorized recipients,
  opt-out, parity/coverage, evidence, FDA product/device context,
  affected-patient matching, and human-review receipts.

Current counts:

- CapabilityAction entries: `3421`
- Quarantine items: `678`
- Source registry entries: `2292`

Honest gaps:

- No NIMH, MedlinePlus, SAMHSA, FDA, DEA, HHS, Medicare, DailyMed, RxNorm,
  HealthCare.gov, CMS, Twilio, cloud resource, paid API, secret, browser,
  container, behavioral-health EHR, pharmacy system, crisis-line platform,
  payer portal, authorization platform, messaging platform,
  controlled-substance system, or production care system was called.

Next research slice: emergency department pharmacy, urgent medications, transitions of care, benefits, authorization, dispensing, adverse-event, follow-up messaging, and recall workflows.

## Batch 140 - Emergency department pharmacy, urgent medications, transitions of care, benefits, authorization, dispensing, adverse-event, follow-up messaging, and recall workflows

Completed: `2026-06-10T14:02:24Z`

Research slice: emergency department pharmacy, urgent medications, transitions of care, benefits, authorization, dispensing, adverse-event, follow-up messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/emergency-department-pharmacy-urgent-medications-transitions-benefits-authorization-dispensing-adverse-event-follow-up-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/emergency-department-pharmacy-urgent-medications-transitions-benefits-authorization-dispensing-adverse-event-follow-up-messaging-recall-worker-actions.md`.
- Added `use-cases/emergency-department-pharmacy-urgent-medications-transitions-benefits-authorization-dispensing-adverse-event-follow-up-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Emergency department pharmacy workflows need encounter, emergency boundary,
  medication-history, allergy, dose/route/time, transfer, recipient,
  pharmacist/clinician-review, and EMTALA-sensitive receipts.
- Time-critical medication workflows need sepsis, antibiotic timing, culture,
  allergy, stewardship, overdose, naloxone, toxic exposure, anticoagulation,
  pain, and respiratory rescue receipts.
- ED transition workflows need discharge medication-change, patient
  instruction, prescription-access, pickup barrier, starter-pack, coverage,
  prior-authorization, follow-up owner, chain-of-custody, and message receipts.
- Safety workflows need FDA product/device, adverse-event severity, recall,
  encounter match, affected-patient match, authorized-recipient, opt-out, and
  human-review receipts.

Current counts:

- CapabilityAction entries: `3446`
- Quarantine items: `683`
- Source registry entries: `2295`

Honest gaps:

- No CMS, Medicare, AHRQ, CDC, HRSA Poison Help, FDA, MedlinePlus, DailyMed,
  RxNorm, HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret,
  browser, container, ED EHR, hospital pharmacy system, medication
  administration system, poison-control platform, payer portal, authorization
  platform, dispensing cabinet, messaging platform, or production care system
  was called.

Next research slice: hospital inpatient pharmacy, medication administration records, sterile compounding, formulary, transitions, benefits, authorization, adverse-event, patient messaging, and recall workflows.

## Batch 141 - Hospital inpatient pharmacy, medication administration records, sterile compounding, formulary, transitions, benefits, authorization, adverse-event, patient messaging, and recall workflows

Completed: `2026-06-10T14:09:54Z`

Research slice: hospital inpatient pharmacy, medication administration records, sterile compounding, formulary, transitions, benefits, authorization, adverse-event, patient messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/hospital-inpatient-pharmacy-medication-administration-sterile-compounding-formulary-transitions-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/hospital-inpatient-pharmacy-medication-administration-sterile-compounding-formulary-transitions-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md`.
- Added `use-cases/hospital-inpatient-pharmacy-medication-administration-sterile-compounding-formulary-transitions-benefits-authorization-adverse-event-patient-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Inpatient pharmacy workflows need admission, transfer, discharge, active
  order, home medication, renal/lab, TDM, prescriber, pharmacist, and transition
  receipts.
- Medication administration workflows need MAR, barcode, high-alert,
  dose/route/time, independent verification, missed-dose, PRN effectiveness,
  pump-library, device, override, and reviewer receipts.
- Sterile compounding workflows need USP, preparation, lot, beyond-use date,
  environmental, quarantine, hazardous-drug, containment, PPE, personnel, and
  pharmacist-verification receipts.
- Formulary, benefit, authorization, adverse-event, message, recall, and DSCSA
  workflows need product, alternative, shortage, payer, evidence, FDA source,
  lot, exposure-match, authorized-recipient, opt-out, and review receipts.

Current counts:

- CapabilityAction entries: `3471`
- Quarantine items: `688`
- Source registry entries: `2300`

Honest gaps:

- No Medicare, AHRQ, Joint Commission, ISMP/ECRI, USP, FDA, CDC/NIOSH,
  DailyMed, RxNorm, MedlinePlus, HealthCare.gov, HHS, Twilio, cloud resource,
  paid API, secret, browser, container, inpatient EHR, hospital pharmacy
  system, MAR/eMAR system, smart pump, IV room system, compounding platform,
  dispensing cabinet, payer portal, authorization platform, messaging platform,
  or production care system was called.

Next research slice: ambulatory surgery center pharmacy, perioperative medications, sterile supplies, anesthesia handoffs, benefits, authorization, adverse-event, patient messaging, and recall workflows.

## Batch 142 - Ambulatory surgery center pharmacy, perioperative medications, sterile supplies, anesthesia handoffs, benefits, authorization, adverse-event, patient messaging, and recall workflows

Completed: `2026-06-10T14:18:45Z`

Research slice: ambulatory surgery center pharmacy, perioperative medications, sterile supplies, anesthesia handoffs, benefits, authorization, adverse-event, patient messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/ambulatory-surgery-center-pharmacy-perioperative-medications-sterile-supplies-anesthesia-handoffs-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/ambulatory-surgery-center-pharmacy-perioperative-medications-sterile-supplies-anesthesia-handoffs-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md`.
- Added `use-cases/ambulatory-surgery-center-pharmacy-perioperative-medications-sterile-supplies-anesthesia-handoffs-benefits-authorization-adverse-event-patient-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- ASC pharmacy workflows need procedure, pre-op, same-day medication,
  antibiotic, allergy, timing, anesthesia, pharmacist, and discharge receipts.
- Sedation and anesthesia workflows need product, dose, airway, monitoring,
  reversal, recovery, controlled-substance waste, witness, and reviewer
  receipts.
- Sterile supply workflows need CDC injection-safety, USP 797/800, vial,
  syringe, preparation, open-date, discard, environment, PPE, and verification
  receipts.
- Benefit, authorization, adverse-event, message, and recall workflows need
  procedure, payer, evidence, product/device/supply, severity, case-exposure
  match, authorized-recipient, opt-out, and review receipts.

Current counts:

- CapabilityAction entries: `3496`
- Quarantine items: `693`
- Source registry entries: `2303`

Honest gaps:

- No Medicare, CMS, AHRQ, Joint Commission, CDC, USP, FDA, NIOSH, MedlinePlus,
  DailyMed, RxNorm, HealthCare.gov, HHS, Twilio, cloud resource, paid API,
  secret, browser, container, ASC EHR, anesthesia record system, pharmacy
  system, dispensing cabinet, sterile processing system, compounding platform,
  payer portal, authorization platform, messaging platform, or production care
  system was called.

Next research slice: radiology and interventional imaging pharmacy, contrast medications, sedation handoffs, device supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows.

## Batch 143 - Radiology and interventional imaging pharmacy, contrast medications, sedation handoffs, device supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows

Completed: `2026-06-10T14:26:26Z`

Research slice: radiology and interventional imaging pharmacy, contrast medications, sedation handoffs, device supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/radiology-interventional-imaging-pharmacy-contrast-medications-sedation-handoffs-device-supplies-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/radiology-interventional-imaging-pharmacy-contrast-medications-sedation-handoffs-device-supplies-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md`.
- Added `use-cases/radiology-interventional-imaging-pharmacy-contrast-medications-sedation-handoffs-device-supplies-benefits-authorization-adverse-event-patient-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Radiology contrast workflows need contrast product, reaction history,
  renal/lab, metformin, dose/protocol, route, premedication, and radiologist or
  pharmacist review receipts.
- MRI and interventional imaging workflows need implant/device, MR condition,
  sedation, airway/monitoring, anticoagulant, catheter/wire, and receiving-team
  receipts.
- Nuclear medicine and imaging device workflows need radiopharmaceutical,
  dose-time, power injector, lot, expiration, extravasation, device, and
  case/exam exposure receipts.
- Benefit, authorization, adverse-event, message, and recall workflows need
  exam, contrast, payer, clinical evidence, FDA source, severity, exposure
  match, authorized-recipient, opt-out, and review receipts.

Current counts:

- CapabilityAction entries: `3521`
- Quarantine items: `698`
- Source registry entries: `2304`

Honest gaps:

- No ACR, RadiologyInfo, FDA, Medicare, HealthCare.gov, NIDDK, MedlinePlus,
  DailyMed, RxNorm, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, radiology information system, PACS, contrast injector, MRI
  screening system, nuclear medicine system, device inventory, payer portal,
  authorization platform, messaging platform, or production care system was
  called.

Next research slice: dialysis center pharmacy, renal medications, vascular access supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows.

## Batch 144 - Dialysis center pharmacy, renal medications, vascular access supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows

Completed: `2026-06-10T14:34:14Z`

Research slice: dialysis center pharmacy, renal medications, vascular access supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/dialysis-center-pharmacy-renal-medications-vascular-access-supplies-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/dialysis-center-pharmacy-renal-medications-vascular-access-supplies-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md`.
- Added `use-cases/dialysis-center-pharmacy-renal-medications-vascular-access-supplies-benefits-authorization-adverse-event-patient-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Dialysis medication workflows need treatment, modality, schedule,
  dialyzability, lab, dialysate, heparin, hypotension, and clinician/pharmacist
  review receipts.
- Access and PD workflows need access type, catheter, fistula/graft, infection,
  lock solution, solution concentration, dwell schedule, product, lot, and
  antibiotic receipts.
- Renal medication workflows need ESA, iron, phosphate binder, cinacalcet,
  potassium, renal dosing, dialysis modality, lab timing, urgency, and review
  receipts.
- Benefit, authorization, messaging, adverse-event, and recall workflows need
  ESRD service, supply, payer, evidence, treatment exposure, authorized
  recipient, opt-out, FDA source, and review receipts.

Current counts:

- CapabilityAction entries: `3546`
- Quarantine items: `703`
- Source registry entries: `2306`

Honest gaps:

- No Medicare, CMS, CDC, NIDDK, MedlinePlus, DailyMed, RxNorm, FDA,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, dialysis EHR, dialysis machine, water system, vascular access
  system, pharmacy system, payer portal, authorization platform, messaging
  platform, or production care system was called.

Next research slice: infusion center pharmacy, biologics, chemotherapy support medications, infusion pumps, benefits, authorization, adverse-event, patient messaging, and recall workflows.

## Batch 145 - Infusion center pharmacy, biologics, chemotherapy support medications, infusion pumps, benefits, authorization, adverse-event, patient messaging, and recall workflows

Completed: `2026-06-10T14:43:36Z`

Research slice: infusion center pharmacy, biologics, chemotherapy support medications, infusion pumps, benefits, authorization, adverse-event, patient messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/infusion-center-pharmacy-biologics-chemotherapy-support-medications-infusion-pumps-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/infusion-center-pharmacy-biologics-chemotherapy-support-medications-infusion-pumps-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md`.
- Added `use-cases/infusion-center-pharmacy-biologics-chemotherapy-support-medications-infusion-pumps-benefits-authorization-adverse-event-patient-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Infusion regimen workflows need diagnosis, regimen, dose, lab, timing,
  premedication, toxicity, supportive-care, REMS, and pharmacist/clinician
  review receipts.
- Biologic workflows need product, reference product, biosimilar, observation,
  reaction, immune-related adverse-event, severity, payer, and reviewer
  receipts.
- Infusion access and pump workflows need line, device, pump profile, dose/rate,
  sterile preparation, hazardous-drug, PPE, extravasation-kit, lot, expiration,
  and reviewer receipts.
- Benefit, authorization, messaging, adverse-event, and recall workflows need
  regimen, device, supply, payer, evidence, treatment exposure, authorized
  recipient, opt-out, FDA source, and review receipts.

Current counts:

- CapabilityAction entries: `3571`
- Quarantine items: `708`
- Source registry entries: `2307`

Honest gaps:

- No NCI, FDA, Medicare, CMS, USP, NIOSH, DailyMed, RxNorm, MedlinePlus,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, infusion EHR, oncology system, infusion pump, compounding platform,
  pharmacy system, payer portal, authorization platform, messaging platform, or
  production care system was called.

Next research slice: home infusion pharmacy, parenteral nutrition, line care supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows.

## Batch 146 - Home infusion pharmacy, parenteral nutrition, line care supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows

Completed: `2026-06-10T14:53:57Z`

Research slice: home infusion pharmacy, parenteral nutrition, line care supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/home-infusion-pharmacy-parenteral-nutrition-line-care-supplies-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/home-infusion-pharmacy-parenteral-nutrition-line-care-supplies-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md`.
- Added `use-cases/home-infusion-pharmacy-parenteral-nutrition-line-care-supplies-benefits-authorization-adverse-event-patient-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Home infusion workflows need therapy, prescriber order, nursing/pharmacy
  handoff, caregiver training, delivery, visit, on-call, authorized-recipient,
  and patient-consent receipts.
- Parenteral nutrition workflows need formula, lab, medication reconciliation,
  sterile compounding, BUD, storage, pump-rate, taper, line, filter, payer, and
  pharmacist review receipts.
- Line-care and pump workflows need catheter, dressing, flush/lock, infection,
  symptom severity, pump alarm, maintenance, DME supplier, replacement, and
  reviewer receipts.
- Benefit, authorization, messaging, medication-error, adverse-event, and
  recall workflows need therapy, device, supply, payer, evidence, site-of-care,
  FDA source, treatment-exposure, authorized-recipient, opt-out, and review
  receipts.

Current counts:

- CapabilityAction entries: `3596`
- Quarantine items: `713`
- Source registry entries: `2310`

Honest gaps:

- No Medicare, CMS, USP, FDA, DailyMed, RxNorm, MedlinePlus, CDC, NIOSH, AHRQ,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, home infusion pharmacy system, EHR, pump platform, DME supplier,
  nursing agency, payer portal, authorization platform, messaging platform, or
  production care system was called.

Next research slice: long-term care pharmacy, skilled nursing medication management, transitions of care, benefits, authorization, adverse-event, patient messaging, and recall workflows.

## Batch 147 - Long-term care pharmacy, skilled nursing medication management, transitions of care, benefits, authorization, adverse-event, patient messaging, and recall workflows

Completed: `2026-06-10T15:00:37Z`

Research slice: long-term care pharmacy, skilled nursing medication management, transitions of care, benefits, authorization, adverse-event, patient messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/long-term-care-pharmacy-skilled-nursing-medication-management-transitions-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/long-term-care-pharmacy-skilled-nursing-medication-management-transitions-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md`.
- Added `use-cases/long-term-care-pharmacy-skilled-nursing-medication-management-transitions-benefits-authorization-adverse-event-patient-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- SNF workflows need resident, stay, admission, discharge, MDS, PDPM,
  medication, payer, and pharmacist/nurse review receipts.
- Consultant pharmacist workflows need regimen, irregularity, recommendation,
  psychotropic, GDR, indication, contraindication, behavior-note, and
  prescriber response receipts.
- LTC medication operations need product label, route, lab, indication,
  anticoagulant, antibiotic, opioid, bowel-regimen, emergency-box, controlled
  substance, count, and pharmacist review receipts.
- Benefit, authorization, messaging, adverse-event, medication-error, and
  recall workflows need payer, evidence, appeal boundary, medication exposure,
  resident exposure, authorized representative, opt-out, FDA source, and review
  receipts.

Current counts:

- CapabilityAction entries: `3621`
- Quarantine items: `718`
- Source registry entries: `2314`

Honest gaps:

- No CMS, Medicare, FDA, AHRQ, CDC, DailyMed, RxNorm, MedlinePlus,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, long-term care pharmacy system, EHR, eMAR, facility quality
  system, payer portal, authorization platform, messaging platform, or
  production care system was called.

Next research slice: hospice pharmacy, palliative medication management, comfort-kit operations, benefits, authorization, adverse-event, patient messaging, and recall workflows.

## Batch 148 - Hospice pharmacy, palliative medication management, comfort-kit operations, benefits, authorization, adverse-event, patient messaging, and recall workflows

Completed: `2026-06-10T15:08:35Z`

Research slice: hospice pharmacy, palliative medication management, comfort-kit operations, benefits, authorization, adverse-event, patient messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/hospice-pharmacy-palliative-medication-management-comfort-kit-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/hospice-pharmacy-palliative-medication-management-comfort-kit-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md`.
- Added `use-cases/hospice-pharmacy-palliative-medication-management-comfort-kit-benefits-authorization-adverse-event-patient-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Hospice pharmacy workflows need episode, terminal-condition, relatedness,
  medication list, payer, revocation, authorization, and pharmacist/nurse
  review receipts.
- Palliative medication workflows need patient goals, symptom severity,
  route/formulation, medication risk, caregiver instruction, escalation, and
  clinician/pharmacist review receipts.
- Comfort-kit workflows need kit inventory, medication list, expiration,
  storage, access, delivery, caregiver authorization, controlled-substance
  count, witness, and review receipts.
- Messaging, adverse-event, medication-error, and recall workflows need
  authorized caregiver or representative, privacy boundary, opt-out, product
  exposure, FDA source, severity, on-call owner, and review receipts.

Current counts:

- CapabilityAction entries: `3646`
- Quarantine items: `723`
- Source registry entries: `2317`

Honest gaps:

- No Medicare, CMS, NCI, AHRQ, CDC, FDA, DailyMed, RxNorm, MedlinePlus,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, hospice pharmacy system, EHR, hospice agency platform, payer
  portal, authorization platform, messaging platform, or production care system
  was called.

Next research slice: home health medication management, nursing visits, durable medical equipment, benefits, authorization, adverse-event, patient messaging, and recall workflows.

## Batch 149 - Home health medication management, nursing visits, durable medical equipment, benefits, authorization, adverse-event, patient messaging, and recall workflows

Completed: `2026-06-10T15:15:24Z`

Research slice: home health medication management, nursing visits, durable medical equipment, benefits, authorization, adverse-event, patient messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/home-health-medication-management-nursing-visits-durable-medical-equipment-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/home-health-medication-management-nursing-visits-durable-medical-equipment-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md`.
- Added `use-cases/home-health-medication-management-nursing-visits-durable-medical-equipment-benefits-authorization-adverse-event-patient-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Home health medication workflows need episode, referral, plan-of-care,
  medication-list, discrepancy, education, symptom, dose, lab, wound,
  injection, and nurse/pharmacist review receipts.
- Nursing visit workflows need visit, observation, missed-visit, medication
  risk, vital-sign, symptom, reschedule, recipient, and escalation receipts.
- DME workflows need device, supplier, medical necessity, home-safety,
  respiratory medication, supply, cleaning, payer, and reviewer receipts.
- Authorization, messaging, adverse-event, medication-error, and recall
  workflows need service, payer, evidence, authorized-recipient, opt-out, FDA
  source, exposure, severity, and review receipts.

Current counts:

- CapabilityAction entries: `3671`
- Quarantine items: `728`
- Source registry entries: `2320`

Honest gaps:

- No Medicare, CMS, AHRQ, CDC, FDA, DailyMed, RxNorm, MedlinePlus,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, home health agency system, EHR, nursing visit platform, DME
  supplier, payer portal, authorization platform, messaging platform, or
  production care system was called.

Next research slice: remote patient monitoring medication management, connected devices, benefits, authorization, adverse-event, patient messaging, and recall workflows.

## Batch 150 - Remote patient monitoring medication management, connected devices, benefits, authorization, adverse-event, patient messaging, and recall workflows

Completed: `2026-06-10T15:22:07Z`

Research slice: remote patient monitoring medication management, connected devices, benefits, authorization, adverse-event, patient messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/remote-patient-monitoring-medication-management-connected-devices-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/remote-patient-monitoring-medication-management-connected-devices-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md`.
- Added `use-cases/remote-patient-monitoring-medication-management-connected-devices-benefits-authorization-adverse-event-patient-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- RPM onboarding and data workflows need patient, device, consent,
  data-sharing, device identity, data-quality, threshold, observation, and
  reviewer receipts.
- Connected-device medication workflows need reading, trend, medication,
  repeat-measure, artifact, symptom, severity, and clinician/pharmacist review
  receipts.
- Benefit and authorization workflows need service, device, chronic-care,
  evidence, consent, medical necessity, supplier, payer, and care-plan
  receipts.
- Adverse-event, cybersecurity, messaging, recall, and privacy workflows need
  FDA source, device/app version, observation, harm, data-integrity,
  authorized-recipient, opt-out, and reviewer receipts.

Current counts:

- CapabilityAction entries: `3696`
- Quarantine items: `733`
- Source registry entries: `2323`

Honest gaps:

- No Medicare, CMS, FDA, HealthIT.gov, HHS, NIST, DailyMed, RxNorm,
  MedlinePlus, CDC, HealthCare.gov, Twilio, cloud resource, paid API, secret,
  browser, container, RPM platform, connected device, mobile app, EHR, payer
  portal, authorization platform, messaging platform, or production care system
  was called.

Next research slice: telehealth medication management, virtual visits, e-prescribing, benefits, authorization, adverse-event, patient messaging, and recall workflows.

## Batch 151 - Telehealth medication management, virtual visits, e-prescribing, benefits, authorization, adverse-event, patient messaging, and recall workflows

Completed: `2026-06-10T15:36:33Z`

Research slice: telehealth medication management, virtual visits, e-prescribing, benefits, authorization, adverse-event, patient messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/telehealth-medication-management-virtual-visits-e-prescribing-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/telehealth-medication-management-virtual-visits-e-prescribing-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md`.
- Added `use-cases/telehealth-medication-management-virtual-visits-e-prescribing-benefits-authorization-adverse-event-patient-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Telehealth setup needs patient, identity, location, consent, platform,
  privacy, and reviewer receipts.
- Virtual medication and telepharmacy workflows need medication-source,
  symptom, severity, chronic-care, controlled-substance, pharmacist, MTM, and
  prescriber-review receipts.
- E-prescribing workflows need prescription payload, RxNorm, DailyMed,
  allergy, interaction, identity-proofing, routing, refill, change/cancel,
  medication-error, pharmacy, audit, and reviewer receipts.
- Benefit, authorization, adverse-event, messaging, and recall workflows need
  payer, evidence, appeal, FDA source, authorized-recipient, opt-out, product
  match, and pharmacist/clinician review receipts.

Current counts:

- CapabilityAction entries: `3721`
- Quarantine items: `738`
- Source registry entries: `2328`

Honest gaps:

- No Medicare, HHS, HealthIT.gov, HHS OCR, Federal Register, DEA, FDA,
  DailyMed, RxNorm, MedLinePlus, CDC, HealthCare.gov, Twilio, NIST, cloud
  resource, paid API, secret, browser, container, telehealth platform, EHR,
  e-prescribing network, pharmacy, payer portal, authorization platform,
  messaging platform, or production care system was called.

Next research slice: retail clinic medication management, urgent care pharmacy workflows, benefits, authorization, adverse-event, patient messaging, and recall workflows.

## Batch 152 - Retail clinic and urgent care medication management

Completed: `2026-06-10T15:43:02Z`

Research slice: retail clinic medication management, urgent care pharmacy workflows, benefits, authorization, adverse-event, patient messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/retail-clinic-urgent-care-medication-management-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/retail-clinic-urgent-care-medication-management-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md`.
- Added `use-cases/retail-clinic-urgent-care-medication-management-benefits-authorization-adverse-event-patient-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Retail-clinic workflows need visit, place-of-service, test, medication,
  vaccine, VIS, consent, stewardship, and reviewer receipts.
- Urgent-care workflows need acuity, red-flag, sepsis-warning, allergy,
  interaction, prescription, discharge, referral, and escalation receipts.
- Walk-in medication workflows need pediatric, pregnancy/lactation, label,
  vocabulary, caregiver, pharmacist, prescriber, and handoff receipts.
- Benefit, authorization, adverse-event, messaging, and recall workflows need
  payer, service, evidence, appeal, FDA/VAERS source, authorized-recipient,
  opt-out, product match, and reviewer receipts.

Current counts:

- CapabilityAction entries: `3746`
- Quarantine items: `743`
- Source registry entries: `2334`

Honest gaps:

- No Medicare, CMS, CDC, VAERS, FDA, DailyMed, RxNorm, MedLinePlus,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, retail clinic, urgent-care clinic, EHR, e-prescribing network,
  pharmacy, payer portal, authorization platform, messaging platform, or
  production care system was called.

Next research slice: occupational health clinic medication management, workplace injury, testing, benefits, authorization, adverse-event, patient messaging, and recall workflows.

## Batch 153 - Occupational health clinic workplace injury and testing

Completed: `2026-06-10T15:49:41Z`

Research slice: occupational health clinic medication management, workplace injury, testing, benefits, authorization, adverse-event, patient messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/occupational-health-clinic-workplace-injury-testing-benefits-authorization-adverse-event-patient-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/occupational-health-clinic-workplace-injury-testing-benefits-authorization-adverse-event-patient-messaging-recall-worker-actions.md`.
- Added `use-cases/occupational-health-clinic-workplace-injury-testing-benefits-authorization-adverse-event-patient-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Occupational clinic workflows need employee/patient, incident, injury,
  treatment, recordability, hazard, respirator, noise, heat, privacy, and
  reviewer receipts.
- Workplace exposure workflows need source, route, SDS, body-fluid, device,
  medication, symptom, severity, escalation, and reporting receipts.
- Occupational testing workflows need authority, chain-of-custody, specimen,
  MRO, policy, exam-boundary, job-relatedness, accommodation, and privacy
  receipts.
- Benefits, authorization, adverse-event, messaging, and recall workflows need
  injury evidence, treatment, work capacity, payer, FDA source, authorized
  recipient, opt-out, product match, and reviewer receipts.

Current counts:

- CapabilityAction entries: `3771`
- Quarantine items: `748`
- Source registry entries: `2343`

Honest gaps:

- No OSHA, CDC/NIOSH, DOT, SAMHSA, EEOC, DOL, VAERS, FDA, DailyMed, RxNorm,
  MedlinePlus, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, occupational health clinic, employer system, workers' compensation
  system, testing vendor, EHR, pharmacy, payer portal, authorization platform,
  messaging platform, or production care system was called.

Next research slice: school health clinic medication management, student injury, immunization, testing, benefits, authorization, adverse-event, family messaging, and recall workflows.

## Batch 154 - School health clinic student injury immunization testing and family messaging

Completed: `2026-06-10T15:57:48Z`

Research slice: school health clinic medication management, student injury, immunization, testing, benefits, authorization, adverse-event, family messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/school-health-clinic-student-injury-immunization-testing-benefits-authorization-adverse-event-family-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/school-health-clinic-student-injury-immunization-testing-benefits-authorization-adverse-event-family-messaging-recall-worker-actions.md`.
- Added `use-cases/school-health-clinic-student-injury-immunization-testing-benefits-authorization-adverse-event-family-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- School health workflows need student, guardian, visit, school-record,
  health-record, FERPA/HIPAA, consent, medication, emergency action, and
  reviewer receipts.
- Student injury, immunization, and testing workflows need injury, symptom,
  vaccine, test, VIS, VFC, guardian, school attendance, message, and reviewer
  receipts.
- School benefit and authorization workflows need service, eligibility,
  documentation, practitioner, payer, consent, and privacy receipts.
- Adverse-event, messaging, and recall workflows need FDA/VAERS source,
  product or vaccine match, exposed student match, authorized-recipient,
  opt-out, and reviewer receipts.

Current counts:

- CapabilityAction entries: `3796`
- Quarantine items: `753`
- Source registry entries: `2346`

Honest gaps:

- No CDC, CMS, Department of Education, HHS, FDA, DailyMed, RxNorm,
  MedlinePlus, Twilio, VAERS, cloud resource, paid API, secret, browser,
  container, school health clinic, school information system, Medicaid system,
  EHR, pharmacy, payer portal, authorization platform, messaging platform, or
  production care system was called.

Next research slice: college campus health clinic medication management, student injury, immunization, testing, benefits, authorization, adverse-event, messaging, and recall workflows.

## Batch 155 - College campus health clinic student injury immunization testing and messaging

Completed: `2026-06-10T16:05:01Z`

Research slice: college campus health clinic medication management, student injury, immunization, testing, benefits, authorization, adverse-event, messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/college-campus-health-clinic-student-injury-immunization-testing-benefits-authorization-adverse-event-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/college-campus-health-clinic-student-injury-immunization-testing-benefits-authorization-adverse-event-messaging-recall-worker-actions.md`.
- Added `use-cases/college-campus-health-clinic-student-injury-immunization-testing-benefits-authorization-adverse-event-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Campus health workflows need student, visit, education-record,
  health-record, FERPA/HIPAA, consent, confidentiality, crisis escalation, and
  reviewer receipts.
- Injury, medication, immunization, STI, respiratory, contraception, and
  testing workflows need clinical source, medication, vaccine, test, privacy,
  counseling, and reviewer receipts.
- Benefit and authorization workflows need service, payer, authorization,
  evidence, appeal, student-plan, and privacy receipts.
- Adverse-event, messaging, and recall workflows need FDA/VAERS source,
  product or vaccine match, exposed student match, authorized-recipient,
  opt-out, and reviewer receipts.

Current counts:

- CapabilityAction entries: `3821`
- Quarantine items: `758`
- Source registry entries: `2351`

Honest gaps:

- No CDC, Department of Education, HHS, SAMHSA, FDA, DailyMed, RxNorm,
  MedlinePlus, HealthCare.gov, Twilio, VAERS, cloud resource, paid API,
  secret, browser, container, campus health clinic, student information system,
  EHR, pharmacy, payer portal, authorization platform, messaging platform,
  campus safety system, or production care system was called.

Next research slice: correctional health medication management, intake, injury, testing, benefits, authorization, adverse-event, messaging, and recall workflows.

## Batch 156 - Correctional health medication intake injury testing and reentry

Completed: `2026-06-10T16:13:32Z`

Research slice: correctional health medication management, intake, injury, testing, benefits, authorization, adverse-event, messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/correctional-health-medication-intake-injury-testing-benefits-authorization-adverse-event-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/correctional-health-medication-intake-injury-testing-benefits-authorization-adverse-event-messaging-recall-worker-actions.md`.
- Added `use-cases/correctional-health-medication-intake-injury-testing-benefits-authorization-adverse-event-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Correctional intake and clinical workflows need patient, custody, intake,
  medication, risk, infectious-disease, mental-health, substance-use, privacy,
  and reviewer receipts.
- Custody medication and referral workflows need chain-of-custody, property,
  administration, count, formulary, transport, security, and reviewer receipts.
- Release, benefit, authorization, and reentry workflows need release date,
  coverage, special enrollment, prior authorization, payer, referral, consent,
  and handoff receipts.
- Adverse-event, injury, messaging, and recall workflows need FDA/PREA/source
  context, severity, reporting caveat, authorized recipient, opt-out, product
  match, exposure match, and reviewer receipts.

Current counts:

- CapabilityAction entries: `3846`
- Quarantine items: `763`
- Source registry entries: `2359`

Honest gaps:

- No BOP, CDC, PREA Resource Center, HealthCare.gov, SAMHSA, HHS, FDA,
  DailyMed, RxNorm, MedlinePlus, Twilio, cloud resource, paid API, secret,
  browser, container, correctional facility, jail system, prison system, EHR,
  pharmacy, payer portal, authorization platform, messaging platform, or
  production care system was called.

Next research slice: community reentry health medication continuity, benefits, housing, transportation, authorization, adverse-event, messaging, and recall workflows.

## Batch 157 - Community reentry health medication continuity benefits housing transportation and recall

Completed: `2026-06-10T16:23:59Z`

Research slice: community reentry health medication continuity, benefits, housing, transportation, authorization, adverse-event, messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/community-reentry-health-medication-continuity-benefits-housing-transportation-authorization-adverse-event-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/community-reentry-health-medication-continuity-benefits-housing-transportation-authorization-adverse-event-messaging-recall-worker-actions.md`.
- Added `use-cases/community-reentry-health-medication-continuity-benefits-housing-transportation-authorization-adverse-event-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Reentry health workflows need release, medication, coverage, treatment,
  consent, privacy, appointment, pharmacy, and reviewer receipts.
- Benefit workflows need custody/release status, Medicaid or marketplace path,
  SEP, eligibility, evidence, payer, appeal, and renewal receipts.
- Housing and transportation workflows need housing status, voucher or CoC
  referral, medication storage, appointment, pickup, route support, consent,
  and message-boundary receipts.
- Authorization, adverse-event, messaging, and recall workflows need drug,
  clinical need, payer, FDA source, severity, authorized recipient, opt-out,
  product match, exposure match, and reviewer receipts.

Current counts:

- CapabilityAction entries: `3871`
- Quarantine items: `768`
- Source registry entries: `2362`

Honest gaps:

- No BOP, HealthCare.gov, CMS, HUD, SAMHSA, HHS, FDA, DailyMed, RxNorm,
  MedlinePlus, Twilio, cloud resource, paid API, secret, browser, container,
  reentry provider, housing provider, transportation provider, EHR, pharmacy,
  payer portal, authorization platform, messaging platform, or production care
  system was called.

Next research slice: homeless shelter health medication continuity, benefits, housing, transportation, authorization, adverse-event, messaging, and recall workflows.

## Batch 158 - Homeless shelter health medication continuity benefits housing transportation and recall

Completed: `2026-06-10T16:32:09Z`

Research slice: homeless shelter health medication continuity, benefits, housing, transportation, authorization, adverse-event, messaging, and recall workflows.

New actions added: 25.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/homeless-shelter-health-medication-continuity-benefits-housing-transportation-authorization-adverse-event-messaging-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/homeless-shelter-health-medication-continuity-benefits-housing-transportation-authorization-adverse-event-messaging-recall-worker-actions.md`.
- Added `use-cases/homeless-shelter-health-medication-continuity-benefits-housing-transportation-authorization-adverse-event-messaging-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Shelter health workflows need housing status, shelter location, care need,
  consent, privacy, referral, and reviewer receipts.
- Shelter medication workflows need label, RxNorm, storage, pharmacy, coverage,
  monitoring, and contact-boundary receipts.
- Benefits and housing workflows need SEP, payer, eligibility, appeal, CoC,
  voucher, PATH, document, consent, and privacy receipts.
- Transportation, authorization, adverse-event, messaging, and recall workflows
  need appointment, pickup, NEMT caveat, payer, FDA source, severity,
  authorized recipient, opt-out, product match, exposure match, and reviewer
  receipts.

Current counts:

- CapabilityAction entries: `3896`
- Quarantine items: `773`
- Source registry entries: `2365`

Honest gaps:

- No HUD, HRSA, SAMHSA, CMS, HealthCare.gov, HHS, FDA, DailyMed, RxNorm,
  MedlinePlus, Twilio, cloud resource, paid API, secret, browser, container,
  shelter, housing provider, transportation provider, EHR, pharmacy, payer
  portal, authorization platform, messaging platform, or production care system
  was called.

Next research slice: street outreach health medication continuity, benefits, housing, transportation, authorization, adverse-event, messaging, and recall workflows.
