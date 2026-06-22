#!/usr/bin/env python3
"""Append Batch 8 DevOps/security/compliance worker research artifacts."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T16:28:30Z"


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
    ("github.actions.workflow_runs", "Workflow runs", "https://docs.github.com/en/rest/actions/workflow-runs", "GitHub", "Official REST API docs for GitHub Actions workflow-run status and logs."),
    ("github.checks.suites", "Check suites", "https://docs.github.com/en/rest/checks/suites", "GitHub", "Official REST API docs for check suites."),
    ("github.checks.runs", "Check runs", "https://docs.github.com/en/rest/checks/runs", "GitHub", "Official REST API docs for check runs."),
    ("github.deployments", "Deployments", "https://docs.github.com/en/rest/deployments/deployments", "GitHub", "Official REST API docs for deployments."),
    ("github.dependency_graph.sbom", "Export a software bill of materials", "https://docs.github.com/en/rest/dependency-graph/sboms", "GitHub", "Official REST API docs for repository SBOM export."),
    ("github.artifact.attestations", "Artifact attestations", "https://docs.github.com/en/actions/security-guides/using-artifact-attestations", "GitHub", "Official GitHub Actions guide for artifact attestations."),
    ("github.code_scanning.alerts", "Code scanning alerts", "https://docs.github.com/en/rest/code-scanning/code-scanning", "GitHub", "Official REST API docs for code scanning alerts and analysis."),
    ("github.secret_scanning.alerts", "Secret scanning alerts", "https://docs.github.com/en/rest/secret-scanning/secret-scanning", "GitHub", "Official REST API docs for secret scanning alerts."),
    ("github.dependabot.alerts", "Dependabot alerts", "https://docs.github.com/en/rest/dependabot/alerts", "GitHub", "Official REST API docs for Dependabot alerts."),
    ("github.org.audit_log", "Organization audit log", "https://docs.github.com/en/rest/orgs/orgs#get-the-audit-log-for-an-organization", "GitHub", "Official REST API docs for organization audit log export."),
    ("osv.api", "OSV API", "https://google.github.io/osv.dev/api/", "Open Source Vulnerabilities", "Official OSV API documentation for querying vulnerabilities."),
    ("slsa.provenance", "SLSA Provenance", "https://slsa.dev/spec/v1.0/provenance", "SLSA", "Official SLSA provenance predicate specification."),
    ("intoto.attestation", "in-toto Attestation Framework", "https://github.com/in-toto/attestation/blob/main/spec/README.md", "in-toto", "Official in-toto attestation specification repository."),
    ("cyclonedx.specification", "CycloneDX specification overview", "https://cyclonedx.org/specification/overview/", "CycloneDX", "Official CycloneDX SBOM specification overview."),
    ("spdx.specifications", "SPDX specifications", "https://spdx.dev/specifications/", "SPDX", "Official SPDX specifications index."),
    ("sarif.spec", "SARIF v2.1.0", "https://docs.oasis-open.org/sarif/sarif/v2.1.0/sarif-v2.1.0.html", "OASIS", "Official SARIF 2.1.0 specification."),
    ("trivy.docs", "Trivy documentation", "https://trivy.dev/latest/docs/", "Aqua Security", "Official Trivy documentation for vulnerability, config, secret, and SBOM scanning."),
    ("aws.cloudtrail", "AWS CloudTrail User Guide", "https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html", "Amazon Web Services", "Official CloudTrail user guide."),
    ("aws.config", "AWS Config Developer Guide", "https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html", "Amazon Web Services", "Official AWS Config overview and developer guide."),
    ("aws.iam.access_analyzer", "IAM Access Analyzer", "https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html", "Amazon Web Services", "Official IAM Access Analyzer guide."),
    ("aws.securityhub.findings", "AWS Security Hub findings", "https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-findings.html", "Amazon Web Services", "Official Security Hub findings documentation."),
    ("gcp.cloud_asset_inventory", "Cloud Asset Inventory overview", "https://cloud.google.com/asset-inventory/docs/overview", "Google Cloud", "Official Cloud Asset Inventory overview."),
    ("gcp.audit_logs", "Cloud Audit Logs overview", "https://cloud.google.com/logging/docs/audit", "Google Cloud", "Official Cloud Audit Logs overview."),
    ("azure.resource_graph", "Azure Resource Graph overview", "https://learn.microsoft.com/en-us/azure/governance/resource-graph/overview", "Microsoft Learn", "Official Azure Resource Graph overview."),
    ("azure.activity_log", "Azure Monitor activity log", "https://learn.microsoft.com/en-us/azure/azure-monitor/essentials/activity-log", "Microsoft Learn", "Official Azure activity log documentation."),
    ("kubernetes.admission_controllers", "Admission Controllers", "https://kubernetes.io/docs/reference/access-authn-authz/admission-controllers/", "Kubernetes", "Official Kubernetes admission controller reference."),
    ("kubernetes.audit_logging", "Auditing", "https://kubernetes.io/docs/tasks/debug/debug-cluster/audit/", "Kubernetes", "Official Kubernetes audit logging documentation."),
    ("gatekeeper.howto", "Gatekeeper How To", "https://open-policy-agent.github.io/gatekeeper/website/docs/howto/", "Open Policy Agent Gatekeeper", "Official Gatekeeper how-to docs."),
    ("kyverno.policy_reports", "Policy reports", "https://kyverno.io/docs/policy-reports/", "Kyverno", "Official Kyverno policy report documentation."),
    ("prometheus.alerting_rules", "Alerting rules", "https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/", "Prometheus", "Official Prometheus alerting rules documentation."),
    ("prometheus.alertmanager", "Alertmanager", "https://prometheus.io/docs/alerting/latest/alertmanager/", "Prometheus", "Official Alertmanager documentation."),
    ("pagerduty.event_management", "Event management", "https://support.pagerduty.com/main/docs/event-management", "PagerDuty", "Official PagerDuty event management documentation."),
    ("pagerduty.incidents", "Incidents", "https://support.pagerduty.com/main/docs/incidents", "PagerDuty", "Official PagerDuty incident documentation."),
    ("opentelemetry.traces", "OpenTelemetry traces", "https://opentelemetry.io/docs/concepts/signals/traces/", "OpenTelemetry", "Official OpenTelemetry traces concepts."),
    ("opentelemetry.logs", "OpenTelemetry logs", "https://opentelemetry.io/docs/concepts/signals/logs/", "OpenTelemetry", "Official OpenTelemetry logs concepts."),
]


def source_entries() -> list[dict[str, object]]:
    return [
        {
            "source_id": source_id,
            "title": title,
            "url": url,
            "publisher": publisher,
            "source_type": "official_docs" if not url.startswith("https://github.com/") else "github_readme",
            "notes": notes,
        }
        for source_id, title, url, publisher, notes in SOURCES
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
        "devops.workflow_run_status_snapshot",
        "Workflow Run Status Snapshot",
        "devops_sre",
        "Snapshot CI workflow-run status, conclusion, commit SHA, attempt, timing, and log handles into a stable receipt.",
        ["cron_worker", "webhook_handler", "cloud_function", "queue_worker"],
        "Agents should consume CI state as typed evidence instead of browsing build pages and inferring status.",
        "WorkflowRunStatusSnapshotRequest.v1",
        "WorkflowRunStatusSnapshotReceipt.v1",
        ["local_function", "cloud_function", "queue_worker", "cron_worker"],
        ["HTTP API", "MCP tool", "CLI", "webhook"],
        "read_workflow_run_metadata_and_normalize_status_fields",
        "queue_for_human_review_when_run_attempt_or_commit_mapping_is_ambiguous",
        ["repo_present", "workflow_run_id_present", "status_and_conclusion_recorded", "commit_sha_recorded", "source_url_present"],
        "provider + repo + workflow_run_id + run_attempt",
        "retry_read_only_status_fetch_with_backoff",
        "dead_letter_missing_repo_scope_or_deleted_run",
        {"secrets_required": "depends_on_repo_visibility", "forbidden": ["rerun_or_cancel_without_approval", "drop_commit_sha", "treat_in_progress_as_success"]},
        ["provider", "repo", "workflow_run_id", "run_attempt", "commit_sha", "status", "conclusion", "source_url"],
        ["OpenReceiptHub", "OpenStateHub", "OpenToolsHub", "OpenVerificationHub"],
        49,
        ["https://docs.github.com/en/rest/actions/workflow-runs"],
        "Canonical CI state worker for coding-agent and release-agent loops.",
    ),
    action(
        "devops.check_suite_gate_receipt",
        "Check Suite Gate Receipt",
        "devops_sre",
        "Evaluate check suites and check runs against merge/deploy policy and write a gate-decision receipt.",
        ["local_function", "ci_job", "cloud_function", "queue_worker"],
        "Agents need a deterministic gate before merge or deployment rather than a textual guess about green checks.",
        "CheckSuiteGateReceiptRequest.v1",
        "CheckSuiteGateReceipt.v1",
        ["local_function", "cloud_function", "queue_worker", "human_review"],
        ["HTTP API", "MCP tool", "CLI", "dashboard action"],
        "fetch_check_suites_and_runs_then_apply_required_context_policy",
        "human_review_for_missing_required_contexts_or_flaky_retry_requests",
        ["required_contexts_recorded", "all_check_conclusions_recorded", "gate_decision_present", "blocked_reasons_present_when_failed"],
        "provider + repo + commit_sha + policy_version",
        "retry_read_only_checks_fetch_with_backoff",
        "dead_letter_missing_commit_or_unknown_check_conclusion",
        {"secrets_required": "depends_on_repo_visibility", "forbidden": ["merge_or_deploy_without_gate_pass", "ignore_skipped_required_check", "modify_branch_protection"]},
        ["provider", "repo", "commit_sha", "policy_version", "gate_decision", "blocked_reason_count"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenToolsHub"],
        49,
        ["https://docs.github.com/en/rest/checks/suites", "https://docs.github.com/en/rest/checks/runs"],
        "Reusable merge/deploy guard for coding agents.",
    ),
    action(
        "devops.deployment_status_evidence_pack",
        "Deployment Status Evidence Pack",
        "devops_sre",
        "Package deployment environment, commit, status, actor, and timing evidence for release review and rollback decisions.",
        ["webhook_handler", "durable_workflow", "cloud_function", "queue_worker"],
        "Agents should not promote or roll back based on partial deployment context.",
        "DeploymentStatusEvidencePackRequest.v1",
        "DeploymentStatusEvidencePackReceipt.v1",
        ["queue_worker", "cloud_function", "durable_workflow", "human_review"],
        ["HTTP API", "MCP tool", "webhook", "dashboard action"],
        "read_deployment_and_status_events_then_compile_environment_receipt",
        "human_review_for_production_promotion_or_rollback",
        ["deployment_id_present", "environment_present", "commit_sha_present", "status_history_recorded", "review_required_for_prod"],
        "provider + repo + deployment_id + environment",
        "retry_status_history_fetch_with_backoff",
        "dead_letter_missing_environment_or_conflicting_status_history",
        {"secrets_required": "depends_on_deployment_provider", "forbidden": ["deploy_or_rollback_without_approval", "hide_actor_or_sha", "promote_unreviewed_environment"]},
        ["provider", "repo", "deployment_id", "environment", "commit_sha", "status", "actor_hash", "review_required"],
        ["OpenReceiptHub", "OpenStateHub", "OpenReviewHub", "OpenHardeningHub"],
        48,
        ["https://docs.github.com/en/rest/deployments/deployments"],
        "Release automation should separate evidence packing from side effects.",
    ),
    action(
        "supplychain.sbom_snapshot_normalize",
        "SBOM Snapshot Normalize",
        "security_compliance",
        "Export or ingest SBOM data and normalize packages, versions, ecosystems, hashes, and source handles.",
        ["local_job", "ci_job", "cloud_function", "queue_worker"],
        "Agents should query a stable SBOM artifact instead of rediscovering dependency graphs every task.",
        "SBOMSnapshotNormalizeRequest.v1",
        "SBOMSnapshotNormalizeReceipt.v1",
        ["local_function", "local_job", "cloud_function", "k8s_job"],
        ["CLI", "HTTP API", "MCP tool", "SDK"],
        "export_or_parse_sbom_then_normalize_components_with_source_hash",
        "mark_unknown_or_unsupported_component_fields_without_guessing",
        ["sbom_format_recorded", "component_count_recorded", "source_hash_present", "package_identifiers_preserved"],
        "repo_or_artifact_id + sbom_source_hash + parser_version",
        "retry_read_or_parse_with_format_detection",
        "dead_letter_unsupported_sbom_format_or_invalid_package_identifiers",
        {"secrets_required": "depends_on_repo_or_artifact_visibility", "forbidden": ["drop_license_or_hash_fields", "overwrite_unknown_package_identity", "treat_sbom_as_vulnerability_scan"]},
        ["source_kind", "source_id", "sbom_format", "component_count", "source_hash", "parser_version"],
        ["OpenReceiptHub", "OpenContextHub", "OpenVerificationHub", "OpenToolsHub"],
        49,
        ["https://docs.github.com/en/rest/dependency-graph/sboms", "https://cyclonedx.org/specification/overview/", "https://spdx.dev/specifications/"],
        "SBOMs are a substrate for vuln, license, supply-chain, and audit workers.",
    ),
    action(
        "supplychain.artifact_attestation_verify_pack",
        "Artifact Attestation Verify Pack",
        "security_compliance",
        "Verify build provenance or artifact attestations and emit signer, subject, builder, digest, and policy evidence.",
        ["ci_job", "local_job", "cloud_function", "queue_worker"],
        "Agents need source-backed provenance receipts before trusting artifacts or promoting releases.",
        "ArtifactAttestationVerifyPackRequest.v1",
        "ArtifactAttestationVerifyPackReceipt.v1",
        ["local_function", "ci_job", "cloud_function", "k8s_job"],
        ["CLI", "HTTP API", "MCP tool", "SDK"],
        "verify_attestation_subject_digest_and_provenance_predicate_against_policy",
        "human_review_for_missing_or_mismatched_attestation_on_production_release",
        ["artifact_digest_present", "attestation_subject_matches", "builder_or_workflow_identity_recorded", "policy_decision_present"],
        "artifact_digest + attestation_hash + policy_version",
        "retry_verification_after_attestation_index_refresh",
        "dead_letter_missing_subject_digest_or_untrusted_builder",
        {"secrets_required": False, "forbidden": ["promote_unsigned_artifact_without_exception", "ignore_digest_mismatch", "invent_provenance"]},
        ["artifact_digest", "attestation_hash", "builder_id", "subject_match", "policy_version", "decision"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenHardeningHub", "OpenBenchmarkHub"],
        50,
        ["https://docs.github.com/en/actions/security-guides/using-artifact-attestations", "https://slsa.dev/spec/v1.0/provenance", "https://github.com/in-toto/attestation/blob/main/spec/README.md"],
        "A high-fit production promotion gate with clear evidence fields.",
    ),
    action(
        "security.code_scanning_alert_triage",
        "Code Scanning Alert Triage",
        "security_compliance",
        "Normalize code-scanning alerts into severity, rule, location, state, owner, and review receipts.",
        ["queue_worker", "cron_worker", "cloud_function", "dashboard_worker"],
        "Agents need code-scanning facts and triage state before proposing fixes or suppressions.",
        "CodeScanningAlertTriageRequest.v1",
        "CodeScanningAlertTriageReceipt.v1",
        ["local_function", "queue_worker", "cloud_function", "human_review"],
        ["HTTP API", "MCP tool", "CLI", "dashboard action"],
        "read_alerts_and_map_rule_severity_location_state_to_policy",
        "human_review_for_dismissal_or_risk_acceptance",
        ["alert_id_present", "rule_id_present", "severity_recorded", "source_location_recorded", "dismissal_not_auto_applied"],
        "provider + repo + alert_number + analysis_key",
        "retry_read_only_alert_fetch_with_backoff",
        "dead_letter_missing_rule_or_location_data",
        {"secrets_required": "depends_on_repo_visibility", "forbidden": ["dismiss_alert_without_review", "hide_security_severity", "rewrite_source_without_test_plan"]},
        ["provider", "repo", "alert_number", "rule_id", "severity", "state", "location_hash", "review_required"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenToolsHub"],
        49,
        ["https://docs.github.com/en/rest/code-scanning/code-scanning", "https://docs.oasis-open.org/sarif/sarif/v2.1.0/sarif-v2.1.0.html"],
        "The right boundary is alert triage and evidence, not silent dismissal.",
    ),
    action(
        "security.secret_scanning_alert_route",
        "Secret Scanning Alert Route",
        "security_compliance",
        "Route secret-scanning alerts to revocation, owner, ticket, and incident workflows without exposing raw secret values.",
        ["webhook_handler", "queue_worker", "cloud_function", "incident_workflow"],
        "Agents need a redacted secret-alert workflow that preserves urgency without leaking the secret.",
        "SecretScanningAlertRouteRequest.v1",
        "SecretScanningAlertRouteReceipt.v1",
        ["cloud_function", "queue_worker", "durable_workflow", "human_review"],
        ["webhook", "HTTP API", "MCP tool", "dashboard action"],
        "read_alert_metadata_redact_secret_material_and_route_by_provider_type",
        "human_review_for_revocation_status_or_false_positive_closure",
        ["alert_id_present", "secret_type_recorded", "raw_secret_absent", "route_destination_recorded", "revocation_required_flag_present"],
        "provider + repo_or_scope + alert_number + route_policy_version",
        "retry_routing_without_logging_secret_material",
        "dead_letter_missing_owner_or_revocation_policy",
        {"secrets_required": "depends_on_security_provider", "forbidden": ["log_raw_secret", "close_secret_alert_without_review", "send_secret_value_to_agent_context"]},
        ["provider", "scope_hash", "alert_number", "secret_type", "route", "revocation_required", "redaction_version"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenStateHub"],
        50,
        ["https://docs.github.com/en/rest/secret-scanning/secret-scanning"],
        "High-value agent guardrail: fast routing, zero secret exposure.",
    ),
    action(
        "security.dependabot_alert_triage",
        "Dependabot Alert Triage",
        "security_compliance",
        "Normalize dependency alerts into package, ecosystem, advisory, severity, patched version, and fix-routing receipts.",
        ["cron_worker", "queue_worker", "cloud_function", "ci_job"],
        "Agents need dependency-risk context before opening upgrade PRs or suppressing alerts.",
        "DependabotAlertTriageRequest.v1",
        "DependabotAlertTriageReceipt.v1",
        ["local_function", "queue_worker", "cloud_function", "human_review"],
        ["HTTP API", "MCP tool", "CLI", "dashboard action"],
        "read_dependency_alerts_and_map_to_package_upgrade_policy",
        "human_review_for_ignore_or_risk_acceptance",
        ["alert_id_present", "package_name_present", "advisory_id_present", "fixed_version_or_unfixed_status_recorded"],
        "provider + repo + alert_number + package_lock_hash",
        "retry_alert_fetch_and_lockfile_context_lookup",
        "dead_letter_missing_package_or_unsupported_ecosystem",
        {"secrets_required": "depends_on_repo_visibility", "forbidden": ["dismiss_vulnerability_without_review", "upgrade_without_tests", "drop_transitive_dependency_context"]},
        ["provider", "repo", "alert_number", "package", "ecosystem", "severity", "fixed_version", "review_required"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenToolsHub", "OpenReviewHub"],
        48,
        ["https://docs.github.com/en/rest/dependabot/alerts", "https://google.github.io/osv.dev/api/"],
        "Pairs with OSV batch checking and PR generation harnesses.",
    ),
    action(
        "security.osv_vulnerability_batch_check",
        "OSV Vulnerability Batch Check",
        "security_compliance",
        "Check packages or commits against OSV in batches and record vulnerability, affected range, and source receipts.",
        ["local_job", "queue_worker", "cloud_function", "ci_job"],
        "Agents can ask a deterministic vulnerability checker instead of reasoning from stale advisory memory.",
        "OSVVulnerabilityBatchCheckRequest.v1",
        "OSVVulnerabilityBatchCheckReceipt.v1",
        ["local_function", "local_job", "cloud_function", "k8s_job"],
        ["HTTP API", "CLI", "MCP tool", "SDK"],
        "query_osv_batch_for_package_or_commit_identifiers_and_normalize_results",
        "mark_unknown_ecosystems_or_missing_versions_for_review",
        ["input_identifier_count_recorded", "vulnerability_count_recorded", "source_advisory_ids_present", "no_mutation_performed"],
        "ecosystem + package_or_commit_hash + osv_query_version + request_hash",
        "retry_public_query_with_backoff_and_batch_splitting",
        "dead_letter_unsupported_ecosystem_or_malformed_identifier",
        {"secrets_required": False, "forbidden": ["treat_no_result_as_no_risk_without_scope", "ignore_affected_ranges", "mutate_dependencies"]},
        ["input_count", "vulnerability_count", "ecosystem_count", "advisory_ids_hash", "query_version", "source_url"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenToolsHub", "OpenBenchmarkHub"],
        50,
        ["https://google.github.io/osv.dev/api/"],
        "Excellent no-secret quick demo and reusable security tool.",
    ),
    action(
        "security.container_image_sbom_vuln_gate",
        "Container Image SBOM Vuln Gate",
        "security_compliance",
        "Generate or ingest container SBOM/vulnerability findings and gate image promotion by severity, fixability, and policy exceptions.",
        ["ci_job", "k8s_job", "queue_worker", "cloud_function"],
        "Agents should not promote container images without a repeatable vulnerability/SBOM gate.",
        "ContainerImageSBOMVulnGateRequest.v1",
        "ContainerImageSBOMVulnGateReceipt.v1",
        ["local_job", "k8s_job", "queue_worker", "human_review"],
        ["CLI", "HTTP API", "MCP tool", "dashboard action"],
        "scan_or_ingest_image_sbom_and_apply_vulnerability_gate_policy",
        "human_review_for_policy_exception_or_unfixed_critical_vulnerability",
        ["image_digest_present", "sbom_or_scan_hash_present", "severity_counts_recorded", "gate_decision_present"],
        "image_digest + scanner_version + policy_version",
        "retry_scan_on_transient_registry_or_db_update_failure",
        "dead_letter_missing_digest_or_untrusted_scanner_output",
        {"secrets_required": "depends_on_registry_visibility", "forbidden": ["promote_by_tag_without_digest", "ignore_critical_without_exception", "hide_unfixed_vulnerability"]},
        ["image_digest", "scanner", "scanner_version", "critical_count", "high_count", "policy_version", "decision"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub"],
        48,
        ["https://trivy.dev/latest/docs/", "https://cyclonedx.org/specification/overview/"],
        "Useful CI/K8s bridge worker for supply-chain and runtime posture.",
    ),
    action(
        "security.sarif_result_normalize",
        "SARIF Result Normalize",
        "data_validation",
        "Normalize SARIF runs, rules, results, fingerprints, levels, and locations into a compact findings ledger.",
        ["local_function", "ci_job", "queue_worker", "cloud_function"],
        "Agents need portable static-analysis records across scanners instead of scanner-specific JSON handling each run.",
        "SARIFResultNormalizeRequest.v1",
        "SARIFResultNormalizeReceipt.v1",
        ["local_function", "local_job", "cloud_function", "queue_worker"],
        ["CLI", "HTTP API", "MCP tool", "SDK"],
        "parse_sarif_and_map_rules_results_locations_fingerprints",
        "quarantine_invalid_or_truncated_sarif_for_review",
        ["sarif_version_recorded", "run_count_recorded", "rule_count_recorded", "result_count_recorded", "location_spans_preserved"],
        "sarif_file_hash + parser_version",
        "retry_parse_with_schema_validation_and_size_limits",
        "dead_letter_invalid_sarif_or_missing_result_locations",
        {"secrets_required": False, "forbidden": ["drop_locations_or_fingerprints", "rewrite_severity_without_mapping", "execute_scanner_output"]},
        ["sarif_hash", "sarif_version", "run_count", "rule_count", "result_count", "parser_version"],
        ["OpenReceiptHub", "OpenToolsHub", "OpenVerificationHub", "OpenBenchmarkHub"],
        48,
        ["https://docs.oasis-open.org/sarif/sarif/v2.1.0/sarif-v2.1.0.html", "https://docs.github.com/en/rest/code-scanning/code-scanning"],
        "A portable normalization layer for CodeQL, Semgrep-like, and scanner outputs.",
    ),
    action(
        "security.iam_policy_diff_review",
        "IAM Policy Diff Review",
        "security_compliance",
        "Compare proposed IAM policy changes against access-analysis findings, privilege expansion rules, and approval policy.",
        ["local_function", "ci_job", "cloud_function", "human_review"],
        "Agents must not broaden cloud permissions without a policy-diff receipt and explicit approval boundary.",
        "IAMPolicyDiffReviewRequest.v1",
        "IAMPolicyDiffReviewReceipt.v1",
        ["local_function", "cloud_function", "ci_job", "human_review"],
        ["CLI", "HTTP API", "MCP tool", "dashboard action"],
        "diff_policy_documents_and_classify_added_actions_resources_principals",
        "human_review_for_any_privilege_expansion_or_external_access",
        ["old_policy_hash_present", "new_policy_hash_present", "added_permissions_recorded", "review_required_for_expansion"],
        "cloud_provider + principal_id_hash + old_policy_hash + new_policy_hash",
        "retry_static_analysis_without_applying_policy",
        "dead_letter_unparseable_policy_or_unknown_action_namespace",
        {"secrets_required": False, "forbidden": ["apply_policy_change", "auto_approve_privilege_expansion", "hide_external_principal"]},
        ["cloud_provider", "principal_hash", "old_policy_hash", "new_policy_hash", "added_action_count", "review_required"],
        ["OpenHardeningHub", "OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub"],
        49,
        ["https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html"],
        "Strong compliance gate for infra-as-code and agent-generated cloud changes.",
    ),
    action(
        "cloud.audit_event_evidence_pack",
        "Cloud Audit Event Evidence Pack",
        "security_compliance",
        "Collect audit-log events for a principal, resource, time window, or incident into a normalized evidence packet.",
        ["local_job", "queue_worker", "cloud_function", "durable_workflow"],
        "Agents need auditable event packs before explaining incidents, access changes, or compliance exceptions.",
        "CloudAuditEventEvidencePackRequest.v1",
        "CloudAuditEventEvidencePackReceipt.v1",
        ["local_job", "queue_worker", "cloud_function", "durable_workflow"],
        ["CLI", "HTTP API", "MCP tool", "schedule"],
        "query_authorized_audit_log_source_and_normalize_actor_action_resource_time",
        "human_review_for_sensitive_actor_or_cross_account_access_findings",
        ["time_window_recorded", "actor_or_resource_scope_recorded", "event_count_recorded", "source_handle_present"],
        "provider + scope_hash + time_window + query_policy_version",
        "retry_read_only_log_query_with_backoff_and_pagination",
        "dead_letter_missing_scope_or_retention_window_expired",
        {"secrets_required": True, "forbidden": ["expand_audit_scope_without_approval", "log_credentials_or_tokens", "alter_audit_source"]},
        ["provider", "scope_hash", "time_window", "event_count", "source_hash", "retention_warning"],
        ["OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub", "OpenContextHub"],
        49,
        ["https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html", "https://cloud.google.com/logging/docs/audit", "https://learn.microsoft.com/en-us/azure/azure-monitor/essentials/activity-log", "https://docs.github.com/en/rest/orgs/orgs#get-the-audit-log-for-an-organization"],
        "Reusable audit-evidence worker across cloud and developer platforms.",
    ),
    action(
        "cloud.config_drift_snapshot",
        "Cloud Config Drift Snapshot",
        "devops_sre",
        "Snapshot cloud resource inventory and configuration drift against expected state or policy baselines.",
        ["cron_worker", "local_job", "cloud_function", "k8s_job"],
        "Agents need current cloud posture facts before planning remediation or cost/security changes.",
        "CloudConfigDriftSnapshotRequest.v1",
        "CloudConfigDriftSnapshotReceipt.v1",
        ["cron_worker", "local_job", "cloud_function", "queue_worker"],
        ["schedule", "HTTP API", "MCP tool", "CLI"],
        "fetch_resource_inventory_and_compare_to_baseline_policy",
        "human_review_for_remediation_or_destructive_resource_changes",
        ["resource_scope_recorded", "baseline_version_recorded", "drift_count_recorded", "no_remediation_performed"],
        "provider + account_or_project_scope_hash + baseline_version + snapshot_time_bucket",
        "retry_inventory_pagination_with_backoff",
        "dead_letter_scope_denied_or_inventory_schema_unknown",
        {"secrets_required": True, "forbidden": ["auto_delete_or_modify_resources", "hide_unmanaged_resource", "expand_scope_without_approval"]},
        ["provider", "scope_hash", "baseline_version", "resource_count", "drift_count", "snapshot_hash"],
        ["OpenStateHub", "OpenReceiptHub", "OpenVerificationHub", "OpenOptimizationHub"],
        49,
        ["https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html", "https://cloud.google.com/asset-inventory/docs/overview", "https://learn.microsoft.com/en-us/azure/governance/resource-graph/overview"],
        "High-frequency platform/SRE worker with strong reporting and optimization value.",
    ),
    action(
        "cloud.security_finding_normalize",
        "Cloud Security Finding Normalize",
        "security_compliance",
        "Normalize cloud security findings into severity, resource, control, workflow state, owner, and remediation queue receipts.",
        ["queue_worker", "cloud_function", "cron_worker", "dashboard_worker"],
        "Agents need portable cloud security finding records before prioritizing or proposing remediation.",
        "CloudSecurityFindingNormalizeRequest.v1",
        "CloudSecurityFindingNormalizeReceipt.v1",
        ["queue_worker", "cloud_function", "cron_worker", "human_review"],
        ["HTTP API", "MCP tool", "schedule", "dashboard action"],
        "read_security_findings_and_map_to_internal_control_and_owner_model",
        "human_review_for_suppression_or_auto_remediation",
        ["finding_id_present", "severity_present", "resource_id_present", "control_or_standard_recorded", "state_recorded"],
        "provider + finding_id + updated_at + mapping_version",
        "retry_source_fetch_with_backoff_and_duplicate_suppression",
        "dead_letter_unknown_control_or_missing_resource_owner",
        {"secrets_required": True, "forbidden": ["suppress_finding_without_review", "auto_remediate_destructive_control", "drop_resource_identifier"]},
        ["provider", "finding_id", "severity", "resource_hash", "control_id", "workflow_state", "owner_hash"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenStateHub"],
        47,
        ["https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-findings.html"],
        "Start with Security Hub, then expand to equivalent GCP/Azure sources in later batches.",
    ),
    action(
        "k8s.admission_policy_dry_run",
        "K8s Admission Policy Dry Run",
        "security_compliance",
        "Evaluate Kubernetes admission policies against manifests or sample admission reviews before enforcement.",
        ["local_job", "ci_job", "k8s_job", "cloud_function"],
        "Agents need policy decisions before changing cluster admission behavior.",
        "K8sAdmissionPolicyDryRunRequest.v1",
        "K8sAdmissionPolicyDryRunReceipt.v1",
        ["local_job", "ci_job", "k8s_job", "human_review"],
        ["CLI", "HTTP API", "MCP tool", "dashboard action"],
        "evaluate_manifests_against_admission_policy_without_enforcing",
        "human_review_before_enforcement_or_fail_closed_change",
        ["manifest_hash_present", "policy_version_present", "violation_count_recorded", "enforcement_mode_not_changed"],
        "cluster_or_policy_scope + manifest_hash + policy_version",
        "retry_eval_with_schema_version_selection",
        "dead_letter_unparseable_manifest_or_unknown_admission_api",
        {"secrets_required": False, "forbidden": ["enable_enforcement_without_review", "fail_open_silently", "ignore_namespace_exemptions"]},
        ["policy_engine", "manifest_hash", "policy_version", "violation_count", "warning_count", "decision"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHarnessHub"],
        49,
        ["https://kubernetes.io/docs/reference/access-authn-authz/admission-controllers/", "https://open-policy-agent.github.io/gatekeeper/website/docs/howto/"],
        "A safe path from policy discovery to admission enforcement.",
    ),
    action(
        "k8s.policy_report_normalize",
        "K8s Policy Report Normalize",
        "security_compliance",
        "Normalize Kubernetes policy report results across namespaces, resources, rules, severities, and compliance states.",
        ["queue_worker", "k8s_job", "cron_worker", "cloud_function"],
        "Agents need compact policy-report facts before recommending cluster changes.",
        "K8sPolicyReportNormalizeRequest.v1",
        "K8sPolicyReportNormalizeReceipt.v1",
        ["k8s_job", "local_function", "cloud_function", "cron_worker"],
        ["CLI", "HTTP API", "MCP tool", "schedule"],
        "read_policy_report_resources_and_map_results_to_internal_findings",
        "human_review_for_exceptions_or_policy_suppression",
        ["namespace_recorded", "resource_scope_recorded", "rule_results_recorded", "exception_not_auto_created"],
        "cluster_scope_hash + policy_report_uid + report_resource_version",
        "retry_watch_or_list_with_resource_version_backoff",
        "dead_letter_missing_report_schema_or_unknown_result_status",
        {"secrets_required": "depends_on_cluster_access", "forbidden": ["create_policy_exception_without_review", "hide_failed_result", "mutate_cluster_resources"]},
        ["cluster_hash", "namespace", "report_uid", "pass_count", "fail_count", "warn_count", "source_version"],
        ["OpenStateHub", "OpenReceiptHub", "OpenHardeningHub", "OpenReviewHub"],
        48,
        ["https://kyverno.io/docs/policy-reports/", "https://kubernetes.io/docs/reference/access-authn-authz/admission-controllers/"],
        "Useful bridge from cluster policy engines to Teleon evidence ledgers.",
    ),
    action(
        "k8s.audit_event_evidence_pack",
        "K8s Audit Event Evidence Pack",
        "security_compliance",
        "Package Kubernetes audit events for subject, verb, resource, namespace, and time-window investigations.",
        ["local_job", "k8s_job", "queue_worker", "durable_workflow"],
        "Agents need bounded Kubernetes audit evidence before diagnosing access or cluster mutations.",
        "K8sAuditEventEvidencePackRequest.v1",
        "K8sAuditEventEvidencePackReceipt.v1",
        ["local_job", "k8s_job", "queue_worker", "human_review"],
        ["CLI", "HTTP API", "MCP tool", "dashboard action"],
        "filter_audit_events_by_scope_and_normalize_user_verb_resource_response",
        "human_review_for_privileged_actor_or_break_glass_event",
        ["audit_policy_or_source_recorded", "time_window_recorded", "event_count_recorded", "sensitive_values_redacted"],
        "cluster_hash + audit_source_hash + scope_hash + time_window",
        "retry_log_read_with_pagination_without_expanding_scope",
        "dead_letter_retention_window_expired_or_scope_not_authorized",
        {"secrets_required": True, "forbidden": ["expand_audit_scope_without_approval", "log_service_account_tokens", "alter_audit_policy"]},
        ["cluster_hash", "time_window", "scope_hash", "event_count", "sensitive_event_count", "source_hash"],
        ["OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub", "OpenReviewHub"],
        47,
        ["https://kubernetes.io/docs/tasks/debug/debug-cluster/audit/"],
        "Sensitive but important cluster investigation primitive.",
    ),
    action(
        "incident.alert_dedupe_route",
        "Alert Dedupe Route",
        "notification_alerting",
        "Deduplicate alerts by fingerprint or dedup key and route grouped incidents to the right escalation path.",
        ["webhook_handler", "queue_worker", "cloud_function", "durable_workflow"],
        "Agents should not page teams from raw duplicate alerts or invent incident grouping logic.",
        "AlertDedupeRouteRequest.v1",
        "AlertDedupeRouteReceipt.v1",
        ["cloud_function", "queue_worker", "durable_workflow", "human_review"],
        ["webhook", "HTTP API", "MCP tool", "dashboard action"],
        "normalize_alert_labels_or_dedup_key_and_apply_routing_policy",
        "human_review_for_suppression_or_manual_escalation_override",
        ["fingerprint_or_dedup_key_present", "route_policy_version_present", "grouping_decision_recorded", "alert_count_recorded"],
        "source + fingerprint_or_dedup_key + route_policy_version + time_bucket",
        "retry_route_update_with_duplicate_suppression",
        "dead_letter_missing_route_or_policy_conflict",
        {"secrets_required": "depends_on_incident_system", "forbidden": ["auto_suppress_without_policy", "page_external_customer_without_review", "drop_alert_source"]},
        ["source", "dedup_key_hash", "alert_count", "route", "incident_id", "policy_version"],
        ["OpenStateHub", "OpenReceiptHub", "OpenReviewHub", "OpenToolsHub"],
        49,
        ["https://prometheus.io/docs/alerting/latest/alertmanager/", "https://support.pagerduty.com/main/docs/event-management", "https://support.pagerduty.com/main/docs/incidents"],
        "High-frequency SRE worker with clear idempotency semantics.",
    ),
    action(
        "observability.trace_log_correlation_pack",
        "Trace Log Correlation Pack",
        "devops_sre",
        "Collect trace IDs, span attributes, log excerpts, alert labels, and time windows into an incident evidence bundle.",
        ["local_job", "queue_worker", "cloud_function", "durable_workflow"],
        "Agents need bounded observability context instead of unrestricted log browsing.",
        "TraceLogCorrelationPackRequest.v1",
        "TraceLogCorrelationPackReceipt.v1",
        ["local_job", "queue_worker", "cloud_function", "durable_workflow"],
        ["HTTP API", "MCP tool", "CLI", "dashboard action"],
        "query_authorized_telemetry_sources_by_trace_or_alert_scope_and_redact_sensitive_fields",
        "human_review_for_customer_data_or_cross_tenant_log_access",
        ["trace_or_alert_scope_recorded", "time_window_recorded", "source_count_recorded", "redaction_policy_applied"],
        "telemetry_scope_hash + time_window + query_policy_version",
        "retry_read_only_queries_with_backoff_and_time_window_bounds",
        "dead_letter_missing_trace_id_or_authorization_scope",
        {"secrets_required": True, "forbidden": ["unbounded_log_dump", "cross_tenant_query_without_approval", "include_credentials_or_pii"]},
        ["scope_hash", "time_window", "trace_id_hash", "log_excerpt_count", "span_count", "redaction_version"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"],
        47,
        ["https://opentelemetry.io/docs/concepts/signals/traces/", "https://opentelemetry.io/docs/concepts/signals/logs/", "https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/"],
        "Useful for incident agents once query scope and redaction are enforced.",
    ),
    action(
        "compliance.audit_log_retention_export",
        "Audit Log Retention Export",
        "security_compliance",
        "Export audit logs on a schedule with retention-window, source-hash, pagination, and completeness receipts.",
        ["cron_worker", "cloud_function", "queue_worker", "durable_workflow"],
        "Agents and auditors need preserved audit evidence before source retention windows expire.",
        "AuditLogRetentionExportRequest.v1",
        "AuditLogRetentionExportReceipt.v1",
        ["cron_worker", "cloud_function", "queue_worker", "durable_workflow"],
        ["schedule", "HTTP API", "MCP tool", "dashboard action"],
        "page_authorized_audit_log_source_and_write_hash_chained_export_manifest",
        "alert_human_when_retention_window_or_scope_gap_is_detected",
        ["retention_window_recorded", "page_count_recorded", "event_count_recorded", "export_hash_present", "gap_count_recorded"],
        "provider + org_or_account_scope_hash + retention_window + export_date",
        "retry_page_fetch_with_checkpoint_and_gap_detection",
        "dead_letter_retention_gap_or_export_integrity_failure",
        {"secrets_required": True, "forbidden": ["alter_audit_source", "drop_failed_pages", "export_without_scope_authorization"]},
        ["provider", "scope_hash", "window_start", "window_end", "event_count", "page_count", "export_hash", "gap_count"],
        ["OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub", "OpenStateHub"],
        48,
        ["https://docs.github.com/en/rest/orgs/orgs#get-the-audit-log-for-an-organization", "https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html", "https://cloud.google.com/logging/docs/audit", "https://learn.microsoft.com/en-us/azure/azure-monitor/essentials/activity-log"],
        "Turns volatile logs into durable evidence for compliance and incident review.",
    ),
]


QUARANTINE = [
    {
        "item": "auto-merge, deploy, rollback, or rerun based on partial CI status",
        "url": "https://docs.github.com/en/rest/actions/workflow-runs",
        "reason": "CI/CD status can be incomplete, flaky, in progress, or scoped to the wrong commit; side effects require a gate receipt and approval policy.",
        "risk": "destructive",
        "safe_alternative": "Use workflow/check/deployment evidence packs and human-approved promotion gates.",
    },
    {
        "item": "raw secret export or agent-visible secret scanning payload",
        "url": "https://docs.github.com/en/rest/secret-scanning/secret-scanning",
        "reason": "Secret scanning should route redacted metadata and revocation tasks, never raw secret material into agent context or logs.",
        "risk": "secret_leak",
        "safe_alternative": "Redact secret values, preserve alert IDs and secret type, and route revocation under review policy.",
    },
    {
        "item": "IAM privilege expansion or cloud remediation without review",
        "url": "https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html",
        "reason": "Policy changes and cloud remediation can grant access, delete resources, or break production.",
        "risk": "destructive",
        "safe_alternative": "Use read-only diff, access-analysis receipts, and explicit human approval for mutations.",
    },
    {
        "item": "Kubernetes admission enforcement or fail-open policy changes without dry-run evidence",
        "url": "https://kubernetes.io/docs/reference/access-authn-authz/admission-controllers/",
        "reason": "Admission policy changes can block workloads or silently permit unsafe ones.",
        "risk": "unsafe",
        "safe_alternative": "Run dry-run policy evaluation, record violations, and require review before enforcement-mode changes.",
    },
    {
        "item": "incident auto-resolve, suppress, or page-external action without routing policy",
        "url": "https://prometheus.io/docs/alerting/latest/alertmanager/",
        "reason": "Incident actions affect availability, customer trust, and on-call load; dedupe/routing must be policy-bound.",
        "risk": "unsafe",
        "safe_alternative": "Normalize alerts, dedupe by fingerprint or key, route by policy, and require review for suppression or external communication.",
    },
]


NEW_PATTERNS = [
    "workflow run status snapshot",
    "check suite gate receipt",
    "deployment status evidence pack",
    "SBOM snapshot normalize",
    "artifact attestation verify pack",
    "code scanning alert triage",
    "secret scanning alert route",
    "Dependabot alert triage",
    "OSV vulnerability batch check",
    "container image SBOM vulnerability gate",
    "SARIF result normalize",
    "IAM policy diff review",
    "cloud audit event evidence pack",
    "cloud config drift snapshot",
    "cloud security finding normalize",
    "K8s admission policy dry run",
    "K8s policy report normalize",
    "K8s audit event evidence pack",
    "alert dedupe route",
    "trace log correlation pack",
    "audit log retention export",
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
        lines.append(
            f"| `{entry['action_id']}` | {entry['teleon_fit_score']} | {entry['category']} | {entry['runtime_classes'][0]} | {entry['one_liner']} |"
        )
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
    text = f"""# DevOps Security Compliance Worker Actions

