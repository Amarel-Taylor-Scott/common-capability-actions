# Identity, Access, Secrets, Policy, Compliance, And Security-Review Worker Actions

Batch completed: `2026-06-10T01:06:24Z`

This slice adds deeper identity, authorization, secret-delivery, compliance,
and supply-chain security review actions.

## Sources

- RFC 7662: OAuth 2.0 Token Introspection: https://www.rfc-editor.org/rfc/rfc7662
- RFC 7009: OAuth 2.0 Token Revocation: https://www.rfc-editor.org/rfc/rfc7009
- RFC 8414: OAuth 2.0 Authorization Server Metadata: https://www.rfc-editor.org/rfc/rfc8414
- Web Authentication Level 3: https://www.w3.org/TR/webauthn-3/
- SAML 2.0 Core: https://docs.oasis-open.org/security/saml/v2.0/saml-core-2.0-os.pdf
- OpenID Connect Front-Channel Logout 1.0: https://openid.net/specs/openid-connect-frontchannel-1_0.html
- OpenID Connect RP-Initiated Logout 1.0: https://openid.net/specs/openid-connect-rpinitiated-1_0.html
- Cedar Policy Language Reference Guide: https://docs.cedarpolicy.com/
- Amazon Verified Permissions: https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/what-is-avp.html
- OPA Policy Testing: https://www.openpolicyagent.org/docs/policy-testing
- OPA Policy Language: https://www.openpolicyagent.org/docs/policy-language
- Microsoft Entra Conditional Access: https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview
- Microsoft Entra Privileged Identity Management: https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure
- IAM Access Analyzer policy generation: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-generation.html
- Google Cloud role recommendations: https://docs.cloud.google.com/policy-intelligence/docs/role-recommendations-overview
- SpiceDB Schema Language Reference: https://authzed.com/docs/spicedb/concepts/schema
- SpiceDB Relationships: https://authzed.com/docs/spicedb/concepts/relationships
- External Secrets Operator: https://external-secrets.io/latest/
- SOPS: Secrets OPerationS: https://getsops.io/docs/
- Vault Audit Devices: https://developer.hashicorp.com/vault/docs/audit
- Vault Response Wrapping: https://developer.hashicorp.com/vault/docs/concepts/response-wrapping
- NIST SP 800-53 Rev. 5: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- OSCAL: https://pages.nist.gov/OSCAL/
- CIS Critical Security Controls: https://www.cisecurity.org/controls/cis-controls-list
- About SLSA: https://slsa.dev/spec/v1.1/about
- Sigstore Rekor: https://docs.sigstore.dev/logging/overview/
- SPDX Specifications: https://spdx.dev/use/specifications/
- CycloneDX SBOM: https://cyclonedx.org/capabilities/sbom/
- NIST SP 800-63B: https://pages.nist.gov/800-63-4/sp800-63b.html

## New Actions

