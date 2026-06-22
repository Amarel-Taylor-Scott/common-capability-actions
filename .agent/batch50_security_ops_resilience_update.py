#!/usr/bin/env python3
"""Append Batch 50 security operations, vulnerability, incident, resilience, backup, and DR actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T01:04:24Z"
BATCH = 50
SLICE = "security operations, vulnerability management, incident response, resilience, backup, and disaster recovery workflows"
NEXT_SLICE = "secure SDLC, software supply chain, artifact signing, release engineering, dependency governance, and provenance workflows"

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
    ("nist.csf_2_0", "NIST Cybersecurity Framework 2.0", "https://www.nist.gov/cyberframework", "National Institute of Standards and Technology", "Official CSF context for govern, identify, protect, detect, respond, recover functions, profiles, tiers, categories, and cybersecurity outcomes."),
    ("nist.sp800_61r2", "NIST SP 800-61 Rev. 2 Computer Security Incident Handling Guide", "https://csrc.nist.gov/pubs/sp/800/61/r2/final", "National Institute of Standards and Technology", "Official incident-handling context for preparation, detection, analysis, containment, eradication, recovery, post-incident activity, and incident coordination."),
    ("nist.sp800_40r4", "NIST SP 800-40 Rev. 4 Enterprise Patch Management Planning", "https://csrc.nist.gov/pubs/sp/800/40/r4/final", "National Institute of Standards and Technology", "Official patch-management context for enterprise risk response, inventory, prioritization, testing, deployment, exceptions, and continuous improvement."),
    ("nist.sp800_184", "NIST SP 800-184 Guide for Cybersecurity Event Recovery", "https://csrc.nist.gov/pubs/sp/800/184/final", "National Institute of Standards and Technology", "Official cybersecurity recovery context for event recovery planning, scenarios, recovery metrics, restoration priorities, communications, and lessons learned."),
    ("nist.sp800_34r1", "NIST SP 800-34 Rev. 1 Contingency Planning Guide", "https://csrc.nist.gov/pubs/sp/800/34/r1/final", "National Institute of Standards and Technology", "Official contingency-planning context for business impact analysis, preventive controls, recovery strategies, plan development, testing, training, and maintenance."),
    ("nist.sp800_92", "NIST SP 800-92 Computer Security Log Management", "https://csrc.nist.gov/pubs/sp/800/92/final", "National Institute of Standards and Technology", "Official log-management context for log generation, transmission, storage, analysis, retention, protection, and operational review."),
    ("nist.sp800_86", "NIST SP 800-86 Forensic Techniques", "https://csrc.nist.gov/pubs/sp/800/86/final", "National Institute of Standards and Technology", "Official forensic-techniques context for evidence collection, examination, analysis, reporting, chain of custody, and incident evidence handling."),
    ("nist.sp800_53_rev5", "NIST SP 800-53 Rev. 5", "https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final", "National Institute of Standards and Technology", "Official security and privacy control catalog context for incident response, contingency planning, audit, vulnerability monitoring, configuration, access, and control assessment."),
    ("cisa.kev", "CISA Known Exploited Vulnerabilities Catalog", "https://www.cisa.gov/known-exploited-vulnerabilities-catalog", "Cybersecurity and Infrastructure Security Agency", "Official KEV context for actively exploited vulnerabilities, required remediation dates, vendor/product names, CVEs, vulnerability names, and operational directives."),
    ("cisa.incident_vulnerability_playbooks", "CISA Incident And Vulnerability Response Playbooks", "https://www.cisa.gov/resources-tools/resources/federal-government-cybersecurity-incident-and-vulnerability-response-playbooks", "Cybersecurity and Infrastructure Security Agency", "Official CISA playbook context for incident response phases, vulnerability response, coordination, communications, remediation tracking, and federal response workflows."),
    ("cisa.ransomware_guide", "CISA Ransomware Guide", "https://www.cisa.gov/stopransomware/ransomware-guide", "Cybersecurity and Infrastructure Security Agency", "Official ransomware guide context for preparation, prevention, detection, response, recovery, backups, communication, and victim guidance."),
    ("nvd.api", "NVD Vulnerability APIs", "https://nvd.nist.gov/developers/vulnerabilities", "National Vulnerability Database", "Official NVD API context for CVE search, CVSS metrics, CPE applicability, configurations, references, weaknesses, publication/update dates, and pagination."),
    ("cve.record_format", "CVE Record Format", "https://www.cve.org/ResourcesSupport/AllResources/CVERecord", "CVE Program", "Official CVE record context for CVE IDs, CNA assignments, affected products, descriptions, references, problem types, metrics, configurations, and record states."),
    ("first.cvss_v4", "CVSS v4.0 Specification", "https://www.first.org/cvss/v4.0/specification-document", "FIRST", "Official CVSS v4.0 context for base, threat, environmental, supplemental metrics, scoring, vector strings, and vulnerability severity communication."),
    ("first.epss", "Exploit Prediction Scoring System", "https://www.first.org/epss/", "FIRST", "Official EPSS context for probability-based exploit prediction, data files, model versions, scores, percentiles, and vulnerability prioritization."),
    ("oasis.csaf", "Common Security Advisory Framework 2.0", "https://docs.oasis-open.org/csaf/csaf/v2.0/csaf-v2.0.html", "OASIS", "Official CSAF context for machine-readable security advisories, product trees, vulnerabilities, remediation, scores, references, and document tracking."),
    ("oasis.stix", "STIX 2.1", "https://docs.oasis-open.org/cti/stix/v2.1/stix-v2.1.html", "OASIS", "Official STIX context for cyber-threat intelligence objects, relationships, indicators, observed data, campaigns, malware, attack patterns, identity, and markings."),
    ("oasis.taxii", "TAXII 2.1", "https://docs.oasis-open.org/cti/taxii/v2.1/taxii-v2.1.html", "OASIS", "Official TAXII context for threat-intelligence collection discovery, API roots, collections, manifests, objects, filters, and transport workflows."),
    ("mitre.attack", "MITRE ATT&CK", "https://attack.mitre.org/", "MITRE", "Official ATT&CK context for adversary tactics, techniques, mitigations, detections, groups, software, campaigns, and enterprise technique mappings."),
    ("sigma.rules", "Sigma Rule Specification", "https://sigmahq.io/docs/basics/rules.html", "Sigma", "Official Sigma context for generic SIEM detection rules, titles, log sources, detection conditions, fields, false positives, tags, and rule metadata."),
    ("yara.docs", "YARA Documentation", "https://yara.readthedocs.io/en/stable/", "YARA", "Official YARA context for pattern-matching rules, strings, conditions, modules, metadata, rule compilation, and malware-family detection workflows."),
    ("ocsf.schema", "Open Cybersecurity Schema Framework", "https://schema.ocsf.io/", "OCSF", "Official OCSF context for normalized security event classes, categories, profiles, attributes, objects, observables, and schema mappings."),
    ("osv.schema", "Open Source Vulnerability Schema", "https://ossf.github.io/osv-schema/", "Open Source Security Foundation", "Official OSV schema context for open-source vulnerability records, affected packages, events, ranges, aliases, severity, database-specific metadata, and credits."),
    ("openvex.spec", "OpenVEX Specification", "https://github.com/openvex/spec", "OpenVEX", "Official OpenVEX context for vulnerability exploitability statements, affected/not affected status, products, subcomponents, justifications, and document metadata."),
    ("cyclonedx.json_schema", "CycloneDX JSON Schema", "https://cyclonedx.org/docs/1.6/json/", "CycloneDX", "Official CycloneDX JSON context for software bill of materials, vulnerabilities, VEX data, components, dependencies, services, metadata, licenses, and tool evidence."),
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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_security_ops_resilience_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_security_incident_vulnerability_or_recovery_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "asset_incident_vulnerability_or_recovery_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + asset_incident_vulnerability_or_recovery_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_security_ops_resilience_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["execute_exploit_or_payload", "take_destructive_response_action_without_approval", "publish_sensitive_incident_details"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "asset_incident_vulnerability_or_recovery_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "secops.csf_profile_gap_packet", "name": "CSF Profile Gap Packet", "cat": "security_compliance", "score": 50, "sources": ["nist.csf_2_0", "nist.sp800_53_rev5"], "one": "Prepare cybersecurity profile gap packets with current/target outcomes, CSF function/category mapping, priority, owner, evidence, risk, and improvement decision.", "problem": "Agents need CSF profile receipts before recommending security program improvements.", "receipts": ["profile_ref", "function_set", "gap_count", "owner_count", "decision"], "forbidden": ["claim_csf_alignment_without_profile_evidence", "hide_unowned_gap", "treat_unreviewed_summary_as_control_evidence"]},
    {"id": "secops.security_log_source_coverage_packet", "name": "Security Log Source Coverage Packet", "cat": "notification_alerting", "score": 49, "sources": ["nist.sp800_92", "ocsf.schema", "nist.sp800_53_rev5"], "one": "Assess log-source coverage by asset, event class, timestamp, actor, action, outcome, retention, integrity, parsing status, OCSF mapping, and review decision.", "problem": "Agents need log coverage receipts before claiming monitoring or detection readiness.", "receipts": ["asset_scope", "log_source_count", "coverage_gap_count", "ocsf_mapping_status", "decision"], "forbidden": ["claim_detection_coverage_without_logs", "drop_retention_or_integrity_context", "normalize_security_events_without_source_mapping"]},
    {"id": "secops.detection_rule_sigma_pack_review", "name": "Detection Rule Sigma Pack Review", "cat": "data_validation", "score": 48, "sources": ["sigma.rules", "mitre.attack", "nist.sp800_92"], "one": "Review Sigma rule packs by title, log source, detection condition, fields, false positives, status, ATT&CK tags, test data, backend translation, and deployment decision.", "problem": "Agents need detection-rule receipts before promoting SIEM content.", "receipts": ["rule_pack_ref", "rule_count", "attack_mapping_count", "test_status", "decision"], "forbidden": ["deploy_detection_rule_without_log_source_and_test", "hide_false_positive_context", "claim_attack_coverage_from_unmapped_rules"], "secrets": False},
    {"id": "secops.yara_rule_validation_packet", "name": "YARA Rule Validation Packet", "cat": "data_validation", "score": 47, "sources": ["yara.docs", "mitre.attack"], "one": "Validate YARA rules by metadata, strings, conditions, modules, sample scope, false-positive corpus, compilation status, tag mapping, and reviewer decision.", "problem": "Agents need safe pattern-matching receipts before deploying malware detection rules.", "receipts": ["rule_ref", "compile_status", "sample_scope", "false_positive_status", "decision"], "forbidden": ["deploy_uncompiled_or_untested_yara_rule", "store_malware_samples_without_handling_policy", "claim_family_detection_without_scope"], "secrets": False},
    {"id": "secops.ocsf_event_normalization_packet", "name": "OCSF Event Normalization Packet", "cat": "structured_extraction", "score": 48, "sources": ["ocsf.schema", "nist.sp800_92"], "one": "Normalize security events into OCSF with category, class, profile, actor, device, endpoint, observables, severity, activity ID, raw event hash, and mapping confidence.", "problem": "Agents need normalized event receipts before correlation, analytics, or case enrichment.", "receipts": ["source_log_ref", "ocsf_class", "mapping_confidence", "raw_event_hash", "decision"], "forbidden": ["drop_raw_event_linkage", "hide_low_confidence_mapping", "change_event_meaning_during_normalization"]},
    {"id": "secops.threat_intel_stix_taxii_ingest_packet", "name": "Threat Intel STIX TAXII Ingest Packet", "cat": "api_connector", "score": 48, "sources": ["oasis.stix", "oasis.taxii"], "one": "Ingest threat intelligence with TAXII collection, STIX object type, markings, valid-from/until, relationships, confidence, pattern syntax, deduplication, and distribution decision.", "problem": "Agents need CTI feed receipts before enriching detections or cases.", "receipts": ["collection_ref", "object_count", "marking_status", "confidence_summary", "decision"], "forbidden": ["share_tlp_restricted_intel_without_marking_review", "ingest_unversioned_cti_without_source", "act_on_low_confidence_indicator_without_policy"]},
    {"id": "secops.attack_technique_detection_mapping_packet", "name": "ATT&CK Technique Detection Mapping Packet", "cat": "context_verification", "score": 48, "sources": ["mitre.attack", "sigma.rules", "ocsf.schema"], "one": "Map detections to ATT&CK techniques with tactic, technique/sub-technique, data source, detection logic, log requirements, test evidence, coverage gap, and residual risk.", "problem": "Agents need technique-to-detection receipts before claiming adversary coverage.", "receipts": ["technique_ref", "detection_ref", "data_source_status", "test_status", "decision"], "forbidden": ["claim_attack_coverage_without_detection_and_data_source", "ignore_subtechnique_or_gap_context", "close_coverage_gap_without_test_evidence"], "secrets": False},
    {"id": "vuln.cve_record_normalization_packet", "name": "CVE Record Normalization Packet", "cat": "structured_extraction", "score": 49, "sources": ["cve.record_format", "nvd.api"], "one": "Normalize CVE records by ID, state, affected vendor/product/version, problem type, description, references, CNA, metrics, configurations, and publication/update dates.", "problem": "Agents need canonical vulnerability receipts before enrichment, matching, or prioritization.", "receipts": ["cve_id", "record_state", "affected_count", "reference_count", "source_hash"], "forbidden": ["merge_different_cves_without_alias_review", "drop_affected_version_or_record_state", "treat_unreviewed_description_as_asset_match"], "secrets": False},
    {"id": "vuln.nvd_enrichment_receipt", "name": "NVD Enrichment Receipt", "cat": "search_retrieval", "score": 49, "sources": ["nvd.api", "first.cvss_v4", "cisa.kev"], "one": "Enrich vulnerabilities with NVD metadata, CVSS vectors, weaknesses, references, configurations, CPE applicability, publication/update dates, and KEV status.", "problem": "Agents need source-backed vulnerability enrichment before prioritization or SLA decisions.", "receipts": ["cve_id", "nvd_last_modified", "cvss_status", "kev_status", "decision"], "forbidden": ["prioritize_vulnerability_without_source_timestamp", "ignore_configuration_applicability", "hide_unknown_or_missing_cvss"]},
    {"id": "vuln.cvss_v4_environmental_scoring_packet", "name": "CVSS v4 Environmental Scoring Packet", "cat": "data_validation", "score": 48, "sources": ["first.cvss_v4", "nvd.api"], "one": "Prepare CVSS v4 environmental scoring packets with base, threat, environmental, supplemental metrics, vector strings, asset criticality, compensating controls, and reviewer decision.", "problem": "Agents need local-context scoring receipts before changing severity or remediation priority.", "receipts": ["cve_id", "base_vector", "environmental_vector", "asset_scope", "decision"], "forbidden": ["change_severity_without_vector_and_asset_context", "hide_assumption_or_compensating_control", "mix_cvss_versions_without_marker"]},
    {"id": "vuln.epss_kev_prioritization_packet", "name": "EPSS KEV Prioritization Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["first.epss", "cisa.kev", "nvd.api"], "one": "Prioritize vulnerabilities by EPSS score/percentile, KEV catalog status, CVSS, asset exposure, exploit evidence, business criticality, remediation deadline, and exception state.", "problem": "Agents need exploit-likelihood and active-exploitation receipts before vulnerability routing.", "receipts": ["cve_id", "epss_score", "kev_status", "asset_exposure", "decision"], "forbidden": ["defer_kev_item_without_risk_acceptance", "prioritize_from_cvss_alone_when_kev_or_epss_available", "hide_remediation_deadline"]},
    {"id": "vuln.csaf_advisory_ingest_packet", "name": "CSAF Advisory Ingest Packet", "cat": "api_connector", "score": 48, "sources": ["oasis.csaf", "cve.record_format"], "one": "Ingest CSAF advisories with document tracking, product tree, vulnerabilities, remediations, scores, references, flags, acknowledgments, and distribution status.", "problem": "Agents need vendor-advisory receipts before asset matching or customer notification.", "receipts": ["advisory_ref", "product_count", "vulnerability_count", "remediation_count", "decision"], "forbidden": ["notify_or_remediate_from_unverified_advisory", "drop_product_tree_context", "ignore_advisory_revision_status"], "secrets": False},
    {"id": "vuln.vex_affected_status_gate", "name": "VEX Affected Status Gate", "cat": "data_validation", "score": 49, "sources": ["openvex.spec", "cyclonedx.json_schema", "oasis.csaf"], "one": "Gate VEX status by product, subcomponent, vulnerability, affected/not affected/fixed/under investigation state, justification, impact statement, timestamp, author, and document identity.", "problem": "Agents need exploitability-status receipts before suppressing vulnerabilities or customer advisories.", "receipts": ["product_ref", "vulnerability_ref", "vex_status", "justification", "decision"], "forbidden": ["suppress_vulnerability_without_vex_status_and_justification", "reuse_vex_for_wrong_product_or_version", "hide_under_investigation_state"]},
    {"id": "vuln.osv_package_advisory_reconcile", "name": "OSV Package Advisory Reconcile", "cat": "context_verification", "score": 48, "sources": ["osv.schema", "cve.record_format", "cyclonedx.json_schema"], "one": "Reconcile OSV advisories with package ecosystem, affected ranges/events, aliases, fixed versions, severity, references, credits, and SBOM component coordinates.", "problem": "Agents need package-level vulnerability receipts before dependency remediation.", "receipts": ["package_ref", "ecosystem", "affected_range_count", "fixed_version_status", "decision"], "forbidden": ["match_dependency_vuln_without_ecosystem_and_range", "ignore_alias_or_fixed_event", "update_dependency_without_compatibility_review"], "secrets": False},
    {"id": "vuln.patch_exception_risk_acceptance_gate", "name": "Patch Exception Risk Acceptance Gate", "cat": "human_approval_review", "score": 50, "sources": ["nist.sp800_40r4", "cisa.kev", "nist.sp800_53_rev5"], "one": "Gate patch exceptions by vulnerability, affected asset, exploit status, compensating controls, deadline, owner, business justification, acceptance duration, and approval evidence.", "problem": "Agents must not defer remediation without explicit risk acceptance receipts.", "receipts": ["exception_ref", "cve_id", "asset_ref", "expires_at", "decision"], "forbidden": ["defer_patch_without_owner_approval", "extend_exception_without_expiry_and_compensating_controls", "accept_kev_risk_without_escalation"]},
    {"id": "vuln.remediation_sla_tracking_packet", "name": "Remediation SLA Tracking Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nist.sp800_40r4", "cisa.incident_vulnerability_playbooks", "cisa.kev"], "one": "Track vulnerability remediation SLAs with severity, KEV/EPSS status, asset criticality, ticket owner, due date, patch/test state, exception, verification, and closure evidence.", "problem": "Agents need remediation lifecycle receipts before closing vulnerability work.", "receipts": ["ticket_ref", "asset_ref", "due_date", "verification_status", "decision"], "forbidden": ["close_vulnerability_without_verification", "miss_sla_without_escalation", "lose_exception_or_owner_context"]},
    {"id": "incident.incident_triage_severity_packet", "name": "Incident Triage Severity Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["nist.sp800_61r2", "cisa.incident_vulnerability_playbooks", "nist.sp800_53_rev5"], "one": "Triage incidents by detection source, affected assets, event timeline, impact, scope, sensitivity, confidence, severity, escalation, communications, and responder assignment.", "problem": "Agents need triage receipts before escalation or response automation.", "receipts": ["incident_ref", "severity", "affected_asset_count", "confidence", "decision"], "forbidden": ["escalate_or_close_incident_without_triage_evidence", "hide_sensitive_scope_or_confidence", "notify_external_party_without_review"]},
    {"id": "incident.containment_action_approval_gate", "name": "Containment Action Approval Gate", "cat": "human_approval_review", "score": 50, "sources": ["nist.sp800_61r2", "cisa.incident_vulnerability_playbooks"], "one": "Gate containment actions by incident severity, proposed action, blast radius, business impact, rollback path, evidence preservation, approver, execution window, and communication plan.", "problem": "Agents must not isolate, disable, block, or revoke critical systems without approval receipts.", "receipts": ["incident_ref", "containment_action", "blast_radius", "rollback_status", "decision"], "forbidden": ["take_destructive_containment_without_approval", "destroy_evidence_before_preservation", "ignore_business_impact_or_rollback"]},
    {"id": "incident.forensic_evidence_chain_packet", "name": "Forensic Evidence Chain Packet", "cat": "security_compliance", "score": 49, "sources": ["nist.sp800_86", "nist.sp800_61r2"], "one": "Prepare forensic evidence packets with collection method, source, hash, timestamp, custodian, transfer, preservation, analysis notes, tools, reporting status, and chain-of-custody evidence.", "problem": "Agents need evidence-chain receipts before analysis, escalation, or legal review.", "receipts": ["evidence_ref", "hash", "custodian_ref", "collection_time", "decision"], "forbidden": ["alter_evidence_without_chain_update", "analyze_without_preservation_record", "publish_sensitive_forensic_details"]},
    {"id": "incident.ransomware_response_readiness_packet", "name": "Ransomware Response Readiness Packet", "cat": "security_compliance", "score": 49, "sources": ["cisa.ransomware_guide", "nist.sp800_61r2", "nist.sp800_34r1"], "one": "Assess ransomware readiness with backups, restore tests, segmentation, identity controls, incident roles, communications, reporting contacts, tabletop evidence, and recovery priorities.", "problem": "Agents need readiness receipts before declaring ransomware response capability.", "receipts": ["readiness_scope", "backup_status", "restore_test_status", "role_count", "decision"], "forbidden": ["claim_ransomware_ready_without_restore_test", "hide_unassigned_response_role", "skip_communications_or_reporting_plan"]},
    {"id": "incident.post_incident_lessons_learned_packet", "name": "Post Incident Lessons Learned Packet", "cat": "document_decomposition", "score": 48, "sources": ["nist.sp800_61r2", "nist.sp800_184"], "one": "Prepare lessons-learned packets with incident timeline, root causes, control gaps, response metrics, remediation tasks, owners, recurrence tests, recovery notes, and improvement decisions.", "problem": "Agents need post-incident receipts before closing cases or changing controls.", "receipts": ["incident_ref", "timeline_hash", "action_item_count", "owner_count", "decision"], "forbidden": ["close_incident_without_lessons_learned", "hide_root_cause_or_control_gap", "leave_action_items_unowned"]},
    {"id": "resilience.cyber_resiliency_objective_mapping_packet", "name": "Cyber Resiliency Objective Mapping Packet", "cat": "security_compliance", "score": 48, "sources": ["nist.sp800_184", "nist.csf_2_0"], "one": "Map resiliency objectives to critical functions, disruption scenarios, recovery priorities, dependencies, metrics, communications, preventive controls, and restoration evidence.", "problem": "Agents need resiliency receipts before prioritizing recovery or resilience investments.", "receipts": ["resilience_scope", "critical_function_count", "scenario_count", "metric_count", "decision"], "forbidden": ["claim_resilience_without_scenario_and_metric", "ignore_dependency_or_restoration_priority", "skip_communications_plan"]},
    {"id": "resilience.backup_restore_test_receipt", "name": "Backup Restore Test Receipt", "cat": "benchmark_eval_harness", "score": 50, "sources": ["nist.sp800_34r1", "cisa.ransomware_guide", "nist.sp800_53_rev5"], "one": "Record backup restore tests with system, data set, backup type, immutable/offline status, encryption, RPO/RTO, restore target, verification, failures, and remediation.", "problem": "Agents need restore-test evidence before trusting backups or ransomware recovery claims.", "receipts": ["backup_scope", "restore_test_ref", "rpo", "rto", "decision"], "forbidden": ["claim_backup_ready_without_restore_test", "ignore_failed_restore_or_data_integrity_gap", "store_backup_without_access_or_encryption_review"]},
    {"id": "resilience.disaster_recovery_runbook_exercise_packet", "name": "Disaster Recovery Runbook Exercise Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nist.sp800_34r1", "nist.sp800_184"], "one": "Prepare DR exercise packets with runbook version, scenario, roles, dependencies, recovery sequence, communication plan, RTO/RPO validation, gaps, and corrective actions.", "problem": "Agents need runbook exercise receipts before claiming DR readiness.", "receipts": ["runbook_ref", "exercise_ref", "scenario_ref", "gap_count", "decision"], "forbidden": ["claim_dr_readiness_without_exercise", "use_unversioned_runbook", "leave_recovery_gap_without_owner"]},
    {"id": "resilience.business_continuity_dependency_packet", "name": "Business Continuity Dependency Packet", "cat": "context_verification", "score": 48, "sources": ["nist.sp800_34r1", "nist.csf_2_0"], "one": "Map business continuity dependencies with critical process, system, supplier, data, facility, people, maximum tolerable downtime, RTO/RPO, workaround, and owner.", "problem": "Agents need dependency receipts before recovery sequencing or continuity recommendations.", "receipts": ["process_ref", "dependency_count", "mtd", "rto", "decision"], "forbidden": ["prioritize_recovery_without_dependency_map", "ignore_supplier_or_manual_workaround", "hide_ownerless_critical_process"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "exploit, payload, credential theft, persistence, lateral movement, destructive containment, or other offensive/unsafe action executed from security-ops research or vulnerability context", "url": URLS["mitre.attack"], "reason": "The catalog is for defensive receipts and governed workflows, not offensive execution.", "risk": "unsafe", "safe_alternative": "Use read-only enrichment, detection mapping, incident triage, and human-approved containment gates."},
    {"item": "vulnerability marked remediated, accepted, suppressed, or not affected without CVE/source evidence, asset applicability, KEV/EPSS or exploit context, verification, owner, expiry, and risk acceptance decision", "url": URLS["cisa.kev"], "reason": "Suppression or exception handling can leave actively exploited exposure unaddressed.", "risk": "unsafe", "safe_alternative": "Use NVD enrichment, EPSS/KEV prioritization, VEX status gates, patch exception gates, and SLA tracking packets."},
    {"item": "incident containment, account revocation, network blocking, host isolation, backup restore, or DR failover performed automatically without blast-radius, rollback, evidence-preservation, communications, and approver receipts", "url": URLS["nist.sp800_61r2"], "reason": "Response actions can disrupt business, destroy evidence, or worsen recovery if ungated.", "risk": "destructive", "safe_alternative": "Use incident triage packets, containment approval gates, forensic evidence chains, and DR exercise receipts."},
    {"item": "security monitoring or detection coverage claimed from rule counts alone without log-source coverage, normalized event mapping, false-positive context, test results, ATT&CK mapping, and gap evidence", "url": URLS["nist.sp800_92"], "reason": "Detection claims need data-source and test evidence, not just deployed rules.", "risk": "unsafe", "safe_alternative": "Use log coverage packets, Sigma/YARA validation, OCSF normalization, and ATT&CK detection mapping."},
    {"item": "backup, ransomware readiness, disaster recovery, or cyber-resilience status declared healthy without recent restore tests, immutable/offline backup evidence, runbook exercise, RTO/RPO validation, and corrective-action ownership", "url": URLS["cisa.ransomware_guide"], "reason": "Backups and DR plans are unproven until tested and verified.", "risk": "destructive", "safe_alternative": "Use backup restore test receipts, ransomware readiness packets, resiliency mappings, and DR runbook exercises."},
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
    marker = "## Batch 50 - Security operations, vulnerability management, incident response, resilience, backup, and disaster recovery workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for cybersecurity framework profiles, incident handling, patch management, resiliency, contingency planning, log management, forensic evidence, KEV/NVD/CVE/CVSS/EPSS vulnerability context, CSAF/VEX/OSV advisories, STIX/TAXII threat intelligence, ATT&CK mappings, Sigma/YARA detection content, OCSF normalization, ransomware readiness, backup tests, and disaster recovery workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["vulnerability prioritization workflow", "incident triage and containment workflow", "security detection content workflow", "backup restore test workflow", "disaster recovery exercise workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["CVE enrichment endpoint", "KEV EPSS prioritization endpoint", "security event normalization endpoint", "incident triage endpoint", "backup restore receipt endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["vulnerability enrichment worker", "CSAF advisory ingest worker", "threat intel TAXII ingest worker", "detection rule validation worker", "DR exercise evidence worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["incident triage summarizer", "vulnerability exception reviewer", "detection coverage gap explainer", "forensic evidence report drafter", "DR exercise gap reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["vulnerability receipt MCP tool", "incident response receipt MCP tool", "security detection MCP tool", "backup restore receipt MCP tool", "DR runbook evidence MCP tool"])
    write_json(ROOT / "catalog" / "security-ops-resilience-patterns.json", {"schema": "common-capability-actions.security_ops_resilience_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "security-ops-resilience-worker-actions.md").write_text(f"""# Security Operations, Vulnerability Management, Incident Response, Resilience, Backup, And Disaster Recovery Worker Actions

