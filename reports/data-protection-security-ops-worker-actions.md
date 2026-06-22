# Data Protection, Secrets, Certificates, KMS, Policy, And Security Operations Worker Actions

Batch completed: `2026-06-09T20:14:19Z`

This slice catalogs encryption-key inventory, encrypted-resource coverage,
KMS/key-vault policy drift and rotation readiness, non-secret data-key usage
receipts, secret inventory and rotation, lease renew/revoke receipts, K8s secret
mount policy checks, leaked-secret remediation, certificate expiry and ACME
readiness, PKI issuer policy, trust-bundle distribution, mTLS workload identity,
TLS key reuse checks, admission policy validation, Kyverno exception review,
Gatekeeper template linting, policy-report triage, runtime detection rule packs,
runtime alert evidence, and security incident containment dry-runs.

## Sources

- PKI secrets engine: https://developer.hashicorp.com/vault/docs/secrets/pki
- KV secrets engine - version 2: https://developer.hashicorp.com/vault/docs/secrets/kv/kv-v2
- Database secrets engine: https://developer.hashicorp.com/vault/docs/secrets/databases
- Rotate AWS Secrets Manager secrets: https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html
- AWS Key Management Service: https://docs.aws.amazon.com/kms/latest/developerguide/overview.html
- Rotating AWS KMS keys: https://docs.aws.amazon.com/kms/latest/developerguide/rotating-keys.html
- What is AWS Certificate Manager?: https://docs.aws.amazon.com/acm/latest/userguide/acm-overview.html
- Secret Manager documentation: https://docs.cloud.google.com/secret-manager/docs
- Cloud Key Management Service documentation: https://docs.cloud.google.com/kms/docs
- Azure Key Vault overview: https://learn.microsoft.com/en-us/azure/key-vault/general/overview
- Azure Key Vault secrets: https://learn.microsoft.com/en-us/azure/key-vault/secrets/overview
- Certificate resource: https://cert-manager.io/docs/usage/certificate/
- ACME Client Implementations: https://letsencrypt.org/docs/client-options/
- SPIFFE Overview: https://spiffe.io/docs/latest/spiffe-about/overview/
- SPIRE Concepts: https://spiffe.io/docs/latest/spire-about/spire-concepts/
- Kyverno ClusterPolicy: https://kyverno.io/docs/policy-types/cluster-policy/
- Constraint Templates: https://open-policy-agent.github.io/gatekeeper/website/docs/constrainttemplates/
- Validating Admission Policy: https://kubernetes.io/docs/reference/access-authn-authz/validating-admission-policy/
- Falco documentation: https://falco.org/docs/
- Manage secret scanning alerts: https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-secret-scanning-alerts
- Secrets Management Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html
- NIST SP 800-63B: https://pages.nist.gov/800-63-4/sp800-63b.html
- Cosign signing overview: https://docs.sigstore.dev/cosign/signing/overview/

## New Actions

