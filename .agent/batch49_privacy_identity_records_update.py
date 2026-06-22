#!/usr/bin/env python3
"""Append Batch 49 privacy, identity, access governance, and records actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T00:57:00Z"
BATCH = 49
SLICE = "privacy engineering, data protection, consent, identity, access governance, and records retention workflows"
NEXT_SLICE = "security operations, vulnerability management, incident response, resilience, backup, and disaster recovery workflows"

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
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "National Institute of Standards and Technology", "Official privacy-risk management context for identify, govern, control, communicate, and protect privacy functions, profiles, outcomes, and implementation tiers."),
    ("nist.sp800_53_rev5", "NIST SP 800-53 Rev. 5", "https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final", "National Institute of Standards and Technology", "Official security and privacy control catalog context for access control, audit, identification/authentication, privacy, risk, and system accountability controls."),
    ("nist.sp800_63_4", "NIST SP 800-63-4 Digital Identity Guidelines", "https://pages.nist.gov/800-63-4/", "National Institute of Standards and Technology", "Official digital identity context for identity proofing, authentication, federation, assurance levels, authenticators, sessions, and verifier requirements."),
    ("nist.sp800_122", "NIST SP 800-122 PII Confidentiality Guide", "https://csrc.nist.gov/pubs/sp/800/122/final", "National Institute of Standards and Technology", "Official PII confidentiality context for identifying PII, impact levels, safeguards, minimization, retention, incident handling, and privacy controls."),
    ("nist.sp800_207", "NIST SP 800-207 Zero Trust Architecture", "https://csrc.nist.gov/pubs/sp/800/207/final", "National Institute of Standards and Technology", "Official zero-trust context for policy decision/enforcement points, continuous evaluation, enterprise resources, identities, devices, telemetry, and access decisions."),
    ("nist.sp800_162", "NIST SP 800-162 Attribute Based Access Control", "https://csrc.nist.gov/pubs/sp/800/162/final", "National Institute of Standards and Technology", "Official ABAC context for subject, object, action, environmental attributes, policy decisions, obligations, and dynamic authorization."),
    ("gdpr.reg_2016_679", "General Data Protection Regulation", "https://eur-lex.europa.eu/eli/reg/2016/679/oj", "EUR-Lex", "Official GDPR context for lawful basis, data subject rights, records of processing, DPIAs, data protection by design/default, transfers, processors, breach notification, and supervisory authorities."),
    ("cppa.laws_regulations", "California Privacy Protection Agency Regulations", "https://cppa.ca.gov/regulations/", "California Privacy Protection Agency", "Official CPPA/CCPA regulatory context for consumer privacy rights, opt-out, deletion, correction, sensitive personal information, notices, and enforcement."),
    ("hhs.hipaa_privacy_rule", "HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "U.S. Department of Health and Human Services", "Official HIPAA Privacy Rule context for protected health information, permitted uses/disclosures, minimum necessary, authorizations, rights, notices, and safeguards."),
    ("nara.records_management", "NARA Records Management", "https://www.archives.gov/records-mgmt", "National Archives and Records Administration", "Official records-management context for federal records lifecycle, schedules, transfer, disposition, email/electronic records, and compliance obligations."),
    ("nara.general_records_schedules", "NARA General Records Schedules", "https://www.archives.gov/records-mgmt/grs", "National Archives and Records Administration", "Official general records schedules context for retention, disposition authority, records categories, temporary/permanent records, and legal hold constraints."),
    ("oauth.rfc6749", "OAuth 2.0 Authorization Framework", "https://www.rfc-editor.org/rfc/rfc6749", "IETF", "Official OAuth 2.0 context for clients, authorization grants, scopes, tokens, refresh tokens, authorization servers, resource servers, and client registration boundaries."),
    ("oidc.core", "OpenID Connect Core", "https://openid.net/specs/openid-connect-core-1_0.html", "OpenID Foundation", "Official OIDC context for authentication, ID tokens, UserInfo, claims, scopes, discovery, sessions, nonce, audience, issuer, and relying-party validation."),
    ("scim.rfc7644", "SCIM Protocol", "https://www.rfc-editor.org/rfc/rfc7644", "IETF", "Official SCIM protocol context for user/group provisioning, PATCH, filtering, bulk, schemas, service provider configuration, and deprovisioning semantics."),
    ("saml.v2", "SAML 2.0 Specifications", "https://docs.oasis-open.org/security/saml/v2.0/", "OASIS", "Official SAML context for metadata, assertions, protocols, bindings, profiles, certificates, entity IDs, and federation trust."),
    ("webauthn.level3", "Web Authentication Level 3", "https://www.w3.org/TR/webauthn-3/", "World Wide Web Consortium", "Official WebAuthn context for public-key credentials, authenticators, attestation, assertions, passkeys, user verification, and phishing-resistant authentication."),
    ("gpc.spec", "Global Privacy Control", "https://w3c.github.io/gpc/", "World Wide Web Consortium", "Official GPC context for browser/user-agent privacy preference signals, Sec-GPC header, JavaScript signal, server processing, and opt-out expression."),
    ("kantara.consent_receipt", "Kantara Consent Receipt Specification", "https://kantarainitiative.org/download/7902/", "Kantara Initiative", "Official consent-receipt context for recording consent transactions, controllers, purposes, personal data categories, services, policy URLs, and consent status."),
    ("iso.iec_27701", "ISO/IEC 27701 Privacy Information Management", "https://www.iso.org/standard/71670.html", "International Organization for Standardization", "Official privacy information management context for PII controllers/processors, privacy controls, management system extension, and privacy governance."),
    ("opa.policy_language", "Open Policy Agent Policy Language", "https://www.openpolicyagent.org/docs/latest/policy-language/", "Open Policy Agent", "Official Rego/OPA context for policy-as-code, rules, decisions, input documents, data documents, partial evaluation, and authorization policy evaluation."),
    ("oscal.assessment_results", "OSCAL Assessment Results", "https://pages.nist.gov/OSCAL/reference/latest/assessment-results/json-reference/", "National Institute of Standards and Technology", "Official OSCAL assessment-results context for machine-readable assessment findings, observations, risks, local definitions, imports, reviewed controls, and back-matter evidence."),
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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_privacy_identity_records_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_privacy_identity_access_or_records_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "data_identity_access_or_record_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + data_subject_identity_access_or_record_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_privacy_identity_access_records_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["process_personal_data_without_basis", "grant_access_without_policy_decision", "destroy_records_without_authority"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "data_identity_access_or_record_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub", "OpenReconciliationHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "privacy.privacy_framework_profile_packet", "name": "Privacy Framework Profile Packet", "cat": "security_compliance", "score": 50, "sources": ["nist.privacy_framework", "iso.iec_27701"], "one": "Prepare privacy framework profiles with target/current outcomes, privacy risks, organizational priorities, controls, owners, evidence, gaps, and risk treatment decisions.", "problem": "Agents need profile receipts before recommending privacy engineering work or claiming privacy program maturity.", "receipts": ["profile_ref", "function_set", "gap_count", "owner_count", "decision"], "forbidden": ["claim_privacy_framework_alignment_without_profile_evidence", "hide_profile_gap_or_owner", "treat_unreviewed_agent_summary_as_control_evidence"]},
    {"id": "privacy.pii_data_inventory_classification_packet", "name": "PII Data Inventory Classification Packet", "cat": "data_validation", "score": 50, "sources": ["nist.sp800_122", "nist.privacy_framework", "nist.sp800_53_rev5"], "one": "Inventory and classify PII by data category, impact level, location, owner, purpose, sensitivity, safeguards, retention, sharing, and incident-response handling.", "problem": "Agents need PII classification receipts before routing data, building context packs, or granting tool access.", "receipts": ["dataset_ref", "pii_category_count", "impact_level", "safeguard_count", "decision"], "forbidden": ["process_unclassified_pii", "store_high_impact_pii_without_safeguards", "ignore_retention_or_minimization_context"]},
    {"id": "privacy.data_mapping_processing_activity_packet", "name": "Data Mapping Processing Activity Packet", "cat": "context_verification", "score": 49, "sources": ["gdpr.reg_2016_679", "nist.privacy_framework"], "one": "Map processing activities by controller/processor, purpose, lawful basis, data categories, subjects, recipients, systems, processors, transfers, retention, and safeguards.", "problem": "Agents need processing-map receipts before changing data flows or creating external sharing workflows.", "receipts": ["processing_activity_ref", "lawful_basis", "recipient_count", "transfer_status", "decision"], "forbidden": ["create_or_change_data_flow_without_processing_map", "omit_processor_or_recipient", "hide_transfer_or_retention_scope"]},
    {"id": "privacy.data_protection_impact_assessment_gate", "name": "Data Protection Impact Assessment Gate", "cat": "human_approval_review", "score": 50, "sources": ["gdpr.reg_2016_679", "nist.privacy_framework", "iso.iec_27701"], "one": "Gate DPIAs by processing purpose, necessity/proportionality, data-subject risks, safeguards, residual risk, consultation status, owners, and approval decisions.", "problem": "Agents need DPIA receipts before high-risk personal-data processing or AI/data workflow launch.", "receipts": ["dpia_ref", "processing_ref", "risk_count", "safeguard_count", "decision"], "forbidden": ["launch_high_risk_processing_without_dpia", "ignore_residual_high_risk", "skip_owner_or_consultation_review"]},
    {"id": "privacy.data_minimization_purpose_limitation_gate", "name": "Data Minimization Purpose Limitation Gate", "cat": "security_compliance", "score": 49, "sources": ["gdpr.reg_2016_679", "nist.sp800_122", "nist.privacy_framework"], "one": "Gate personal-data collection and reuse by purpose, lawful basis, data elements, necessity, retention, compatible-use analysis, minimization diff, and reviewer decision.", "problem": "Agents need minimization receipts before adding fields, context, memory, or enrichment data.", "receipts": ["purpose_ref", "field_count", "removed_field_count", "lawful_basis", "decision"], "forbidden": ["collect_extra_personal_data_without_purpose", "reuse_data_for_incompatible_purpose", "keep_fields_after_minimization_denial"]},
    {"id": "privacy.cross_border_transfer_assessment_packet", "name": "Cross Border Transfer Assessment Packet", "cat": "legal_ops", "score": 48, "sources": ["gdpr.reg_2016_679", "iso.iec_27701"], "one": "Prepare transfer assessment packets with exporting/importing entities, destination, transfer tool, data categories, safeguards, supplementary measures, onward transfers, and review status.", "problem": "Agents need transfer receipts before moving personal data across jurisdictions or processors.", "receipts": ["transfer_ref", "origin", "destination", "transfer_mechanism", "decision"], "forbidden": ["transfer_personal_data_without_mechanism_and_review", "ignore_onward_transfer_or_subprocessor", "hide_high_risk_destination_context"]},
    {"id": "privacy.subject_rights_request_intake_packet", "name": "Subject Rights Request Intake Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["gdpr.reg_2016_679", "cppa.laws_regulations", "nist.sp800_63_4"], "one": "Intake data-subject or consumer-rights requests with request type, identity verification, jurisdiction, deadline, scope, systems, exemptions, fulfillment path, and audit receipt.", "problem": "Agents need rights-request receipts before retrieving, correcting, deleting, or disclosing personal data.", "receipts": ["request_ref", "request_type", "identity_verification_status", "deadline", "decision"], "forbidden": ["fulfill_rights_request_without_identity_verification", "miss_deadline_without_escalation", "disclose_third_party_data"]},
    {"id": "privacy.deletion_erasure_execution_gate", "name": "Deletion Erasure Execution Gate", "cat": "human_approval_review", "score": 49, "sources": ["gdpr.reg_2016_679", "cppa.laws_regulations", "nara.general_records_schedules"], "one": "Gate deletion or erasure by data-subject request, system inventory, retention/legal hold conflicts, backups, processors, exceptions, deletion proof, and reviewer approval.", "problem": "Agents need deletion authority receipts before removing personal data or records.", "receipts": ["request_ref", "system_count", "retention_conflict_count", "deletion_proof_status", "decision"], "forbidden": ["delete_records_under_legal_hold_or_retention_duty", "claim_erasure_without_processor_and_backup_scope", "delete_without_approval_or_audit_trail"]},
    {"id": "privacy.consent_receipt_capture_packet", "name": "Consent Receipt Capture Packet", "cat": "agent_memory_state", "score": 48, "sources": ["kantara.consent_receipt", "gdpr.reg_2016_679", "nist.privacy_framework"], "one": "Capture consent receipts with controller, data subject, purpose, data categories, service, policy URL, collection method, consent status, withdrawal path, and timestamp.", "problem": "Agents need consent receipts before using consent as processing authority.", "receipts": ["consent_ref", "controller_ref", "purpose_ref", "consent_status", "timestamp"], "forbidden": ["treat_missing_or_ambiguous_consent_as_valid", "hide_withdrawal_path", "reuse_consent_outside_recorded_purpose"]},
    {"id": "privacy.global_privacy_control_signal_packet", "name": "Global Privacy Control Signal Packet", "cat": "api_connector", "score": 48, "sources": ["gpc.spec", "cppa.laws_regulations"], "one": "Process Global Privacy Control signals by user-agent/header or JavaScript signal, jurisdiction, opt-out scope, account link, timestamp, downstream sharing status, and receipt.", "problem": "Agents need preference-signal receipts before honoring or propagating sale/share opt-out state.", "receipts": ["request_ref", "gpc_signal", "jurisdiction", "optout_scope", "decision"], "forbidden": ["ignore_valid_privacy_preference_signal", "override_gpc_without_policy_basis", "fail_to_propagate_downstream_optout"]},
    {"id": "privacy.hipaa_phi_disclosure_minimum_necessary_gate", "name": "HIPAA PHI Disclosure Minimum Necessary Gate", "cat": "human_approval_review", "score": 50, "sources": ["hhs.hipaa_privacy_rule", "nist.sp800_53_rev5"], "one": "Gate PHI uses or disclosures by permitted purpose, authorization status, minimum necessary scope, requester, recipient, accounting, safeguards, and review decision.", "problem": "Agents need HIPAA boundary receipts before using or disclosing protected health information.", "receipts": ["phi_request_ref", "purpose", "minimum_necessary_status", "recipient_ref", "decision"], "forbidden": ["disclose_phi_without_permitted_purpose_or_authorization", "ignore_minimum_necessary", "omit_accounting_or_safeguard_evidence"]},
    {"id": "privacy.ccpa_optout_delete_request_packet", "name": "CCPA Opt Out Delete Request Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["cppa.laws_regulations", "gpc.spec"], "one": "Prepare CCPA/CPRA consumer request packets for opt-out, deletion, correction, sensitive personal information, notices, verification, response deadline, exemptions, and fulfillment status.", "problem": "Agents need consumer-privacy receipts before handling California privacy requests.", "receipts": ["consumer_request_ref", "request_type", "verification_status", "deadline", "decision"], "forbidden": ["ignore_optout_or_sensitive_pi_limit", "fulfill_unverified_request_when_verification_required", "miss_response_or_confirmation_deadline"]},
    {"id": "identity.digital_identity_assurance_packet", "name": "Digital Identity Assurance Packet", "cat": "security_compliance", "score": 49, "sources": ["nist.sp800_63_4", "webauthn.level3"], "one": "Assess digital identity flows by proofing, authentication, federation, assurance level, authenticator type, phishing resistance, session controls, recovery, and verifier requirements.", "problem": "Agents need identity-assurance receipts before onboarding users or changing authentication flows.", "receipts": ["identity_flow_ref", "ial", "aal", "fal", "decision"], "forbidden": ["raise_assurance_claim_without_evidence", "weaken_authenticator_without_review", "ignore_recovery_or_session_risk"]},
    {"id": "identity.oidc_claims_scope_minimization_gate", "name": "OIDC Claims Scope Minimization Gate", "cat": "security_compliance", "score": 49, "sources": ["oidc.core", "nist.privacy_framework", "oauth.rfc6749"], "one": "Gate OIDC claims and scopes by issuer, audience, client, requested scopes, UserInfo claims, consent/purpose, ID token contents, nonce, redirect URI, and minimization decision.", "problem": "Agents need identity-claim minimization receipts before connecting relying parties or sharing profile claims.", "receipts": ["client_ref", "issuer", "scope_count", "claim_count", "decision"], "forbidden": ["request_unnecessary_oidc_claims", "accept_token_with_wrong_issuer_or_audience", "share_profile_claims_without_purpose"]},
    {"id": "identity.oauth_client_scope_review_packet", "name": "OAuth Client Scope Review Packet", "cat": "security_compliance", "score": 49, "sources": ["oauth.rfc6749", "nist.sp800_53_rev5", "nist.privacy_framework"], "one": "Review OAuth clients by grant type, redirect URIs, scopes, token lifetime, refresh-token policy, public/confidential status, resource server, and consent screen evidence.", "problem": "Agents need scope and grant receipts before authorizing external clients or agent tools.", "receipts": ["client_ref", "grant_type", "scope_set", "token_policy", "decision"], "forbidden": ["approve_overbroad_oauth_scope", "use_insecure_redirect_or_public_client_secret", "issue_refresh_token_without_policy"]},
    {"id": "identity.scim_provisioning_deprovisioning_receipt", "name": "SCIM Provisioning Deprovisioning Receipt", "cat": "workflow_orchestration", "score": 49, "sources": ["scim.rfc7644", "nist.sp800_53_rev5"], "one": "Record SCIM user/group provisioning and deprovisioning by operation, schema, filters, PATCH path, group membership, active flag, external ID, target app, and audit status.", "problem": "Agents need identity-lifecycle receipts before adding, updating, or disabling accounts.", "receipts": ["identity_ref", "operation", "target_app_ref", "group_delta_count", "decision"], "forbidden": ["leave_orphaned_account_after_deprovisioning", "apply_group_change_without_source_authority", "ignore_failed_scim_patch_or_bulk_result"]},
    {"id": "identity.saml_metadata_certificate_rotation_packet", "name": "SAML Metadata Certificate Rotation Packet", "cat": "security_compliance", "score": 48, "sources": ["saml.v2", "nist.sp800_53_rev5"], "one": "Prepare SAML federation rotation packets with entity IDs, metadata, bindings, signing/encryption certificates, validity windows, ACS URLs, IdP/SP contacts, and rollback evidence.", "problem": "Agents need federation metadata receipts before rotating certificates or changing SSO trust.", "receipts": ["entity_id", "certificate_ref", "valid_from", "valid_to", "decision"], "forbidden": ["rotate_saml_certificate_without_metadata_and_rollback", "accept_unsigned_or_untrusted_assertions", "break_sso_with_uncoordinated_binding_change"]},
    {"id": "identity.webauthn_passkey_registration_attestation_packet", "name": "WebAuthn Passkey Registration Attestation Packet", "cat": "security_compliance", "score": 48, "sources": ["webauthn.level3", "nist.sp800_63_4"], "one": "Validate passkey registration and authentication with relying-party ID, origin, challenge, credential ID, authenticator data, attestation, user verification, sign counter, and phishing-resistant status.", "problem": "Agents need passkey receipts before enabling high-assurance authentication flows.", "receipts": ["credential_ref", "rp_id", "origin", "user_verification_status", "decision"], "forbidden": ["accept_webauthn_assertion_with_wrong_origin_or_challenge", "skip_user_verification_when_required", "store_private_key_material"]},
    {"id": "access.abac_policy_decision_receipt", "name": "ABAC Policy Decision Receipt", "cat": "data_validation", "score": 49, "sources": ["nist.sp800_162", "opa.policy_language", "nist.sp800_53_rev5"], "one": "Record ABAC decisions with subject, object, action, environment attributes, policy version, input document, obligations, deny reasons, and explainable decision receipt.", "problem": "Agents need policy-decision receipts before accessing sensitive tools, data, or records.", "receipts": ["decision_ref", "subject_ref", "object_ref", "policy_version", "decision"], "forbidden": ["grant_access_without_policy_decision", "ignore_obligations_or_deny_reason", "evaluate_against_unversioned_policy"]},
    {"id": "access.zero_trust_policy_evaluation_packet", "name": "Zero Trust Policy Evaluation Packet", "cat": "security_compliance", "score": 49, "sources": ["nist.sp800_207", "nist.sp800_53_rev5", "opa.policy_language"], "one": "Prepare zero-trust access packets with identity, device, resource, session, telemetry, policy decision/enforcement point, risk score, continuous evaluation, and access outcome.", "problem": "Agents need continuous-access receipts before routing requests to protected enterprise resources.", "receipts": ["access_request_ref", "identity_ref", "device_status", "resource_ref", "decision"], "forbidden": ["grant_network_or_app_access_without_contextual_policy", "ignore_device_or_session_risk", "disable_continuous_evaluation"]},
    {"id": "access.privileged_access_review_gate", "name": "Privileged Access Review Gate", "cat": "human_approval_review", "score": 50, "sources": ["nist.sp800_53_rev5", "nist.sp800_207", "scim.rfc7644"], "one": "Gate privileged access by role, group, entitlement, business justification, owner, last used timestamp, separation of duties, time limit, revocation plan, and reviewer decision.", "problem": "Agents need entitlement review receipts before granting or keeping privileged access.", "receipts": ["entitlement_ref", "principal_ref", "owner_ref", "last_used_at", "decision"], "forbidden": ["grant_privileged_access_without_owner_approval", "keep_stale_entitlement_without_review", "ignore_separation_of_duties_conflict"]},
    {"id": "access.audit_log_accountability_packet", "name": "Audit Log Accountability Packet", "cat": "notification_alerting", "score": 48, "sources": ["nist.sp800_53_rev5", "oscal.assessment_results"], "one": "Prepare audit accountability packets with event source, actor, action, object, timestamp, outcome, correlation IDs, retention, integrity, review status, and control mapping.", "problem": "Agents need audit receipts before claiming accountable access or control operation.", "receipts": ["event_ref", "actor_ref", "action", "control_ref", "decision"], "forbidden": ["claim_access_control_without_audit_trail", "alter_log_without_integrity_marker", "drop_correlation_or_retention_context"]},
    {"id": "records.records_retention_schedule_packet", "name": "Records Retention Schedule Packet", "cat": "legal_ops", "score": 49, "sources": ["nara.records_management", "nara.general_records_schedules", "nist.sp800_53_rev5"], "one": "Classify records by series, retention schedule, disposition authority, temporary/permanent status, owner, cutoff, transfer/disposal date, format, system, and compliance evidence.", "problem": "Agents need retention receipts before moving, archiving, deleting, or exporting records.", "receipts": ["record_series_ref", "schedule_ref", "disposition_authority", "retention_end", "decision"], "forbidden": ["dispose_record_without_schedule_authority", "mix_nonrecord_and_record_without_marker", "ignore_permanent_record_transfer_requirement"]},
    {"id": "records.legal_hold_disposition_gate", "name": "Legal Hold Disposition Gate", "cat": "human_approval_review", "score": 50, "sources": ["nara.records_management", "nara.general_records_schedules", "gdpr.reg_2016_679"], "one": "Gate record disposition by retention schedule, legal hold, litigation/regulatory preservation, deletion/transfer proof, personal-data erasure conflicts, owner review, and final approval.", "problem": "Agents must not delete or transfer records without hold and disposition evidence.", "receipts": ["record_ref", "hold_status", "schedule_ref", "disposition_action", "decision"], "forbidden": ["destroy_record_under_legal_hold", "ignore_privacy_or_retention_conflict", "dispose_without_owner_and_records_review"]},
    {"id": "compliance.oscal_assessment_results_packet", "name": "OSCAL Assessment Results Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["oscal.assessment_results", "nist.sp800_53_rev5"], "one": "Package assessment results with reviewed controls, observations, findings, risks, local definitions, evidence links, responsible parties, timestamps, and back-matter resources.", "problem": "Agents need machine-readable control-assessment receipts before claiming privacy/security control status.", "receipts": ["assessment_ref", "control_count", "finding_count", "risk_count", "decision"], "forbidden": ["claim_control_pass_without_assessment_evidence", "hide_open_finding_or_risk", "break_evidence_back_matter_links"], "secrets": False},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "personal data, PII, PHI, or sensitive identity claims processed, shared, retained, enriched, or placed into agent memory without classification, purpose, lawful basis or permission, minimization, retention, and access-control receipts", "url": URLS["nist.sp800_122"], "reason": "Privacy-sensitive data handling needs source-backed processing authority and minimization evidence.", "risk": "privacy", "safe_alternative": "Use PII inventory, processing activity, minimization, consent, HIPAA, and access policy receipts."},
    {"item": "data-subject, consumer-rights, deletion, opt-out, GPC, or consent withdrawal request fulfilled or ignored without identity verification, deadline tracking, jurisdiction, exemptions, downstream propagation, and audit trail", "url": URLS["gdpr.reg_2016_679"], "reason": "Rights workflows can expose data or fail legal obligations when handled without verification and deadlines.", "risk": "privacy", "safe_alternative": "Use subject-rights intake packets, deletion/erasure gates, GPC packets, and CCPA request packets."},
    {"item": "OAuth, OIDC, SAML, SCIM, WebAuthn, privileged access, or zero-trust policy changed without scope, issuer/audience, certificate, authenticator, group/entitlement, device/session, and policy-version receipts", "url": URLS["nist.sp800_63_4"], "reason": "Identity and access changes can expose many downstream systems and records.", "risk": "unsafe", "safe_alternative": "Use OAuth/OIDC/SAML/SCIM/WebAuthn packets, ABAC receipts, zero-trust evaluations, and privileged access review gates."},
    {"item": "records disposed, archived, transferred, exported, or deleted without retention schedule, disposition authority, legal-hold status, owner review, and deletion/transfer proof", "url": URLS["nara.general_records_schedules"], "reason": "Records retention and legal holds can override ordinary deletion or privacy workflows.", "risk": "destructive", "safe_alternative": "Use records retention schedule packets and legal-hold disposition gates."},
    {"item": "privacy/security control status claimed from prose summaries without machine-readable assessment results, reviewed controls, observations, findings, risk links, evidence back matter, and reviewer decision", "url": URLS["oscal.assessment_results"], "reason": "Governance claims need control-level evidence, not ungrounded summaries.", "risk": "unsafe", "safe_alternative": "Use OSCAL assessment-results packets and audit accountability packets with evidence links."},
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
    marker = "## Batch 49 - Privacy engineering, data protection, consent, identity, access governance, and records retention workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for privacy frameworks, PII safeguards, GDPR/CCPA/HIPAA workflows, consent and GPC signals, digital identity, OAuth/OIDC/SAML/SCIM/WebAuthn, ABAC, zero trust, policy-as-code, audit accountability, NARA records schedules, legal holds, and OSCAL assessment evidence.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["privacy rights request workflow", "consent and preference signal workflow", "identity lifecycle governance workflow", "privileged access review workflow", "records retention and legal hold workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["PII classification endpoint", "GPC signal receipt endpoint", "OAuth scope review endpoint", "ABAC policy decision endpoint", "records retention lookup endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["privacy request fulfillment worker", "SCIM deprovisioning receipt worker", "audit log accountability worker", "records disposition gate worker", "OSCAL assessment results worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["privacy impact assessment reviewer", "PII minimization reviewer", "identity scope risk summarizer", "records retention conflict explainer", "access review evidence writer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["privacy receipt MCP tool", "identity governance MCP tool", "ABAC decision MCP tool", "records retention MCP tool", "OSCAL evidence MCP tool"])
    write_json(ROOT / "catalog" / "privacy-identity-records-patterns.json", {"schema": "common-capability-actions.privacy_identity_records_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "privacy-identity-records-worker-actions.md").write_text(f"""# Privacy Engineering, Data Protection, Consent, Identity, Access Governance, And Records Worker Actions

