# LLM Endpoint Due Diligence Patterns

Batch 6 selected official free/limited LLM endpoint due diligence with
quarantine as the research slice. The goal was not to endorse free providers;
it was to define repeatable actions that keep agents from treating discovery
claims, free tiers, trial credits, and OpenAI-compatible URLs as trustworthy
runtime capabilities.

Primary official sources:

- GitHub Models billing, responsible-use, and model catalog docs.
- GroqCloud rate limits, OpenAI compatibility, and data docs.
- Gemini API rate limits, terms, and OpenAI compatibility docs.
- Mistral rate-limit tier and legal pages.
- Cerebras rate-limit docs.
- Cloudflare Workers AI overview and pricing docs.
- OpenRouter limits docs.
- Hugging Face Inference Providers pricing docs.
- NVIDIA Build and NIM LLM API docs.
- Together AI billing docs.
- Fireworks pricing and adaptive rate-limit docs.

Secondary discovery-only sources:

- `mnfst/awesome-free-llm-apis`
- `cheahjs/free-llm-api-resources`

These are discovery seeds only. They are not authority for availability,
billing, limits, terms, or safe use.

## New Actions Added

15 source-backed actions were added:

- `llm.official_free_tier_verify`
- `llm.provider_rate_limit_profile`
- `llm.quota_header_capture`
- `llm.model_catalog_snapshot`
- `llm.not_free_or_paid_required_classify`
- `llm.provider_terms_data_use_snapshot`
- `llm.free_tier_budget_guard`
- `llm.rate_limit_backoff_policy`
- `llm.openai_compatibility_lint`
- `llm.prototype_only_route_gate`
- `llm.endpoint_capability_matrix`
- `llm.structured_tool_stream_probe`
- `llm.prompt_cache_pricing_check`
- `llm.multi_provider_fallback_receipt`
- `llm.free_endpoint_quarantine_triage`

## Top Teleon Candidates

| Action | Score | Why it matters |
| --- | ---: | --- |
| `llm.official_free_tier_verify` | 50 | Prevents stale or secondary free-API claims from becoming runtime routes. |
| `llm.provider_rate_limit_profile` | 50 | Converts provider RPM/RPD/TPM/credit semantics into router inputs. |
| `llm.free_tier_budget_guard` | 50 | Prevents accidental spend or unpaid-quota exhaustion. |
| `llm.free_endpoint_quarantine_triage` | 50 | Separates discovery from trust and quarantines shared-key/bypass/unverified claims. |
| `llm.model_catalog_snapshot` | 49 | Keeps model IDs, capabilities, modality, and deprecation status fresh. |
| `llm.provider_terms_data_use_snapshot` | 49 | Blocks sensitive or production data from incompatible unpaid/prototype routes. |
| `llm.multi_provider_fallback_receipt` | 49 | Makes provider fallback auditable instead of hidden router behavior. |

## Key Findings

Free and limited LLM endpoints are not interchangeable:

- GitHub Models includes free rate-limited usage but documents it as
  experimentation/prototyping rather than production use.
- Gemini separates unpaid and paid services, and the terms document data-use
  and region restrictions that matter for routing.
- Mistral documents free mode as limited and intended for evaluation and
  prototyping.
- Groq, Cerebras, OpenRouter, Cloudflare, and Fireworks expose rate-limit,
  quota, credit, or header semantics that should become router evidence.
- Hugging Face Inference Providers provides monthly credits but paid usage
  continues after credits only with purchased credits or billing setup.
- Together AI is not a free endpoint by default in current official docs; it
  requires a minimum credit purchase.

## Quarantine Updates

Four quarantine items were added:

- curated free-LLM list entry without official provider verification
- shared or community LLM API key for free inference
- unlimited free LLM proxy or bypass endpoint
- paid-required endpoint mislabeled as free

## Runtime Decomposition

Common runtime classes:

- `local_function`: official claim classification, adapter linting, budget
  policy checks, terms snapshots.
- `cron_worker`: recurring provider-doc/source snapshots.
- `cloud_function`: endpoint metadata and policy APIs.
- `queue_worker`: quota-aware route checks and fallback receipts.
- `edge_function` or middleware: header capture and budget enforcement near the
  provider call.
- `durable_workflow`: fallback chains and route promotion review.

## Honest Gaps

No provider API was called. No API keys, secrets, cloud resources, containers,
paid APIs, or untrusted code were used. The batch used official docs and
public pages only. Live quota/header probes, endpoint adapters, and model
benchmark harnesses still need separate implementation and approval.

Next research slice: domain-specific business worker actions for finance,
legal, healthcare admin, logistics, support, and GTM operations.
