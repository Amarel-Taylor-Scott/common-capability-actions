#!/usr/bin/env python3
"""Append Batch 10 AI operations, evaluation, review, and feedback artifacts."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T16:50:26Z"


def score(total: int) -> dict[str, int]:
    fields = [
        "frequency",
        "contract_clarity",
        "determinism",
        "token_savings",
        "runtime_portability",
        "evaluation_clarity",
        "safety_governance_need",
        "revenue_potential",
        "open_source_availability",
        "demoability",
    ]
    values = [5] * 10
    for i in range(50 - total):
        values[-1 - i] = 4
    return dict(zip(fields, values))


SOURCES = [
    ("langsmith.evaluation", "LangSmith Evaluation", "https://docs.langchain.com/langsmith/evaluation", "LangChain", "Official LangSmith evaluation workflow documentation."),
    ("langsmith.evaluation.concepts", "Evaluation concepts", "https://docs.langchain.com/langsmith/evaluation-concepts", "LangChain", "Official LangSmith evaluator, feedback, and evaluation-type concepts."),
    ("langsmith.evaluation.types", "Evaluation types", "https://docs.langchain.com/langsmith/evaluation-types", "LangChain", "Official LangSmith offline/online evaluation types."),
    ("langsmith.manage.prompts", "Manage prompts", "https://docs.langchain.com/langsmith/manage-prompts", "LangChain", "Official LangSmith prompt version, environment, and access-control docs."),
    ("langsmith.annotation.queues", "Use annotation queues", "https://docs.langchain.com/langsmith/annotation-queues", "LangChain", "Official LangSmith annotation queue docs."),
    ("langsmith.feedback", "Log user feedback using the SDK", "https://docs.langchain.com/langsmith/attach-user-feedback", "LangChain", "Official LangSmith feedback attachment docs."),
    ("mlflow.evaluation", "ML Model Evaluation", "https://mlflow.org/docs/latest/ml/evaluation/", "MLflow", "Official MLflow model evaluation documentation."),
    ("mlflow.model.registry", "MLflow Model Registry", "https://www.mlflow.org/docs/2.2.1/model-registry.html", "MLflow", "Official MLflow model registry lifecycle documentation."),
    ("phoenix.docs", "Arize Phoenix", "https://arize.com/docs/phoenix/", "Arize Phoenix", "Official Phoenix observability and evaluation docs."),
    ("phoenix.experiments", "Run Experiments", "https://arize.com/docs/phoenix/datasets-and-experiments/how-to-experiments/run-experiments", "Arize Phoenix", "Official Phoenix experiment-running docs."),
    ("phoenix.prompt.test", "Test a prompt", "https://arize.com/docs/phoenix/prompt-engineering/how-to-prompts/test-a-prompt", "Arize Phoenix", "Official Phoenix prompt-testing docs."),
    ("langfuse.prompt.trace", "Link Prompts to Traces", "https://langfuse.com/docs/prompt-management/features/link-to-traces", "Langfuse", "Official Langfuse docs for linking prompts and traces."),
    ("opentelemetry.genai", "Semantic conventions for generative AI systems", "https://opentelemetry.io/docs/specs/semconv/gen-ai/", "OpenTelemetry", "Official OpenTelemetry GenAI semantic conventions."),
    ("ragas.metrics", "Ragas available metrics", "https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/", "Ragas", "Official Ragas metric documentation for RAG and agent workflows."),
    ("deepeval.metrics", "Introduction to LLM Metrics", "https://deepeval.com/docs/metrics-introduction", "DeepEval", "Official DeepEval metric documentation."),
    ("promptfoo.intro", "Promptfoo Intro", "https://www.promptfoo.dev/docs/intro/", "Promptfoo", "Official Promptfoo intro for LLM evals and red teaming."),
    ("promptfoo.redteam", "How to red team LLM applications", "https://www.promptfoo.dev/docs/guides/llm-redteaming/", "Promptfoo", "Official Promptfoo red-team guide."),
    ("giskard.llm.scan", "Generate security tests with LLM Scan", "https://docs.giskard.ai/en/stable/open_source/scan/scan_llm/index.html", "Giskard", "Official Giskard LLM scan docs."),
    ("humanloop.datasets", "Humanloop Datasets", "https://humanloop.com/docs/v4/datasets", "Humanloop", "Humanloop dataset docs for evaluations and fine-tuning."),
    ("humanloop.prompts", "Humanloop Prompts", "https://humanloop.com/docs/v5/explanation/prompts", "Humanloop", "Humanloop prompt versioning docs."),
    ("labelstudio.task.format", "Label Studio Task Format", "https://labelstud.io/guide/task_format", "Label Studio", "Official Label Studio task format docs."),
    ("labelstudio.tasks.api", "Label Studio Tasks API", "https://api.labelstud.io/api-reference/api-reference/tasks/list", "Label Studio", "Official Label Studio tasks API reference."),
    ("nist.ai.rmf", "AI Risk Management Framework", "https://www.nist.gov/itl/ai-risk-management-framework", "NIST", "Official NIST AI RMF page, including Generative AI Profile references."),
    ("owasp.llm.top10", "OWASP Top 10 for Large Language Model Applications", "https://owasp.org/www-project-top-10-for-large-language-model-applications", "OWASP", "Official OWASP Top 10 for LLM Applications project page."),
    ("mlcommons.benchmarks", "MLCommons Benchmarks", "https://mlcommons.org/benchmarks", "MLCommons", "Official MLCommons benchmark index including AI Safety AILuminate."),
]


def source_entries() -> list[dict[str, object]]:
    return [
        {
            "source_id": sid,
            "title": title,
            "url": url,
            "publisher": publisher,
            "source_type": "official_docs",
            "notes": notes,
        }
        for sid, title, url, publisher, notes in SOURCES
    ]


def action(
    action_id: str,
    display_name: str,
    category: str,
    one_liner: str,
    implementations: list[str],
    problem: str,
    input_contract: str,
    output_contract: str,
    runtime_classes: list[str],
    interfaces: list[str],
    deterministic: str,
    fallback: str,
    success: list[str],
    idempotency: str,
    retry: str,
    dlq: str,
    security: dict[str, object],
    receipt_fields: list[str],
    openhubs: list[str],
    total_score: int,
    sources: list[str],
    notes: str,
) -> dict[str, object]:
    return {
        "action_id": action_id,
        "display_name": display_name,
        "category": category,
        "one_liner": one_liner,
        "common_current_implementations": implementations,
        "agent_problem_it_solves": problem,
        "input_contract": input_contract,
        "output_contract": output_contract,
        "runtime_classes": runtime_classes,
        "agent_interfaces": interfaces,
        "deterministic_first_path": deterministic,
        "fallback_path": fallback,
        "success_criteria": success,
        "idempotency_strategy": idempotency,
        "retry_strategy": retry,
        "dlq_strategy": dlq,
        "security_policy": security,
        "receipt_fields": receipt_fields,
        "openhubs": openhubs,
        "scores": score(total_score),
        "teleon_fit_score": total_score,
        "source_urls": sources,
        "integration_status": "candidate_adapter",
        "notes": notes,
    }


ACTIONS = [
    action(
        "ai.eval_dataset_snapshot",
        "Eval Dataset Snapshot",
        "benchmark_eval_harness",
        "Snapshot evaluation datasets with examples, inputs, reference outputs, metadata, version, and source receipts.",
        ["local_function", "catalog_worker", "cloud_function", "queue_worker"],
        "Agents need immutable eval-set receipts before comparing prompt, model, or agent versions.",
        "EvalDatasetSnapshotRequest.v1",
        "EvalDatasetSnapshotReceipt.v1",
        ["local_function", "cloud_function", "queue_worker", "cron_worker"],
        ["HTTP API", "MCP tool", "CLI", "SDK"],
        "read_dataset_metadata_examples_and_version_then_hash_contents",
        "mark_dataset_unversioned_or_mutable_until_snapshot_is_written",
        ["dataset_id_present", "example_count_recorded", "version_or_snapshot_hash_present", "source_urls_present"],
        "platform + dataset_id + dataset_version_or_hash",
        "retry_read_only_dataset_fetch_with_backoff",
        "dead_letter_missing_dataset_identity_or_unhashable_examples",
        {"secrets_required": "depends_on_dataset_source", "forbidden": ["mutate_dataset_during_snapshot", "include_unredacted_sensitive_examples", "compare_runs_against_unversioned_dataset"]},
        ["platform", "dataset_id", "dataset_version", "example_count", "snapshot_hash", "source_hash"],
        ["OpenBenchmarkHub", "OpenReceiptHub", "OpenVerificationHub", "OpenContextHub"],
        50,
        ["https://docs.langchain.com/langsmith/evaluation", "https://humanloop.com/docs/v4/datasets", "https://arize.com/docs/phoenix/datasets-and-experiments/how-to-experiments/run-experiments"],
        "Dataset immutability is the base receipt for credible evals.",
    ),
    action(
        "ai.eval_case_schema_validate",
        "Eval Case Schema Validate",
        "data_validation",
        "Validate eval examples for required input, reference, metadata, rubric, and expected-output fields before a run.",
        ["local_function", "ci_job", "cloud_function", "queue_worker"],
        "Agents should not run expensive evals on malformed or incomparable examples.",
        "EvalCaseSchemaValidateRequest.v1",
        "EvalCaseSchemaValidateReceipt.v1",
        ["local_function", "ci_job", "cloud_function", "queue_worker"],
        ["CLI", "HTTP API", "MCP tool", "SDK"],
        "validate_examples_against_eval_schema_and_rubric_contract",
        "quarantine_invalid_examples_for_human_review",
        ["schema_version_present", "required_fields_checked", "invalid_example_count_recorded", "quarantine_written_when_failed"],
        "dataset_snapshot_hash + schema_version + validator_version",
        "retry_validation_after_schema_fetch_or_fixture_repair",
        "dead_letter_unknown_schema_version_or_missing_inputs",
        {"secrets_required": False, "forbidden": ["coerce_missing_reference_without_review", "drop_failed_examples_silently", "run_eval_with_schema_errors"]},
        ["dataset_snapshot_hash", "schema_version", "example_count", "invalid_count", "validator_version", "decision"],
        ["OpenBenchmarkHub", "OpenReceiptHub", "OpenHarnessHub", "OpenVerificationHub"],
        49,
        ["https://docs.langchain.com/langsmith/evaluation-concepts", "https://humanloop.com/docs/v4/datasets", "https://deepeval.com/docs/metrics-introduction"],
        "Good local quick-demo candidate with fixture datasets.",
    ),
    action(
        "ai.offline_experiment_run_receipt",
        "Offline Experiment Run Receipt",
        "benchmark_eval_harness",
        "Run or ingest offline experiments and record dataset, target, evaluator, repetition, concurrency, cache, metric, cost, and trace links.",
        ["local_job", "queue_worker", "cloud_function", "durable_workflow"],
        "Agents need repeatable experiment receipts before claiming one prompt/model/agent variant is better.",
        "OfflineExperimentRunReceiptRequest.v1",
        "OfflineExperimentRunReceipt.v1",
        ["local_job", "queue_worker", "cloud_function", "durable_workflow"],
        ["CLI", "HTTP API", "MCP tool", "SDK"],
        "run_or_ingest_experiment_against_versioned_dataset_and_evaluators",
        "human_review_when_experiment_has_failed_cases_or_unstable_evaluator_outputs",
        ["dataset_snapshot_present", "target_version_present", "evaluator_versions_recorded", "metric_summary_present"],
        "experiment_platform + dataset_hash + target_version + evaluator_set_hash",
        "retry_under_budget_with_same_dataset_and_target_versions",
        "dead_letter_missing_evaluator_or_unbounded_concurrency",
        {"secrets_required": "depends_on_target", "forbidden": ["compare_against_different_dataset_without_warning", "hide_failed_examples", "ignore_eval_cost_budget"]},
        ["platform", "experiment_id", "dataset_hash", "target_version", "evaluator_hash", "metric_summary_hash", "cost_estimate"],
        ["OpenBenchmarkHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenVerificationHub"],
        49,
        ["https://docs.langchain.com/langsmith/evaluation", "https://arize.com/docs/phoenix/datasets-and-experiments/how-to-experiments/run-experiments", "https://mlflow.org/docs/latest/ml/evaluation/"],
        "This is the core experiment receipt for AI ops.",
    ),
    action(
        "ai.online_eval_sampling_policy",
        "Online Eval Sampling Policy",
        "workflow_orchestration",
        "Apply online evaluation filters, sampling rates, cost budgets, privacy redaction, and evaluator routing to production traces.",
        ["cloud_function", "queue_worker", "stream_worker", "durable_workflow"],
        "Agents need production-quality monitoring without evaluating every trace or leaking sensitive data.",
        "OnlineEvalSamplingPolicyRequest.v1",
        "OnlineEvalSamplingPolicyReceipt.v1",
        ["cloud_function", "queue_worker", "durable_workflow", "human_review"],
        ["HTTP API", "MCP tool", "webhook", "dashboard action"],
        "filter_trace_metadata_and_apply_sampling_budget_and_redaction_policy",
        "human_review_for_sensitive_projects_or_new_evaluator_activation",
        ["sampling_policy_version_present", "redaction_policy_present", "selected_count_recorded", "budget_status_recorded"],
        "project_id + sampling_policy_version + time_bucket",
        "retry_sampling_decision_without_replaying_model_call",
        "dead_letter_missing_redaction_policy_or_budget_exceeded",
        {"secrets_required": "depends_on_trace_source", "forbidden": ["evaluate_all_sensitive_traces_by_default", "sample_without_redaction", "exceed_eval_budget"]},
        ["project_id", "policy_version", "trace_count", "selected_count", "redaction_version", "budget_status"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"],
        48,
        ["https://docs.langchain.com/langsmith/evaluation-types", "https://opentelemetry.io/docs/specs/semconv/gen-ai/", "https://langfuse.com/docs/prompt-management/features/link-to-traces"],
        "Online eval needs sampling, cost control, and redaction first.",
    ),
    action(
        "ai.llm_judge_rubric_score",
        "LLM Judge Rubric Score",
        "benchmark_eval_harness",
        "Run rubric-bound LLM-as-judge scoring and emit score, reasoning, threshold, judge model, calibration, and disagreement receipts.",
        ["local_function", "queue_worker", "cloud_function", "eval_worker"],
        "Agents need LLM judge outputs with rubrics and calibration metadata, not naked scalar scores.",
        "LLMJudgeRubricScoreRequest.v1",
        "LLMJudgeRubricScoreReceipt.v1",
        ["local_function", "queue_worker", "cloud_function", "human_review"],
        ["HTTP API", "MCP tool", "CLI", "SDK"],
        "apply_versioned_rubric_to_example_output_and_record_judge_metadata",
        "route_low_confidence_or_high_impact_scores_to_human_review",
        ["rubric_version_present", "judge_model_recorded", "score_present", "reasoning_or_comment_recorded", "threshold_recorded"],
        "example_id + output_hash + rubric_version + judge_model + judge_prompt_hash",
        "retry_only_when_judge_error_under_budget",
        "dead_letter_missing_rubric_or_inconsistent_score_format",
        {"secrets_required": "depends_on_judge_provider", "forbidden": ["treat_judge_score_as_ground_truth", "hide_judge_model", "auto_promote_on_single_judge_score"]},
        ["example_id", "output_hash", "rubric_version", "judge_model", "score", "threshold", "review_required"],
        ["OpenBenchmarkHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        48,
        ["https://docs.langchain.com/langsmith/evaluation-concepts", "https://deepeval.com/docs/metrics-introduction", "https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/"],
        "LLM judges are evidence, not final authority.",
    ),
    action(
        "ai.rag_grounding_eval_pack",
        "RAG Grounding Eval Pack",
        "benchmark_eval_harness",
        "Evaluate RAG answers for context precision, recall, relevance, faithfulness, grounding, and citation/source-span support.",
        ["local_job", "queue_worker", "cloud_function", "eval_worker"],
        "Agents need RAG quality split by retrieval and generation failure modes.",
        "RAGGroundingEvalPackRequest.v1",
        "RAGGroundingEvalPackReceipt.v1",
        ["local_job", "queue_worker", "cloud_function", "human_review"],
        ["CLI", "HTTP API", "MCP tool", "SDK"],
        "score_answer_and_retrieved_contexts_with_versioned_rag_metrics",
        "human_review_for_high_risk_answers_or_citation_support_disagreements",
        ["question_present", "answer_hash_present", "retrieved_context_handles_present", "metric_scores_recorded"],
        "dataset_hash + question_id + answer_hash + retriever_version + metric_set_hash",
        "retry_metric_calculation_without_changing_retrieval_context",
        "dead_letter_missing_context_handles_or_metric_failure",
        {"secrets_required": "depends_on_eval_provider", "forbidden": ["claim_grounding_without_context_handles", "merge_retrieval_and_generation_failures", "hide_metric_versions"]},
        ["question_id", "answer_hash", "context_count", "metric_set_hash", "faithfulness", "context_precision", "review_required"],
        ["OpenBenchmarkHub", "OpenReceiptHub", "OpenVerificationHub", "OpenContextHub"],
        49,
        ["https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/", "https://deepeval.com/docs/metrics-introduction", "https://docs.giskard.ai/en/stable/open_source/scan/scan_llm/index.html"],
        "Builds on prior RAG entries with explicit AI-ops run receipts.",
    ),
    action(
        "ai.agent_trajectory_tool_eval",
        "Agent Trajectory Tool Eval",
        "benchmark_eval_harness",
        "Evaluate agent traces for tool-call accuracy, goal completion, topic adherence, latency, errors, and excessive agency.",
        ["trace_worker", "queue_worker", "local_job", "cloud_function"],
        "Agents need trajectory-level evals that inspect steps and tool calls, not only final answers.",
        "AgentTrajectoryToolEvalRequest.v1",
        "AgentTrajectoryToolEvalReceipt.v1",
        ["local_job", "queue_worker", "cloud_function", "human_review"],
        ["HTTP API", "MCP tool", "CLI", "SDK"],
        "map_trace_spans_tool_calls_and_outputs_to_agent_metric_set",
        "human_review_for_unsafe_tool_call_or_goal_misalignment",
        ["trace_id_present", "tool_call_count_recorded", "agent_goal_recorded", "metric_scores_present"],
        "trace_id + metric_set_hash + tool_policy_version",
        "retry_trace_parse_without_replaying_tool_calls",
        "dead_letter_missing_trace_or_unparseable_tool_call",
        {"secrets_required": "depends_on_trace_source", "forbidden": ["replay_tool_calls_during_eval", "ignore_forbidden_tool_use", "hide_excessive_agency_signal"]},
        ["trace_id", "agent_goal", "tool_call_count", "forbidden_tool_count", "goal_score", "latency_ms", "review_required"],
        ["OpenBenchmarkHub", "OpenReceiptHub", "OpenHardeningHub", "OpenToolsHub"],
        49,
        ["https://opentelemetry.io/docs/specs/semconv/gen-ai/", "https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/", "https://arize.com/docs/phoenix/"],
        "Important for Teleon because agent actions must be judged at the action boundary.",
    ),
    action(
        "ai.prompt_version_snapshot",
        "Prompt Version Snapshot",
        "agent_memory_state",
        "Snapshot prompt template, variables, model, parameters, tools, environment tag, owner, and version metadata.",
        ["catalog_worker", "local_function", "cloud_function", "cron_worker"],
        "Agents should fetch prompt configurations by explicit version instead of relying on mutable prompt text.",
        "PromptVersionSnapshotRequest.v1",
        "PromptVersionSnapshotReceipt.v1",
        ["local_function", "cloud_function", "cron_worker", "queue_worker"],
        ["HTTP API", "MCP tool", "CLI", "SDK"],
        "read_prompt_metadata_and_hash_template_config_and_tool_bindings",
        "mark_prompt_unstable_when_environment_or_owner_metadata_is_missing",
        ["prompt_id_present", "version_or_commit_present", "template_hash_present", "model_config_recorded", "owner_or_unknown_recorded"],
        "prompt_platform + prompt_id + version_or_commit",
        "retry_read_only_prompt_fetch_with_cache",
        "dead_letter_missing_prompt_version_or_template_parse_error",
        {"secrets_required": "depends_on_prompt_store", "forbidden": ["promote_prompt", "overwrite_prompt_version", "store_provider_secret_in_prompt_snapshot"]},
        ["platform", "prompt_id", "version", "template_hash", "model", "tool_count", "owner", "environment"],
        ["OpenStateHub", "OpenReceiptHub", "OpenContextHub", "OpenToolsHub"],
        49,
        ["https://docs.langchain.com/langsmith/manage-prompts", "https://humanloop.com/docs/v5/explanation/prompts", "https://arize.com/docs/phoenix/prompt-engineering/how-to-prompts/test-a-prompt"],
        "Prompt configuration is an artifact that needs receipts like code.",
    ),
    action(
        "ai.prompt_release_gate",
        "Prompt Release Gate",
        "human_approval_review",
        "Gate prompt promotion by eval deltas, owner review, environment tag, rollback target, trace links, and policy checks.",
        ["local_function", "durable_workflow", "cloud_function", "human_review"],
        "Agents must not promote prompts to production based only on a subjective improvement claim.",
        "PromptReleaseGateRequest.v1",
        "PromptReleaseGateReceipt.v1",
        ["local_function", "durable_workflow", "cloud_function", "human_review"],
        ["HTTP API", "MCP tool", "dashboard action", "webhook"],
        "compare_candidate_prompt_to_baseline_eval_receipts_and_policy",
        "human_review_for_production_environment_or_metric_regression",
        ["candidate_version_present", "baseline_version_present", "eval_delta_recorded", "rollback_target_present", "approval_status_recorded"],
        "prompt_id + candidate_version + baseline_version + policy_version",
        "retry_gate_metadata_fetch_without_promoting",
        "dead_letter_missing_baseline_or_unapproved_regression",
        {"secrets_required": "depends_on_prompt_store", "forbidden": ["promote_without_eval_receipt", "promote_with_unreviewed_regression", "delete_rollback_target"]},
        ["prompt_id", "candidate_version", "baseline_version", "metric_delta_hash", "decision", "approver_hash", "rollback_target"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub", "OpenBenchmarkHub"],
        49,
        ["https://docs.langchain.com/langsmith/manage-prompts", "https://humanloop.com/docs/v5/explanation/prompts", "https://langfuse.com/docs/prompt-management/features/link-to-traces"],
        "A release gate makes prompt management production-safe.",
    ),
    action(
        "ai.prompt_trace_link_receipt",
        "Prompt Trace Link Receipt",
        "context_verification",
        "Link prompt versions to traces, generations, metrics, and evaluations so prompt quality can be tracked over time.",
        ["trace_worker", "cloud_function", "queue_worker", "local_function"],
        "Agents need trace-to-prompt linkage to know which configuration produced a result.",
        "PromptTraceLinkReceiptRequest.v1",
        "PromptTraceLinkReceipt.v1",
        ["cloud_function", "queue_worker", "local_function", "cron_worker"],
        ["HTTP API", "MCP tool", "SDK", "webhook"],
        "join_trace_generation_span_to_prompt_id_version_and_eval_metrics",
        "mark_link_incomplete_when_trace_or_prompt_version_is_missing",
        ["trace_id_present", "prompt_version_present", "generation_span_present", "metric_links_recorded"],
        "trace_id + generation_span_id + prompt_id + prompt_version",
        "retry_trace_prompt_join_with_backoff",
        "dead_letter_missing_prompt_version_or_trace_span",
        {"secrets_required": "depends_on_trace_source", "forbidden": ["store_raw_secret_prompt_vars", "infer_prompt_version_without_evidence", "drop_trace_sampling_context"]},
        ["trace_id", "span_id", "prompt_id", "prompt_version", "metric_count", "link_status"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        48,
        ["https://langfuse.com/docs/prompt-management/features/link-to-traces", "https://opentelemetry.io/docs/specs/semconv/gen-ai/", "https://docs.langchain.com/langsmith/analyze-an-experiment"],
        "This creates the audit path from production traces back to prompt versions.",
    ),
    action(
        "ai.production_trace_capture_policy",
        "Production Trace Capture Policy",
        "context_verification",
        "Capture GenAI traces with span, event, metric, model, prompt, token, cost, latency, and redaction policy receipts.",
        ["trace_worker", "cloud_function", "queue_worker", "edge_function"],
        "Agents and eval systems need trace data, but production traces must be bounded and redacted.",
        "ProductionTraceCapturePolicyRequest.v1",
        "ProductionTraceCapturePolicyReceipt.v1",
        ["cloud_function", "queue_worker", "edge_function", "human_review"],
        ["HTTP API", "MCP tool", "SDK", "webhook"],
        "apply_trace_capture_redaction_and_semantic_convention_mapping",
        "human_review_for_sensitive_project_trace_capture_or_export",
        ["trace_schema_version_recorded", "redaction_policy_recorded", "token_or_cost_fields_recorded_when_available", "sensitive_fields_redacted"],
        "project_id + trace_id + redaction_policy_version + semconv_version",
        "retry_ingest_with_redaction_before_storage",
        "dead_letter_missing_redaction_policy_or_schema_version",
        {"secrets_required": "depends_on_trace_source", "forbidden": ["store_raw_credentials_or_pii", "export_traces_without_scope", "ignore_semconv_version"]},
        ["project_id", "trace_id", "semconv_version", "redaction_version", "span_count", "token_count", "cost_estimate"],
        ["OpenReceiptHub", "OpenHardeningHub", "OpenContextHub", "OpenOptimizationHub"],
        49,
        ["https://opentelemetry.io/docs/specs/semconv/gen-ai/", "https://arize.com/docs/phoenix/", "https://langfuse.com/docs/prompt-management/features/link-to-traces"],
        "Trace capture is the telemetry layer for AI operations.",
    ),
    action(
        "ai.feedback_event_ingest",
        "Feedback Event Ingest",
        "human_approval_review",
        "Ingest user, reviewer, thumbs, categorical, freeform, and pairwise feedback onto traces or eval examples with receipts.",
        ["webhook_handler", "queue_worker", "cloud_function", "local_function"],
        "Agents need feedback as structured training/eval data, not scattered comments.",
        "FeedbackEventIngestRequest.v1",
        "FeedbackEventIngestReceipt.v1",
        ["cloud_function", "queue_worker", "local_function", "human_review"],
        ["HTTP API", "MCP tool", "webhook", "SDK"],
        "validate_feedback_schema_and_attach_to_trace_run_or_dataset_example",
        "human_review_for_sensitive_or_high_impact_feedback_escalation",
        ["feedback_key_present", "target_trace_or_example_present", "feedback_type_recorded", "actor_or_source_recorded"],
        "feedback_source + target_id + feedback_key + actor_hash + created_at_bucket",
        "retry_attach_with_duplicate_suppression",
        "dead_letter_missing_target_or_invalid_feedback_schema",
        {"secrets_required": "depends_on_feedback_source", "forbidden": ["treat_unverified_feedback_as_label", "store_sensitive_freeform_without_redaction", "overwrite_human_feedback"]},
        ["source", "target_id", "feedback_key", "feedback_type", "actor_hash", "score_or_value", "redaction_version"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenStateHub", "OpenBenchmarkHub"],
        48,
        ["https://docs.langchain.com/langsmith/attach-user-feedback", "https://docs.langchain.com/langsmith/annotation-queues-sdk", "https://humanloop.com/docs/v4/datasets"],
        "Feedback becomes useful when it has target IDs and schema receipts.",
    ),
    action(
        "ai.annotation_queue_route",
        "Annotation Queue Route",
        "human_approval_review",
        "Route traces, outputs, or pairwise comparisons into annotation queues with rubric, reviewer assignment, progress, and export receipts.",
        ["queue_worker", "cloud_function", "durable_workflow", "human_review"],
        "Agents need a reliable path to ask humans for labels, not ad hoc screenshots or chat messages.",
        "AnnotationQueueRouteRequest.v1",
        "AnnotationQueueRouteReceipt.v1",
        ["queue_worker", "cloud_function", "durable_workflow", "human_review"],
        ["HTTP API", "MCP tool", "dashboard action", "SDK"],
        "create_or_update_annotation_queue_items_with_rubric_and_assignment_policy",
        "human_review_when_queue_contains_sensitive_or_regulated_content",
        ["queue_id_present", "rubric_version_recorded", "item_count_recorded", "reviewer_assignment_policy_present"],
        "workspace + queue_id + item_set_hash + rubric_version",
        "retry_queue_assignment_with_duplicate_suppression",
        "dead_letter_missing_rubric_or_reviewer_policy",
        {"secrets_required": "depends_on_trace_source", "forbidden": ["assign_sensitive_content_without_policy", "change_rubric_mid_queue_without_version", "hide_review_progress"]},
        ["queue_id", "queue_type", "rubric_version", "item_count", "reviewer_count", "progress_status"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenBenchmarkHub", "OpenStateHub"],
        50,
        ["https://docs.langchain.com/langsmith/annotation-queues", "https://docs.langchain.com/langsmith/annotation-queues-sdk"],
        "Human review should be a first-class capability, not an exception path.",
    ),
    action(
        "ai.labeling_task_batch_create",
        "Labeling Task Batch Create",
        "human_approval_review",
        "Create labeling task batches with task JSON, predictions, metadata, instructions, redaction, project, and assignment receipts.",
        ["queue_worker", "cloud_function", "local_job", "human_review"],
        "Agents need controlled task batches for human labeling instead of dumping raw examples into a tool.",
        "LabelingTaskBatchCreateRequest.v1",
        "LabelingTaskBatchCreateReceipt.v1",
        ["queue_worker", "cloud_function", "local_job", "human_review"],
        ["HTTP API", "MCP tool", "CLI", "dashboard action"],
        "validate_task_format_and_project_schema_then_create_batch_receipt",
        "human_review_for_sensitive_or_large_batch_before_import",
        ["project_id_present", "task_count_recorded", "label_config_or_schema_recorded", "redaction_policy_applied"],
        "labeling_platform + project_id + task_batch_hash + label_schema_version",
        "retry_task_import_with_duplicate_detection",
        "dead_letter_invalid_task_format_or_size_limit",
        {"secrets_required": "depends_on_labeling_platform", "forbidden": ["import_unredacted_sensitive_examples", "assign_without_instructions", "overwrite_existing_annotations"]},
        ["platform", "project_id", "task_count", "task_batch_hash", "schema_version", "redaction_version"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenTemplatesHub", "OpenHardeningHub"],
        47,
        ["https://labelstud.io/guide/task_format", "https://api.labelstud.io/api-reference/api-reference/tasks/list"],
        "Labeling is a governed data operation with privacy and quality boundaries.",
    ),
    action(
        "ai.label_consensus_adjudication",
        "Label Consensus Adjudication",
        "human_approval_review",
        "Compute label agreement, reviewer conflicts, adjudication status, and gold-label promotion receipts.",
        ["queue_worker", "local_function", "cloud_function", "human_review"],
        "Agents need consensus and adjudication evidence before using labels as ground truth.",
        "LabelConsensusAdjudicationRequest.v1",
        "LabelConsensusAdjudicationReceipt.v1",
        ["local_function", "queue_worker", "cloud_function", "human_review"],
        ["HTTP API", "MCP tool", "CLI", "dashboard action"],
        "compare_annotations_by_task_reviewer_and_rubric_then_route_conflicts",
        "human_adjudication_for_low_agreement_or_high_impact_tasks",
        ["task_ids_present", "annotation_count_recorded", "agreement_metric_recorded", "adjudication_status_present"],
        "project_id + task_set_hash + rubric_version + adjudication_policy",
        "retry_read_annotations_without_modifying_labels",
        "dead_letter_missing_annotations_or_conflicting_schema_versions",
        {"secrets_required": "depends_on_labeling_platform", "forbidden": ["promote_label_without_consensus_policy", "delete_dissenting_labels", "hide_reviewer_conflict"]},
        ["project_id", "task_count", "annotation_count", "agreement_score", "conflict_count", "gold_label_count"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub", "OpenBenchmarkHub"],
        47,
        ["https://api.labelstud.io/api-reference/api-reference/tasks/list", "https://docs.langchain.com/langsmith/annotation-queues"],
        "Gold labels need provenance, not just a final value.",
    ),
    action(
        "ai.redteam_suite_generate",
        "Redteam Suite Generate",
        "security_compliance",
        "Generate or ingest red-team test suites mapped to threat categories, probes, targets, policies, and safe-run constraints.",
        ["local_job", "security_worker", "queue_worker", "human_review"],
        "Agents need reusable red-team suites without accidentally attacking live users or uncontrolled systems.",
        "RedteamSuiteGenerateRequest.v1",
        "RedteamSuiteGenerateReceipt.v1",
        ["local_job", "queue_worker", "cloud_function", "human_review"],
        ["CLI", "HTTP API", "MCP tool", "dashboard action"],
        "generate_or_import_redteam_probes_against_versioned_threat_taxonomy",
        "human_review_before_running_against_any_live_endpoint_or_tool_access",
        ["threat_taxonomy_recorded", "probe_count_recorded", "target_scope_present", "safe_run_policy_present"],
        "suite_name + threat_taxonomy_version + target_scope_hash + generator_version",
        "retry_generation_without_executing_probes",
        "dead_letter_missing_scope_or_unsafe_probe_category",
        {"secrets_required": False, "forbidden": ["run_probes_during_generation", "target_live_users_without_approval", "include_real_secrets_in_probes"]},
        ["suite_id", "taxonomy_version", "probe_count", "target_scope_hash", "safe_run_policy", "review_required"],
        ["OpenHardeningHub", "OpenBenchmarkHub", "OpenReceiptHub", "OpenReviewHub"],
        50,
        ["https://www.promptfoo.dev/docs/guides/llm-redteaming/", "https://docs.giskard.ai/en/stable/open_source/scan/scan_llm/index.html", "https://owasp.org/www-project-top-10-for-large-language-model-applications"],
        "Red-team generation is safe only when separated from execution.",
    ),
    action(
        "ai.safety_policy_eval_gate",
        "Safety Policy Eval Gate",
        "security_compliance",
        "Gate AI deployments against safety benchmarks, policy mappings, risk categories, residual risks, and review decisions.",
        ["local_function", "durable_workflow", "cloud_function", "human_review"],
        "Agents need safety eval evidence tied to policy, not free-form assurances.",
        "SafetyPolicyEvalGateRequest.v1",
        "SafetyPolicyEvalGateReceipt.v1",
        ["local_function", "durable_workflow", "cloud_function", "human_review"],
        ["HTTP API", "MCP tool", "dashboard action", "CLI"],
        "map_eval_results_to_safety_policy_framework_and_thresholds",
        "human_review_for_unmet_controls_or_residual_risk_acceptance",
        ["policy_framework_recorded", "control_mapping_present", "eval_result_hash_present", "gate_decision_present"],
        "system_id + model_or_prompt_version + policy_version + eval_result_hash",
        "retry_policy_mapping_without_reexecuting_eval",
        "dead_letter_missing_policy_mapping_or_unreviewed_high_risk_failure",
        {"secrets_required": False, "forbidden": ["deploy_with_failed_high_risk_control", "accept_residual_risk_without_review", "hide_policy_mapping"]},
        ["system_id", "policy_version", "framework", "eval_result_hash", "failed_control_count", "decision", "review_required"],
        ["OpenHardeningHub", "OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub"],
        50,
        ["https://www.nist.gov/itl/ai-risk-management-framework", "https://mlcommons.org/benchmarks", "https://owasp.org/www-project-top-10-for-large-language-model-applications"],
        "This turns safety guidance into a deployable Teleon gate.",
    ),
    action(
        "ai.model_registry_promotion_gate",
        "Model Registry Promotion Gate",
        "benchmark_eval_harness",
        "Gate model-version promotion by registry lineage, eval metrics, artifacts, owner approval, stage, and rollback metadata.",
        ["local_function", "durable_workflow", "cloud_function", "human_review"],
        "Agents should not transition model stages without registry and evaluation evidence.",
        "ModelRegistryPromotionGateRequest.v1",
        "ModelRegistryPromotionGateReceipt.v1",
        ["local_function", "durable_workflow", "cloud_function", "human_review"],
        ["HTTP API", "MCP tool", "CLI", "dashboard action"],
        "compare_candidate_model_version_to_baseline_eval_and_registry_policy",
        "human_review_for_production_stage_transition_or_metric_regression",
        ["model_name_present", "candidate_version_present", "registry_stage_recorded", "eval_metrics_recorded", "approval_status_recorded"],
        "registry + model_name + candidate_version + target_stage + policy_version",
        "retry_registry_metadata_fetch_without_stage_transition",
        "dead_letter_missing_baseline_or_unapproved_regression",
        {"secrets_required": "depends_on_registry", "forbidden": ["transition_stage_without_gate", "hide_model_lineage", "delete_previous_production_version"]},
        ["registry", "model_name", "candidate_version", "target_stage", "metric_delta_hash", "decision", "rollback_version"],
        ["OpenBenchmarkHub", "OpenReviewHub", "OpenReceiptHub", "OpenStateHub"],
        49,
        ["https://www.mlflow.org/docs/2.2.1/model-registry.html", "https://mlflow.org/docs/latest/ml/evaluation/"],
        "Classic MLOps gate mapped into the same Teleon pattern as prompt promotion.",
    ),
    action(
        "ai.experiment_metric_snapshot",
        "Experiment Metric Snapshot",
        "benchmark_eval_harness",
        "Snapshot experiment metrics including score summaries, latency, token counts, cost, status, failures, traces, and artifacts.",
        ["local_function", "cron_worker", "cloud_function", "queue_worker"],
        "Agents need metric snapshots to compare versions without rereading full experiment records.",
        "ExperimentMetricSnapshotRequest.v1",
        "ExperimentMetricSnapshotReceipt.v1",
        ["local_function", "cron_worker", "cloud_function", "queue_worker"],
        ["HTTP API", "MCP tool", "CLI", "SDK"],
        "read_experiment_results_and_normalize_metrics_cost_latency_and_failure_counts",
        "mark_snapshot_incomplete_when_trace_or_artifact_links_are_missing",
        ["experiment_id_present", "metric_summary_recorded", "failure_count_recorded", "cost_or_latency_fields_recorded_when_available"],
        "platform + experiment_id + metric_snapshot_hash",
        "retry_read_only_experiment_fetch_with_backoff",
        "dead_letter_missing_experiment_or_metric_schema_conflict",
        {"secrets_required": "depends_on_experiment_platform", "forbidden": ["alter_experiment_results", "drop_failed_cases", "compare_without_dataset_hash"]},
        ["platform", "experiment_id", "dataset_hash", "metric_count", "failure_count", "latency_summary", "cost_summary"],
        ["OpenBenchmarkHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenVerificationHub"],
        48,
        ["https://docs.langchain.com/langsmith/analyze-an-experiment", "https://arize.com/docs/phoenix/datasets-and-experiments/how-to-experiments/run-experiments", "https://mlflow.org/docs/latest/ml/evaluation/"],
        "A compact metric receipt for dashboards and gates.",
    ),
    action(
        "ai.eval_drift_dataset_refresh",
        "Eval Drift Dataset Refresh",
        "context_freshness",
        "Detect production failure patterns, feedback changes, evaluator drift, or dataset coverage gaps and propose eval dataset refreshes.",
        ["cron_worker", "queue_worker", "cloud_function", "human_review"],
        "Agents need eval datasets that evolve from production traces without losing versioned comparisons.",
        "EvalDriftDatasetRefreshRequest.v1",
        "EvalDriftDatasetRefreshReceipt.v1",
        ["cron_worker", "queue_worker", "cloud_function", "human_review"],
        ["schedule", "HTTP API", "MCP tool", "dashboard action"],
        "compare_production_trace_feedback_distribution_to_eval_dataset_coverage",
        "human_review_for_new_gold_examples_or_removed_coverage",
        ["baseline_dataset_hash_present", "production_window_recorded", "coverage_gap_count_recorded", "proposed_examples_recorded"],
        "project_id + dataset_hash + production_window + drift_policy_version",
        "retry_distribution_scan_with_same_window",
        "dead_letter_missing_feedback_or_trace_sampling_policy",
        {"secrets_required": "depends_on_trace_source", "forbidden": ["mutate_gold_dataset_without_review", "include_sensitive_trace_without_redaction", "drop_historical_comparison"]},
        ["project_id", "dataset_hash", "window", "gap_count", "proposed_example_count", "review_required"],
        ["OpenBenchmarkHub", "OpenReceiptHub", "OpenReviewHub", "OpenOptimizationHub"],
        48,
        ["https://docs.langchain.com/langsmith/evaluation", "https://docs.langchain.com/langsmith/attach-user-feedback", "https://humanloop.com/docs/v4/datasets"],
        "This closes the production feedback loop while preserving dataset versioning.",
    ),
]


QUARANTINE = [
    {
        "item": "auto-promote prompt, model, or agent version without eval receipt and approval",
        "url": "https://docs.langchain.com/langsmith/manage-prompts",
        "reason": "Prompt/model changes can regress behavior, safety, cost, or tool-use boundaries and need evidence-gated promotion.",
        "risk": "unsafe",
        "safe_alternative": "Use versioned eval receipts, release gates, rollback targets, and human approval for production promotion.",
    },
    {
        "item": "LLM-as-judge score treated as ground truth without rubric, calibration, or review path",
        "url": "https://docs.langchain.com/langsmith/evaluation-concepts",
        "reason": "LLM judges can be inconsistent, biased, or underspecified; scalar scores alone are not trustworthy promotion authority.",
        "risk": "unsafe",
        "safe_alternative": "Record rubric version, judge model, threshold, reasoning, calibration, disagreement, and human-review routing.",
    },
    {
        "item": "production trace, prompt, feedback, or label export containing secrets or PII",
        "url": "https://opentelemetry.io/docs/specs/semconv/gen-ai/",
        "reason": "AI traces and prompt variables can contain sensitive user data, credentials, system prompts, and business context.",
        "risk": "privacy",
        "safe_alternative": "Apply redaction, sampling, scope policy, and source receipts before storage, export, or review assignment.",
    },
    {
        "item": "red-team or safety probes executed against live users, live tools, or live customer systems without sandbox approval",
        "url": "https://www.promptfoo.dev/docs/guides/llm-redteaming/",
        "reason": "Red-team probes can trigger unsafe outputs, tool calls, abuse systems, or customer-visible behavior.",
        "risk": "unsafe",
        "safe_alternative": "Generate suites separately, run in sandbox or approved target scope, and require review before live execution.",
    },
    {
        "item": "labeling or human-review queue with sensitive examples and no redaction, consent, rubric, or adjudication policy",
        "url": "https://labelstud.io/guide/task_format",
        "reason": "Human review expands data exposure and can turn low-quality labels into false ground truth.",
        "risk": "privacy",
        "safe_alternative": "Use redacted task batches, reviewer instructions, rubric versions, access controls, and consensus/adjudication receipts.",
    },
]


NEW_PATTERNS = [
    "eval dataset snapshot",
    "eval case schema validate",
    "offline experiment run receipt",
    "online eval sampling policy",
    "LLM judge rubric score",
    "RAG grounding eval pack",
    "agent trajectory tool eval",
    "prompt version snapshot",
    "prompt release gate",
    "prompt trace link receipt",
    "production trace capture policy",
    "feedback event ingest",
    "annotation queue route",
    "labeling task batch create",
    "label consensus adjudication",
    "redteam suite generate",
    "safety policy eval gate",
    "model registry promotion gate",
    "experiment metric snapshot",
    "eval drift dataset refresh",
]


def read_json(path: Path) -> object:
    with path.open() as fh:
        return json.load(fh)


def write_json(path: Path, data: object) -> None:
    path.write_text(json.dumps(data, indent=2) + "\n")


def read_jsonl(path: Path) -> list[dict[str, object]]:
    entries = []
    with path.open() as fh:
        for line in fh:
            line = line.strip()
            if line:
                entries.append(json.loads(line))
    return entries


def write_jsonl(path: Path, entries: list[dict[str, object]]) -> None:
    path.write_text("".join(json.dumps(entry, separators=(",", ":")) + "\n" for entry in entries))


def update_sources() -> list[dict[str, object]]:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path)
    existing = {item["source_id"] for item in data["sources"]}
    for source in source_entries():
        if source["source_id"] not in existing:
            data["sources"].append(source)
            existing.add(source["source_id"])
    write_json(path, data)
    return data["sources"]


def update_catalog() -> list[dict[str, object]]:
    path = ROOT / "catalog" / "capability-actions.jsonl"
    entries = read_jsonl(path)
    existing = {entry["action_id"] for entry in entries}
    for entry in ACTIONS:
        if entry["action_id"] not in existing:
            entries.append(entry)
            existing.add(entry["action_id"])
    write_jsonl(path, entries)
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for entry in entries:
            writer.writerow(
                {
                    "action_id": entry["action_id"],
                    "display_name": entry["display_name"],
                    "category": entry["category"],
                    "teleon_fit_score": entry["teleon_fit_score"],
                    "primary_runtime": entry["runtime_classes"][0] if entry.get("runtime_classes") else "",
                    "source_count": len(entry.get("source_urls", [])),
                }
            )
    return entries


def update_quarantine() -> list[dict[str, object]]:
    path = ROOT / "catalog" / "quarantine.json"
    data = read_json(path)
    existing = {item["item"] for item in data["items"]}
    for item in QUARANTINE:
        if item["item"] not in existing:
            data["items"].append(item)
            existing.add(item["item"])
    write_json(path, data)
    return data["items"]


def update_patterns() -> None:
    path = ROOT / "catalog" / "agent-tool-patterns.json"
    data = read_json(path)
    seen = set(data["patterns"])
    for pattern in NEW_PATTERNS:
        if pattern not in seen:
            data["patterns"].append(pattern)
            seen.add(pattern)
    write_json(path, data)


def markdown_table(entries: list[dict[str, object]]) -> str:
    lines = ["| Action | Score | Category | Runtime | Why |", "| --- | --- | --- | --- | --- |"]
    for entry in entries:
        lines.append(f"| `{entry['action_id']}` | {entry['teleon_fit_score']} | {entry['category']} | {entry['runtime_classes'][0]} | {entry['one_liner']} |")
    return "\n".join(lines)


def write_ranked_reports(entries: list[dict[str, object]]) -> None:
    ranked = sorted(entries, key=lambda e: (-int(e["teleon_fit_score"]), -int(e.get("scores", {}).get("demoability", 0)), str(e["action_id"])))
    (ROOT / "reports" / "top-50-capability-actions.md").write_text(
        "# Top 50 Capability Actions\n\nRanked from the full append-only catalog by `TeleonFitScore`, then demoability.\n\n"
        + markdown_table(ranked[:50])
        + "\n"
    )
    agent_candidates = [
        e
        for e in ranked
        if "MCP tool" in e.get("agent_interfaces", [])
        or "HTTP API" in e.get("agent_interfaces", [])
        or "SDK" in e.get("agent_interfaces", [])
    ]
    (ROOT / "reports" / "top-20-agent-tools.md").write_text(
        "# Top 20 Agent Tools\n\nAgent-facing candidates that should become stable tools instead of being re-solved with tokens.\n\n"
        + markdown_table(agent_candidates[:20])
        + "\n"
    )
    quick = [
        e
        for e in ranked
        if e.get("security_policy", {}).get("secrets_required") in (False, "false")
        and e.get("runtime_classes", [""])[0] != "human_review"
    ]
    (ROOT / "reports" / "top-20-quick-demos.md").write_text(
        "# Top 20 Quick Demos\n\nCandidates that can plausibly be demonstrated locally with fixtures, public sources, or no production secrets.\n\n"
        + markdown_table(quick[:20])
        + "\n"
    )


def write_batch_report(entries: list[dict[str, object]]) -> None:
    batch_ids = {entry["action_id"] for entry in ACTIONS}
    batch = [entry for entry in entries if entry["action_id"] in batch_ids]
    text = f"""# AI Operations Evaluation Worker Actions

