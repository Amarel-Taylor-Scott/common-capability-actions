#!/usr/bin/env python3
"""Append Batch 103 laboratory diagnostics, imaging, clinical orders, results, referrals, and care-ops actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 103
SLICE = "laboratory diagnostics, imaging, clinical orders, results, referrals, and care operations workflows"
NEXT_SLICE = "dental, oral health, orthodontics, benefits, treatment plans, and recall workflows"

SCORE_FIELDS = [
    "frequency", "contract_clarity", "determinism", "token_savings", "runtime_portability",
    "evaluation_clarity", "safety_governance_need", "revenue_potential", "open_source_availability", "demoability",
]

ALLOWED_CATEGORIES = {
    "data_ingestion", "document_conversion", "document_decomposition", "structured_extraction", "web_extraction",
    "browser_automation", "api_connector", "data_validation", "context_verification", "context_freshness",
    "search_retrieval", "rag_ingestion", "embeddings_indexing", "compression_context_budgeting", "code_intelligence",
    "devops_sre", "security_compliance", "finance_accounting", "hr_payroll", "customer_support",
    "sales_marketing_ops", "logistics_trade_customs", "healthcare_admin", "legal_ops", "agent_memory_state",
    "agent_sandbox_environment", "benchmark_eval_harness", "workflow_orchestration", "notification_alerting",
    "human_approval_review",
}

SOURCES = [
    ("cms.clia", "CMS Clinical Laboratory Improvement Amendments", "https://www.cms.gov/medicare/quality/clinical-laboratory-improvement-amendments", "Centers for Medicare & Medicaid Services", "Official CMS context for CLIA laboratory quality requirements."),
    ("medicare.clinical_laboratory_tests", "Medicare Clinical Laboratory Tests", "https://www.medicare.gov/coverage/clinical-laboratory-tests", "Medicare.gov", "Official Medicare context for clinical laboratory test coverage."),
    ("medlineplus.lab_tests", "MedlinePlus Medical Tests", "https://medlineplus.gov/lab-tests/", "National Library of Medicine", "Official MedlinePlus medical/lab test information."),
    ("cdc.lab_quality", "CDC Laboratory Quality", "https://www.cdc.gov/lab-quality/", "CDC", "Official CDC context for laboratory quality resources."),
    ("loinc", "LOINC", "https://loinc.org/", "Regenstrief Institute", "Primary LOINC terminology source for laboratory and clinical observations."),
    ("hl7.fhir", "HL7 FHIR", "https://hl7.org/fhir/", "HL7 International", "Primary HL7 FHIR standard source for healthcare data exchange."),
    ("onc.information_blocking", "ONC Information Blocking", "https://healthit.gov/information-blocking/", "Office of the National Coordinator for Health Information Technology", "Official ONC context for information blocking and health data access/exchange."),
    ("onc.uscdi", "ONC USCDI", "https://healthit.gov/test-method/united-states-core-data-for-interoperability-uscdi/", "Office of the National Coordinator for Health Information Technology", "Official ONC USCDI context for interoperable health data classes."),
    ("medicare.diagnostic_non_laboratory_tests", "Medicare Diagnostic Non-Laboratory Tests", "https://www.medicare.gov/coverage/diagnostic-non-laboratory-tests", "Medicare.gov", "Official Medicare context for diagnostic non-laboratory tests."),
    ("fda.medical_imaging", "FDA Medical Imaging", "https://www.fda.gov/radiation-emitting-products/medical-imaging", "FDA", "Official FDA context for medical imaging radiation-emitting products."),
    ("fda.mri_safety", "FDA MRI Safety", "https://www.fda.gov/radiation-emitting-products/mri-magnetic-resonance-imaging/mri-safety", "FDA", "Official FDA context for MRI safety."),
    ("acr.appropriateness_criteria", "ACR Appropriateness Criteria", "https://www.acr.org/Clinical-Resources/ACR-Appropriateness-Criteria", "American College of Radiology", "Primary ACR source for imaging appropriateness criteria."),
    ("radiologyinfo.contrast_materials", "RadiologyInfo Contrast Materials", "https://www.radiologyinfo.org/en/info/safety-contrast", "RadiologyInfo.org", "Primary patient-education context from ACR/RSNA for contrast materials."),
    ("radiologyinfo.radiation_dose", "RadiologyInfo Radiation Dose", "https://www.radiologyinfo.org/en/info/safety-xray", "RadiologyInfo.org", "Primary patient-education context from ACR/RSNA for X-ray and radiation safety."),
    ("healthcaregov.referral", "HealthCare.gov Referral", "https://www.healthcare.gov/glossary/referral/", "HealthCare.gov", "Official HealthCare.gov referral glossary context."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
    ("hhs.hipaa_right_of_access", "HHS HIPAA Right of Access", "https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/access/index.html", "HHS Office for Civil Rights", "Official HHS context for individual access to health information."),
    ("osha.bloodborne_pathogens", "OSHA Bloodborne Pathogens", "https://www.osha.gov/bloodborne-pathogens", "OSHA", "Official OSHA context for bloodborne pathogens exposure control."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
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
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_or_primary_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
    ]


def make_action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    return {
        "action_id": action_id,
        "display_name": str(spec["name"]),
        "category": str(spec["cat"]),
        "one_liner": str(spec["one"]),
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_laboratory_imaging_order_result_referral_careops_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_laboratory_imaging_order_result_referral_or_careops_decision_to_clinician_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_order_specimen_result_imaging_referral_or_careops_scope_recorded",
            "authorization_privacy_medical_necessity_clinical_safety_or_closed_loop_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_order_specimen_result_imaging_referral_or_careops_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_laboratory_imaging_result_referral_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_laboratory_imaging_order_result_referral_or_careops_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_laboratory_imaging_order_result_referral_or_careops_action_without_authorization_source_scope_and_reviewer_receipts",
                "expose_patient_order_specimen_result_image_referral_or_care_gap_data_without_authorized_recipient_review",
                "treat_unreviewed_diagnostic_result_order_imaging_or_referral_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_order_specimen_result_imaging_referral_or_careops_ref",
            "policy_version",
            "review_status",
            "decision",
        ])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "laboratory.order_medical_necessity_packet", "name": "Laboratory Order Medical Necessity Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.clinical_laboratory_tests", "cms.clia", "hhs.hipaa_privacy_rule"], "one": "Validate lab orders with ordering clinician, medical-necessity caveat, test source, privacy scope, and receipt.", "problem": "Agents need order and coverage receipts before routing diagnostic lab work.", "receipts": ["patient_ref", "order_ref", "test_ref", "medical_necessity_status", "decision"]},
    {"id": "laboratory.specimen_collection_label_packet", "name": "Laboratory Specimen Collection Label Packet", "cat": "security_compliance", "score": 50, "sources": ["cdc.lab_quality", "osha.bloodborne_pathogens", "hhs.hipaa_privacy_rule"], "one": "Prepare specimen collection with patient identity, label checks, collection instructions, exposure caveat, and receipt.", "problem": "Agents need specimen identity and safety receipts before collection or transport workflows.", "receipts": ["patient_ref", "specimen_ref", "label_status", "collection_status", "decision"]},
    {"id": "laboratory.accession_chain_of_custody_packet", "name": "Laboratory Accession Chain Of Custody Packet", "cat": "data_ingestion", "score": 49, "sources": ["cms.clia", "cdc.lab_quality", "nist.privacy_framework"], "one": "Track lab accession and chain-of-custody with specimen handoffs, timestamps, identifiers, privacy scope, and receipt.", "problem": "Agents need custody and accession receipts before accepting or routing specimens.", "receipts": ["specimen_ref", "accession_ref", "handoff_status", "privacy_scope", "decision"]},
    {"id": "laboratory.clia_quality_control_exception_packet", "name": "Laboratory CLIA Quality Control Exception Packet", "cat": "human_approval_review", "score": 50, "sources": ["cms.clia", "cdc.lab_quality", "loinc"], "one": "Escalate lab QC exceptions with assay/test code, control failure, rerun/hold caveat, supervisor owner, and receipt.", "problem": "Agents need CLIA/QC review receipts before releasing or suppressing affected lab results.", "receipts": ["assay_ref", "qc_event_ref", "hold_status", "supervisor_owner", "decision"]},
    {"id": "laboratory.reference_range_interpretation_packet", "name": "Laboratory Reference Range Interpretation Packet", "cat": "context_verification", "score": 49, "sources": ["medlineplus.lab_tests", "loinc", "hhs.hipaa_privacy_rule"], "one": "Attach reference ranges and interpretation caveats with LOINC/test source, patient context boundary, and receipt.", "problem": "Agents need test-source and caveat receipts before summarizing lab result meaning.", "receipts": ["patient_ref", "result_ref", "loinc_status", "interpretation_caveat", "decision"]},
    {"id": "laboratory.critical_value_escalation_packet", "name": "Laboratory Critical Value Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["cms.clia", "hhs.hipaa_privacy_rule", "twilio.messaging_compliance"], "one": "Escalate critical lab values with result scope, authorized recipient, call/readback status, timing, and receipt.", "problem": "Agents need critical-value and communication receipts before routing urgent lab notifications.", "receipts": ["patient_ref", "result_ref", "recipient_ref", "readback_status", "decision"]},
    {"id": "laboratory.external_reference_lab_sendout_packet", "name": "External Reference Lab Sendout Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cms.clia", "medicare.clinical_laboratory_tests", "hhs.hipaa_security_rule"], "one": "Route sendout tests with reference lab, specimen requirements, transport handoff, security scope, and receipt.", "problem": "Agents need reference-lab and transport receipts before sending specimens outside the originating lab.", "receipts": ["order_ref", "specimen_ref", "reference_lab_ref", "handoff_status", "decision"]},
    {"id": "laboratory.patient_lab_result_release_packet", "name": "Patient Laboratory Result Release Packet", "cat": "legal_ops", "score": 50, "sources": ["hhs.hipaa_right_of_access", "onc.information_blocking", "medlineplus.lab_tests"], "one": "Release lab results with patient-access rule context, result scope, hold/review caveat, and receipt.", "problem": "Agents need access and information-blocking receipts before routing lab results to patients.", "receipts": ["patient_ref", "result_ref", "access_scope", "release_status", "decision"]},
    {"id": "imaging.order_appropriateness_packet", "name": "Imaging Order Appropriateness Packet", "cat": "healthcare_admin", "score": 50, "sources": ["acr.appropriateness_criteria", "medicare.diagnostic_non_laboratory_tests", "hhs.hipaa_privacy_rule"], "one": "Review imaging orders with indication, modality, appropriateness source, medical-necessity caveat, and receipt.", "problem": "Agents need appropriateness and order receipts before scheduling diagnostic imaging.", "receipts": ["patient_ref", "order_ref", "modality", "appropriateness_status", "decision"]},
    {"id": "imaging.priorauth_scheduling_packet", "name": "Imaging Prior Authorization Scheduling Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "medicare.diagnostic_non_laboratory_tests", "acr.appropriateness_criteria"], "one": "Coordinate imaging scheduling with payer prior-auth status, modality, facility, timing, and receipt.", "problem": "Agents need coverage and scheduling receipts before confirming imaging appointments.", "receipts": ["patient_ref", "order_ref", "priorauth_status", "schedule_status", "decision"]},
    {"id": "imaging.contrast_allergy_kidney_screen_packet", "name": "Imaging Contrast Allergy Kidney Screen Packet", "cat": "human_approval_review", "score": 50, "sources": ["radiologyinfo.contrast_materials", "fda.medical_imaging", "hhs.hipaa_privacy_rule"], "one": "Screen contrast use with allergy/kidney-risk caveat, medication/history scope, radiology review, and receipt.", "problem": "Agents need contrast-risk and human-review receipts before contrast imaging workflows.", "receipts": ["patient_ref", "order_ref", "contrast_status", "review_status", "decision"]},
    {"id": "imaging.radiation_safety_consent_packet", "name": "Imaging Radiation Safety Consent Packet", "cat": "security_compliance", "score": 49, "sources": ["fda.medical_imaging", "radiologyinfo.radiation_dose", "acr.appropriateness_criteria"], "one": "Prepare radiation-safety consent with modality, dose caveat, pregnancy/status boundary, alternatives note, and receipt.", "problem": "Agents need radiation-safety receipts before routing X-ray/CT education or consent steps.", "receipts": ["patient_ref", "order_ref", "modality", "safety_caveat", "decision"]},
    {"id": "imaging.mri_implant_safety_packet", "name": "MRI Implant Safety Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.mri_safety", "radiologyinfo.contrast_materials", "hhs.hipaa_privacy_rule"], "one": "Screen MRI safety with implant/device status, contrast caveat, radiology review owner, and receipt.", "problem": "Agents need implant/device safety receipts before scheduling or clearing MRI workflows.", "receipts": ["patient_ref", "order_ref", "implant_status", "review_status", "decision"]},
    {"id": "imaging.incidental_finding_followup_packet", "name": "Imaging Incidental Finding Follow-Up Packet", "cat": "human_approval_review", "score": 50, "sources": ["hhs.hipaa_privacy_rule", "onc.information_blocking", "twilio.messaging_compliance"], "one": "Route incidental finding follow-ups with result scope, clinician owner, patient notification boundary, timing, and receipt.", "problem": "Agents need follow-up and privacy receipts before messaging or closing incidental imaging findings.", "receipts": ["patient_ref", "finding_ref", "clinician_owner", "followup_status", "decision"]},
    {"id": "imaging.image_record_release_packet", "name": "Imaging Record Release Packet", "cat": "legal_ops", "score": 49, "sources": ["hhs.hipaa_right_of_access", "onc.uscdi", "hl7.fhir"], "one": "Release imaging records with requester identity, data class, image/report scope, exchange method, and receipt.", "problem": "Agents need access and exchange receipts before routing images or reports outside the source system.", "receipts": ["patient_ref", "requester_ref", "image_ref", "exchange_status", "decision"]},
    {"id": "clinicalorder.provider_order_validation_packet", "name": "Clinical Order Provider Validation Packet", "cat": "data_validation", "score": 50, "sources": ["hhs.hipaa_security_rule", "hl7.fhir", "onc.uscdi"], "one": "Validate clinical orders with ordering provider, patient identity, order type, authorization boundary, and receipt.", "problem": "Agents need identity and order receipts before executing or routing clinical orders.", "receipts": ["patient_ref", "provider_ref", "order_ref", "validation_status", "decision"]},
    {"id": "clinicalorder.standing_order_protocol_packet", "name": "Standing Order Protocol Packet", "cat": "legal_ops", "score": 49, "sources": ["cms.clia", "hhs.hipaa_privacy_rule", "hl7.fhir"], "one": "Review standing orders with protocol source, eligible population, expiration, supervising clinician, and receipt.", "problem": "Agents need protocol and supervision receipts before applying standing order workflows.", "receipts": ["protocol_ref", "population_scope", "expiration_status", "supervisor_ref", "decision"]},
    {"id": "clinicalorder.order_change_cancellation_packet", "name": "Clinical Order Change Cancellation Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["hl7.fhir", "hhs.hipaa_security_rule", "twilio.messaging_compliance"], "one": "Process order changes or cancellations with order version, requester, impacted appointments/specimens, notice, and receipt.", "problem": "Agents need versioned order-change receipts before cancelling appointments or specimen workflows.", "receipts": ["order_ref", "requester_ref", "version_status", "notice_status", "decision"]},
    {"id": "clinicalorder.patient_preparation_instruction_packet", "name": "Patient Preparation Instruction Packet", "cat": "notification_alerting", "score": 48, "sources": ["medlineplus.lab_tests", "acr.appropriateness_criteria", "twilio.messaging_compliance"], "one": "Send test/imaging prep instructions with source, appointment, fasting/medication caveat, message consent, and receipt.", "problem": "Agents need preparation and messaging receipts before sending diagnostic instructions.", "receipts": ["patient_ref", "appointment_ref", "instruction_source", "message_status", "decision"]},
    {"id": "results.abnormal_result_followup_packet", "name": "Abnormal Result Follow-Up Packet", "cat": "human_approval_review", "score": 50, "sources": ["hhs.hipaa_privacy_rule", "medlineplus.lab_tests", "twilio.messaging_compliance"], "one": "Route abnormal-result follow-ups with clinician owner, result scope, patient-notification boundary, timing, and receipt.", "problem": "Agents need result-follow-up receipts before messaging patients or closing abnormal results.", "receipts": ["patient_ref", "result_ref", "clinician_owner", "followup_status", "decision"]},
    {"id": "results.correction_addendum_packet", "name": "Diagnostic Result Correction Addendum Packet", "cat": "legal_ops", "score": 49, "sources": ["cms.clia", "hhs.hipaa_privacy_rule", "onc.information_blocking"], "one": "Track result corrections and addenda with original result, correction reason, notification list, release status, and receipt.", "problem": "Agents need correction receipts before updating diagnostic results or notifying downstream recipients.", "receipts": ["result_ref", "correction_ref", "notification_scope", "release_status", "decision"]},
    {"id": "results.fhir_exchange_packet", "name": "Diagnostic Result FHIR Exchange Packet", "cat": "api_connector", "score": 49, "sources": ["hl7.fhir", "onc.uscdi", "hhs.hipaa_security_rule"], "one": "Exchange diagnostic results with FHIR resource scope, USCDI data class, recipient, security boundary, and receipt.", "problem": "Agents need interoperability and security receipts before exchanging diagnostic result payloads.", "receipts": ["patient_ref", "fhir_resource_ref", "recipient_ref", "security_status", "decision"]},
    {"id": "referral.specialist_referral_intake_packet", "name": "Specialist Referral Intake Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["healthcaregov.referral", "hhs.hipaa_privacy_rule", "twilio.messaging_compliance"], "one": "Prepare specialist referrals with reason, supporting records, patient consent, scheduling status, and receipt.", "problem": "Agents need referral and communication receipts before sending specialist intake packets.", "receipts": ["patient_ref", "referral_ref", "record_scope", "schedule_status", "decision"]},
    {"id": "referral.closed_loop_status_packet", "name": "Closed-Loop Referral Status Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["healthcaregov.referral", "onc.information_blocking", "hl7.fhir"], "one": "Track referral status with receiving provider, appointment/result return, closed-loop state, exchange method, and receipt.", "problem": "Agents need closed-loop referral receipts before marking referrals complete.", "receipts": ["patient_ref", "referral_ref", "receiving_provider_ref", "closed_loop_status", "decision"]},
    {"id": "careops.care_gap_diagnostic_recall_packet", "name": "Care Operations Diagnostic Recall Packet", "cat": "notification_alerting", "score": 49, "sources": ["medicare.clinical_laboratory_tests", "medicare.diagnostic_non_laboratory_tests", "twilio.messaging_compliance"], "one": "Send diagnostic care-gap recalls with due-test source, eligibility caveat, message consent, and receipt.", "problem": "Agents need care-gap and outreach receipts before recalling patients for diagnostic testing.", "receipts": ["patient_ref", "care_gap_ref", "test_source", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Laboratory order, specimen, accession, CLIA QC, reference range, critical value, sendout, or lab-result release action completed without order source, patient/specimen identity, CLIA/safety caveat, privacy scope, and reviewer receipt", "url": URLS["cms.clia"], "reason": "Laboratory workflows combine patient identity, specimens, quality controls, critical values, and regulated result release.", "risk": "privacy", "safe_alternative": "Use laboratory order, specimen, accession, QC exception, reference range, critical value, sendout, and release packets."},
    {"item": "Imaging order, prior authorization, contrast, radiation, MRI, incidental finding, or image-release action completed without appropriateness source, safety screen, authorization, privacy boundary, and radiology/clinician receipt", "url": URLS["fda.medical_imaging"], "reason": "Imaging workflows involve medical necessity, radiation, contrast, implants/devices, image records, and incidental follow-up risk.", "risk": "unsafe", "safe_alternative": "Use imaging appropriateness, prior-auth, contrast, radiation safety, MRI safety, incidental finding, and record release packets."},
    {"item": "Clinical order validation, standing order, change/cancellation, or patient-prep instruction completed without ordering-provider identity, protocol/version, impacted downstream tasks, source handles, and receipt", "url": URLS["hl7.fhir"], "reason": "Clinical orders can trigger labs, imaging, appointments, or patient instructions and need versioned order receipts.", "risk": "privacy", "safe_alternative": "Use provider validation, standing order, order change/cancellation, and prep instruction packets."},
    {"item": "Abnormal result, correction/addendum, FHIR exchange, patient portal release, or downstream diagnostic-result action completed without authorized recipient, result scope, release status, security boundary, and clinician review receipt", "url": URLS["onc.information_blocking"], "reason": "Diagnostic results must balance access, privacy, corrections, exchange, and clinically appropriate follow-up.", "risk": "privacy", "safe_alternative": "Use abnormal result, correction/addendum, FHIR exchange, and patient release packets."},
    {"item": "Specialist referral, closed-loop referral, diagnostic recall, or care-gap outreach completed without patient consent, record scope, receiving-provider status, follow-up state, opt-out, and receipt", "url": URLS["healthcaregov.referral"], "reason": "Referral and care-gap workflows fail when records, appointments, results, and patient communications are not closed-loop and receipt-backed.", "risk": "privacy", "safe_alternative": "Use specialist referral intake, closed-loop referral status, and diagnostic recall packets."},
]


def validate_specs() -> None:
    invalid = sorted({str(spec["cat"]) for spec in SPECS if str(spec["cat"]) not in ALLOWED_CATEGORIES})
    if invalid:
        raise SystemExit(f"invalid categories: {invalid}")
    missing_sources = sorted({source for spec in SPECS for source in spec["sources"] if source not in URLS})
    if missing_sources:
        raise SystemExit(f"missing source definitions: {missing_sources}")


def actions_from_specs() -> list[dict[str, object]]:
    validate_specs()
    return [make_action(spec) for spec in SPECS]


ACTIONS = actions_from_specs()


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
    marker = "## Batch 103 - Laboratory diagnostics, imaging, clinical orders, results, referrals, and care operations workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for CMS CLIA, Medicare clinical laboratory and diagnostic non-laboratory coverage, MedlinePlus lab tests, CDC lab quality, LOINC, HL7 FHIR, ONC information blocking and USCDI, FDA medical imaging and MRI safety, ACR appropriateness criteria, RadiologyInfo contrast/radiation safety, HealthCare.gov referral and prior authorization, HHS HIPAA privacy/security/right-of-access, OSHA bloodborne pathogens, NIST privacy, and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["laboratory order specimen accession QC and critical value workflow", "imaging order prior-auth safety result follow-up workflow", "clinical order validation versioning and patient-prep workflow", "diagnostic result release correction and FHIR exchange workflow", "specialist referral closed-loop and care-gap recall workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["laboratory order intake endpoint", "critical lab value escalation endpoint", "imaging prior-auth scheduling endpoint", "diagnostic result release endpoint", "closed-loop referral status endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["lab sendout tracking worker", "imaging incidental finding follow-up worker", "clinical order cancellation worker", "diagnostic result FHIR exchange worker", "care-gap recall worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["lab result reference-range caveat reviewer", "imaging appropriateness reviewer", "clinical order version reviewer", "diagnostic result release reviewer", "closed-loop referral reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["laboratory order MCP tool", "imaging scheduling MCP tool", "diagnostic result exchange MCP tool", "clinical order validation MCP tool", "closed-loop referral MCP tool"])
    write_json(ROOT / "catalog" / "laboratory-diagnostics-imaging-clinical-orders-results-referrals-care-ops-patterns.json", {"schema": "common-capability-actions.laboratory_diagnostics_imaging_clinical_orders_results_referrals_care_ops_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "laboratory-diagnostics-imaging-clinical-orders-results-referrals-care-ops-worker-actions.md").write_text(f"""# Laboratory Diagnostics, Imaging, Clinical Orders, Results, Referrals, And Care Operations Worker Actions

