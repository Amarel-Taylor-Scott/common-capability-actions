#!/usr/bin/env python3
"""Append Batch 15 privacy, data governance, DLP, consent, and retention actions."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T19:48:27Z"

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
    ("gdpr.eu_regulation", "Regulation (EU) 2016/679", "https://eur-lex.europa.eu/eli/reg/2016/679/oj", "EUR-Lex", "Official EU GDPR regulation text covering data-protection principles, data-subject rights, records, security, breach notification, and international transfers."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST Privacy Framework starting point for privacy risk management."),
    ("california.ccpa", "California Consumer Privacy Act", "https://oag.ca.gov/privacy/ccpa", "California Department of Justice", "Official California DOJ CCPA overview covering consumer rights, deletion, correction, opt-out, notices, and sensitive personal information."),
    ("ico.right_of_access", "Right of access", "https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/right-of-access/", "UK Information Commissioner's Office", "Official ICO guidance on right-of-access requests under UK GDPR."),
    ("gpc.spec", "Global Privacy Control", "https://w3c.github.io/gpc/", "W3C Privacy Working Group", "W3C Global Privacy Control draft specification for Sec-GPC, DOM preference, support resource, legal effects, and automation hooks."),
    ("gpc.home", "Global Privacy Control", "https://globalprivacycontrol.org/", "Global Privacy Control", "Project site for GPC concepts, implementer resources, and privacy preference signal framing."),
    ("google.consent_mode", "Set up consent mode on websites", "https://developers.google.com/tag-platform/security/guides/consent", "Google Developers", "Official Google consent mode documentation for propagating consent state to Google tags."),
    ("iab.tcf", "Transparency and Consent Framework", "https://iabeurope.eu/transparency-consent-framework/", "IAB Europe", "IAB Europe Transparency and Consent Framework overview for digital advertising consent and transparency operations."),
    ("google.sensitive_data_protection", "Sensitive Data Protection documentation", "https://cloud.google.com/sensitive-data-protection/docs", "Google Cloud", "Official Google Sensitive Data Protection documentation for inspecting, discovering, profiling, de-identifying, and reporting sensitive data."),
    ("google.sdp_deidentify", "De-identifying sensitive data", "https://cloud.google.com/sensitive-data-protection/docs/deidentify-sensitive-data", "Google Cloud", "Official Google Sensitive Data Protection de-identification documentation for masking, redaction, pseudonymization, and transformations."),
    ("aws.macie", "What is Amazon Macie?", "https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html", "AWS", "Official Amazon Macie documentation for sensitive data discovery and protection in Amazon S3."),
    ("microsoft.purview_dlp", "Learn about data loss prevention", "https://learn.microsoft.com/en-us/purview/dlp-learn-about-dlp", "Microsoft", "Official Microsoft Purview DLP documentation for sensitive-information detection, policy simulation, enforcement, alerts, and activity explorer."),
    ("microsoft.presidio", "Microsoft Presidio", "https://microsoft.github.io/presidio/", "Microsoft", "Official Presidio documentation for open-source PII detection, anonymization, redaction, masking, and extensible pipelines."),
    ("aws.s3_lifecycle", "Managing the lifecycle of objects", "https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html", "AWS", "Official S3 lifecycle documentation for object transition and expiration rules."),
    ("aws.s3_object_lock", "Locking objects with Object Lock", "https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html", "AWS", "Official S3 Object Lock documentation for WORM retention, retention modes, and legal holds."),
    ("bigquery.table_expiration", "Manage tables", "https://cloud.google.com/bigquery/docs/managing-tables", "Google Cloud", "Official BigQuery table management documentation including table expiration and retention controls."),
    ("microsoft.purview_retention", "Learn about retention policies and retention labels", "https://learn.microsoft.com/en-us/purview/retention", "Microsoft", "Official Microsoft Purview retention documentation for retention policies and labels to retain or delete data."),
    ("openmetadata.classification", "OpenMetadata classification", "https://docs.open-metadata.org/latest/how-to-guides/data-governance/classification", "OpenMetadata", "Official OpenMetadata classification documentation for tags, tiers, PII tags, and auto-classification workflows."),
    ("datahub.tags", "DataHub tags", "https://docs.datahub.com/docs/tags/", "DataHub", "Official DataHub tags documentation for metadata labels, search, column tags, and governance metadata."),
    ("openlineage.docs", "OpenLineage documentation", "https://openlineage.io/docs/", "OpenLineage", "Official OpenLineage documentation for lineage metadata collection and extensible facets."),
    ("aws.config_rules", "Components of an AWS Config Rule", "https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_components.html", "AWS", "Official AWS Config rule documentation for proactive and detective compliance evaluation."),
    ("snowflake.column_security", "Understanding Column-level Security", "https://docs.snowflake.com/en/user-guide/security-column-intro", "Snowflake", "Official Snowflake column-level security documentation for masking and row-access policy governance patterns."),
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
PRIVACY_LAW = [URLS["gdpr.eu_regulation"], URLS["california.ccpa"], URLS["ico.right_of_access"]]
CONSENT = [URLS["google.consent_mode"], URLS["iab.tcf"], URLS["gpc.spec"], URLS["california.ccpa"]]
DLP = [URLS["google.sensitive_data_protection"], URLS["google.sdp_deidentify"], URLS["aws.macie"], URLS["microsoft.purview_dlp"], URLS["microsoft.presidio"]]
RETENTION = [URLS["aws.s3_lifecycle"], URLS["aws.s3_object_lock"], URLS["bigquery.table_expiration"], URLS["microsoft.purview_retention"], URLS["gdpr.eu_regulation"]]
GOVERNANCE = [URLS["openmetadata.classification"], URLS["datahub.tags"], URLS["openlineage.docs"], URLS["nist.privacy_framework"]]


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
        "privacy.consent_preference_receipt",
        "Consent Preference Receipt",
        "security_compliance",
        "Normalize consent, opt-in, opt-out, purpose, jurisdiction, source, timestamp, and preference-version evidence into a durable receipt.",
        "Agents need a compact consent truth record before sending, tracking, sharing, exporting, or personalizing data.",
        "ConsentPreferenceReceiptRequest.v1",
        "ConsentPreferenceReceipt.v1",
        ["cloud_function", "edge_function", "queue_worker", "local_function"],
        ["HTTP API", "webhook", "MCP tool", "SDK"],
        "normalize_preference_event_validate_purpose_and_write_versioned_receipt",
        "deny_or_route_to_privacy_review_when_jurisdiction_or_purpose_mapping_is_missing",
        ["subject_hash_present", "purpose_present", "jurisdiction_recorded", "preference_state_recorded", "source_recorded", "receipt_written"],
        "tenant + subject_hash + purpose + jurisdiction + preference_version",
        "retry_idempotent_preference_write_with_same_event_id",
        "dead_letter_unknown_purpose_jurisdiction_or_source",
        ["overwrite_consent_without_history", "infer_consent_from_silence", "export_raw_identifier_without_policy"],
        ["tenant", "subject_hash", "purpose", "jurisdiction", "preference_state", "source", "receipt_id"],
        ["OpenReceiptHub", "OpenStateHub", "OpenVerificationHub", "OpenHardeningHub"],
        50,
        CONSENT + PRIVACY_LAW,
        "Central primitive for consent-aware agent actions and downstream data routing.",
    ),
    action(
        "privacy.gpc_signal_enforcement_gate",
        "GPC Signal Enforcement Gate",
        "browser_automation",
        "Detect Sec-GPC or navigator.globalPrivacyControl, map the signal to jurisdiction and purpose policy, and emit an opt-out enforcement receipt.",
        "Agents and web workers need a deterministic way to respect browser-level privacy preference signals.",
        "GPCSignalEnforcementGateRequest.v1",
        "GPCSignalEnforcementGateReceipt.v1",
        ["edge_function", "browser_worker", "cloud_function", "local_function"],
        ["HTTP API", "MCP tool", "event trigger", "SDK"],
        "read_sec_gpc_or_dom_signal_validate_value_and_apply_purpose_policy",
        "treat_unknown_or_conflicting_signal_as_privacy_review_required",
        ["gpc_signal_checked", "signal_value_recorded", "jurisdiction_policy_checked", "purpose_policy_checked", "decision_recorded"],
        "tenant + request_context_hash + gpc_value + policy_version",
        "retry_policy_lookup_not_tracking_or_sale_action",
        "dead_letter_invalid_signal_or_policy_missing",
        ["ignore_valid_gpc_signal", "continue_sale_or_sharing_without_gate", "fingerprint_user_from_signal"],
        ["tenant", "request_hash", "gpc_value", "jurisdiction", "purpose", "policy_version", "decision"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub", "OpenEndpointHub"],
        49,
        [URLS["gpc.spec"], URLS["gpc.home"], URLS["california.ccpa"]],
        "Useful browser/edge guard for public web properties and agentic browsers.",
    ),
    action(
        "privacy.consent_mode_signal_gateway",
        "Consent Mode Signal Gateway",
        "api_connector",
        "Translate internal consent states into tag-platform consent signals with purpose, region, timestamp, source, and destination receipts.",
        "Agents should not activate marketing or analytics tags without a consent-state gateway and purpose evidence.",
        "ConsentModeSignalGatewayRequest.v1",
        "ConsentModeSignalGatewayReceipt.v1",
        ["edge_function", "cloud_function", "browser_worker", "queue_worker"],
        ["HTTP API", "webhook", "MCP tool", "SDK"],
        "map_internal_preference_to_destination_consent_mode_fields_and_emit_receipt",
        "suppress_destination_signal_when_mapping_or_source_is_missing",
        ["internal_state_present", "destination_mapping_present", "region_recorded", "signal_payload_validated", "suppression_status_recorded"],
        "tenant + destination + subject_hash + purpose + preference_version",
        "retry_signal_enqueue_with_same_receipt_id",
        "dead_letter_unknown_destination_or_purpose_mapping",
        ["send_tracking_signal_without_consent_mapping", "drop_suppression_status", "log_raw_identifier"],
        ["tenant", "destination", "subject_hash", "purpose", "region", "preference_version", "signal_status"],
        ["OpenEndpointHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"],
        48,
        [URLS["google.consent_mode"], URLS["iab.tcf"], URLS["gdpr.eu_regulation"]],
        "Common web/marketing ops worker for consent propagation.",
    ),
    action(
        "privacy.cookie_banner_audit_snapshot",
        "Cookie Banner Audit Snapshot",
        "browser_automation",
        "Capture public cookie/consent UI state, scripts, purposes, links, GPC support, and policy text evidence into a reviewable snapshot.",
        "Agents need proof of the actual rendered consent surface before recommending website privacy changes.",
        "CookieBannerAuditSnapshotRequest.v1",
        "CookieBannerAuditSnapshotReceipt.v1",
        ["browser_worker", "cron_worker", "local_job", "k8s_job"],
        ["schedule", "MCP tool", "CLI", "dashboard action"],
        "render_page_capture_consent_ui_links_scripts_and_privacy_signal_support",
        "route_javascript_or_geolocation_variants_to_browser_review_queue",
        ["page_rendered", "consent_ui_detected_or_absence_recorded", "policy_links_recorded", "gpc_support_checked", "screenshot_or_dom_hash_present"],
        "origin + jurisdiction_profile + viewport + snapshot_date",
        "retry_render_with_same_profile_and_backoff",
        "dead_letter_render_failure_or_unexpected_redirect",
        ["bypass_consent_ui", "interact_with_private_account", "infer_compliance_from_absence_only"],
        ["origin", "jurisdiction_profile", "banner_status", "policy_link_count", "gpc_support", "dom_hash", "screenshot_hash"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub", "OpenContextHub"],
        47,
        CONSENT + [URLS["gpc.spec"]],
        "Pairs naturally with the existing browser screenshot/visual QA actions.",
    ),
    action(
        "privacy.data_subject_request_intake",
        "Data Subject Request Intake",
        "workflow_orchestration",
        "Normalize privacy-rights requests into case records with request type, jurisdiction, subject handle, deadline clock, channel, and routing receipts.",
        "Agents need a safe intake capability before handling access, deletion, correction, opt-out, or sensitive-use requests.",
        "DataSubjectRequestIntakeRequest.v1",
        "DataSubjectRequestIntakeReceipt.v1",
        ["cloud_function", "queue_worker", "durable_workflow", "human_review"],
        ["HTTP API", "webhook", "MCP tool", "dashboard action"],
        "classify_request_type_jurisdiction_channel_and_deadline_then_create_case",
        "route_ambiguous_or_legal_exception_cases_to_privacy_review",
        ["request_type_recorded", "jurisdiction_recorded", "subject_handle_present", "deadline_clock_started", "case_id_created"],
        "tenant + subject_hash + request_type + request_received_at + channel",
        "retry_case_creation_with_dedupe_key",
        "dead_letter_unknown_request_type_or_missing_subject_handle",
        ["fulfill_request_without_case", "ignore_deadline_clock", "collect_excess_identity_data"],
        ["tenant", "case_id", "subject_hash", "request_type", "jurisdiction", "received_at", "deadline_at"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenStateHub", "OpenVerificationHub"],
        50,
        PRIVACY_LAW + [URLS["nist.privacy_framework"]],
        "Canonical privacy-ops workflow entry point.",
    ),
    action(
        "privacy.dsar_identity_verification_pack",
        "DSAR Identity Verification Pack",
        "human_approval_review",
        "Prepare identity-verification evidence for a data-subject request using minimal fields, requester authority, risk, and verification decision receipts.",
        "Agents should not disclose, delete, or correct personal data until requester identity and authority are verified.",
        "DSARIdentityVerificationPackRequest.v1",
        "DSARIdentityVerificationPackReceipt.v1",
        ["durable_workflow", "queue_worker", "human_review", "cloud_function"],
        ["dashboard action", "HTTP API", "MCP tool"],
        "collect_minimal_verification_evidence_and_authorized_agent_proof_then_record_decision",
        "route_mismatch_or_high_risk_request_to_privacy_review",
        ["case_id_present", "minimal_fields_policy_checked", "authority_checked", "verification_decision_recorded", "excess_data_not_collected"],
        "tenant + case_id + subject_hash + verification_policy_version",
        "retry_evidence_collection_not_data_disclosure",
        "dead_letter_missing_case_or_verification_policy",
        ["disclose_data_before_verification", "collect_excessive_identity_evidence", "ignore_authorized_agent_proof"],
        ["tenant", "case_id", "subject_hash", "verification_method", "authority_status", "decision", "policy_version"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"],
        49,
        PRIVACY_LAW,
        "A necessary gate before DSAR fulfillment actions.",
    ),
    action(
        "privacy.data_subject_access_export_pack",
        "Data Subject Access Export Pack",
        "document_conversion",
        "Assemble access-request exports with source systems, categories, redactions, third-party data exclusions, manifest hash, and custody receipt.",
        "Agents need a governed export pack instead of dumping raw personal data from every system.",
        "DataSubjectAccessExportPackRequest.v1",
        "DataSubjectAccessExportPackReceipt.v1",
        ["durable_workflow", "k8s_job", "queue_worker", "human_review"],
        ["dashboard action", "MCP tool", "CLI", "HTTP API"],
        "collect_subject_records_by_inventory_apply_redaction_policy_and_hash_export_manifest",
        "route_sensitive_or_third_party_records_to_privacy_review",
        ["case_verified", "source_inventory_recorded", "redaction_policy_applied", "export_manifest_hash_present", "custody_recorded"],
        "tenant + case_id + subject_hash + export_manifest_version",
        "retry_read_only_source_fetches_and_export_generation_with_manifest_id",
        "dead_letter_missing_source_inventory_or_redaction_policy",
        ["export_unbounded_raw_data", "include_other_subject_data", "skip_custody_manifest"],
        ["tenant", "case_id", "subject_hash", "source_count", "record_count", "redaction_policy", "export_hash"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenReconciliationHub", "OpenVerificationHub"],
        49,
        PRIVACY_LAW + DLP,
        "High-value DSAR fulfillment worker with clear audit surface.",
    ),
    action(
        "privacy.erasure_request_impact_review",
        "Erasure Request Impact Review",
        "human_approval_review",
        "Map deletion requests to source systems, retention exceptions, legal holds, dependencies, deletion candidates, and approval receipts.",
        "Agents should not delete personal data without checking retention, legal, billing, security, and dependency constraints.",
        "ErasureRequestImpactReviewRequest.v1",
        "ErasureRequestImpactReviewReceipt.v1",
        ["durable_workflow", "queue_worker", "human_review", "k8s_job"],
        ["dashboard action", "MCP tool", "CLI", "event trigger"],
        "map_subject_records_to_retention_and_exception_policy_then_generate_deletion_plan",
        "hold_deletion_when_legal_hold_retention_or_dependency_conflicts_exist",
        ["case_verified", "source_count_recorded", "retention_exceptions_checked", "legal_hold_checked", "deletion_plan_present", "approval_route_recorded"],
        "tenant + case_id + subject_hash + erasure_policy_version",
        "retry_read_only_impact_analysis_not_deletion",
        "dead_letter_missing_inventory_or_exception_policy",
        ["delete_without_impact_review", "delete_legal_hold_data", "delete_other_subject_data"],
        ["tenant", "case_id", "subject_hash", "source_count", "candidate_count", "exception_count", "approval_status"],
        ["OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub", "OpenReconciliationHub"],
        50,
        PRIVACY_LAW + RETENTION,
        "Proposal-first deletion boundary for privacy and compliance.",
    ),
    action(
        "privacy.rectification_request_reconcile",
        "Rectification Request Reconcile",
        "data_validation",
        "Reconcile correction requests across source-of-truth systems with field-level diff, authority, downstream sync, and receipt evidence.",
        "Agents need a governed path to correct inaccurate personal data without overwriting authoritative records blindly.",
        "RectificationRequestReconcileRequest.v1",
        "RectificationRequestReconcileReceipt.v1",
        ["queue_worker", "durable_workflow", "cloud_function", "human_review"],
        ["HTTP API", "event trigger", "MCP tool", "dashboard action"],
        "validate_correction_authority_compute_field_diff_and_route_downstream_sync",
        "hold_correction_when_source_authority_or_conflict_is_missing",
        ["case_verified", "field_diff_present", "source_authority_recorded", "downstream_systems_recorded", "conflict_status_recorded"],
        "tenant + case_id + subject_hash + field_path + correction_version",
        "retry_compare_and_swap_correction_with_source_version",
        "dead_letter_conflicting_source_or_missing_authority",
        ["overwrite_without_authority", "drop_downstream_sync_receipt", "correct_wrong_subject_record"],
        ["tenant", "case_id", "subject_hash", "field_path_hash", "source_authority", "diff_hash", "sync_status"],
        ["OpenReconciliationHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        48,
        PRIVACY_LAW + GOVERNANCE,
        "Common customer-data governance worker with privacy-rights framing.",
    ),
    action(
        "privacy.processing_activity_record_snapshot",
        "Processing Activity Record Snapshot",
        "context_freshness",
        "Snapshot processing activities, purposes, legal basis, categories, recipients, retention, safeguards, owners, and system handles into a manifest.",
        "Agents need a current processing-activity map before assessing privacy risk or cross-system data use.",
        "ProcessingActivityRecordSnapshotRequest.v1",
        "ProcessingActivityRecordSnapshotReceipt.v1",
        ["cron_worker", "k8s_job", "cloud_function", "local_function"],
        ["schedule", "MCP tool", "CLI", "HTTP API"],
        "collect_processing_records_and_hash_versioned_manifest",
        "route_missing_owner_purpose_or_retention_to_privacy_review",
        ["activity_count_recorded", "purpose_recorded", "owner_recorded", "retention_recorded", "manifest_hash_present"],
        "tenant + processing_scope + snapshot_window",
        "retry_read_only_inventory_fetch",
        "dead_letter_missing_inventory_source_or_schema_unknown",
        ["invent_legal_basis", "omit_recipients_or_retention", "publish_raw_subject_data"],
        ["tenant", "processing_scope", "activity_count", "owner_gap_count", "purpose_gap_count", "manifest_hash", "snapshot_at"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        49,
        [URLS["gdpr.eu_regulation"], URLS["nist.privacy_framework"], URLS["openmetadata.classification"]],
        "Privacy inventory foundation for downstream gates.",
    ),
    action(
        "privacy.data_retention_policy_snapshot",
        "Data Retention Policy Snapshot",
        "context_freshness",
        "Snapshot retention policies, labels, lifecycle rules, table expirations, object-lock settings, legal holds, and owner mappings into a versioned manifest.",
        "Agents need retention truth before proposing deletion, archive, export, or lifecycle changes.",
        "DataRetentionPolicySnapshotRequest.v1",
        "DataRetentionPolicySnapshotReceipt.v1",
        ["cron_worker", "k8s_job", "cloud_function", "local_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        "fetch_retention_labels_lifecycle_rules_expirations_and_lock_metadata_then_hash_manifest",
        "route_conflicting_or_unowned_retention_rules_to_review",
        ["policy_count_recorded", "lifecycle_rules_recorded", "legal_hold_status_recorded", "owner_recorded", "manifest_hash_present"],
        "tenant + retention_scope + snapshot_window",
        "retry_read_only_retention_metadata_fetch",
        "dead_letter_policy_source_unreachable_or_schema_unknown",
        ["modify_retention_during_snapshot", "omit_legal_hold", "shorten_retention_without_approval"],
        ["tenant", "retention_scope", "policy_count", "lifecycle_rule_count", "legal_hold_count", "manifest_hash", "snapshot_at"],
        ["OpenContextHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"],
        49,
        RETENTION,
        "Precondition evidence for deletion and lifecycle workers.",
    ),
    action(
        "privacy.retention_deletion_job_receipt",
        "Retention Deletion Job Receipt",
        "workflow_orchestration",
        "Run or simulate retention-based deletion with candidate manifest, legal-hold exclusion, policy version, dry-run count, delete count, and evidence hash.",
        "Agents need a bounded, idempotent deletion worker with legal-hold and policy evidence.",
        "RetentionDeletionJobRequest.v1",
        "RetentionDeletionJobReceipt.v1",
        ["k8s_job", "queue_worker", "cron_worker", "durable_workflow"],
        ["schedule", "CLI", "MCP tool", "dashboard action"],
        "select_expired_candidates_exclude_holds_and_execute_or_dry_run_with_manifest",
        "default_to_dry_run_or_review_when_policy_or_hold_status_is_unclear",
        ["candidate_manifest_hash_present", "legal_holds_excluded", "policy_version_present", "dry_run_supported", "result_counts_recorded"],
        "tenant + retention_policy_version + candidate_manifest_hash + job_mode",
        "retry_delete_with_idempotency_key_and_per_object_receipts",
        "dead_letter_missing_policy_hold_status_or_manifest_mismatch",
        ["delete_without_manifest", "delete_legal_hold_data", "shorten_retention_period_without_approval"],
        ["tenant", "job_id", "policy_version", "candidate_count", "excluded_hold_count", "deleted_count", "manifest_hash"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenStateHub", "OpenReviewHub"],
        50,
        RETENTION,
        "High-risk but standard K8s/cloud worker; dry-run and receipts are critical.",
    ),
    action(
        "privacy.legal_hold_retention_override_gate",
        "Legal Hold Retention Override Gate",
        "human_approval_review",
        "Gate retention changes and deletion jobs against legal-hold, WORM, governance-mode, compliance-mode, owner, and approver evidence.",
        "Agents must not delete, shorten, or override held data without explicit hold and retention evidence.",
        "LegalHoldRetentionOverrideGateRequest.v1",
        "LegalHoldRetentionOverrideGateReceipt.v1",
        ["local_function", "queue_worker", "durable_workflow", "human_review"],
        ["MCP tool", "HTTP API", "dashboard action", "event trigger"],
        "compare_candidate_action_to_hold_and_retention_policy_then_allow_deny_or_route_review",
        "deny_by_default_when_hold_or_retention_metadata_is_missing",
        ["target_recorded", "hold_status_checked", "retention_mode_checked", "approval_policy_checked", "decision_recorded"],
        "tenant + target_hash + retention_policy_version + hold_manifest_hash",
        "retry_metadata_fetch_not_deletion_or_override",
        "dead_letter_missing_hold_status_or_policy",
        ["bypass_governance_without_receipt", "remove_legal_hold_without_approval", "delete_worm_protected_data"],
        ["tenant", "target_hash", "hold_status", "retention_mode", "policy_version", "decision", "approver_hash"],
        ["OpenHardeningHub", "OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub"],
        50,
        [URLS["aws.s3_object_lock"], URLS["microsoft.purview_retention"], URLS["gdpr.eu_regulation"]],
        "Required safety gate for retention automation.",
    ),
    action(
        "privacy.dlp_classification_batch",
        "DLP Classification Batch",
        "data_validation",
        "Classify datasets, documents, objects, columns, messages, and files for sensitive-data types with policy version, match likelihood, and sample receipts.",
        "Agents need sensitivity labels and classification evidence before deciding where data can move or be exposed.",
        "DLPClassificationBatchRequest.v1",
        "DLPClassificationBatchReceipt.v1",
        ["k8s_job", "queue_worker", "cloud_function", "local_job"],
        ["CLI", "MCP tool", "HTTP API", "schedule"],
        "scan_assets_with_versioned_detectors_and_write_classification_manifest",
        "route_high_risk_or_low_confidence_matches_to_human_review",
        ["asset_manifest_present", "detector_version_present", "match_count_recorded", "likelihood_recorded", "classification_manifest_hash_present"],
        "asset_manifest_hash + detector_version + scan_window",
        "retry_scan_shards_with_same_manifest_id",
        "dead_letter_unsupported_asset_type_or_detector_failure",
        ["publish_sensitive_samples_without_policy", "label_without_detector_version", "ignore_low_confidence_review"],
        ["asset_manifest_hash", "detector_version", "asset_count", "match_count", "high_risk_count", "manifest_hash", "review_count"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenHardeningHub", "OpenStateHub"],
        50,
        DLP + GOVERNANCE,
        "One of the clearest privacy K8s worker candidates.",
    ),
    action(
        "privacy.pii_redaction_transform_receipt",
        "PII Redaction Transform Receipt",
        "document_conversion",
        "Apply redaction, masking, pseudonymization, or de-identification transforms with detector version, transform policy, before/after hashes, and review status.",
        "Agents need a reusable transform worker that reduces data exposure without leaking source PII.",
        "PIIRedactionTransformRequest.v1",
        "PIIRedactionTransformReceipt.v1",
        ["local_job", "k8s_job", "cloud_function", "queue_worker"],
        ["CLI", "MCP tool", "HTTP API", "SDK"],
        "apply_versioned_detection_and_transform_policy_then_hash_output_without_logging_raw_sensitive_values",
        "route_low_confidence_or_high_impact_transforms_to_review",
        ["input_hash_present", "detector_version_present", "transform_policy_present", "output_hash_present", "raw_pii_not_logged"],
        "input_hash + detector_version + transform_policy_version",
        "retry_transform_from_source_handle_with_same_policy",
        "dead_letter_missing_source_handle_or_transform_policy",
        ["log_raw_pii", "redact_without_policy_version", "claim_anonymization_without_risk_check"],
        ["input_hash", "output_hash", "detector_version", "transform_policy", "redaction_count", "review_status", "runtime_class"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenToolsHub", "OpenVerificationHub"],
        50,
        [URLS["google.sdp_deidentify"], URLS["microsoft.presidio"], URLS["microsoft.purview_dlp"]],
        "Fast local/K8s demo candidate and production privacy primitive.",
    ),
    action(
        "privacy.sensitive_data_discovery_snapshot",
        "Sensitive Data Discovery Snapshot",
        "context_freshness",
        "Snapshot sensitive-data discovery results across buckets, warehouses, tables, columns, files, and repositories with risk, owner, and freshness receipts.",
        "Agents need current sensitive-data maps before routing data, creating datasets, or approving external transfers.",
        "SensitiveDataDiscoverySnapshotRequest.v1",
        "SensitiveDataDiscoverySnapshotReceipt.v1",
        ["cron_worker", "k8s_job", "cloud_function", "queue_worker"],
        ["schedule", "MCP tool", "HTTP API", "CLI"],
        "collect_discovery_profiles_and_classification_metadata_then_hash_risk_manifest",
        "route_unknown_owner_or_stale_scan_to_remediation_review",
        ["asset_count_recorded", "sensitivity_summary_present", "owner_gap_count_recorded", "freshness_recorded", "manifest_hash_present"],
        "tenant + discovery_scope + scan_window + detector_version",
        "retry_read_only_discovery_metadata_fetch",
        "dead_letter_missing_discovery_source_or_schema_unknown",
        ["expose_sensitive_samples_without_policy", "ignore_stale_scan", "publish_unowned_high_risk_asset"],
        ["tenant", "discovery_scope", "asset_count", "high_risk_count", "owner_gap_count", "freshness_status", "manifest_hash"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"],
        49,
        DLP + GOVERNANCE,
        "Reusable risk inventory for privacy and data-governance flywheels.",
    ),
    action(
        "privacy.data_residency_region_policy_check",
        "Data Residency Region Policy Check",
        "security_compliance",
        "Check dataset, bucket, warehouse, key, processing, and transfer-region metadata against residency and jurisdiction policy before copy or processing.",
        "Agents need region and residency receipts before moving or processing personal or regulated data.",
        "DataResidencyRegionPolicyCheckRequest.v1",
        "DataResidencyRegionPolicyCheckReceipt.v1",
        ["local_function", "cloud_function", "k8s_job", "edge_function"],
        ["HTTP API", "MCP tool", "SDK", "event trigger"],
        "compare_asset_region_processing_region_and_policy_jurisdiction_then_allow_deny_or_review",
        "deny_or_route_to_privacy_review_when_region_metadata_is_missing",
        ["asset_region_present", "processing_region_present", "jurisdiction_policy_present", "decision_recorded", "transfer_status_recorded"],
        "asset_hash + processing_region + jurisdiction_policy_version",
        "retry_metadata_lookup_not_copy_or_transfer",
        "dead_letter_missing_region_or_policy",
        ["copy_data_before_region_check", "ignore_processing_location", "invent_jurisdiction_policy"],
        ["asset_hash", "asset_region", "processing_region", "jurisdiction", "policy_version", "decision", "review_required"],
        ["OpenHardeningHub", "OpenVerificationHub", "OpenReceiptHub", "OpenStateHub"],
        48,
        [URLS["gdpr.eu_regulation"], URLS["bigquery.table_expiration"], URLS["google.sensitive_data_protection"]],
        "Practical preflight for cloud data movement and agent workflows.",
    ),
    action(
        "privacy.cross_border_transfer_assessment_pack",
        "Cross-Border Transfer Assessment Pack",
        "human_approval_review",
        "Prepare transfer-assessment packets with source, destination, data categories, safeguards, recipient, purpose, legal basis, risk, and approval receipts.",
        "Agents should prepare cross-border transfer evidence and wait for privacy/legal approval rather than moving data directly.",
        "CrossBorderTransferAssessmentPackRequest.v1",
        "CrossBorderTransferAssessmentPackReceipt.v1",
        ["durable_workflow", "queue_worker", "human_review", "k8s_job"],
        ["dashboard action", "MCP tool", "HTTP API", "CLI"],
        "collect_transfer_context_data_categories_safeguards_and_risk_then_route_approval",
        "block_transfer_until_approval_and_safeguard_evidence_exist",
        ["source_destination_recorded", "data_categories_recorded", "safeguards_recorded", "purpose_recorded", "approval_route_recorded"],
        "tenant + transfer_hash + policy_version + request_id",
        "retry_evidence_collection_not_data_transfer",
        "dead_letter_missing_destination_safeguard_or_approver",
        ["transfer_data_without_assessment", "omit_data_category_or_recipient", "treat_assessment_as_legal_advice"],
        ["tenant", "transfer_hash", "source_region", "destination_region", "data_category_count", "safeguard_status", "approval_status"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"],
        48,
        [URLS["gdpr.eu_regulation"], URLS["nist.privacy_framework"], URLS["google.sensitive_data_protection"]],
        "Evidence packet only; not legal advice or autonomous approval.",
    ),
    action(
        "privacy.vendor_subprocessor_change_monitor",
        "Vendor Subprocessor Change Monitor",
        "context_freshness",
        "Monitor vendor, subprocessor, destination, data category, region, and privacy notice changes with diff and stakeholder alert receipts.",
        "Agents need vendor-change evidence before updating privacy inventories or routing transfer reviews.",
        "VendorSubprocessorChangeMonitorRequest.v1",
        "VendorSubprocessorChangeMonitorReceipt.v1",
        ["cron_worker", "browser_worker", "queue_worker", "cloud_function"],
        ["schedule", "MCP tool", "HTTP API", "dashboard action"],
        "snapshot_vendor_pages_or_records_compute_diff_and_route_material_changes",
        "route_unstructured_or_ambiguous_changes_to_privacy_review",
        ["source_url_or_record_present", "diff_hash_present", "data_category_or_region_change_recorded", "owner_route_recorded"],
        "vendor + source_url + snapshot_date",
        "retry_snapshot_fetch_with_etag_or_hash",
        "dead_letter_fetch_failure_or_diff_parse_error",
        ["scrape_private_vendor_portals", "treat_marketing_page_as_contract", "auto_approve_new_subprocessor"],
        ["vendor", "source_url", "previous_hash", "current_hash", "change_type", "owner_route", "review_required"],
        ["OpenContextHub", "OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub"],
        47,
        PRIVACY_LAW + [URLS["nist.privacy_framework"]],
        "Useful for public-page monitoring and privacy inventory updates.",
    ),
    action(
        "privacy.breach_incident_notification_clock",
        "Breach Incident Notification Clock",
        "notification_alerting",
        "Start and track privacy/security incident notification clocks with discovery time, data categories, jurisdiction, affected subjects, owner, and decision receipts.",
        "Agents need a clock and evidence packet before drafting notifications or escalating privacy incidents.",
        "BreachIncidentNotificationClockRequest.v1",
        "BreachIncidentNotificationClockReceipt.v1",
        ["queue_worker", "durable_workflow", "cloud_function", "human_review"],
        ["event trigger", "dashboard action", "MCP tool", "HTTP API"],
        "classify_incident_privacy_scope_jurisdiction_and_deadline_clock_then_route_owner",
        "route_uncertain_or_material_incidents_to_privacy_and_security_review",
        ["incident_id_present", "discovery_time_recorded", "data_category_recorded", "jurisdiction_recorded", "deadline_clock_recorded"],
        "tenant + incident_id + notification_policy_version",
        "retry_alert_and_case_update_not_notification_send",
        "dead_letter_missing_incident_or_jurisdiction_policy",
        ["send_notification_without_review", "ignore_discovery_time", "hide_affected_data_categories"],
        ["tenant", "incident_id", "discovery_time", "data_category_count", "jurisdiction", "deadline_at", "owner_route"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub", "OpenStateHub"],
        48,
        [URLS["gdpr.eu_regulation"], URLS["microsoft.purview_dlp"], URLS["nist.privacy_framework"]],
        "Privacy incident workflow primitive with explicit human review boundary.",
    ),
    action(
        "privacy.privacy_notice_change_diff",
        "Privacy Notice Change Diff",
        "web_extraction",
        "Snapshot privacy notices, cookie policies, data-processing terms, and subprocessor pages with diff, date, source URL, and review routing receipts.",
        "Agents need a traceable diff before claiming that a public privacy notice changed.",
        "PrivacyNoticeChangeDiffRequest.v1",
        "PrivacyNoticeChangeDiffReceipt.v1",
        ["browser_worker", "cron_worker", "local_job", "queue_worker"],
        ["schedule", "MCP tool", "CLI", "dashboard action"],
        "fetch_or_render_notice_page_extract_text_compute_diff_and_hash_snapshot",
        "route_material_or_unparseable_diff_to_privacy_review",
        ["source_url_present", "snapshot_hash_present", "diff_hash_present", "materiality_rule_checked", "review_route_recorded"],
        "source_url + snapshot_date + language_or_region",
        "retry_fetch_or_render_with_same_profile",
        "dead_letter_unreachable_notice_or_unparseable_content",
        ["bypass_login_or_private_pages", "rewrite_notice_text", "treat_diff_as_legal_analysis"],
        ["source_url", "previous_hash", "current_hash", "diff_hash", "materiality_status", "language", "review_route"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub"],
        47,
        PRIVACY_LAW + [URLS["gpc.spec"]],
        "Pairs with public-page crawlers and source-handle receipts.",
    ),
    action(
        "privacy.data_lineage_privacy_impact_pack",
        "Data Lineage Privacy Impact Pack",
        "context_verification",
        "Combine lineage, sensitivity tags, owners, purposes, regions, downstream systems, and processing activities into a privacy-impact packet.",
        "Agents need lineage-aware privacy evidence before approving dataset use, model training, export, or retention changes.",
        "DataLineagePrivacyImpactPackRequest.v1",
        "DataLineagePrivacyImpactPackReceipt.v1",
        ["k8s_job", "queue_worker", "cloud_function", "durable_workflow"],
        ["MCP tool", "HTTP API", "CLI", "dashboard action"],
        "join_lineage_sensitivity_purpose_owner_and_region_manifests_then_score_impact",
        "route_missing_lineage_or_high_risk_downstream_use_to_review",
        ["lineage_manifest_present", "sensitivity_tags_present", "purpose_recorded", "downstream_count_recorded", "impact_score_recorded"],
        "dataset_hash + lineage_manifest_hash + sensitivity_manifest_hash + purpose_version",
        "retry_read_only_metadata_joins",
        "dead_letter_missing_lineage_or_sensitivity_manifest",
        ["approve_use_without_lineage", "ignore_downstream_sensitive_systems", "publish_subject_level_data"],
        ["dataset_hash", "lineage_hash", "sensitivity_hash", "downstream_count", "region_count", "impact_score", "review_required"],
        ["OpenReconciliationHub", "OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub"],
        49,
        GOVERNANCE + DLP,
        "Strong Teleon bridge between data engineering and privacy governance.",
    ),
    action(
        "privacy.dataset_access_purpose_check",
        "Dataset Access Purpose Check",
        "security_compliance",
        "Check requested dataset access against declared purpose, sensitivity classification, subject consent, role, region, and retention policy before release.",
        "Agents need a purpose-bound access gate before granting dataset, warehouse, export, or analysis access.",
        "DatasetAccessPurposeCheckRequest.v1",
        "DatasetAccessPurposeCheckReceipt.v1",
        ["local_function", "cloud_function", "k8s_job", "edge_function"],
        ["HTTP API", "MCP tool", "SDK", "dashboard action"],
        "evaluate_dataset_request_against_purpose_sensitivity_consent_role_region_and_retention_policy",
        "deny_or_route_review_when_purpose_or_classification_is_missing",
        ["dataset_hash_present", "purpose_recorded", "sensitivity_class_present", "consent_state_checked", "decision_recorded"],
        "tenant + requester_hash + dataset_hash + purpose + policy_version",
        "retry_metadata_fetch_not_access_grant",
        "dead_letter_missing_policy_or_classification",
        ["grant_access_without_purpose", "ignore_consent_or_region_policy", "invent_sensitivity_class"],
        ["tenant", "requester_hash", "dataset_hash", "purpose", "sensitivity_class", "policy_version", "decision"],
        ["OpenHardeningHub", "OpenVerificationHub", "OpenReceiptHub", "OpenStateHub"],
        50,
        GOVERNANCE + CONSENT + [URLS["snowflake.column_security"]],
        "Direct CapabilityTask for agentic analytics and data workflows.",
    ),
    action(
        "privacy.training_data_privacy_filter",
        "Training Data Privacy Filter",
        "ai_agent_platforms",
        "Filter candidate training/eval data by consent, source license, sensitivity, retention, deletion requests, region policy, and de-identification status.",
        "Agents building datasets need a reusable privacy gate before sending data into model training, evaluation, or fine-tuning workflows.",
        "TrainingDataPrivacyFilterRequest.v1",
        "TrainingDataPrivacyFilterReceipt.v1",
        ["k8s_job", "queue_worker", "local_job", "durable_workflow"],
        ["CLI", "MCP tool", "HTTP API", "event trigger"],
        "evaluate_dataset_manifest_against_privacy_consent_sensitivity_retention_and_region_policy",
        "exclude_or_route_review_for_missing_consent_sensitive_or_unlicensed_records",
        ["dataset_manifest_present", "consent_policy_checked", "sensitivity_checked", "retention_exclusion_checked", "output_manifest_hash_present"],
        "input_manifest_hash + privacy_policy_version + detector_version",
        "retry_manifest_filtering_deterministically",
        "dead_letter_missing_manifest_or_policy",
        ["train_on_unverified_personal_data", "ignore_deletion_requests", "export_sensitive_samples_without_deidentification"],
        ["input_manifest_hash", "output_manifest_hash", "excluded_count", "sensitive_count", "consent_gap_count", "policy_version", "review_count"],
        ["OpenHardeningHub", "OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub"],
        49,
        DLP + PRIVACY_LAW + GOVERNANCE,
        "Important for AI-agent and model-eval platforms using real user data.",
    ),
    action(
        "privacy.dlp_alert_triage_route",
        "DLP Alert Triage Route",
        "notification_alerting",
        "Route DLP alerts with policy, matched sensitive type, activity, location, user, asset, severity, override, and remediation receipts.",
        "Agents need alert triage evidence before blocking, notifying, quarantining, or escalating sensitive-data events.",
        "DLPAlertTriageRouteRequest.v1",
        "DLPAlertTriageRouteReceipt.v1",
        ["queue_worker", "cloud_function", "durable_workflow", "human_review"],
        ["event trigger", "webhook", "MCP tool", "dashboard action"],
        "normalize_dlp_alert_context_and_route_by_policy_severity_and_remediation_playbook",
        "route_high_severity_or_user_override_events_to_human_review",
        ["alert_id_present", "policy_id_recorded", "sensitive_type_recorded", "activity_recorded", "severity_recorded", "route_recorded"],
        "provider + alert_id + policy_id",
        "retry_alert_metadata_fetch_or_ticket_delivery",
        "dead_letter_unknown_policy_or_missing_asset_context",
        ["drop_dlp_alert_without_receipt", "publish_sensitive_context_without_policy", "auto_quarantine_without_review_policy"],
        ["provider", "alert_id", "policy_id", "sensitive_type", "activity", "severity", "route"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub", "OpenStateHub"],
        48,
        [URLS["microsoft.purview_dlp"], URLS["google.sensitive_data_protection"], URLS["aws.macie"]],
        "Turns DLP detections into governed operational work.",
    ),
]


QUARANTINE = [
    {
        "item": "privacy-rights fulfillment or DSAR export without requester verification, source inventory, redaction policy, and custody manifest",
        "url": "https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/right-of-access/",
        "reason": "Access exports can disclose personal data to the wrong person or include other subjects' data without verification and redaction controls.",
        "risk": "privacy",
        "safe_alternative": "Use DSAR identity verification and access export pack workers with source inventories, redaction policy, manifest hashes, and human review.",
    },
    {
        "item": "automated deletion, retention shortening, or erasure execution without retention exception, legal hold, dependency, and approval evidence",
        "url": "https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html",
        "reason": "Deletion can violate legal holds, regulatory retention, business dependencies, or audit requirements.",
        "risk": "destructive",
        "safe_alternative": "Run erasure impact review, retention policy snapshot, legal-hold gate, and dry-run deletion receipt before any destructive action.",
    },
    {
        "item": "consent, GPC, opt-out, or tag firing workflow that infers permission from silence or ignores valid opt-out/preference signals",
        "url": "https://w3c.github.io/gpc/",
        "reason": "Tracking, sale, sharing, analytics, and advertising destinations require explicit purpose and preference evidence.",
        "risk": "privacy",
        "safe_alternative": "Normalize consent receipts and route browser/tag actions through GPC and consent-mode enforcement gates.",
    },
    {
        "item": "DLP, redaction, anonymization, or de-identification pipeline that logs raw sensitive values or claims anonymization without detector and transform receipts",
        "url": "https://cloud.google.com/sensitive-data-protection/docs/deidentify-sensitive-data",
        "reason": "Sensitive-data transforms can leak source values or create false privacy guarantees without versioned detection, transform, and output evidence.",
        "risk": "secret_leak",
        "safe_alternative": "Use detector-versioned classification and PII redaction transform receipts that store hashes and counts, not raw sensitive values.",
    },
    {
        "item": "cross-border transfer, dataset release, or model-training dataset creation without purpose, sensitivity, consent, region, retention, and lineage checks",
        "url": "https://eur-lex.europa.eu/eli/reg/2016/679/oj",
        "reason": "Data movement and model training can multiply privacy risk across jurisdictions, processors, downstream systems, and retention scopes.",
        "risk": "privacy",
        "safe_alternative": "Use dataset purpose checks, cross-border transfer assessment packs, training-data privacy filters, and lineage privacy impact packets.",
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
    marker = "## Batch 15 - Privacy, data governance, retention, DLP, consent, and cross-border sources"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(
            text.rstrip()
            + f"\n\n{marker}\n\n"
            + "Official and primary sources used for privacy-rights, consent, GPC, sensitive-data discovery, DLP, redaction, retention, legal hold, classification, lineage, and data-governance worker patterns.\n\n"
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
        "consent preference receipt",
        "GPC signal enforcement gate",
        "consent mode signal gateway",
        "cookie banner audit snapshot",
        "data subject request intake",
        "DSAR identity verification pack",
        "data subject access export pack",
        "erasure request impact review",
        "rectification request reconcile",
        "processing activity record snapshot",
        "data retention policy snapshot",
        "retention deletion job receipt",
        "legal hold retention override gate",
        "DLP classification batch",
        "PII redaction transform receipt",
        "sensitive data discovery snapshot",
        "data residency region policy check",
        "cross-border transfer assessment pack",
        "vendor subprocessor change monitor",
        "breach incident notification clock",
        "privacy notice change diff",
        "data lineage privacy impact pack",
        "dataset access purpose check",
        "training data privacy filter",
        "DLP alert triage route",
    ]
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(
        ROOT / "catalog" / "workflow-patterns.json",
        "common-capability-actions.workflow_patterns.v1",
        "patterns",
        [
            "privacy rights request fulfillment workflow",
            "consent preference propagation workflow",
            "retention deletion dry-run workflow",
            "DLP alert triage workflow",
            "cross-border transfer assessment workflow",
            "training data privacy filtering workflow",
            "legal hold override review workflow",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "cloud-function-patterns.json",
        "common-capability-actions.cloud_function_patterns.v1",
        "patterns",
        [
            "consent preference webhook endpoint",
            "GPC edge enforcement endpoint",
            "DLP alert receiver endpoint",
            "privacy rights intake endpoint",
            "dataset purpose-check endpoint",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "k8s-worker-patterns.json",
        "common-capability-actions.k8s_worker_patterns.v1",
        "patterns",
        [
            "DLP classification batch job",
            "PII redaction transform job",
            "retention deletion dry-run job",
            "sensitive data discovery snapshot job",
            "training data privacy filter job",
        ],
    )
    write_json(
        ROOT / "catalog" / "privacy-governance-patterns.json",
        {
            "schema": "common-capability-actions.privacy_governance_patterns.v1",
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


def write_privacy_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{a['action_id']}` ({a['teleon_fit_score']}/50): {a['one_liner']}" for a in ACTIONS)
    top_lines = "\n".join(f"- `{a['action_id']}` - {a['display_name']}" for a in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "privacy-data-governance-worker-actions.md").write_text(
        f"""# Privacy, Data Governance, Retention, DLP, Consent, And Cross-Border Worker Actions