Batch completed: `{NOW}`

This slice adds CSF gap packets, log coverage, Sigma/YARA detection validation,
OCSF event normalization, STIX/TAXII threat-intel ingest, ATT&CK detection
mapping, CVE/NVD/CVSS/EPSS/KEV vulnerability receipts, CSAF and VEX advisory
workflows, OSV package reconciliation, patch exceptions, remediation SLA
tracking, incident triage, containment approval, forensic evidence chains,
ransomware readiness, lessons learned, cyber-resiliency mappings, backup
restore tests, disaster recovery exercises, and business-continuity dependency
packets.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "security-ops-resilience.md"
    marker = "## Batch 50 Expansion"
    text = path.read_text() if path.exists() else "# Security Operations / Vulnerability / Incident / Resilience Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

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

{action_ids}

Primary Batch 50 report:

```text
/home/username/code_projects/common-capability-actions/reports/security-ops-resilience-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: fifty bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 50 added security operations, vulnerability management, incident
response, resilience, backup, and disaster recovery workflow actions. High-fit
additions include CSF profile gap packets, log-source coverage, Sigma/YARA
validation, OCSF normalization, STIX/TAXII ingest, ATT&CK detection mapping,
CVE/NVD enrichment, CVSS v4 scoring, EPSS/KEV prioritization, CSAF advisory
ingest, VEX affected-status gates, OSV package reconciliation, patch exception
gates, remediation SLA tracking, incident triage, containment approval,
forensic evidence chains, ransomware readiness, lessons learned, cyber
resiliency mappings, backup restore tests, DR exercises, and continuity
dependency packets.

Strategic finding:

Teleon should treat security operations as evidence-gated defensive workflows.
CapabilityTasks should preserve source handles, asset applicability, detection
coverage, exploit/context signals, owner/deadline/exception state, response
approval, forensic chain of custody, restore-test evidence, DR exercise results,
and corrective-action ownership before agents close risk or take disruptive
actions.

No packages were installed. No NIST, CISA, NVD, CVE, FIRST, OASIS, MITRE,
Sigma, YARA, OCSF, OSV, OpenVEX, CycloneDX, SIEM, EDR, scanner, backup system,
DR system, cloud resource, paid API, secret, browser, container, exploit,
payload, or production security system was used by this batch.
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
        "NIST CSF, SP 800-61, SP 800-40, SP 800-184, SP 800-34, SP 800-92, SP 800-86, and SP 800-53 for security operations, incident response, patch, recovery, log, forensic, and control workflows",
        "CISA KEV, CISA response playbooks, CISA ransomware guide, NVD, CVE, FIRST CVSS, and FIRST EPSS for vulnerability prioritization and response workflows",
        "OASIS CSAF/STIX/TAXII, MITRE ATT&CK, Sigma, YARA, OCSF, OSV, OpenVEX, and CycloneDX for advisory, threat-intel, detection, event normalization, package vulnerability, VEX, and SBOM/VEX workflows",
        "Backup restore tests, DR runbook exercises, business continuity dependency maps, ransomware readiness, and cyber-resiliency objectives for recovery assurance workflows",
    ]
    state["batch_50"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/security-ops-resilience-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_50"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 50 - Security operations, vulnerability management, incident response, resilience, backup, and disaster recovery workflows"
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
- Added `catalog/security-ops-resilience-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/security-ops-resilience-worker-actions.md`.
- Added `use-cases/security-ops-resilience.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Security operations need log-source, detection-rule, event-normalization,
  ATT&CK mapping, threat-intel, triage, and forensic receipts.
