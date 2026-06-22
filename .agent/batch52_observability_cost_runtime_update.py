#!/usr/bin/env python3
"""Append Batch 52 observability, SLO, incident analytics, cost, and runtime optimization actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T01:19:27Z"
BATCH = 52
SLICE = "observability, telemetry, SLOs, incident analytics, cost governance, and runtime optimization workflows"
NEXT_SLICE = "platform engineering, internal developer platforms, golden paths, service catalogs, scorecards, and developer experience workflows"

SCORE_FIELDS = [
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

SOURCES = [
    ("opentelemetry.docs", "OpenTelemetry Documentation", "https://opentelemetry.io/docs/", "OpenTelemetry", "Official OpenTelemetry context for traces, metrics, logs, instrumentation, context propagation, collectors, exporters, processors, resources, and observability pipelines."),
    ("opentelemetry.otlp", "OpenTelemetry Protocol", "https://opentelemetry.io/docs/specs/otlp/", "OpenTelemetry", "Official OTLP context for telemetry transport, signals, request/response behavior, status codes, retries, partial success, compression, and protocol compatibility."),
    ("opentelemetry.semconv", "OpenTelemetry Semantic Conventions", "https://opentelemetry.io/docs/specs/semconv/", "OpenTelemetry", "Official semantic-convention context for resource, span, metric, log, HTTP, database, messaging, RPC, cloud, Kubernetes, and service attributes."),
    ("opentelemetry.collector_config", "OpenTelemetry Collector Configuration", "https://opentelemetry.io/docs/collector/configuration/", "OpenTelemetry", "Official Collector context for receivers, processors, exporters, connectors, pipelines, extensions, service config, and telemetry routing."),
    ("w3c.trace_context", "W3C Trace Context", "https://www.w3.org/TR/trace-context/", "World Wide Web Consortium", "Official trace-context context for traceparent, tracestate, trace ID, parent ID, flags, propagation, privacy/security considerations, and distributed tracing interoperability."),
    ("prometheus.alerting_rules", "Prometheus Alerting Rules", "https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/", "Prometheus", "Official Prometheus alerting-rule context for alert expressions, labels, annotations, for/keep_firing_for durations, templating, and rule evaluation."),
    ("prometheus.recording_rules", "Prometheus Recording Rules", "https://prometheus.io/docs/prometheus/latest/configuration/recording_rules/", "Prometheus", "Official Prometheus recording-rule context for precomputed expressions, groups, intervals, labels, naming, and query-performance tradeoffs."),
    ("prometheus.querying", "Prometheus Querying Basics", "https://prometheus.io/docs/prometheus/latest/querying/basics/", "Prometheus", "Official PromQL context for instant/range vectors, selectors, labels, samples, timestamps, operators, functions, and query semantics."),
    ("openmetrics.spec", "OpenMetrics Specification", "https://github.com/prometheus/OpenMetrics/blob/main/specification/OpenMetrics.md", "OpenMetrics", "Official OpenMetrics context for text exposition, metric families, counters, gauges, histograms, summaries, exemplars, labels, timestamps, and scrape contracts."),
    ("openslo.spec", "OpenSLO Specification", "https://github.com/OpenSLO/OpenSLO", "OpenSLO", "Official OpenSLO context for service-level objectives, SLIs, data sources, objectives, alerting, budgeting methods, and YAML object model."),
    ("grafana.loki", "Grafana Loki Documentation", "https://grafana.com/docs/loki/latest/", "Grafana Labs", "Official Loki context for log aggregation, labels, streams, LogQL, retention, multi-tenancy, indexing, and log-query workflows."),
    ("grafana.pyroscope", "Grafana Pyroscope Documentation", "https://grafana.com/docs/pyroscope/latest/", "Grafana Labs", "Official Pyroscope context for continuous profiling, profiles, labels, flamegraphs, integrations, profiling types, and hotspot analysis."),
    ("cloudevents.spec", "CloudEvents Specification", "https://github.com/cloudevents/spec", "CloudEvents", "Official CloudEvents context for event metadata, source, type, subject, time, data schema, extensions, protocol bindings, and event interoperability."),
    ("opencost.docs", "OpenCost Documentation", "https://opencost.io/docs/", "OpenCost", "Official OpenCost context for Kubernetes cost monitoring, allocation, assets, network costs, cloud integrations, APIs, and cost visibility."),
    ("opencost.spec", "OpenCost Specification", "https://opencost.io/docs/specification/", "OpenCost", "Official OpenCost specification context for cost allocation fields, asset costs, Kubernetes costs, units, APIs, and cost-model semantics."),
    ("finops.framework", "FinOps Framework", "https://www.finops.org/framework/", "FinOps Foundation", "Official FinOps Framework context for inform, optimize, operate, domains, capabilities, personas, maturity, allocation, forecasting, anomaly management, and governance."),
    ("finops.focus", "FOCUS Specification", "https://focus.finops.org/", "FinOps Foundation", "Official FOCUS context for cloud billing and usage data normalization, cost dimensions, providers, schema fields, and interoperable FinOps data."),
    ("kubernetes.resources", "Kubernetes Resource Management", "https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/", "Kubernetes", "Official Kubernetes resource context for requests, limits, CPU, memory, hugepages, ephemeral storage, resource accounting, and scheduling."),
    ("kubernetes.hpa", "Kubernetes Horizontal Pod Autoscaling", "https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/", "Kubernetes", "Official HPA context for metrics, desired replicas, scaling algorithm, target utilization, custom/external metrics, tolerance, and autoscaling behavior."),
    ("kubernetes.vpa", "Kubernetes Vertical Pod Autoscaler", "https://github.com/kubernetes/autoscaler/tree/master/vertical-pod-autoscaler", "Kubernetes Autoscaler", "Official VPA project context for resource recommendations, update modes, admission controller, recommender, updater, and requests/limits right-sizing."),
    ("kubernetes.resource_quotas", "Kubernetes Resource Quotas", "https://kubernetes.io/docs/concepts/policy/resource-quotas/", "Kubernetes", "Official ResourceQuota context for namespace constraints, compute/storage/object quotas, scopes, quota admission, and capacity governance."),
    ("keda.scaledobject", "KEDA ScaledObject", "https://keda.sh/docs/2.16/concepts/scaling-deployments/", "KEDA", "Official KEDA ScaledObject context for event-driven scaling of Deployments, triggers, polling intervals, cooldown, metrics, HPA ownership, and fallback behavior."),
    ("keda.scaledjob", "KEDA ScaledJob", "https://keda.sh/docs/2.16/concepts/scaling-jobs/", "KEDA", "Official KEDA ScaledJob context for queue/event-driven Jobs, polling, max replicas, rollout strategy, pending jobs, scaling strategy, and job history."),
    ("nist.sp800_61r2", "NIST SP 800-61 Rev. 2 Computer Security Incident Handling Guide", "https://csrc.nist.gov/pubs/sp/800/61/r2/final", "National Institute of Standards and Technology", "Official incident-handling context for preparation, detection, analysis, containment, eradication, recovery, post-incident activity, and incident coordination."),
    ("openlineage.object_model", "OpenLineage Object Model", "https://openlineage.io/docs/spec/object-model/", "OpenLineage", "Official OpenLineage object model context for jobs, runs, datasets, facets, events, namespaces, producers, and data-lineage observability."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for index in range(max(0, 50 - total)):
        values[-1 - index] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def src(*ids: str) -> list[str]:
    return [URLS[source_id] for source_id in ids]


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
    ]


def make_action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    return {
        "action_id": action_id,
        "display_name": str(spec["name"]),
        "category": str(spec["cat"]),
        "one_liner": str(spec["one"]),
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "durable_workflow"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["MCP tool", "HTTP API", "CLI", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_observability_cost_runtime_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_observability_cost_or_runtime_policy_change_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "service_runtime_cost_or_slo_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + service_runtime_cost_or_slo_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_observability_cost_runtime_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["suppress_alert_without_owner_review", "change_scaling_or_cost_policy_without_approval", "drop_telemetry_needed_for_slo_or_incident_review"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "service_runtime_cost_or_slo_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenVerificationHub", "OpenOptimizationHub", "OpenReviewHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "observability.otel_instrumentation_coverage_packet", "name": "OTel Instrumentation Coverage Packet", "cat": "devops_sre", "score": 49, "sources": ["opentelemetry.docs", "opentelemetry.semconv"], "one": "Assess service instrumentation coverage across traces, metrics, logs, resources, libraries, semantic conventions, service names, versions, and missing critical paths.", "problem": "Agents need instrumentation receipts before claiming observability coverage.", "receipts": ["service_ref", "signal_set", "instrumented_endpoint_count", "coverage_gap_count", "decision"], "forbidden": ["claim_service_observable_without_signal_coverage", "drop_service_name_or_version", "ignore_critical_path_gap"]},
    {"id": "observability.otlp_collector_pipeline_receipt", "name": "OTLP Collector Pipeline Receipt", "cat": "workflow_orchestration", "score": 49, "sources": ["opentelemetry.otlp", "opentelemetry.collector_config"], "one": "Record collector pipelines by receivers, processors, exporters, connectors, extensions, compression, retry, sampling, partial success, and signal routing.", "problem": "Agents need collector receipts before changing telemetry routing or exporter behavior.", "receipts": ["collector_ref", "receiver_count", "processor_count", "exporter_count", "decision"], "forbidden": ["change_collector_pipeline_without_receipt", "drop_signal_or_retry_policy", "route_sensitive_telemetry_to_unapproved_exporter"]},
    {"id": "observability.semantic_convention_attribute_gate", "name": "Semantic Convention Attribute Gate", "cat": "data_validation", "score": 48, "sources": ["opentelemetry.semconv", "prometheus.querying"], "one": "Gate telemetry attributes by semantic-convention namespace, required/recommended fields, label cardinality, resource attributes, sensitive fields, units, and version status.", "problem": "Agents need attribute receipts before adding metrics, spans, or logs that affect queries and storage cost.", "receipts": ["attribute_ref", "signal_type", "semconv_version", "cardinality_status", "decision"], "forbidden": ["add_high_cardinality_or_sensitive_attribute_without_review", "break_semantic_convention_version", "mix_units_without_marker"]},
    {"id": "observability.trace_context_propagation_packet", "name": "Trace Context Propagation Packet", "cat": "context_verification", "score": 48, "sources": ["w3c.trace_context", "opentelemetry.docs"], "one": "Verify trace propagation with traceparent/tracestate handling, trace ID continuity, parent ID, sampled flag, service boundaries, privacy controls, and broken-hop evidence.", "problem": "Agents need distributed tracing receipts before debugging latency or request flow.", "receipts": ["trace_ref", "service_hop_count", "broken_hop_count", "trace_context_status", "decision"], "forbidden": ["claim_end_to_end_trace_without_context_continuity", "propagate_sensitive_vendor_state_without_review", "ignore_broken_hop"]},
    {"id": "observability.log_trace_correlation_packet", "name": "Log Trace Correlation Packet", "cat": "structured_extraction", "score": 48, "sources": ["grafana.loki", "opentelemetry.docs", "w3c.trace_context"], "one": "Correlate logs, traces, and metrics by trace ID, span ID, service, timestamp, labels, tenant, retention, query, and missing-correlation gaps.", "problem": "Agents need correlation receipts before incident analytics or automated investigation.", "receipts": ["service_ref", "trace_id_status", "log_stream_count", "correlation_gap_count", "decision"], "forbidden": ["claim_correlation_without_trace_or_log_linkage", "index_sensitive_labels_without_policy", "drop_tenant_or_retention_context"]},
    {"id": "observability.openmetrics_scrape_contract_packet", "name": "OpenMetrics Scrape Contract Packet", "cat": "api_connector", "score": 48, "sources": ["openmetrics.spec", "prometheus.querying"], "one": "Validate metric scrape contracts by metric families, types, units, labels, exemplars, timestamps, HELP/TYPE metadata, scrape endpoint, and parser compatibility.", "problem": "Agents need scrape receipts before relying on service metrics.", "receipts": ["target_ref", "metric_family_count", "label_set_hash", "parse_status", "decision"], "forbidden": ["scrape_or_alert_on_untyped_or_malformed_metrics", "ignore_unit_or_label_mismatch", "expose_sensitive_metric_labels"]},
    {"id": "observability.prometheus_recording_rule_review_packet", "name": "Prometheus Recording Rule Review Packet", "cat": "data_validation", "score": 48, "sources": ["prometheus.recording_rules", "prometheus.querying"], "one": "Review recording rules by expression, source metric, label preservation, group interval, naming, query cost, cardinality impact, test query, and owner.", "problem": "Agents need recording-rule receipts before adding expensive or semantically important derived metrics.", "receipts": ["rule_ref", "group_ref", "query_cost_status", "cardinality_delta", "decision"], "forbidden": ["add_recording_rule_without_query_and_cardinality_review", "drop_required_labels", "overwrite_existing_rule_semantics"], "secrets": False},
    {"id": "observability.prometheus_alert_rule_runbook_gate", "name": "Prometheus Alert Rule Runbook Gate", "cat": "notification_alerting", "score": 50, "sources": ["prometheus.alerting_rules", "prometheus.querying"], "one": "Gate alerts by expression, duration, labels, annotations, severity, SLO linkage, runbook URL, paging policy, silencing rules, test history, and owner.", "problem": "Agents need alert receipts before paging humans or suppressing noisy alerts.", "receipts": ["alert_ref", "severity", "for_duration", "runbook_status", "decision"], "forbidden": ["page_without_runbook_or_owner", "suppress_alert_without_reason_and_expiry", "deploy_alert_without_test_query"]},
    {"id": "slo.openslo_object_validation_packet", "name": "OpenSLO Object Validation Packet", "cat": "data_validation", "score": 49, "sources": ["openslo.spec", "prometheus.querying"], "one": "Validate OpenSLO objects by service, SLI, objective, budgeting method, data source, queries, alert policies, labels, windows, and owner.", "problem": "Agents need SLO object receipts before creating or changing reliability contracts.", "receipts": ["slo_ref", "service_ref", "objective", "datasource_status", "decision"], "forbidden": ["publish_slo_without_sli_datasource_and_owner", "change_objective_without_review", "mix_latency_availability_or_error_metrics_without_marker"]},
    {"id": "slo.error_budget_burn_rate_packet", "name": "Error Budget Burn Rate Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["openslo.spec", "prometheus.alerting_rules", "prometheus.querying"], "one": "Compute error budget burn packets with SLO window, objective, consumed budget, short/long burn rates, alert thresholds, incidents, and policy decision.", "problem": "Agents need burn-rate receipts before declaring reliability risk or release freezes.", "receipts": ["slo_ref", "budget_window", "burn_rate", "remaining_budget", "decision"], "forbidden": ["freeze_or_release_from_unverified_budget", "hide_no_data_or_bad_query_window", "ignore_multiwindow_policy"]},
    {"id": "slo.sli_datasource_query_receipt", "name": "SLI Datasource Query Receipt", "cat": "search_retrieval", "score": 48, "sources": ["openslo.spec", "prometheus.querying", "openmetrics.spec"], "one": "Record SLI query receipts with datasource, PromQL, metric source, label filters, time window, missing data, numerator/denominator definitions, and validation output.", "problem": "Agents need query receipts before using SLIs in dashboards, alerts, or incident reviews.", "receipts": ["sli_ref", "datasource_ref", "query_hash", "time_window", "decision"], "forbidden": ["use_sli_without_query_and_source_receipt", "hide_missing_data_or_label_filter", "change_numerator_denominator_without_review"]},
    {"id": "incident.alert_fatigue_dedup_suppression_packet", "name": "Alert Fatigue Dedup Suppression Packet", "cat": "notification_alerting", "score": 48, "sources": ["prometheus.alerting_rules", "nist.sp800_61r2"], "one": "Prepare alert fatigue packets with duplicate alerts, grouping keys, suppression window, incident linkage, false-positive evidence, owner, expiry, and residual risk.", "problem": "Agents need suppression receipts before reducing alert volume.", "receipts": ["alert_group_ref", "dedup_key", "suppression_window", "owner_ref", "decision"], "forbidden": ["suppress_alert_without_expiry_or_owner", "hide_incident_linkage_or_false_positive_basis", "dedup_distinct_customer_impact"]},
    {"id": "incident.postincident_metric_learning_packet", "name": "Post Incident Metric Learning Packet", "cat": "document_decomposition", "score": 48, "sources": ["nist.sp800_61r2", "opentelemetry.docs", "openlineage.object_model"], "one": "Summarize post-incident telemetry learning with timeline, symptoms, detection gaps, missing telemetry, noisy alerts, SLO impact, runbook gaps, and corrective metric actions.", "problem": "Agents need post-incident receipts before changing dashboards or alerting policies.", "receipts": ["incident_ref", "timeline_hash", "missing_telemetry_count", "corrective_action_count", "decision"], "forbidden": ["close_telemetry_gap_without_owner", "hide_noisy_or_missing_alert", "rewrite_incident_metrics_without_source"]},
    {"id": "telemetry.cloudevents_delivery_telemetry_packet", "name": "CloudEvents Delivery Telemetry Packet", "cat": "api_connector", "score": 47, "sources": ["cloudevents.spec", "opentelemetry.docs"], "one": "Record event-delivery telemetry with CloudEvents source, type, subject, id, time, dataschema, trace context, delivery status, retries, dead letters, and consumer lag.", "problem": "Agents need event telemetry receipts before diagnosing event-driven workflows.", "receipts": ["event_source", "event_type", "delivery_status", "retry_count", "decision"], "forbidden": ["claim_event_delivered_without_consumer_or_dlq_status", "drop_event_id_or_source", "propagate_sensitive_event_data_without_policy"]},
    {"id": "cost.opencost_allocation_reconciliation_packet", "name": "OpenCost Allocation Reconciliation Packet", "cat": "finance_accounting", "score": 49, "sources": ["opencost.docs", "opencost.spec", "kubernetes.resources"], "one": "Reconcile Kubernetes cost allocation by namespace, pod, container, controller, labels, requests, usage, idle/shared cost, network cost, assets, and allocation window.", "problem": "Agents need allocation receipts before charging teams or recommending cost actions.", "receipts": ["allocation_window", "namespace_count", "shared_cost_status", "unallocated_cost", "decision"], "forbidden": ["chargeback_without_allocation_and_label_review", "ignore_idle_or_shared_cost", "recommend_deletion_from_cost_data_alone"]},
    {"id": "cost.finops_scope_allocation_packet", "name": "FinOps Scope Allocation Packet", "cat": "finance_accounting", "score": 48, "sources": ["finops.framework", "finops.focus"], "one": "Prepare FinOps allocation packets with scope, account/project, cost center, service, usage, amortization, tags/labels, FOCUS fields, owner, and chargeback/showback policy.", "problem": "Agents need cost-scope receipts before reporting or routing cloud spend.", "receipts": ["billing_scope", "owner_ref", "allocation_rule_count", "unallocated_cost", "decision"], "forbidden": ["allocate_cost_without_owner_or_scope", "mix_amortized_and_unblended_cost_without_marker", "hide_unallocated_spend"]},
    {"id": "cost.finops_anomaly_management_packet", "name": "FinOps Anomaly Management Packet", "cat": "notification_alerting", "score": 48, "sources": ["finops.framework", "opencost.docs"], "one": "Detect cost anomalies with baseline, spend delta, service, label/account owner, usage driver, confidence, alert threshold, ticket, exception, and resolution receipt.", "problem": "Agents need anomaly receipts before paging teams or recommending cost cuts.", "receipts": ["anomaly_ref", "cost_delta", "owner_ref", "confidence", "decision"], "forbidden": ["page_or_cut_resources_from_unreviewed_cost_anomaly", "ignore_usage_driver_or_owner", "hide_known_seasonality"]},
    {"id": "cost.unit_economics_kpi_packet", "name": "Unit Economics KPI Packet", "cat": "finance_accounting", "score": 47, "sources": ["finops.framework", "finops.focus", "opencost.spec"], "one": "Prepare unit-economics packets with cost per customer/request/job/model-run, numerator cost scope, denominator metric source, allocation method, confidence, and trend.", "problem": "Agents need denominator and allocation receipts before optimizing unit costs.", "receipts": ["kpi_ref", "cost_scope", "denominator_metric", "unit_cost", "decision"], "forbidden": ["report_unit_cost_without_denominator_source", "compare_units_across_incompatible_allocation_methods", "optimize_cost_without_reliability_or_quality_context"]},
    {"id": "runtime.kubernetes_request_limit_rightsize_packet", "name": "Kubernetes Request Limit Rightsize Packet", "cat": "devops_sre", "score": 50, "sources": ["kubernetes.resources", "opentelemetry.docs", "opencost.docs"], "one": "Recommend request/limit right-sizing with observed CPU/memory usage, throttling/OOMs, SLO impact, cost impact, workload type, rollout plan, and approval status.", "problem": "Agents need rightsizing receipts before changing Kubernetes resource settings.", "receipts": ["workload_ref", "current_request_limit", "recommended_request_limit", "slo_impact_status", "decision"], "forbidden": ["change_requests_or_limits_without_usage_and_slo_review", "ignore_oom_or_throttling_history", "optimize_cost_by_breaking_reliability"]},
    {"id": "runtime.hpa_metric_scaling_policy_packet", "name": "HPA Metric Scaling Policy Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["kubernetes.hpa", "prometheus.querying"], "one": "Gate HPA policy by target metric, desired replicas, min/max, stabilization, custom/external metrics, SLO impact, missing metrics, and rollout decision.", "problem": "Agents need scaling-policy receipts before changing autoscaling behavior.", "receipts": ["workload_ref", "metric_ref", "min_replicas", "max_replicas", "decision"], "forbidden": ["change_hpa_without_metric_and_bounds_review", "ignore_missing_or_lagging_metrics", "scale_past_quota_or_budget_without_approval"]},
    {"id": "runtime.vpa_recommendation_review_packet", "name": "VPA Recommendation Review Packet", "cat": "devops_sre", "score": 48, "sources": ["kubernetes.vpa", "kubernetes.resources"], "one": "Review VPA recommendations with observed usage, target/lower/upper bounds, update mode, eviction risk, pod disruption budget, cost impact, and approval decision.", "problem": "Agents need VPA receipts before applying vertical resource changes.", "receipts": ["workload_ref", "vpa_mode", "recommendation_hash", "eviction_risk", "decision"], "forbidden": ["apply_vpa_update_without_eviction_and_slo_review", "ignore_pdb_or_workload_type", "treat_recommendation_as_approval"]},
    {"id": "runtime.keda_event_scaling_packet", "name": "KEDA Event Scaling Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["keda.scaledobject", "keda.scaledjob"], "one": "Prepare KEDA scaling packets with trigger metadata, polling interval, cooldown, min/max replicas, fallback, pending jobs, metric source, queue length, and scaling decision.", "problem": "Agents need event-scaling receipts before enabling queue or event-driven autoscaling.", "receipts": ["scaled_ref", "trigger_type", "min_replicas", "max_replicas", "decision"], "forbidden": ["enable_event_scaling_without_trigger_and_fallback_review", "ignore_queue_poisoning_or_dlq_context", "scale_unbounded_workers"]},
    {"id": "runtime.resource_quota_capacity_packet", "name": "Resource Quota Capacity Packet", "cat": "devops_sre", "score": 48, "sources": ["kubernetes.resource_quotas", "kubernetes.resources"], "one": "Assess namespace quotas and capacity with requested/used hard limits, object counts, compute/storage quotas, admission failures, headroom, owners, and exception status.", "problem": "Agents need quota receipts before recommending deployment, scaling, or workload consolidation.", "receipts": ["namespace_ref", "quota_ref", "used_percent", "headroom_status", "decision"], "forbidden": ["deploy_or_scale_without_quota_headroom_review", "raise_quota_without_owner_and_budget", "ignore_quota_admission_failures"]},
    {"id": "runtime.continuous_profiling_hotspot_packet", "name": "Continuous Profiling Hotspot Packet", "cat": "devops_sre", "score": 47, "sources": ["grafana.pyroscope", "opentelemetry.docs"], "one": "Prepare profiling hotspot packets with service, profile type, labels, time range, flamegraph evidence, CPU/memory allocation hotspots, release version, and optimization candidate.", "problem": "Agents need profile receipts before proposing performance optimizations.", "receipts": ["service_ref", "profile_type", "time_window", "hotspot_count", "decision"], "forbidden": ["optimize_from_profile_without_time_version_context", "expose_sensitive_labels_or_stack_frames", "ignore_slo_or_cost_tradeoff"]},
    {"id": "runtime.saturation_headroom_optimization_packet", "name": "Saturation Headroom Optimization Packet", "cat": "devops_sre", "score": 49, "sources": ["opentelemetry.docs", "kubernetes.resources", "prometheus.querying", "opencost.docs"], "one": "Assess runtime saturation and headroom by CPU, memory, latency, queue depth, replicas, throttling, SLO, cost, trend, and safe optimization decision.", "problem": "Agents need combined reliability/cost receipts before changing runtime capacity.", "receipts": ["workload_ref", "saturation_status", "headroom_percent", "cost_delta", "decision"], "forbidden": ["optimize_capacity_without_slo_and_saturation_review", "ignore_throttling_queue_or_latency", "cut_headroom_below_policy"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "alert suppressed, SLO changed, dashboard metric removed, telemetry label dropped, or runbook detached without owner, expiry, incident/SLO impact, and review evidence", "url": URLS["prometheus.alerting_rules"], "reason": "Observability changes can hide outages or make incidents harder to investigate.", "risk": "unsafe", "safe_alternative": "Use alert rule runbook gates, SLI query receipts, and post-incident telemetry learning packets."},
    {"item": "telemetry exported, indexed, or correlated with sensitive attributes, tenant labels, trace state, stack frames, or event payloads without privacy/security review and retention policy", "url": URLS["opentelemetry.semconv"], "reason": "Observability data often contains sensitive identifiers and operational secrets.", "risk": "privacy", "safe_alternative": "Use semantic convention gates, collector pipeline receipts, log/trace correlation packets, and profiling hotspot review."},
    {"item": "cost allocation, chargeback, showback, or anomaly recommendation made without owner mapping, allocation method, billing scope, shared/idle cost policy, and reliability context", "url": URLS["finops.framework"], "reason": "Cost recommendations can misallocate spend or damage reliability without context.", "risk": "unsafe", "safe_alternative": "Use OpenCost reconciliation, FinOps allocation packets, anomaly packets, and unit economics receipts."},
    {"item": "Kubernetes resources, HPA/VPA/KEDA scaling, quotas, or capacity headroom changed automatically without SLO impact, budget, metric freshness, rollout, and rollback evidence", "url": URLS["kubernetes.resources"], "reason": "Runtime optimization can cause outages or runaway cost if ungated.", "risk": "destructive", "safe_alternative": "Use request/limit, HPA, VPA, KEDA, quota, and saturation optimization packets with approval gates."},
    {"item": "incident analytics generated from incomplete timelines, missing telemetry, noisy alerts, suppressed alerts, or unverified lineages and then used to close corrective actions", "url": URLS["nist.sp800_61r2"], "reason": "Bad incident analytics create false confidence and leave failure modes unresolved.", "risk": "unsafe", "safe_alternative": "Use post-incident metric learning packets, alert fatigue suppression packets, and telemetry coverage receipts."},
]


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(action, sort_keys=True) for action in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for action in actions:
            writer.writerow({
                "action_id": action["action_id"],
                "display_name": action["display_name"],
                "category": action["category"],
                "teleon_fit_score": action["teleon_fit_score"],
                "primary_runtime": (action.get("runtime_classes") or [""])[0],
                "source_count": len(action.get("source_urls") or []),
            })


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {source["source_id"] for source in data["sources"]}
    added = 0
    for source in source_entries():
        if source["source_id"] not in existing:
            data["sources"].append(source)
            existing.add(source["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 52 - Observability, telemetry, SLOs, incident analytics, cost governance, and runtime optimization workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for OpenTelemetry instrumentation, OTLP, semantic conventions, collector pipelines, W3C trace context, Prometheus/OpenMetrics queries and rules, OpenSLO objects, Loki/Pyroscope telemetry, CloudEvents, OpenCost, FinOps/FOCUS, Kubernetes requests/limits/HPA/VPA/quotas, KEDA scaling, post-incident learning, and lineage-aware incident analytics.\n\n{rows}\n")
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
    patterns = [str(action["display_name"]) for action in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["telemetry instrumentation coverage workflow", "SLO error budget workflow", "observability alert review workflow", "FinOps cost anomaly workflow", "runtime rightsizing workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["OTLP pipeline receipt endpoint", "SLI query receipt endpoint", "OpenCost allocation endpoint", "HPA policy review endpoint", "CloudEvents telemetry endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["collector config review worker", "SLO burn-rate worker", "cost allocation reconciliation worker", "autoscaling policy review worker", "continuous profiling hotspot worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["SLO burn-rate explainer", "telemetry coverage gap reviewer", "FinOps anomaly summarizer", "runtime rightsizing reviewer", "post-incident metric learning writer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["observability receipt MCP tool", "SLO receipt MCP tool", "OpenCost allocation MCP tool", "autoscaling policy MCP tool", "telemetry pipeline MCP tool"])
    write_json(ROOT / "catalog" / "observability-cost-runtime-patterns.json", {"schema": "common-capability-actions.observability_cost_runtime_patterns.v1", "patterns": patterns, "updated_at": NOW})


def top_actions(actions: list[dict[str, object]], count: int, predicate=lambda item: True) -> list[dict[str, object]]:
    return sorted([item for item in actions if predicate(item)], key=lambda item: (-int(item["teleon_fit_score"]), str(item["action_id"])))[:count]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text("# Top 50 Capability Actions\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({action['teleon_fit_score']}/50)" for index, action in enumerate(top_actions(actions, 50), 1)) + "\n")
    (reports / "top-20-agent-tools.md").write_text("# Top 20 Agent Tools\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['one_liner']}" for index, action in enumerate(top_actions(actions, 20, lambda item: "MCP tool" in item.get("agent_interfaces", []) or "HTTP API" in item.get("agent_interfaces", [])), 1)) + "\n")
    (reports / "top-20-quick-demos.md").write_text("# Top 20 Quick Demos\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({', '.join(action.get('runtime_classes', [])[:3])})" for index, action in enumerate(top_actions(actions, 20, lambda item: "local_function" in item.get("runtime_classes", []) or "local_job" in item.get("runtime_classes", []) or "browser_worker" in item.get("runtime_classes", [])), 1)) + "\n")


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "observability-cost-runtime-worker-actions.md").write_text(f"""# Observability, Telemetry, SLOs, Incident Analytics, Cost Governance, And Runtime Optimization Worker Actions

