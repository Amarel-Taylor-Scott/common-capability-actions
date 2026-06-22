# Security Operations, Vulnerability Management, Incident Response, Resilience, Backup, And Disaster Recovery Worker Actions

Batch completed: `2026-06-10T01:04:24Z`

This slice adds CSF gap packets, log coverage, Sigma/YARA detection validation,
OCSF event normalization, STIX/TAXII threat-intel ingest, ATT&CK detection
mapping, CVE/NVD/CVSS/EPSS/KEV vulnerability receipts, CSAF and VEX advisory
workflows, OSV package reconciliation, patch exceptions, remediation SLA
tracking, incident triage, containment approval, forensic evidence chains,
ransomware readiness, lessons learned, cyber-resiliency mappings, backup
restore tests, disaster recovery exercises, and business-continuity dependency
packets.

## Sources

- NIST Cybersecurity Framework 2.0: https://www.nist.gov/cyberframework
- NIST SP 800-61 Rev. 2 Computer Security Incident Handling Guide: https://csrc.nist.gov/pubs/sp/800/61/r2/final
- NIST SP 800-40 Rev. 4 Enterprise Patch Management Planning: https://csrc.nist.gov/pubs/sp/800/40/r4/final
- NIST SP 800-184 Guide for Cybersecurity Event Recovery: https://csrc.nist.gov/pubs/sp/800/184/final
- NIST SP 800-34 Rev. 1 Contingency Planning Guide: https://csrc.nist.gov/pubs/sp/800/34/r1/final
- NIST SP 800-92 Computer Security Log Management: https://csrc.nist.gov/pubs/sp/800/92/final
- NIST SP 800-86 Forensic Techniques: https://csrc.nist.gov/pubs/sp/800/86/final
- NIST SP 800-53 Rev. 5: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- CISA Known Exploited Vulnerabilities Catalog: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- CISA Incident And Vulnerability Response Playbooks: https://www.cisa.gov/resources-tools/resources/federal-government-cybersecurity-incident-and-vulnerability-response-playbooks
- CISA Ransomware Guide: https://www.cisa.gov/stopransomware/ransomware-guide
- NVD Vulnerability APIs: https://nvd.nist.gov/developers/vulnerabilities
- CVE Record Format: https://www.cve.org/ResourcesSupport/AllResources/CVERecord
- CVSS v4.0 Specification: https://www.first.org/cvss/v4.0/specification-document
- Exploit Prediction Scoring System: https://www.first.org/epss/
- Common Security Advisory Framework 2.0: https://docs.oasis-open.org/csaf/csaf/v2.0/csaf-v2.0.html
- STIX 2.1: https://docs.oasis-open.org/cti/stix/v2.1/stix-v2.1.html
- TAXII 2.1: https://docs.oasis-open.org/cti/taxii/v2.1/taxii-v2.1.html
- MITRE ATT&CK: https://attack.mitre.org/
- Sigma Rule Specification: https://sigmahq.io/docs/basics/rules.html
- YARA Documentation: https://yara.readthedocs.io/en/stable/
- Open Cybersecurity Schema Framework: https://schema.ocsf.io/
- Open Source Vulnerability Schema: https://ossf.github.io/osv-schema/
- OpenVEX Specification: https://github.com/openvex/spec
- CycloneDX JSON Schema: https://cyclonedx.org/docs/1.6/json/

## New Actions

