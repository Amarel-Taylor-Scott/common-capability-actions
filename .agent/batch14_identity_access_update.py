#!/usr/bin/env python3
"""Append Batch 14 identity, access, RBAC, SCIM, audit, and secrets actions."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T19:40:35Z"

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
    ("oauth.rfc6749", "OAuth 2.0 Authorization Framework", "https://www.rfc-editor.org/rfc/rfc6749", "IETF RFC Editor", "OAuth 2.0 authorization framework covering authorization grants, redirect endpoints, client authentication, access tokens, and refresh tokens."),
    ("openid.connect_core", "OpenID Connect Core 1.0", "https://openid.net/specs/openid-connect-core-1_0.html", "OpenID Foundation", "Official OpenID Connect Core specification for ID tokens, authentication requests, nonce, claims, token validation, and security considerations."),
    ("openid.connect_discovery", "OpenID Connect Discovery 1.0", "https://openid.net/specs/openid-connect-discovery-1_0.html", "OpenID Foundation", "Official discovery specification for issuer metadata, endpoints, supported algorithms, and JWKS URI discovery."),
    ("jwk.rfc7517", "JSON Web Key", "https://www.rfc-editor.org/rfc/rfc7517", "IETF RFC Editor", "JSON Web Key and JSON Web Key Set specification for representing cryptographic keys and key sets."),
    ("scim.rfc7643", "SCIM Core Schema", "https://www.rfc-editor.org/rfc/rfc7643", "IETF RFC Editor", "SCIM core schema specification for users, groups, enterprise user extension, service-provider config, and JSON resource shape."),
    ("scim.rfc7644", "SCIM Protocol", "https://www.rfc-editor.org/rfc/rfc7644", "IETF RFC Editor", "SCIM protocol specification for REST resources, filtering, patch, bulk, service provider configuration, and security considerations."),
    ("okta.scim_concepts", "Understanding SCIM", "https://developer.okta.com/docs/concepts/scim/", "Okta", "Official Okta SCIM concept documentation for user and group provisioning integrations."),
    ("workos.directory_sync", "Directory Sync", "https://workos.com/docs/directory-sync", "WorkOS", "Official WorkOS Directory Sync documentation for enterprise directory user and group lifecycle synchronization."),
    ("auth0.rbac", "Role-Based Access Control", "https://auth0.com/docs/manage-users/access-control/rbac", "Auth0", "Official Auth0 RBAC concept documentation for roles, permissions, least privilege, and multi-tenant organization role contexts."),
    ("auth0.jwks", "JSON Web Key Sets", "https://auth0.com/docs/secure/tokens/json-web-tokens/json-web-key-sets", "Auth0", "Official Auth0 JWKS documentation for public keys, tenant JWKS endpoints, and signing key rotation assumptions."),
    ("kubernetes.rbac", "Using RBAC Authorization", "https://kubernetes.io/docs/reference/access-authn-authz/rbac/", "Kubernetes", "Official Kubernetes RBAC documentation for Roles, ClusterRoles, RoleBindings, ClusterRoleBindings, subjects, verbs, and resources."),
    ("kubernetes.secrets", "Secrets", "https://kubernetes.io/docs/concepts/configuration/secret/", "Kubernetes", "Official Kubernetes Secrets documentation for storing and consuming sensitive configuration data."),
    ("aws.iam.policy_evaluation_logic", "Policy evaluation logic", "https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html", "AWS", "Official AWS IAM policy evaluation logic for authentication, request context, policy types, explicit deny, union, and intersection behavior."),
    ("aws.iam.access_analyzer_policy_validation", "Validate policies with IAM Access Analyzer", "https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-validation.html", "AWS", "Official IAM Access Analyzer policy validation documentation covering security warnings, errors, suggestions, and new access checks."),
    ("google.iam.audit_logging", "Identity and Access Management audit logging", "https://cloud.google.com/iam/docs/audit-logging", "Google Cloud", "Official Google Cloud IAM audit logging documentation for admin activity, data access, policy denied, and IAM-related audit records."),
    ("microsoft.entra.audit_logs", "Microsoft Entra audit logs", "https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-audit-logs", "Microsoft", "Official Microsoft Entra audit log documentation for identity activity, service activity, retention, and audit event review."),
    ("vault.secrets_engines", "Secrets engines", "https://developer.hashicorp.com/vault/docs/secrets", "HashiCorp Vault", "Official Vault secrets engine documentation for storing, generating, encrypting, enabling, disabling, tuning, moving, and isolating secrets engines."),
    ("vault.lease", "Lease, Renew, and Revoke", "https://developer.hashicorp.com/vault/docs/concepts/lease", "HashiCorp Vault", "Official Vault lease documentation for renewable and revocable credentials, lease IDs, TTLs, renewals, and revocation."),
    ("github.secret_scanning.concepts", "Secret scanning", "https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning", "GitHub", "Official GitHub secret scanning concept documentation for detecting committed secrets and alert workflows."),
    ("github.personal_access_tokens", "Managing personal access tokens", "https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens", "GitHub", "Official GitHub personal access token documentation for fine-grained tokens, scopes, permissions, and deletion."),
    ("okta.api_tokens", "Create an API token", "https://developer.okta.com/docs/guides/create-an-api-token/main/", "Okta", "Official Okta API token documentation covering privilege inheritance, service accounts, network restrictions, rate limits, expiration, and deactivation."),
    ("opa.policy_testing", "Policy Testing", "https://www.openpolicyagent.org/docs/policy-testing", "Open Policy Agent", "Official OPA policy testing documentation for validating policy behavior through test cases."),
    ("opa.kubernetes_admission", "OPA for Kubernetes Admission Control", "https://www.openpolicyagent.org/docs/kubernetes", "Open Policy Agent", "Official OPA Kubernetes admission documentation for validating and mutating Kubernetes resources through policy."),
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
OIDC = [URLS["openid.connect_core"], URLS["openid.connect_discovery"], URLS["oauth.rfc6749"], URLS["jwk.rfc7517"]]
SCIM = [URLS["scim.rfc7643"], URLS["scim.rfc7644"], URLS["okta.scim_concepts"], URLS["workos.directory_sync"]]
RBAC = [URLS["auth0.rbac"], URLS["kubernetes.rbac"], URLS["aws.iam.policy_evaluation_logic"]]
AUDIT = [URLS["google.iam.audit_logging"], URLS["microsoft.entra.audit_logs"], URLS["aws.iam.policy_evaluation_logic"]]
SECRETS = [URLS["vault.secrets_engines"], URLS["vault.lease"], URLS["github.secret_scanning.concepts"], URLS["kubernetes.secrets"]]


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
        "identity.oauth_callback_verify_exchange",
        "OAuth Callback Verify Exchange",
        "security_compliance",
        "Validate OAuth/OIDC callback state, issuer, redirect URI, code, nonce, client, and token response before creating an application session.",
        "Agents need a safe login boundary and cannot treat any callback URL or authorization code as trusted session evidence.",
        "OAuthCallbackVerifyExchangeRequest.v1",
        "OAuthCallbackVerifyExchangeReceipt.v1",
        ["edge_function", "cloud_function", "local_function", "queue_worker"],
        ["HTTP API", "webhook", "SDK", "MCP tool"],
        "verify_state_nonce_redirect_uri_issuer_client_and_code_then_exchange_token",
        "deny_callback_and_route_security_event_when_validation_or_issuer_metadata_fails",
        ["state_verified", "nonce_verified", "redirect_uri_verified", "issuer_verified", "token_response_validated", "session_not_created_on_failure"],
        "tenant + provider + authorization_code_hash + state_hash",
        "retry_metadata_fetch_only_not_code_exchange_when_exchange_may_have_succeeded",
        "dead_letter_invalid_callback_or_metadata_unavailable_after_retry_budget",
        ["exchange_code_without_state_check", "accept_unregistered_redirect_uri", "log_authorization_code_or_token"],
        ["tenant", "provider", "issuer", "client_id_hash", "redirect_uri_hash", "state_hash", "nonce_status", "decision"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub", "OpenEndpointHub"],
        50,
        OIDC,
        "Core auth ingress primitive for any app or agent system that supports OAuth/OIDC sign-in.",
    ),
    action(
        "identity.oidc_discovery_jwks_snapshot",
        "OIDC Discovery JWKS Snapshot",
        "context_freshness",
        "Fetch issuer discovery metadata and JWKS into a versioned manifest with issuer, endpoints, key IDs, algorithms, cache policy, and hash receipts.",
        "Agents need current issuer metadata and signing keys before validating tokens or diagnosing authentication drift.",
        "OIDCDiscoveryJWKSnapshotRequest.v1",
        "OIDCDiscoveryJWKSnapshotReceipt.v1",
        ["cron_worker", "cloud_function", "k8s_job", "local_function"],
        ["schedule", "HTTP API", "MCP tool", "CLI"],
        "fetch_well_known_metadata_and_jwks_validate_issuer_and_hash_keyset",
        "hold_token_validation_or_use_cached_unexpired_manifest_when_fetch_fails",
        ["issuer_present", "jwks_uri_present", "key_ids_recorded", "algorithms_recorded", "manifest_hash_present"],
        "issuer + discovery_url + snapshot_window",
        "retry_read_only_metadata_and_jwks_fetch_with_backoff",
        "dead_letter_issuer_mismatch_invalid_jwks_or_unreachable_metadata",
        ["trust_unpinned_issuer", "accept_empty_keyset", "log_private_keys_or_tokens"],
        ["issuer", "discovery_url", "jwks_uri", "kid_count", "algorithms", "manifest_hash", "fetched_at"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        49,
        [URLS["openid.connect_discovery"], URLS["jwk.rfc7517"], URLS["auth0.jwks"]],
        "Provides the freshness surface for JWT and OIDC validation tasks.",
    ),
    action(
        "identity.jwt_claim_validation_receipt",
        "JWT Claim Validation Receipt",
        "security_compliance",
        "Validate JWT signature, issuer, audience, expiration, not-before, nonce, subject, authorized party, scopes, and tenant claims with a compact receipt.",
        "Agents frequently receive tokens or claims in context; this turns token validation into a deterministic capability rather than token reasoning.",
        "JWTClaimValidationRequest.v1",
        "JWTClaimValidationReceipt.v1",
        ["local_function", "cloud_function", "edge_function", "k8s_job"],
        ["SDK", "HTTP API", "MCP tool", "CLI"],
        "select_key_by_kid_verify_signature_and_validate_required_claims_against_policy",
        "deny_token_or_route_to_issuer_metadata_refresh_when_key_or_claim_policy_is_missing",
        ["signature_verified", "issuer_verified", "audience_verified", "time_claims_checked", "tenant_claim_checked", "decision_recorded"],
        "token_hash + validation_policy_version + jwks_manifest_hash",
        "retry_jwks_refresh_not_token_acceptance",
        "dead_letter_unknown_key_invalid_claims_or_policy_missing",
        ["accept_unsigned_token", "skip_audience_or_issuer", "log_raw_token"],
        ["token_hash", "issuer", "audience_hash", "subject_hash", "kid", "policy_version", "decision"],
        ["OpenVerificationHub", "OpenHardeningHub", "OpenReceiptHub", "OpenToolsHub"],
        50,
        OIDC + [URLS["auth0.jwks"]],
        "High-fit agent tool and runtime guard for auth-bound workflows.",
    ),
    action(
        "identity.session_token_rotation_receipt",
        "Session Token Rotation Receipt",
        "security_compliance",
        "Rotate session or refresh-token material on login, risk change, privilege change, or expiry with old/new token hash lineage and revocation evidence.",
        "Agents need a safe session-continuity primitive that can prove tokens were rotated or revoked without exposing the tokens.",
        "SessionTokenRotationRequest.v1",
        "SessionTokenRotationReceipt.v1",
        ["cloud_function", "edge_function", "queue_worker", "durable_workflow"],
        ["HTTP API", "event trigger", "MCP tool", "SDK"],
        "validate_subject_session_risk_and_policy_then_rotate_or_revoke_token_handles",
        "force_reauthentication_or_human_review_when_risk_or_subject_mapping_is_ambiguous",
        ["subject_verified", "rotation_policy_present", "old_token_revoked_or_expired", "new_token_hash_recorded", "no_raw_token_logged"],
        "tenant + subject_hash + session_id_hash + rotation_reason + policy_version",
        "retry_revocation_status_check_and_idempotent_rotation_completion",
        "dead_letter_missing_subject_policy_or_conflicting_session_state",
        ["log_raw_token", "rotate_without_revoking_old_token_when_required", "extend_session_after_privilege_loss_without_policy"],
        ["tenant", "subject_hash", "session_hash", "rotation_reason", "old_token_hash", "new_token_hash", "decision"],
        ["OpenHardeningHub", "OpenStateHub", "OpenReceiptHub", "OpenVerificationHub"],
        48,
        [URLS["openid.connect_core"], URLS["oauth.rfc6749"], URLS["okta.api_tokens"]],
        "Useful where Teleon tasks need session freshness but must not see secrets.",
    ),
    action(
        "identity.scim_user_provision_sync",
        "SCIM User Provision Sync",
        "api_connector",
        "Synchronize SCIM user create, update, activate, deactivate, and profile changes into an internal identity ledger with source authority receipts.",
        "Agents need user lifecycle truth from identity providers without inventing account status or applying destructive changes blindly.",
        "SCIMUserProvisionSyncRequest.v1",
        "SCIMUserProvisionSyncReceipt.v1",
        ["queue_worker", "cloud_function", "k8s_job", "durable_workflow"],
        ["HTTP API", "webhook", "event trigger", "MCP tool"],
        "validate_scim_user_schema_source_authority_and_apply_idempotent_user_state_diff",
        "route_delete_deactivate_or_conflicting_profile_to_human_review_when_authority_is_unclear",
        ["scim_user_id_present", "source_authority_recorded", "schema_validated", "diff_recorded", "state_written"],
        "directory + scim_user_id + resource_version_or_event_id",
        "retry_read_after_write_and_compare_resource_version",
        "dead_letter_schema_invalid_unknown_authority_or_conflicting_user_state",
        ["delete_user_without_authority", "export_raw_pii_without_policy", "overwrite_local_owner_fields_without_diff"],
        ["directory", "scim_user_id", "external_id_hash", "active_status", "diff_hash", "resource_version", "decision"],
        ["OpenStateHub", "OpenReconciliationHub", "OpenReceiptHub", "OpenVerificationHub"],
        50,
        SCIM,
        "Canonical enterprise SaaS identity-lifecycle worker.",
    ),
    action(
        "identity.scim_group_membership_sync",
        "SCIM Group Membership Sync",
        "api_connector",
        "Synchronize SCIM group membership adds, removals, renames, and group-resource changes with membership diff and access-impact receipts.",
        "Agents need group truth before adjusting access, routing approvals, or explaining why a user has a permission.",
        "SCIMGroupMembershipSyncRequest.v1",
        "SCIMGroupMembershipSyncReceipt.v1",
        ["queue_worker", "cloud_function", "k8s_job", "durable_workflow"],
        ["HTTP API", "webhook", "event trigger", "MCP tool"],
        "validate_scim_group_schema_compute_membership_diff_and_apply_idempotently",
        "hold_large_or_privileged_membership_removals_for_review",
        ["group_id_present", "membership_diff_recorded", "source_authority_recorded", "access_impact_recorded", "state_written"],
        "directory + group_id + member_hash + resource_version_or_event_id",
        "retry_directory_read_and_compare_membership_version",
        "dead_letter_unknown_group_conflicting_membership_or_large_unapproved_change",
        ["remove_privileged_group_without_review", "trust_unverified_group_source", "export_raw_member_list_without_policy"],
        ["directory", "group_id", "member_count", "added_count", "removed_count", "privileged_impact", "diff_hash"],
        ["OpenStateHub", "OpenReconciliationHub", "OpenReviewHub", "OpenReceiptHub"],
        49,
        SCIM + [URLS["auth0.rbac"]],
        "Group changes are a common hidden source of authorization drift.",
    ),
    action(
        "identity.rbac_policy_snapshot",
        "RBAC Policy Snapshot",
        "context_freshness",
        "Snapshot roles, bindings, permissions, scopes, verbs, resources, subjects, and tenant contexts into a versioned authorization manifest.",
        "Agents need current RBAC policy evidence before proposing access changes or interpreting effective permissions.",
        "RBACPolicySnapshotRequest.v1",
        "RBACPolicySnapshotReceipt.v1",
        ["cron_worker", "k8s_job", "cloud_function", "local_function"],
        ["schedule", "CLI", "HTTP API", "MCP tool"],
        "read_roles_permissions_bindings_and_subjects_then_hash_versioned_manifest",
        "route_manifest_generation_to_review_when_source_policy_shape_is_unknown",
        ["role_count_recorded", "binding_count_recorded", "permission_count_recorded", "tenant_scope_recorded", "manifest_hash_present"],
        "system + tenant + policy_scope + snapshot_window",
        "retry_read_only_policy_fetch",
        "dead_letter_policy_source_unreachable_or_schema_unknown",
        ["change_policy_during_snapshot", "omit_cluster_scope_or_tenant_context", "log_subject_pii_without_policy"],
        ["system", "tenant", "policy_scope", "role_count", "binding_count", "permission_count", "manifest_hash"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        49,
        RBAC,
        "Shared source of truth for access-review, permission-decision, and RBAC drift tasks.",
    ),
    action(
        "identity.permission_decision_receipt",
        "Permission Decision Receipt",
        "security_compliance",
        "Evaluate a subject-action-resource request against versioned RBAC/IAM/policy manifests and return allow, deny, reason, and evidence handles.",
        "Agents need authorization answers with proof, not natural-language guesses about whether an action is allowed.",
        "PermissionDecisionRequest.v1",
        "PermissionDecisionReceipt.v1",
        ["local_function", "cloud_function", "k8s_job", "edge_function"],
        ["HTTP API", "MCP tool", "SDK", "dashboard action"],
        "evaluate_subject_action_resource_context_against_versioned_policy_manifest",
        "deny_by_default_and_route_to_policy_review_when_policy_context_is_missing",
        ["subject_hash_present", "action_present", "resource_present", "policy_version_present", "decision_recorded", "explicit_deny_precedence_checked"],
        "tenant + subject_hash + action + resource_hash + policy_version + context_hash",
        "retry_read_only_policy_manifest_fetch_not_permission_grant",
        "dead_letter_missing_policy_manifest_or_ambiguous_subject_mapping",
        ["allow_without_policy", "ignore_explicit_deny", "invent_permission_reason"],
        ["tenant", "subject_hash", "action", "resource_hash", "policy_version", "decision", "reason_code"],
        ["OpenVerificationHub", "OpenHardeningHub", "OpenReceiptHub", "OpenToolsHub"],
        50,
        RBAC + [URLS["aws.iam.policy_evaluation_logic"]],
        "One of the clearest Teleon CapabilityTask candidates in the identity slice.",
    ),
    action(
        "identity.role_change_approval_pack",
        "Role Change Approval Pack",
        "human_approval_review",
        "Prepare role, group, scope, or permission changes as approval packets with least-privilege diff, blast radius, requester, approver, and rollback evidence.",
        "Agents should propose access changes with evidence and wait for approval rather than granting privileges directly.",
        "RoleChangeApprovalPackRequest.v1",
        "RoleChangeApprovalPackReceipt.v1",
        ["durable_workflow", "queue_worker", "cloud_function", "human_review"],
        ["dashboard action", "HTTP API", "MCP tool", "event trigger"],
        "compute_current_target_permission_diff_blast_radius_and_rollback_plan",
        "block_privilege_change_until_approval_policy_is_satisfied",
        ["requester_recorded", "target_subject_recorded", "permission_diff_present", "blast_radius_present", "approval_route_recorded", "rollback_plan_present"],
        "tenant + target_subject_hash + requested_change_hash + approval_policy_version",
        "retry_evidence_collection_not_access_mutation",
        "dead_letter_missing_approver_policy_or_unmapped_subject",
        ["grant_role_without_approval", "hide_privilege_expansion", "omit_rollback_plan"],
        ["tenant", "target_subject_hash", "requester_hash", "change_hash", "privilege_delta", "approval_status", "rollback_hash"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"],
        49,
        RBAC + [URLS["aws.iam.access_analyzer_policy_validation"]],
        "Proposal-first action for access governance and agent safety.",
    ),
    action(
        "identity.audit_log_event_ingest",
        "Audit Log Event Ingest",
        "data_ingestion",
        "Ingest identity, IAM, directory, admin, and access-policy audit events into a normalized evidence ledger with source and retention receipts.",
        "Agents need reliable identity audit evidence before summarizing incidents, access drift, or compliance state.",
        "IdentityAuditLogEventIngestRequest.v1",
        "IdentityAuditLogEventIngestReceipt.v1",
        ["queue_worker", "cloud_function", "k8s_job", "cron_worker"],
        ["event trigger", "HTTP API", "MCP tool", "schedule"],
        "normalize_audit_event_source_actor_target_action_time_and_hash",
        "route_unknown_schema_or_sensitive_export_to_review",
        ["source_present", "event_time_present", "actor_hash_present", "target_hash_present", "action_recorded", "hash_present"],
        "source + event_id_or_hash + event_time",
        "retry_read_or_enqueue_with_source_checkpoint",
        "dead_letter_unknown_schema_missing_time_or_invalid_source",
        ["drop_admin_activity_without_receipt", "export_raw_pii_without_policy", "rewrite_audit_event"],
        ["source", "event_id", "event_time", "actor_hash", "target_hash", "action", "event_hash"],
        ["OpenReceiptHub", "OpenStateHub", "OpenReconciliationHub", "OpenVerificationHub"],
        49,
        AUDIT + [URLS["github.personal_access_tokens"]],
        "Common compliance, security, and incident-response worker.",
    ),
    action(
        "identity.audit_log_retention_export_pack",
        "Identity Audit Log Retention Export Pack",
        "security_compliance",
        "Create retention-bounded identity audit exports with time range, source, redaction, hash, chain-of-custody, and access-policy receipts.",
        "Agents need audit exports that are complete enough for review but bounded enough to avoid raw sensitive-data sprawl.",
        "IdentityAuditLogRetentionExportRequest.v1",
        "IdentityAuditLogRetentionExportReceipt.v1",
        ["cron_worker", "k8s_job", "queue_worker", "human_review"],
        ["schedule", "CLI", "MCP tool", "dashboard action"],
        "select_audit_events_by_policy_redact_hash_manifest_and_record_custody",
        "route_export_to_approval_when_time_range_or_sensitive_fields_exceed_policy",
        ["time_range_recorded", "retention_policy_present", "redaction_policy_present", "export_hash_present", "custody_recorded"],
        "tenant + source + time_range + retention_policy_version",
        "retry_read_only_export_generation_with_same_manifest_id",
        "dead_letter_missing_policy_or_export_hash_mismatch",
        ["export_unbounded_audit_logs", "publish_raw_pii_without_policy", "alter_audit_records"],
        ["tenant", "source", "time_range", "event_count", "redaction_policy", "export_hash", "custody_id"],
        ["OpenReceiptHub", "OpenReviewHub", "OpenHardeningHub", "OpenVerificationHub"],
        48,
        AUDIT,
        "Extends existing audit export patterns specifically for identity governance.",
    ),
    action(
        "identity.tenant_boundary_access_check",
        "Tenant Boundary Access Check",
        "security_compliance",
        "Verify subject, token, role, resource, data partition, and request context all belong to the same allowed tenant boundary before action.",
        "Agents operating multi-tenant workflows need a deterministic gate that prevents cross-tenant reads or writes.",
        "TenantBoundaryAccessCheckRequest.v1",
        "TenantBoundaryAccessCheckReceipt.v1",
        ["local_function", "edge_function", "cloud_function", "k8s_job"],
        ["SDK", "HTTP API", "MCP tool", "event trigger"],
        "compare_subject_tenant_token_tenant_resource_tenant_and_partition_tenant_against_policy",
        "deny_and_raise_boundary_event_when_any_context_is_missing_or_conflicting",
        ["subject_tenant_present", "token_tenant_present", "resource_tenant_present", "partition_tenant_present", "decision_recorded"],
        "subject_hash + resource_hash + tenant_context_hash + policy_version",
        "retry_metadata_lookup_only_not_cross_tenant_action",
        "dead_letter_missing_tenant_context_or_conflicting_boundary_evidence",
        ["allow_cross_tenant_without_explicit_policy", "use_session_from_other_tenant", "export_tenant_data_without_boundary_receipt"],
        ["subject_hash", "resource_hash", "token_tenant", "resource_tenant", "partition_tenant", "policy_version", "decision"],
        ["OpenHardeningHub", "OpenVerificationHub", "OpenReceiptHub", "OpenStateHub"],
        50,
        [URLS["auth0.rbac"], URLS["openid.connect_core"], URLS["aws.iam.policy_evaluation_logic"]],
        "High-risk, high-value guard for SaaS agents and autonomous company systems.",
    ),
    action(
        "identity.api_key_lifecycle_sync",
        "API Key Lifecycle Sync",
        "security_compliance",
        "Track API key creation, scope, network restriction, last use, expiration, rotation, deactivation, and owner mapping without storing raw key values.",
        "Agents need API key inventory and lifecycle receipts without handling or leaking secrets.",
        "APIKeyLifecycleSyncRequest.v1",
        "APIKeyLifecycleSyncReceipt.v1",
        ["cron_worker", "queue_worker", "cloud_function", "k8s_job"],
        ["schedule", "event trigger", "HTTP API", "MCP tool"],
        "snapshot_key_metadata_owner_scope_restrictions_last_use_and_expiration",
        "route_unknown_owner_overbroad_scope_or_expiring_key_to_review",
        ["key_hash_present", "owner_recorded", "scope_or_privilege_recorded", "expiration_or_last_use_recorded", "no_raw_secret_stored"],
        "provider + key_hash + metadata_version",
        "retry_read_only_metadata_fetch",
        "dead_letter_key_owner_missing_or_policy_unknown",
        ["store_raw_api_key", "auto_rotate_without_owner_approval", "ignore_overbroad_scope"],
        ["provider", "key_hash", "owner_hash", "scope_summary", "last_used_at", "expires_at", "decision"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenStateHub", "OpenReviewHub"],
        48,
        [URLS["okta.api_tokens"], URLS["github.personal_access_tokens"], URLS["github.secret_scanning.concepts"]],
        "Connects credential hygiene to governed task receipts without secret exposure.",
    ),
    action(
        "identity.service_account_scope_review",
        "Service Account Scope Review",
        "security_compliance",
        "Review service-account scopes, roles, policies, tokens, owners, workloads, and last-use evidence for least-privilege drift.",
        "Agents need a reusable review packet before narrowing or expanding machine identity privileges.",
        "ServiceAccountScopeReviewRequest.v1",
        "ServiceAccountScopeReviewReceipt.v1",
        ["cron_worker", "k8s_job", "queue_worker", "human_review"],
        ["schedule", "CLI", "MCP tool", "dashboard action"],
        "collect_service_account_policies_tokens_workloads_and_last_use_then_score_privilege_drift",
        "route_expansion_or_unknown_owner_to_human_review",
        ["service_account_present", "owner_recorded", "scope_summary_present", "last_use_recorded", "least_privilege_diff_present"],
        "system + service_account_hash + review_window + policy_version",
        "retry_read_only_identity_and_usage_fetches",
        "dead_letter_unknown_owner_or_policy_source_unreachable",
        ["remove_scope_without_owner_review", "grant_scope_without_approval", "log_service_account_secret"],
        ["system", "service_account_hash", "owner_hash", "scope_count", "unused_scope_count", "privilege_delta", "review_status"],
        ["OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub"],
        48,
        [URLS["aws.iam.policy_evaluation_logic"], URLS["aws.iam.access_analyzer_policy_validation"], URLS["okta.api_tokens"]],
        "Common SRE/security worker for long-lived machine identities.",
    ),
    action(
        "identity.sso_metadata_certificate_monitor",
        "SSO Metadata Certificate Monitor",
        "context_freshness",
        "Monitor SSO issuer metadata, signing certificates, JWKS, key IDs, algorithms, validity windows, and rotation deadlines with alert receipts.",
        "Agents need a freshness check before auth breaks due to stale metadata or signing-key rotation.",
        "SSOMetadataCertificateMonitorRequest.v1",
        "SSOMetadataCertificateMonitorReceipt.v1",
        ["cron_worker", "cloud_function", "k8s_job", "local_function"],
        ["schedule", "HTTP API", "MCP tool", "CLI"],
        "fetch_sso_metadata_extract_keys_and_certificate_validity_then_compare_rotation_policy",
        "use_cached_manifest_and_raise_rotation_alert_when_source_is_unreachable",
        ["issuer_recorded", "key_ids_recorded", "validity_window_recorded", "rotation_deadline_checked", "alert_status_recorded"],
        "issuer + metadata_url + snapshot_window",
        "retry_read_only_metadata_fetch",
        "dead_letter_invalid_metadata_or_no_trusted_issuer",
        ["trust_changed_issuer_without_review", "ignore_expired_certificate", "log_private_key_material"],
        ["issuer", "metadata_url", "kid_count", "expires_at", "rotation_deadline", "manifest_hash", "alert_status"],
        ["OpenContextHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"],
        47,
        OIDC + [URLS["auth0.jwks"]],
        "Useful for continuous reliability monitoring of enterprise SSO.",
    ),
    action(
        "identity.mfa_enrollment_enforcement_check",
        "MFA Enrollment Enforcement Check",
        "security_compliance",
        "Check whether target users, admins, service owners, or risky sessions satisfy MFA enrollment and challenge policy before privileged action.",
        "Agents need a policy receipt before escalating, approving, or executing sensitive work for a user or session.",
        "MFAEnrollmentEnforcementCheckRequest.v1",
        "MFAEnrollmentEnforcementCheckReceipt.v1",
        ["cloud_function", "edge_function", "queue_worker", "local_function"],
        ["HTTP API", "MCP tool", "SDK", "event trigger"],
        "evaluate_subject_role_risk_and_mfa_state_against_privileged_action_policy",
        "deny_or_route_to_step_up_auth_when_mfa_context_is_missing",
        ["subject_verified", "role_risk_recorded", "mfa_policy_present", "mfa_state_checked", "decision_recorded"],
        "tenant + subject_hash + action + session_hash + policy_version",
        "retry_identity_state_fetch_not_privileged_action",
        "dead_letter_missing_subject_or_mfa_policy",
        ["approve_privileged_action_without_mfa_policy", "store_mfa_secret", "invent_mfa_status"],
        ["tenant", "subject_hash", "action", "role_risk", "mfa_state", "policy_version", "decision"],
        ["OpenHardeningHub", "OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub"],
        47,
        [URLS["openid.connect_core"], URLS["auth0.rbac"], URLS["okta.api_tokens"]],
        "General policy gate for privileged actions; no provider API required for the catalog candidate.",
    ),
    action(
        "identity.jit_access_request_approval",
        "Just In Time Access Request Approval",
        "human_approval_review",
        "Prepare time-bounded access requests with reason, approver, scope, expiry, break-glass status, risk, and automatic revocation plan.",
        "Agents should request temporary access with expiry and receipts rather than creating standing privileges.",
        "JITAccessRequestApprovalRequest.v1",
        "JITAccessRequestApprovalReceipt.v1",
        ["durable_workflow", "queue_worker", "cloud_function", "human_review"],
        ["dashboard action", "HTTP API", "MCP tool", "event trigger"],
        "collect_requester_target_scope_reason_duration_risk_and_approval_route",
        "deny_or_escalate_when_scope_duration_or_approver_policy_is_missing",
        ["requester_recorded", "scope_recorded", "duration_recorded", "approver_route_recorded", "revocation_plan_present"],
        "tenant + requester_hash + target_scope_hash + request_window + policy_version",
        "retry_approval_notification_and_evidence_collection_not_access_grant",
        "dead_letter_missing_approver_or_unbounded_duration",
        ["grant_permanent_access_as_jit", "skip_approver", "omit_revocation_plan"],
        ["tenant", "requester_hash", "scope_hash", "duration", "approver_hash", "approval_status", "revocation_due_at"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub", "OpenStateHub"],
        48,
        RBAC + [URLS["aws.iam.access_analyzer_policy_validation"]],
        "A governed workflow pattern for privileged agent operations.",
    ),
    action(
        "identity.access_review_campaign_packet",
        "Access Review Campaign Packet",
        "human_approval_review",
        "Assemble periodic access-review packets for owners with users, groups, roles, last use, sensitive resources, recommendations, and attestation receipts.",
        "Agents can prepare evidence for access reviews, but owners must attest to permissions and removals.",
        "AccessReviewCampaignPacketRequest.v1",
        "AccessReviewCampaignPacketReceipt.v1",
        ["cron_worker", "durable_workflow", "k8s_job", "human_review"],
        ["schedule", "dashboard action", "MCP tool", "CLI"],
        "snapshot_access_manifest_usage_and_owner_routes_then_generate_review_packets",
        "route_unowned_or_high_risk_access_to_security_review",
        ["owner_recorded", "review_scope_recorded", "access_manifest_hash_present", "last_use_summary_present", "attestation_route_recorded"],
        "tenant + review_scope + campaign_window + policy_version",
        "retry_read_only_manifest_and_usage_fetches",
        "dead_letter_missing_owner_or_manifest",
        ["auto_remove_or_grant_without_attestation", "export_sensitive_access_without_policy", "hide_privileged_roles"],
        ["tenant", "review_scope", "owner_hash", "principal_count", "privileged_count", "manifest_hash", "campaign_id"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenReconciliationHub", "OpenVerificationHub"],
        48,
        RBAC + AUDIT,
        "Core governance process that maps well to Teleon PurposeTasks.",
    ),
    action(
        "identity.policy_as_code_eval_gate",
        "Policy As Code Eval Gate",
        "benchmark_eval_harness",
        "Run policy-as-code tests against proposed authorization, admission, or compliance policies and emit pass, fail, diff, and fixture receipts.",
        "Agents need a deterministic eval gate before promoting policies that can block or allow production actions.",
        "PolicyAsCodeEvalGateRequest.v1",
        "PolicyAsCodeEvalGateReceipt.v1",
        ["local_job", "k8s_job", "cloud_function", "durable_workflow"],
        ["CLI", "MCP tool", "HTTP API", "dashboard action"],
        "run_policy_tests_against_versioned_fixtures_and_record_results",
        "block_promotion_and_route_failures_to_review",
        ["policy_version_present", "fixture_version_present", "test_count_recorded", "failure_count_recorded", "promotion_decision_recorded"],
        "policy_hash + fixture_hash + evaluator_version",
        "retry_deterministic_eval_once_when_environment_failure_is_detected",
        "dead_letter_missing_policy_fixture_or_evaluator",
        ["promote_policy_without_tests", "ignore_failed_deny_case", "mutate_live_policy_during_eval"],
        ["policy_hash", "fixture_hash", "test_count", "failure_count", "evaluator_version", "promotion_decision"],
        ["OpenBenchmarkHub", "OpenHarnessHub", "OpenVerificationHub", "OpenHardeningHub"],
        50,
        [URLS["opa.policy_testing"], URLS["opa.kubernetes_admission"], URLS["aws.iam.access_analyzer_policy_validation"]],
        "Direct match to Teleon's evidence-gated promotion model.",
    ),
    action(
        "identity.k8s_rbac_dry_run_review",
        "K8s RBAC Dry Run Review",
        "security_compliance",
        "Review Kubernetes Role, ClusterRole, RoleBinding, and ClusterRoleBinding changes with verb/resource/subject diff and escalation warnings.",
        "Agents changing clusters need a dry-run review before expanding workload or user permissions.",
        "K8sRBACDryRunReviewRequest.v1",
        "K8sRBACDryRunReviewReceipt.v1",
        ["k8s_job", "local_job", "cloud_function", "human_review"],
        ["CLI", "MCP tool", "dashboard action", "HTTP API"],
        "parse_k8s_rbac_manifest_compute_permission_diff_and_flag_escalations",
        "block_apply_and_route_to_cluster_admin_review",
        ["manifest_parsed", "subjects_recorded", "verb_resource_diff_present", "cluster_scope_checked", "apply_not_performed"],
        "cluster + manifest_hash + policy_version",
        "retry_manifest_parse_or_read_only_cluster_discovery",
        "dead_letter_invalid_manifest_or_unknown_cluster_policy",
        ["apply_rbac_change_during_review", "ignore_cluster_role_binding", "hide_escalated_verbs"],
        ["cluster", "manifest_hash", "role_count", "binding_count", "escalation_count", "policy_version", "approval_required"],
        ["OpenReviewHub", "OpenHarnessHub", "OpenHardeningHub", "OpenVerificationHub"],
        49,
        [URLS["kubernetes.rbac"], URLS["opa.kubernetes_admission"], URLS["opa.policy_testing"]],
        "K8s-specific identity/action boundary for runtime worker operations.",
    ),
    action(
        "identity.k8s_secret_inventory_receipt",
        "K8s Secret Inventory Receipt",
        "security_compliance",
        "Inventory Kubernetes Secret metadata, namespaces, types, references, age, owner labels, and rotation status without exporting secret values.",
        "Agents need to reason about secret hygiene and dependencies without reading or leaking secret payloads.",
        "K8sSecretInventoryRequest.v1",
        "K8sSecretInventoryReceipt.v1",
        ["k8s_job", "cron_worker", "local_job", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "dashboard action"],
        "collect_secret_metadata_references_owner_labels_and_rotation_policy_without_values",
        "route_unknown_owner_or_stale_secret_to_review",
        ["namespace_recorded", "secret_name_hash_recorded", "type_recorded", "owner_recorded", "values_not_exported", "rotation_status_recorded"],
        "cluster + namespace + secret_name_hash + snapshot_window",
        "retry_metadata_only_cluster_read",
        "dead_letter_cluster_unreachable_or_policy_missing",
        ["export_secret_value", "log_secret_data", "auto_delete_secret_without_owner_review"],
        ["cluster", "namespace", "secret_name_hash", "type", "owner_hash", "age_days", "rotation_status"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenStateHub", "OpenReviewHub"],
        48,
        [URLS["kubernetes.secrets"], URLS["vault.secrets_engines"], URLS["github.secret_scanning.concepts"]],
        "Bridges K8s runtime inventory with safe secret-governance receipts.",
    ),
    action(
        "identity.secret_rotation_proposal",
        "Secret Rotation Proposal",
        "human_approval_review",
        "Prepare secret rotation proposals with affected services, lease/TTL, owners, rollout plan, backout plan, dependency checks, and approval receipts.",
        "Agents can plan rotations, but secret revocation or replacement needs owner approval and dependent-service evidence.",
        "SecretRotationProposalRequest.v1",
        "SecretRotationProposalReceipt.v1",
        ["durable_workflow", "queue_worker", "k8s_job", "human_review"],
        ["dashboard action", "MCP tool", "CLI", "event trigger"],
        "collect_secret_metadata_dependencies_ttl_owner_and_rollout_backout_plan",
        "block_rotation_or_revocation_until_approval_and_dependency_evidence_exist",
        ["owner_recorded", "dependency_count_recorded", "ttl_or_lease_recorded", "rollout_plan_present", "backout_plan_present", "approval_route_recorded"],
        "secret_handle_hash + rotation_reason + policy_version + request_id",
        "retry_metadata_and_dependency_collection_not_secret_mutation",
        "dead_letter_missing_owner_or_unbounded_rollout_risk",
        ["rotate_without_owner_approval", "revoke_without_backout_plan", "expose_secret_value"],
        ["secret_handle_hash", "owner_hash", "dependency_count", "ttl", "rotation_reason", "approval_status", "rollout_hash"],
        ["OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub", "OpenStateHub"],
        48,
        SECRETS,
        "Proposal-first path for sensitive secret lifecycle work.",
    ),
    action(
        "identity.secret_scanning_alert_route",
        "Identity Secret Scanning Alert Route",
        "notification_alerting",
        "Route secret scanning alerts into owner triage, validity check, revocation proposal, rotation plan, and incident evidence workflows.",
        "Agents need a safe alert workflow that avoids echoing leaked secret material while still producing remediation evidence.",
        "SecretScanningAlertRouteRequest.v1",
        "SecretScanningAlertRouteReceipt.v1",
        ["queue_worker", "cloud_function", "durable_workflow", "human_review"],
        ["webhook", "event trigger", "MCP tool", "dashboard action"],
        "classify_secret_alert_provider_owner_scope_and_required_response_without_revealing_secret",
        "route_high_confidence_or_active_secret_to_incident_review",
        ["alert_id_present", "secret_type_recorded", "owner_route_recorded", "raw_secret_not_logged", "remediation_route_recorded"],
        "provider + alert_id + repository_or_asset_hash",
        "retry_alert_metadata_fetch_or_ticket_delivery",
        "dead_letter_missing_owner_or_unknown_secret_type",
        ["print_secret_value", "dismiss_without_receipt", "auto_revoke_without_owner_or_breakglass_policy"],
        ["provider", "alert_id", "asset_hash", "secret_type", "owner_hash", "severity", "remediation_route"],
        ["OpenHardeningHub", "OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub"],
        49,
        [URLS["github.secret_scanning.concepts"], URLS["github.personal_access_tokens"], URLS["vault.lease"]],
        "Refines the existing secret-scanning concept into an identity-governance action.",
    ),
    action(
        "identity.break_glass_access_receipt",
        "Break Glass Access Receipt",
        "human_approval_review",
        "Record emergency access request, reason, approver, scope, start/end time, compensating controls, audit links, and mandatory post-review receipt.",
        "Agents need a governed emergency-access lane that is auditable and time-bounded, not an informal privilege bypass.",
        "BreakGlassAccessReceiptRequest.v1",
        "BreakGlassAccessReceipt.v1",
        ["durable_workflow", "queue_worker", "human_review", "cloud_function"],
        ["dashboard action", "HTTP API", "MCP tool", "event trigger"],
        "validate_breakglass_policy_record_reason_scope_duration_approver_and_post_review_plan",
        "deny_or_escalate_when_scope_duration_or_audit_route_is_missing",
        ["emergency_reason_recorded", "scope_recorded", "approver_recorded", "expiry_recorded", "audit_route_recorded", "post_review_required"],
        "tenant + requester_hash + scope_hash + incident_id + policy_version",
        "retry_notification_and_audit_receipt_delivery_not_unbounded_access",
        "dead_letter_missing_approver_or_expiry",
        ["grant_open_ended_emergency_access", "omit_audit_link", "skip_post_review"],
        ["tenant", "incident_id", "requester_hash", "scope_hash", "approver_hash", "expires_at", "post_review_due_at"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"],
        48,
        RBAC + AUDIT,
        "Safety-critical human-boundary action for real operations.",
    ),
]


QUARANTINE = [
    {
        "item": "OAuth or OIDC callback exchange without state, nonce, redirect URI, issuer, client, and token-response verification",
        "url": "https://openid.net/specs/openid-connect-core-1_0.html",
        "reason": "Callback handling creates sessions; accepting unverified authorization responses can allow login CSRF, token substitution, issuer confusion, or session fixation.",
        "risk": "unsafe",
        "safe_alternative": "Use an OAuth/OIDC callback verification worker that validates state, nonce, issuer, redirect URI, client, and token response before session creation.",
    },
    {
        "item": "permission grant, role change, scope expansion, or group membership change without least-privilege diff, approval, and rollback receipt",
        "url": "https://auth0.com/docs/manage-users/access-control/rbac",
        "reason": "Access expansion changes security boundaries and can affect many tenants, systems, or workloads.",
        "risk": "destructive",
        "safe_alternative": "Generate a role-change approval pack with diff, blast radius, approver, expiry if temporary, and rollback evidence.",
    },
    {
        "item": "SCIM provisioning action that deletes, deactivates, or removes group membership without source authority and reconciliation evidence",
        "url": "https://www.rfc-editor.org/rfc/rfc7644",
        "reason": "Directory lifecycle events can disable user access or remove group-based permissions; destructive state changes require source authority and diff receipts.",
        "risk": "destructive",
        "safe_alternative": "Run SCIM user and group sync through a reconciliation worker with resource versions, source authority, access-impact diff, and review routes.",
    },
    {
        "item": "tenant-isolation bypass, cross-tenant token/session use, or raw tenant PII export without boundary and policy receipts",
        "url": "https://auth0.com/docs/manage-users/access-control/rbac",
        "reason": "Multi-tenant SaaS systems need explicit tenant context checks before reads, writes, exports, or agent actions.",
        "risk": "privacy",
        "safe_alternative": "Use a tenant-boundary access check that compares subject, token, resource, data partition, and policy context before action.",
    },
    {
        "item": "secret rotation, revocation, inventory, or alert remediation automation that exposes secret values or acts without owner approval and rollout/backout evidence",
        "url": "https://developer.hashicorp.com/vault/docs/secrets",
        "reason": "Secret lifecycle actions can break dependent services or leak credentials if raw values are exported or ownership is unclear.",
        "risk": "secret_leak",
        "safe_alternative": "Use metadata-only secret inventory, secret-scanning alert routing, and owner-approved rotation proposals with dependency, rollout, and backout receipts.",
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
    marker = "## Batch 14 - Identity, access, RBAC, SCIM, audit, and secrets sources"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(
            text.rstrip()
            + f"\n\n{marker}\n\n"
            + "Official sources used for OAuth/OIDC, JWKS, SCIM, RBAC, IAM policy evaluation, audit logs, Kubernetes authorization and secrets, Vault leases, secret scanning, and policy-as-code worker patterns.\n\n"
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
        "OAuth callback verify exchange",
        "OIDC discovery JWKS snapshot",
        "JWT claim validation receipt",
        "session token rotation receipt",
        "SCIM user provision sync",
        "SCIM group membership sync",
        "RBAC policy snapshot",
        "permission decision receipt",
        "role change approval pack",
        "identity audit log event ingest",
        "identity audit log retention export pack",
        "tenant boundary access check",
        "API key lifecycle sync",
        "service account scope review",
        "SSO metadata certificate monitor",
        "MFA enrollment enforcement check",
        "JIT access request approval",
        "access review campaign packet",
        "policy as code eval gate",
        "K8s RBAC dry run review",
        "K8s secret inventory receipt",
        "secret rotation proposal",
        "identity secret scanning alert route",
        "break glass access receipt",
    ]
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(
        ROOT / "catalog" / "workflow-patterns.json",
        "common-capability-actions.workflow_patterns.v1",
        "patterns",
        [
            "OAuth callback to session verification workflow",
            "SCIM directory lifecycle reconciliation workflow",
            "role change approval workflow",
            "JIT access request approval workflow",
            "access review attestation workflow",
            "secret rotation proposal workflow",
            "break glass access workflow",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "cloud-function-patterns.json",
        "common-capability-actions.cloud_function_patterns.v1",
        "patterns",
        [
            "OAuth callback endpoint",
            "SCIM webhook or endpoint receiver",
            "permission decision endpoint",
            "identity audit event endpoint",
            "secret scanning alert endpoint",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "k8s-worker-patterns.json",
        "common-capability-actions.k8s_worker_patterns.v1",
        "patterns",
        [
            "RBAC manifest dry-run review job",
            "K8s secret metadata inventory job",
            "policy-as-code eval job",
            "SCIM reconciliation worker",
            "identity audit retention export job",
        ],
    )
    write_json(
        ROOT / "catalog" / "identity-access-patterns.json",
        {
            "schema": "common-capability-actions.identity_access_patterns.v1",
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


def write_identity_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{a['action_id']}` ({a['teleon_fit_score']}/50): {a['one_liner']}" for a in ACTIONS)
    top_lines = "\n".join(f"- `{a['action_id']}` - {a['display_name']}" for a in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "identity-access-governance-worker-actions.md").write_text(
        f"""# Identity, Access, RBAC, SCIM, Audit, And Secrets Worker Actions

