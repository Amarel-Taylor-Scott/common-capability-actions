#!/usr/bin/env python3
"""Append Batch 28 observability, eval, benchmark, incident, telemetry, and runtime-health actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T00:43:18Z"
BATCH = 28
SLICE = "observability, evals, benchmark, incident, telemetry, and runtime-health worker actions"
NEXT_SLICE = "identity, access, secrets, policy, compliance, and security-review worker actions"

SCORE_FIELDS = ["frequency", "contract_clarity", "determinism", "token_savings", "runtime_portability", "evaluation_clarity", "safety_governance_need", "revenue_potential", "open_source_availability", "demoability"]

SOURCES = [
    ("otel.collector", "OpenTelemetry Collector", "https://opentelemetry.io/docs/collector/", "OpenTelemetry", "Collector docs for receiving, processing, and exporting telemetry."),
    ("otel.collector_config", "OpenTelemetry Collector Configuration", "https://opentelemetry.io/docs/collector/configuration/", "OpenTelemetry", "Collector config docs for receivers, processors, exporters, connectors, extensions, and service pipelines."),
    ("otel.otlp", "OpenTelemetry Protocol Specification", "https://opentelemetry.io/docs/specs/otlp/", "OpenTelemetry", "OTLP specification for telemetry transport and protocol behavior."),
    ("otel.semconv", "OpenTelemetry Semantic Conventions", "https://opentelemetry.io/docs/specs/semconv/", "OpenTelemetry", "Telemetry semantic conventions."),
    ("otel.signals", "OpenTelemetry Signals", "https://opentelemetry.io/docs/concepts/signals/", "OpenTelemetry", "Traces, metrics, logs, baggage, and profiles concepts."),
    ("prometheus.configuration", "Prometheus Configuration", "https://prometheus.io/docs/prometheus/latest/configuration/configuration/", "Prometheus", "Prometheus scrape, rule, limit, remote-write, and OTLP settings."),
    ("prometheus.recording_rules", "Prometheus Recording Rules", "https://prometheus.io/docs/prometheus/latest/configuration/recording_rules/", "Prometheus", "Recording rule definition and evaluation docs."),
    ("prometheus.querying", "Prometheus Querying Basics", "https://prometheus.io/docs/prometheus/latest/querying/basics/", "Prometheus", "PromQL querying basics."),
    ("openmetrics.spec", "OpenMetrics Specification", "https://github.com/prometheus/OpenMetrics/blob/main/specification/OpenMetrics.md", "Prometheus / OpenMetrics", "OpenMetrics exposition specification."),
    ("grafana.loki", "Grafana Loki Documentation", "https://grafana.com/docs/loki/latest/", "Grafana", "Loki log aggregation docs."),
    ("grafana.tempo", "Grafana Tempo Documentation", "https://grafana.com/docs/tempo/latest/", "Grafana", "Tempo distributed tracing docs."),
    ("jaeger.docs", "Jaeger Documentation", "https://www.jaegertracing.io/docs/latest/", "Jaeger", "Jaeger distributed tracing docs."),
    ("grafana.k6", "Grafana k6 Documentation", "https://grafana.com/docs/k6/latest/", "Grafana", "k6 load and performance testing docs."),
    ("locust.docs", "Locust Documentation", "https://docs.locust.io/en/stable/", "Locust", "Locust load testing docs."),
    ("k8s.probes", "Kubernetes Liveness, Readiness, and Startup Probes", "https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/", "Kubernetes", "Kubernetes probe docs."),
    ("k8s.events", "Kubernetes Event API", "https://kubernetes.io/docs/reference/kubernetes-api/cluster-resources/event-v1/", "Kubernetes", "Kubernetes Event API reference."),
    ("langsmith.evaluation_concepts", "LangSmith Evaluation Concepts", "https://docs.langchain.com/langsmith/evaluation-concepts", "LangChain", "LangSmith evaluation concepts."),
    ("langsmith.evaluation", "LangSmith Evaluation", "https://docs.langchain.com/langsmith/evaluation", "LangChain", "LangSmith evaluation docs."),
    ("mlflow.genai_eval", "MLflow LLM and Agent Evaluation", "https://mlflow.org/docs/latest/genai/eval-monitor/", "MLflow", "MLflow GenAI evaluation and monitoring docs."),
    ("ragas.docs", "Ragas Documentation", "https://docs.ragas.io/en/stable/", "Ragas", "RAG evaluation docs."),
    ("deepeval.docs", "DeepEval Documentation", "https://deepeval.com/", "Confident AI", "DeepEval LLM evaluation docs."),
    ("phoenix.docs", "Arize Phoenix Documentation", "https://arize.com/docs/phoenix", "Arize Phoenix", "Phoenix AI observability, tracing, eval, dataset, and experiment docs."),
    ("promptfoo.intro", "Promptfoo Intro", "https://www.promptfoo.dev/docs/intro/", "Promptfoo", "Prompt/model/RAG evaluation docs."),
    ("promptfoo.redteam", "Promptfoo Red Teaming", "https://www.promptfoo.dev/docs/red-team/", "Promptfoo", "LLM red-team docs."),
    ("pagerduty.incidents", "PagerDuty Incidents", "https://support.pagerduty.com/main/docs/incidents", "PagerDuty", "PagerDuty incident lifecycle docs."),
    ("pagerduty.escalation", "PagerDuty Escalation Policy Basics", "https://support.pagerduty.com/main/docs/escalation-policies", "PagerDuty", "PagerDuty escalation policy docs."),
    ("atlassian.statuspage", "Statuspage Getting Started", "https://support.atlassian.com/statuspage/docs/get-started-with-statuspage/", "Atlassian", "Statuspage documentation."),
    ("github.actions_logs", "Using workflow run logs", "https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs", "GitHub Docs", "GitHub Actions workflow log docs."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for i in range(max(0, 50 - total)):
        values[-1 - i] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def source_entries() -> list[dict[str, object]]:
    return [{"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "github_readme" if "github.com" in url else "official_docs", "notes": notes} for sid, title, url, publisher, notes in SOURCES]


def src(*ids: str) -> list[str]:
    return [URLS[i] for i in ids]


def action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    name = str(spec["name"])
    category = str(spec["cat"])
    topic = str(spec["topic"])
    score_total = int(spec.get("score", 48))
    receipts = list(spec.get("receipts", ["scope_hash", "time_window", "source_count", "decision"]))
    success = list(spec.get("success", [f"{receipts[0]}_recorded", "source_handles_recorded", "decision_recorded"]))
    forbidden = list(spec.get("forbidden", ["invent_status_without_receipt", "drop_source_handle", "use_sensitive_data_without_scope"]))
    runtimes = list(spec.get("runtimes", ["local_function", "queue_worker", "k8s_job", "cloud_function"]))
    interfaces = list(spec.get("interfaces", ["MCP tool", "HTTP API", "CLI", "SDK"]))
    return {
        "action_id": action_id,
        "display_name": name,
        "category": category,
        "one_liner": str(spec["one"]),
        "common_current_implementations": list(spec.get("impl", ["local_job", "queue_worker", "k8s_job", "cloud_function"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": runtimes,
        "agent_interfaces": interfaces,
        "deterministic_first_path": str(spec.get("det", f"collect_read_only_{topic}_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_stale_missing_conflicting_or_sensitive_evidence_to_human_review")),
        "success_criteria": success,
        "idempotency_strategy": str(spec.get("idem", "scope_hash + time_window + policy_hash")),
        "retry_strategy": "retry_read_only_observability_eval_or_health_worker_with_same_scope_and_policy_hash",
        "dlq_strategy": "dead_letter_unverifiable_stale_or_policy_blocked_observability_record_after_retry_budget",
        "security_policy": {"secrets_required": False, "forbidden": forbidden},
        "receipt_fields": receipts,
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenVerificationHub", "OpenHarnessHub", "OpenReviewHub"])),
        "scores": score(score_total),
        "teleon_fit_score": score_total,
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "observability.otel_collector_pipeline_config_receipt", "name": "OTel Collector Pipeline Config Receipt", "cat": "data_validation", "topic": "otel_pipeline", "score": 50, "sources": ["otel.collector", "otel.collector_config", "otel.signals"], "one": "Validate Collector receivers, processors, exporters, connectors, extensions, service pipelines, and telemetry levels with config hash receipts.", "problem": "Agents need telemetry-pipeline evidence before trusting metric, log, or trace data.", "receipts": ["config_hash", "receiver_count", "processor_count", "exporter_count", "pipeline_count"], "success": ["receiver_count_recorded", "processor_count_recorded", "exporter_count_recorded", "pipeline_hash_recorded", "config_validated"], "forbidden": ["export_sensitive_telemetry_without_redaction", "drop_pipeline_error", "change_exporter_without_receipt"], "idem": "collector_config_hash + distribution_version + policy_hash"},
    {"id": "observability.otlp_exporter_delivery_health_receipt", "name": "OTLP Exporter Delivery Health Receipt", "cat": "devops_sre", "topic": "otlp_exporter", "score": 49, "sources": ["otel.otlp", "otel.collector_config", "otel.collector"], "one": "Record OTLP exporter endpoint, protocol, compression, retry, queue, dropped-item count, status codes, and delivery health.", "problem": "Agents need exporter delivery evidence before claiming telemetry is complete.", "receipts": ["endpoint_hash", "protocol", "queue_size", "dropped_count", "delivery_status"], "forbidden": ["claim_telemetry_complete_with_failed_exporter", "ignore_dropped_spans", "export_to_unknown_endpoint"], "idem": "exporter_endpoint_hash + window + collector_config_hash"},
    {"id": "observability.otlp_protocol_compatibility_check", "name": "OTLP Protocol Compatibility Check", "cat": "data_validation", "topic": "otlp_protocol", "score": 48, "sources": ["otel.otlp", "otel.semconv", "otel.signals"], "one": "Check OTLP signal, transport, endpoint path, compression, content type, temporality, and version compatibility between producers and collectors.", "problem": "Agents need protocol compatibility receipts before moving instrumentation between runtimes.", "receipts": ["producer_hash", "collector_hash", "signal_types", "protocol_version", "decision"], "forbidden": ["mix_incompatible_temporality", "ignore_schema_url_change", "drop_failed_signal_type"], "runtimes": ["local_function", "queue_worker", "k8s_job"]},
    {"id": "observability.prometheus_scrape_target_health_snapshot", "name": "Prometheus Scrape Target Health Snapshot", "cat": "devops_sre", "topic": "prometheus_scrape", "score": 50, "sources": ["prometheus.configuration", "prometheus.querying", "openmetrics.spec"], "one": "Snapshot scrape configs, targets, intervals, timeouts, sample limits, up status, scrape duration, and failure logs.", "problem": "Agents need scrape-health evidence before trusting service metrics or SLO calculations.", "receipts": ["job_name", "target_count", "down_count", "sample_limit", "scrape_hash"], "forbidden": ["trust_metrics_from_down_target", "ignore_sample_limit_failure", "hide_scrape_timeout"], "runtimes": ["local_function", "cron_worker", "cloud_function", "k8s_job"], "idem": "prometheus_config_hash + target_set_hash + window"},
    {"id": "observability.prometheus_recording_rule_lag_check", "name": "Prometheus Recording Rule Lag Check", "cat": "context_freshness", "topic": "prometheus_rules", "score": 49, "sources": ["prometheus.recording_rules", "prometheus.configuration", "prometheus.querying"], "one": "Check recording rule files, group intervals, query offsets, last evaluation, output series freshness, and lag against dependent dashboards or alerts.", "problem": "Agents need rule-freshness evidence before using derived metrics for decisions.", "receipts": ["rule_file_hash", "group_name", "evaluation_interval", "lag_seconds", "decision"], "forbidden": ["use_stale_recording_rule", "change_rule_without_eval", "hide_query_failure"], "runtimes": ["local_function", "cron_worker", "queue_worker", "k8s_job"], "idem": "rule_file_hash + query_hash + evaluation_window"},
    {"id": "observability.openmetrics_exposition_contract_check", "name": "OpenMetrics Exposition Contract Check", "cat": "data_validation", "topic": "openmetrics_contract", "score": 48, "sources": ["openmetrics.spec", "prometheus.configuration", "otel.semconv"], "one": "Validate metrics exposition names, labels, HELP/TYPE metadata, units, exemplars, histograms, and cardinality limits.", "problem": "Agents need exposition-contract receipts before accepting custom exporter metrics.", "receipts": ["target", "metric_count", "label_count", "cardinality_estimate", "decision"], "forbidden": ["accept_unbounded_labels", "drop_type_or_unit_metadata", "ignore_exemplar_privacy"]},
    {"id": "observability.loki_log_label_cardinality_review", "name": "Loki Log Label Cardinality Review", "cat": "data_validation", "topic": "loki_logs", "score": 48, "sources": ["grafana.loki", "otel.signals"], "one": "Review Loki label set, stream cardinality, tenant, retention, query scope, redaction markers, and high-cardinality risks.", "problem": "Agents need log-label receipts before proposing new labels, queries, or incident log packs.", "receipts": ["tenant", "label_set_hash", "stream_count", "retention_window", "decision"], "forbidden": ["add_unbounded_log_label", "query_cross_tenant_logs_without_scope", "include_unredacted_secret"], "runtimes": ["local_function", "cloud_function", "queue_worker", "human_review"]},
    {"id": "observability.tempo_traceql_critical_path_pack", "name": "Tempo TraceQL Critical Path Pack", "cat": "devops_sre", "topic": "tempo_traceql", "score": 50, "sources": ["grafana.tempo", "otel.signals", "otel.semconv"], "one": "Build a TraceQL-backed critical path packet with trace ID, span tree, slow spans, errors, service graph links, and metric correlation.", "problem": "Agents need trace-critical-path evidence before summarizing latency or root cause.", "receipts": ["trace_id_hash", "span_count", "critical_path_ms", "error_span_count", "service_count"], "forbidden": ["summarize_trace_without_span_tree", "ignore_sampling_status", "query_cross_tenant_trace_without_scope"], "idem": "trace_id_hash + trace_store_snapshot + traceql_hash"},
    {"id": "observability.jaeger_service_dependency_trace_pack", "name": "Jaeger Service Dependency Trace Pack", "cat": "devops_sre", "topic": "jaeger_dependency", "score": 48, "sources": ["jaeger.docs", "otel.signals", "grafana.tempo"], "one": "Collect Jaeger-style service, operation, trace, span, dependency, duration, tag, and error evidence for incident triage.", "problem": "Agents need dependency evidence before claiming one service caused another to fail.", "receipts": ["service", "operation", "dependency_edge_count", "trace_count", "error_count"], "forbidden": ["infer_dependency_without_trace", "drop_error_tags", "mix_sampled_and_unsampled_without_marker"], "idem": "service + operation + time_window + query_hash"},
    {"id": "observability.trace_metric_exemplar_correlation_pack", "name": "Trace Metric Exemplar Correlation Pack", "cat": "context_verification", "topic": "exemplar_correlation", "score": 49, "sources": ["grafana.tempo", "prometheus.querying", "openmetrics.spec", "otel.signals"], "one": "Correlate metrics, exemplars, trace IDs, span IDs, labels, timestamps, and source dashboards into a bounded evidence packet.", "problem": "Agents need metric-to-trace receipts before jumping from an SLO graph to a root-cause trace.", "receipts": ["metric_query_hash", "exemplar_count", "trace_id_count", "time_window", "correlation_hash"], "forbidden": ["claim_root_cause_from_metric_without_trace", "drop_timestamp_alignment", "expose_trace_ids_without_scope"]},
    {"id": "runtime.k8s_probe_failure_evidence_pack", "name": "K8s Probe Failure Evidence Pack", "cat": "devops_sre", "topic": "k8s_probe_health", "score": 50, "sources": ["k8s.probes", "k8s.events", "prometheus.configuration"], "one": "Collect liveness, readiness, startup probe config, failure events, restart counts, container status, and service-impact evidence.", "problem": "Agents need probe evidence before restarting workloads, changing probe thresholds, or diagnosing runtime health.", "receipts": ["namespace", "pod", "probe_type", "failure_count", "decision"], "forbidden": ["change_probe_without_impact_review", "restart_workload_without_event_receipt", "ignore_startup_probe"], "runtimes": ["local_function", "k8s_job", "queue_worker", "human_review"], "idem": "cluster + namespace + pod + probe_config_hash + window"},
    {"id": "runtime.k8s_event_warning_timeline_pack", "name": "K8s Event Warning Timeline Pack", "cat": "devops_sre", "topic": "k8s_events", "score": 49, "sources": ["k8s.events", "k8s.probes"], "one": "Assemble Kubernetes warning events with involved object, reason, action, reporting controller, timestamps, count, and linked workload state.", "problem": "Agents need event timelines before explaining pod, job, deployment, or node instability.", "receipts": ["namespace", "object_ref", "reason_count", "event_count", "timeline_hash"], "forbidden": ["summarize_cluster_issue_without_events", "drop_reporting_controller", "hide_clock_skew"], "runtimes": ["local_function", "k8s_job", "queue_worker", "cloud_function"], "idem": "cluster + namespace + object_ref + event_window"},
    {"id": "benchmark.k6_load_scenario_receipt", "name": "k6 Load Scenario Receipt", "cat": "benchmark_eval_harness", "topic": "k6_load", "score": 50, "sources": ["grafana.k6", "prometheus.querying"], "one": "Record k6 scenario, thresholds, VUs, stages, checks, metrics, tags, output summary, and pass/fail decision.", "problem": "Agents need repeatable load-test receipts before claiming a runtime or endpoint can handle traffic.", "receipts": ["scenario_hash", "vus", "threshold_count", "check_count", "decision"], "forbidden": ["load_test_production_without_approval", "ignore_failed_threshold", "omit_test_environment"], "runtimes": ["local_job", "k8s_job", "queue_worker", "human_review"], "idem": "scenario_hash + target_hash + environment_hash"},
    {"id": "benchmark.locust_swarm_result_receipt", "name": "Locust Swarm Result Receipt", "cat": "benchmark_eval_harness", "topic": "locust_load", "score": 48, "sources": ["locust.docs", "grafana.k6"], "one": "Record Locust user classes, spawn rate, run time, host, failures, percentile latencies, throughput, and environment receipts.", "problem": "Agents need human-user-shaped load evidence in addition to raw request benchmarks.", "receipts": ["locustfile_hash", "user_count", "spawn_rate", "p95_latency_ms", "failure_rate"], "forbidden": ["run_unapproved_load_against_public_endpoint", "hide_failure_rate", "compare_different_environments_without_marker"], "runtimes": ["local_job", "k8s_job", "queue_worker", "human_review"], "idem": "locustfile_hash + target_hash + environment_hash"},
    {"id": "benchmark.performance_baseline_regression_gate", "name": "Performance Baseline Regression Gate", "cat": "benchmark_eval_harness", "topic": "perf_baseline", "score": 50, "sources": ["grafana.k6", "locust.docs", "prometheus.querying"], "one": "Compare candidate performance to baseline for latency, throughput, errors, saturation, resource use, confidence, and promotion decision.", "problem": "Agents need a promotion gate that blocks regressions even when functional tests pass.", "receipts": ["baseline_hash", "candidate_hash", "metric_delta_hash", "confidence", "decision"], "forbidden": ["promote_with_latency_regression", "compare_without_same_environment", "ignore_resource_saturation"], "runtimes": ["local_job", "k8s_job", "durable_workflow", "human_review"], "idem": "baseline_hash + candidate_hash + benchmark_policy_hash"},
    {"id": "eval.langsmith_online_eval_rule_receipt", "name": "LangSmith Online Eval Rule Receipt", "cat": "benchmark_eval_harness", "topic": "langsmith_online_eval", "score": 49, "sources": ["langsmith.evaluation_concepts", "langsmith.evaluation"], "one": "Record online eval sampling rule, dataset or trace filter, evaluator, feedback key, threshold, privacy policy, and routing decision.", "problem": "Agents need governed online-eval sampling instead of unbounded production trace evaluation.", "receipts": ["sampling_rule_hash", "trace_filter_hash", "evaluator_id", "threshold", "decision"], "forbidden": ["evaluate_sensitive_traces_without_redaction", "change_evaluator_without_baseline", "sample_unbounded_production_traces"], "runtimes": ["cloud_function", "queue_worker", "durable_workflow", "human_review"]},
    {"id": "eval.mlflow_genai_metric_monitor_receipt", "name": "MLflow GenAI Metric Monitor Receipt", "cat": "benchmark_eval_harness", "topic": "mlflow_genai_eval", "score": 48, "sources": ["mlflow.genai_eval", "otel.signals"], "one": "Snapshot GenAI eval metrics, traces, inputs, outputs, scorers, prompts, model versions, datasets, and monitoring decision.", "problem": "Agents need metric-monitor receipts before changing prompts, models, retrievers, or agent policies.", "receipts": ["experiment_id", "dataset_hash", "metric_summary_hash", "trace_count", "decision"], "forbidden": ["promote_without_metric_snapshot", "hide_failed_examples", "log_sensitive_payload_without_policy"], "runtimes": ["local_function", "queue_worker", "cloud_function", "k8s_job"]},
    {"id": "eval.phoenix_trace_eval_dataset_promotion", "name": "Phoenix Trace Eval Dataset Promotion", "cat": "benchmark_eval_harness", "topic": "phoenix_trace_eval", "score": 48, "sources": ["phoenix.docs", "otel.signals"], "one": "Promote traced examples into eval datasets with spans, inputs, outputs, labels, metadata, prompt version, and review decision.", "problem": "Agents need a controlled way to turn production traces into durable eval coverage.", "receipts": ["trace_set_hash", "dataset_id", "span_count", "label_count", "decision"], "forbidden": ["promote_sensitive_trace_without_redaction", "drop_prompt_version", "hide_label_source"], "runtimes": ["local_function", "queue_worker", "durable_workflow", "human_review"]},
    {"id": "eval.ragas_metric_drift_review", "name": "Ragas Metric Drift Review", "cat": "context_freshness", "topic": "ragas_metric_drift", "score": 48, "sources": ["ragas.docs", "langsmith.evaluation_concepts"], "one": "Review RAG metric drift for faithfulness, answer correctness, context precision/recall, dataset mix, evaluator config, and failure clusters.", "problem": "Agents need RAG quality drift evidence before refreshing indexes or changing retrievers.", "receipts": ["eval_set_hash", "metric_delta_hash", "failure_cluster_count", "evaluator_config_hash", "decision"], "forbidden": ["treat_judge_metric_as_truth", "hide_failure_clusters", "compare_changed_eval_sets_without_marker"], "runtimes": ["local_job", "queue_worker", "k8s_job", "human_review"]},
    {"id": "eval.deepeval_test_suite_receipt", "name": "DeepEval Test Suite Receipt", "cat": "benchmark_eval_harness", "topic": "deepeval_suite", "score": 47, "sources": ["deepeval.docs", "promptfoo.intro"], "one": "Record LLM test suite cases, metrics, thresholds, model/prompt target, run config, failures, and regression decision.", "problem": "Agents need portable test-suite receipts for LLM app behavior across prompts and models.", "receipts": ["suite_hash", "case_count", "metric_count", "failure_count", "decision"], "forbidden": ["promote_with_failed_required_metric", "hide_changed_threshold", "run_sensitive_cases_without_scope"], "runtimes": ["local_job", "queue_worker", "k8s_job"]},
    {"id": "eval.promptfoo_matrix_redteam_receipt", "name": "Promptfoo Matrix Redteam Receipt", "cat": "security_compliance", "topic": "promptfoo_redteam", "score": 49, "sources": ["promptfoo.intro", "promptfoo.redteam"], "one": "Record prompt/model/provider matrix, assertions, red-team plugins, risk categories, pass/fail counts, and residual-risk decision.", "problem": "Agents need safe red-team receipts before exposing tool-using or customer-facing AI workflows.", "receipts": ["matrix_hash", "plugin_count", "risk_category_count", "failure_count", "decision"], "forbidden": ["redteam_live_users_without_sandbox", "hide_failed_risk_category", "publish_exploit_payloads_without_review"], "runtimes": ["local_job", "queue_worker", "durable_workflow", "human_review"]},
    {"id": "incident.escalation_policy_coverage_check", "name": "Escalation Policy Coverage Check", "cat": "notification_alerting", "topic": "incident_escalation", "score": 49, "sources": ["pagerduty.escalation", "pagerduty.incidents"], "one": "Check service owner, escalation policy, on-call layer, schedule gaps, notification rules, override state, and fallback route before paging.", "problem": "Agents need paging coverage evidence before routing or suppressing an incident.", "receipts": ["service", "policy_hash", "oncall_layer_count", "gap_count", "decision"], "forbidden": ["page_unknown_owner", "ignore_schedule_gap", "suppress_without_override_receipt"], "runtimes": ["cloud_function", "queue_worker", "durable_workflow", "human_review"], "interfaces": ["webhook", "HTTP API", "MCP tool", "dashboard action"]},
    {"id": "incident.statuspage_update_review_packet", "name": "Statuspage Update Review Packet", "cat": "human_approval_review", "topic": "statuspage_review", "score": 48, "sources": ["atlassian.statuspage", "pagerduty.incidents"], "one": "Prepare status page component, incident state, customer impact, timestamp, message draft, approval, and publication receipt.", "problem": "Agents need reviewable public-communications packets before posting customer-facing incident updates.", "receipts": ["component_id", "incident_state", "impact_level", "message_hash", "decision"], "forbidden": ["publish_customer_update_without_approval", "hide_uncertain_impact", "post_private_detail_publicly"], "runtimes": ["durable_workflow", "human_review", "cloud_function", "queue_worker"], "interfaces": ["dashboard action", "MCP tool", "HTTP API"]},
    {"id": "incident.github_workflow_log_failure_pack", "name": "GitHub Workflow Log Failure Pack", "cat": "devops_sre", "topic": "ci_failure_logs", "score": 48, "sources": ["github.actions_logs", "otel.signals"], "one": "Collect workflow run, job, step, annotation, log excerpt, artifact/cache status, runner, duration, and failure evidence.", "problem": "Agents need bounded CI failure evidence before proposing code or runtime fixes.", "receipts": ["workflow_run_id", "job_count", "failed_step_count", "log_excerpt_hash", "decision"], "forbidden": ["dump_unbounded_ci_logs", "include_secrets_from_logs", "ignore_runner_context"], "runtimes": ["local_function", "queue_worker", "cloud_function", "k8s_job"]},
    {"id": "runtime.healthcheck_dependency_readiness_gate", "name": "Healthcheck Dependency Readiness Gate", "cat": "devops_sre", "topic": "dependency_readiness", "score": 50, "sources": ["k8s.probes", "prometheus.configuration", "otel.signals"], "one": "Gate runtime readiness using dependency checks, probe state, SLO status, recent incidents, telemetry freshness, and rollback route.", "problem": "Agents need runtime-readiness receipts before deploying, scaling, or switching a CapabilityTask runtime.", "receipts": ["service", "dependency_count", "probe_status", "slo_status", "decision"], "forbidden": ["declare_ready_with_failed_dependency", "ignore_stale_telemetry", "deploy_without_rollback_route"], "runtimes": ["local_function", "cloud_function", "queue_worker", "durable_workflow"], "idem": "service + dependency_manifest_hash + readiness_policy_hash"},
]

ACTIONS = [action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "telemetry pipeline or exporter treated as healthy without receiver/processor/exporter config, dropped-item, delivery, and compatibility receipts", "url": URLS["otel.collector"], "reason": "Broken telemetry pipelines make downstream SLO, incident, eval, and runtime decisions unreliable.", "risk": "unsafe", "safe_alternative": "Use Collector pipeline, OTLP delivery, and protocol compatibility receipts before trusting telemetry."},
    {"item": "Prometheus-derived SLO or alert decision used while scrape targets, recording rules, or exposition contracts are stale, failing, or unvalidated", "url": URLS["prometheus.configuration"], "reason": "Stale or invalid metric inputs can create false health and false paging decisions.", "risk": "unsafe", "safe_alternative": "Use scrape target health, recording-rule lag, and OpenMetrics contract checks."},
    {"item": "log, trace, or exemplar evidence exported or summarized without tenant scope, redaction, cardinality, sampling, and source-handle receipts", "url": URLS["grafana.loki"], "reason": "Observability data can contain sensitive values and can mislead if labels, sampling, or scope are not recorded.", "risk": "privacy", "safe_alternative": "Use label cardinality, trace critical-path, dependency, and correlation receipts with redaction policy."},
    {"item": "load, performance, LLM eval, or red-team result promoted without baseline, environment, dataset, grader, threshold, and failure-example receipts", "url": URLS["grafana.k6"], "reason": "Benchmarks and evals are only useful when comparable and auditable.", "risk": "unsafe", "safe_alternative": "Use benchmark and eval receipts with baseline/candidate hashes, environment, thresholds, and review decisions."},
    {"item": "incident escalation, status page update, or runtime readiness decision executed without owner, probe, dependency, telemetry freshness, approval, and rollback evidence", "url": URLS["pagerduty.incidents"], "reason": "Operational communications and runtime changes can harm users when evidence or approval is missing.", "risk": "destructive", "safe_alternative": "Use escalation coverage, statuspage review, CI failure, probe, event, and readiness gate packets."},
]


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(a, sort_keys=True) for a in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for a in actions:
            writer.writerow({"action_id": a["action_id"], "display_name": a["display_name"], "category": a["category"], "teleon_fit_score": a["teleon_fit_score"], "primary_runtime": (a.get("runtime_classes") or [""])[0], "source_count": len(a.get("source_urls") or [])})


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {s["source_id"] for s in data["sources"]}
    added = 0
    for source in source_entries():
        if source["source_id"] not in existing:
            data["sources"].append(source)
            existing.add(source["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 28 - Observability, evals, benchmark, incident, telemetry, and runtime health"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for telemetry pipeline integrity, scrape/export health, trace/log correlation, performance benchmarks, GenAI eval monitoring, incident communication, and runtime readiness.\n\n{rows}\n")
    return added


def update_quarantine() -> int:
    path = ROOT / "catalog" / "quarantine.json"
    data = read_json(path, {"schema": "common-capability-actions.quarantine.v1", "items": []})
    existing = {item["item"] for item in data["items"]}
    added = 0
    for item in QUARANTINE:
        if item["item"] not in existing:
            data["items"].append(item)
            existing.add(item["item"])
            added += 1
    write_json(path, data)
    return added


def append_patterns(path: Path, schema: str, key: str, values: list[str]) -> None:
    data = read_json(path, {"schema": schema, key: []})
    existing = set(data.get(key, []))
    for value in values:
        if value not in existing:
            data.setdefault(key, []).append(value)
            existing.add(value)
    write_json(path, data)


def update_pattern_files() -> None:
    patterns = [str(a["display_name"]) for a in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["telemetry pipeline integrity workflow", "runtime health evidence workflow", "performance regression gate workflow", "incident communication review workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["OTLP delivery health endpoint", "Prometheus scrape health endpoint", "eval metric monitor endpoint", "statuspage review endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["Collector config audit worker", "Kubernetes probe evidence worker", "load benchmark worker", "trace critical path worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["incident evidence summary", "eval failure cluster analysis", "benchmark regression explanation", "telemetry pipeline risk review"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["observability health MCP tool", "eval regression MCP tool", "incident review MCP tool", "runtime readiness MCP tool"])
    write_json(ROOT / "catalog" / "observability-eval-runtime-health-patterns.json", {"schema": "common-capability-actions.observability_eval_runtime_health_patterns.v1", "patterns": patterns, "updated_at": NOW})


def top_actions(actions: list[dict[str, object]], n: int, predicate=lambda a: True) -> list[dict[str, object]]:
    return sorted([a for a in actions if predicate(a)], key=lambda a: (-int(a["teleon_fit_score"]), str(a["action_id"])))[:n]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text("# Top 50 Capability Actions\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']}/50)" for i, a in enumerate(top_actions(actions, 50), 1)) + "\n")
    (reports / "top-20-agent-tools.md").write_text("# Top 20 Agent Tools\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['one_liner']}" for i, a in enumerate(top_actions(actions, 20, lambda a: "MCP tool" in a.get("agent_interfaces", []) or "HTTP API" in a.get("agent_interfaces", [])), 1)) + "\n")
    (reports / "top-20-quick-demos.md").write_text("# Top 20 Quick Demos\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({', '.join(a.get('runtime_classes', [])[:3])})" for i, a in enumerate(top_actions(actions, 20, lambda a: "local_function" in a.get("runtime_classes", []) or "local_job" in a.get("runtime_classes", []) or "browser_worker" in a.get("runtime_classes", [])), 1)) + "\n")


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{a['action_id']}` ({a['teleon_fit_score']}/50): {a['one_liner']}" for a in ACTIONS)
    top_lines = "\n".join(f"- `{a['action_id']}` - {a['display_name']}" for a in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "observability-eval-runtime-health-worker-actions.md").write_text(f"""# Observability, Evals, Benchmark, Incident, Telemetry, And Runtime-Health Worker Actions

