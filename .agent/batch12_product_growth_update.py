#!/usr/bin/env python3
"""Append Batch 12 product analytics, experimentation, and growth worker actions."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T17:25:00Z"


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
    {
        "source_id": "posthog.feature_flags",
        "title": "Feature flags",
        "url": "https://posthog.com/docs/feature-flags",
        "publisher": "PostHog",
        "source_type": "official_docs",
        "notes": "Official PostHog feature flag documentation for release, rollout, and targeting patterns.",
    },
    {
        "source_id": "posthog.capture_events",
        "title": "Capture events",
        "url": "https://posthog.com/docs/product-analytics/capture-events",
        "publisher": "PostHog",
        "source_type": "official_docs",
        "notes": "Official PostHog product analytics event capture documentation.",
    },
    {
        "source_id": "launchdarkly.flag_variations",
        "title": "Flag variations",
        "url": "https://launchdarkly.com/docs/home/flags/variations",
        "publisher": "LaunchDarkly",
        "source_type": "official_docs",
        "notes": "Official LaunchDarkly documentation for feature flag variations.",
    },
    {
        "source_id": "launchdarkly.progressive_rollouts",
        "title": "Progressive rollouts",
        "url": "https://launchdarkly.com/docs/home/releases/progressive-rollouts",
        "publisher": "LaunchDarkly",
        "source_type": "official_docs",
        "notes": "Official LaunchDarkly documentation for progressive rollout release patterns.",
    },
    {
        "source_id": "openfeature.evaluation_api",
        "title": "Evaluation API",
        "url": "https://openfeature.dev/docs/reference/concepts/evaluation-api/",
        "publisher": "OpenFeature",
        "source_type": "official_docs",
        "notes": "Official OpenFeature concept page for flag evaluation APIs.",
    },
    {
        "source_id": "growthbook.docs",
        "title": "GrowthBook Documentation",
        "url": "https://docs.growthbook.io/",
        "publisher": "GrowthBook",
        "source_type": "official_docs",
        "notes": "Official GrowthBook documentation for experimentation and feature flag workflows.",
    },
    {
        "source_id": "statsig.docs",
        "title": "Statsig Docs",
        "url": "https://docs.statsig.com/",
        "publisher": "Statsig",
        "source_type": "official_docs",
        "notes": "Official Statsig documentation for experimentation, feature gates, metrics, and product analytics.",
    },
    {
        "source_id": "onesignal.docs",
        "title": "OneSignal Docs",
        "url": "https://documentation.onesignal.com/docs",
        "publisher": "OneSignal",
        "source_type": "official_docs",
        "notes": "Official OneSignal documentation for customer messaging and notification workflows.",
    },
    {
        "source_id": "onesignal.create_message",
        "title": "Create message API",
        "url": "https://documentation.onesignal.com/reference/create-message",
        "publisher": "OneSignal",
        "source_type": "official_docs",
        "notes": "Official OneSignal API reference for creating notification messages.",
    },
    {
        "source_id": "rudderstack.javascript_sdk",
        "title": "RudderStack JavaScript SDK",
        "url": "https://www.rudderstack.com/docs/sources/event-streams/sdks/rudderstack-javascript-sdk/",
        "publisher": "RudderStack",
        "source_type": "official_docs",
        "notes": "Official RudderStack SDK documentation for event stream collection and identity/event methods.",
    },
    {
        "source_id": "aws.personalize.how_it_works",
        "title": "How Amazon Personalize works",
        "url": "https://docs.aws.amazon.com/personalize/latest/dg/how-it-works.html",
        "publisher": "Amazon Web Services",
        "source_type": "official_docs",
        "notes": "Official AWS Personalize overview for recommendation datasets, training, and inference workflows.",
    },
    {
        "source_id": "firebase.remote_config",
        "title": "Firebase Remote Config",
        "url": "https://firebase.google.com/docs/remote-config",
        "publisher": "Firebase",
        "source_type": "official_docs",
        "notes": "Official Firebase Remote Config documentation for remotely controlled app behavior and personalization gates.",
    },
    {
        "source_id": "unleash.feature_toggles",
        "title": "Feature toggles",
        "url": "https://docs.getunleash.io/reference/feature-toggles",
        "publisher": "Unleash",
        "source_type": "official_docs",
        "notes": "Official Unleash feature toggle reference for flag lifecycle and activation strategy concepts.",
    },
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


NO_SECRET = {"secrets_required": False, "forbidden": ["secret_logging", "private_data_export_without_policy"]}
ANALYTICS_SOURCES = [
    "https://posthog.com/docs/product-analytics/capture-events",
    "https://www.rudderstack.com/docs/sources/event-streams/sdks/rudderstack-javascript-sdk/",
]
FLAG_SOURCES = [
    "https://posthog.com/docs/feature-flags",
    "https://launchdarkly.com/docs/home/flags/variations",
    "https://openfeature.dev/docs/reference/concepts/evaluation-api/",
    "https://docs.getunleash.io/reference/feature-toggles",
    "https://firebase.google.com/docs/remote-config",
]
EXPERIMENT_SOURCES = [
    "https://docs.growthbook.io/",
    "https://docs.statsig.com/",
    "https://posthog.com/docs/feature-flags",
]
NOTIFICATION_SOURCES = [
    "https://documentation.onesignal.com/docs",
    "https://documentation.onesignal.com/reference/create-message",
]
RECOMMENDATION_SOURCES = [
    "https://docs.aws.amazon.com/personalize/latest/dg/how-it-works.html",
    "https://docs.statsig.com/",
]


ACTIONS = [
    action(
        "product.event_ingest_normalize",
        "Product Event Ingest Normalize",
        "data_ingestion",
        "Receive product analytics events, validate required fields, normalize identity/context, and emit a durable event receipt.",
        ["cloud_function", "queue_worker", "k8s_job", "event_trigger"],
        "Agents can delegate event collection and validation instead of reinterpreting every analytics SDK payload.",
        "ProductEventIngestRequest.v1",
        "ProductEventReceipt.v1",
        ["cloud_function", "queue_worker", "k8s_job", "local_function"],
        ["HTTP API", "MCP tool", "SDK", "event trigger"],
        "schema_validate_event_identity_context_and_write_receipt",
        "route_unknown_event_or_schema_to_tracking_plan_review",
        ["event_name_present", "anonymous_or_user_id_present", "timestamp_present", "schema_version_recorded", "receipt_written"],
        "source + event_id_or_hash + received_at_day",
        "retry_before_durable_write_only",
        "dead_letter_invalid_schema_or_duplicate_without_idempotency_key",
        NO_SECRET | {"forbidden": ["secret_logging", "raw_pii_without_policy", "unbounded_event_payload"]},
        ["source", "event_name", "event_id", "identity_key_hash", "schema_version", "received_at"],
        ["OpenReceiptHub", "OpenStateHub", "OpenVerificationHub", "OpenToolsHub"],
        49,
        ANALYTICS_SOURCES,
        "Canonical ingestion boundary for product analytics and growth telemetry.",
    ),
    action(
        "product.identity_alias_merge_receipt",
        "Identity Alias Merge Receipt",
        "context_verification",
        "Link anonymous, device, account, and user identifiers under an approved alias policy with before/after identity graph receipts.",
        ["queue_worker", "cloud_function", "k8s_job"],
        "Agents need a governed way to reconcile user identities without silently corrupting analytics or personalization state.",
        "IdentityAliasMergeRequest.v1",
        "IdentityAliasMergeReceipt.v1",
        ["queue_worker", "cloud_function", "k8s_job", "human_review"],
        ["HTTP API", "MCP tool", "queue command"],
        "validate_alias_policy_then_merge_identity_edges_idempotently",
        "route_ambiguous_or_sensitive_alias_to_human_review",
        ["alias_policy_version_present", "source_identity_present", "target_identity_present", "merge_receipt_written"],
        "tenant + source_identity_hash + target_identity_hash + alias_policy_version",
        "retry_graph_write_conflicts_with_compare_and_swap",
        "dead_letter_policy_missing_or_conflicting_identity_claims",
        NO_SECRET | {"forbidden": ["merge_sensitive_identities_without_policy", "drop_previous_identity_edges"]},
        ["tenant", "source_identity_hash", "target_identity_hash", "policy_version", "merge_status", "previous_edge_count"],
        ["OpenReconciliationHub", "OpenReceiptHub", "OpenStateHub", "OpenVerificationHub"],
        48,
        ANALYTICS_SOURCES,
        "Good bridge between product analytics and Baltor-style source/context reconciliation.",
    ),
    action(
        "product.group_account_link_receipt",
        "Group Account Link Receipt",
        "context_verification",
        "Attach a user or event stream to an organization, workspace, team, or account group with source and policy receipts.",
        ["queue_worker", "cloud_function", "k8s_job"],
        "Agents need to reason about B2B accounts, workspaces, and groups without guessing membership from event text.",
        "GroupAccountLinkRequest.v1",
        "GroupAccountLinkReceipt.v1",
        ["queue_worker", "cloud_function", "k8s_job", "local_function"],
        ["HTTP API", "MCP tool", "SDK", "queue command"],
        "validate_group_key_membership_source_and_write_link_receipt",
        "route_conflicting_group_membership_to_review",
        ["group_key_present", "membership_source_present", "link_policy_version_present", "receipt_written"],
        "tenant + group_key_hash + user_key_hash + source_event_id",
        "retry_transient_graph_or_warehouse_write_failures",
        "dead_letter_missing_group_key_or_conflicting_membership",
        NO_SECRET | {"forbidden": ["infer_sensitive_group_without_source", "overwrite_membership_without_receipt"]},
        ["tenant", "group_key_hash", "user_key_hash", "source", "policy_version", "link_status"],
        ["OpenReconciliationHub", "OpenReceiptHub", "OpenStateHub", "OpenContextHub"],
        47,
        ANALYTICS_SOURCES,
        "Useful for account-based growth, B2B product analytics, and CRM sync gates.",
    ),
    action(
        "product.consent_privacy_filter",
        "Consent Privacy Filter",
        "security_compliance",
        "Filter analytics, notification, audience, and personalization events against consent, suppression, and destination allowlist policy.",
        ["cloud_function", "queue_worker", "k8s_job", "edge_function"],
        "Agents need a hard boundary before sending user traits, events, or audiences to downstream tools.",
        "ConsentPrivacyFilterRequest.v1",
        "ConsentPrivacyFilterReceipt.v1",
        ["local_function", "cloud_function", "queue_worker", "k8s_job", "edge_function"],
        ["HTTP API", "MCP tool", "SDK", "event trigger"],
        "evaluate_consent_destination_allowlist_and_redaction_policy_before_forwarding",
        "block_or_route_to_privacy_review_when_policy_is_missing_or_denied",
        ["consent_state_present", "destination_allowlisted", "redaction_policy_applied", "decision_recorded"],
        "tenant + subject_hash + destination + consent_policy_version + event_hash",
        "retry_policy_lookup_failures_without_forwarding",
        "dead_letter_missing_consent_or_destination_policy",
        {"secrets_required": False, "forbidden": ["forward_without_consent_check", "send_sensitive_traits_to_unapproved_destination", "secret_logging"]},
        ["tenant", "subject_hash", "destination", "consent_state", "policy_version", "decision", "redaction_status"],
        ["OpenHardeningHub", "OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub"],
        50,
        ANALYTICS_SOURCES + NOTIFICATION_SOURCES,
        "A required gate before growth automation becomes trustworthy.",
    ),
    action(
        "product.feature_flag_snapshot",
        "Feature Flag Snapshot",
        "context_freshness",
        "Snapshot feature flag definitions, targeting rules, variations, owners, environments, and lifecycle metadata into an auditable manifest.",
        ["cron_worker", "cloud_function", "queue_worker", "k8s_job"],
        "Agents need a current flag inventory before proposing rollouts, cleanup, or experiment changes.",
        "FeatureFlagSnapshotRequest.v1",
        "FeatureFlagSnapshotReceipt.v1",
        ["cron_worker", "cloud_function", "queue_worker", "k8s_job", "local_job"],
        ["schedule", "HTTP API", "MCP tool", "CLI"],
        "fetch_flag_catalog_hash_rules_and_write_snapshot_manifest",
        "route_missing_owner_or_unreviewed_flag_to_stale_flag_review",
        ["flag_count_recorded", "environment_recorded", "rules_hash_present", "owner_coverage_recorded"],
        "provider + project + environment + snapshot_date",
        "retry_provider_read_with_backoff",
        "dead_letter_provider_unreachable_or_schema_unknown",
        NO_SECRET | {"forbidden": ["capture_sdk_keys", "publish_internal_target_rules_without_policy"]},
        ["provider", "project", "environment", "flag_count", "rules_hash", "owner_coverage", "snapshot_at"],
        ["OpenStateHub", "OpenReceiptHub", "OpenContextHub", "OpenVerificationHub"],
        49,
        FLAG_SOURCES,
        "High-fit context freshness worker for product release control planes.",
    ),
    action(
        "product.flag_evaluation_receipt",
        "Flag Evaluation Receipt",
        "context_verification",
        "Evaluate a feature flag for a subject/context and emit variation, reason, rule, policy version, and fallback receipts.",
        ["local_function", "edge_function", "cloud_function", "queue_worker"],
        "Agents and applications need proof of why a subject received a feature variation.",
        "FlagEvaluationRequest.v1",
        "FlagEvaluationReceipt.v1",
        ["local_function", "edge_function", "cloud_function", "queue_worker", "k8s_job"],
        ["SDK", "HTTP API", "MCP tool"],
        "evaluate_flag_with_versioned_context_and_record_reason",
        "serve_safe_default_when_provider_or_policy_is_unavailable",
        ["flag_key_present", "context_hash_present", "variation_recorded", "reason_recorded", "fallback_status_recorded"],
        "flag_key + environment + context_hash + flag_version",
        "retry_provider_read_only_when_safe_default_not_required",
        "dead_letter_flag_missing_or_context_schema_invalid",
        NO_SECRET | {"forbidden": ["log_raw_user_traits", "evaluate_unknown_flag_without_default", "bypass_targeting_policy"]},
        ["flag_key", "environment", "context_hash", "variation", "reason", "flag_version", "fallback_used"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenToolsHub", "OpenStateHub"],
        50,
        FLAG_SOURCES,
        "One of the clearest Teleon candidates in the growth stack.",
    ),
    action(
        "product.flag_rollout_policy_check",
        "Flag Rollout Policy Check",
        "human_approval_review",
        "Evaluate proposed percentage, segment, environment, and blast-radius changes before rollout or progressive release.",
        ["durable_workflow", "queue_worker", "cloud_function", "human_review"],
        "Agents should propose rollouts with guardrail evidence rather than directly changing production exposure.",
        "FlagRolloutPolicyCheckRequest.v1",
        "FlagRolloutPolicyCheckReceipt.v1",
        ["durable_workflow", "queue_worker", "cloud_function", "human_review", "k8s_job"],
        ["dashboard action", "HTTP API", "MCP tool", "queue command"],
        "compare_current_and_proposed_rollout_against_policy_and_metrics",
        "route_to_human_approval_when_risk_or_blast_radius_exceeds_policy",
        ["current_rollout_recorded", "proposed_rollout_recorded", "guardrails_checked", "approval_decision_recorded"],
        "flag_key + environment + proposed_rollout_hash + policy_version",
        "retry_metric_and_policy_reads_before_decision",
        "dead_letter_missing_guardrail_or_unapproved_production_change",
        {"secrets_required": False, "forbidden": ["direct_production_rollout_without_approval", "ignore_guardrail_metrics", "secret_logging"]},
        ["flag_key", "environment", "current_rollout", "proposed_rollout_hash", "policy_version", "approval_required", "decision"],
        ["OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub"],
        49,
        FLAG_SOURCES,
        "Models release automation as proposal-first instead of direct mutation.",
    ),
    action(
        "product.stale_flag_review_route",
        "Stale Flag Review Route",
        "workflow_orchestration",
        "Detect stale, orphaned, fully rolled out, or ownerless flags and create cleanup review packets with usage evidence.",
        ["cron_worker", "queue_worker", "cloud_function", "durable_workflow"],
        "Agents can clean up feature debt only after proving flag usage, ownership, and rollout status.",
        "StaleFlagReviewRouteRequest.v1",
        "StaleFlagReviewRouteReceipt.v1",
        ["cron_worker", "queue_worker", "cloud_function", "durable_workflow"],
        ["schedule", "HTTP API", "MCP tool", "dashboard action"],
        "scan_flag_snapshot_usage_and_owner_metadata_then_route_review",
        "route_code_reference_uncertainty_to_repo_search_or_human_review",
        ["candidate_flag_recorded", "usage_evidence_present", "owner_or_review_queue_present", "cleanup_status_recorded"],
        "flag_key + environment + stale_policy_version + snapshot_date",
        "retry_read_only_snapshot_and_usage_queries",
        "dead_letter_missing_owner_and_no_review_queue",
        NO_SECRET | {"forbidden": ["delete_flag_without_review", "remove_flag_without_code_reference_check"]},
        ["flag_key", "environment", "age_days", "usage_count", "owner", "review_ticket", "decision"],
        ["OpenOptimizationHub", "OpenReviewHub", "OpenReceiptHub", "OpenStateHub"],
        47,
        ["https://docs.getunleash.io/reference/feature-toggles", "https://posthog.com/docs/feature-flags", "https://launchdarkly.com/docs/home/flags/variations"],
        "Useful for reducing feature-flag and release-control drift.",
    ),
    action(
        "product.experiment_assignment_receipt",
        "Experiment Assignment Receipt",
        "benchmark_eval_harness",
        "Assign a subject to an experiment variant with seed, bucketing unit, eligibility, exposure, and exclusion receipts.",
        ["local_function", "edge_function", "cloud_function", "queue_worker"],
        "Agents and apps need deterministic proof of why a user or account entered a variant.",
        "ExperimentAssignmentRequest.v1",
        "ExperimentAssignmentReceipt.v1",
        ["local_function", "edge_function", "cloud_function", "queue_worker", "k8s_job"],
        ["SDK", "HTTP API", "MCP tool", "event trigger"],
        "evaluate_experiment_eligibility_bucket_subject_and_record_assignment",
        "serve_control_or_excluded_status_when_policy_or_context_is_missing",
        ["experiment_key_present", "bucketing_unit_recorded", "variant_recorded", "seed_or_hash_version_recorded", "exposure_eligibility_recorded"],
        "experiment_key + bucketing_unit_hash + experiment_version",
        "retry_read_only_experiment_config_before_safe_default",
        "dead_letter_missing_experiment_or_invalid_bucketing_unit",
        NO_SECRET | {"forbidden": ["rebucket_subject_without_version_change", "log_raw_sensitive_traits", "force_variant_without_policy"]},
        ["experiment_key", "subject_hash", "bucketing_unit", "variant", "experiment_version", "eligibility", "reason"],
        ["OpenBenchmarkHub", "OpenVerificationHub", "OpenReceiptHub", "OpenStateHub"],
        50,
        EXPERIMENT_SOURCES,
        "Core action for standardizing experimentation runtimes.",
    ),
    action(
        "product.experiment_exposure_event_validate",
        "Experiment Exposure Event Validate",
        "data_validation",
        "Validate exposure events against assignment records, experiment version, bucketing unit, and dedupe rules.",
        ["cloud_function", "queue_worker", "k8s_job"],
        "Agents need clean exposure telemetry before analyzing experiment outcomes or shipping variants.",
        "ExperimentExposureValidateRequest.v1",
        "ExperimentExposureValidateReceipt.v1",
        ["cloud_function", "queue_worker", "k8s_job", "local_function"],
        ["HTTP API", "MCP tool", "event trigger", "SDK"],
        "validate_exposure_event_against_assignment_and_dedupe_key",
        "route_missing_assignment_or_version_mismatch_to_experiment_data_quality_queue",
        ["assignment_found", "experiment_version_matches", "dedupe_key_present", "exposure_status_recorded"],
        "experiment_key + subject_hash + exposure_event_id_or_hash",
        "retry_assignment_lookup_then_dead_letter",
        "dead_letter_missing_assignment_or_duplicate_conflict",
        NO_SECRET | {"forbidden": ["count_unassigned_exposure_as_valid", "drop_version_mismatch_without_receipt"]},
        ["experiment_key", "subject_hash", "assignment_id", "exposure_event_id", "version_match", "status"],
        ["OpenBenchmarkHub", "OpenVerificationHub", "OpenReceiptHub", "OpenStateHub"],
        48,
        EXPERIMENT_SOURCES + ANALYTICS_SOURCES,
        "Prevents agents from making decisions on polluted exposure data.",
    ),
    action(
        "product.experiment_guardrail_metric_snapshot",
        "Experiment Guardrail Metric Snapshot",
        "context_freshness",
        "Snapshot experiment primary, secondary, and guardrail metrics with windows, denominator definitions, lineage, and freshness receipts.",
        ["cron_worker", "k8s_job", "queue_worker", "cloud_function"],
        "Agents need metric snapshots with guardrails before recommending stop, ship, ramp, or rollback decisions.",
        "ExperimentGuardrailMetricSnapshotRequest.v1",
        "ExperimentGuardrailMetricSnapshotReceipt.v1",
        ["cron_worker", "k8s_job", "queue_worker", "cloud_function", "durable_workflow"],
        ["schedule", "HTTP API", "MCP tool", "CLI"],
        "compute_metric_snapshot_from_versioned_definitions_and_assignment_population",
        "route_to_review_when_freshness_lineage_or_denominator_is_invalid",
        ["metric_definition_version_present", "window_recorded", "freshness_status_present", "guardrail_status_recorded"],
        "experiment_key + metric_set_hash + window_start + window_end",
        "retry_transient_warehouse_or_metrics_api_failures",
        "dead_letter_missing_metric_definition_or_stale_data",
        NO_SECRET | {"forbidden": ["omit_guardrails", "change_metric_definition_without_version", "publish_pii_rows"]},
        ["experiment_key", "metric_set_hash", "window", "primary_metric", "guardrail_status", "freshness_status", "lineage_hash"],
        ["OpenBenchmarkHub", "OpenVerificationHub", "OpenReceiptHub", "OpenContextHub"],
        49,
        EXPERIMENT_SOURCES,
        "High-fit bridge between experimentation and metric semantic contracts.",
    ),
    action(
        "product.sample_ratio_mismatch_check",
        "Sample Ratio Mismatch Check",
        "data_validation",
        "Check assigned and exposed experiment populations for sample-ratio mismatch against expected allocation and eligibility policy.",
        ["cron_worker", "queue_worker", "k8s_job", "cloud_function"],
        "Agents should not interpret experiment results until assignment and exposure populations pass health checks.",
        "SampleRatioMismatchCheckRequest.v1",
        "SampleRatioMismatchCheckReceipt.v1",
        ["cron_worker", "queue_worker", "k8s_job", "cloud_function", "local_job"],
        ["schedule", "HTTP API", "MCP tool", "CLI"],
        "compare_variant_counts_to_expected_allocation_and_emit_srm_decision",
        "block_stop_or_ship_recommendations_when_srm_is_detected",
        ["expected_allocation_recorded", "observed_counts_recorded", "threshold_recorded", "decision_recorded"],
        "experiment_key + population_scope + window + allocation_version",
        "retry_metric_population_reads_before_decision",
        "dead_letter_missing_allocation_or_population_data",
        NO_SECRET | {"forbidden": ["ignore_srm_before_experiment_decision", "change_threshold_without_version"]},
        ["experiment_key", "window", "allocation_version", "observed_counts_hash", "threshold", "srm_status"],
        ["OpenBenchmarkHub", "OpenVerificationHub", "OpenReceiptHub", "OpenHardeningHub"],
        49,
        EXPERIMENT_SOURCES,
        "A compact, highly reusable experiment quality gate.",
    ),
    action(
        "product.experiment_stop_decision_pack",
        "Experiment Stop Decision Pack",
        "human_approval_review",
        "Assemble a stop, ship, rollback, continue, or ramp decision packet with metric snapshots, SRM, guardrails, novelty, and approval routing.",
        ["durable_workflow", "queue_worker", "k8s_job", "human_review"],
        "Agents should produce decision evidence packets, not silently end experiments or launch variants.",
        "ExperimentStopDecisionPackRequest.v1",
        "ExperimentStopDecisionPackReceipt.v1",
        ["durable_workflow", "queue_worker", "k8s_job", "human_review"],
        ["dashboard action", "HTTP API", "MCP tool", "queue command"],
        "collect_assignment_exposure_metric_guardrail_and_srm_receipts_then_route_decision",
        "route_to_human_approval_for_ship_rollback_or_ramp_actions",
        ["metric_snapshot_present", "srm_status_present", "guardrail_status_present", "approval_route_recorded"],
        "experiment_key + decision_window + evidence_pack_hash",
        "retry_missing_read_only_evidence_collection",
        "dead_letter_missing_required_evidence_or_approval_route",
        {"secrets_required": False, "forbidden": ["auto_ship_without_approval", "stop_on_peeking_without_policy", "ignore_guardrail_or_srm"]},
        ["experiment_key", "decision_window", "evidence_pack_hash", "recommended_action", "approval_required", "decision_status"],
        ["OpenReviewHub", "OpenBenchmarkHub", "OpenReceiptHub", "OpenVerificationHub"],
        48,
        EXPERIMENT_SOURCES,
        "Turns experiment analysis into a governed PurposeTask support primitive.",
    ),
    action(
        "product.cohort_membership_refresh",
        "Cohort Membership Refresh",
        "context_freshness",
        "Recompute cohort or segment membership from versioned rules, consent policy, identity graph, and source data freshness receipts.",
        ["cron_worker", "queue_worker", "cloud_function", "k8s_job"],
        "Agents need fresh, auditable cohorts before targeting campaigns, flags, notifications, or personalization.",
        "CohortMembershipRefreshRequest.v1",
        "CohortMembershipRefreshReceipt.v1",
        ["cron_worker", "queue_worker", "cloud_function", "k8s_job", "local_job"],
        ["schedule", "HTTP API", "MCP tool", "queue command"],
        "evaluate_segment_rules_against_current_identity_and_event_state_with_policy_gate",
        "block_export_when_consent_or_destination_policy_is_missing",
        ["cohort_rule_version_present", "member_count_recorded", "freshness_status_present", "consent_policy_applied"],
        "cohort_key + rule_version + refresh_window",
        "retry_source_reads_and_partial_partition_failures",
        "dead_letter_missing_rule_version_or_policy_denial",
        NO_SECRET | {"forbidden": ["export_sensitive_cohort_without_policy", "use_stale_identity_graph_without_receipt"]},
        ["cohort_key", "rule_version", "member_count", "freshness_status", "consent_policy_version", "output_hash"],
        ["OpenStateHub", "OpenReceiptHub", "OpenContextHub", "OpenHardeningHub"],
        48,
        ANALYTICS_SOURCES + FLAG_SOURCES,
        "Common growth platform worker with strong governance needs.",
    ),
    action(
        "product.funnel_conversion_snapshot",
        "Funnel Conversion Snapshot",
        "context_freshness",
        "Compute a versioned funnel snapshot with steps, conversion rates, exclusions, filters, time window, and lineage receipts.",
        ["cron_worker", "k8s_job", "cloud_function", "queue_worker"],
        "Agents need stable funnel evidence before making growth, onboarding, or product-change recommendations.",
        "FunnelConversionSnapshotRequest.v1",
        "FunnelConversionSnapshotReceipt.v1",
        ["cron_worker", "k8s_job", "cloud_function", "queue_worker", "local_job"],
        ["schedule", "HTTP API", "MCP tool", "CLI"],
        "compute_funnel_from_versioned_step_definition_and_event_data",
        "route_to_tracking_plan_review_when_required_events_are_missing",
        ["step_definition_version_present", "window_recorded", "conversion_rates_recorded", "lineage_hash_present"],
        "funnel_key + step_definition_version + window",
        "retry_warehouse_or_analytics_api_reads",
        "dead_letter_missing_event_or_invalid_step_definition",
        NO_SECRET | {"forbidden": ["change_funnel_definition_without_version", "publish_raw_user_paths_without_policy"]},
        ["funnel_key", "definition_version", "window", "step_counts_hash", "conversion_summary", "lineage_hash"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenOptimizationHub"],
        47,
        ANALYTICS_SOURCES + ["https://docs.statsig.com/"],
        "Good bridge between analytics workers and product-opportunity discovery agents.",
    ),
    action(
        "product.retention_cohort_snapshot",
        "Retention Cohort Snapshot",
        "context_freshness",
        "Compute retention cohorts by signup/event window with denominator, activity definition, censoring, and lineage receipts.",
        ["cron_worker", "k8s_job", "queue_worker", "cloud_function"],
        "Agents need retention evidence that preserves definitions and windows instead of comparing inconsistent charts.",
        "RetentionCohortSnapshotRequest.v1",
        "RetentionCohortSnapshotReceipt.v1",
        ["cron_worker", "k8s_job", "queue_worker", "cloud_function", "local_job"],
        ["schedule", "HTTP API", "MCP tool", "CLI"],
        "compute_retention_matrix_from_versioned_activity_and_cohort_definitions",
        "route_definition_or_freshness_gap_to_metric_contract_review",
        ["cohort_definition_version_present", "activity_definition_version_present", "window_recorded", "lineage_hash_present"],
        "retention_key + cohort_definition_version + activity_definition_version + window",
        "retry_metric_source_reads_with_backoff",
        "dead_letter_missing_activity_definition_or_stale_data",
        NO_SECRET | {"forbidden": ["compare_retention_without_definition_version", "publish_user_level_rows_without_policy"]},
        ["retention_key", "cohort_definition_version", "activity_definition_version", "window", "matrix_hash", "freshness_status"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenOptimizationHub"],
        47,
        ANALYTICS_SOURCES + ["https://docs.statsig.com/"],
        "Standard recurring product analytics worker for growth teams.",
    ),
    action(
        "product.notification_preference_gate",
        "Notification Preference Gate",
        "security_compliance",
        "Check channel opt-in, topic subscription, suppression, quiet hours, frequency caps, and campaign policy before a notification send.",
        ["cloud_function", "queue_worker", "edge_function", "k8s_job"],
        "Agents need a send preflight so they do not message users who opted out or exceed frequency policy.",
        "NotificationPreferenceGateRequest.v1",
        "NotificationPreferenceGateReceipt.v1",
        ["cloud_function", "queue_worker", "edge_function", "k8s_job", "local_function"],
        ["HTTP API", "MCP tool", "SDK", "queue command"],
        "evaluate_preference_suppression_quiet_hours_and_frequency_policy",
        "block_send_or_route_to_review_when_policy_is_missing_or_denied",
        ["recipient_hash_present", "channel_recorded", "preference_state_present", "frequency_cap_checked", "decision_recorded"],
        "tenant + recipient_hash + channel + campaign_key + policy_version + time_bucket",
        "retry_policy_reads_without_sending",
        "dead_letter_missing_preference_or_policy_store",
        {"secrets_required": False, "forbidden": ["send_without_opt_in_check", "ignore_suppression_list", "secret_logging"]},
        ["tenant", "recipient_hash", "channel", "campaign_key", "policy_version", "decision", "reason"],
        ["OpenHardeningHub", "OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub"],
        50,
        NOTIFICATION_SOURCES,
        "Required boundary for any agentic notification or lifecycle messaging workflow.",
    ),
    action(
        "product.notification_send_dry_run",
        "Notification Send Dry Run",
        "human_approval_review",
        "Render and validate a proposed notification send without delivery, recording audience count, template variables, links, and policy decisions.",
        ["durable_workflow", "queue_worker", "cloud_function", "human_review"],
        "Agents can prepare message evidence packets while avoiding accidental sends.",
        "NotificationSendDryRunRequest.v1",
        "NotificationSendDryRunReceipt.v1",
        ["durable_workflow", "queue_worker", "cloud_function", "human_review", "k8s_job"],
        ["dashboard action", "HTTP API", "MCP tool", "queue command"],
        "render_message_validate_audience_links_and_preferences_without_calling_send",
        "route_to_approval_for_real_send_or_when_audience_exceeds_policy",
        ["audience_count_recorded", "template_rendered", "preference_gate_summary_present", "delivery_blocked", "approval_route_recorded"],
        "campaign_key + template_version + audience_hash + dry_run_policy_version",
        "retry_render_or_validation_failures_without_delivery",
        "dead_letter_missing_template_or_preference_gate",
        {"secrets_required": False, "forbidden": ["real_send_in_dry_run", "skip_preference_gate", "auto_send_without_approval"]},
        ["campaign_key", "template_version", "audience_hash", "audience_count", "link_count", "delivery_blocked", "approval_required"],
        ["OpenReviewHub", "OpenHarnessHub", "OpenReceiptHub", "OpenHardeningHub"],
        49,
        NOTIFICATION_SOURCES,
        "Practical quick demo candidate using fixture recipients and no live sends.",
    ),
    action(
        "product.campaign_audience_sync_gate",
        "Campaign Audience Sync Gate",
        "sales_marketing_ops",
        "Validate and sync an approved audience to a messaging, ads, CRM, or experimentation destination with consent and diff receipts.",
        ["queue_worker", "cloud_function", "k8s_job", "durable_workflow"],
        "Agents need an approval and privacy boundary before exporting cohorts into growth tools.",
        "CampaignAudienceSyncGateRequest.v1",
        "CampaignAudienceSyncGateReceipt.v1",
        ["queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"],
        ["HTTP API", "MCP tool", "queue command", "dashboard action"],
        "diff_audience_apply_consent_filter_and_sync_to_allowlisted_destination",
        "block_or_route_to_review_when_destination_policy_or_consent_is_missing",
        ["destination_allowlisted", "audience_diff_recorded", "consent_filter_applied", "sync_receipt_written"],
        "audience_key + destination + audience_version + sync_window",
        "retry_transient_destination_errors_with_no_duplicate_add",
        "dead_letter_policy_denial_or_destination_schema_error",
        {"secrets_required": False, "forbidden": ["export_without_consent_filter", "sync_sensitive_segment_to_unapproved_destination", "secret_logging"]},
        ["audience_key", "destination", "audience_version", "added_count", "removed_count", "consent_filtered_count", "sync_status"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenStateHub", "OpenReviewHub"],
        48,
        ANALYTICS_SOURCES + NOTIFICATION_SOURCES,
        "Maps growth operations into governed Teleon adapters.",
    ),
    action(
        "product.recommendation_candidate_batch",
        "Recommendation Candidate Batch",
        "workflow_orchestration",
        "Generate recommendation candidates from approved datasets or item catalogs with eligibility, filter, model, and freshness receipts.",
        ["k8s_job", "cloud_run_job", "queue_worker", "cron_worker"],
        "Agents need reusable recommendation batches instead of building ad hoc personalization prompts from raw events.",
        "RecommendationCandidateBatchRequest.v1",
        "RecommendationCandidateBatchReceipt.v1",
        ["k8s_job", "cloud_run_job", "queue_worker", "cron_worker", "gpu_worker"],
        ["schedule", "HTTP API", "MCP tool", "queue command"],
        "load_approved_dataset_generate_candidates_apply_filters_and_write_manifest",
        "fallback_to_rules_based_candidates_when_model_artifact_is_unavailable",
        ["dataset_version_present", "item_catalog_hash_present", "eligibility_filter_applied", "candidate_manifest_hash_present"],
        "tenant + model_or_rule_version + item_catalog_hash + batch_window",
        "retry_transient_dataset_or_model_artifact_reads",
        "dead_letter_missing_dataset_version_or_policy_denial",
        NO_SECRET | {"forbidden": ["use_sensitive_attributes_without_policy", "train_or_infer_from_unapproved_dataset", "publish_user_level_features"]},
        ["tenant", "model_version", "dataset_version", "item_catalog_hash", "candidate_count", "filter_policy_version", "manifest_hash"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenContextHub", "OpenVerificationHub"],
        48,
        RECOMMENDATION_SOURCES,
        "Useful for recommendation and personalization workers with explicit policy receipts.",
    ),
    action(
        "product.recommendation_feedback_ingest",
        "Recommendation Feedback Ingest",
        "data_ingestion",
        "Ingest impressions, clicks, conversions, dismissals, and negative feedback from recommendations with attribution and dedupe receipts.",
        ["cloud_function", "queue_worker", "k8s_job", "event_trigger"],
        "Agents need reliable feedback loops before evaluating or improving recommendation systems.",
        "RecommendationFeedbackIngestRequest.v1",
        "RecommendationFeedbackIngestReceipt.v1",
        ["cloud_function", "queue_worker", "k8s_job", "local_function"],
        ["HTTP API", "MCP tool", "SDK", "event trigger"],
        "validate_feedback_event_against_recommendation_receipt_and_write_attribution",
        "route_missing_recommendation_receipt_to_feedback_quality_queue",
        ["recommendation_receipt_present", "feedback_type_recorded", "dedupe_key_present", "attribution_window_recorded"],
        "recommendation_id + subject_hash + feedback_type + event_id_or_hash",
        "retry_receipt_lookup_and_event_write_before_dead_letter",
        "dead_letter_missing_recommendation_id_or_invalid_feedback_type",
        NO_SECRET | {"forbidden": ["ingest_feedback_without_attribution", "log_raw_sensitive_traits", "ignore_negative_feedback"]},
        ["recommendation_id", "subject_hash", "feedback_type", "attribution_window", "dedupe_key", "status"],
        ["OpenOptimizationHub", "OpenReceiptHub", "OpenStateHub", "OpenVerificationHub"],
        48,
        RECOMMENDATION_SOURCES + ANALYTICS_SOURCES,
        "Closes the loop for personalization workers and future eval harnesses.",
    ),
]


QUARANTINE = [
    {
        "item": "production feature flag or remote config rollout without approval, audit receipt, and rollback plan",
        "url": "research://batch-12-product-growth",
        "reason": "Release and targeting changes can expose production users and must be proposal-first unless an explicit policy allows automation.",
        "risk": "destructive",
        "safe_alternative": "Use flag rollout policy checks, guardrail metrics, approval routes, and rollback receipts before mutation.",
    },
    {
        "item": "experiment stop or ship decision from partial metrics, peeking, SRM, or missing guardrails",
        "url": "research://batch-12-product-growth",
        "reason": "Experiment decisions made from invalid populations or incomplete guardrails can ship harmful product changes.",
        "risk": "unsafe",
        "safe_alternative": "Require assignment receipts, exposure validation, SRM checks, guardrail metric snapshots, and review packets.",
    },
    {
        "item": "notification or campaign send without consent, preference, suppression, or frequency-cap checks",
        "url": "https://documentation.onesignal.com/reference/create-message",
        "reason": "Messaging workflows can spam users or violate opt-out preferences when send gates are skipped.",
        "risk": "privacy",
        "safe_alternative": "Run notification preference gates and dry-run send packets before any real delivery.",
    },
    {
        "item": "audience or cohort sync with PII or sensitive traits without consent and destination allowlist",
        "url": "research://batch-12-product-growth",
        "reason": "Audience export can leak sensitive segments into downstream tools if policy checks are not enforced.",
        "risk": "privacy",
        "safe_alternative": "Filter against consent, destination allowlists, suppression policy, and redaction receipts before sync.",
    },
    {
        "item": "recommendation or personalization decision using sensitive attributes, unreviewed objectives, or no feedback audit trail",
        "url": "https://docs.aws.amazon.com/personalize/latest/dg/how-it-works.html",
        "reason": "Personalization systems need dataset, objective, filter, and feedback governance before use by agents.",
        "risk": "unsafe",
        "safe_alternative": "Use approved dataset versions, eligibility filters, feedback ingestion, and recommendation receipts.",
    },
]


def read_json(path: Path, default: object) -> object:
    if path.exists():
        return json.loads(path.read_text())
    return default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def load_actions() -> list[dict[str, object]]:
    path = ROOT / "catalog" / "capability-actions.jsonl"
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    path = ROOT / "catalog" / "capability-actions.jsonl"
    path.write_text("\n".join(json.dumps(a, sort_keys=True) for a in actions) + "\n")
    csv_path = ROOT / "catalog" / "capability-actions.csv"
    with csv_path.open("w", newline="") as fh:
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
    for src in SOURCES:
        if src["source_id"] not in existing:
            data["sources"].append(src)
            existing.add(src["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 12 - Product analytics, experimentation, and growth sources"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {s['title']}: {s['url']}" for s in SOURCES)
        notes.write_text(
            text.rstrip()
            + f"\n\n{marker}\n\n"
            + "Official sources used for product analytics, feature flags, experimentation, notifications, and recommendation worker patterns.\n\n"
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
    append_patterns(
        ROOT / "catalog" / "agent-tool-patterns.json",
        "common-capability-actions.agent_tool_patterns.v1",
        "patterns",
        [
            "product event ingest normalize",
            "identity alias merge receipt",
            "group account link receipt",
            "consent privacy filter",
            "feature flag snapshot",
            "flag evaluation receipt",
            "flag rollout policy check",
            "stale flag review route",
            "experiment assignment receipt",
            "experiment exposure validate",
            "experiment guardrail metric snapshot",
            "sample ratio mismatch check",
            "experiment stop decision pack",
            "cohort membership refresh",
            "funnel conversion snapshot",
            "retention cohort snapshot",
            "notification preference gate",
            "notification send dry run",
            "campaign audience sync gate",
            "recommendation candidate batch",
            "recommendation feedback ingest",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "workflow-patterns.json",
        "common-capability-actions.workflow_patterns.v1",
        "patterns",
        [
            "progressive rollout approval workflow",
            "experiment decision evidence workflow",
            "notification dry-run and approval workflow",
            "audience sync privacy gate",
            "recommendation feedback loop workflow",
        ],
    )
    product_patterns = {
        "schema": "common-capability-actions.product_growth_patterns.v1",
        "patterns": [
            "analytics event ingestion",
            "identity and group reconciliation",
            "consent and destination filtering",
            "feature flag evaluation",
            "progressive rollout policy gate",
            "experiment assignment and exposure validation",
            "guardrail metric snapshot",
            "sample-ratio mismatch check",
            "experiment decision packet",
            "cohort and audience refresh",
            "notification preference gate",
            "notification dry run",
            "recommendation candidate generation",
            "recommendation feedback ingestion",
        ],
        "updated_at": NOW,
    }
    write_json(ROOT / "catalog" / "product-growth-patterns.json", product_patterns)


def top_actions(actions: list[dict[str, object]], n: int, predicate=lambda a: True) -> list[dict[str, object]]:
    rows = [a for a in actions if predicate(a)]
    return sorted(rows, key=lambda a: (-int(a["teleon_fit_score"]), str(a["action_id"])))[:n]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    top50 = top_actions(actions, 50)
    (reports / "top-50-capability-actions.md").write_text(
        "# Top 50 Capability Actions\n\n"
        + "\n".join(
            f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']}/50)"
            for i, a in enumerate(top50, 1)
        )
        + "\n"
    )
    agent = top_actions(actions, 20, lambda a: "MCP tool" in a.get("agent_interfaces", []) or "HTTP API" in a.get("agent_interfaces", []))
    (reports / "top-20-agent-tools.md").write_text(
        "# Top 20 Agent Tools\n\n"
        + "\n".join(
            f"{i}. `{a['action_id']}` - {a['one_liner']}" for i, a in enumerate(agent, 1)
        )
        + "\n"
    )
    quick = top_actions(
        actions,
        20,
        lambda a: "local_function" in a.get("runtime_classes", [])
        or "local_job" in a.get("runtime_classes", [])
        or "browser_worker" in a.get("runtime_classes", []),
    )
    (reports / "top-20-quick-demos.md").write_text(
        "# Top 20 Quick Demos\n\n"
        + "\n".join(
            f"{i}. `{a['action_id']}` - {a['display_name']} ({', '.join(a.get('runtime_classes', [])[:3])})"
            for i, a in enumerate(quick, 1)
        )
        + "\n"
    )


def write_product_report() -> None:
    actions = ACTIONS
    top = top_actions(actions, 12)
    source_lines = "\n".join(f"- {s['title']}: {s['url']}" for s in SOURCES)
    action_lines = "\n".join(
        f"- `{a['action_id']}` ({a['teleon_fit_score']}/50): {a['one_liner']}" for a in actions
    )
    top_lines = "\n".join(f"- `{a['action_id']}` - {a['display_name']}" for a in top)
    (ROOT / "reports" / "product-analytics-growth-worker-actions.md").write_text(
        f"""# Product Analytics And Growth Worker Actions