Batch completed: `{NOW}`

This slice adds privacy framework profiles, PII inventory, processing maps,
DPIA gates, minimization gates, transfer assessments, subject-rights intake,
deletion/erasure gates, consent receipts, GPC packets, HIPAA minimum-necessary
gates, CCPA request packets, identity assurance, OIDC/OAuth/SAML/SCIM/WebAuthn
packets, ABAC and zero-trust policy receipts, privileged access review, audit
accountability, records retention, legal hold, and OSCAL assessment-results
packets.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Personal-data workflows need purpose, lawful basis, minimization, retention,
  identity verification, consent/preference evidence, and downstream propagation
  receipts before agents act.
- Identity and access workflows need scope, issuer/audience, federation,
  authenticator, entitlement, policy-version, and continuous-evaluation
  receipts before access is granted or retained.
- Records workflows need retention schedule, disposition authority, legal-hold
  state, owner review, and proof of transfer/deletion before destruction or
  archive actions.
- Privacy and security control claims should be represented as evidence-backed
  machine-readable assessment records, not prose-only summaries.

## Honest Gaps

- No package was installed and no NIST, GDPR/EUR-Lex, CPPA, HHS, NARA, OAuth,
  OIDC, SCIM, SAML, WebAuthn, GPC, Kantara, ISO, OPA, OSCAL, identity provider,
  access system, records system, cloud resource, paid API, secret, browser,
  container, or production privacy/identity/records system was executed or
  called by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local privacy, identity, access, or records
  integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "privacy-identity-records.md"
    marker = "## Batch 49 Expansion"
    text = path.read_text() if path.exists() else "# Privacy / Identity / Access / Records Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Privacy engineering: privacy profiles, PII inventories, processing activity
  maps, DPIAs, minimization, transfer assessments, consent receipts, GPC, HIPAA
  PHI, CCPA requests, and subject-rights fulfillment.