Batch completed: `{NOW}`

This slice adds telemetry pipeline integrity, scrape/export health, trace/log
correlation, Kubernetes runtime-health, performance benchmark, GenAI eval,
incident communication, and readiness-gate actions.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Observability is only useful as promotion evidence when the telemetry
  pipeline itself has receipts for Collector config, OTLP delivery, scrape
  health, recording-rule freshness, and exposition contracts.
- Runtime-health evidence should combine Kubernetes probes/events, SLO status,
  dependency readiness, recent incidents, telemetry freshness, and rollback
  routes before deploy, scale, or runtime-switch decisions.
- Performance and GenAI eval results need baseline/candidate hashes,
  environment, dataset, grader, threshold, failure examples, and review
  decisions before they can gate promotion.
- Incident paging and public status updates need owner, escalation coverage,
  impact, approval, and publication receipts.

## Honest Gaps

- No package was installed and no observability backend, Kubernetes cluster,
  benchmark tool, eval system, incident system, status page, CI runner, cloud
  resource, paid API, secret, browser, container, or production system was
  executed or called.
- Public official docs and READMEs were used as source context for candidate
  capability design, not as proof that any local telemetry, eval, incident, or
  runtime-health system is installed or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: twenty-eight bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 28 added observability, eval, benchmark, incident, telemetry, and