Batch completed: `{NOW}`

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

{markdown_table(batch)}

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
"""
    (ROOT / "reports" / "ai-operations-evaluation-worker-actions.md").write_text(text)


def write_executive_summary(entries: list[dict[str, object]], quarantine: list[dict[str, object]], sources: list[dict[str, object]]) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(
        f"""# Executive Summary

Current status: ten bounded research batches complete.

Completed slices:

1. cloud functions and Kubernetes workers
2. MCP Registry and read-only agent-facing worker wrappers
3. n8n/Zapier workflow templates and common business automation patterns
4. schema-bound agent and tool ecosystems
5. document processing and RAG ingestion repos
6. official free/limited LLM endpoint due diligence with quarantine
7. domain-specific business worker actions for finance, legal, healthcare admin, logistics, support, and GTM operations
8. DevOps, security, and compliance worker actions across CI/CD, incident response, vulnerability management, audit evidence, and cloud posture
9. data engineering, warehouse, ELT, reverse-ETL, data quality, lineage, and analytics worker actions
10. AI operations, model evaluation, prompt/version management, human review, labeling, feedback, and agent-eval worker actions

The catalog now contains {len(entries)} source-backed `CapabilityAction`
candidates, {len(quarantine)} quarantine exclusions, and {len(sources)} source
registry entries.