Batch completed: `{NOW}`

This batch expands the catalog into CI/CD, supply-chain security, vulnerability
management, cloud audit/config posture, Kubernetes policy, observability, and
incident-response workers.

## Sources Searched

- GitHub Actions workflow-run, checks, deployments, SBOM, artifact attestation,
  code scanning, secret scanning, Dependabot, and audit-log docs.
- OSV vulnerability API docs.
- SLSA provenance, in-toto attestation, CycloneDX, SPDX, and SARIF specs.
- Trivy documentation for container/SBOM/vulnerability scanning.
- AWS CloudTrail, AWS Config, IAM Access Analyzer, and Security Hub docs.
- Google Cloud Audit Logs and Cloud Asset Inventory docs.
- Azure Activity Log and Resource Graph docs.
- Kubernetes admission controller and audit logging docs.
- OPA Gatekeeper and Kyverno policy-report docs.
- Prometheus Alertmanager and alerting-rule docs.
- PagerDuty event management and incident docs.
- OpenTelemetry trace and log concepts.

## New Actions Added

{markdown_table(batch)}

## Top Teleon Candidates

- `supplychain.artifact_attestation_verify_pack`
- `security.secret_scanning_alert_route`
- `security.osv_vulnerability_batch_check`
- `devops.workflow_run_status_snapshot`
- `devops.check_suite_gate_receipt`
- `security.iam_policy_diff_review`
- `cloud.audit_event_evidence_pack`
- `cloud.config_drift_snapshot`
- `k8s.admission_policy_dry_run`
- `incident.alert_dedupe_route`