- Identity and federation: digital identity assurance, OIDC claims, OAuth
  scopes, SAML metadata/certificate rotation, SCIM lifecycle events, and
  WebAuthn/passkey receipts.
- Access governance: ABAC policy decisions, zero-trust policy evaluation,
  privileged access review, audit accountability, and policy-as-code evidence.
- Records and control evidence: retention schedules, legal holds, disposition
  gates, deletion conflicts, and OSCAL assessment-results packets.

Representative Batch 49 action IDs:

{action_ids}

Primary Batch 49 report:

```text
/home/username/code_projects/common-capability-actions/reports/privacy-identity-records-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: forty-nine bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 49 added privacy engineering, data protection, consent, identity, access
governance, and records retention workflow actions. High-fit additions include
privacy framework profiles, PII classification, processing activity maps,
DPIA gates, data minimization, transfer assessments, subject-rights intake,
erasure gates, consent receipts, GPC signals, HIPAA minimum necessary gates,
CCPA request packets, digital identity assurance, OIDC/OAuth/SAML/SCIM/WebAuthn
packets, ABAC and zero-trust receipts, privileged access review, audit
accountability, records retention, legal hold disposition, and OSCAL
assessment-results packets.

Strategic finding:

Teleon should treat privacy, identity, and records operations as authority
gates. CapabilityTasks should preserve purpose, lawful basis, minimization,
retention, consent/preference, identity assurance, policy-decision, audit,
legal-hold, and evidence links before agents process personal data, grant
access, or dispose records.

No packages were installed. No NIST, GDPR/EUR-Lex, CPPA, HHS, NARA, OAuth,
OIDC, SCIM, SAML, WebAuthn, GPC, Kantara, ISO, OPA, OSCAL, identity provider,
access system, records system, cloud resource, paid API, secret, browser,
container, or production privacy/identity/records system was used by this
batch.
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
        "NIST Privacy Framework, SP 800-122, GDPR, CPPA, HIPAA, ISO 27701, Consent Receipt, and GPC for privacy engineering, consent, rights, and data protection workflows",
        "NIST SP 800-63, OAuth, OIDC, SCIM, SAML, and WebAuthn for identity, federation, provisioning, and authentication workflows",
        "NIST SP 800-53, SP 800-162, SP 800-207, OPA, and OSCAL for access governance, ABAC, zero trust, audit, and control-evidence workflows",
        "NARA records management and general records schedules for retention, disposition, legal hold, and records lifecycle workflows",
    ]
    state["batch_49"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/privacy-identity-records-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_49"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 49 - Privacy engineering, data protection, consent, identity, access governance, and records retention workflows"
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
- Added `catalog/privacy-identity-records-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/privacy-identity-records-worker-actions.md`.
- Added `use-cases/privacy-identity-records.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Privacy workflows need purpose, lawful basis, minimization, retention,
  consent/preference, identity verification, and downstream propagation
  receipts.
