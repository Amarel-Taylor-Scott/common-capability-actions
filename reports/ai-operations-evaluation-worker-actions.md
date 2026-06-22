# AI Operations Evaluation Worker Actions

Batch completed: `2026-06-09T16:50:26Z`

This batch expands the catalog into AI operations, model and agent evaluation,
prompt/version management, trace capture, human review, labeling, feedback, and
safety/red-team worker actions.

## Sources Searched

- LangSmith evaluation, evaluator concepts, prompt management, annotation queues, and feedback docs.
- MLflow model evaluation and model registry docs.
- Phoenix experiments, prompt testing, observability, and evaluation docs.
- Langfuse prompt-to-trace docs and OpenTelemetry GenAI semantic conventions.
- Ragas, DeepEval, Promptfoo, and Giskard evaluation/red-team docs.
- Humanloop dataset and prompt versioning docs.
- Label Studio task format and task API docs.
- NIST AI RMF, OWASP LLM Top 10, and MLCommons benchmark docs.

## New Actions Added

| Action | Score | Category | Runtime | Why |
| --- | --- | --- | --- | --- |
| `ai.eval_dataset_snapshot` | 50 | benchmark_eval_harness | local_function | Snapshot evaluation datasets with examples, inputs, reference outputs, metadata, version, and source receipts. |
| `ai.eval_case_schema_validate` | 49 | data_validation | local_function | Validate eval examples for required input, reference, metadata, rubric, and expected-output fields before a run. |
| `ai.offline_experiment_run_receipt` | 49 | benchmark_eval_harness | local_job | Run or ingest offline experiments and record dataset, target, evaluator, repetition, concurrency, cache, metric, cost, and trace links. |
| `ai.online_eval_sampling_policy` | 48 | workflow_orchestration | cloud_function | Apply online evaluation filters, sampling rates, cost budgets, privacy redaction, and evaluator routing to production traces. |
| `ai.llm_judge_rubric_score` | 48 | benchmark_eval_harness | local_function | Run rubric-bound LLM-as-judge scoring and emit score, reasoning, threshold, judge model, calibration, and disagreement receipts. |
| `ai.rag_grounding_eval_pack` | 49 | benchmark_eval_harness | local_job | Evaluate RAG answers for context precision, recall, relevance, faithfulness, grounding, and citation/source-span support. |
| `ai.agent_trajectory_tool_eval` | 49 | benchmark_eval_harness | local_job | Evaluate agent traces for tool-call accuracy, goal completion, topic adherence, latency, errors, and excessive agency. |
| `ai.prompt_version_snapshot` | 49 | agent_memory_state | local_function | Snapshot prompt template, variables, model, parameters, tools, environment tag, owner, and version metadata. |
| `ai.prompt_release_gate` | 49 | human_approval_review | local_function | Gate prompt promotion by eval deltas, owner review, environment tag, rollback target, trace links, and policy checks. |
| `ai.prompt_trace_link_receipt` | 48 | context_verification | cloud_function | Link prompt versions to traces, generations, metrics, and evaluations so prompt quality can be tracked over time. |
| `ai.production_trace_capture_policy` | 49 | context_verification | cloud_function | Capture GenAI traces with span, event, metric, model, prompt, token, cost, latency, and redaction policy receipts. |
| `ai.feedback_event_ingest` | 48 | human_approval_review | cloud_function | Ingest user, reviewer, thumbs, categorical, freeform, and pairwise feedback onto traces or eval examples with receipts. |
| `ai.annotation_queue_route` | 50 | human_approval_review | queue_worker | Route traces, outputs, or pairwise comparisons into annotation queues with rubric, reviewer assignment, progress, and export receipts. |
| `ai.labeling_task_batch_create` | 47 | human_approval_review | queue_worker | Create labeling task batches with task JSON, predictions, metadata, instructions, redaction, project, and assignment receipts. |
| `ai.label_consensus_adjudication` | 47 | human_approval_review | local_function | Compute label agreement, reviewer conflicts, adjudication status, and gold-label promotion receipts. |
| `ai.redteam_suite_generate` | 50 | security_compliance | local_job | Generate or ingest red-team test suites mapped to threat categories, probes, targets, policies, and safe-run constraints. |
| `ai.safety_policy_eval_gate` | 50 | security_compliance | local_function | Gate AI deployments against safety benchmarks, policy mappings, risk categories, residual risks, and review decisions. |
| `ai.model_registry_promotion_gate` | 49 | benchmark_eval_harness | local_function | Gate model-version promotion by registry lineage, eval metrics, artifacts, owner approval, stage, and rollback metadata. |
| `ai.experiment_metric_snapshot` | 48 | benchmark_eval_harness | local_function | Snapshot experiment metrics including score summaries, latency, token counts, cost, status, failures, traces, and artifacts. |
| `ai.eval_drift_dataset_refresh` | 48 | context_freshness | cron_worker | Detect production failure patterns, feedback changes, evaluator drift, or dataset coverage gaps and propose eval dataset refreshes. |

## Top Teleon Candidates

- `ai.eval_dataset_snapshot`
- `ai.annotation_queue_route`
- `ai.redteam_suite_generate`
- `ai.safety_policy_eval_gate`
- `ai.eval_case_schema_validate`
- `ai.offline_experiment_run_receipt`
- `ai.agent_trajectory_tool_eval`
- `ai.prompt_version_snapshot`
- `ai.prompt_release_gate`
- `ai.model_registry_promotion_gate`

## Runtime Decomposition

- `local_function` / `local_job`: dataset snapshots, schema validation, rubric scoring, prompt snapshots, metric snapshots.
- `queue_worker`: trace ingestion, feedback routing, eval jobs, red-team suite handling, label/annotation routing.
- `cloud_function`: trace/feedback webhooks, online eval sampling, prompt/experiment metadata intake.
- `durable_workflow`: prompt/model promotion gates, safety gates, annotation queues, eval workflows.
- `human_review`: production promotion, low-confidence labels, sensitive traces, residual risk, red-team execution.

## Quarantine Items Added

- auto-promote prompt, model, or agent version without eval receipt and approval
- LLM-as-judge score treated as ground truth without rubric, calibration, or review path
- production trace, prompt, feedback, or label export containing secrets or PII
- red-team or safety probes executed against live users, live tools, or live customer systems without sandbox approval
- labeling or human-review queue with sensitive examples and no redaction, consent, rubric, or adjudication policy

## Honest Gaps

- No provider API was called.
- No API key, secret, paid API, cloud resource, container, or untrusted code was used.
- No eval engine, label tool, prompt registry, trace system, model registry, or red-team tool was installed or run.
- Entries are source-backed candidate actions; live adapters and harnesses need separate implementation and approval.

Next research slice: product analytics, experimentation, feature flags, personalization, recommendation, notifications, and growth worker actions.