## Runtime Decomposition

- `local_function` / `local_job`: SBOM parsing, SARIF normalization, OSV checks, IAM policy diffing.
- `cloud_function`: webhook intake for CI, security findings, deployments, alerts.
- `queue_worker`: alert/finding normalization, retryable evidence packing, duplicate suppression.
- `cron_worker`: audit exports, drift snapshots, periodic vuln/finding refresh.
- `k8s_job`: image scan gates, policy-report normalization, cluster audit evidence.
- `human_review`: deployment, rollback, IAM expansion, alert suppression, policy enforcement.

## Quarantine Items Added

- auto-merge, deploy, rollback, or rerun based on partial CI status
- raw secret export or agent-visible secret scanning payload
- IAM privilege expansion or cloud remediation without review
- Kubernetes admission enforcement or fail-open policy changes without dry-run evidence
- incident auto-resolve, suppress, or page-external action without routing policy

## Honest Gaps

- No provider API was called.
- No API key, secret, paid API, cloud resource, container, or untrusted code was used.
- No scanner, admission controller, or incident tool was installed or run.
- Entries are source-backed candidate actions; live adapters and policy harnesses need separate implementation and approval.

Next research slice: data engineering, warehouse, ELT, reverse-ETL, data quality, lineage, and analytics worker actions.
"""
    (ROOT / "reports" / "devops-security-compliance-worker-actions.md").write_text(text)


def write_executive_summary(entries: list[dict[str, object]], quarantine: list[dict[str, object]], sources: list[dict[str, object]]) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(
        f"""# Executive Summary

