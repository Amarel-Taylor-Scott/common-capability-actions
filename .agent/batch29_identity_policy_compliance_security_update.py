#!/usr/bin/env python3
"""Append Batch 29 identity, access, secrets, policy, compliance, and security-review actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T01:06:24Z"
BATCH = 29
SLICE = "identity, access, secrets, policy, compliance, and security-review worker actions"
NEXT_SLICE = "finance, billing, payments, invoicing, tax, procurement, and accounting worker actions"

SCORE_FIELDS = ["frequency", "contract_clarity", "determinism", "token_savings", "runtime_portability", "evaluation_clarity", "safety_governance_need", "revenue_potential", "open_source_availability", "demoability"]

SOURCES = [
    ("oauth.introspection", "RFC 7662: OAuth 2.0 Token Introspection", "https://www.rfc-editor.org/rfc/rfc7662", "IETF / RFC Editor", "OAuth token active-state and metadata introspection."),
    ("oauth.revocation", "RFC 7009: OAuth 2.0 Token Revocation", "https://www.rfc-editor.org/rfc/rfc7009", "IETF / RFC Editor", "OAuth token revocation endpoint specification."),
    ("oauth.metadata", "RFC 8414: OAuth 2.0 Authorization Server Metadata", "https://www.rfc-editor.org/rfc/rfc8414", "IETF / RFC Editor", "OAuth authorization-server metadata and well-known discovery."),
    ("webauthn.level3", "Web Authentication Level 3", "https://www.w3.org/TR/webauthn-3/", "W3C", "W3C WebAuthn specification for public key credentials, registration, and assertions."),
    ("saml.core", "SAML 2.0 Core", "https://docs.oasis-open.org/security/saml/v2.0/saml-core-2.0-os.pdf", "OASIS", "OASIS SAML 2.0 core specification."),
    ("oidc.frontchannel_logout", "OpenID Connect Front-Channel Logout 1.0", "https://openid.net/specs/openid-connect-frontchannel-1_0.html", "OpenID Foundation", "OpenID Connect front-channel logout specification."),
    ("oidc.rp_logout", "OpenID Connect RP-Initiated Logout 1.0", "https://openid.net/specs/openid-connect-rpinitiated-1_0.html", "OpenID Foundation", "OpenID Connect RP-initiated logout specification."),
    ("cedar.docs", "Cedar Policy Language Reference Guide", "https://docs.cedarpolicy.com/", "Cedar", "Cedar policy language documentation for authorization policies, entities, context, schemas, and decisions."),
    ("aws.verified_permissions", "Amazon Verified Permissions", "https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/what-is-avp.html", "Amazon Web Services", "AWS managed authorization service using Cedar policies."),
    ("opa.policy_testing", "OPA Policy Testing", "https://www.openpolicyagent.org/docs/policy-testing", "Open Policy Agent", "OPA policy testing documentation."),
    ("opa.policy_language", "OPA Policy Language", "https://www.openpolicyagent.org/docs/policy-language", "Open Policy Agent", "OPA/Rego policy language documentation."),
    ("entra.conditional_access", "Microsoft Entra Conditional Access", "https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview", "Microsoft Learn", "Conditional Access policy engine and access signals."),
    ("entra.pim", "Microsoft Entra Privileged Identity Management", "https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure", "Microsoft Learn", "PIM just-in-time, time-bound, approval-based privileged access documentation."),
    ("aws.access_analyzer_policy_generation", "IAM Access Analyzer policy generation", "https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-generation.html", "Amazon Web Services", "IAM Access Analyzer policy generation from access activity."),
    ("gcp.iam_recommender", "Google Cloud role recommendations", "https://docs.cloud.google.com/policy-intelligence/docs/role-recommendations-overview", "Google Cloud", "IAM role recommendation overview."),
    ("spicedb.schema", "SpiceDB Schema Language Reference", "https://authzed.com/docs/spicedb/concepts/schema", "AuthZed", "SpiceDB schema language and permission model documentation."),
    ("spicedb.relationships", "SpiceDB Relationships", "https://authzed.com/docs/spicedb/concepts/relationships", "AuthZed", "SpiceDB relationship tuple documentation."),
    ("external_secrets.docs", "External Secrets Operator", "https://external-secrets.io/latest/", "External Secrets Operator", "Kubernetes operator for syncing external secret managers into Kubernetes Secrets."),
    ("sops.docs", "SOPS: Secrets OPerationS", "https://getsops.io/docs/", "SOPS", "SOPS encrypted-file docs for KMS, age, PGP, config, rotation, and auditing."),
    ("vault.audit", "Vault Audit Devices", "https://developer.hashicorp.com/vault/docs/audit", "HashiCorp", "Vault audit device documentation."),
    ("vault.response_wrapping", "Vault Response Wrapping", "https://developer.hashicorp.com/vault/docs/concepts/response-wrapping", "HashiCorp", "Vault response wrapping, TTL, and unwrap behavior documentation."),
    ("nist.80053", "NIST SP 800-53 Rev. 5", "https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final", "NIST", "NIST control catalog for security and privacy controls."),
    ("nist.oscal", "OSCAL", "https://pages.nist.gov/OSCAL/", "NIST", "Open Security Controls Assessment Language documentation."),
    ("cis.controls", "CIS Critical Security Controls", "https://www.cisecurity.org/controls/cis-controls-list", "Center for Internet Security", "CIS Critical Security Controls list."),
    ("slsa.about", "About SLSA", "https://slsa.dev/spec/v1.1/about", "SLSA", "Supply-chain Levels for Software Artifacts overview."),
    ("sigstore.rekor", "Sigstore Rekor", "https://docs.sigstore.dev/logging/overview/", "Sigstore", "Sigstore transparency log documentation."),
    ("spdx.specifications", "SPDX Specifications", "https://spdx.dev/use/specifications/", "SPDX", "SPDX specification documentation."),
    ("cyclonedx.sbom", "CycloneDX SBOM", "https://cyclonedx.org/capabilities/sbom/", "CycloneDX", "CycloneDX SBOM capability documentation."),
    ("nist.80063b", "NIST SP 800-63B", "https://pages.nist.gov/800-63-4/sp800-63b.html", "NIST", "Digital identity authenticator and lifecycle guidance."),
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
    receipts = list(spec.get("receipts", ["scope_hash", "policy_hash", "decision"]))
    return {
        "action_id": action_id,
        "display_name": str(spec["name"]),
        "category": str(spec["cat"]),
        "one_liner": str(spec["one"]),
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["MCP tool", "HTTP API", "CLI", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_identity_policy_security_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_privilege_expansion_sensitive_data_or_policy_exception_to_human_review")),
        "success_criteria": list(spec.get("success", [f"{receipts[0]}_recorded", "source_handles_recorded", "decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "scope_hash + policy_hash + request_window")),
        "retry_strategy": "retry_read_only_identity_policy_security_worker_with_same_scope_and_policy_hash",
        "dlq_strategy": "dead_letter_unverifiable_privilege_expanding_or_policy_blocked_record_after_retry_budget",
        "security_policy": {"secrets_required": False, "forbidden": list(spec.get("forbidden", ["expose_raw_secret_or_token", "apply_policy_change_without_approval", "hide_privilege_expansion"]))},
        "receipt_fields": receipts,
        "openhubs": list(spec.get("hubs", ["OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "identity.saml_assertion_metadata_validation_receipt", "name": "SAML Assertion Metadata Validation Receipt", "cat": "data_validation", "score": 49, "sources": ["saml.core"], "one": "Validate SAML issuer, audience, subject, conditions, attributes, signature, certificate, clock skew, and metadata freshness before session creation.", "problem": "Agents need SAML receipt evidence before trusting federated login or enterprise SSO attributes.", "receipts": ["issuer", "audience", "subject_hash", "certificate_fingerprint", "decision"], "forbidden": ["accept_unsigned_assertion", "ignore_audience_or_recipient", "log_full_subject_attributes"]},
    {"id": "identity.oauth_introspection_revocation_lifecycle_receipt", "name": "OAuth Introspection Revocation Lifecycle Receipt", "cat": "context_verification", "score": 50, "sources": ["oauth.introspection", "oauth.revocation", "oauth.metadata"], "one": "Record token introspection active state, scopes, client, subject, expiry, revocation endpoint, revocation status, and cache policy without exposing token values.", "problem": "Agents need token-state evidence without seeing or replaying bearer tokens.", "receipts": ["token_handle_hash", "active", "scope_hash", "expires_at", "revocation_status"], "forbidden": ["log_raw_token", "cache_active_state_past_expiry", "revoke_without_owner_or_impact_review"], "idem": "token_handle_hash + auth_server_metadata_hash + request_window"},
    {"id": "identity.webauthn_registration_attestation_policy_check", "name": "WebAuthn Registration Attestation Policy Check", "cat": "security_compliance", "score": 49, "sources": ["webauthn.level3", "nist.80063b"], "one": "Check WebAuthn credential creation, challenge, rpId, origin, user verification, attestation conveyance, authenticator data, and backup eligibility policy.", "problem": "Agents need passkey registration evidence before allowing privileged authenticator enrollment.", "receipts": ["rp_id", "origin_hash", "credential_id_hash", "user_verification", "decision"], "forbidden": ["accept_replayed_challenge", "store_private_key_material", "ignore_origin_or_rpid_mismatch"], "idem": "credential_id_hash + challenge_hash + rp_id + policy_hash"},
    {"id": "identity.webauthn_assertion_step_up_receipt", "name": "WebAuthn Assertion Step-Up Receipt", "cat": "context_verification", "score": 49, "sources": ["webauthn.level3", "nist.80063b"], "one": "Validate WebAuthn assertion challenge, rpId hash, origin, user presence, user verification, signature counter, and risk-based step-up decision.", "problem": "Agents need strong-auth receipts before approving high-risk or privileged actions.", "receipts": ["credential_id_hash", "challenge_hash", "user_verified", "sign_count", "decision"], "forbidden": ["reuse_challenge", "skip_user_verification_for_privileged_action", "log_authenticator_secret"]},
    {"id": "identity.oidc_logout_session_revocation_receipt", "name": "OIDC Logout Session Revocation Receipt", "cat": "workflow_orchestration", "score": 47, "sources": ["oidc.frontchannel_logout", "oidc.rp_logout", "oauth.revocation"], "one": "Record RP-initiated/front-channel logout request, issuer, client, sid/session, post-logout redirect, token revocation state, and local session cleanup.", "problem": "Agents need logout and session cleanup evidence before declaring access terminated.", "receipts": ["issuer", "client_id_hash", "sid_hash", "logout_flow", "cleanup_status"], "forbidden": ["treat_browser_logout_as_token_revocation", "redirect_to_unapproved_uri", "hide_failed_session_cleanup"]},
    {"id": "identity.conditional_access_policy_coverage_diff", "name": "Conditional Access Policy Coverage Diff", "cat": "security_compliance", "score": 49, "sources": ["entra.conditional_access"], "one": "Compare Conditional Access policy coverage for users, groups, applications, agents, devices, risk signals, grant controls, report-only state, and exclusions.", "problem": "Agents need coverage diff receipts before suggesting access-policy changes.", "receipts": ["tenant_hash", "policy_count", "covered_app_count", "exclusion_count", "decision"], "forbidden": ["enable_block_policy_without_report_only_review", "ignore_break_glass_exclusion", "hide_uncovered_admin_app"], "idem": "tenant_hash + policy_snapshot_hash + coverage_window"},
    {"id": "identity.privileged_access_activation_review_pack", "name": "Privileged Access Activation Review Pack", "cat": "human_approval_review", "score": 50, "sources": ["entra.pim", "nist.80063b"], "one": "Prepare privileged role activation evidence with eligible assignment, justification, MFA, approver, time bounds, notification, audit history, and auto-expiry.", "problem": "Agents need JIT privilege receipts before allowing sensitive administrative work.", "receipts": ["principal_hash", "role", "justification_hash", "expires_at", "decision"], "forbidden": ["activate_without_justification", "skip_mfa_for_privileged_role", "grant_permanent_admin_without_review"], "idem": "principal_hash + role + activation_window + policy_hash"},
    {"id": "identity.account_recovery_factor_risk_packet", "name": "Account Recovery Factor Risk Packet", "cat": "human_approval_review", "score": 47, "sources": ["nist.80063b", "webauthn.level3"], "one": "Review account recovery requests with enrolled authenticators, recovery factors, recent risk signals, lockout state, helpdesk evidence, and step-up outcome.", "problem": "Agents need recovery-risk evidence before resetting factors or re-enrolling authenticators.", "receipts": ["account_hash", "factor_count", "risk_signal_count", "helpdesk_ticket_hash", "decision"], "forbidden": ["reset_factor_without_identity_proofing", "reveal_recovery_secret", "bypass_recent_compromise_signal"]},
    {"id": "access.cedar_schema_policy_validation_gate", "name": "Cedar Schema Policy Validation Gate", "cat": "data_validation", "score": 50, "sources": ["cedar.docs", "aws.verified_permissions"], "one": "Validate Cedar schema, entity types, actions, context shape, policy syntax, policy templates, and validation warnings before policy promotion.", "problem": "Agents need authorization-policy validation evidence before changing app permissions.", "receipts": ["schema_hash", "policy_set_hash", "template_count", "warning_count", "decision"], "forbidden": ["promote_unvalidated_policy", "ignore_schema_warning", "mix_mutable_identifiers_without_review"], "idem": "schema_hash + policy_set_hash + cedar_version"},
    {"id": "access.cedar_authorization_decision_receipt", "name": "Cedar Authorization Decision Receipt", "cat": "context_verification", "score": 50, "sources": ["cedar.docs", "aws.verified_permissions"], "one": "Record Cedar principal, action, resource, context, entity graph, policy set, determining policies, and allow/deny decision receipt.", "problem": "Agents need inspectable authorization decisions instead of re-reasoning about access from prose.", "receipts": ["principal_hash", "action", "resource_hash", "policy_set_hash", "decision"], "forbidden": ["perform_action_without_decision_receipt", "hide_determining_policy", "include_private_context_without_scope"]},
    {"id": "access.verified_permissions_policy_store_review", "name": "Verified Permissions Policy Store Review", "cat": "security_compliance", "score": 48, "sources": ["aws.verified_permissions", "cedar.docs"], "one": "Review policy store schema, identity source, application namespace, static/template-linked policies, decision logs, and test coverage before use.", "problem": "Agents need policy-store configuration evidence before relying on managed authorization services.", "receipts": ["policy_store_hash", "schema_hash", "identity_source_count", "policy_count", "decision"], "forbidden": ["trust_policy_store_without_schema", "hide_identity_source_change", "skip_test_coverage"]},
    {"id": "access.opa_rego_unit_test_coverage_gate", "name": "OPA Rego Unit Test Coverage Gate", "cat": "benchmark_eval_harness", "score": 49, "sources": ["opa.policy_testing", "opa.policy_language"], "one": "Run or review Rego policy unit tests, input fixtures, coverage, denied/allowed cases, bundle hash, and promotion decision.", "problem": "Agents need policy-as-code test evidence before deploying OPA bundles or admission checks.", "receipts": ["bundle_hash", "test_count", "coverage", "failure_count", "decision"], "forbidden": ["deploy_policy_bundle_without_tests", "hide_failed_deny_case", "change_data_document_without_receipt"], "runtimes": ["local_job", "k8s_job", "queue_worker", "human_review"]},
    {"id": "access.aws_access_analyzer_generated_policy_review", "name": "AWS Access Analyzer Generated Policy Review", "cat": "security_compliance", "score": 48, "sources": ["aws.access_analyzer_policy_generation"], "one": "Review generated IAM policy from access activity with CloudTrail window, used actions, unused actions, resource scope, service role, and approval decision.", "problem": "Agents need least-privilege evidence before replacing broad IAM policies.", "receipts": ["principal_hash", "activity_window", "generated_policy_hash", "unused_action_count", "decision"], "forbidden": ["apply_generated_policy_without_review", "ignore_activity_window_limits", "drop_denied_actions_context"], "runtimes": ["local_function", "cloud_function", "human_review"]},
    {"id": "access.gcp_iam_recommender_least_privilege_pack", "name": "GCP IAM Recommender Least Privilege Pack", "cat": "security_compliance", "score": 48, "sources": ["gcp.iam_recommender"], "one": "Review IAM role recommendations with current role, recommended role, permission delta, observation period, impact, rollback, and owner approval.", "problem": "Agents need recommendation receipts before reducing or changing cloud access.", "receipts": ["resource_hash", "principal_hash", "current_role", "recommended_role", "decision"], "forbidden": ["apply_recommendation_without_owner", "ignore_observation_period", "remove_permission_without_rollback"]},
    {"id": "access.spicedb_relationship_tuple_snapshot", "name": "SpiceDB Relationship Tuple Snapshot", "cat": "context_verification", "score": 49, "sources": ["spicedb.schema", "spicedb.relationships"], "one": "Snapshot SpiceDB schema, relationship tuples, caveats, resource types, subject relations, revision token, and check-permission evidence.", "problem": "Agents need relationship-based access evidence for fine-grained authorization and RAG permission filters.", "receipts": ["schema_hash", "tuple_count", "caveat_count", "revision_token_hash", "decision"], "forbidden": ["mutate_relationships_without_receipt", "ignore_caveat_context", "answer_rag_from_unauthorized_tuple"], "idem": "schema_hash + tuple_snapshot_hash + revision_token_hash"},
    {"id": "secrets.vault_audit_device_integrity_check", "name": "Vault Audit Device Integrity Check", "cat": "security_compliance", "score": 49, "sources": ["vault.audit"], "one": "Check Vault audit devices, enabled sinks, hashing policy, log delivery status, gap windows, request IDs, and integrity evidence.", "problem": "Agents need audit-device receipts before trusting secret-access histories.", "receipts": ["vault_cluster_hash", "audit_device_count", "sink_status", "gap_count", "decision"], "forbidden": ["disable_audit_device_without_approval", "trust_secret_history_without_audit", "export_raw_sensitive_payload"]},
    {"id": "secrets.vault_response_wrapping_ttl_review", "name": "Vault Response Wrapping TTL Review", "cat": "workflow_orchestration", "score": 48, "sources": ["vault.response_wrapping", "vault.audit"], "one": "Review response-wrapping token TTL, single-use unwrap status, creation path, consumer identity, audit handle, and expiry decision.", "problem": "Agents need wrapped-secret delivery evidence without seeing the wrapped payload.", "receipts": ["wrapping_token_hash", "ttl_seconds", "consumer_hash", "unwrap_status", "decision"], "forbidden": ["unwrap_secret_into_agent_context", "extend_wrapping_ttl_without_owner", "reuse_single_use_wrapping_token"]},
    {"id": "secrets.external_secret_sync_status_receipt", "name": "External Secret Sync Status Receipt", "cat": "context_freshness", "score": 49, "sources": ["external_secrets.docs"], "one": "Record ExternalSecret, SecretStore, provider, refresh interval, target Secret, condition status, controller class, last sync, and drift decision.", "problem": "Agents need secret-sync freshness evidence before blaming workloads or rotating upstream secrets.", "receipts": ["external_secret_name", "provider", "refresh_interval", "last_sync_time", "decision"], "forbidden": ["print_synced_secret_value", "ignore_failed_sync_condition", "cross_namespace_secretstore_without_review"], "runtimes": ["k8s_job", "local_function", "queue_worker", "cloud_function"]},
    {"id": "secrets.sops_encrypted_file_policy_check", "name": "SOPS Encrypted File Policy Check", "cat": "data_validation", "score": 48, "sources": ["sops.docs"], "one": "Validate SOPS encrypted-file metadata, KMS/age/PGP recipients, creation rules, MAC, key groups, rotation state, and decrypt-permission policy.", "problem": "Agents need encrypted-file receipts before editing or deploying secret-bearing config files.", "receipts": ["file_hash", "recipient_count", "kms_context_hash", "mac_status", "decision"], "forbidden": ["decrypt_secret_file_into_agent_context", "remove_recipient_without_review", "ignore_mac_failure"], "runtimes": ["local_function", "ci_job", "queue_worker", "human_review"]},
    {"id": "compliance.oscal_control_evidence_packet", "name": "OSCAL Control Evidence Packet", "cat": "security_compliance", "score": 50, "sources": ["nist.oscal", "nist.80053"], "one": "Package control implementation evidence as OSCAL-style catalog/profile/component/assessment fields with source handles, dates, and assessor decisions.", "problem": "Agents need machine-readable compliance evidence instead of ad hoc audit prose.", "receipts": ["control_id", "profile_hash", "evidence_count", "assessment_status", "decision"], "forbidden": ["claim_control_satisfied_without_evidence", "map_control_without_scope", "hide_stale_evidence"], "runtimes": ["local_function", "queue_worker", "durable_workflow", "human_review"]},
    {"id": "compliance.nist_control_mapping_receipt", "name": "NIST Control Mapping Receipt", "cat": "context_verification", "score": 48, "sources": ["nist.80053", "nist.oscal"], "one": "Map system evidence to NIST SP 800-53 controls with control family, implementation statement, assessment objective, related controls, and freshness.", "problem": "Agents need auditable control mappings without overstating equivalence or scope.", "receipts": ["control_id", "family", "evidence_hash", "freshness_status", "decision"], "forbidden": ["treat_mapping_as_equivalence", "reuse_evidence_outside_scope", "omit_related_control_warning"]},
    {"id": "compliance.cis_control_exception_review", "name": "CIS Control Exception Review", "cat": "human_approval_review", "score": 47, "sources": ["cis.controls", "nist.80053"], "one": "Review CIS control exceptions with affected safeguard, asset, rationale, owner, expiration, compensating control, and risk decision.", "problem": "Agents need exception receipts before suppressing security-control gaps.", "receipts": ["control_id", "asset_hash", "owner", "expires_at", "decision"], "forbidden": ["create_permanent_exception", "omit_compensating_control", "hide_asset_scope"]},
    {"id": "supplychain.slsa_provenance_level_review", "name": "SLSA Provenance Level Review", "cat": "security_compliance", "score": 49, "sources": ["slsa.about"], "one": "Review artifact provenance against SLSA concepts with builder, source, subject digest, build type, threat coverage, level claim, and verification decision.", "problem": "Agents need supply-chain provenance receipts before promoting or consuming build artifacts.", "receipts": ["artifact_digest", "builder_id", "source_uri_hash", "slsa_level", "decision"], "forbidden": ["trust_artifact_without_digest", "claim_slsa_level_without_provenance", "ignore_builder_identity"]},
    {"id": "supplychain.sigstore_rekor_inclusion_receipt", "name": "Sigstore Rekor Inclusion Receipt", "cat": "security_compliance", "score": 49, "sources": ["sigstore.rekor", "slsa.about"], "one": "Verify Sigstore transparency-log entry UUID, log index, integrated time, artifact digest, certificate identity, inclusion proof, and policy decision.", "problem": "Agents need transparency-log evidence before trusting signatures or attestations.", "receipts": ["artifact_digest", "rekor_uuid", "log_index", "certificate_identity_hash", "decision"], "forbidden": ["trust_signature_without_inclusion_check", "ignore_certificate_identity", "hide_log_verification_failure"]},
    {"id": "supplychain.sbom_license_policy_gate", "name": "SBOM License Policy Gate", "cat": "security_compliance", "score": 48, "sources": ["spdx.specifications", "cyclonedx.sbom"], "one": "Evaluate SPDX/CycloneDX package licenses, declared/concluded licenses, obligations, unknowns, policy exceptions, and approval decision.", "problem": "Agents need license-compliance receipts before releasing or redistributing software artifacts.", "receipts": ["sbom_hash", "package_count", "unknown_license_count", "exception_count", "decision"], "forbidden": ["release_with_unknown_license_without_review", "drop_transitive_package", "rewrite_license_conclusion_without_evidence"]},
]

ACTIONS = [action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "raw token, SAML assertion, passkey credential, wrapped secret, or encrypted secret file exposed to agent context instead of a redacted handle and receipt", "url": URLS["oauth.introspection"], "reason": "Identity and secret values are bearer or authentication material; agents should operate on handles, hashes, and decisions.", "risk": "secret_leak", "safe_alternative": "Use token, assertion, WebAuthn, response-wrapping, and SOPS receipts with redaction."},
    {"item": "authorization or IAM policy change applied automatically when it expands privilege, changes schema, changes identity source, or lacks tests", "url": URLS["cedar.docs"], "reason": "Authorization policy changes can immediately alter who can access sensitive resources.", "risk": "destructive", "safe_alternative": "Use Cedar, OPA, Access Analyzer, recommender, and human-review gates before promotion."},
    {"item": "secret synchronization or Vault delivery treated as healthy without sync conditions, audit devices, TTL, unwrap status, provider scope, and no-value leakage checks", "url": URLS["external_secrets.docs"], "reason": "Secret sync and wrapped delivery failures can break workloads or leak credentials.", "risk": "secret_leak", "safe_alternative": "Use External Secret, Vault audit, and response-wrapping receipts."},
    {"item": "compliance mapping, CIS/NIST exception, or control attestation accepted without control ID, scope, source evidence, freshness, owner, expiration, and reviewer decision", "url": URLS["nist.oscal"], "reason": "Control mappings and exceptions are not proof unless scoped, fresh, and evidence-backed.", "risk": "unsafe", "safe_alternative": "Use OSCAL evidence packets, NIST mapping receipts, and exception review packets."},
    {"item": "artifact, SBOM, provenance, signature, or license result trusted without digest, builder/signer identity, transparency log, source manifest, and policy decision", "url": URLS["sigstore.rekor"], "reason": "Supply-chain records can be incomplete or unrelated to the consumed artifact unless bound to digests and identities.", "risk": "unsafe", "safe_alternative": "Use SLSA provenance, Rekor inclusion, and SBOM license policy gate receipts."},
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
    marker = "## Batch 29 - Identity, access, secrets, policy, compliance, and security review"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for federated identity, token lifecycle, passkeys, conditional and privileged access, authorization policy, least privilege, secret delivery, compliance evidence, and supply-chain security review.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["federated identity validation workflow", "authorization policy promotion workflow", "secret delivery evidence workflow", "compliance evidence review workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["OAuth introspection receipt endpoint", "conditional access review endpoint", "secret sync status endpoint", "supply-chain verification endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["ExternalSecret status worker", "SOPS policy check worker", "OPA coverage gate worker", "SBOM license gate worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["authorization decision explanation", "compliance evidence summary", "least privilege review summary", "secret exposure safe triage"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["identity validation MCP tool", "policy decision MCP tool", "secret status MCP tool", "compliance evidence MCP tool"])
    write_json(ROOT / "catalog" / "identity-policy-compliance-security-patterns.json", {"schema": "common-capability-actions.identity_policy_compliance_security_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "identity-policy-compliance-security-worker-actions.md").write_text(f"""# Identity, Access, Secrets, Policy, Compliance, And Security-Review Worker Actions

