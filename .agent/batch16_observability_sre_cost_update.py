#!/usr/bin/env python3
"""Append Batch 16 observability, SRE, cost, capacity, and runtime actions."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T19:58:14Z"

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


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for i in range(max(0, 50 - total)):
        values[-1 - i] = 4
    return dict(zip(SCORE_FIELDS, values))


SOURCES = [
    ("opentelemetry.signals", "Signals", "https://opentelemetry.io/docs/concepts/signals/", "OpenTelemetry", "Official OpenTelemetry concepts page for traces, metrics, logs, baggage, and profiles."),
    ("opentelemetry.semantic_conventions", "OpenTelemetry semantic conventions", "https://opentelemetry.io/docs/specs/semconv/", "OpenTelemetry", "Official OpenTelemetry semantic conventions for standardized telemetry attributes and schemas."),
    ("prometheus.alerting_rules", "Alerting rules", "https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/", "Prometheus", "Official Prometheus alerting-rules documentation for rule conditions, labels, annotations, and firing behavior."),
    ("prometheus.alertmanager", "Alertmanager", "https://prometheus.io/docs/alerting/latest/alertmanager/", "Prometheus", "Official Alertmanager documentation for grouping, inhibition, silences, routing, and notification integrations."),
    ("grafana.alerting", "Grafana Alerting", "https://grafana.com/docs/grafana/latest/alerting/", "Grafana", "Official Grafana Alerting documentation for alert rules, notifications, monitoring, and triage."),
    ("google.sre_alerting_on_slos", "Prometheus Alerting: Turn SLOs into Alerts", "https://sre.google/workbook/alerting-on-slos/", "Google SRE Workbook", "Google SRE Workbook chapter on alerting from SLOs and error-budget burn rates."),
    ("google.sre_incident_response", "Incident Response", "https://sre.google/workbook/incident-response/", "Google SRE Workbook", "Google SRE Workbook chapter on incident response practices and evidence."),
    ("kubernetes.hpa", "Horizontal Pod Autoscaling", "https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/", "Kubernetes", "Official Kubernetes HPA documentation for scaling workload replicas from observed metrics."),
    ("kubernetes.resource_management", "Resource Management for Pods and Containers", "https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/", "Kubernetes", "Official Kubernetes resource request and limit documentation for CPU, memory, and container resource behavior."),
    ("keda.scaled_objects", "Scaling Deployments, StatefulSets & Custom Resources", "https://keda.sh/docs/2.20/concepts/scaling-deployments/", "KEDA", "Official KEDA ScaledObject documentation for event-driven autoscaling of Kubernetes workloads."),
    ("aws.cloudwatch", "What is Amazon CloudWatch?", "https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html", "AWS", "Official Amazon CloudWatch documentation for metrics, logs, alarms, events, dashboards, and observability."),
    ("aws.compute_optimizer", "What is AWS Compute Optimizer?", "https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html", "AWS", "Official AWS Compute Optimizer documentation for rightsizing and recommendation workflows."),
    ("aws.budgets", "Managing your costs with AWS Budgets", "https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html", "AWS", "Official AWS Budgets documentation for cost and usage budget monitoring."),
    ("google.cloud_monitoring", "Cloud Monitoring documentation", "https://docs.cloud.google.com/monitoring/docs", "Google Cloud", "Official Google Cloud Monitoring documentation for observability, metrics, dashboards, uptime checks, and alerting."),
    ("google.billing_budgets", "Create, edit, or delete budgets and budget alerts", "https://docs.cloud.google.com/billing/docs/how-to/budgets", "Google Cloud", "Official Google Cloud Billing documentation for budgets and budget alerts."),
    ("azure.monitor_overview", "Azure Monitor overview", "https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/overview", "Microsoft", "Official Azure Monitor overview for metrics, logs, alerts, dashboards, and observability data."),
    ("azure.cost_budgets", "Create and manage budgets", "https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets", "Microsoft", "Official Azure Cost Management tutorial for budgets and alerts."),
    ("opencost.docs", "OpenCost overview", "https://opencost.io/docs/", "OpenCost", "Official OpenCost documentation for Kubernetes cost monitoring and allocation."),
    ("github.actions_run_logs", "Using workflow run logs", "https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs", "GitHub", "Official GitHub Actions workflow-run logs documentation for job and step troubleshooting."),
    ("github.actions_billing", "GitHub Actions billing", "https://docs.github.com/en/billing/concepts/product-billing/github-actions", "GitHub", "Official GitHub Actions billing documentation for minutes, storage, caches, artifacts, and cost measurement."),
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


URLS = {sid: url for sid, _, url, _, _ in SOURCES}
TELEMETRY = [URLS["opentelemetry.signals"], URLS["opentelemetry.semantic_conventions"], URLS["aws.cloudwatch"], URLS["google.cloud_monitoring"], URLS["azure.monitor_overview"]]
ALERTING = [URLS["prometheus.alerting_rules"], URLS["prometheus.alertmanager"], URLS["grafana.alerting"], URLS["google.sre_alerting_on_slos"]]
INCIDENT = [URLS["google.sre_incident_response"], URLS["github.actions_run_logs"], URLS["aws.cloudwatch"], URLS["grafana.alerting"]]
K8S_RUNTIME = [URLS["kubernetes.hpa"], URLS["kubernetes.resource_management"], URLS["keda.scaled_objects"], URLS["opentelemetry.signals"]]
COST = [URLS["aws.budgets"], URLS["google.billing_budgets"], URLS["azure.cost_budgets"], URLS["opencost.docs"], URLS["aws.compute_optimizer"], URLS["github.actions_billing"]]


def action(
    action_id: str,
    display_name: str,
    category: str,
    one_liner: str,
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
    forbidden: list[str],
    receipt_fields: list[str],
    openhubs: list[str],
    total_score: int,
    sources: list[str],
    notes: str,
    implementations: list[str] | None = None,
) -> dict[str, object]:
    return {
        "action_id": action_id,
        "display_name": display_name,
        "category": category,
        "one_liner": one_liner,
        "common_current_implementations": implementations or ["cloud_function", "queue_worker", "k8s_job"],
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
        "security_policy": {"secrets_required": False, "forbidden": forbidden},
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
        "observability.metric_slo_snapshot",
        "Metric SLO Snapshot",
        "devops_sre",
        "Snapshot SLI, SLO, burn-rate windows, source queries, thresholds, owners, and freshness into a compact SRE receipt.",
        "Agents need stable service-health evidence before changing runtime class, promoting code, or paging humans.",
        "MetricSLOSnapshotRequest.v1",
        "MetricSLOSnapshotReceipt.v1",
        ["cron_worker", "cloud_function", "k8s_job", "local_function"],
        ["schedule", "MCP tool", "HTTP API", "CLI"],
        "read_sli_queries_compute_windowed_slo_status_and_hash_source_queries",
        "route_missing_or_stale_sli_query_to_sre_review",
        ["service_recorded", "sli_query_hash_present", "slo_target_present", "window_recorded", "freshness_recorded", "decision_recorded"],
        "tenant + service + slo_id + window + query_hash",
        "retry_read_only_metric_fetch_with_same_window",
        "dead_letter_missing_slo_or_metric_source",
        ["invent_slo_status", "page_without_owner", "ignore_stale_metric_window"],
        ["tenant", "service", "slo_id", "window", "burn_rate", "freshness", "receipt_id"],
        ["OpenReceiptHub", "OpenVerificationHub", "OpenStateHub", "OpenBenchmarkHub"],
        50,
        ALERTING + TELEMETRY,
        "Base SRE primitive for governed runtime changes.",
    ),
    action(
        "observability.error_budget_burn_alert",
        "Error Budget Burn Alert",
        "notification_alerting",
        "Evaluate multi-window error-budget burn, severity, owner, route, silence status, and runbook pointer before alert delivery.",
        "Agents should alert on budget burn evidence rather than vague health summaries.",
        "ErrorBudgetBurnAlertRequest.v1",
        "ErrorBudgetBurnAlertReceipt.v1",
        ["cloud_function", "queue_worker", "cron_worker", "durable_workflow"],
        ["event trigger", "webhook", "MCP tool", "dashboard action"],
        "evaluate_error_budget_burn_rules_and_route_alert_with_owner_and_runbook",
        "suppress_or_review_alert_when_owner_slo_or_freshness_is_missing",
        ["slo_id_present", "burn_rate_computed", "window_recorded", "owner_route_present", "silence_status_checked", "runbook_present"],
        "service + slo_id + window + alert_rule_version",
        "retry_metric_query_and_notification_delivery_with_dedupe_key",
        "dead_letter_missing_owner_or_slo_rule",
        ["page_without_dedupe", "ignore_silence_policy", "fabricate_burn_rate"],
        ["service", "slo_id", "burn_rate", "severity", "route", "silence_status", "runbook_url"],
        ["OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub", "OpenHardeningHub"],
        50,
        ALERTING + [URLS["google.sre_alerting_on_slos"]],
        "High-fit page/route gate for service owners.",
    ),
    action(
        "observability.alert_fingerprint_dedupe",
        "Alert Fingerprint Dedupe",
        "notification_alerting",
        "Normalize alerts into fingerprints with source, labels, severity, correlation keys, dedupe window, inhibition status, and receipt evidence.",
        "Agents need a deterministic way to avoid duplicate paging storms while preserving alert receipts.",
        "AlertFingerprintDedupeRequest.v1",
        "AlertFingerprintDedupeReceipt.v1",
        ["queue_worker", "cloud_function", "durable_workflow", "local_function"],
        ["webhook", "event trigger", "MCP tool", "HTTP API"],
        "canonicalize_alert_labels_compute_fingerprint_and_check_active_group",
        "route_ambiguous_or_missing_label_alerts_to_alert_quality_review",
        ["fingerprint_present", "source_recorded", "severity_recorded", "dedupe_window_checked", "decision_recorded"],
        "source + fingerprint + dedupe_window",
        "retry_state_lookup_and_notification_delivery",
        "dead_letter_missing_required_labels",
        ["drop_alert_without_receipt", "merge_unrelated_services", "ignore_inhibition_status"],
        ["source", "fingerprint", "service", "severity", "dedupe_status", "group_id", "decision"],
        ["OpenStateHub", "OpenReceiptHub", "OpenHardeningHub", "OpenReviewHub"],
        49,
        [URLS["prometheus.alertmanager"], URLS["grafana.alerting"], URLS["aws.cloudwatch"]],
        "Turns raw alert events into governed alert state.",
    ),
    action(
        "observability.alert_route_silence_policy",
        "Alert Route Silence Policy",
        "notification_alerting",
        "Check alert route, receiver, inhibition, silence, maintenance window, owner, and escalation policy before notifying or suppressing.",
        "Agents need a route decision receipt before muting or paging a production alert.",
        "AlertRouteSilencePolicyRequest.v1",
        "AlertRouteSilencePolicyReceipt.v1",
        ["cloud_function", "queue_worker", "local_function", "durable_workflow"],
        ["webhook", "HTTP API", "MCP tool", "event trigger"],
        "evaluate_route_tree_silence_and_inhibition_policy_then_emit_decision",
        "route_unknown_owner_or_unmatched_alert_to_sre_review",
        ["route_matched", "receiver_recorded", "silence_checked", "maintenance_window_checked", "owner_recorded", "decision_recorded"],
        "alert_fingerprint + route_policy_version + silence_manifest_hash",
        "retry_policy_lookup_not_duplicate_page",
        "dead_letter_unmatched_route_or_policy_parse_failure",
        ["create_silence_without_approval", "suppress_sev1_without_receipt", "page_unknown_owner"],
        ["alert_fingerprint", "route", "receiver", "silence_status", "maintenance_window", "decision", "policy_version"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenStateHub"],
        49,
        [URLS["prometheus.alertmanager"], URLS["grafana.alerting"]],
        "Useful boundary before automatic alert suppression.",
    ),
    action(
        "observability.incident_timeline_evidence_pack",
        "Incident Timeline Evidence Pack",
        "devops_sre",
        "Assemble incident events, alerts, deploys, logs, traces, owner notes, workflow logs, and timestamps into a source-handled timeline.",
        "Agents need incident evidence packets before summarizing root cause or proposing remediation.",
        "IncidentTimelineEvidencePackRequest.v1",
        "IncidentTimelineEvidencePackReceipt.v1",
        ["durable_workflow", "queue_worker", "k8s_job", "local_job"],
        ["dashboard action", "MCP tool", "CLI", "HTTP API"],
        "collect_read_only_incident_sources_sort_by_timestamp_and_hash_timeline",
        "route_missing_or_conflicting_timeline_sources_to_human_review",
        ["incident_id_present", "source_handles_present", "timeline_hash_present", "timezone_recorded", "conflicts_recorded"],
        "tenant + incident_id + source_manifest_hash",
        "retry_read_only_source_collection",
        "dead_letter_unreachable_source_or_clock_conflict",
        ["fabricate_root_cause", "publish_sensitive_logs_without_redaction", "drop_conflicting_events"],
        ["incident_id", "source_count", "timeline_hash", "conflict_count", "timezone", "review_required", "receipt_id"],
        ["OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenVerificationHub"],
        50,
        INCIDENT + TELEMETRY,
        "Foundational SRE evidence object for postmortems and agent runbooks.",
    ),
    action(
        "observability.telemetry_schema_drift_check",
        "Telemetry Schema Drift Check",
        "data_validation",
        "Compare emitted telemetry attributes, metric names, log fields, and trace spans against semantic conventions and service contracts.",
        "Agents need telemetry contract evidence before relying on metrics, logs, or traces for runtime decisions.",
        "TelemetrySchemaDriftCheckRequest.v1",
        "TelemetrySchemaDriftCheckReceipt.v1",
        ["k8s_job", "cron_worker", "local_function", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        "compare_observed_telemetry_keys_to_contract_and_semantic_conventions",
        "route_unknown_or_breaking_telemetry_changes_to_observability_review",
        ["contract_present", "observed_keys_recorded", "unknown_key_count_recorded", "breaking_change_status_recorded", "manifest_hash_present"],
        "service + telemetry_contract_version + observed_window",
        "retry_read_only_telemetry_sample_fetch",
        "dead_letter_missing_contract_or_unparseable_sample",
        ["silently_accept_metric_rename", "drop_unknown_fields_without_receipt", "trust_unversioned_telemetry"],
        ["service", "contract_version", "unknown_count", "breaking_count", "sample_window", "manifest_hash", "decision"],
        ["OpenVerificationHub", "OpenHardeningHub", "OpenReceiptHub", "OpenStateHub"],
        48,
        [URLS["opentelemetry.semantic_conventions"], URLS["opentelemetry.signals"]],
        "Prevents brittle agents from optimizing against renamed or stale metrics.",
    ),
    action(
        "observability.synthetic_probe_receipt",
        "Synthetic Probe Receipt",
        "context_freshness",
        "Run or record uptime/synthetic probe results with target, region, status, latency, response hash, freshness, and escalation route.",
        "Agents need independent service availability evidence before concluding an app or workflow is healthy.",
        "SyntheticProbeReceiptRequest.v1",
        "SyntheticProbeReceipt.v1",
        ["cron_worker", "cloud_function", "edge_function", "k8s_job"],
        ["schedule", "HTTP API", "MCP tool", "event trigger"],
        "execute_or_ingest_probe_and_validate_status_latency_and_response_hash",
        "route_probe_failure_or_stale_probe_to_sre_review",
        ["target_recorded", "region_recorded", "status_recorded", "latency_recorded", "freshness_recorded", "response_hash_present"],
        "target + region + probe_profile + probe_window",
        "retry_probe_with_jitter_and_same_profile",
        "dead_letter_dns_tls_or_target_policy_failure",
        ["probe_private_targets_without_approval", "ignore_tls_or_redirect_changes", "claim_health_from_single_stale_probe"],
        ["target", "region", "status", "latency_ms", "response_hash", "freshness", "receipt_id"],
        ["OpenReceiptHub", "OpenVerificationHub", "OpenEndpointHub", "OpenStateHub"],
        48,
        [URLS["google.cloud_monitoring"], URLS["aws.cloudwatch"], URLS["azure.monitor_overview"]],
        "Local and cloud-friendly health check primitive.",
    ),
    action(
        "observability.dashboard_panel_manifest_snapshot",
        "Dashboard Panel Manifest Snapshot",
        "context_freshness",
        "Snapshot dashboard panels, queries, variables, owners, data sources, thresholds, links, and screenshot or JSON hashes.",
        "Agents need dashboard manifests before editing observability surfaces or citing dashboard status.",
        "DashboardPanelManifestSnapshotRequest.v1",
        "DashboardPanelManifestSnapshotReceipt.v1",
        ["cron_worker", "browser_worker", "local_job", "k8s_job"],
        ["schedule", "CLI", "MCP tool", "dashboard action"],
        "fetch_dashboard_json_or_rendered_page_and_hash_panel_query_manifest",
        "route_private_or_unowned_dashboards_to_human_review",
        ["dashboard_id_present", "panel_count_recorded", "query_hashes_present", "owner_recorded", "manifest_hash_present"],
        "dashboard_id + datasource_manifest_hash + snapshot_date",
        "retry_read_only_dashboard_fetch_or_render",
        "dead_letter_auth_required_or_unparseable_dashboard",
        ["scrape_private_dashboards_without_approval", "rewrite_queries_during_snapshot", "publish_sensitive_query_values"],
        ["dashboard_id", "panel_count", "datasource_count", "owner", "manifest_hash", "screenshot_hash", "snapshot_at"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub"],
        46,
        [URLS["grafana.alerting"], URLS["aws.cloudwatch"], URLS["google.cloud_monitoring"]],
        "Supports public or approved internal dashboard governance.",
    ),
    action(
        "observability.log_sampling_policy_gate",
        "Log Sampling Policy Gate",
        "devops_sre",
        "Evaluate log sampling, retention, redaction, severity, tenant, and incident-mode policy before increasing or suppressing log volume.",
        "Agents need a policy gate before changing logs that affect cost, privacy, or incident visibility.",
        "LogSamplingPolicyGateRequest.v1",
        "LogSamplingPolicyGateReceipt.v1",
        ["local_function", "cloud_function", "k8s_job", "queue_worker"],
        ["MCP tool", "HTTP API", "CLI", "event trigger"],
        "compare_requested_log_sampling_change_to_policy_and_current_incident_mode",
        "deny_or_review_high_cost_or_privacy_sensitive_log_changes",
        ["service_recorded", "current_sampling_recorded", "requested_sampling_recorded", "retention_policy_checked", "decision_recorded"],
        "service + log_stream + policy_version + requested_change_hash",
        "retry_policy_lookup_not_log_change",
        "dead_letter_missing_log_policy_or_owner",
        ["increase_sensitive_logging_without_redaction", "disable_error_logs_without_approval", "ignore_cost_impact"],
        ["service", "log_stream", "current_sampling", "requested_sampling", "incident_mode", "policy_version", "decision"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"],
        47,
        TELEMETRY + COST,
        "Connects observability decisions with cost and privacy control.",
    ),
    action(
        "observability.trace_sampling_policy_receipt",
        "Trace Sampling Policy Receipt",
        "devops_sre",
        "Record trace sampling rules, service scope, tail/head mode, incident override, cost budget, and policy decision receipts.",
        "Agents need trace sampling evidence before changing visibility or cost in distributed systems.",
        "TraceSamplingPolicyReceiptRequest.v1",
        "TraceSamplingPolicyReceipt.v1",
        ["local_function", "k8s_job", "cloud_function", "queue_worker"],
        ["CLI", "MCP tool", "HTTP API", "event trigger"],
        "evaluate_trace_sampling_policy_against_service_slo_incident_and_budget_context",
        "route_unknown_service_or_high_cost_sampling_change_to_review",
        ["service_recorded", "sampling_mode_recorded", "budget_checked", "incident_override_checked", "decision_recorded"],
        "service + sampling_policy_version + requested_change_hash",
        "retry_policy_and_budget_lookup_not_sampling_change",
        "dead_letter_missing_sampling_policy_or_service_owner",
        ["disable_traces_during_incident", "increase_sampling_without_budget_check", "log_sensitive_trace_attributes"],
        ["service", "sampling_mode", "current_rate", "requested_rate", "budget_status", "incident_mode", "decision"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenVerificationHub"],
        47,
        [URLS["opentelemetry.signals"], URLS["opentelemetry.semantic_conventions"], URLS["aws.cloudwatch"]],
        "Useful runtime optimization boundary for tracing-heavy services.",
    ),
    action(
        "sre.runbook_execution_dry_run",
        "Runbook Execution Dry Run",
        "devops_sre",
        "Parse a runbook into proposed commands, required approvals, expected observations, rollback steps, and execution receipts without mutating systems.",
        "Agents need runbook dry-runs before touching production or performing incident remediation.",
        "RunbookExecutionDryRunRequest.v1",
        "RunbookExecutionDryRunReceipt.v1",
        ["local_job", "durable_workflow", "human_review", "queue_worker"],
        ["CLI", "MCP tool", "dashboard action", "HTTP API"],
        "extract_steps_permissions_observations_and_rollback_from_runbook_without_execution",
        "route_destructive_or_ambiguous_steps_to_human_review",
        ["runbook_source_present", "step_count_recorded", "destructive_step_count_recorded", "approval_requirements_recorded", "rollback_present"],
        "runbook_hash + incident_id + dry_run_profile",
        "retry_read_only_parse_and_policy_check",
        "dead_letter_unparseable_runbook_or_missing_owner",
        ["execute_commands_during_dry_run", "hide_destructive_steps", "skip_approval_boundary"],
        ["runbook_hash", "incident_id", "step_count", "destructive_count", "approval_count", "rollback_status", "decision"],
        ["OpenReviewHub", "OpenHarnessHub", "OpenReceiptHub", "OpenHardeningHub"],
        49,
        INCIDENT + [URLS["prometheus.alertmanager"]],
        "Good local demo and high-value safety primitive.",
    ),
    action(
        "sre.incident_postmortem_evidence_pack",
        "Incident Postmortem Evidence Pack",
        "devops_sre",
        "Compile postmortem evidence with impact, timeline, alerts, changes, contributing factors, action items, owners, and citation handles.",
        "Agents need source-backed postmortem packs before drafting narratives or assigning remediation.",
        "IncidentPostmortemEvidencePackRequest.v1",
        "IncidentPostmortemEvidencePackReceipt.v1",
        ["durable_workflow", "queue_worker", "local_job", "human_review"],
        ["dashboard action", "MCP tool", "CLI", "HTTP API"],
        "join_incident_timeline_alerts_changes_and_action_items_with_source_handles",
        "route_uncertain_root_cause_or_missing_impact_to_human_review",
        ["incident_id_present", "impact_recorded", "timeline_hash_present", "action_items_recorded", "source_handles_present"],
        "incident_id + timeline_hash + source_manifest_hash",
        "retry_read_only_source_collection",
        "dead_letter_missing_timeline_or_impact_source",
        ["fabricate_root_cause", "assign_owner_without_evidence", "publish_sensitive_logs"],
        ["incident_id", "impact_hash", "timeline_hash", "source_count", "action_item_count", "review_required", "receipt_id"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenReconciliationHub", "OpenVerificationHub"],
        49,
        INCIDENT + [URLS["google.sre_incident_response"]],
        "Turns agent postmortems into evidence-first workflows.",
    ),
    action(
        "sre.change_failure_rate_snapshot",
        "Change Failure Rate Snapshot",
        "benchmark_eval_harness",
        "Correlate deploys, workflow runs, incidents, rollbacks, alerts, and SLO impact into a change-failure-rate receipt.",
        "Agents need objective delivery-health metrics before recommending release-process changes.",
        "ChangeFailureRateSnapshotRequest.v1",
        "ChangeFailureRateSnapshotReceipt.v1",
        ["cron_worker", "k8s_job", "cloud_function", "local_job"],
        ["schedule", "MCP tool", "CLI", "HTTP API"],
        "join_deploy_events_workflow_logs_incidents_and_rollbacks_for_windowed_rate",
        "route_missing_deploy_or_incident_sources_to_engineering_review",
        ["window_recorded", "deploy_count_recorded", "failure_count_recorded", "rollback_count_recorded", "source_manifest_hash_present"],
        "service + window + source_manifest_hash",
        "retry_read_only_source_collection",
        "dead_letter_missing_deploy_or_incident_source",
        ["count_unverified_failures", "ignore_rollbacks", "publish_unredacted_workflow_logs"],
        ["service", "window", "deploy_count", "failure_count", "rollback_count", "rate", "source_manifest_hash"],
        ["OpenBenchmarkHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenVerificationHub"],
        48,
        [URLS["github.actions_run_logs"], URLS["google.sre_incident_response"], URLS["opentelemetry.signals"]],
        "Bridges CI/CD, incident, and SLO evidence.",
    ),
    action(
        "runtime.k8s_hpa_recommendation_pack",
        "K8s HPA Recommendation Pack",
        "devops_sre",
        "Prepare HPA target, metric, min/max replica, utilization, SLO, cost, and rollback evidence before autoscaling changes.",
        "Agents need proposal packets before changing Kubernetes autoscaling configuration.",
        "K8sHPARecommendationPackRequest.v1",
        "K8sHPARecommendationPackReceipt.v1",
        ["k8s_job", "local_function", "cloud_function", "human_review"],
        ["CLI", "MCP tool", "dashboard action", "HTTP API"],
        "compare_current_hpa_workload_metrics_slo_and_cost_context_to_generate_proposal",
        "route_apply_request_to_human_review_with_rollback_plan",
        ["workload_recorded", "current_hpa_recorded", "metric_target_recorded", "slo_context_checked", "rollback_plan_present"],
        "cluster + namespace + workload + hpa_policy_version + proposal_hash",
        "retry_read_only_cluster_and_metric_fetch",
        "dead_letter_missing_workload_hpa_or_metric_source",
        ["apply_hpa_without_approval", "ignore_slo_or_cost_impact", "set_unbounded_max_replicas"],
        ["cluster", "namespace", "workload", "current_replicas", "proposed_min_max", "metric_target", "proposal_hash"],
        ["OpenOptimizationHub", "OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub"],
        50,
        K8S_RUNTIME + TELEMETRY,
        "Core K8s runtime standardization candidate.",
    ),
    action(
        "runtime.k8s_resource_request_limit_review",
        "K8s Resource Request Limit Review",
        "devops_sre",
        "Review Kubernetes CPU/memory requests, limits, observed usage, throttling, OOM events, SLO impact, and cost allocation before changes.",
        "Agents need evidence before recommending resource requests or limits that can cause throttling, OOMs, or waste.",
        "K8sResourceRequestLimitReviewRequest.v1",
        "K8sResourceRequestLimitReviewReceipt.v1",
        ["k8s_job", "cron_worker", "local_function", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        "compare_resource_specs_to_usage_throttling_oom_slo_and_cost_windows",
        "route_apply_or_destructive_downsize_to_owner_review",
        ["workload_recorded", "requests_limits_recorded", "usage_window_recorded", "oom_or_throttle_status_recorded", "recommendation_hash_present"],
        "cluster + namespace + workload + usage_window + recommendation_policy",
        "retry_read_only_metrics_and_spec_fetch",
        "dead_letter_missing_usage_or_workload_spec",
        ["downsize_without_slo_check", "remove_limits_without_policy", "ignore_oom_or_throttling_events"],
        ["cluster", "namespace", "workload", "cpu_request", "memory_request", "usage_window", "recommendation_hash"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"],
        50,
        [URLS["kubernetes.resource_management"], URLS["aws.compute_optimizer"], URLS["opencost.docs"]],
        "Strong runtime and cost-control CapabilityTask.",
    ),
    action(
        "runtime.keda_scaling_policy_snapshot",
        "KEDA Scaling Policy Snapshot",
        "devops_sre",
        "Snapshot KEDA ScaledObject triggers, polling, cooldown, replica bounds, fallback, ownership, and queue metric evidence.",
        "Agents need event-driven autoscaling truth before proposing KEDA or worker runtime changes.",
        "KEDAScalingPolicySnapshotRequest.v1",
        "KEDAScalingPolicySnapshotReceipt.v1",
        ["k8s_job", "cron_worker", "local_function", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        "read_scaledobject_specs_and_external_metric_sources_then_hash_policy_manifest",
        "route_missing_trigger_or_owner_to_runtime_review",
        ["scaledobject_recorded", "trigger_count_recorded", "replica_bounds_recorded", "fallback_status_recorded", "manifest_hash_present"],
        "cluster + namespace + scaledobject + snapshot_window",
        "retry_read_only_scaledobject_and_metric_fetch",
        "dead_letter_missing_scaledobject_or_trigger_source",
        ["change_scaling_trigger_without_approval", "ignore_fallback_policy", "set_unbounded_replicas"],
        ["cluster", "namespace", "scaledobject", "trigger_count", "min_replicas", "max_replicas", "manifest_hash"],
        ["OpenStateHub", "OpenOptimizationHub", "OpenReceiptHub", "OpenVerificationHub"],
        48,
        [URLS["keda.scaled_objects"], URLS["kubernetes.hpa"]],
        "Important for queue/backlog worker standardization.",
    ),
    action(
        "runtime.capacity_forecast_pack",
        "Capacity Forecast Pack",
        "devops_sre",
        "Forecast capacity from usage history, SLO targets, growth assumptions, queue depth, cost, and uncertainty into a reviewable packet.",
        "Agents need bounded capacity forecasts before scaling infrastructure or cloud spend.",
        "CapacityForecastPackRequest.v1",
        "CapacityForecastPackReceipt.v1",
        ["k8s_job", "cron_worker", "cloud_function", "local_job"],
        ["schedule", "MCP tool", "CLI", "HTTP API"],
        "join_usage_metrics_slo_targets_cost_and_growth_assumptions_into_forecast",
        "route_low_confidence_or_high_spend_forecasts_to_review",
        ["usage_window_recorded", "assumptions_recorded", "slo_targets_recorded", "cost_context_checked", "confidence_recorded"],
        "service + forecast_window + assumption_hash + source_manifest_hash",
        "retry_read_only_metric_and_cost_fetch",
        "dead_letter_missing_usage_or_assumption_source",
        ["scale_without_owner_review", "hide_uncertainty", "ignore_cost_or_slo_tradeoff"],
        ["service", "forecast_window", "confidence", "capacity_delta", "cost_delta", "assumption_hash", "review_required"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenBenchmarkHub", "OpenReviewHub"],
        48,
        TELEMETRY + COST + K8S_RUNTIME,
        "Turns capacity planning into auditable runtime advice.",
    ),
    action(
        "runtime.queue_backlog_scaling_decision",
        "Queue Backlog Scaling Decision",
        "workflow_orchestration",
        "Evaluate queue depth, age, worker concurrency, error rate, cost, SLO, and KEDA/HPA policy before scaling workers.",
        "Agents need a generic scaling gate for queue workers across K8s, cloud functions, and durable workflows.",
        "QueueBacklogScalingDecisionRequest.v1",
        "QueueBacklogScalingDecisionReceipt.v1",
        ["queue_worker", "cloud_function", "k8s_job", "durable_workflow"],
        ["event trigger", "schedule", "MCP tool", "HTTP API"],
        "evaluate_backlog_age_depth_worker_health_slo_and_cost_against_scaling_policy",
        "route_scale_out_or_scale_in_when_error_rate_or_policy_is_uncertain",
        ["queue_depth_recorded", "oldest_age_recorded", "worker_health_checked", "slo_context_checked", "decision_recorded"],
        "queue + worker_pool + window + scaling_policy_version",
        "retry_metric_and_state_lookup_not_duplicate_scale_action",
        "dead_letter_missing_queue_metrics_or_worker_pool",
        ["scale_on_depth_only_without_age", "ignore_error_rate", "scale_to_zero_when_dlq_is_growing"],
        ["queue", "worker_pool", "depth", "oldest_age", "error_rate", "decision", "policy_version"],
        ["OpenOptimizationHub", "OpenStateHub", "OpenReceiptHub", "OpenVerificationHub"],
        50,
        [URLS["keda.scaled_objects"], URLS["kubernetes.hpa"], URLS["aws.cloudwatch"]],
        "Generic runtime-router input for Teleon worker actions.",
    ),
    action(
        "cost.cloud_budget_guardrail_receipt",
        "Cloud Budget Guardrail Receipt",
        "finance_accounting",
        "Check budget amount, spend-to-date, forecast, threshold, owner, alert state, and requested action before allowing cost-increasing work.",
        "Agents need budget evidence before launching or scaling paid resources.",
        "CloudBudgetGuardrailRequest.v1",
        "CloudBudgetGuardrailReceipt.v1",
        ["cloud_function", "local_function", "queue_worker", "durable_workflow"],
        ["HTTP API", "MCP tool", "event trigger", "dashboard action"],
        "compare_requested_spend_or_runtime_change_to_budget_threshold_and_forecast",
        "deny_or_route_review_when_budget_owner_or_forecast_is_missing",
        ["budget_recorded", "threshold_checked", "forecast_recorded", "owner_recorded", "decision_recorded"],
        "tenant + budget_id + action_hash + budget_period",
        "retry_budget_metadata_fetch_not_spend_action",
        "dead_letter_missing_budget_or_owner",
        ["launch_paid_resources_without_budget_check", "ignore_forecast_overrun", "auto_approve_unbounded_spend"],
        ["tenant", "budget_id", "period", "spend_to_date", "forecast", "threshold", "decision"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenReviewHub"],
        50,
        COST,
        "Directly supports Teleon cost gates for runtime selection.",
    ),
    action(
        "cost.k8s_namespace_cost_allocation_snapshot",
        "K8s Namespace Cost Allocation Snapshot",
        "finance_accounting",
        "Snapshot Kubernetes namespace/workload cost allocation, labels, owners, idle cost, shared cost, and source window into a receipt.",
        "Agents need cost allocation truth before recommending workload moves, scale-downs, or pricing changes.",
        "K8sNamespaceCostAllocationSnapshotRequest.v1",
        "K8sNamespaceCostAllocationSnapshotReceipt.v1",
        ["cron_worker", "k8s_job", "local_job", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        "collect_k8s_cost_allocation_by_namespace_workload_label_and_owner",
        "route_unlabeled_or_unowned_costs_to_finops_review",
        ["namespace_recorded", "workload_costs_recorded", "label_coverage_recorded", "owner_gap_count_recorded", "window_recorded"],
        "cluster + namespace + cost_window + allocation_policy_version",
        "retry_read_only_cost_and_label_fetch",
        "dead_letter_missing_cost_source_or_label_policy",
        ["delete_resources_from_cost_snapshot", "chargeback_without_owner_mapping", "hide_shared_or_idle_cost"],
        ["cluster", "namespace", "cost_window", "allocated_cost", "idle_cost", "owner_gap_count", "receipt_id"],
        ["OpenReceiptHub", "OpenOptimizationHub", "OpenStateHub", "OpenReconciliationHub"],
        49,
        [URLS["opencost.docs"], URLS["kubernetes.resource_management"]],
        "Concrete FinOps + Kubernetes worker candidate.",
    ),
    action(
        "cost.unused_resource_recommendation_review",
        "Unused Resource Recommendation Review",
        "finance_accounting",
        "Review unused, idle, oversized, or unattached resource recommendations with dependency, owner, SLO, backup, and rollback evidence.",
        "Agents need proposal-first cost optimization before deleting, downsizing, or detaching resources.",
        "UnusedResourceRecommendationReviewRequest.v1",
        "UnusedResourceRecommendationReviewReceipt.v1",
        ["queue_worker", "cloud_function", "k8s_job", "human_review"],
        ["dashboard action", "MCP tool", "HTTP API", "event trigger"],
        "join_optimizer_recommendations_with_owner_dependency_slo_backup_and_rollback_context",
        "route_destructive_or_low_confidence_recommendations_to_review",
        ["resource_recorded", "recommendation_recorded", "owner_recorded", "dependency_checked", "rollback_plan_present"],
        "provider + resource_id_hash + recommendation_id + policy_version",
        "retry_read_only_recommendation_and_dependency_fetch",
        "dead_letter_missing_owner_dependency_or_recommendation_source",
        ["delete_without_owner_approval", "downsize_without_slo_check", "ignore_backup_or_rollback"],
        ["provider", "resource_hash", "recommendation_id", "estimated_savings", "dependency_status", "review_required", "decision"],
        ["OpenOptimizationHub", "OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub"],
        49,
        [URLS["aws.compute_optimizer"], URLS["aws.budgets"], URLS["opencost.docs"]],
        "Common agentic FinOps action that must stay proposal-first.",
    ),
    action(
        "cost.anomaly_alert_triage_route",
        "Cost Anomaly Alert Triage Route",
        "notification_alerting",
        "Route cost anomalies with provider, account, service, tag, owner, budget, forecast, severity, and remediation playbook evidence.",
        "Agents need cost alert triage receipts before muting, escalating, or recommending resource changes.",
        "CostAnomalyAlertTriageRouteRequest.v1",
        "CostAnomalyAlertTriageRouteReceipt.v1",
        ["queue_worker", "cloud_function", "durable_workflow", "human_review"],
        ["event trigger", "webhook", "MCP tool", "dashboard action"],
        "normalize_cost_alert_context_and_route_by_budget_owner_severity_and_playbook",
        "route_unknown_owner_or_high_spend_anomaly_to_finops_review",
        ["alert_id_present", "provider_recorded", "service_recorded", "budget_checked", "owner_route_recorded", "severity_recorded"],
        "provider + alert_id + budget_id + detection_window",
        "retry_alert_metadata_and_ticket_delivery",
        "dead_letter_missing_budget_owner_or_cost_context",
        ["ignore_cost_anomaly", "auto_delete_resources_from_alert", "hide_unknown_owner_cost"],
        ["provider", "alert_id", "service", "budget_id", "forecast_delta", "severity", "route"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenStateHub"],
        48,
        COST,
        "FinOps equivalent of alert triage and incident routing.",
    ),
    action(
        "cost.ci_runner_usage_budget_check",
        "CI Runner Usage Budget Check",
        "devops_sre",
        "Check GitHub Actions minutes, runner class, artifact/cache storage, workflow logs, owner, and budget before expensive CI reruns or scale-ups.",
        "Agents need CI cost receipts before repeatedly running workflows or proposing larger runners.",
        "CIRunnerUsageBudgetCheckRequest.v1",
        "CIRunnerUsageBudgetCheckReceipt.v1",
        ["cloud_function", "local_function", "queue_worker", "cron_worker"],
        ["MCP tool", "HTTP API", "event trigger", "schedule"],
        "join_workflow_run_logs_usage_billing_plan_and_budget_context_for_decision",
        "route_large_runner_or_repeated_rerun_to_owner_review",
        ["workflow_recorded", "runner_class_recorded", "minutes_or_storage_context_recorded", "budget_checked", "decision_recorded"],
        "repo + workflow + run_attempt + budget_period",
        "retry_read_only_logs_and_billing_metadata_fetch",
        "dead_letter_missing_workflow_or_budget_context",
        ["rerun_expensive_workflows_without_budget", "delete_artifacts_without_retention_check", "ignore_cache_storage_cost"],
        ["repo", "workflow", "runner_class", "minutes_context", "storage_context", "budget_status", "decision"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenReviewHub"],
        48,
        [URLS["github.actions_run_logs"], URLS["github.actions_billing"], URLS["aws.budgets"]],
        "Practical control for coding agents and CI workers.",
    ),
    action(
        "runtime.runtime_class_route_scorecard",
        "Runtime Class Route Scorecard",
        "workflow_orchestration",
        "Score local, cloud-function, queue-worker, K8s-job, KEDA, durable-workflow, browser, and human-review runtime classes from cost, SLO, permissions, and evidence.",
        "Teleon needs a repeatable scorecard for deciding where a CapabilityTask should run.",
        "RuntimeClassRouteScorecardRequest.v1",
        "RuntimeClassRouteScorecardReceipt.v1",
        ["local_function", "cloud_function", "queue_worker", "durable_workflow"],
        ["MCP tool", "HTTP API", "SDK", "dashboard action"],
        "score_candidate_runtime_classes_against_policy_slo_cost_freshness_and_boundary_constraints",
        "route_ties_or_permission_expansion_to_human_review",
        ["candidate_runtime_classes_recorded", "cost_context_checked", "slo_context_checked", "permission_delta_checked", "scorecard_hash_present"],
        "capability_task_id + input_profile_hash + policy_version",
        "retry_read_only_policy_metric_and_cost_fetch",
        "dead_letter_missing_runtime_policy_or_task_contract",
        ["expand_permissions_without_approval", "route_to_paid_runtime_without_budget", "ignore_slo_freshness"],
        ["capability_task_id", "candidate_count", "winner", "scorecard_hash", "cost_status", "permission_delta", "review_required"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenHarnessHub", "OpenVerificationHub"],
        50,
        TELEMETRY + COST + K8S_RUNTIME,
        "Category-defining Teleon runtime router primitive.",
    ),
    action(
        "runtime.canary_promotion_health_gate",
        "Canary Promotion Health Gate",
        "benchmark_eval_harness",
        "Gate canary promotion using SLO burn, error rate, latency, logs, traces, cost, rollback readiness, and telemetry freshness receipts.",
        "Agents should not promote new implementations or runtimes without health and rollback evidence.",
        "CanaryPromotionHealthGateRequest.v1",
        "CanaryPromotionHealthGateReceipt.v1",
        ["durable_workflow", "cloud_function", "queue_worker", "human_review"],
        ["event trigger", "MCP tool", "HTTP API", "dashboard action"],
        "compare_canary_and_baseline_health_cost_and_rollback_readiness_against_promotion_policy",
        "deny_or_hold_promotion_when_telemetry_is_stale_or_slo_burn_is_high",
        ["baseline_recorded", "canary_recorded", "slo_burn_checked", "error_rate_checked", "rollback_ready", "decision_recorded"],
        "capability_task_id + canary_id + promotion_window + policy_version",
        "retry_read_only_health_and_cost_fetch",
        "dead_letter_missing_baseline_canary_or_rollback_plan",
        ["promote_without_slo_check", "ignore_rollback_failure", "trust_stale_telemetry"],
        ["capability_task_id", "canary_id", "promotion_window", "slo_status", "cost_delta", "rollback_status", "decision"],
        ["OpenHarnessHub", "OpenHardeningHub", "OpenReceiptHub", "OpenOptimizationHub"],
        50,
        ALERTING + TELEMETRY + COST,
        "Connects Teleon promotion gates to observability and cost receipts.",
    ),
]


QUARANTINE = [
    {
        "item": "paging or alert-routing automation that sends or suppresses notifications without dedupe, silence, owner, runbook, and severity receipts",
        "url": "https://prometheus.io/docs/alerting/latest/alertmanager/",
        "reason": "Alert storms, silent failures, and wrong-owner pages can make incidents worse without grouping, inhibition, silences, and routing evidence.",
        "risk": "unsafe",
        "safe_alternative": "Use alert fingerprint dedupe and alert route silence policy gates before notification or suppression.",
    },
    {
        "item": "autoscaling or resource-rightsizing automation that applies K8s, HPA, KEDA, or request/limit changes without SLO, cost, owner, and rollback evidence",
        "url": "https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/",
        "reason": "Runtime changes can create instability, surprise spend, throttling, OOMs, or stuck backlogs when applied from narrow metrics.",
        "risk": "destructive",
        "safe_alternative": "Generate proposal-first HPA, KEDA, queue backlog, and resource request review receipts with owner approval boundaries.",
    },
    {
        "item": "cloud or Kubernetes cost optimization that deletes, detaches, downscales, or blocks resources directly from savings recommendations",
        "url": "https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html",
        "reason": "Savings recommendations require dependency, backup, owner, SLO, and rollback checks before any destructive or availability-impacting action.",
        "risk": "destructive",
        "safe_alternative": "Use unused resource recommendation review and cloud budget guardrail receipts as proposal and approval gates.",
    },
    {
        "item": "incident or postmortem automation that fabricates root cause, omits conflicting timeline events, or publishes sensitive logs without redaction and source handles",
        "url": "https://sre.google/workbook/incident-response/",
        "reason": "Incident narratives become unsafe when they are not anchored in source-handled timelines, logs, alerts, changes, and human review.",
        "risk": "privacy",
        "safe_alternative": "Compile incident timeline and postmortem evidence packs with source handles, hashes, conflicts, and review routes.",
    },
    {
        "item": "canary or implementation promotion that ignores stale telemetry, SLO burn, rollback readiness, cost deltas, or permission expansion",
        "url": "https://sre.google/workbook/alerting-on-slos/",
        "reason": "Promotion decisions need current health, cost, rollback, and boundary evidence, not only successful execution or a passing narrow test.",
        "risk": "unsafe",
        "safe_alternative": "Use canary promotion health gates and runtime class route scorecards before replacing an implementation or runtime binding.",
    },
]


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def load_actions() -> list[dict[str, object]]:
    path = ROOT / "catalog" / "capability-actions.jsonl"
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text(
        "\n".join(json.dumps(a, sort_keys=True) for a in actions) + "\n"
    )
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"],
        )
        writer.writeheader()
        for a in actions:
            writer.writerow(
                {
                    "action_id": a["action_id"],
                    "display_name": a["display_name"],
                    "category": a["category"],
                    "teleon_fit_score": a["teleon_fit_score"],
                    "primary_runtime": (a.get("runtime_classes") or [""])[0],
                    "source_count": len(a.get("source_urls") or []),
                }
            )


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {s["source_id"] for s in data["sources"]}
    added = 0
    for src in source_entries():
        if src["source_id"] not in existing:
            data["sources"].append(src)
            existing.add(src["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 16 - Observability, SRE, cost, capacity, and runtime sources"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(
            text.rstrip()
            + f"\n\n{marker}\n\n"
            + "Official and primary sources used for observability, alerting, incident response, SLO, Kubernetes autoscaling, KEDA, resource management, cloud budgets, cost allocation, and runtime optimization worker patterns.\n\n"
            + rows
            + "\n"
        )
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
    patterns = [
        "metric SLO snapshot",
        "error budget burn alert",
        "alert fingerprint dedupe",
        "alert route silence policy",
        "incident timeline evidence pack",
        "telemetry schema drift check",
        "synthetic probe receipt",
        "dashboard panel manifest snapshot",
        "log sampling policy gate",
        "trace sampling policy receipt",
        "runbook execution dry run",
        "incident postmortem evidence pack",
        "change failure rate snapshot",
        "Kubernetes HPA recommendation pack",
        "Kubernetes resource request and limit review",
        "KEDA scaling policy snapshot",
        "capacity forecast pack",
        "queue backlog scaling decision",
        "cloud budget guardrail receipt",
        "Kubernetes namespace cost allocation snapshot",
        "unused resource recommendation review",
        "cost anomaly alert triage route",
        "CI runner usage budget check",
        "runtime class route scorecard",
        "canary promotion health gate",
    ]
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(
        ROOT / "catalog" / "workflow-patterns.json",
        "common-capability-actions.workflow_patterns.v1",
        "patterns",
        [
            "SLO evidence workflow",
            "incident timeline evidence workflow",
            "runbook dry-run review workflow",
            "canary promotion health-gate workflow",
            "runtime class route scoring workflow",
            "cloud budget guardrail workflow",
            "cost anomaly triage workflow",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "cloud-function-patterns.json",
        "common-capability-actions.cloud_function_patterns.v1",
        "patterns",
        [
            "error budget burn alert endpoint",
            "cloud budget guardrail endpoint",
            "alert route webhook receiver",
            "synthetic probe endpoint",
            "CI runner usage budget check endpoint",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "k8s-worker-patterns.json",
        "common-capability-actions.k8s_worker_patterns.v1",
        "patterns",
        [
            "K8s HPA recommendation job",
            "resource request and limit review job",
            "KEDA scaling policy snapshot job",
            "namespace cost allocation snapshot job",
            "capacity forecast batch job",
        ],
    )
    write_json(
        ROOT / "catalog" / "observability-sre-cost-patterns.json",
        {
            "schema": "common-capability-actions.observability_sre_cost_patterns.v1",
            "patterns": patterns,
            "updated_at": NOW,
        },
    )


def top_actions(actions: list[dict[str, object]], n: int, predicate=lambda a: True) -> list[dict[str, object]]:
    return sorted([a for a in actions if predicate(a)], key=lambda a: (-int(a["teleon_fit_score"]), str(a["action_id"])))[:n]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text(
        "# Top 50 Capability Actions\n\n"
        + "\n".join(
            f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']}/50)"
            for i, a in enumerate(top_actions(actions, 50), 1)
        )
        + "\n"
    )
    (reports / "top-20-agent-tools.md").write_text(
        "# Top 20 Agent Tools\n\n"
        + "\n".join(
            f"{i}. `{a['action_id']}` - {a['one_liner']}"
            for i, a in enumerate(top_actions(actions, 20, lambda a: "MCP tool" in a.get("agent_interfaces", []) or "HTTP API" in a.get("agent_interfaces", [])), 1)
        )
        + "\n"
    )
    (reports / "top-20-quick-demos.md").write_text(
        "# Top 20 Quick Demos\n\n"
        + "\n".join(
            f"{i}. `{a['action_id']}` - {a['display_name']} ({', '.join(a.get('runtime_classes', [])[:3])})"
            for i, a in enumerate(top_actions(actions, 20, lambda a: "local_function" in a.get("runtime_classes", []) or "local_job" in a.get("runtime_classes", []) or "browser_worker" in a.get("runtime_classes", [])), 1)
        )
        + "\n"
    )


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{a['action_id']}` ({a['teleon_fit_score']}/50): {a['one_liner']}" for a in ACTIONS)
    top_lines = "\n".join(f"- `{a['action_id']}` - {a['display_name']}" for a in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "observability-sre-cost-runtime-worker-actions.md").write_text(
        f"""# Observability, SRE, Cost, Capacity, And Runtime Optimization Worker Actions