Current status: eight bounded research batches complete.

Completed slices:

1. cloud functions and Kubernetes workers
2. MCP Registry and read-only agent-facing worker wrappers
3. n8n/Zapier workflow templates and common business automation patterns
4. schema-bound agent and tool ecosystems
5. document processing and RAG ingestion repos
6. official free/limited LLM endpoint due diligence with quarantine
7. domain-specific business worker actions for finance, legal, healthcare admin, logistics, support, and GTM operations
8. DevOps, security, and compliance worker actions across CI/CD, incident response, vulnerability management, audit evidence, and cloud posture

The catalog now contains {len(entries)} source-backed `CapabilityAction`
candidates, {len(quarantine)} quarantine exclusions, and {len(sources)} source
registry entries.

The strongest Teleon candidates now include artifact attestation verification,
secret-scanning alert routing, OSV vulnerability batch checks, workflow-run
status snapshots, check-suite gate receipts, IAM policy diff review, cloud audit
event evidence packs, cloud config drift snapshots, Kubernetes admission policy
dry runs, alert dedupe routing, sanctions source refresh, invoice event
reconciliation, SMART/FHIR scope gates, CRM association reconciliation, MCP tool
visibility policy, structured-output validation, stable vector upserts, citation
source-handle checks, official free-tier verification, and free-endpoint
quarantine triage.