Batch completed: `{NOW}`

This slice adds deeper identity, authorization, secret-delivery, compliance,
and supply-chain security review actions.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Agents should operate on identity and secret handles, hashes, decisions, and
  audit links, not raw bearer tokens, assertions, passkey material, wrapping
  tokens, or encrypted secret payloads.
- Authorization should be a receipt-producing capability: schema, entity graph,
  context, tests, policy store, relationship tuples, determining policy, and
  decision need to be preserved.
- Least-privilege automation should stay proposal-first. Access Analyzer,
  IAM Recommender, Conditional Access, and PIM outputs need owner review,
  impact, rollback, and expiration evidence.
- Compliance evidence should be machine-readable and scoped. OSCAL/NIST/CIS
  mapping and exceptions need source handles, freshness, control IDs, owners,
  and review decisions.
- Supply-chain trust needs digest-bound provenance, transparency-log,
  signer/builder identity, SBOM/license evidence, and policy decisions.

## Honest Gaps

- No package was installed and no identity provider, policy engine, cloud IAM,
  secret manager, Vault server, SOPS file, External Secrets controller,
  compliance tool, supply-chain service, cloud resource, paid API, secret,
  browser, container, or production system was executed or called.
- Public official docs and specifications were used as source context for
  candidate capability design, not as proof that any local identity, policy,
  compliance, or security system is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: twenty-nine bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 29 added identity, access, secrets, policy, compliance, and