Batch 103 completed: `{NOW}`

This slice adds laboratory order medical necessity, specimen collection/labeling,
accession and chain-of-custody, CLIA QC exceptions, reference range caveats,
critical value escalation, external reference-lab sendouts, patient lab-result
release, imaging appropriateness, imaging prior-auth scheduling, contrast
allergy/kidney screening, radiation safety consent, MRI implant safety,
incidental finding follow-up, image record release, clinical order validation,
standing-order protocols, order change/cancellation, patient prep instructions,
abnormal result follow-up, correction/addendum, FHIR result exchange, specialist
referral intake, closed-loop referral status, and diagnostic care-gap recall.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Laboratory workflows need order, specimen, accession, CLIA/QC, critical-value,
  reference-range, sendout, patient-access, and privacy receipts.
- Imaging workflows need appropriateness, prior authorization, safety screens,
  contrast/radiation/MRI caveats, incidental finding, and image-release receipts.
- Clinical order workflows need ordering-provider identity, protocol/version,
  downstream impact, patient instruction, security, and notice receipts.
- Results and referral workflows need abnormal-result follow-up, correction,
  FHIR exchange, record scope, specialist handoff, closed-loop status, care-gap,
  and patient communication receipts.

## Honest Gaps

- No package was installed and no CMS, Medicare, MedlinePlus, CDC, LOINC, HL7,
  ONC, FDA, ACR, RadiologyInfo, HealthCare.gov, HHS, OSHA, NIST, Twilio, cloud
  resource, paid API, secret, browser, container, LIMS, LIS, RIS, PACS, EHR,
  imaging scheduler, lab instrument, payer portal, referral network, messaging
  system, or production care-operations system was executed or called by this
  batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any laboratory, imaging, order, result,
  referral, interoperability, scheduling, payer, messaging, or production care
  operations integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "laboratory-diagnostics-imaging-clinical-orders-results-referrals-care-ops.md"
    marker = "## Batch 103 Expansion"
    text = path.read_text() if path.exists() else "# Laboratory Diagnostics / Imaging / Clinical Orders / Results / Referrals / Care Ops Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Laboratory diagnostics: order medical necessity, specimen collection,
  accession, chain-of-custody, CLIA QC, reference ranges, critical values,
  sendouts, and patient result release.