Batch completed: `{NOW}`

This slice catalogs telemetry snapshots, SLO and error-budget gates, alert
dedupe/routing, incident evidence, runbook dry-runs, telemetry schema drift,
synthetic probes, dashboard manifests, log/trace sampling policies, Kubernetes
autoscaling and resource reviews, KEDA scaling snapshots, queue backlog scaling,
budget guardrails, Kubernetes cost allocation, unused-resource recommendation
reviews, CI runner budget checks, runtime route scorecards, and canary
promotion health gates.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Observability turns runtime choice from agent opinion into receipt-backed
  decisions using SLO, metric, log, trace, alert, cost, and incident evidence.
- Kubernetes, KEDA, queue-worker, cloud-function, and durable-workflow runtime
  changes should be proposal-first when they affect spend, scale, permissions,
  or service health.
- Alerting and incident workflows need dedupe, silence, owner, runbook,
  source-handle, and timeline evidence before paging, suppressing, or
  summarizing.
- Cost controls are not separate from runtime routing: budget, forecast,
  allocation, CI usage, and unused-resource evidence should gate expensive
  work.
- Canary and implementation promotion should be blocked by stale telemetry,
  SLO burn, rollback gaps, cost regressions, or permission expansion.

## Honest Gaps

- No cloud provider, observability backend, alerting system, billing account,
  Kubernetes cluster, queue, CI runner, dashboard, incident system, paid API,
  browser, container, or runtime was called.