- `dataprotection.encryption_key_inventory_snapshot` (50/50): Snapshot KMS/key-vault keys, aliases, regions, owners, rotation status, protection level, usage, and policy handles.
- `dataprotection.encrypted_resource_coverage_check` (50/50): Check resources, storage, databases, queues, secrets, and backups for encryption key attachment, owner, exception, and policy evidence.
- `dataprotection.kms_key_policy_drift_review` (49/50): Compare KMS/key-vault policy, IAM, grants, access, aliases, and deny/allow changes against a known-good manifest.
- `dataprotection.kms_key_rotation_readiness` (50/50): Prepare key-rotation readiness with impacted resources, alias strategy, dependency map, rollback/reencrypt plan, age, and approval evidence.
- `dataprotection.data_key_usage_receipt` (48/50): Record envelope-encryption context, key handle, purpose, caller, asset, algorithm, and audit handle without exposing plaintext data keys.
- `secrets.secret_inventory_snapshot` (50/50): Snapshot secret handles, managers, owners, consumers, age, rotation policy, last access, labels, and orphaned/unknown secret gaps.
- `secrets.rotation_readiness_review` (50/50): Prepare secret rotation with current version metadata, consumers, cutover plan, rollback handle, test status, and owner approval.
- `secrets.rotation_execution_receipt` (49/50): Record approved secret rotation stages, version labels, consumer rollout, validation, revocation, rollback status, and audit handles.
- `secrets.lease_renew_revoke_receipt` (48/50): Record dynamic credential lease issue, renewal, expiration, revocation, consumer, purpose, and audit evidence without exposing the credential.
- `secrets.k8s_secret_mount_policy_check` (49/50): Check Kubernetes Secret references, volume/env mounts, namespace boundaries, service accounts, labels, and policy exceptions.
- `secrets.secret_scanning_remediation_pack` (50/50): Prepare remediation evidence for leaked-secret alerts with provider, location, validity, owner, revocation, rotation, and closure receipts.
- `secrets.plaintext_secret_exposure_triage` (49/50): Triage suspected plaintext secret exposure with source, scope, secret type, blast radius, revocation route, and evidence handles.
- `certificate.cert_expiry_renewal_snapshot` (50/50): Snapshot certificates, SANs, issuers, expiry, renewal windows, target secrets, regions, owners, and validation status.
- `certificate.acme_challenge_readiness_check` (48/50): Check ACME issuer, challenge type, DNS/HTTP route, domain ownership, rate-limit risk, and renewal readiness before requesting certificates.
- `certificate.pki_issuer_policy_review` (49/50): Review PKI issuer roles, allowed domains, usages, TTLs, key type, revocation, CRL, and approval evidence.
- `certificate.trust_bundle_distribution_snapshot` (48/50): Snapshot trust bundles, roots/intermediates, distribution targets, workloads, freshness, owners, and mismatch evidence.
- `certificate.mtls_workload_identity_receipt` (49/50): Record SPIFFE/SPIRE workload identity, SVID, trust domain, attestation source, mTLS peer, and policy decision evidence.
- `certificate.tls_private_key_reuse_check` (47/50): Detect certificate private-key reuse risk through public-key fingerprints, issuer, SANs, workloads, secret handles, and rotation status.
- `policy.admission_policy_bundle_validate` (50/50): Validate Kubernetes admission-policy bundles across CEL, Kyverno, Gatekeeper constraints, match scope, failure mode, and test fixtures.
- `policy.kyverno_exception_review` (48/50): Review Kyverno policy exceptions with namespace, resource, expiration, owner, reason, blast radius, and compensating control evidence.
- `policy.gatekeeper_constraint_template_lint` (47/50): Lint Gatekeeper ConstraintTemplates for structural schema, Rego/CEL version, parameter shape, match scope, and fixture coverage.
- `policy.policy_report_triage_route` (48/50): Route policy violations with engine, policy, resource, severity, owner, exception status, trend, and remediation playbook evidence.
- `secops.runtime_detection_rule_pack` (48/50): Package runtime detection rules with source, engine, severity, scope, test events, false-positive notes, and response mapping.
- `secops.runtime_alert_evidence_pack` (49/50): Compile runtime security alert evidence with rule, process, container, namespace, workload, syscall/event, owner, and containment route.
- `secops.security_incident_containment_dry_run` (50/50): Dry-run containment actions with affected identities, secrets, hosts, workloads, network scope, blast radius, rollback, and approver evidence.

## Highest-Fit Candidates

- `certificate.cert_expiry_renewal_snapshot` - Certificate Expiry Renewal Snapshot
- `dataprotection.encrypted_resource_coverage_check` - Encrypted Resource Coverage Check
- `dataprotection.encryption_key_inventory_snapshot` - Encryption Key Inventory Snapshot
- `dataprotection.kms_key_rotation_readiness` - KMS Key Rotation Readiness
- `policy.admission_policy_bundle_validate` - Admission Policy Bundle Validate
- `secops.security_incident_containment_dry_run` - Security Incident Containment Dry Run
- `secrets.rotation_readiness_review` - Secret Rotation Readiness Review
- `secrets.secret_inventory_snapshot` - Secret Inventory Snapshot
- `secrets.secret_scanning_remediation_pack` - Secret Scanning Remediation Pack
- `certificate.mtls_workload_identity_receipt` - mTLS Workload Identity Receipt
- `certificate.pki_issuer_policy_review` - PKI Issuer Policy Review
- `dataprotection.kms_key_policy_drift_review` - KMS Key Policy Drift Review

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