Strategic finding:

Repeatable worker actions are a better unit of standardization than individual
provider examples. Cloud functions, K8s jobs, queues, durable workflows, MCP
tools, schema-bound skills, document/RAG systems, LLM endpoint routers, domain
SaaS APIs, CI/CD systems, cloud audit sources, vulnerability databases, policy
engines, and incident systems all expose recurring action shapes: webhook
intake, scheduled refresh, source snapshot, evidence packing, policy gating,
dry-run validation, idempotent queue work, and approval-gated execution.

Security and DevOps workflows reinforce the core Teleon boundary: agents can
collect evidence, normalize findings, draft remediations, and prepare gates, but
must not autonomously expand IAM, deploy/rollback, suppress alerts, expose raw
secrets, or enforce cluster admission policy without explicit policy and human
approval.

No packages were installed. No containers, cloud resources, secrets, paid APIs,
or untrusted code were used. No provider API, scanner, cluster, incident tool,
cloud account, healthcare API, financial API, CRM API, support API, shipping
API, or LLM provider API was called.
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
        "## Batch 8 - DevOps security compliance worker actions",
        """## Batch 8 - DevOps security compliance worker actions

Primary-source sweep for DevOps/security/compliance worker actions:

- GitHub CI/CD, security alert, SBOM, attestation, and audit APIs.
- OSV, SLSA, in-toto, CycloneDX, SPDX, SARIF, and Trivy.
- AWS CloudTrail/Config/IAM Access Analyzer/Security Hub.
- Google Cloud Audit Logs and Cloud Asset Inventory.
- Azure Activity Log and Azure Resource Graph.
- Kubernetes admission/audit docs, Gatekeeper, and Kyverno policy reports.
- Prometheus Alertmanager, PagerDuty incidents, and OpenTelemetry traces/logs.

No live provider, scanner, cloud, cluster, incident, or repository API was
called. Sources were used as public documentation and candidate-contract
evidence only.""",
    )
    append_once(
        ROOT / ".agent" / "research-log.md",
        "## Batch 8 - DevOps security compliance worker actions",
        f"""## Batch 8 - DevOps security compliance worker actions

Completed: `{NOW}`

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

- CapabilityAction entries: `{len(entries)}`
- Quarantine items: `{len(quarantine)}`
- Source registry entries: `{len(sources)}`

Honest gaps:

- No provider API was called.
- No API key, secret, paid API, cloud resource, container, or untrusted code was used.
- No scanner, admission controller, incident system, cluster, or cloud account
  was installed, executed, or queried.

Next research slice: data engineering, warehouse, ELT, reverse-ETL, data quality,
lineage, and analytics worker actions.""",
    )

    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path)
    state["current_slice"] = "DevOps, security, and compliance worker actions across CI/CD, incident response, vulnerability management, audit evidence, and cloud posture"
    state["last_batch_completed_at"] = NOW
    state["catalog_entries"] = len(entries)
    state["quarantine_items"] = len(quarantine)
    state["batch_8"] = {
        "slice": "DevOps, security, and compliance worker actions across CI/CD, incident response, vulnerability management, audit evidence, and cloud posture",
        "new_actions": 21,
        "new_quarantine_items": 5,
        "primary_report": "reports/devops-security-compliance-worker-actions.md",
        "source_focus": [
            "GitHub Actions, checks, deployments, security alerts, SBOMs, attestations, and audit logs",
            "OSV, SLSA, in-toto, CycloneDX, SPDX, SARIF, and Trivy",
            "AWS CloudTrail, AWS Config, IAM Access Analyzer, and Security Hub",
            "Google Cloud Audit Logs and Cloud Asset Inventory",
            "Azure Activity Log and Resource Graph",
            "Kubernetes admission controllers, Kubernetes audit logs, Gatekeeper, and Kyverno",
            "Prometheus Alertmanager, PagerDuty incidents, and OpenTelemetry traces/logs",
        ],
    }
    state["next_slice"] = "data engineering, warehouse, ELT, reverse-ETL, data quality, lineage, and analytics worker actions"
    if "Data engineering, warehouse, ELT, reverse-ETL, data quality, lineage, and analytics worker actions" not in state.get("recommended_batch_order", []):
        state["recommended_batch_order"].append("Data engineering, warehouse, ELT, reverse-ETL, data quality, lineage, and analytics worker actions")
    write_json(state_path, state)

    append_once(
        WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md",
        "## Batch 8",
        f"""## Batch 8

Completed DevOps, security, and compliance worker action research across CI/CD,
incident response, vulnerability management, audit evidence, cloud posture, and
Kubernetes policy.

Current side repo counts:

- CapabilityAction entries: `{len(entries)}`
- Quarantine items: `{len(quarantine)}`
- Source registry entries: `{len(sources)}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/devops-security-compliance-worker-actions.md
```

New high-fit DevOps/security candidates:

- `supplychain.artifact_attestation_verify_pack`
- `security.secret_scanning_alert_route`
- `security.osv_vulnerability_batch_check`
- `devops.workflow_run_status_snapshot`
- `devops.check_suite_gate_receipt`
- `security.iam_policy_diff_review`
- `cloud.audit_event_evidence_pack`
- `cloud.config_drift_snapshot`
- `k8s.admission_policy_dry_run`
- `incident.alert_dedupe_route`

New quarantine exclusions:

- auto-merge, deploy, rollback, or rerun based on partial CI status
- raw secret export or agent-visible secret scanning payload
- IAM privilege expansion or cloud remediation without review
- Kubernetes admission enforcement or fail-open policy changes without dry-run evidence
- incident auto-resolve, suppress, or page-external action without routing policy

Next recommended slice:

```text
data engineering, warehouse, ELT, reverse-ETL, data quality, lineage, and analytics worker actions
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
                "batch": 8,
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
