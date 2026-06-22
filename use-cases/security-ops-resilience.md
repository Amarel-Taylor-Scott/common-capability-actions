# Security Operations / Vulnerability / Incident / Resilience Use Cases

## Batch 50 Expansion

High-fit CapabilityAction families:

- Security operations: CSF profiles, log-source coverage, Sigma/YARA detection
  validation, OCSF normalization, STIX/TAXII ingest, and ATT&CK detection
  mapping.
- Vulnerability management: CVE/NVD normalization, CVSS v4 scoring, EPSS/KEV
  prioritization, CSAF advisories, VEX affected status, OSV package matching,
  patch exceptions, and remediation SLA tracking.
- Incident response: triage, containment approval, forensic evidence chains,
  ransomware readiness, lessons learned, and response communications.
- Resilience and recovery: cyber-resiliency objectives, backup restore tests,
  disaster recovery runbook exercises, and business continuity dependencies.

Representative Batch 50 action IDs:

- `secops.csf_profile_gap_packet`
- `secops.security_log_source_coverage_packet`
- `secops.detection_rule_sigma_pack_review`
- `secops.yara_rule_validation_packet`
- `secops.ocsf_event_normalization_packet`
- `secops.threat_intel_stix_taxii_ingest_packet`
- `secops.attack_technique_detection_mapping_packet`
- `vuln.cve_record_normalization_packet`
- `vuln.nvd_enrichment_receipt`
- `vuln.cvss_v4_environmental_scoring_packet`
- `vuln.epss_kev_prioritization_packet`
- `vuln.csaf_advisory_ingest_packet`
- `vuln.vex_affected_status_gate`
- `vuln.osv_package_advisory_reconcile`
- `vuln.patch_exception_risk_acceptance_gate`
- `vuln.remediation_sla_tracking_packet`
- `incident.incident_triage_severity_packet`
- `incident.containment_action_approval_gate`
- `incident.forensic_evidence_chain_packet`
- `incident.ransomware_response_readiness_packet`
- `incident.post_incident_lessons_learned_packet`
- `resilience.cyber_resiliency_objective_mapping_packet`
- `resilience.backup_restore_test_receipt`
- `resilience.disaster_recovery_runbook_exercise_packet`
- `resilience.business_continuity_dependency_packet`

Primary Batch 50 report:

```text
/home/username/code_projects/common-capability-actions/reports/security-ops-resilience-worker-actions.md
```
