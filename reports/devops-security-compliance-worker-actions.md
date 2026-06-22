# DevOps Security Compliance Worker Actions

Batch completed: `2026-06-09T16:28:30Z`

This batch expands the catalog into CI/CD, supply-chain security, vulnerability
management, cloud audit/config posture, Kubernetes policy, observability, and
incident-response workers.

## Sources Searched

- GitHub Actions workflow-run, checks, deployments, SBOM, artifact attestation,
  code scanning, secret scanning, Dependabot, and audit-log docs.
- OSV vulnerability API docs.
- SLSA provenance, in-toto attestation, CycloneDX, SPDX, and SARIF specs.
- Trivy documentation for container/SBOM/vulnerability scanning.
- AWS CloudTrail, AWS Config, IAM Access Analyzer, and Security Hub docs.
- Google Cloud Audit Logs and Cloud Asset Inventory docs.
- Azure Activity Log and Resource Graph docs.
- Kubernetes admission controller and audit logging docs.
- OPA Gatekeeper and Kyverno policy-report docs.
- Prometheus Alertmanager and alerting-rule docs.
- PagerDuty event management and incident docs.
- OpenTelemetry trace and log concepts.

## New Actions Added

| Action | Score | Category | Runtime | Why |
| --- | --- | --- | --- | --- |
| `devops.workflow_run_status_snapshot` | 49 | devops_sre | local_function | Snapshot CI workflow-run status, conclusion, commit SHA, attempt, timing, and log handles into a stable receipt. |
| `devops.check_suite_gate_receipt` | 49 | devops_sre | local_function | Evaluate check suites and check runs against merge/deploy policy and write a gate-decision receipt. |
| `devops.deployment_status_evidence_pack` | 48 | devops_sre | queue_worker | Package deployment environment, commit, status, actor, and timing evidence for release review and rollback decisions. |
| `supplychain.sbom_snapshot_normalize` | 49 | security_compliance | local_function | Export or ingest SBOM data and normalize packages, versions, ecosystems, hashes, and source handles. |
| `supplychain.artifact_attestation_verify_pack` | 50 | security_compliance | local_function | Verify build provenance or artifact attestations and emit signer, subject, builder, digest, and policy evidence. |
| `security.code_scanning_alert_triage` | 49 | security_compliance | local_function | Normalize code-scanning alerts into severity, rule, location, state, owner, and review receipts. |
| `security.secret_scanning_alert_route` | 50 | security_compliance | cloud_function | Route secret-scanning alerts to revocation, owner, ticket, and incident workflows without exposing raw secret values. |
| `security.dependabot_alert_triage` | 48 | security_compliance | local_function | Normalize dependency alerts into package, ecosystem, advisory, severity, patched version, and fix-routing receipts. |
| `security.osv_vulnerability_batch_check` | 50 | security_compliance | local_function | Check packages or commits against OSV in batches and record vulnerability, affected range, and source receipts. |
| `security.container_image_sbom_vuln_gate` | 48 | security_compliance | local_job | Generate or ingest container SBOM/vulnerability findings and gate image promotion by severity, fixability, and policy exceptions. |
| `security.sarif_result_normalize` | 48 | data_validation | local_function | Normalize SARIF runs, rules, results, fingerprints, levels, and locations into a compact findings ledger. |
| `security.iam_policy_diff_review` | 49 | security_compliance | local_function | Compare proposed IAM policy changes against access-analysis findings, privilege expansion rules, and approval policy. |
| `cloud.audit_event_evidence_pack` | 49 | security_compliance | local_job | Collect audit-log events for a principal, resource, time window, or incident into a normalized evidence packet. |
| `cloud.config_drift_snapshot` | 49 | devops_sre | cron_worker | Snapshot cloud resource inventory and configuration drift against expected state or policy baselines. |
| `cloud.security_finding_normalize` | 47 | security_compliance | queue_worker | Normalize cloud security findings into severity, resource, control, workflow state, owner, and remediation queue receipts. |
| `k8s.admission_policy_dry_run` | 49 | security_compliance | local_job | Evaluate Kubernetes admission policies against manifests or sample admission reviews before enforcement. |
| `k8s.policy_report_normalize` | 48 | security_compliance | k8s_job | Normalize Kubernetes policy report results across namespaces, resources, rules, severities, and compliance states. |
| `k8s.audit_event_evidence_pack` | 47 | security_compliance | local_job | Package Kubernetes audit events for subject, verb, resource, namespace, and time-window investigations. |
| `incident.alert_dedupe_route` | 49 | notification_alerting | cloud_function | Deduplicate alerts by fingerprint or dedup key and route grouped incidents to the right escalation path. |
| `observability.trace_log_correlation_pack` | 47 | devops_sre | local_job | Collect trace IDs, span attributes, log excerpts, alert labels, and time windows into an incident evidence bundle. |
| `compliance.audit_log_retention_export` | 48 | security_compliance | cron_worker | Export audit logs on a schedule with retention-window, source-hash, pagination, and completeness receipts. |

## Top Teleon Candidates

- `supplychain.artifact_attestation_verify_pack`
- `security.secret_scanning_alert_route`
- `security.osv_vulnerability_batch_check`
- `devops.workflow_run_status_snapshot`
- `devops.check_suite_gate_receipt`
- `security.iam_policy_diff_review`
- `cloud.audit_event_evidence_pack`
- `cloud.config_drift_snapshot`
- `k8s.admission_policy_dry_run`
- `incident.alert_dedupe_route`

## Runtime Decomposition

- `local_function` / `local_job`: SBOM parsing, SARIF normalization, OSV checks, IAM policy diffing.
- `cloud_function`: webhook intake for CI, security findings, deployments, alerts.
- `queue_worker`: alert/finding normalization, retryable evidence packing, duplicate suppression.
- `cron_worker`: audit exports, drift snapshots, periodic vuln/finding refresh.
- `k8s_job`: image scan gates, policy-report normalization, cluster audit evidence.
- `human_review`: deployment, rollback, IAM expansion, alert suppression, policy enforcement.

## Quarantine Items Added

- auto-merge, deploy, rollback, or rerun based on partial CI status
- raw secret export or agent-visible secret scanning payload
- IAM privilege expansion or cloud remediation without review
- Kubernetes admission enforcement or fail-open policy changes without dry-run evidence
- incident auto-resolve, suppress, or page-external action without routing policy

## Honest Gaps

- No provider API was called.
- No API key, secret, paid API, cloud resource, container, or untrusted code was used.
- No scanner, admission controller, or incident tool was installed or run.
- Entries are source-backed candidate actions; live adapters and policy harnesses need separate implementation and approval.

Next research slice: data engineering, warehouse, ELT, reverse-ETL, data quality, lineage, and analytics worker actions.