Batch completed: `{NOW}`

This slice catalogs OAuth/OIDC login boundaries, token and JWKS validation,
SCIM provisioning, RBAC/IAM permission decisions, audit-log evidence,
tenant-boundary checks, service-account review, policy-as-code gates,
Kubernetes RBAC/secrets reviews, secret rotation proposals, and break-glass
access workflows that can become Teleon CapabilityTasks.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Identity tasks are ideal CapabilityTasks because they combine stable
  contracts, high blast radius, deterministic policy checks, evidence receipts,
  and human approval boundaries.
- OAuth/OIDC, JWT, SCIM, RBAC, IAM, and K8s authorization should be split into
  small reusable capabilities rather than solved repeatedly inside agent
  prompts.
- Access expansion, group membership removal, SCIM deactivation, secret
  rotation, and break-glass access should be proposal-first and approval-gated.
- Agents should receive receipts and decisions, not raw tokens, raw secrets,
  unbounded audit exports, or informal cross-tenant access.

## Honest Gaps

- No identity provider, cloud IAM, K8s cluster, Vault server, GitHub API,
  SCIM endpoint, OAuth endpoint, audit-log API, or paid API was called.
- No accounts, groups, roles, tokens, sessions, secrets, policies, clusters, or
  access grants were created, modified, revoked, exported, or deleted.