- `identity.saml_assertion_metadata_validation_receipt` (49/50): Validate SAML issuer, audience, subject, conditions, attributes, signature, certificate, clock skew, and metadata freshness before session creation.
- `identity.oauth_introspection_revocation_lifecycle_receipt` (50/50): Record token introspection active state, scopes, client, subject, expiry, revocation endpoint, revocation status, and cache policy without exposing token values.
- `identity.webauthn_registration_attestation_policy_check` (49/50): Check WebAuthn credential creation, challenge, rpId, origin, user verification, attestation conveyance, authenticator data, and backup eligibility policy.
- `identity.webauthn_assertion_step_up_receipt` (49/50): Validate WebAuthn assertion challenge, rpId hash, origin, user presence, user verification, signature counter, and risk-based step-up decision.
- `identity.oidc_logout_session_revocation_receipt` (47/50): Record RP-initiated/front-channel logout request, issuer, client, sid/session, post-logout redirect, token revocation state, and local session cleanup.
- `identity.conditional_access_policy_coverage_diff` (49/50): Compare Conditional Access policy coverage for users, groups, applications, agents, devices, risk signals, grant controls, report-only state, and exclusions.
- `identity.privileged_access_activation_review_pack` (50/50): Prepare privileged role activation evidence with eligible assignment, justification, MFA, approver, time bounds, notification, audit history, and auto-expiry.
- `identity.account_recovery_factor_risk_packet` (47/50): Review account recovery requests with enrolled authenticators, recovery factors, recent risk signals, lockout state, helpdesk evidence, and step-up outcome.
- `access.cedar_schema_policy_validation_gate` (50/50): Validate Cedar schema, entity types, actions, context shape, policy syntax, policy templates, and validation warnings before policy promotion.
- `access.cedar_authorization_decision_receipt` (50/50): Record Cedar principal, action, resource, context, entity graph, policy set, determining policies, and allow/deny decision receipt.
- `access.verified_permissions_policy_store_review` (48/50): Review policy store schema, identity source, application namespace, static/template-linked policies, decision logs, and test coverage before use.
- `access.opa_rego_unit_test_coverage_gate` (49/50): Run or review Rego policy unit tests, input fixtures, coverage, denied/allowed cases, bundle hash, and promotion decision.
- `access.aws_access_analyzer_generated_policy_review` (48/50): Review generated IAM policy from access activity with CloudTrail window, used actions, unused actions, resource scope, service role, and approval decision.
- `access.gcp_iam_recommender_least_privilege_pack` (48/50): Review IAM role recommendations with current role, recommended role, permission delta, observation period, impact, rollback, and owner approval.
- `access.spicedb_relationship_tuple_snapshot` (49/50): Snapshot SpiceDB schema, relationship tuples, caveats, resource types, subject relations, revision token, and check-permission evidence.
- `secrets.vault_audit_device_integrity_check` (49/50): Check Vault audit devices, enabled sinks, hashing policy, log delivery status, gap windows, request IDs, and integrity evidence.
- `secrets.vault_response_wrapping_ttl_review` (48/50): Review response-wrapping token TTL, single-use unwrap status, creation path, consumer identity, audit handle, and expiry decision.
- `secrets.external_secret_sync_status_receipt` (49/50): Record ExternalSecret, SecretStore, provider, refresh interval, target Secret, condition status, controller class, last sync, and drift decision.
- `secrets.sops_encrypted_file_policy_check` (48/50): Validate SOPS encrypted-file metadata, KMS/age/PGP recipients, creation rules, MAC, key groups, rotation state, and decrypt-permission policy.
- `compliance.oscal_control_evidence_packet` (50/50): Package control implementation evidence as OSCAL-style catalog/profile/component/assessment fields with source handles, dates, and assessor decisions.
- `compliance.nist_control_mapping_receipt` (48/50): Map system evidence to NIST SP 800-53 controls with control family, implementation statement, assessment objective, related controls, and freshness.
- `compliance.cis_control_exception_review` (47/50): Review CIS control exceptions with affected safeguard, asset, rationale, owner, expiration, compensating control, and risk decision.
- `supplychain.slsa_provenance_level_review` (49/50): Review artifact provenance against SLSA concepts with builder, source, subject digest, build type, threat coverage, level claim, and verification decision.
- `supplychain.sigstore_rekor_inclusion_receipt` (49/50): Verify Sigstore transparency-log entry UUID, log index, integrated time, artifact digest, certificate identity, inclusion proof, and policy decision.
- `supplychain.sbom_license_policy_gate` (48/50): Evaluate SPDX/CycloneDX package licenses, declared/concluded licenses, obligations, unknowns, policy exceptions, and approval decision.

## Highest-Fit Candidates

- `access.cedar_authorization_decision_receipt` - Cedar Authorization Decision Receipt
- `access.cedar_schema_policy_validation_gate` - Cedar Schema Policy Validation Gate
- `compliance.oscal_control_evidence_packet` - OSCAL Control Evidence Packet
- `identity.oauth_introspection_revocation_lifecycle_receipt` - OAuth Introspection Revocation Lifecycle Receipt
- `identity.privileged_access_activation_review_pack` - Privileged Access Activation Review Pack
- `access.opa_rego_unit_test_coverage_gate` - OPA Rego Unit Test Coverage Gate
- `access.spicedb_relationship_tuple_snapshot` - SpiceDB Relationship Tuple Snapshot
- `identity.conditional_access_policy_coverage_diff` - Conditional Access Policy Coverage Diff
- `identity.saml_assertion_metadata_validation_receipt` - SAML Assertion Metadata Validation Receipt
- `identity.webauthn_assertion_step_up_receipt` - WebAuthn Assertion Step-Up Receipt
- `identity.webauthn_registration_attestation_policy_check` - WebAuthn Registration Attestation Policy Check
- `secrets.external_secret_sync_status_receipt` - External Secret Sync Status Receipt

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