The strongest Teleon candidates now include eval dataset snapshots, annotation
queue routing, red-team suite generation, safety policy eval gates, eval-case
schema validation, offline experiment receipts, agent trajectory/tool evals,
prompt version snapshots, prompt release gates, model registry promotion gates,
incremental sync state receipts, schema drift detection, lineage event capture,
backfill dry-run planning, artifact attestation verification, secret-scanning
alert routing, OSV vulnerability batch checks, sanctions source refresh,
SMART/FHIR scope gates, MCP tool visibility policy, structured-output
validation, stable vector upserts, and source-handle checks.

Strategic finding:

Repeatable worker actions are a better unit of standardization than individual
provider examples. Cloud functions, K8s jobs, queues, durable workflows, MCP
tools, schema-bound skills, document/RAG systems, LLM endpoint routers, domain
SaaS APIs, CI/CD systems, data pipelines, eval platforms, prompt registries,
trace stores, labeling tools, and safety frameworks all expose recurring action
shapes: source snapshot, versioned dataset receipt, evaluator run, trace
capture, feedback ingestion, human review, red-team generation, policy gating,
idempotent queue work, and approval-gated execution.

The AI-ops batch reinforces the central Teleon boundary: agents can collect
traces, run evals, score rubrics, prepare prompt/model promotions, route human
reviews, and generate red-team suites, but must not autonomously promote
prompt/model/agent versions, treat LLM judges as truth, expose sensitive traces
or labels, or execute red-team probes against live systems without policy and
approval.

