#!/usr/bin/env python3
"""Append Batch 18 data protection, secrets, certificates, KMS, policy, and SecOps actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T20:14:19Z"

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
    ("vault.pki_engine", "PKI secrets engine", "https://developer.hashicorp.com/vault/docs/secrets/pki", "HashiCorp Vault", "Official Vault PKI secrets engine documentation for certificates, issuers, roles, revocation, and CRLs."),
    ("vault.kv_v2", "KV secrets engine - version 2", "https://developer.hashicorp.com/vault/docs/secrets/kv/kv-v2", "HashiCorp Vault", "Official Vault KV v2 documentation for versioned key-value secrets, metadata, and delete/destroy behavior."),
    ("vault.database_secrets", "Database secrets engine", "https://developer.hashicorp.com/vault/docs/secrets/databases", "HashiCorp Vault", "Official Vault database secrets engine documentation for dynamic database credentials and leases."),
    ("aws.secretsmanager_rotation", "Rotate AWS Secrets Manager secrets", "https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html", "AWS", "Official AWS Secrets Manager rotation documentation for managed rotation, external managed rotation, and Lambda rotation."),
    ("aws.kms_overview", "AWS Key Management Service", "https://docs.aws.amazon.com/kms/latest/developerguide/overview.html", "AWS", "Official AWS KMS overview for creating, controlling, encrypting, signing, and policy-managing KMS keys."),
    ("aws.kms_key_rotation", "Rotating AWS KMS keys", "https://docs.aws.amazon.com/kms/latest/developerguide/rotating-keys.html", "AWS", "Official AWS KMS key-rotation documentation for automatic and on-demand rotation patterns."),
    ("aws.acm_overview", "What is AWS Certificate Manager?", "https://docs.aws.amazon.com/acm/latest/userguide/acm-overview.html", "AWS", "Official AWS ACM documentation for creating, storing, renewing, importing, and regional use of SSL/TLS certificates."),
    ("google.secret_manager", "Secret Manager documentation", "https://docs.cloud.google.com/secret-manager/docs", "Google Cloud", "Official Google Secret Manager documentation for storing, managing, accessing, and auditing secrets."),
    ("google.cloud_kms", "Cloud Key Management Service documentation", "https://docs.cloud.google.com/kms/docs", "Google Cloud", "Official Google Cloud KMS documentation for cryptographic keys, key rings, protection levels, and encryption operations."),
    ("azure.key_vault_overview", "Azure Key Vault overview", "https://learn.microsoft.com/en-us/azure/key-vault/general/overview", "Microsoft", "Official Azure Key Vault overview for keys, secrets, certificates, and managed HSM concepts."),
    ("azure.key_vault_secrets", "Azure Key Vault secrets", "https://learn.microsoft.com/en-us/azure/key-vault/secrets/overview", "Microsoft", "Official Azure Key Vault secrets documentation for securely storing and controlling access to secrets."),
    ("cert_manager.certificate", "Certificate resource", "https://cert-manager.io/docs/usage/certificate/", "cert-manager", "Official cert-manager Certificate resource documentation for issuers, renewal, private keys, usages, and target Secrets."),
    ("letsencrypt.client_options", "ACME Client Implementations", "https://letsencrypt.org/docs/client-options/", "Let's Encrypt", "Official Let's Encrypt ACME client documentation and certificate automation context."),
    ("spiffe.overview", "SPIFFE Overview", "https://spiffe.io/docs/latest/spiffe-about/overview/", "SPIFFE", "Official SPIFFE overview for workload identity and workload API concepts."),
    ("spire.concepts", "SPIRE Concepts", "https://spiffe.io/docs/latest/spire-about/spire-concepts/", "SPIRE", "Official SPIRE concepts documentation for server, agent, registration entries, workload attestation, and SVID issuance."),
    ("kyverno.cluster_policy", "Kyverno ClusterPolicy", "https://kyverno.io/docs/policy-types/cluster-policy/", "Kyverno", "Official Kyverno ClusterPolicy documentation for Kubernetes-native policy as code, validation, mutation, generation, cleanup, image verification, reports, and exceptions."),
    ("gatekeeper.constraint_templates", "Constraint Templates", "https://open-policy-agent.github.io/gatekeeper/website/docs/constrainttemplates/", "Gatekeeper", "Official Gatekeeper ConstraintTemplate documentation for Rego/CEL policy templates, schema requirements, and constraints."),
    ("kubernetes.validating_admission_policy", "Validating Admission Policy", "https://kubernetes.io/docs/reference/access-authn-authz/validating-admission-policy/", "Kubernetes", "Official Kubernetes ValidatingAdmissionPolicy documentation for CEL-based admission validation."),
    ("falco.docs", "Falco documentation", "https://falco.org/docs/", "Falco", "Official Falco documentation for runtime threat detection and event-driven security alerting."),
    ("github.secret_scanning_manage_alerts", "Manage secret scanning alerts", "https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-secret-scanning-alerts", "GitHub", "Official GitHub documentation for managing secret scanning alerts."),
    ("owasp.secrets_management", "Secrets Management Cheat Sheet", "https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html", "OWASP", "OWASP guidance for secrets lifecycle, storage, access, rotation, auditing, and incident handling."),
    ("nist.sp800_63b", "NIST SP 800-63B", "https://pages.nist.gov/800-63-4/sp800-63b.html", "NIST", "NIST digital authentication guidance covering authenticators, secrets, AALs, session management, and authenticator lifecycle events."),
    ("sigstore.cosign_signing", "Cosign signing overview", "https://docs.sigstore.dev/cosign/signing/overview/", "Sigstore", "Official Sigstore cosign signing overview for keyless signing, OIDC identity, Fulcio certificates, Rekor transparency, and root of trust."),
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
SECRETS = [URLS["aws.secretsmanager_rotation"], URLS["google.secret_manager"], URLS["azure.key_vault_secrets"], URLS["vault.kv_v2"], URLS["owasp.secrets_management"]]
KMS = [URLS["aws.kms_overview"], URLS["aws.kms_key_rotation"], URLS["google.cloud_kms"], URLS["azure.key_vault_overview"]]
CERTS = [URLS["cert_manager.certificate"], URLS["aws.acm_overview"], URLS["letsencrypt.client_options"], URLS["vault.pki_engine"]]
IDENTITY = [URLS["spiffe.overview"], URLS["spire.concepts"], URLS["nist.sp800_63b"]]
POLICY = [URLS["kyverno.cluster_policy"], URLS["gatekeeper.constraint_templates"], URLS["kubernetes.validating_admission_policy"], URLS["sigstore.cosign_signing"]]
SECOPS = [URLS["falco.docs"], URLS["github.secret_scanning_manage_alerts"], URLS["owasp.secrets_management"]]


def contract(action_id: str, suffix: str) -> str:
    words = re.split(r"[._-]+", action_id)
    return "".join(word.capitalize() for word in words) + suffix + ".v1"


def action(
    action_id: str,
    display_name: str,
    category: str,
    one_liner: str,
    problem: str,
    runtime_classes: list[str],
    interfaces: list[str],
    success: list[str],
    forbidden: list[str],
    receipt_fields: list[str],
    openhubs: list[str],
    total_score: int,
    sources: list[str],
    deterministic: str,
    fallback: str,
    idempotency: str,
    retry: str = "retry_read_only_evidence_collection_with_same_request_id",
    dlq: str = "dead_letter_missing_source_owner_policy_or_manifest",
    implementations: list[str] | None = None,
    notes: str = "",
) -> dict[str, object]:
    return {
        "action_id": action_id,
        "display_name": display_name,
        "category": category,
        "one_liner": one_liner,
        "common_current_implementations": implementations or ["cloud_function", "queue_worker", "k8s_job"],
        "agent_problem_it_solves": problem,
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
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
        "dataprotection.encryption_key_inventory_snapshot",
        "Encryption Key Inventory Snapshot",
        "context_freshness",
        "Snapshot KMS/key-vault keys, aliases, regions, owners, rotation status, protection level, usage, and policy handles.",
        "Agents need key inventory evidence before changing encryption, retention, access, or workload placement.",
        ["cron_worker", "cloud_function", "k8s_job", "local_function"],
        ["schedule", "MCP tool", "HTTP API", "CLI"],
        ["key_count_recorded", "owner_recorded", "rotation_status_recorded", "policy_handles_present", "manifest_hash_present"],
        ["export_private_key_material", "log_plaintext_key_values", "claim_encryption_coverage_without_inventory"],
        ["scope", "key_count", "owner_gap_count", "rotation_gap_count", "protection_level_summary", "manifest_hash", "snapshot_at"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"],
        50,
        KMS,
        "collect_key_metadata_aliases_rotation_and_policy_handles_then_hash_manifest",
        "route_unowned_or_unrotated_critical_keys_to_security_review",
        "tenant + key_scope + snapshot_window",
    ),
    action(
        "dataprotection.encrypted_resource_coverage_check",
        "Encrypted Resource Coverage Check",
        "security_compliance",
        "Check resources, storage, databases, queues, secrets, and backups for encryption key attachment, owner, exception, and policy evidence.",
        "Agents need encryption-coverage receipts before moving data or approving regulated workloads.",
        ["k8s_job", "cloud_function", "cron_worker", "local_function"],
        ["schedule", "HTTP API", "MCP tool", "CLI"],
        ["asset_manifest_present", "encryption_status_recorded", "key_handle_recorded", "exception_count_recorded", "coverage_summary_present"],
        ["invent_encryption_status", "ignore_unencrypted_high_risk_assets", "publish_raw_sensitive_asset_names"],
        ["scope", "asset_count", "encrypted_count", "unencrypted_count", "exception_count", "coverage_percent", "manifest_hash"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenHardeningHub", "OpenStateHub"],
        50,
        KMS + SECRETS,
        "join_asset_inventory_to_kms_key_and_encryption_policy_metadata",
        "route_unencrypted_or_unowned_assets_to_data_protection_review",
        "tenant + asset_scope + policy_version + snapshot_window",
    ),
    action(
        "dataprotection.kms_key_policy_drift_review",
        "KMS Key Policy Drift Review",
        "security_compliance",
        "Compare KMS/key-vault policy, IAM, grants, access, aliases, and deny/allow changes against a known-good manifest.",
        "Agents need policy-drift packets before granting, revoking, rotating, or using encryption keys.",
        ["cloud_function", "queue_worker", "k8s_job", "human_review"],
        ["event trigger", "MCP tool", "HTTP API", "dashboard action"],
        ["baseline_hash_present", "current_policy_hash_present", "diff_hash_present", "principal_changes_recorded", "decision_recorded"],
        ["auto_apply_key_policy_changes", "ignore_new_cross_account_access", "log_policy_with_sensitive_context"],
        ["key_id_hash", "baseline_hash", "current_hash", "principal_change_count", "grant_change_count", "review_required", "decision"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenReconciliationHub", "OpenHardeningHub"],
        49,
        KMS,
        "diff_current_key_policy_and_grants_against_baseline_manifest",
        "route_broadening_or_cross_account_access_to_security_review",
        "key_id_hash + baseline_hash + current_hash + policy_version",
    ),
    action(
        "dataprotection.kms_key_rotation_readiness",
        "KMS Key Rotation Readiness",
        "human_approval_review",
        "Prepare key-rotation readiness with impacted resources, alias strategy, dependency map, rollback/reencrypt plan, age, and approval evidence.",
        "Agents need a safe rotation packet before changing key versions or crypto dependencies.",
        ["durable_workflow", "cloud_function", "queue_worker", "human_review"],
        ["dashboard action", "MCP tool", "HTTP API", "event trigger"],
        ["key_recorded", "age_recorded", "impacted_resource_count_recorded", "dependency_map_recorded", "approval_status_recorded"],
        ["rotate_without_dependency_map", "disable_old_key_without_reencrypt_plan", "destroy_key_material_without_hold_period"],
        ["key_id_hash", "age_days", "resource_count", "dependency_hash", "rollback_status", "approval_status", "decision"],
        ["OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub"],
        50,
        [URLS["aws.kms_key_rotation"], URLS["google.cloud_kms"], URLS["azure.key_vault_overview"], URLS["owasp.secrets_management"]],
        "join_key_age_policy_usage_and_dependency_context_into_rotation_plan",
        "hold_rotation_when_dependency_or_reencrypt_evidence_is_missing",
        "key_id_hash + rotation_policy_version + dependency_manifest_hash",
    ),
    action(
        "dataprotection.data_key_usage_receipt",
        "Data Key Usage Receipt",
        "context_verification",
        "Record envelope-encryption context, key handle, purpose, caller, asset, algorithm, and audit handle without exposing plaintext data keys.",
        "Agents need cryptographic-use receipts rather than raw key or secret material.",
        ["local_function", "cloud_function", "queue_worker", "k8s_job"],
        ["SDK", "MCP tool", "HTTP API", "event trigger"],
        ["key_handle_present", "purpose_recorded", "algorithm_recorded", "caller_hash_recorded", "plaintext_key_not_logged"],
        ["return_plaintext_key_to_agent", "log_data_key_material", "omit_purpose_or_caller"],
        ["key_id_hash", "asset_hash", "purpose", "algorithm", "caller_hash", "audit_handle", "decision"],
        ["OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub", "OpenEndpointHub"],
        48,
        KMS + [URLS["nist.sp800_63b"]],
        "validate_requested_cryptographic_use_and_emit_non_secret_receipt",
        "deny_or_review_when_purpose_or_key_handle_is_missing",
        "key_id_hash + asset_hash + purpose + request_id",
    ),
    action(
        "secrets.secret_inventory_snapshot",
        "Secret Inventory Snapshot",
        "context_freshness",
        "Snapshot secret handles, managers, owners, consumers, age, rotation policy, last access, labels, and orphaned/unknown secret gaps.",
        "Agents need secret inventory truth without reading or storing secret values.",
        ["cron_worker", "cloud_function", "k8s_job", "local_function"],
        ["schedule", "MCP tool", "HTTP API", "CLI"],
        ["secret_handle_count_recorded", "owner_recorded", "consumer_count_recorded", "rotation_policy_recorded", "no_secret_values_read"],
        ["read_secret_values_for_inventory", "export_plaintext_secret", "hide_orphaned_secrets"],
        ["scope", "secret_count", "owner_gap_count", "orphan_count", "rotation_gap_count", "manifest_hash", "snapshot_at"],
        ["OpenContextHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"],
        50,
        SECRETS,
        "collect_secret_metadata_handles_owners_consumers_and_rotation_policy_only",
        "route_orphan_unowned_or_stale_secrets_to_security_review",
        "tenant + secret_scope + snapshot_window",
    ),
    action(
        "secrets.rotation_readiness_review",
        "Secret Rotation Readiness Review",
        "human_approval_review",
        "Prepare secret rotation with current version metadata, consumers, cutover plan, rollback handle, test status, and owner approval.",
        "Agents need rotation readiness evidence before invalidating credentials used by live services.",
        ["durable_workflow", "queue_worker", "cloud_function", "human_review"],
        ["dashboard action", "MCP tool", "HTTP API", "event trigger"],
        ["secret_handle_recorded", "consumer_manifest_present", "cutover_plan_present", "rollback_handle_present", "approval_status_recorded"],
        ["rotate_without_consumer_map", "read_or_log_secret_value", "invalidate_credentials_without_rollback"],
        ["secret_handle_hash", "consumer_count", "current_version", "cutover_plan_hash", "rollback_status", "approval_status", "decision"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"],
        50,
        SECRETS + [URLS["vault.database_secrets"]],
        "join_secret_metadata_consumer_map_rotation_policy_and_test_evidence",
        "hold_rotation_when_consumer_or_rollback_evidence_is_missing",
        "secret_handle_hash + rotation_policy_version + consumer_manifest_hash",
    ),
    action(
        "secrets.rotation_execution_receipt",
        "Secret Rotation Execution Receipt",
        "workflow_orchestration",
        "Record approved secret rotation stages, version labels, consumer rollout, validation, revocation, rollback status, and audit handles.",
        "Agents need post-rotation receipts to prove the new version works and old credentials are revoked or staged safely.",
        ["durable_workflow", "queue_worker", "cloud_function", "k8s_job"],
        ["event trigger", "MCP tool", "HTTP API", "dashboard action"],
        ["approval_present", "new_version_recorded", "consumer_validation_recorded", "old_version_status_recorded", "audit_handle_present"],
        ["return_secret_value_to_agent", "delete_old_version_before_validation", "skip_consumer_rollout_check"],
        ["secret_handle_hash", "rotation_id", "new_version", "consumer_success_count", "revocation_status", "rollback_status", "receipt_id"],
        ["OpenReceiptHub", "OpenHardeningHub", "OpenStateHub", "OpenVerificationHub"],
        49,
        [URLS["aws.secretsmanager_rotation"], URLS["google.secret_manager"], URLS["vault.database_secrets"], URLS["owasp.secrets_management"]],
        "execute_or_record_preapproved_rotation_stage_transitions_without_exposing_secret_values",
        "pause_or_rollback_when_consumer_validation_fails",
        "secret_handle_hash + rotation_id + stage",
    ),
    action(
        "secrets.lease_renew_revoke_receipt",
        "Secret Lease Renew Revoke Receipt",
        "workflow_orchestration",
        "Record dynamic credential lease issue, renewal, expiration, revocation, consumer, purpose, and audit evidence without exposing the credential.",
        "Agents need lease-state receipts before extending or revoking dynamic credentials.",
        ["queue_worker", "cloud_function", "local_function", "durable_workflow"],
        ["event trigger", "MCP tool", "HTTP API", "SDK"],
        ["lease_handle_present", "ttl_recorded", "consumer_recorded", "purpose_recorded", "decision_recorded"],
        ["log_dynamic_credential", "renew_unknown_consumer", "revoke_without_impact_review"],
        ["lease_id_hash", "consumer_hash", "purpose", "ttl", "operation", "status", "audit_handle"],
        ["OpenStateHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"],
        48,
        [URLS["vault.database_secrets"], URLS["owasp.secrets_management"], URLS["nist.sp800_63b"]],
        "validate_dynamic_credential_lease_context_and_record_renew_or_revoke_decision",
        "route_renewal_or_revocation_when_consumer_or_purpose_is_unknown",
        "lease_id_hash + operation + request_window",
    ),
    action(
        "secrets.k8s_secret_mount_policy_check",
        "K8s Secret Mount Policy Check",
        "security_compliance",
        "Check Kubernetes Secret references, volume/env mounts, namespace boundaries, service accounts, labels, and policy exceptions.",
        "Agents need mount evidence before approving workload manifests that consume secrets.",
        ["k8s_job", "local_function", "cloud_function", "queue_worker"],
        ["CLI", "MCP tool", "HTTP API", "event trigger"],
        ["workload_recorded", "secret_refs_recorded", "namespace_boundary_checked", "service_account_recorded", "policy_decision_recorded"],
        ["print_secret_values", "allow_cross_namespace_secret_mount", "ignore_unapproved_service_account"],
        ["cluster", "namespace", "workload", "secret_ref_count", "service_account", "exception_count", "decision"],
        ["OpenHardeningHub", "OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub"],
        49,
        SECRETS + POLICY,
        "parse_workload_secret_references_and_compare_to_namespace_service_account_policy",
        "deny_or_review_cross_namespace_unowned_or_unapproved_secret_consumption",
        "cluster + namespace + workload + manifest_hash + policy_version",
    ),
    action(
        "secrets.secret_scanning_remediation_pack",
        "Secret Scanning Remediation Pack",
        "security_compliance",
        "Prepare remediation evidence for leaked-secret alerts with provider, location, validity, owner, revocation, rotation, and closure receipts.",
        "Agents need a safe remediation packet before closing alerts or touching credentials.",
        ["queue_worker", "cloud_function", "durable_workflow", "human_review"],
        ["webhook", "event trigger", "MCP tool", "dashboard action"],
        ["alert_id_present", "provider_recorded", "location_recorded", "owner_route_recorded", "revocation_status_recorded", "closure_decision_recorded"],
        ["paste_secret_into_ticket", "close_alert_without_rotation_or_revocation", "validate_secret_by_using_it_against_service"],
        ["provider", "alert_id", "location_hash", "secret_type", "owner_route", "revocation_status", "decision"],
        ["OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub"],
        50,
        SECOPS,
        "normalize_secret_scanning_alert_and_generate_owner_rotation_revocation_workflow",
        "route_high_risk_or_unknown_provider_alerts_to_security_review",
        "provider + alert_id + location_hash",
    ),
    action(
        "secrets.plaintext_secret_exposure_triage",
        "Plaintext Secret Exposure Triage",
        "notification_alerting",
        "Triage suspected plaintext secret exposure with source, scope, secret type, blast radius, revocation route, and evidence handles.",
        "Agents need a no-secret-value triage object for logs, issues, screenshots, traces, and support tickets.",
        ["queue_worker", "cloud_function", "local_function", "human_review"],
        ["event trigger", "MCP tool", "HTTP API", "dashboard action"],
        ["source_handle_present", "secret_value_not_stored", "secret_type_recorded", "blast_radius_recorded", "route_recorded"],
        ["copy_secret_value_to_context", "publish_secret_in_report", "skip_revocation_route"],
        ["source_handle", "secret_type", "location_hash", "blast_radius", "owner_route", "revocation_route", "decision"],
        ["OpenHardeningHub", "OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub"],
        49,
        SECOPS + SECRETS,
        "detect_or_ingest_exposure_metadata_and_redact_secret_values_from_triage_pack",
        "route_uncertain_or_high_blast_radius_exposure_to_security_review",
        "source_handle + location_hash + detection_window",
    ),
    action(
        "certificate.cert_expiry_renewal_snapshot",
        "Certificate Expiry Renewal Snapshot",
        "context_freshness",
        "Snapshot certificates, SANs, issuers, expiry, renewal windows, target secrets, regions, owners, and validation status.",
        "Agents need certificate lifecycle evidence before rotating, renewing, or judging TLS risk.",
        ["cron_worker", "k8s_job", "cloud_function", "local_function"],
        ["schedule", "MCP tool", "HTTP API", "CLI"],
        ["certificate_count_recorded", "expiry_recorded", "issuer_recorded", "renewal_window_recorded", "owner_recorded"],
        ["export_private_key", "ignore_expiring_critical_cert", "renew_without_issuer_policy"],
        ["scope", "certificate_count", "expiring_count", "issuer_count", "owner_gap_count", "manifest_hash", "snapshot_at"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"],
        50,
        CERTS,
        "collect_certificate_metadata_expiry_issuer_renewal_and_owner_state",
        "route_expiring_or_unowned_certificates_to_certificate_review",
        "certificate_scope + snapshot_window",
    ),
    action(
        "certificate.acme_challenge_readiness_check",
        "ACME Challenge Readiness Check",
        "security_compliance",
        "Check ACME issuer, challenge type, DNS/HTTP route, domain ownership, rate-limit risk, and renewal readiness before requesting certificates.",
        "Agents need domain-validation evidence before triggering ACME certificate automation.",
        ["local_function", "cloud_function", "k8s_job", "human_review"],
        ["CLI", "MCP tool", "HTTP API", "dashboard action"],
        ["domain_recorded", "issuer_recorded", "challenge_type_recorded", "route_or_dns_status_recorded", "decision_recorded"],
        ["request_cert_for_unapproved_domain", "leak_dns_provider_credentials", "ignore_rate_limit_or_domain_validation"],
        ["domain_hash", "issuer", "challenge_type", "dns_or_http_status", "rate_limit_status", "approval_status", "decision"],
        ["OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub"],
        48,
        [URLS["letsencrypt.client_options"], URLS["cert_manager.certificate"], URLS["aws.acm_overview"]],
        "validate_issuer_domain_challenge_route_and_approval_context",
        "hold_acme_request_when_domain_or_challenge_evidence_is_missing",
        "domain_hash + issuer + challenge_type + request_window",
    ),
    action(
        "certificate.pki_issuer_policy_review",
        "PKI Issuer Policy Review",
        "security_compliance",
        "Review PKI issuer roles, allowed domains, usages, TTLs, key type, revocation, CRL, and approval evidence.",
        "Agents need issuer-policy packets before creating or changing certificate issuers and roles.",
        ["queue_worker", "k8s_job", "cloud_function", "human_review"],
        ["dashboard action", "MCP tool", "HTTP API", "CLI"],
        ["issuer_recorded", "allowed_domains_recorded", "usage_policy_recorded", "ttl_recorded", "revocation_policy_recorded"],
        ["broaden_issuer_policy_without_review", "issue_ca_cert_without_approval", "omit_revocation_path"],
        ["issuer_hash", "role_count", "allowed_domain_count", "ttl_summary", "revocation_status", "policy_hash", "decision"],
        ["OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub"],
        49,
        [URLS["vault.pki_engine"], URLS["cert_manager.certificate"], URLS["aws.acm_overview"]],
        "diff_pki_issuer_role_policy_against_allowed_certificate_policy",
        "route_ca_broadened_domain_or_long_ttl_changes_to_security_review",
        "issuer_hash + role_policy_hash + policy_version",
    ),
    action(
        "certificate.trust_bundle_distribution_snapshot",
        "Trust Bundle Distribution Snapshot",
        "context_freshness",
        "Snapshot trust bundles, roots/intermediates, distribution targets, workloads, freshness, owners, and mismatch evidence.",
        "Agents need trust-bundle evidence before mTLS, CA rotation, or workload-identity changes.",
        ["cron_worker", "k8s_job", "local_job", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["trust_bundle_recorded", "target_count_recorded", "freshness_recorded", "mismatch_count_recorded", "manifest_hash_present"],
        ["push_trust_root_without_review", "ignore_stale_bundle", "omit_mismatch_status"],
        ["bundle_hash", "target_count", "stale_count", "mismatch_count", "owner_gap_count", "manifest_hash", "snapshot_at"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"],
        48,
        [URLS["spiffe.overview"], URLS["spire.concepts"], URLS["cert_manager.certificate"]],
        "collect_trust_bundle_distribution_targets_and_freshness_state",
        "route_stale_mismatched_or_unowned_trust_bundles_to_review",
        "trust_domain + bundle_hash + snapshot_window",
    ),
    action(
        "certificate.mtls_workload_identity_receipt",
        "mTLS Workload Identity Receipt",
        "context_verification",
        "Record SPIFFE/SPIRE workload identity, SVID, trust domain, attestation source, mTLS peer, and policy decision evidence.",
        "Agents need workload identity receipts instead of reasoning from service names or IP addresses.",
        ["local_function", "k8s_job", "cloud_function", "queue_worker"],
        ["MCP tool", "HTTP API", "SDK", "event trigger"],
        ["workload_id_recorded", "trust_domain_recorded", "attestation_source_recorded", "peer_id_recorded", "decision_recorded"],
        ["trust_ip_address_as_identity", "log_private_key_material", "accept_unknown_trust_domain"],
        ["workload_id", "trust_domain", "peer_id_hash", "attestation_source", "svid_serial_hash", "policy_version", "decision"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenHardeningHub", "OpenEndpointHub"],
        49,
        IDENTITY + CERTS,
        "validate_workload_identity_and_peer_context_against_mtls_policy",
        "deny_or_review_unknown_trust_domain_or_missing_attestation",
        "workload_id + peer_id_hash + trust_domain + policy_version",
    ),
    action(
        "certificate.tls_private_key_reuse_check",
        "TLS Private Key Reuse Check",
        "security_compliance",
        "Detect certificate private-key reuse risk through public-key fingerprints, issuer, SANs, workloads, secret handles, and rotation status.",
        "Agents need key-reuse evidence before approving certificate renewal or migration.",
        ["k8s_job", "cron_worker", "local_function", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["public_key_fingerprint_recorded", "certificate_scope_recorded", "reuse_count_recorded", "secret_handles_recorded", "decision_recorded"],
        ["read_private_key_material", "publish_secret_handle_values", "ignore_cross_domain_key_reuse"],
        ["public_key_fingerprint", "certificate_count", "san_scope_hash", "reuse_count", "rotation_status", "decision", "manifest_hash"],
        ["OpenHardeningHub", "OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub"],
        47,
        CERTS + SECRETS,
        "compare_certificate_public_key_fingerprints_and_secret_handles_without_reading_private_keys",
        "route_cross_domain_or_high_risk_reuse_to_certificate_review",
        "certificate_scope + public_key_fingerprint + snapshot_window",
    ),
    action(
        "policy.admission_policy_bundle_validate",
        "Admission Policy Bundle Validate",
        "security_compliance",
        "Validate Kubernetes admission-policy bundles across CEL, Kyverno, Gatekeeper constraints, match scope, failure mode, and test fixtures.",
        "Agents need policy-bundle validation before enforcing or widening admission controls.",
        ["local_job", "k8s_job", "cloud_function", "human_review"],
        ["CLI", "MCP tool", "HTTP API", "dashboard action"],
        ["policy_bundle_hash_present", "engine_recorded", "match_scope_recorded", "test_fixtures_recorded", "decision_recorded"],
        ["enforce_policy_without_tests", "ignore_failure_policy", "block_system_namespaces_without_review"],
        ["bundle_hash", "engine", "policy_count", "fixture_count", "failure_policy", "decision", "review_required"],
        ["OpenHarnessHub", "OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub"],
        50,
        POLICY,
        "lint_policy_bundle_match_scope_failure_mode_and_test_fixtures",
        "route_enforcement_or_broad_scope_policy_to_review",
        "policy_bundle_hash + engine + policy_version",
    ),
    action(
        "policy.kyverno_exception_review",
        "Kyverno Exception Review",
        "human_approval_review",
        "Review Kyverno policy exceptions with namespace, resource, expiration, owner, reason, blast radius, and compensating control evidence.",
        "Agents need exception governance before allowing policy bypasses.",
        ["queue_worker", "cloud_function", "k8s_job", "human_review"],
        ["event trigger", "MCP tool", "HTTP API", "dashboard action"],
        ["exception_recorded", "expiration_recorded", "owner_recorded", "blast_radius_recorded", "decision_recorded"],
        ["create_permanent_policy_exception", "bypass_policy_without_owner", "omit_compensating_control"],
        ["exception_id", "policy_name", "namespace", "resource_hash", "expires_at", "blast_radius", "decision"],
        ["OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub", "OpenStateHub"],
        48,
        [URLS["kyverno.cluster_policy"]],
        "evaluate_policy_exception_scope_duration_owner_and_compensating_controls",
        "deny_or_route_long_lived_or_broad_exceptions_to_security_review",
        "exception_id + policy_name + resource_hash",
    ),
    action(
        "policy.gatekeeper_constraint_template_lint",
        "Gatekeeper ConstraintTemplate Lint",
        "data_validation",
        "Lint Gatekeeper ConstraintTemplates for structural schema, Rego/CEL version, parameter shape, match scope, and fixture coverage.",
        "Agents need template validation before distributing admission policies.",
        ["local_job", "k8s_job", "cloud_function", "queue_worker"],
        ["CLI", "MCP tool", "HTTP API", "event trigger"],
        ["template_hash_present", "schema_validated", "engine_version_recorded", "fixture_status_recorded", "decision_recorded"],
        ["ship_untyped_constraint_parameters", "ignore_invalid_rego", "enforce_without_fixture"],
        ["template_hash", "constraint_kind", "engine", "schema_status", "fixture_count", "violation_count", "decision"],
        ["OpenHarnessHub", "OpenVerificationHub", "OpenReceiptHub", "OpenHardeningHub"],
        47,
        [URLS["gatekeeper.constraint_templates"], URLS["kubernetes.validating_admission_policy"]],
        "validate_constraint_template_schema_engine_and_fixture_manifest",
        "route_invalid_or_broad_templates_to_policy_review",
        "template_hash + engine + policy_version",
    ),
    action(
        "policy.policy_report_triage_route",
        "Policy Report Triage Route",
        "notification_alerting",
        "Route policy violations with engine, policy, resource, severity, owner, exception status, trend, and remediation playbook evidence.",
        "Agents need policy-report triage receipts before suppressing or remediating violations.",
        ["queue_worker", "cloud_function", "durable_workflow", "human_review"],
        ["event trigger", "webhook", "MCP tool", "dashboard action"],
        ["violation_recorded", "engine_recorded", "resource_recorded", "owner_route_recorded", "exception_status_checked"],
        ["suppress_violation_without_exception", "auto_delete_resource_from_report", "ignore_owner_gap"],
        ["engine", "policy_name", "resource_hash", "severity", "owner_route", "exception_status", "decision"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub", "OpenStateHub"],
        48,
        POLICY,
        "normalize_policy_report_violations_and_route_by_severity_owner_and_exception_state",
        "route_unowned_or_high_severity_violations_to_security_review",
        "engine + policy_name + resource_hash + report_window",
    ),
    action(
        "secops.runtime_detection_rule_pack",
        "Runtime Detection Rule Pack",
        "security_compliance",
        "Package runtime detection rules with source, engine, severity, scope, test events, false-positive notes, and response mapping.",
        "Agents need detection rules as testable artifacts rather than vague monitoring recommendations.",
        ["local_job", "k8s_job", "cloud_function", "queue_worker"],
        ["CLI", "MCP tool", "HTTP API", "event trigger"],
        ["rule_pack_hash_present", "engine_recorded", "test_events_present", "severity_recorded", "response_mapping_present"],
        ["deploy_detection_without_tests", "log_sensitive_runtime_event_values", "hide_false_positive_notes"],
        ["rule_pack_hash", "engine", "rule_count", "test_event_count", "severity_summary", "response_mapping_hash", "decision"],
        ["OpenHarnessHub", "OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub"],
        48,
        SECOPS + POLICY,
        "validate_runtime_detection_rules_test_events_and_response_mapping",
        "route_high_noise_or_privileged_detection_rules_to_security_review",
        "rule_pack_hash + engine + policy_version",
    ),
    action(
        "secops.runtime_alert_evidence_pack",
        "Runtime Alert Evidence Pack",
        "notification_alerting",
        "Compile runtime security alert evidence with rule, process, container, namespace, workload, syscall/event, owner, and containment route.",
        "Agents need source-handled runtime alert packets before containment or escalation.",
        ["queue_worker", "cloud_function", "k8s_job", "human_review"],
        ["event trigger", "webhook", "MCP tool", "dashboard action"],
        ["alert_id_present", "rule_recorded", "workload_recorded", "owner_route_recorded", "containment_route_recorded"],
        ["auto_kill_workload_without_review_policy", "publish_sensitive_event_payload", "ignore_rule_context"],
        ["alert_id", "rule_name", "namespace", "workload_hash", "severity", "owner_route", "containment_route"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"],
        49,
        [URLS["falco.docs"], URLS["kyverno.cluster_policy"]],
        "normalize_runtime_alert_context_and_map_to_owner_and_response_policy",
        "route_privileged_or_uncertain_runtime_alerts_to_human_review",
        "engine + alert_id + workload_hash",
    ),
    action(
        "secops.security_incident_containment_dry_run",
        "Security Incident Containment Dry Run",
        "human_approval_review",
        "Dry-run containment actions with affected identities, secrets, hosts, workloads, network scope, blast radius, rollback, and approver evidence.",
        "Agents need containment plans before revoking, isolating, blocking, or killing resources.",
        ["durable_workflow", "queue_worker", "human_review", "local_job"],
        ["dashboard action", "MCP tool", "HTTP API", "CLI"],
        ["incident_id_present", "affected_scope_recorded", "containment_actions_recorded", "blast_radius_recorded", "approval_status_recorded"],
        ["execute_containment_during_dry_run", "revoke_or_kill_without_owner", "omit_rollback_path"],
        ["incident_id", "affected_identity_count", "affected_workload_count", "containment_action_count", "blast_radius", "rollback_status", "decision"],
        ["OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub", "OpenHarnessHub"],
        50,
        SECOPS + SECRETS + POLICY,
        "parse_incident_scope_and_generate_containment_plan_without_execution",
        "hold_containment_when_blast_radius_or_approval_is_missing",
        "incident_id + containment_plan_hash + policy_version",
    ),
]


QUARANTINE = [
    {
        "item": "secret inventory, rotation, or remediation automation that reads, logs, stores, or sends plaintext secret values to agents or tickets",
        "url": "https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html",
        "reason": "Secret lifecycle automation should use handles, hashes, leases, versions, and audit receipts rather than moving secret material into prompts or reports.",
        "risk": "secret_leak",
        "safe_alternative": "Use secret inventory, rotation readiness, rotation execution, and exposure triage receipts that never expose plaintext secret values.",
    },
    {
        "item": "KMS or key-vault automation that rotates, disables, deletes, exports, or changes key policies without dependency, owner, policy, rollback, and re-encryption evidence",
        "url": "https://docs.aws.amazon.com/kms/latest/developerguide/rotating-keys.html",
        "reason": "Key changes can make data unrecoverable or broaden access if resource dependencies and policy drift are not reviewed.",
        "risk": "destructive",
        "safe_alternative": "Use key inventory, policy drift review, and key rotation readiness packets before any key lifecycle change.",
    },
    {
        "item": "certificate or PKI automation that issues, renews, trusts, or broadens certificates without issuer policy, domain/workload ownership, private-key handling, and revocation evidence",
        "url": "https://cert-manager.io/docs/usage/certificate/",
        "reason": "Certificate automation can create trust or identity failures when issuer scope, renewal windows, key reuse, and trust bundles are not controlled.",
        "risk": "unsafe",
        "safe_alternative": "Use certificate expiry snapshots, ACME challenge checks, issuer policy reviews, trust-bundle snapshots, and mTLS identity receipts.",
    },
    {
        "item": "admission policy enforcement that deploys Gatekeeper, Kyverno, or CEL policies without structural schemas, match scope, fixtures, exceptions, and failure-mode review",
        "url": "https://kubernetes.io/docs/reference/access-authn-authz/validating-admission-policy/",
        "reason": "Admission policies can block production workloads or silently fail when schema, matching, exceptions, and failure policies are wrong.",
        "risk": "unsafe",
        "safe_alternative": "Use admission policy bundle validation, Kyverno exception review, Gatekeeper linting, and policy-report triage before enforcement.",
    },
    {
        "item": "runtime security response automation that kills workloads, revokes credentials, blocks traffic, or isolates systems directly from an alert without containment dry-run evidence",
        "url": "https://falco.org/docs/",
        "reason": "Security containment can become destructive when alert context, owners, blast radius, and rollback are missing.",
        "risk": "destructive",
        "safe_alternative": "Use runtime alert evidence packs and security incident containment dry-runs with explicit approval boundaries.",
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
    marker = "## Batch 18 - Data protection, secrets, certificates, KMS, policy, and SecOps sources"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(
            text.rstrip()
            + f"\n\n{marker}\n\n"
            + "Official and primary sources used for data protection, secrets inventory and rotation, KMS/key-vault lifecycle, certificate and PKI operations, workload identity, admission-policy enforcement, runtime detection, and security operations worker patterns.\n\n"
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
        "encryption key inventory snapshot",
        "encrypted resource coverage check",
        "KMS key policy drift review",
        "KMS key rotation readiness",
        "data key usage receipt",
        "secret inventory snapshot",
        "secret rotation readiness review",
        "secret rotation execution receipt",
        "secret lease renew revoke receipt",
        "K8s secret mount policy check",
        "secret scanning remediation pack",
        "plaintext secret exposure triage",
        "certificate expiry renewal snapshot",
        "ACME challenge readiness check",
        "PKI issuer policy review",
        "trust bundle distribution snapshot",
        "mTLS workload identity receipt",
        "TLS private key reuse check",
        "admission policy bundle validate",
        "Kyverno exception review",
        "Gatekeeper ConstraintTemplate lint",
        "policy report triage route",
        "runtime detection rule pack",
        "runtime alert evidence pack",
        "security incident containment dry run",
    ]
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(
        ROOT / "catalog" / "workflow-patterns.json",
        "common-capability-actions.workflow_patterns.v1",
        "patterns",
        [
            "secret rotation readiness workflow",
            "KMS key rotation approval workflow",
            "certificate renewal and issuer-policy workflow",
            "admission policy validation workflow",
            "runtime alert containment dry-run workflow",
            "secret exposure remediation workflow",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "cloud-function-patterns.json",
        "common-capability-actions.cloud_function_patterns.v1",
        "patterns",
        [
            "secret scanning remediation endpoint",
            "KMS key policy drift endpoint",
            "certificate expiry alert endpoint",
            "admission policy validation endpoint",
            "runtime alert evidence endpoint",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "k8s-worker-patterns.json",
        "common-capability-actions.k8s_worker_patterns.v1",
        "patterns",
        [
            "K8s secret mount policy check job",
            "certificate expiry snapshot job",
            "trust bundle distribution snapshot job",
            "Gatekeeper ConstraintTemplate lint job",
            "runtime detection rule pack job",
        ],
    )
    write_json(
        ROOT / "catalog" / "data-protection-security-ops-patterns.json",
        {
            "schema": "common-capability-actions.data_protection_security_ops_patterns.v1",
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
    (ROOT / "reports" / "data-protection-security-ops-worker-actions.md").write_text(
        f"""# Data Protection, Secrets, Certificates, KMS, Policy, And Security Operations Worker Actions

