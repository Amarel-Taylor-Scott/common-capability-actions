# Privacy Engineering, Data Protection, Consent, Identity, Access Governance, And Records Worker Actions

Batch completed: `2026-06-10T00:57:00Z`

This slice adds privacy framework profiles, PII inventory, processing maps,
DPIA gates, minimization gates, transfer assessments, subject-rights intake,
deletion/erasure gates, consent receipts, GPC packets, HIPAA minimum-necessary
gates, CCPA request packets, identity assurance, OIDC/OAuth/SAML/SCIM/WebAuthn
packets, ABAC and zero-trust policy receipts, privileged access review, audit
accountability, records retention, legal hold, and OSCAL assessment-results
packets.

## Sources

- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- NIST SP 800-53 Rev. 5: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- NIST SP 800-63-4 Digital Identity Guidelines: https://pages.nist.gov/800-63-4/
- NIST SP 800-122 PII Confidentiality Guide: https://csrc.nist.gov/pubs/sp/800/122/final
- NIST SP 800-207 Zero Trust Architecture: https://csrc.nist.gov/pubs/sp/800/207/final
- NIST SP 800-162 Attribute Based Access Control: https://csrc.nist.gov/pubs/sp/800/162/final
- General Data Protection Regulation: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- California Privacy Protection Agency Regulations: https://cppa.ca.gov/regulations/
- HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- NARA Records Management: https://www.archives.gov/records-mgmt
- NARA General Records Schedules: https://www.archives.gov/records-mgmt/grs
- OAuth 2.0 Authorization Framework: https://www.rfc-editor.org/rfc/rfc6749
- OpenID Connect Core: https://openid.net/specs/openid-connect-core-1_0.html
- SCIM Protocol: https://www.rfc-editor.org/rfc/rfc7644
- SAML 2.0 Specifications: https://docs.oasis-open.org/security/saml/v2.0/
- Web Authentication Level 3: https://www.w3.org/TR/webauthn-3/
- Global Privacy Control: https://w3c.github.io/gpc/
- Kantara Consent Receipt Specification: https://kantarainitiative.org/download/7902/
- ISO/IEC 27701 Privacy Information Management: https://www.iso.org/standard/71670.html
- Open Policy Agent Policy Language: https://www.openpolicyagent.org/docs/latest/policy-language/
- OSCAL Assessment Results: https://pages.nist.gov/OSCAL/reference/latest/assessment-results/json-reference/

## New Actions