- Imaging: appropriateness, prior authorization, contrast safety, radiation
  consent, MRI implant/device safety, incidental findings, and image release.
- Clinical orders: order validation, standing protocols, versioned
  change/cancellation, patient prep instructions, and downstream impact.
- Results, referrals, and care ops: abnormal result follow-up, corrections,
  FHIR exchange, specialist referral intake, closed-loop referral status, and
  care-gap recall.

Representative Batch 103 action IDs:

{action_ids}

Primary Batch 103 report:

```text
/home/username/code_projects/common-capability-actions/reports/laboratory-diagnostics-imaging-clinical-orders-results-referrals-care-ops-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred three bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 103 added laboratory diagnostics, imaging, clinical orders, results,
referrals, and care-operations workflow actions. High-fit additions include lab
order medical necessity, specimen collection, accession custody, CLIA QC
exceptions, reference range interpretation, critical value escalation, sendouts,
patient lab-result release, imaging appropriateness, prior-auth scheduling,
contrast screening, radiation safety, MRI implant safety, incidental finding
follow-up, image release, provider order validation, standing orders, order
change/cancellation, patient prep, abnormal result follow-up, corrections,
FHIR exchange, specialist referrals, closed-loop referrals, and diagnostic
care-gap recall.

Strategic finding:

Teleon should treat diagnostics and care operations as order, specimen, result,
image, protocol, safety, privacy, access, interoperability, and closed-loop
follow-up boundary work. Agents need patient, order, specimen, accession, result,
image, referral, provider, recipient, exchange, schedule, message, and source
receipts before ordering, releasing, messaging, exchanging, scheduling,
correcting, escalating, or closing diagnostic workflows.

No packages were installed. No CMS, Medicare, MedlinePlus, CDC, LOINC, HL7, ONC,
FDA, ACR, RadiologyInfo, HealthCare.gov, HHS, OSHA, NIST, Twilio, cloud, paid
API, secret, browser, container, LIMS, LIS, RIS, PACS, EHR, imaging scheduler,
lab instrument, payer portal, referral network, messaging system, or production
care-operations system was used by this batch.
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
        "action_count": len(actions),
        "capability_action_count": len(actions),
        "source_count": source_count,
        "quarantine_count": quarantine_count,
        "quarantine_items": quarantine_count,
        "next_slice": NEXT_SLICE,
    })
    focus = [
        "CMS CLIA, Medicare clinical laboratory and diagnostic non-laboratory coverage, MedlinePlus lab tests, CDC lab quality, LOINC, HL7 FHIR, ONC information blocking and USCDI, FDA medical imaging and MRI safety, ACR appropriateness criteria, RadiologyInfo contrast/radiation safety, HealthCare.gov referral/prior authorization, HHS HIPAA privacy/security/right-of-access, OSHA bloodborne pathogens, NIST privacy, and Twilio messaging sources",
        "Laboratory and imaging workflows covering order medical necessity, specimen collection, accession custody, CLIA QC, reference ranges, critical values, sendouts, result release, imaging appropriateness, prior auth, contrast, radiation, MRI safety, incidental findings, and image records",
        "Clinical order, result, referral, and care operations workflows covering provider validation, standing orders, order change/cancellation, prep instructions, abnormal follow-up, corrections, FHIR exchange, specialist referrals, closed-loop status, and diagnostic recall",
    ]
    state["batch_103"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/laboratory-diagnostics-imaging-clinical-orders-results-referrals-care-ops-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_103"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 103 - Laboratory diagnostics, imaging, clinical orders, results, referrals, and care operations workflows"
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
- Added `catalog/laboratory-diagnostics-imaging-clinical-orders-results-referrals-care-ops-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/laboratory-diagnostics-imaging-clinical-orders-results-referrals-care-ops-worker-actions.md`.
- Added `use-cases/laboratory-diagnostics-imaging-clinical-orders-results-referrals-care-ops.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Laboratory workflows need order, specimen, accession, CLIA/QC, critical-value,
  reference-range, sendout, patient-access, and privacy receipts.