Batch completed: `{NOW}`

This slice catalogs encryption-key inventory, encrypted-resource coverage,
KMS/key-vault policy drift and rotation readiness, non-secret data-key usage
receipts, secret inventory and rotation, lease renew/revoke receipts, K8s secret
mount policy checks, leaked-secret remediation, certificate expiry and ACME
readiness, PKI issuer policy, trust-bundle distribution, mTLS workload identity,
TLS key reuse checks, admission policy validation, Kyverno exception review,
Gatekeeper template linting, policy-report triage, runtime detection rule packs,
runtime alert evidence, and security incident containment dry-runs.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Secret and key workflows should use handles, hashes, leases, versions,
  manifests, and audit receipts, not plaintext values in agent context.
- KMS, key-vault, and certificate lifecycle changes need dependency, owner,
  policy, issuer, rollback, and approval evidence before mutation.
- Admission policy enforcement should be tested and scoped before it can block
  workloads.
- Runtime security alerts should generate evidence and containment dry-runs
  before killing workloads, revoking credentials, or isolating systems.
- Workload identity and trust-bundle state should be treated as first-class
  receipts for mTLS and service-to-service authorization.

## Honest Gaps

- No cloud provider, secret manager, key vault, KMS, certificate authority,
  GitHub alert, Kubernetes cluster, admission controller, runtime detector,
  incident system, paid API, browser, container, or runtime was called.