- `privacy.privacy_framework_profile_packet` (50/50): Prepare privacy framework profiles with target/current outcomes, privacy risks, organizational priorities, controls, owners, evidence, gaps, and risk treatment decisions.
- `privacy.pii_data_inventory_classification_packet` (50/50): Inventory and classify PII by data category, impact level, location, owner, purpose, sensitivity, safeguards, retention, sharing, and incident-response handling.
- `privacy.data_mapping_processing_activity_packet` (49/50): Map processing activities by controller/processor, purpose, lawful basis, data categories, subjects, recipients, systems, processors, transfers, retention, and safeguards.
- `privacy.data_protection_impact_assessment_gate` (50/50): Gate DPIAs by processing purpose, necessity/proportionality, data-subject risks, safeguards, residual risk, consultation status, owners, and approval decisions.
- `privacy.data_minimization_purpose_limitation_gate` (49/50): Gate personal-data collection and reuse by purpose, lawful basis, data elements, necessity, retention, compatible-use analysis, minimization diff, and reviewer decision.
- `privacy.cross_border_transfer_assessment_packet` (48/50): Prepare transfer assessment packets with exporting/importing entities, destination, transfer tool, data categories, safeguards, supplementary measures, onward transfers, and review status.
- `privacy.subject_rights_request_intake_packet` (49/50): Intake data-subject or consumer-rights requests with request type, identity verification, jurisdiction, deadline, scope, systems, exemptions, fulfillment path, and audit receipt.
- `privacy.deletion_erasure_execution_gate` (49/50): Gate deletion or erasure by data-subject request, system inventory, retention/legal hold conflicts, backups, processors, exceptions, deletion proof, and reviewer approval.
- `privacy.consent_receipt_capture_packet` (48/50): Capture consent receipts with controller, data subject, purpose, data categories, service, policy URL, collection method, consent status, withdrawal path, and timestamp.
- `privacy.global_privacy_control_signal_packet` (48/50): Process Global Privacy Control signals by user-agent/header or JavaScript signal, jurisdiction, opt-out scope, account link, timestamp, downstream sharing status, and receipt.
- `privacy.hipaa_phi_disclosure_minimum_necessary_gate` (50/50): Gate PHI uses or disclosures by permitted purpose, authorization status, minimum necessary scope, requester, recipient, accounting, safeguards, and review decision.
- `privacy.ccpa_optout_delete_request_packet` (48/50): Prepare CCPA/CPRA consumer request packets for opt-out, deletion, correction, sensitive personal information, notices, verification, response deadline, exemptions, and fulfillment status.
- `identity.digital_identity_assurance_packet` (49/50): Assess digital identity flows by proofing, authentication, federation, assurance level, authenticator type, phishing resistance, session controls, recovery, and verifier requirements.
- `identity.oidc_claims_scope_minimization_gate` (49/50): Gate OIDC claims and scopes by issuer, audience, client, requested scopes, UserInfo claims, consent/purpose, ID token contents, nonce, redirect URI, and minimization decision.
- `identity.oauth_client_scope_review_packet` (49/50): Review OAuth clients by grant type, redirect URIs, scopes, token lifetime, refresh-token policy, public/confidential status, resource server, and consent screen evidence.
- `identity.scim_provisioning_deprovisioning_receipt` (49/50): Record SCIM user/group provisioning and deprovisioning by operation, schema, filters, PATCH path, group membership, active flag, external ID, target app, and audit status.
- `identity.saml_metadata_certificate_rotation_packet` (48/50): Prepare SAML federation rotation packets with entity IDs, metadata, bindings, signing/encryption certificates, validity windows, ACS URLs, IdP/SP contacts, and rollback evidence.
- `identity.webauthn_passkey_registration_attestation_packet` (48/50): Validate passkey registration and authentication with relying-party ID, origin, challenge, credential ID, authenticator data, attestation, user verification, sign counter, and phishing-resistant status.
- `access.abac_policy_decision_receipt` (49/50): Record ABAC decisions with subject, object, action, environment attributes, policy version, input document, obligations, deny reasons, and explainable decision receipt.
- `access.zero_trust_policy_evaluation_packet` (49/50): Prepare zero-trust access packets with identity, device, resource, session, telemetry, policy decision/enforcement point, risk score, continuous evaluation, and access outcome.
- `access.privileged_access_review_gate` (50/50): Gate privileged access by role, group, entitlement, business justification, owner, last used timestamp, separation of duties, time limit, revocation plan, and reviewer decision.
- `access.audit_log_accountability_packet` (48/50): Prepare audit accountability packets with event source, actor, action, object, timestamp, outcome, correlation IDs, retention, integrity, review status, and control mapping.
- `records.records_retention_schedule_packet` (49/50): Classify records by series, retention schedule, disposition authority, temporary/permanent status, owner, cutoff, transfer/disposal date, format, system, and compliance evidence.
- `records.legal_hold_disposition_gate` (50/50): Gate record disposition by retention schedule, legal hold, litigation/regulatory preservation, deletion/transfer proof, personal-data erasure conflicts, owner review, and final approval.
- `compliance.oscal_assessment_results_packet` (48/50): Package assessment results with reviewed controls, observations, findings, risks, local definitions, evidence links, responsible parties, timestamps, and back-matter resources.

## Highest-Fit Candidates

- `access.privileged_access_review_gate` - Privileged Access Review Gate
- `privacy.data_protection_impact_assessment_gate` - Data Protection Impact Assessment Gate
- `privacy.hipaa_phi_disclosure_minimum_necessary_gate` - HIPAA PHI Disclosure Minimum Necessary Gate
- `privacy.pii_data_inventory_classification_packet` - PII Data Inventory Classification Packet
- `privacy.privacy_framework_profile_packet` - Privacy Framework Profile Packet
- `records.legal_hold_disposition_gate` - Legal Hold Disposition Gate
- `access.abac_policy_decision_receipt` - ABAC Policy Decision Receipt
- `access.zero_trust_policy_evaluation_packet` - Zero Trust Policy Evaluation Packet
- `identity.digital_identity_assurance_packet` - Digital Identity Assurance Packet
- `identity.oauth_client_scope_review_packet` - OAuth Client Scope Review Packet
- `identity.oidc_claims_scope_minimization_gate` - OIDC Claims Scope Minimization Gate
- `identity.scim_provisioning_deprovisioning_receipt` - SCIM Provisioning Deprovisioning Receipt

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