- No alert was paged or suppressed, no budget was modified, no K8s resource was
  scaled, no workload was deployed, no logs/traces/metrics were changed, and no
  production system was touched.
- Public official docs were used as source context for candidate capability
  design, not as proof that any specific account or system is healthy,
  compliant, or optimized.
"""
    )


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend(
            [
                f"## {item['item']}",
                "",
                f"- URL: {item.get('url', '')}",
                f"- Risk: {item.get('risk', '')}",
                f"- Reason: {item.get('reason', '')}",
                f"- Safe alternative: {item.get('safe_alternative', '')}",
                "",
            ]
        )
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(
        f"""# Executive Summary

Current status: sixteen bounded research batches complete.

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
11. browser automation, public-page crawling, rendered extraction, visual QA, crawl governance, screenshot/trace receipts, and continuous rendered-page monitoring
12. product analytics, experimentation, feature flags, notifications, personalization, recommendation, and growth worker actions
13. billing, payments, subscriptions, entitlements, metering, usage-based pricing, tax readiness, revenue recognition, and revenue operations worker actions
14. identity, auth, permissions, RBAC, SCIM, audit trails, tenant isolation, secrets, and access-governance worker actions
15. privacy, data governance, retention, DLP, consent enforcement, and cross-border data worker actions
16. observability, SRE automation, cost controls, capacity planning, reliability scoring, and runtime optimization worker actions

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