- Sources were used as public documentation starting points, not as proof that
  any vendor integration is implemented locally.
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

Current status: fourteen bounded research batches complete.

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

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

The strongest Teleon candidates now include permission decision receipts, JWT
claim validation, OAuth callback verification, SCIM user provisioning, tenant
boundary access checks, policy-as-code eval gates, billing webhook
verification, subscription lifecycle sync, entitlement access reconciliation,
usage meter event ingest, feature flag evaluation receipts, experiment
assignment receipts, browser render snapshots, visual diff assertions, lineage
event capture, artifact attestation verification, secret scanning alert
routing, MCP tool visibility policy, structured-output validation, stable vector
upserts, and source-handle checks.

Strategic finding:

Identity and access governance are strong Teleon territory because each action
has a stable intent, measurable contract, high failure cost, portable runtime
shape, and clear evidence boundary. Agents should call governed capabilities
for auth, permission, SCIM, RBAC, tenant, secret, and audit tasks instead of
reasoning over raw tokens, raw secrets, or unbounded policy context.

No packages were installed. No browsers, crawlers, containers, cloud resources,
secrets, paid APIs, identity-provider APIs, cloud IAM APIs, K8s clusters, Vault
servers, GitHub APIs, SCIM endpoints, OAuth endpoints, or untrusted code were
used by this batch.
"""
    )


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state["current_slice"] = "identity, auth, permissions, RBAC, SCIM, audit trails, tenant isolation, secrets, and access-governance worker actions"
    state["last_batch_completed_at"] = NOW
    state["last_updated"] = NOW
    state["current_batch"] = 14
    state["capability_action_count"] = len(actions)
    state["source_count"] = source_count
    state["quarantine_count"] = quarantine_count
    state["next_slice"] = "privacy, data governance, retention, DLP, consent enforcement, and cross-border data worker actions"
    state["batch_14"] = {
        "slice": "identity, auth, permissions, RBAC, SCIM, audit trails, tenant isolation, secrets, and access-governance worker actions",
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": "reports/identity-access-governance-worker-actions.md",
        "source_focus": [
            "OAuth 2.0, OpenID Connect Core, OpenID Connect Discovery, and JSON Web Key standards",
            "SCIM RFCs, Okta SCIM concepts, and WorkOS Directory Sync",
            "Auth0 RBAC and JWKS guidance",
            "Kubernetes RBAC and Secrets",
            "AWS IAM policy evaluation and Access Analyzer policy validation",
            "Google Cloud IAM audit logs and Microsoft Entra audit logs",
            "HashiCorp Vault secrets engines and leases",
            "GitHub secret scanning and personal access tokens",
            "Open Policy Agent policy testing and Kubernetes admission control",
        ],
    }
    state["last_batch"] = {
        "batch": 14,
        "completed_at": NOW,
        "slice": state["batch_14"]["slice"],
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": state["batch_14"]["primary_report"],
        "source_focus": state["batch_14"]["source_focus"],
    }
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 14 - Identity, access, RBAC, SCIM, audit, and secrets worker actions"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(
            text.rstrip()
            + f"""