- No secret, key, certificate, policy, workload, lease, alert, or incident was
  created, read, rotated, revoked, deleted, signed, enforced, contained, or
  modified.
- Official public docs were used as source context for candidate capability
  design, not as proof that any specific system is secure or compliant.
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

Current status: eighteen bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 18 added data protection, secrets rotation, certificate lifecycle, key
management, policy enforcement, and security operations actions. The highest
fit additions include encrypted-resource coverage checks, encryption-key
inventory snapshots, KMS key rotation readiness, secret inventory snapshots,
secret rotation readiness, secret scanning remediation packs, certificate
expiry renewal snapshots, admission policy bundle validation, and security
incident containment dry-runs.

Strategic finding:

Security-sensitive capabilities should be receipt-first and value-minimizing.
Teleon should expose handles, hashes, decisions, lease states, manifests,
approvals, and evidence packs to agents while keeping plaintext secrets,
private keys, key material, and destructive containment out of prompt context.

No packages were installed. No browsers, crawlers, containers, cloud resources,
secrets, paid APIs, secret managers, KMS/key vaults, certificate authorities,
admission controllers, runtime detectors, incident systems, or untrusted code
were used by this batch.
"""
    )


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state["current_slice"] = "data protection, secrets rotation, certificate lifecycle, key management, policy enforcement, and security operations worker actions"
    state["last_batch_completed_at"] = NOW
    state["last_updated"] = NOW
    state["current_batch"] = 18
    state["catalog_entries"] = len(actions)
    state["capability_action_count"] = len(actions)
    state["source_count"] = source_count
    state["quarantine_count"] = quarantine_count
    state["next_slice"] = "networking, service mesh, API gateways, traffic policy, DNS, ingress, egress, firewall, and connectivity worker actions"
    state["batch_18"] = {
        "slice": "data protection, secrets rotation, certificate lifecycle, key management, policy enforcement, and security operations worker actions",
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": "reports/data-protection-security-ops-worker-actions.md",
        "source_focus": [
            "Vault PKI/KV/database secrets, AWS Secrets Manager rotation, AWS KMS/ACM, Google Secret Manager/KMS, Azure Key Vault, OWASP Secrets Management, and NIST SP 800-63B",
            "cert-manager Certificate resources, Let's Encrypt ACME client guidance, SPIFFE/SPIRE workload identity, and Sigstore cosign signing",
            "Kyverno ClusterPolicy, Gatekeeper ConstraintTemplates, Kubernetes ValidatingAdmissionPolicy, Falco runtime detection, and GitHub secret scanning alert management",
        ],
    }
    state["last_batch"] = {
        "batch": 18,
        "completed_at": NOW,
        "slice": state["batch_18"]["slice"],
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": state["batch_18"]["primary_report"],
        "source_focus": state["batch_18"]["source_focus"],
    }
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 18 - Data protection, secrets, certificates, KMS, policy, and SecOps worker actions"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(
            text.rstrip()
            + f"""

