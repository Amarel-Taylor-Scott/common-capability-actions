# Privacy, Data Governance, Retention, DLP, Consent, And Cross-Border Worker Actions

Batch completed: `2026-06-09T19:48:27Z`

This slice catalogs consent receipts, GPC enforcement, consent mode gateways,
cookie banner audits, privacy-rights request workflows, DSAR verification and
exports, erasure reviews, retention and legal-hold gates, DLP classification,
PII redaction, sensitive-data discovery, data residency checks, transfer
assessment packs, privacy notice diffs, lineage privacy impact packets,
dataset purpose gates, and training-data privacy filters.

## Sources

- Regulation (EU) 2016/679: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- California Consumer Privacy Act: https://oag.ca.gov/privacy/ccpa
- Right of access: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/right-of-access/
- Global Privacy Control: https://w3c.github.io/gpc/
- Global Privacy Control: https://globalprivacycontrol.org/
- Set up consent mode on websites: https://developers.google.com/tag-platform/security/guides/consent
- Transparency and Consent Framework: https://iabeurope.eu/transparency-consent-framework/
- Sensitive Data Protection documentation: https://cloud.google.com/sensitive-data-protection/docs
- De-identifying sensitive data: https://cloud.google.com/sensitive-data-protection/docs/deidentify-sensitive-data
- What is Amazon Macie?: https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html
- Learn about data loss prevention: https://learn.microsoft.com/en-us/purview/dlp-learn-about-dlp
- Microsoft Presidio: https://microsoft.github.io/presidio/
- Managing the lifecycle of objects: https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html
- Locking objects with Object Lock: https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html
- Manage tables: https://cloud.google.com/bigquery/docs/managing-tables
- Learn about retention policies and retention labels: https://learn.microsoft.com/en-us/purview/retention
- OpenMetadata classification: https://docs.open-metadata.org/latest/how-to-guides/data-governance/classification
- DataHub tags: https://docs.datahub.com/docs/tags/
- OpenLineage documentation: https://openlineage.io/docs/
- Components of an AWS Config Rule: https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_components.html
- Understanding Column-level Security: https://docs.snowflake.com/en/user-guide/security-column-intro

## New Actions

- `privacy.consent_preference_receipt` (50/50): Normalize consent, opt-in, opt-out, purpose, jurisdiction, source, timestamp, and preference-version evidence into a durable receipt.
- `privacy.gpc_signal_enforcement_gate` (49/50): Detect Sec-GPC or navigator.globalPrivacyControl, map the signal to jurisdiction and purpose policy, and emit an opt-out enforcement receipt.
- `privacy.consent_mode_signal_gateway` (48/50): Translate internal consent states into tag-platform consent signals with purpose, region, timestamp, source, and destination receipts.
- `privacy.cookie_banner_audit_snapshot` (47/50): Capture public cookie/consent UI state, scripts, purposes, links, GPC support, and policy text evidence into a reviewable snapshot.
- `privacy.data_subject_request_intake` (50/50): Normalize privacy-rights requests into case records with request type, jurisdiction, subject handle, deadline clock, channel, and routing receipts.
- `privacy.dsar_identity_verification_pack` (49/50): Prepare identity-verification evidence for a data-subject request using minimal fields, requester authority, risk, and verification decision receipts.
- `privacy.data_subject_access_export_pack` (49/50): Assemble access-request exports with source systems, categories, redactions, third-party data exclusions, manifest hash, and custody receipt.
- `privacy.erasure_request_impact_review` (50/50): Map deletion requests to source systems, retention exceptions, legal holds, dependencies, deletion candidates, and approval receipts.
- `privacy.rectification_request_reconcile` (48/50): Reconcile correction requests across source-of-truth systems with field-level diff, authority, downstream sync, and receipt evidence.
- `privacy.processing_activity_record_snapshot` (49/50): Snapshot processing activities, purposes, legal basis, categories, recipients, retention, safeguards, owners, and system handles into a manifest.
- `privacy.data_retention_policy_snapshot` (49/50): Snapshot retention policies, labels, lifecycle rules, table expirations, object-lock settings, legal holds, and owner mappings into a versioned manifest.
- `privacy.retention_deletion_job_receipt` (50/50): Run or simulate retention-based deletion with candidate manifest, legal-hold exclusion, policy version, dry-run count, delete count, and evidence hash.
- `privacy.legal_hold_retention_override_gate` (50/50): Gate retention changes and deletion jobs against legal-hold, WORM, governance-mode, compliance-mode, owner, and approver evidence.
- `privacy.dlp_classification_batch` (50/50): Classify datasets, documents, objects, columns, messages, and files for sensitive-data types with policy version, match likelihood, and sample receipts.
- `privacy.pii_redaction_transform_receipt` (50/50): Apply redaction, masking, pseudonymization, or de-identification transforms with detector version, transform policy, before/after hashes, and review status.
- `privacy.sensitive_data_discovery_snapshot` (49/50): Snapshot sensitive-data discovery results across buckets, warehouses, tables, columns, files, and repositories with risk, owner, and freshness receipts.
- `privacy.data_residency_region_policy_check` (48/50): Check dataset, bucket, warehouse, key, processing, and transfer-region metadata against residency and jurisdiction policy before copy or processing.
- `privacy.cross_border_transfer_assessment_pack` (48/50): Prepare transfer-assessment packets with source, destination, data categories, safeguards, recipient, purpose, legal basis, risk, and approval receipts.
- `privacy.vendor_subprocessor_change_monitor` (47/50): Monitor vendor, subprocessor, destination, data category, region, and privacy notice changes with diff and stakeholder alert receipts.
- `privacy.breach_incident_notification_clock` (48/50): Start and track privacy/security incident notification clocks with discovery time, data categories, jurisdiction, affected subjects, owner, and decision receipts.
- `privacy.privacy_notice_change_diff` (47/50): Snapshot privacy notices, cookie policies, data-processing terms, and subprocessor pages with diff, date, source URL, and review routing receipts.
- `privacy.data_lineage_privacy_impact_pack` (49/50): Combine lineage, sensitivity tags, owners, purposes, regions, downstream systems, and processing activities into a privacy-impact packet.
- `privacy.dataset_access_purpose_check` (50/50): Check requested dataset access against declared purpose, sensitivity classification, subject consent, role, region, and retention policy before release.
- `privacy.training_data_privacy_filter` (49/50): Filter candidate training/eval data by consent, source license, sensitivity, retention, deletion requests, region policy, and de-identification status.
- `privacy.dlp_alert_triage_route` (48/50): Route DLP alerts with policy, matched sensitive type, activity, location, user, asset, severity, override, and remediation receipts.

## Highest-Fit Candidates

- `privacy.consent_preference_receipt` - Consent Preference Receipt
- `privacy.data_subject_request_intake` - Data Subject Request Intake
- `privacy.dataset_access_purpose_check` - Dataset Access Purpose Check
- `privacy.dlp_classification_batch` - DLP Classification Batch
- `privacy.erasure_request_impact_review` - Erasure Request Impact Review
- `privacy.legal_hold_retention_override_gate` - Legal Hold Retention Override Gate
- `privacy.pii_redaction_transform_receipt` - PII Redaction Transform Receipt
- `privacy.retention_deletion_job_receipt` - Retention Deletion Job Receipt
- `privacy.data_lineage_privacy_impact_pack` - Data Lineage Privacy Impact Pack
- `privacy.data_retention_policy_snapshot` - Data Retention Policy Snapshot
- `privacy.data_subject_access_export_pack` - Data Subject Access Export Pack
- `privacy.dsar_identity_verification_pack` - DSAR Identity Verification Pack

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