Batch completed: `{NOW}`

This slice adds OpenTelemetry instrumentation coverage, OTLP collector pipeline
receipts, semantic-convention gates, trace-context propagation packets, log/trace
correlation, OpenMetrics scrape contracts, Prometheus recording and alert rule
reviews, OpenSLO validation, error-budget burn, SLI query receipts, alert-fatigue
suppression, post-incident metric learning, CloudEvents telemetry, OpenCost and
FinOps allocation, anomaly and unit economics packets, Kubernetes rightsizing,
HPA/VPA/KEDA policy review, quota/capacity packets, profiling hotspots, and
saturation/headroom optimization.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Observability changes are production control changes: alert suppression,
  label drops, collector routing, SLO updates, and dashboard removals need
  owner, expiry, privacy, and incident-impact receipts.
- SLO and SLI workflows need query provenance, objective windows, burn-rate
  policy, missing-data handling, and release/incident decision boundaries.
- Cost governance needs allocation method, owner, shared/idle cost treatment,
  anomaly confidence, and reliability context before chargeback or optimization.
- Runtime optimization must combine usage, saturation, SLO impact, budget,
  quotas, rollout, and rollback evidence before resource or scaling changes.

## Honest Gaps

- No package was installed and no OpenTelemetry, Prometheus, OpenSLO,
  OpenMetrics, Grafana, CloudEvents, OpenCost, FinOps, Kubernetes, KEDA, NIST,
  OpenLineage, observability backend, metrics database, tracing system,
  profiling system, billing system, cluster, cloud resource, paid API, secret,
  browser, container, or production runtime system was executed or called by
  this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local observability, SLO, cost, incident, or
  runtime integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "observability-cost-runtime.md"
    marker = "## Batch 52 Expansion"
    text = path.read_text() if path.exists() else "# Observability / SLO / Cost / Runtime Optimization Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Observability and telemetry: OpenTelemetry coverage, OTLP collector routing,
  semantic conventions, W3C trace context, log/trace correlation, OpenMetrics,
  Prometheus rules, Loki logs, Pyroscope profiles, and CloudEvents delivery.