The strongest Teleon candidates now include runtime class route scorecards,
canary promotion health gates, K8s HPA recommendation packs, queue backlog
scaling decisions, cloud budget guardrail receipts, metric SLO snapshots, error
budget burn alerts, incident timeline evidence packs, resource request/limit
reviews, dataset access purpose checks, DLP classification batches, PII
redaction transform receipts, retention deletion job receipts, legal-hold
retention gates, permission decision receipts, JWT claim validation, billing
webhook verification, subscription lifecycle sync, feature flag evaluation
receipts, browser render snapshots, lineage event capture, MCP tool visibility
policy, structured-output validation, stable vector upserts, and source-handle
checks.

Strategic finding:

Runtime standardization needs observability and cost receipts. Teleon should
route, promote, canary, scale, and optimize CapabilityTasks only when SLO,
alert, incident, queue, Kubernetes, budget, cost-allocation, and rollback
evidence are fresh enough to trust. Otherwise the safe action is review,
dry-run, or denial.

No packages were installed. No browsers, crawlers, containers, cloud resources,
secrets, paid APIs, observability backends, billing accounts, CI runners, K8s
clusters, queues, incident systems, dashboards, or untrusted code were used by
this batch.
"""
    )


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state["current_slice"] = "observability, SRE automation, cost controls, capacity planning, reliability scoring, and runtime optimization worker actions"
    state["last_batch_completed_at"] = NOW
    state["last_updated"] = NOW
    state["current_batch"] = 16
    state["catalog_entries"] = len(actions)
    state["capability_action_count"] = len(actions)
    state["source_count"] = source_count
    state["quarantine_count"] = quarantine_count
    state["next_slice"] = "platform reliability harnesses, rollback automation, chaos/resilience checks, disaster recovery, backup validation, and release governance worker actions"
    state["batch_16"] = {
        "slice": "observability, SRE automation, cost controls, capacity planning, reliability scoring, and runtime optimization worker actions",
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": "reports/observability-sre-cost-runtime-worker-actions.md",
        "source_focus": [
            "OpenTelemetry signals and semantic conventions",
            "Prometheus alerting rules, Alertmanager, Grafana Alerting, and Google SRE SLO alerting",
            "Google SRE incident response and GitHub Actions workflow logs",
            "Kubernetes HPA, Kubernetes resource management, and KEDA ScaledObjects",
            "CloudWatch, Google Cloud Monitoring, Azure Monitor, OpenCost, AWS Compute Optimizer, AWS Budgets, Google Cloud Billing budgets, Azure Cost budgets, and GitHub Actions billing",
        ],
    }
    state["last_batch"] = {
        "batch": 16,
        "completed_at": NOW,
        "slice": state["batch_16"]["slice"],
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": state["batch_16"]["primary_report"],
        "source_focus": state["batch_16"]["source_focus"],
    }
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 16 - Observability, SRE, cost, capacity, and runtime optimization worker actions"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(
            text.rstrip()
            + f"""