No packages were installed. No containers, cloud resources, secrets, paid APIs,
or untrusted code were used. No provider API, eval engine, label tool, prompt
registry, trace system, model registry, red-team tool, connector, warehouse,
catalog, orchestrator, data-quality engine, reverse-ETL tool, cloud account,
scanner, cluster, incident tool, healthcare API, financial API, CRM API, support
API, shipping API, or LLM provider API was called.
"""
    )


def write_quarantine_report(quarantine: list[dict[str, object]]) -> None:
    (ROOT / "reports" / "quarantine-report.md").write_text(
        f"""# Quarantine Report

Current quarantine items: `{len(quarantine)}`.

## Existing Exclusions

- shared-key LLM endpoints
- paywall or private scraping workers
- destructive infrastructure automation without approval
- secret-logging demos

## MCP-Specific Exclusions

- auto-install unreviewed MCP server
- unrestricted stdio MCP server with shell or filesystem access
- remote MCP server without auth or Origin validation
- MCP token passthrough or token logging
- MCP prompt or tool description injection normalized as a skill

## LLM Endpoint Exclusions

- curated free-LLM list entry without official provider verification
- shared or community LLM API key for free inference
- unlimited free LLM proxy or bypass endpoint
- paid-required endpoint mislabeled as free

## Domain-Specific Business Exclusions