- SLO and incident analytics: OpenSLO object validation, SLI query receipts,
  error-budget burn, alert fatigue, post-incident metric learning, and runbook
  gates.
- Cost governance: OpenCost allocation, FinOps/FOCUS mapping, anomaly
  management, unit economics, shared/idle cost treatment, and owner routing.
- Runtime optimization: Kubernetes requests/limits, HPA, VPA, KEDA, resource
  quotas, saturation/headroom, rollout/rollback, and SLO/budget tradeoffs.

Representative Batch 52 action IDs:

{action_ids}

Primary Batch 52 report:

```text
/home/username/code_projects/common-capability-actions/reports/observability-cost-runtime-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: fifty-two bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 52 added observability, telemetry, SLO, incident analytics, cost
governance, and runtime optimization workflow actions. High-fit additions
include OTel instrumentation coverage, OTLP collector pipeline receipts,
semantic-convention gates, trace context packets, log/trace correlation,
OpenMetrics scrape contracts, Prometheus recording/alert rules, OpenSLO
validation, error budget burn-rate packets, SLI query receipts, alert-fatigue
suppression, post-incident metric learning, CloudEvents telemetry, OpenCost and
FinOps allocation, anomaly management, unit economics, Kubernetes rightsizing,
HPA/VPA/KEDA policy review, quotas, profiling, and saturation/headroom packets.

Strategic finding:

Teleon should treat observability, cost, and runtime optimization as governed
control-plane changes. CapabilityTasks should preserve telemetry source handles,
query receipts, SLO/objective context, alert owner/runbook/expiry, privacy and
retention constraints, allocation methods, cost owners, resource budgets,
metric freshness, rollout/rollback, and SLO impact before agents suppress
alerts, change capacity, or optimize spend.

No packages were installed. No OpenTelemetry, Prometheus, OpenSLO, OpenMetrics,
Grafana, CloudEvents, OpenCost, FinOps, Kubernetes, KEDA, NIST, OpenLineage,
observability backend, metrics database, tracing system, profiling system,
billing system, cluster, cloud resource, paid API, secret, browser, container,
or production runtime system was used by this batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({
        "current_slice": SLICE,
        "last_batch_completed_at": NOW,
        "last_updated": NOW,
        "current_batch": BATCH,
        "catalog_entries": len(actions),
        "capability_action_count": len(actions),
        "source_count": source_count,
        "quarantine_count": quarantine_count,
        "quarantine_items": quarantine_count,
        "next_slice": NEXT_SLICE,
    })
    focus = [
        "OpenTelemetry, OTLP, semantic conventions, W3C Trace Context, OpenMetrics, Prometheus, Loki, Pyroscope, and CloudEvents for telemetry, query, trace, log, metric, profile, and event workflows",
        "OpenSLO, Prometheus rules, PromQL, and NIST incident guidance for SLO, SLI, alerting, burn-rate, and post-incident analytics workflows",
        "OpenCost, OpenCost specification, FinOps Framework, and FOCUS for cost allocation, anomaly, unit economics, showback, and chargeback workflows",
        "Kubernetes requests/limits, HPA, VPA, ResourceQuota, KEDA ScaledObject/ScaledJob, and OpenLineage for runtime optimization, capacity, autoscaling, and lineage-aware operations workflows",
    ]
    state["batch_52"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/observability-cost-runtime-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_52"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 52 - Observability, telemetry, SLOs, incident analytics, cost governance, and runtime optimization workflows"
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

Quarantine items added: {len(QUARANTINE)}.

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

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No OpenTelemetry, Prometheus, OpenSLO, OpenMetrics, Grafana, CloudEvents,
  OpenCost, FinOps, Kubernetes, KEDA, NIST, OpenLineage, observability backend,
  metrics database, tracing system, profiling system, billing system, cluster,
  cloud resource, paid API, secret, browser, container, or production runtime
  system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 52" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 52

Completed observability, telemetry, SLOs, incident analytics, cost governance,
and runtime optimization workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/observability-cost-runtime-worker-actions.md
```