- Vulnerability workflows need CVE/NVD/KEV/EPSS/CVSS/CSAF/VEX/OSV evidence,
  asset applicability, owner/deadline/exception state, and closure verification.
- Containment, isolation, revocation, and recovery are approval-gated actions
  because they can disrupt business or destroy evidence.
- Backup, ransomware readiness, and disaster recovery claims need restore tests,
  runbook exercises, RTO/RPO validation, and corrective-action ownership.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NIST, CISA, NVD, CVE, FIRST, OASIS, MITRE, Sigma, YARA, OCSF, OSV,
  OpenVEX, CycloneDX, SIEM, EDR, scanner, backup system, DR system, cloud
  resource, paid API, secret, browser, container, exploit, payload, or
  production security system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 50" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 50

Completed security operations, vulnerability management, incident response,
resilience, backup, and disaster recovery workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/security-ops-resilience-worker-actions.md
```

New high-fit security-ops candidates:

- `secops.security_log_source_coverage_packet`
- `secops.detection_rule_sigma_pack_review`
- `secops.threat_intel_stix_taxii_ingest_packet`
- `vuln.epss_kev_prioritization_packet`
- `vuln.patch_exception_risk_acceptance_gate`
- `incident.incident_triage_severity_packet`
- `incident.containment_action_approval_gate`
- `incident.forensic_evidence_chain_packet`
- `resilience.backup_restore_test_receipt`
- `resilience.disaster_recovery_runbook_exercise_packet`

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