security-review actions. High-fit additions include OAuth introspection and
revocation lifecycle receipts, privileged access activation reviews, Cedar
validation and decision receipts, OPA coverage gates, SpiceDB relationship
snapshots, ExternalSecret sync receipts, OSCAL evidence packets, SLSA/Rekor
verification receipts, and SBOM license gates.

Strategic finding:

Teleon should treat identity, policy, secrets, and compliance as
receipt-producing control planes. A stable CapabilityTask can use different
identity providers, policy engines, secret systems, and compliance standards
only when raw sensitive material stays out of agent context and decisions are
bound to source handles, policy versions, scopes, approvals, and rollback
evidence.

No packages were installed. No identity provider, policy engine, cloud IAM,
secret manager, Vault server, SOPS file, External Secrets controller,
compliance tool, supply-chain service, cloud resource, paid API, secret,
browser, container, or production system was used by this batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({"current_slice": SLICE, "last_batch_completed_at": NOW, "last_updated": NOW, "current_batch": BATCH, "catalog_entries": len(actions), "capability_action_count": len(actions), "source_count": source_count, "quarantine_count": quarantine_count, "next_slice": NEXT_SLICE})
    state["batch_29"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/identity-policy-compliance-security-worker-actions.md", "source_focus": ["OAuth introspection/revocation, WebAuthn, SAML, OIDC logout, Conditional Access, and PIM", "Cedar, Verified Permissions, OPA, Access Analyzer, IAM Recommender, SpiceDB", "Vault, External Secrets, SOPS, OSCAL, NIST, CIS, SLSA, Sigstore, SPDX, and CycloneDX"]}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_29"]["primary_report"], "source_focus": state["batch_29"]["source_focus"]}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 29 - Identity, access, secrets, policy, compliance, and security review"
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
- Added `catalog/identity-policy-compliance-security-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/identity-policy-compliance-security-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Identity and secret workflows should expose decisions, not raw sensitive material.
- Authorization policies need schemas, tests, determining-policy receipts, and review gates.
- Least-privilege recommendations should remain proposal-first with owner approval.
- Compliance and supply-chain evidence must be digest/source/control scoped.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No identity provider, policy engine, cloud IAM, secret manager, Vault server,
  SOPS file, External Secrets controller, compliance tool, supply-chain service,
  cloud resource, paid API, secret, browser, container, or production system
  was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 29" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 29

Completed identity, access, secrets, policy, compliance, and security-review worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/identity-policy-compliance-security-worker-actions.md
```

New high-fit identity/policy/security candidates:

- `identity.oauth_introspection_revocation_lifecycle_receipt`
- `identity.privileged_access_activation_review_pack`
- `access.cedar_schema_policy_validation_gate`
- `access.cedar_authorization_decision_receipt`
- `access.opa_rego_unit_test_coverage_gate`
- `access.spicedb_relationship_tuple_snapshot`
- `secrets.external_secret_sync_status_receipt`
- `compliance.oscal_control_evidence_packet`
- `supplychain.sigstore_rekor_inclusion_receipt`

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