New high-fit observability/cost/runtime candidates:

- `observability.otlp_collector_pipeline_receipt`
- `observability.prometheus_alert_rule_runbook_gate`
- `slo.openslo_object_validation_packet`
- `slo.error_budget_burn_rate_packet`
- `cost.opencost_allocation_reconciliation_packet`
- `cost.finops_scope_allocation_packet`
- `runtime.kubernetes_request_limit_rightsize_packet`
- `runtime.hpa_metric_scaling_policy_packet`
- `runtime.keda_event_scaling_packet`
- `runtime.saturation_headroom_optimization_packet`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
    actions = load_actions()
    canonical = {action["action_id"]: action for action in ACTIONS}
    updated_existing = 0
    for index, existing in enumerate(actions):
        candidate = canonical.get(existing["action_id"])
        if candidate is not None and existing != candidate:
            actions[index] = candidate
            updated_existing += 1

    existing_ids = {action["action_id"] for action in actions}
    new_actions = [action for action in ACTIONS if action["action_id"] not in existing_ids]
    actions.extend(new_actions)
    write_actions(actions)

    source_added = update_sources()
    quarantine_added = update_quarantine()
    update_pattern_files()
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()
    write_use_case_page()

    source_registry = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    quarantine = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    source_count = len(source_registry.get("sources", []))
    quarantine_count = len(quarantine.get("items", []))
    update_state(actions, quarantine_count, source_count)
    write_executive_summary(actions, quarantine_count, source_count)

    print(json.dumps({
        "batch": BATCH,
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": source_added,
        "new_quarantine": quarantine_added,
    }, indent=2))


if __name__ == "__main__":
    main()