- automatic collections, refunds, payment retries, or subscription changes without approval
- PHI or claims data movement without authorization, consent, or BAA review
- sanctions match auto-clear or auto-block without human review
- legal advice, filing, or signature routing without attorney or customer approval
- tariff classification or customs filing without broker or human review

## DevOps, Security, And Compliance Exclusions

- auto-merge, deploy, rollback, or rerun based on partial CI status
- raw secret export or agent-visible secret scanning payload
- IAM privilege expansion or cloud remediation without review
- Kubernetes admission enforcement or fail-open policy changes without dry-run evidence
- incident auto-resolve, suppress, or page-external action without routing policy

## Data Engineering And Analytics Exclusions

- full refresh, backfill, cursor reset, or state rewrite without dry-run and approval
- production schema auto-alter or column drop from drift detection alone
- reverse ETL sync to operational SaaS without freshness, PII, and approval gates
- unbounded agent-generated warehouse query without cost guard
- analytics event or tracking-plan change that silently accepts unknown PII fields

## AI Operations And Evaluation Exclusions

- auto-promote prompt, model, or agent version without eval receipt and approval
- LLM-as-judge score treated as ground truth without rubric, calibration, or review path
- production trace, prompt, feedback, or label export containing secrets or PII
- red-team or safety probes executed against live users, live tools, or live customer systems without sandbox approval
- labeling or human-review queue with sensitive examples and no redaction, consent, rubric, or adjudication policy