runtime-health actions. High-fit additions include OTel Collector pipeline
receipts, Prometheus scrape health snapshots, Tempo critical-path packs,
Kubernetes probe evidence packs, k6 load receipts, performance regression
gates, GenAI eval monitor receipts, red-team matrix receipts, statuspage review
packets, and runtime readiness gates.

Strategic finding:

Teleon should treat observability, evals, and benchmarks as governed evidence
systems. A stable CapabilityTask can swap runtime, model, prompt, index, or
worker implementation only when telemetry health, benchmark comparability,
eval coverage, incident impact, approval, and rollback evidence are preserved.

No packages were installed. No observability backend, Kubernetes cluster,
benchmark tool, eval system, incident system, status page, CI runner, cloud
resource, paid API, secret, browser, container, or production system was used
by this batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({"current_slice": SLICE, "last_batch_completed_at": NOW, "last_updated": NOW, "current_batch": BATCH, "catalog_entries": len(actions), "capability_action_count": len(actions), "source_count": source_count, "quarantine_count": quarantine_count, "next_slice": NEXT_SLICE})
    state["batch_28"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/observability-eval-runtime-health-worker-actions.md", "source_focus": ["OpenTelemetry Collector/OTLP/semantic conventions, Prometheus/OpenMetrics, Loki/Tempo/Jaeger", "Kubernetes probes/events, k6, Locust, GitHub Actions logs", "LangSmith, MLflow, Phoenix, Ragas, DeepEval, Promptfoo, PagerDuty, and Statuspage"]}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_28"]["primary_report"], "source_focus": state["batch_28"]["source_focus"]}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 28 - Observability, evals, benchmark, incident, telemetry, and runtime health"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(text.rstrip() + f"""

