# Identity, Access, RBAC, SCIM, Audit, And Secrets Worker Actions

Batch completed: `2026-06-09T19:40:35Z`

This slice catalogs OAuth/OIDC login boundaries, token and JWKS validation,
SCIM provisioning, RBAC/IAM permission decisions, audit-log evidence,
tenant-boundary checks, service-account review, policy-as-code gates,
Kubernetes RBAC/secrets reviews, secret rotation proposals, and break-glass
access workflows that can become Teleon CapabilityTasks.

## Sources

- OAuth 2.0 Authorization Framework: https://www.rfc-editor.org/rfc/rfc6749
- OpenID Connect Core 1.0: https://openid.net/specs/openid-connect-core-1_0.html
- OpenID Connect Discovery 1.0: https://openid.net/specs/openid-connect-discovery-1_0.html
- JSON Web Key: https://www.rfc-editor.org/rfc/rfc7517
- SCIM Core Schema: https://www.rfc-editor.org/rfc/rfc7643
- SCIM Protocol: https://www.rfc-editor.org/rfc/rfc7644
- Understanding SCIM: https://developer.okta.com/docs/concepts/scim/
- Directory Sync: https://workos.com/docs/directory-sync
- Role-Based Access Control: https://auth0.com/docs/manage-users/access-control/rbac
- JSON Web Key Sets: https://auth0.com/docs/secure/tokens/json-web-tokens/json-web-key-sets
- Using RBAC Authorization: https://kubernetes.io/docs/reference/access-authn-authz/rbac/
- Secrets: https://kubernetes.io/docs/concepts/configuration/secret/
- Policy evaluation logic: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html
- Validate policies with IAM Access Analyzer: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-validation.html
- Identity and Access Management audit logging: https://cloud.google.com/iam/docs/audit-logging
- Microsoft Entra audit logs: https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-audit-logs
- Secrets engines: https://developer.hashicorp.com/vault/docs/secrets
- Lease, Renew, and Revoke: https://developer.hashicorp.com/vault/docs/concepts/lease
- Secret scanning: https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning
- Managing personal access tokens: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens
- Create an API token: https://developer.okta.com/docs/guides/create-an-api-token/main/
- Policy Testing: https://www.openpolicyagent.org/docs/policy-testing
- OPA for Kubernetes Admission Control: https://www.openpolicyagent.org/docs/kubernetes

## New Actions

- `identity.oauth_callback_verify_exchange` (50/50): Validate OAuth/OIDC callback state, issuer, redirect URI, code, nonce, client, and token response before creating an application session.
- `identity.oidc_discovery_jwks_snapshot` (49/50): Fetch issuer discovery metadata and JWKS into a versioned manifest with issuer, endpoints, key IDs, algorithms, cache policy, and hash receipts.
- `identity.jwt_claim_validation_receipt` (50/50): Validate JWT signature, issuer, audience, expiration, not-before, nonce, subject, authorized party, scopes, and tenant claims with a compact receipt.
- `identity.session_token_rotation_receipt` (48/50): Rotate session or refresh-token material on login, risk change, privilege change, or expiry with old/new token hash lineage and revocation evidence.
- `identity.scim_user_provision_sync` (50/50): Synchronize SCIM user create, update, activate, deactivate, and profile changes into an internal identity ledger with source authority receipts.
- `identity.scim_group_membership_sync` (49/50): Synchronize SCIM group membership adds, removals, renames, and group-resource changes with membership diff and access-impact receipts.
- `identity.rbac_policy_snapshot` (49/50): Snapshot roles, bindings, permissions, scopes, verbs, resources, subjects, and tenant contexts into a versioned authorization manifest.
- `identity.permission_decision_receipt` (50/50): Evaluate a subject-action-resource request against versioned RBAC/IAM/policy manifests and return allow, deny, reason, and evidence handles.
- `identity.role_change_approval_pack` (49/50): Prepare role, group, scope, or permission changes as approval packets with least-privilege diff, blast radius, requester, approver, and rollback evidence.
- `identity.audit_log_event_ingest` (49/50): Ingest identity, IAM, directory, admin, and access-policy audit events into a normalized evidence ledger with source and retention receipts.
- `identity.audit_log_retention_export_pack` (48/50): Create retention-bounded identity audit exports with time range, source, redaction, hash, chain-of-custody, and access-policy receipts.
- `identity.tenant_boundary_access_check` (50/50): Verify subject, token, role, resource, data partition, and request context all belong to the same allowed tenant boundary before action.
- `identity.api_key_lifecycle_sync` (48/50): Track API key creation, scope, network restriction, last use, expiration, rotation, deactivation, and owner mapping without storing raw key values.
- `identity.service_account_scope_review` (48/50): Review service-account scopes, roles, policies, tokens, owners, workloads, and last-use evidence for least-privilege drift.
- `identity.sso_metadata_certificate_monitor` (47/50): Monitor SSO issuer metadata, signing certificates, JWKS, key IDs, algorithms, validity windows, and rotation deadlines with alert receipts.
- `identity.mfa_enrollment_enforcement_check` (47/50): Check whether target users, admins, service owners, or risky sessions satisfy MFA enrollment and challenge policy before privileged action.
- `identity.jit_access_request_approval` (48/50): Prepare time-bounded access requests with reason, approver, scope, expiry, break-glass status, risk, and automatic revocation plan.
- `identity.access_review_campaign_packet` (48/50): Assemble periodic access-review packets for owners with users, groups, roles, last use, sensitive resources, recommendations, and attestation receipts.
- `identity.policy_as_code_eval_gate` (50/50): Run policy-as-code tests against proposed authorization, admission, or compliance policies and emit pass, fail, diff, and fixture receipts.
- `identity.k8s_rbac_dry_run_review` (49/50): Review Kubernetes Role, ClusterRole, RoleBinding, and ClusterRoleBinding changes with verb/resource/subject diff and escalation warnings.
- `identity.k8s_secret_inventory_receipt` (48/50): Inventory Kubernetes Secret metadata, namespaces, types, references, age, owner labels, and rotation status without exporting secret values.
- `identity.secret_rotation_proposal` (48/50): Prepare secret rotation proposals with affected services, lease/TTL, owners, rollout plan, backout plan, dependency checks, and approval receipts.
- `identity.secret_scanning_alert_route` (49/50): Route secret scanning alerts into owner triage, validity check, revocation proposal, rotation plan, and incident evidence workflows.
- `identity.break_glass_access_receipt` (48/50): Record emergency access request, reason, approver, scope, start/end time, compensating controls, audit links, and mandatory post-review receipt.

## Highest-Fit Candidates

- `identity.jwt_claim_validation_receipt` - JWT Claim Validation Receipt
- `identity.oauth_callback_verify_exchange` - OAuth Callback Verify Exchange
- `identity.permission_decision_receipt` - Permission Decision Receipt
- `identity.policy_as_code_eval_gate` - Policy As Code Eval Gate
- `identity.scim_user_provision_sync` - SCIM User Provision Sync
- `identity.tenant_boundary_access_check` - Tenant Boundary Access Check
- `identity.audit_log_event_ingest` - Audit Log Event Ingest
- `identity.k8s_rbac_dry_run_review` - K8s RBAC Dry Run Review
- `identity.oidc_discovery_jwks_snapshot` - OIDC Discovery JWKS Snapshot
- `identity.rbac_policy_snapshot` - RBAC Policy Snapshot
- `identity.role_change_approval_pack` - Role Change Approval Pack
- `identity.scim_group_membership_sync` - SCIM Group Membership Sync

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