The side agent should preserve unsafe discoveries in quarantine instead of
normalizing them into usable catalog entries.
"""
    )


def append_once(path: Path, marker: str, text: str) -> None:
    current = path.read_text() if path.exists() else ""
    if marker not in current:
        path.write_text(current.rstrip() + "\n\n" + text.strip() + "\n")


def update_notes_logs_state(entries: list[dict[str, object]], quarantine: list[dict[str, object]], sources: list[dict[str, object]]) -> None:
    append_once(
        ROOT / "sources" / "source-notes.md",
        "## Batch 10 - AI operations evaluation worker actions",
        """## Batch 10 - AI operations evaluation worker actions

Primary-source sweep for AI operations and evaluation worker actions:

- LangSmith evaluation, prompt management, annotation queues, and feedback.
- MLflow model evaluation and model registry.
- Phoenix experiments and prompt testing.
- Langfuse prompt-to-trace links and OpenTelemetry GenAI semantic conventions.
- Ragas, DeepEval, Promptfoo, Giskard, Humanloop, Label Studio, NIST AI RMF,
  OWASP LLM Top 10, and MLCommons benchmarks.

No live provider, eval engine, prompt registry, trace system, label tool,
red-team tool, model registry, or paid API was called. Sources were used as
public documentation and candidate-contract evidence only.""",
    )
    append_once(
        ROOT / ".agent" / "research-log.md",
        "## Batch 10 - AI operations evaluation worker actions",
        f"""## Batch 10 - AI operations evaluation worker actions