{marker}

Completed: `{NOW}`

Research slice: {SLICE}.

New actions added: {len(ACTIONS)}.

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

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Telemetry needs pipeline-health receipts before it can become promotion evidence.
- Runtime readiness should combine probes, events, dependencies, SLOs, and rollback routes.
- Benchmark and eval gates require comparable baselines, environments, datasets, thresholds, and failures.
- Incident communication and escalation need owner, approval, impact, and publication receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No observability backend, Kubernetes cluster, benchmark tool, eval system,
  incident system, status page, CI runner, cloud resource, paid API, secret,
  browser, container, or production system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 28" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 28

Completed observability, eval, benchmark, incident, telemetry, and runtime-health worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/observability-eval-runtime-health-worker-actions.md
```

New high-fit observability/eval/runtime-health candidates:

- `observability.otel_collector_pipeline_config_receipt`
- `observability.prometheus_scrape_target_health_snapshot`
- `observability.tempo_traceql_critical_path_pack`
- `runtime.k8s_probe_failure_evidence_pack`
- `benchmark.k6_load_scenario_receipt`
- `benchmark.performance_baseline_regression_gate`
- `eval.promptfoo_matrix_redteam_receipt`
- `runtime.healthcheck_dependency_readiness_gate`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
    actions = load_actions()
    canonical = {a["action_id"]: a for a in ACTIONS}
    updated_existing = 0
    for index, existing in enumerate(actions):
        candidate = canonical.get(existing["action_id"])
        if candidate is not None and existing != candidate:
            actions[index] = candidate
            updated_existing += 1
    existing_ids = {a["action_id"] for a in actions}
    new_actions = [a for a in ACTIONS if a["action_id"] not in existing_ids]
    actions.extend(new_actions)
    write_actions(actions)

    source_added = update_sources()
    quarantine_added = update_quarantine()
    update_pattern_files()
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()

    source_registry = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    quarantine = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    source_count = len(source_registry.get("sources", []))
    quarantine_count = len(quarantine.get("items", []))
    update_state(actions, quarantine_count, source_count)
    write_executive_summary(actions, quarantine_count, source_count)
    print(json.dumps({"batch": BATCH, "entries": len(actions), "sources": source_count, "quarantine": quarantine_count, "new_actions": len(new_actions), "updated_existing": updated_existing, "new_sources": source_added, "new_quarantine": quarantine_added}, indent=2))


if __name__ == "__main__":
    main()