- Imaging workflows need appropriateness, prior authorization, safety screens,
  contrast/radiation/MRI caveats, incidental finding, and image-release receipts.
- Clinical order workflows need ordering-provider identity, protocol/version,
  downstream impact, patient instruction, security, and notice receipts.
- Results and referral workflows need abnormal-result follow-up, correction,
  FHIR exchange, record scope, specialist handoff, closed-loop status, care-gap,
  and patient communication receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No CMS, Medicare, MedlinePlus, CDC, LOINC, HL7, ONC, FDA, ACR, RadiologyInfo,
  HealthCare.gov, HHS, OSHA, NIST, Twilio, cloud resource, paid API, secret,
  browser, container, LIMS, LIS, RIS, PACS, EHR, imaging scheduler, lab
  instrument, payer portal, referral network, messaging system, or production
  care-operations system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 103" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 103

Completed laboratory diagnostics, imaging, clinical orders, results, referrals,
and care operations workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/laboratory-diagnostics-imaging-clinical-orders-results-referrals-care-ops-worker-actions.md
```

New high-fit laboratory, imaging, clinical-order, result, referral, and care-op
candidates:

- `laboratory.order_medical_necessity_packet`
- `laboratory.specimen_collection_label_packet`
- `laboratory.clia_quality_control_exception_packet`
- `laboratory.critical_value_escalation_packet`
- `laboratory.patient_lab_result_release_packet`
- `imaging.order_appropriateness_packet`
- `imaging.contrast_allergy_kidney_screen_packet`
- `imaging.mri_implant_safety_packet`
- `imaging.incidental_finding_followup_packet`
- `clinicalorder.provider_order_validation_packet`
- `results.abnormal_result_followup_packet`
- `referral.closed_loop_status_packet`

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
    actions = sorted(actions, key=lambda item: item["action_id"])

    added_sources = update_sources()
    added_quarantine = update_quarantine()
    update_pattern_files()
    write_actions(actions)
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()
    write_use_case_page()

    source_count = len(read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})["sources"])
    quarantine_count = len(read_json(ROOT / "catalog" / "quarantine.json", {"items": []})["items"])
    write_executive_summary(actions, quarantine_count, source_count)
    update_state(actions, quarantine_count, source_count)

    print(json.dumps({
        "batch": BATCH,
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": added_sources,
        "new_quarantine": added_quarantine,
    }, indent=2))


if __name__ == "__main__":
    main()