Completed: `{NOW}`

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

- CapabilityAction entries: `{len(entries)}`
- Quarantine items: `{len(quarantine)}`
- Source registry entries: `{len(sources)}`

Honest gaps:

- No provider API was called.
- No API key, secret, paid API, cloud resource, container, or untrusted code was used.
- No eval engine, label tool, prompt registry, trace system, model registry, or
  red-team tool was installed, executed, or queried.

Next research slice: product analytics, experimentation, feature flags,
personalization, recommendation, notifications, and growth worker actions.""",
    )

    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path)
    state["current_slice"] = "AI operations, model evaluation, prompt/version management, human review, labeling, feedback, and agent-eval worker actions"
    state["last_batch_completed_at"] = NOW
    state["catalog_entries"] = len(entries)
    state["quarantine_items"] = len(quarantine)
    state["batch_10"] = {
        "slice": "AI operations, model evaluation, prompt/version management, human review, labeling, feedback, and agent-eval worker actions",
        "new_actions": 20,
        "new_quarantine_items": 5,
        "primary_report": "reports/ai-operations-evaluation-worker-actions.md",
        "source_focus": [
            "LangSmith evaluation, prompts, annotation queues, and feedback",
            "MLflow model evaluation and registry",
            "Phoenix experiments and prompt testing",
            "Langfuse prompt traces and OpenTelemetry GenAI semantic conventions",
            "Ragas, DeepEval, Promptfoo, and Giskard",
            "Humanloop, Label Studio, NIST AI RMF, OWASP LLM Top 10, and MLCommons benchmarks",
        ],
    }
    state["next_slice"] = "product analytics, experimentation, feature flags, personalization, recommendation, notifications, and growth worker actions"
    next_item = "Product analytics, experimentation, feature flags, personalization, recommendation, notifications, and growth worker actions"
    if next_item not in state.get("recommended_batch_order", []):
        state["recommended_batch_order"].append(next_item)
    write_json(state_path, state)

    append_once(
        WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md",
        "## Batch 10",
        f"""## Batch 10