- Identity workflows need assurance level, issuer/audience, scopes, claims,
  federation metadata, authenticators, provisioning state, and policy versions.
- Records workflows need schedule, disposition authority, legal hold, transfer
  or deletion proof, owner review, and retention conflict evidence.
- Control status should be represented through audit and OSCAL-like evidence,
  not prose-only claims.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NIST, GDPR/EUR-Lex, CPPA, HHS, NARA, OAuth, OIDC, SCIM, SAML, WebAuthn,
  GPC, Kantara, ISO, OPA, OSCAL, identity provider, access system, records
  system, cloud resource, paid API, secret, browser, container, or production
  privacy/identity/records system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 49" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 49

Completed privacy engineering, data protection, consent, identity, access
governance, and records retention workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/privacy-identity-records-worker-actions.md
```

New high-fit privacy/identity/records candidates:

- `privacy.pii_data_inventory_classification_packet`
- `privacy.data_protection_impact_assessment_gate`
- `privacy.subject_rights_request_intake_packet`
- `privacy.deletion_erasure_execution_gate`
- `privacy.hipaa_phi_disclosure_minimum_necessary_gate`
- `identity.oidc_claims_scope_minimization_gate`
- `identity.scim_provisioning_deprovisioning_receipt`
- `access.abac_policy_decision_receipt`
- `access.privileged_access_review_gate`
- `records.legal_hold_disposition_gate`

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