Batch completed: `{NOW}`

This slice catalogs consent receipts, GPC enforcement, consent mode gateways,
cookie banner audits, privacy-rights request workflows, DSAR verification and
exports, erasure reviews, retention and legal-hold gates, DLP classification,
PII redaction, sensitive-data discovery, data residency checks, transfer
assessment packs, privacy notice diffs, lineage privacy impact packets,
dataset purpose gates, and training-data privacy filters.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Privacy actions are high-fit CapabilityTasks because they need stable
  contracts, source-backed receipts, policy versions, human approval gates, and
  deterministic denial paths.
- Consent, GPC, opt-out, dataset access, and training-data use should be gates
  that agents call, not assumptions inside prompts.
- Deletion, retention, legal holds, cross-border transfers, and DSAR exports
  are proposal-first workflows where evidence packets should precede any real
  data movement or destructive action.
- DLP classification and redaction should record detector versions, transform
  policies, hashes, counts, and review decisions while avoiding raw sensitive
  value logging.

## Honest Gaps

- No cloud provider, identity provider, warehouse, browser, DLP engine,
  consent platform, privacy platform, K8s cluster, paid API, or legal system was
  called.
- No user data, personal data, cookie preference, consent state, DSAR case,
  dataset, retention policy, legal hold, object, file, model-training dataset,
  or privacy notice was created, modified, transferred, exported, deleted, or
  redacted.