- `secops.csf_profile_gap_packet` (50/50): Prepare cybersecurity profile gap packets with current/target outcomes, CSF function/category mapping, priority, owner, evidence, risk, and improvement decision.
- `secops.security_log_source_coverage_packet` (49/50): Assess log-source coverage by asset, event class, timestamp, actor, action, outcome, retention, integrity, parsing status, OCSF mapping, and review decision.
- `secops.detection_rule_sigma_pack_review` (48/50): Review Sigma rule packs by title, log source, detection condition, fields, false positives, status, ATT&CK tags, test data, backend translation, and deployment decision.
- `secops.yara_rule_validation_packet` (47/50): Validate YARA rules by metadata, strings, conditions, modules, sample scope, false-positive corpus, compilation status, tag mapping, and reviewer decision.
- `secops.ocsf_event_normalization_packet` (48/50): Normalize security events into OCSF with category, class, profile, actor, device, endpoint, observables, severity, activity ID, raw event hash, and mapping confidence.
- `secops.threat_intel_stix_taxii_ingest_packet` (48/50): Ingest threat intelligence with TAXII collection, STIX object type, markings, valid-from/until, relationships, confidence, pattern syntax, deduplication, and distribution decision.
- `secops.attack_technique_detection_mapping_packet` (48/50): Map detections to ATT&CK techniques with tactic, technique/sub-technique, data source, detection logic, log requirements, test evidence, coverage gap, and residual risk.
- `vuln.cve_record_normalization_packet` (49/50): Normalize CVE records by ID, state, affected vendor/product/version, problem type, description, references, CNA, metrics, configurations, and publication/update dates.
- `vuln.nvd_enrichment_receipt` (49/50): Enrich vulnerabilities with NVD metadata, CVSS vectors, weaknesses, references, configurations, CPE applicability, publication/update dates, and KEV status.
- `vuln.cvss_v4_environmental_scoring_packet` (48/50): Prepare CVSS v4 environmental scoring packets with base, threat, environmental, supplemental metrics, vector strings, asset criticality, compensating controls, and reviewer decision.
- `vuln.epss_kev_prioritization_packet` (50/50): Prioritize vulnerabilities by EPSS score/percentile, KEV catalog status, CVSS, asset exposure, exploit evidence, business criticality, remediation deadline, and exception state.
- `vuln.csaf_advisory_ingest_packet` (48/50): Ingest CSAF advisories with document tracking, product tree, vulnerabilities, remediations, scores, references, flags, acknowledgments, and distribution status.
- `vuln.vex_affected_status_gate` (49/50): Gate VEX status by product, subcomponent, vulnerability, affected/not affected/fixed/under investigation state, justification, impact statement, timestamp, author, and document identity.
- `vuln.osv_package_advisory_reconcile` (48/50): Reconcile OSV advisories with package ecosystem, affected ranges/events, aliases, fixed versions, severity, references, credits, and SBOM component coordinates.
- `vuln.patch_exception_risk_acceptance_gate` (50/50): Gate patch exceptions by vulnerability, affected asset, exploit status, compensating controls, deadline, owner, business justification, acceptance duration, and approval evidence.
- `vuln.remediation_sla_tracking_packet` (49/50): Track vulnerability remediation SLAs with severity, KEV/EPSS status, asset criticality, ticket owner, due date, patch/test state, exception, verification, and closure evidence.
- `incident.incident_triage_severity_packet` (50/50): Triage incidents by detection source, affected assets, event timeline, impact, scope, sensitivity, confidence, severity, escalation, communications, and responder assignment.
- `incident.containment_action_approval_gate` (50/50): Gate containment actions by incident severity, proposed action, blast radius, business impact, rollback path, evidence preservation, approver, execution window, and communication plan.
- `incident.forensic_evidence_chain_packet` (49/50): Prepare forensic evidence packets with collection method, source, hash, timestamp, custodian, transfer, preservation, analysis notes, tools, reporting status, and chain-of-custody evidence.
- `incident.ransomware_response_readiness_packet` (49/50): Assess ransomware readiness with backups, restore tests, segmentation, identity controls, incident roles, communications, reporting contacts, tabletop evidence, and recovery priorities.
- `incident.post_incident_lessons_learned_packet` (48/50): Prepare lessons-learned packets with incident timeline, root causes, control gaps, response metrics, remediation tasks, owners, recurrence tests, recovery notes, and improvement decisions.
- `resilience.cyber_resiliency_objective_mapping_packet` (48/50): Map resiliency objectives to critical functions, disruption scenarios, recovery priorities, dependencies, metrics, communications, preventive controls, and restoration evidence.
- `resilience.backup_restore_test_receipt` (50/50): Record backup restore tests with system, data set, backup type, immutable/offline status, encryption, RPO/RTO, restore target, verification, failures, and remediation.
- `resilience.disaster_recovery_runbook_exercise_packet` (49/50): Prepare DR exercise packets with runbook version, scenario, roles, dependencies, recovery sequence, communication plan, RTO/RPO validation, gaps, and corrective actions.
- `resilience.business_continuity_dependency_packet` (48/50): Map business continuity dependencies with critical process, system, supplier, data, facility, people, maximum tolerable downtime, RTO/RPO, workaround, and owner.

## Highest-Fit Candidates

- `incident.containment_action_approval_gate` - Containment Action Approval Gate
- `incident.incident_triage_severity_packet` - Incident Triage Severity Packet
- `resilience.backup_restore_test_receipt` - Backup Restore Test Receipt
- `secops.csf_profile_gap_packet` - CSF Profile Gap Packet
- `vuln.epss_kev_prioritization_packet` - EPSS KEV Prioritization Packet
- `vuln.patch_exception_risk_acceptance_gate` - Patch Exception Risk Acceptance Gate
- `incident.forensic_evidence_chain_packet` - Forensic Evidence Chain Packet
- `incident.ransomware_response_readiness_packet` - Ransomware Response Readiness Packet
- `resilience.disaster_recovery_runbook_exercise_packet` - Disaster Recovery Runbook Exercise Packet
- `secops.security_log_source_coverage_packet` - Security Log Source Coverage Packet
- `vuln.cve_record_normalization_packet` - CVE Record Normalization Packet
- `vuln.nvd_enrichment_receipt` - NVD Enrichment Receipt

## Teleon Takeaways

- Security operations need source-backed receipts for log coverage, detection
  mappings, threat intelligence, incident triage, containment approval, and
  forensic evidence handling before agents make operational recommendations.
- Vulnerability management should preserve CVE/NVD/KEV/EPSS/CVSS/CSAF/VEX/OSV
  context, asset applicability, owners, deadlines, exceptions, and verification
  before remediation is closed or deferred.
- Backups and resilience claims are only evidence-backed after restore tests,
  DR exercises, runbook versions, RTO/RPO validation, dependency maps, and
  corrective-action ownership are recorded.
- Potentially disruptive response actions remain human-approval gates, not
  autonomous actions.

## Honest Gaps

- No package was installed and no NIST, CISA, NVD, CVE, FIRST, OASIS, MITRE,
  Sigma, YARA, OCSF, OSV, OpenVEX, CycloneDX, SIEM, EDR, scanner, backup
  system, DR system, cloud resource, paid API, secret, browser, container,
  exploit, payload, or production security system was executed or called by
  this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local security-ops, vulnerability, incident,
  backup, or DR integration is configured or healthy.