Batch completed: `{NOW}`

This slice catalogs product analytics, feature-flag, experimentation,
notification, audience-sync, personalization, and recommendation worker actions
that can become Teleon CapabilityTasks.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Product analytics should be modeled as receipt-backed event, identity, group,
  cohort, metric, and experiment workers rather than free-form agent analysis.
- Feature flags and remote config need evaluation receipts, rollout policy
  gates, stale-flag review loops, owner metadata, guardrail checks, and
  approval routing before production mutation.
- Experiments need assignment, exposure, guardrail, SRM, metric snapshot, and
  decision-pack capabilities before agents recommend stop, ship, ramp, or
  rollback.
- Growth messaging and audience export need hard consent, preference,
  suppression, frequency-cap, destination allowlist, dry-run, and approval
  gates.
- Recommendation systems need dataset, candidate, filter, feedback, and
  objective receipts before personalization becomes agent-controlled.

## Honest Gaps

- No analytics, flag, notification, recommendation, cloud, K8s, or paid
  provider APIs were called.
- No packages were installed and no production cohorts, notifications,
  experiments, flags, or recommendations were modified.
- Sources were used as public documentation starting points, not as proof that
  any vendor integration is implemented locally.
"""
    )


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = [
        "# Quarantine Report",
        "",
        f"Current quarantine items: {len(data.get('items', []))}",
        "",
    ]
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

Current status: twelve bounded research batches complete.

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

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

The strongest Teleon candidates now include feature flag evaluation receipts,
experiment assignment receipts, consent privacy filters, notification preference
gates, sample-ratio mismatch checks, guardrail metric snapshots, rollout policy
checks, notification dry-run packets, browser render snapshots, visual diff
assertions, robots-policy checks, browser trace artifact packs, eval dataset
snapshots, annotation queue routing, safety policy eval gates, schema drift
detection, lineage event capture, artifact attestation verification, secret
scanning alert routing, sanctions source refresh, SMART/FHIR scope gates, MCP
tool visibility policy, structured-output validation, stable vector upserts,
and source-handle checks.

Strategic finding:

Growth and product systems are rich Teleon territory because the same small
actions repeat across vendors: event ingestion, identity/group reconciliation,
flag evaluation, rollout approval, experiment assignment, exposure validation,
guardrail snapshots, SRM checks, cohort refresh, audience sync, notification
preflight, dry-run messaging, recommendation candidate generation, and feedback
ingestion. These actions touch users and revenue, so evidence, consent,
rollbacks, and approval boundaries matter.

No packages were installed. No browsers, crawlers, containers, cloud resources,
secrets, paid APIs, provider APIs, analytics SDKs, flag providers,
notification systems, recommendation systems, or untrusted code were used by
this batch.
"""
    )


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    path = ROOT / ".agent" / "research-state.json"
    state = read_json(path, {})
    state["last_updated"] = NOW
    state["current_batch"] = 12
    state["capability_action_count"] = len(actions)
    state["source_count"] = source_count
    state["quarantine_count"] = quarantine_count
    state["last_batch"] = {
        "batch": 12,
        "completed_at": NOW,
        "slice": "product analytics, experimentation, feature flags, notifications, personalization, recommendation, and growth worker actions",
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": "reports/product-analytics-growth-worker-actions.md",
        "source_focus": [
            "PostHog product analytics and feature flags",
            "LaunchDarkly feature flag variations and progressive rollout patterns",
            "OpenFeature evaluation API",
            "GrowthBook and Statsig experimentation references",
            "OneSignal notification and create-message docs",
            "RudderStack event stream SDK documentation",
            "AWS Personalize recommendation workflow overview",
            "Firebase Remote Config and Unleash feature toggles",
        ],
    }
    write_json(path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 12 - Product analytics and growth worker actions"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(
            text.rstrip()
            + f"""

{marker}

Completed: `{NOW}`

Research slice: product analytics, experimentation, feature flags,
notifications, personalization, recommendation, and growth worker actions.

New actions added: {len(ACTIONS)}.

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

Quarantine items added: {len(QUARANTINE)}.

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

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No analytics, flag, notification, recommendation, cloud, K8s, or paid
  provider APIs were called.
- No production cohorts, notifications, experiments, flags, or recommendations
  were modified.

Next research slice: billing, payments, subscriptions, entitlements, metering,
usage-based pricing, and revenue operations worker actions.
"""
        )

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    status_marker = "## Batch 12"
    if status_marker not in status_text:
        status_path.write_text(
            status_text.rstrip()
            + f"""

## Batch 12

Completed product analytics, experimentation, feature flags, notifications,
personalization, recommendation, and growth worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/product-analytics-growth-worker-actions.md
```

New high-fit product/growth candidates:

- `product.flag_evaluation_receipt`
- `product.experiment_assignment_receipt`
- `product.consent_privacy_filter`
- `product.notification_preference_gate`
- `product.sample_ratio_mismatch_check`
- `product.experiment_guardrail_metric_snapshot`
- `product.feature_flag_snapshot`
- `product.flag_rollout_policy_check`
- `product.notification_send_dry_run`
- `product.campaign_audience_sync_gate`

Next recommended slice:

```text
billing, payments, subscriptions, entitlements, metering, usage-based pricing,
and revenue operations worker actions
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
    write_product_report()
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
                "batch": 12,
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