- Legal and regulatory sources were used as public context for candidate
  capability design, not as legal advice or proof of compliance.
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

Current status: fifteen bounded research batches complete.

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

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

The strongest Teleon candidates now include dataset access purpose checks, DLP
classification batches, PII redaction transform receipts, retention deletion
job receipts, legal-hold retention gates, erasure impact reviews, consent
preference receipts, DSAR intake and export packs, permission decision receipts,
JWT claim validation, OAuth callback verification, SCIM user provisioning,
tenant boundary access checks, policy-as-code eval gates, billing webhook
verification, subscription lifecycle sync, entitlement access reconciliation,
usage meter event ingest, feature flag evaluation receipts, browser render
snapshots, lineage event capture, artifact attestation verification, MCP tool
visibility policy, structured-output validation, stable vector upserts, and
source-handle checks.

Strategic finding:

Privacy and data governance are a natural Teleon layer because the system needs
evidence before action: consent before tracking, purpose before dataset access,
classification before movement, retention and legal-hold checks before
deletion, verification before DSAR export, and approval before cross-border
transfer or training-data use. Agents should receive compact decisions and
receipts rather than raw personal data or vague compliance summaries.

No packages were installed. No browsers, crawlers, containers, cloud resources,
secrets, paid APIs, DLP engines, consent platforms, warehouses, legal systems,
privacy platforms, K8s clusters, or untrusted code were used by this batch.
"""
    )


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state["current_slice"] = "privacy, data governance, retention, DLP, consent enforcement, and cross-border data worker actions"
    state["last_batch_completed_at"] = NOW
    state["last_updated"] = NOW
    state["current_batch"] = 15
    state["capability_action_count"] = len(actions)
    state["source_count"] = source_count
    state["quarantine_count"] = quarantine_count
    state["next_slice"] = "observability, SRE automation, cost controls, capacity planning, reliability scoring, and runtime optimization worker actions"
    state["batch_15"] = {
        "slice": "privacy, data governance, retention, DLP, consent enforcement, and cross-border data worker actions",
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": "reports/privacy-data-governance-worker-actions.md",
        "source_focus": [
            "GDPR, CCPA, ICO right-of-access guidance, and NIST Privacy Framework",
            "Global Privacy Control, Google consent mode, and IAB Europe TCF",
            "Google Sensitive Data Protection, Amazon Macie, Microsoft Purview DLP, and Presidio",
            "S3 lifecycle, S3 Object Lock, BigQuery table expiration, and Microsoft Purview retention",
            "OpenMetadata classification, DataHub tags, OpenLineage, AWS Config rules, and Snowflake column-level security",
        ],
    }
    state["last_batch"] = {
        "batch": 15,
        "completed_at": NOW,
        "slice": state["batch_15"]["slice"],
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": state["batch_15"]["primary_report"],
        "source_focus": state["batch_15"]["source_focus"],
    }
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 15 - Privacy, data governance, retention, DLP, consent, and cross-border worker actions"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(
            text.rstrip()
            + f"""

{marker}

Completed: `{NOW}`

Research slice: privacy, data governance, retention, DLP, consent enforcement,
and cross-border data worker actions.

New actions added: {len(ACTIONS)}.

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

Quarantine items added: {len(QUARANTINE)}.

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

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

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
"""
        )

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 15" not in status_text:
        status_path.write_text(
            status_text.rstrip()
            + f"""

## Batch 15

Completed privacy, data governance, retention, DLP, consent enforcement, and
cross-border data worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/privacy-data-governance-worker-actions.md
```

New high-fit privacy/data-governance candidates:

- `privacy.consent_preference_receipt`
- `privacy.data_subject_request_intake`
- `privacy.erasure_request_impact_review`
- `privacy.retention_deletion_job_receipt`
- `privacy.legal_hold_retention_override_gate`
- `privacy.dlp_classification_batch`
- `privacy.pii_redaction_transform_receipt`
- `privacy.dataset_access_purpose_check`
- `privacy.gpc_signal_enforcement_gate`
- `privacy.training_data_privacy_filter`

Next recommended slice:

```text
observability, SRE automation, cost controls, capacity planning, reliability
scoring, and runtime optimization worker actions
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
    write_privacy_report()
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
                "batch": 15,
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