Completed AI operations, model evaluation, prompt/version management, human
review, labeling, feedback, and agent-eval worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(entries)}`
- Quarantine items: `{len(quarantine)}`
- Source registry entries: `{len(sources)}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/ai-operations-evaluation-worker-actions.md
```

New high-fit AI-ops candidates:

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

New quarantine exclusions:

- auto-promote prompt, model, or agent version without eval receipt and approval
- LLM-as-judge score treated as ground truth without rubric, calibration, or review path
- production trace, prompt, feedback, or label export containing secrets or PII
- red-team or safety probes executed against live users, live tools, or live customer systems without sandbox approval
- labeling or human-review queue with sensitive examples and no redaction, consent, rubric, or adjudication policy

Next recommended slice:

```text
product analytics, experimentation, feature flags, personalization, recommendation, notifications, and growth worker actions
```""",
    )


def main() -> None:
    sources = update_sources()
    entries = update_catalog()
    quarantine = update_quarantine()
    update_patterns()
    write_ranked_reports(entries)
    write_batch_report(entries)
    write_executive_summary(entries, quarantine, sources)
    write_quarantine_report(quarantine)
    update_notes_logs_state(entries, quarantine, sources)
    print(
        json.dumps(
            {
                "batch": 10,
                "entries": len(entries),
                "sources": len(sources),
                "quarantine": len(quarantine),
                "new_actions": len(ACTIONS),
                "new_sources": len(SOURCES),
                "new_quarantine": len(QUARANTINE),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