{marker}

Completed: `{NOW}`

Research slice: observability, SRE automation, cost controls, capacity
planning, reliability scoring, and runtime optimization worker actions.

New actions added: {len(ACTIONS)}.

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

Quarantine items added: {len(QUARANTINE)}.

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

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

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
"""
        )

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 16" not in status_text:
        status_path.write_text(
            status_text.rstrip()
            + f"""

## Batch 16

Completed observability, SRE automation, cost controls, capacity planning,
reliability scoring, and runtime optimization worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/observability-sre-cost-runtime-worker-actions.md
```

New high-fit observability/SRE/cost/runtime candidates:

- `observability.metric_slo_snapshot`
- `observability.error_budget_burn_alert`
- `observability.incident_timeline_evidence_pack`
- `runtime.k8s_hpa_recommendation_pack`
- `runtime.k8s_resource_request_limit_review`
- `runtime.queue_backlog_scaling_decision`
- `runtime.runtime_class_route_scorecard`
- `runtime.canary_promotion_health_gate`
- `cost.cloud_budget_guardrail_receipt`
- `cost.k8s_namespace_cost_allocation_snapshot`

Next recommended slice:

```text
platform reliability harnesses, rollback automation, chaos/resilience checks,
disaster recovery, backup validation, and release governance worker actions
```
"""
        )


def main() -> None:
    actions = load_actions()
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

    print(
        json.dumps(
            {
                "batch": 16,
                "entries": len(actions),
                "sources": source_count,
                "quarantine": quarantine_count,
                "new_actions": len(new_actions),
                "new_sources": source_added,
                "new_quarantine": quarantine_added,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