{marker}

Completed: `{NOW}`

Research slice: identity, auth, permissions, RBAC, SCIM, audit trails, tenant
isolation, secrets, and access-governance worker actions.

New actions added: {len(ACTIONS)}.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/identity-access-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/identity-access-governance-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- OAuth/OIDC callbacks, JWT validation, and JWKS freshness should be separate
  deterministic capabilities with denial receipts, not prompt-only reasoning.
- SCIM user and group lifecycle changes must preserve source authority,
  resource versions, access-impact diffs, and review routes for destructive
  updates.
- Permission decisions, tenant-boundary checks, RBAC snapshots, and K8s RBAC
  dry-runs are reusable gates that map directly to Teleon CapabilityTasks.
- Secrets work should be metadata-first and proposal-first; agents should not
  export raw secrets or rotate/revoke credentials without owner approval,
  dependency evidence, and backout plans.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No identity provider, cloud IAM, K8s cluster, Vault server, GitHub API,
  SCIM endpoint, OAuth endpoint, audit-log API, or paid API was called.
- No accounts, groups, roles, tokens, sessions, secrets, policies, clusters, or
  access grants were created, modified, revoked, exported, or deleted.

Next research slice: privacy, data governance, retention, DLP, consent
enforcement, and cross-border data worker actions.
"""
        )

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 14" not in status_text:
        status_path.write_text(
            status_text.rstrip()
            + f"""

## Batch 14

Completed identity, auth, permissions, RBAC, SCIM, audit trails, tenant
isolation, secrets, and access-governance worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/identity-access-governance-worker-actions.md
```

New high-fit identity/access candidates:

- `identity.oauth_callback_verify_exchange`
- `identity.jwt_claim_validation_receipt`
- `identity.scim_user_provision_sync`
- `identity.permission_decision_receipt`
- `identity.tenant_boundary_access_check`
- `identity.policy_as_code_eval_gate`
- `identity.k8s_rbac_dry_run_review`
- `identity.rbac_policy_snapshot`
- `identity.secret_scanning_alert_route`
- `identity.break_glass_access_receipt`

Next recommended slice:

```text
privacy, data governance, retention, DLP, consent enforcement, and cross-border
data worker actions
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
    write_identity_report()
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
                "batch": 14,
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