{marker}

Completed: `{NOW}`

Research slice: data protection, secrets rotation, certificate lifecycle, key
management, policy enforcement, and security operations worker actions.

New actions added: {len(ACTIONS)}.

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

Quarantine items added: {len(QUARANTINE)}.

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

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No cloud provider, secret manager, key vault, KMS, certificate authority,
  GitHub alert, Kubernetes cluster, admission controller, runtime detector,
  incident system, paid API, browser, container, or runtime was called.

Next research slice: networking, service mesh, API gateways, traffic policy,
DNS, ingress, egress, firewall, and connectivity worker actions.
"""
        )

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 18" not in status_text:
        status_path.write_text(
            status_text.rstrip()
            + f"""

## Batch 18

Completed data protection, secrets rotation, certificate lifecycle, key
management, policy enforcement, and security operations worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/data-protection-security-ops-worker-actions.md
```

New high-fit data-protection/security candidates:

- `dataprotection.encryption_key_inventory_snapshot`
- `dataprotection.encrypted_resource_coverage_check`
- `dataprotection.kms_key_rotation_readiness`
- `secrets.secret_inventory_snapshot`
- `secrets.rotation_readiness_review`
- `secrets.secret_scanning_remediation_pack`
- `certificate.cert_expiry_renewal_snapshot`
- `policy.admission_policy_bundle_validate`
- `secops.security_incident_containment_dry_run`
- `certificate.mtls_workload_identity_receipt`

Next recommended slice:

```text
networking, service mesh, API gateways, traffic policy, DNS, ingress, egress,
firewall, and connectivity worker actions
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
                "batch": 18,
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
