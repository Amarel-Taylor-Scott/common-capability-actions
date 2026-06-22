#!/usr/bin/env python3
"""Append Batch 118 dental pharmacy, oral surgery, orthodontic medication, benefits, authorization, dispensing, adverse-event, and recall actions."""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from batch112_pharmacy_clinical_services_update import (
    ALLOWED_CATEGORIES,
    ROOT,
    WORKSPACE,
    append_patterns,
    contract,
    load_actions,
    read_json,
    score,
    top_actions,
    write_actions,
    write_json,
    write_quarantine_report,
    write_top_reports,
)

NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 118
SLICE = "dental pharmacy, oral surgery medications, orthodontic medication support, benefits, authorization, dispensing, adverse-event, and recall workflows"
NEXT_SLICE = "vision pharmacy, ophthalmic medications, optometry medication support, optical benefits, authorization, dispensing, adverse-event, and recall workflows"

SOURCES = [
    ("cdc.oral_health", "CDC Oral Health", "https://www.cdc.gov/oral-health/", "CDC", "Official CDC context for oral health prevention and public-health guidance."),
    ("cdc.dental_infection_control", "CDC Dental Infection Prevention and Control", "https://www.cdc.gov/dental-infection-control/hcp/index.html", "CDC", "Official CDC context for dental infection prevention and control."),
    ("cdc.outpatient_antibiotic_stewardship", "CDC Core Elements Of Outpatient Antibiotic Stewardship", "https://www.cdc.gov/antibiotic-use/hcp/core-elements/outpatient-antibiotic-stewardship.html", "CDC", "Official CDC context for outpatient antibiotic stewardship."),
    ("fda.dental_devices", "FDA Dental Devices", "https://www.fda.gov/medical-devices/products-and-medical-procedures/dental-devices", "FDA", "Official FDA context for dental devices."),
    ("fda.dental_amalgam", "FDA Dental Amalgam Fillings", "https://www.fda.gov/medical-devices/dental-devices/dental-amalgam-fillings", "FDA", "Official FDA context for dental amalgam filling benefits, risks, and recommendations."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("medlineplus.dental_health", "MedlinePlus Dental Health", "https://medlineplus.gov/dentalhealth.html", "National Library of Medicine", "Official MedlinePlus context for dental health."),
    ("medlineplus.orthodontia", "MedlinePlus Orthodontia", "https://medlineplus.gov/orthodontia.html", "National Library of Medicine", "Official MedlinePlus context for orthodontia."),
    ("dea.controlled_substances", "DEA Controlled Substances Act", "https://www.dea.gov/drug-information/csa", "DEA", "Official DEA context for controlled-substance scheduling and boundary context."),
    ("medicaid.dental_care", "Medicaid Dental Care", "https://www.medicaid.gov/medicaid/benefits/dental-care", "Centers for Medicare & Medicaid Services", "Official Medicaid context for dental-care benefits."),
    ("medicare.dental_services", "Medicare Dental Services", "https://www.medicare.gov/coverage/dental-services", "Medicare.gov", "Official Medicare context for dental services coverage."),
    ("healthcaregov.dental_coverage", "HealthCare.gov Dental Coverage", "https://www.healthcare.gov/coverage/dental-coverage/", "HealthCare.gov", "Official HealthCare.gov context for dental coverage."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
]

URLS = {source_id: url for source_id, _, url, _, _ in SOURCES}


def src(*source_ids: str) -> list[str]:
    return [URLS[source_id] for source_id in source_ids]


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": source_id, "title": title, "url": url, "publisher": publisher, "source_type": "official_or_primary_docs", "notes": notes}
        for source_id, title, url, publisher, notes in SOURCES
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
        "deterministic_first_path": str(spec.get("det", "collect_dental_pharmacy_oral_surgery_orthodontic_benefit_authorization_dispensing_adverse_event_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_dental_pharmacy_oral_surgery_orthodontic_benefit_authorization_dispensing_adverse_event_or_recall_decision_to_dentist_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_dental_medication_oral_surgery_orthodontic_benefit_authorization_dispensing_adverse_event_or_recall_scope_recorded",
            "clinical_privacy_controlled_substance_financial_device_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_dental_medication_oral_surgery_orthodontic_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_dental_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_dental_pharmacy_oral_surgery_orthodontic_benefit_authorization_dispensing_adverse_event_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_dental_pharmacy_oral_surgery_orthodontic_benefit_authorization_dispensing_adverse_event_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_dental_medication_oral_surgery_orthodontic_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_dental_pharmacy_oral_surgery_orthodontic_benefit_authorization_dispensing_adverse_event_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_dental_medication_oral_surgery_orthodontic_benefit_authorization_recall_ref",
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
    {"id": "dentalpharmacy.medical_history_medication_review_packet", "name": "Dental Medical History Medication Review Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medlineplus.dental_health", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare dental medical-history medication reviews with medication/source scope, allergy caveat, dentist/pharmacist review, and receipt.", "problem": "Agents need medication-history receipts before routing dental procedure or prescribing support.", "receipts": ["patient_ref", "dental_encounter_ref", "medication_scope", "review_status", "decision"]},
    {"id": "dentalpharmacy.local_anesthetic_screening_packet", "name": "Local Anesthetic Screening Packet", "cat": "human_approval_review", "score": 49, "sources": ["dailymed.labels", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Screen local-anesthetic use with medication/source scope, allergy/condition caveat, clinician review, and receipt.", "problem": "Agents need anesthetic and medical-condition receipts before routing dental treatment readiness.", "receipts": ["patient_ref", "anesthetic_ref", "screening_scope", "review_status", "decision"]},
    {"id": "dentalpharmacy.antibiotic_stewardship_packet", "name": "Dental Antibiotic Stewardship Packet", "cat": "human_approval_review", "score": 50, "sources": ["cdc.outpatient_antibiotic_stewardship", "dailymed.labels", "medlineplus.dental_health"], "one": "Route dental antibiotic decisions with indication/source scope, stewardship caveat, follow-up owner, and receipt.", "problem": "Agents need stewardship and indication receipts before routing dental antibiotic guidance.", "receipts": ["patient_ref", "antibiotic_ref", "indication_scope", "review_status", "decision"]},
    {"id": "dentalpharmacy.analgesic_counseling_packet", "name": "Dental Analgesic Counseling Packet", "cat": "healthcare_admin", "score": 49, "sources": ["dailymed.labels", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Prepare dental analgesic counseling with medication/source scope, dose caveat, contraindication review, and receipt.", "problem": "Agents need analgesic and contraindication receipts before patient-facing pain-medication counseling.", "receipts": ["patient_ref", "analgesic_ref", "counseling_scope", "review_status", "decision"]},
    {"id": "dentalpharmacy.fluoride_prescription_packet", "name": "Fluoride Prescription Packet", "cat": "healthcare_admin", "score": 48, "sources": ["cdc.oral_health", "dailymed.labels", "medlineplus.dental_health"], "one": "Prepare fluoride prescription packets with caries-risk/source scope, dosage caveat, guardian consent if needed, and receipt.", "problem": "Agents need prevention and medication receipts before routing fluoride prescription support.", "receipts": ["patient_ref", "fluoride_ref", "prevention_scope", "consent_status", "decision"]},
    {"id": "dentalpharmacy.sedation_medication_readiness_packet", "name": "Dental Sedation Medication Readiness Packet", "cat": "human_approval_review", "score": 50, "sources": ["dailymed.labels", "dea.controlled_substances", "hhs.hipaa_privacy_rule"], "one": "Route dental sedation readiness with medication/source scope, controlled-substance boundary, escort/consent status, and receipt.", "problem": "Agents need sedation, consent, and controlled-substance receipts before scheduling or routing sedated dental care.", "receipts": ["patient_ref", "sedation_ref", "readiness_scope", "consent_status", "decision"]},
    {"id": "oralsurgerypharmacy.extraction_pain_medication_packet", "name": "Extraction Pain Medication Packet", "cat": "human_approval_review", "score": 50, "sources": ["medlineplus.dental_health", "dailymed.labels", "dea.controlled_substances"], "one": "Prepare extraction pain-medication packets with procedure/source scope, opioid boundary if relevant, taper/follow-up caveat, and receipt.", "problem": "Agents need procedure, pain, and controlled-substance receipts before routing oral-surgery pain medication tasks.", "receipts": ["patient_ref", "procedure_ref", "pain_medication_scope", "review_status", "decision"]},
    {"id": "oralsurgerypharmacy.postop_antibiotic_review_packet", "name": "Postoperative Oral Surgery Antibiotic Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["cdc.outpatient_antibiotic_stewardship", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Review postoperative oral-surgery antibiotics with procedure/source scope, infection caveat, stewardship review, and receipt.", "problem": "Agents need procedure and stewardship receipts before routing postoperative antibiotic follow-up.", "receipts": ["patient_ref", "procedure_ref", "antibiotic_scope", "review_status", "decision"]},
    {"id": "oralsurgerypharmacy.controlled_substance_boundary_packet", "name": "Oral Surgery Controlled Substance Boundary Packet", "cat": "security_compliance", "score": 50, "sources": ["dea.controlled_substances", "dailymed.labels", "hhs.hipaa_security_rule"], "one": "Track oral-surgery controlled-substance boundaries with prescription/source scope, documentation status, and dentist/pharmacist receipt.", "problem": "Agents need controlled-substance and documentation receipts before routing opioid or sedative workflows.", "receipts": ["patient_ref", "prescription_ref", "controlled_substance_scope", "review_status", "decision"]},
    {"id": "oralsurgerypharmacy.dry_socket_followup_packet", "name": "Dry Socket Follow-Up Medication Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["medlineplus.dental_health", "dailymed.labels", "twilio.messaging_compliance"], "one": "Coordinate dry-socket follow-up with symptom/source scope, medication caveat, authorized message, and receipt.", "problem": "Agents need symptom, medication, and message receipts before contacting oral-surgery patients.", "receipts": ["patient_ref", "procedure_ref", "symptom_scope", "message_status", "decision"]},
    {"id": "oralsurgerypharmacy.implant_perioperative_medication_packet", "name": "Dental Implant Perioperative Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.dental_devices", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare implant perioperative medication packets with device/procedure source scope, antibiotic/analgesic caveat, and receipt.", "problem": "Agents need implant, device, and medication receipts before routing perioperative oral-surgery support.", "receipts": ["patient_ref", "implant_ref", "medication_scope", "review_status", "decision"]},
    {"id": "orthodonticpharmacy.appliance_pain_irritation_packet", "name": "Orthodontic Appliance Pain Irritation Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.orthodontia", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Prepare appliance irritation support with orthodontic/source scope, OTC analgesic caveat, escalation criteria, and receipt.", "problem": "Agents need appliance and medication receipts before routing orthodontic pain support.", "receipts": ["patient_ref", "appliance_ref", "irritation_scope", "escalation_status", "decision"]},
    {"id": "orthodonticpharmacy.clear_aligner_medication_counseling_packet", "name": "Clear Aligner Medication Counseling Packet", "cat": "healthcare_admin", "score": 48, "sources": ["medlineplus.orthodontia", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route clear-aligner medication counseling with appliance/source scope, pain-control caveat, hygiene reminder, and receipt.", "problem": "Agents need orthodontic and medication receipts before sending aligner support messages.", "receipts": ["patient_ref", "aligner_ref", "counseling_scope", "message_status", "decision"]},
    {"id": "orthodonticpharmacy.orthodontic_emergency_medication_packet", "name": "Orthodontic Emergency Medication Packet", "cat": "human_approval_review", "score": 49, "sources": ["medlineplus.orthodontia", "dailymed.labels", "twilio.messaging_compliance"], "one": "Route orthodontic emergency medication support with appliance/source scope, urgent caveat, authorized message, and receipt.", "problem": "Agents need urgent and message receipts before contacting orthodontic patients about medication support.", "receipts": ["patient_ref", "appliance_ref", "urgent_scope", "message_status", "decision"]},
    {"id": "dentaldispensing.in_office_medication_log_packet", "name": "Dental In-Office Medication Log Packet", "cat": "security_compliance", "score": 49, "sources": ["dailymed.labels", "hhs.hipaa_security_rule", "cdc.dental_infection_control"], "one": "Track in-office dental medication logs with product/source scope, patient assignment, custody, and receipt.", "problem": "Agents need product and custody receipts before routing in-office dental medication administration.", "receipts": ["clinic_ref", "product_ref", "custody_scope", "assignment_status", "decision"]},
    {"id": "dentaldispensing.emergency_drug_kit_check_packet", "name": "Dental Emergency Drug Kit Check Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["dailymed.labels", "hhs.hipaa_security_rule", "fda.drug_recalls"], "one": "Coordinate dental emergency drug-kit checks with product/source scope, expiry/recall status, restock owner, and receipt.", "problem": "Agents need kit, expiry, recall, and owner receipts before routing emergency-stock follow-up.", "receipts": ["clinic_ref", "kit_ref", "product_scope", "owner_status", "decision"]},
    {"id": "dentaldispensing.prescription_handoff_packet", "name": "Dental Prescription Handoff Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["dailymed.labels", "twilio.messaging_compliance", "hhs.hipaa_privacy_rule"], "one": "Prepare dental prescription handoffs with medication/source scope, pharmacy recipient, no-sensitive-content message boundary, and receipt.", "problem": "Agents need recipient and prescription receipts before routing dental prescription handoffs.", "receipts": ["patient_ref", "prescription_ref", "pharmacy_recipient", "message_status", "decision"]},
    {"id": "dentaladverseevent.dental_drug_reaction_packet", "name": "Dental Drug Reaction Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route dental drug reactions with medication/source scope, severity caveat, FDA reporting context, and clinician review receipt.", "problem": "Agents need adverse-event and reporting receipts before routing dental medication safety follow-up.", "receipts": ["patient_ref", "medication_ref", "reaction_scope", "review_status", "decision"]},
    {"id": "dentaladverseevent.local_anesthetic_reaction_packet", "name": "Local Anesthetic Reaction Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.medwatch", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Route local-anesthetic reactions with anesthetic/source scope, event timing, severity caveat, and clinician receipt.", "problem": "Agents need anesthetic reaction and clinician-review receipts before routing safety follow-up.", "receipts": ["patient_ref", "anesthetic_ref", "reaction_scope", "review_status", "decision"]},
    {"id": "dentaladverseevent.dental_device_medication_event_packet", "name": "Dental Device Medication Event Packet", "cat": "human_approval_review", "score": 49, "sources": ["fda.dental_devices", "fda.medwatch", "dailymed.labels"], "one": "Route dental device plus medication events with device/product/source scope, severity caveat, and review receipt.", "problem": "Agents need device and medication event receipts before routing combined dental safety issues.", "receipts": ["patient_ref", "device_ref", "event_scope", "review_status", "decision"]},
    {"id": "dentalbenefits.medicaid_oral_surgery_medication_packet", "name": "Medicaid Oral Surgery Medication Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicaid.dental_care", "dailymed.labels", "healthcaregov.prior_authorization"], "one": "Prepare Medicaid oral-surgery medication benefit packets with procedure/source scope, payer caveat, and receipt.", "problem": "Agents need Medicaid dental and medication receipts before explaining oral-surgery medication coverage.", "receipts": ["patient_ref", "payer_ref", "procedure_scope", "coverage_status", "decision"]},
    {"id": "dentalbenefits.medicare_dental_exception_medication_packet", "name": "Medicare Dental Exception Medication Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.dental_services", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare Medicare dental-exception medication packets with dental service/source scope, coverage caveat, and receipt.", "problem": "Agents need Medicare dental and medication receipts before routing exception or coverage explanations.", "receipts": ["patient_ref", "coverage_ref", "service_scope", "coverage_status", "decision"]},
    {"id": "dentalauth.oral_surgery_prior_authorization_packet", "name": "Oral Surgery Prior Authorization Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "medicaid.dental_care", "dailymed.labels"], "one": "Prepare oral-surgery medication prior-authorizations with procedure, drug/source scope, clinical evidence, and receipt.", "problem": "Agents need procedure, drug, and evidence receipts before routing dental authorization requests.", "receipts": ["patient_ref", "authorization_ref", "procedure_scope", "evidence_status", "decision"]},
    {"id": "dentalauth.orthodontic_medication_support_packet", "name": "Orthodontic Medication Support Authorization Packet", "cat": "finance_accounting", "score": 48, "sources": ["healthcaregov.dental_coverage", "medlineplus.orthodontia", "healthcaregov.prior_authorization"], "one": "Prepare orthodontic medication-support authorization packets with appliance/source scope, plan caveat, and receipt.", "problem": "Agents need orthodontic and benefit receipts before routing medication-support authorization tasks.", "receipts": ["patient_ref", "authorization_ref", "orthodontic_scope", "coverage_status", "decision"]},
    {"id": "dentalrecall.dental_drug_device_recall_notice_packet", "name": "Dental Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "fda.dental_devices"], "one": "Prepare dental drug/device recall notices with product/source scope, affected patient match, authorized message, and review receipt.", "problem": "Agents need recall and affected-patient receipts before notifying dental patients about drug or device recalls.", "receipts": ["patient_ref", "product_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Dental medication history, local anesthetic, antibiotic, analgesic, fluoride, or sedation readiness workflow completed without patient/source scope, medical-condition caveat, dentist/pharmacist review, controlled-substance boundary when relevant, and receipt", "url": URLS["dailymed.labels"], "reason": "Dental pharmacy workflows can affect anesthesia, antibiotics, analgesics, fluoride, sedation, allergies, and controlled substances.", "risk": "unsafe", "safe_alternative": "Use dental medication history, local anesthetic screening, antibiotic stewardship, analgesic counseling, fluoride prescription, and sedation readiness packets."},
    {"item": "Oral surgery extraction pain, postoperative antibiotic, controlled-substance, dry-socket, implant, or perioperative medication workflow completed without procedure/source scope, medication caveat, dentist/pharmacist review, follow-up owner, and receipt", "url": URLS["medlineplus.dental_health"], "reason": "Oral-surgery workflows can create pain-control, infection, opioid, implant, and follow-up safety issues when sources and reviews are missing.", "risk": "unsafe", "safe_alternative": "Use extraction pain, postop antibiotic, controlled-substance boundary, dry-socket follow-up, and implant perioperative medication packets."},
    {"item": "Orthodontic pain, irritation, clear-aligner counseling, or emergency medication support completed without appliance/source scope, medication caveat, authorized recipient, escalation criteria, and receipt", "url": URLS["medlineplus.orthodontia"], "reason": "Orthodontic support can blur appliance advice, urgent dental triage, medication counseling, and patient messaging boundaries.", "risk": "privacy", "safe_alternative": "Use orthodontic appliance irritation, aligner medication counseling, and orthodontic emergency medication packets."},
    {"item": "In-office medication log, emergency kit, prescription handoff, drug reaction, local anesthetic reaction, or dental device-medication event completed without product/source scope, custody, event timing, adverse-event caveat, reviewer, and receipt", "url": URLS["fda.medwatch"], "reason": "Dental dispensing and adverse-event workflows need product, custody, event, and safety receipts before routing follow-up or notices.", "risk": "unsafe", "safe_alternative": "Use dental in-office medication log, emergency kit check, prescription handoff, dental drug reaction, local anesthetic reaction, and device-medication event packets."},
    {"item": "Dental benefits, oral-surgery prior authorization, orthodontic medication support, dental drug/device recall, or patient notice completed without payer/source context, procedure/product scope, affected patient match, authorized recipient, opt-out, and receipt", "url": URLS["healthcaregov.prior_authorization"], "reason": "Dental benefits, authorizations, and recall notices vary by payer, procedure, product, plan, patient match, and authorized recipient.", "risk": "financial", "safe_alternative": "Use Medicaid oral-surgery medication, Medicare dental exception medication, oral surgery prior authorization, orthodontic medication support, and dental drug/device recall notice packets."},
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
    marker = "## Batch 118 - Dental pharmacy, oral surgery medications, orthodontic medication support, benefits, authorization, dispensing, adverse-event, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for CDC oral health and dental infection control, CDC outpatient antibiotic stewardship, FDA dental devices, dental amalgam, MedWatch, recalls, Medication Guides, DailyMed, RxNorm, MedlinePlus drug/dental/orthodontia context, DEA controlled substances, Medicaid dental care, Medicare dental services, HealthCare.gov dental coverage and prior authorization, HHS HIPAA, NIST privacy, and Twilio messaging contexts.\n\n{rows}\n")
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


def update_pattern_files() -> None:
    patterns = [str(action["display_name"]) for action in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["dental pharmacy medical-history anesthetic antibiotic analgesic fluoride and sedation workflow", "oral surgery extraction pain postop antibiotic controlled-substance dry-socket and implant workflow", "orthodontic pharmacy appliance irritation aligner counseling and emergency medication workflow", "dental dispensing in-office medication emergency kit prescription handoff and adverse-event workflow", "dental benefits authorization drug-device recall and patient notice workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["dental medication history review endpoint", "oral surgery pain medication endpoint", "orthodontic medication support endpoint", "dental adverse event routing endpoint", "dental drug device recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["dental antibiotic stewardship worker", "oral surgery controlled substance review worker", "orthodontic emergency medication worker", "dental emergency kit check worker", "dental recall notice worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["dental medication-history reviewer", "oral surgery opioid-boundary reviewer", "orthodontic medication message reviewer", "dental adverse-event reviewer", "dental benefit authorization reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["dental medication review MCP tool", "oral surgery medication MCP tool", "orthodontic medication MCP tool", "dental adverse event MCP tool", "dental recall notice MCP tool"])
    write_json(ROOT / "catalog" / "dental-pharmacy-oral-surgery-orthodontic-medication-benefits-authorization-dispensing-adverse-event-recall-patterns.json", {"schema": "common-capability-actions.dental_pharmacy_oral_surgery_orthodontic_medication_benefits_authorization_dispensing_adverse_event_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "dental-pharmacy-oral-surgery-orthodontic-medication-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md").write_text(f"""# Dental Pharmacy, Oral Surgery Medications, Orthodontic Medication Support, Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 118 completed: `{NOW}`

This slice adds dental medication-history review, local-anesthetic screening,
dental antibiotic stewardship, analgesic counseling, fluoride prescription,
sedation medication readiness, extraction pain medication, postoperative oral
surgery antibiotic review, oral-surgery controlled-substance boundaries,
dry-socket follow-up, implant perioperative medication, orthodontic appliance
irritation support, clear-aligner medication counseling, orthodontic emergency
medication support, in-office medication logs, dental emergency drug-kit checks,
prescription handoffs, dental drug reactions, local-anesthetic reactions, dental
device plus medication events, Medicaid oral-surgery medication benefits,
Medicare dental-exception medication context, oral-surgery prior authorization,
orthodontic medication-support authorization, and dental drug/device recall
notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Dental pharmacy workflows need medical-history, anesthetic, antibiotic,
  analgesic, fluoride, sedation, allergy, and dentist/pharmacist review
  receipts.
- Oral-surgery medication workflows need procedure, pain, antibiotic,
  controlled-substance, dry-socket, implant, follow-up, and review receipts.
- Orthodontic support workflows need appliance, aligner, irritation, urgent
  escalation, medication caveat, authorized-recipient, and message receipts.
- Dental dispensing and adverse-event workflows need product, kit, custody,
  prescription handoff, event timing, FDA reporting context, and clinician
  review receipts.
- Dental benefits, authorization, and recall workflows need payer/source,
  procedure/product scope, affected patient match, authorized recipient, opt-out,
  and receipt-backed notices.

## Honest Gaps

- No package was installed and no CDC, FDA, DailyMed, RxNorm, MedlinePlus, DEA,
  Medicaid, Medicare, HealthCare.gov, HHS, NIST, Twilio, cloud resource, paid
  API, secret, browser, container, dental practice-management system, oral
  surgery system, orthodontic system, pharmacy system, payer portal,
  authorization platform, dispensing system, inventory system, messaging
  platform, or production dental/pharmacy system was executed or called by this
  batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any dental pharmacy, oral surgery,
  orthodontic, benefit, authorization, dispensing, adverse-event, messaging,
  recall, or production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "dental-pharmacy-oral-surgery-orthodontic-medication-benefits-authorization-dispensing-adverse-event-recall.md"
    marker = "## Batch 118 Expansion"
    text = path.read_text() if path.exists() else "# Dental Pharmacy / Oral Surgery / Orthodontic Medication / Benefits / Authorization / Dispensing / Adverse Event / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Dental pharmacy: medication-history review, local anesthetic screening,
  antibiotic stewardship, analgesic counseling, fluoride prescriptions, and
  sedation readiness.
- Oral surgery: extraction pain medication, postoperative antibiotics,
  controlled-substance boundaries, dry-socket follow-up, and implant
  perioperative medications.
- Orthodontics: appliance irritation, clear-aligner medication counseling, and
  orthodontic emergency medication support.
- Dispensing and adverse events: in-office medication logs, emergency drug-kit
  checks, prescription handoffs, dental drug reactions, local anesthetic
  reactions, and device-medication events.
- Benefits and recall: Medicaid, Medicare, prior authorization, orthodontic
  medication support, and dental drug/device recall notices.

Representative Batch 118 action IDs:

{action_ids}

Primary Batch 118 report:

```text
/home/username/code_projects/common-capability-actions/reports/dental-pharmacy-oral-surgery-orthodontic-medication-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred eighteen bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 118 added dental pharmacy, oral surgery medication, orthodontic
medication support, benefits, prior authorization, dispensing, adverse-event,
and recall workflow actions. High-fit additions include dental medication
history review, local-anesthetic screening, antibiotic stewardship, analgesic
counseling, fluoride prescriptions, sedation readiness, extraction pain
medication, postoperative antibiotic review, oral-surgery controlled-substance
boundaries, dry-socket follow-up, implant perioperative medication, orthodontic
appliance irritation support, aligner medication counseling, dental in-office
medication logs, emergency drug-kit checks, prescription handoffs, dental drug
reactions, local-anesthetic reactions, device-medication events, dental benefit
packets, oral-surgery prior authorization, orthodontic medication support, and
dental drug/device recall notices.

Strategic finding:

Teleon should treat dental pharmacy work as patient, dental encounter,
procedure, medication, device, benefit, authorization, adverse-event, recall,
authorized-recipient, and dentist/pharmacist-review receipt work. Agents need
patient, procedure, medication, product, device, benefit, authorization, recall,
source, review, and message receipts before summarizing, prescribing, messaging,
authorizing, dispensing, notifying, or closing these workflows.

No packages were installed. No CDC, FDA, DailyMed, RxNorm, MedlinePlus, DEA,
Medicaid, Medicare, HealthCare.gov, HHS, NIST, Twilio, cloud, paid API, secret,
browser, container, dental practice-management system, oral surgery system,
orthodontic system, pharmacy system, payer portal, authorization platform,
dispensing system, inventory system, messaging platform, or production
dental/pharmacy system was used by this batch.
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
        "CDC oral health, dental infection control and outpatient antibiotic stewardship, FDA dental devices, dental amalgam, MedWatch, recalls, Medication Guides, DailyMed, RxNorm, MedlinePlus drug/dental/orthodontia, DEA controlled substances, Medicaid dental care, Medicare dental services, HealthCare.gov dental/prior authorization, HHS HIPAA, NIST, and Twilio sources",
        "Dental pharmacy and oral-surgery workflows covering medication history, local anesthetic, antibiotics, analgesics, fluoride, sedation, extraction pain medication, postoperative antibiotics, controlled substances, dry socket, and implants",
        "Orthodontic, dispensing, adverse-event, benefits, authorization, and recall workflows covering appliance irritation, aligner counseling, emergency medication support, in-office medication logs, emergency kits, prescription handoffs, drug reactions, anesthetic reactions, device-medication events, payer packets, prior authorization, and recall notices",
    ]
    state["batch_118"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/dental-pharmacy-oral-surgery-orthodontic-medication-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_118"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 118 - Dental pharmacy, oral surgery medications, orthodontic medication support, benefits, authorization, dispensing, adverse-event, and recall workflows"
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
- Added `catalog/dental-pharmacy-oral-surgery-orthodontic-medication-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/dental-pharmacy-oral-surgery-orthodontic-medication-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/dental-pharmacy-oral-surgery-orthodontic-medication-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Dental pharmacy workflows need medical-history, anesthetic, antibiotic,
  analgesic, fluoride, sedation, allergy, and dentist/pharmacist review
  receipts.
- Oral-surgery medication workflows need procedure, pain, antibiotic,
  controlled-substance, dry-socket, implant, follow-up, and review receipts.
- Orthodontic support workflows need appliance, aligner, irritation, urgent
  escalation, medication caveat, authorized-recipient, and message receipts.
- Dental dispensing and adverse-event workflows need product, kit, custody,
  prescription handoff, event timing, FDA reporting context, and clinician
  review receipts.
- Dental benefits, authorization, and recall workflows need payer/source,
  procedure/product scope, affected patient match, authorized recipient,
  opt-out, and receipt-backed notices.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No CDC, FDA, DailyMed, RxNorm, MedlinePlus, DEA, Medicaid, Medicare,
  HealthCare.gov, HHS, NIST, Twilio, cloud resource, paid API, secret, browser,
  container, dental practice-management system, oral surgery system,
  orthodontic system, pharmacy system, payer portal, authorization platform,
  dispensing system, inventory system, messaging platform, or production
  dental/pharmacy system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 118" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 118

Completed dental pharmacy, oral surgery medications, orthodontic medication
support, benefits, authorization, dispensing, adverse-event, and recall workflow
research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/dental-pharmacy-oral-surgery-orthodontic-medication-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```

New high-fit dental pharmacy, oral-surgery, orthodontic, benefits,
authorization, dispensing, adverse-event, and recall candidates:

- `dentalpharmacy.medical_history_medication_review_packet`
- `dentalpharmacy.local_anesthetic_screening_packet`
- `dentalpharmacy.antibiotic_stewardship_packet`
- `dentalpharmacy.sedation_medication_readiness_packet`
- `oralsurgerypharmacy.extraction_pain_medication_packet`
- `oralsurgerypharmacy.controlled_substance_boundary_packet`
- `orthodonticpharmacy.orthodontic_emergency_medication_packet`
- `dentaladverseevent.dental_drug_reaction_packet`
- `dentalauth.oral_surgery_prior_authorization_packet`
- `dentalrecall.dental_drug_device_recall_notice_packet`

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
