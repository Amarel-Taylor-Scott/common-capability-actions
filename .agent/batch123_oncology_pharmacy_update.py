#!/usr/bin/env python3
"""Append Batch 123 oncology pharmacy, chemotherapy support, infusion benefits, authorization, dispensing, adverse-event, and recall actions."""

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
BATCH = 123
SLICE = "oncology pharmacy, chemotherapy support medications, infusion benefits, authorization, dispensing, adverse-event, and recall workflows"
NEXT_SLICE = "cardiology pharmacy, anticoagulation medications, cardiac device benefits, authorization, dispensing, adverse-event, and recall workflows"

SOURCES = [
    ("nci.chemotherapy", "NCI Chemotherapy To Treat Cancer", "https://www.cancer.gov/about-cancer/treatment/types/chemotherapy", "National Cancer Institute", "Official NCI context for chemotherapy treatment, delivery routes, costs, and side effects."),
    ("nci.cancer_treatment_side_effects", "NCI Side Effects Of Cancer Treatment", "https://www.cancer.gov/about-cancer/treatment/side-effects", "National Cancer Institute", "Official NCI context for treatment side effects."),
    ("nci.immunotherapy", "NCI Immunotherapy To Treat Cancer", "https://www.cancer.gov/about-cancer/treatment/types/immunotherapy", "National Cancer Institute", "Official NCI context for immunotherapy treatment."),
    ("nci.hormone_therapy", "NCI Hormone Therapy To Treat Cancer", "https://www.cancer.gov/about-cancer/treatment/types/hormone-therapy", "National Cancer Institute", "Official NCI context for hormone therapy treatment."),
    ("nci.cancer_drugs", "NCI Cancer Drugs", "https://www.cancer.gov/about-cancer/treatment/drugs", "National Cancer Institute", "Official NCI context for cancer drug information and FDA-approved cancer drugs."),
    ("cdc.niosh_hazardous_drugs", "NIOSH Antineoplastic And Other Hazardous Drugs", "https://www.cdc.gov/niosh/docs/2016-161/default.html", "CDC/NIOSH", "Official NIOSH context for antineoplastic and other hazardous drugs in healthcare settings."),
    ("cms.home_infusion_therapy", "CMS Home Infusion Therapy Services", "https://www.cms.gov/medicare/payment/fee-for-service-providers/home-infusion-therapy", "Centers for Medicare & Medicaid Services", "Official CMS context for home infusion therapy services."),
    ("medicare.home_infusion", "Medicare Home Infusion Therapy Services And Supplies", "https://www.medicare.gov/coverage/home-infusion-therapy-services-supplies", "Medicare.gov", "Official Medicare context for home infusion therapy services and supplies."),
    ("medicare.chemotherapy", "Medicare Chemotherapy Coverage", "https://www.medicare.gov/coverage/chemotherapy", "Medicare.gov", "Official Medicare context for chemotherapy coverage."),
    ("healthcaregov.essential_health_benefits", "HealthCare.gov Essential Health Benefits", "https://www.healthcare.gov/glossary/essential-health-benefits/", "HealthCare.gov", "Official HealthCare.gov context for essential health benefits."),
    ("cms.ehb", "CMS Essential Health Benefits", "https://www.cms.gov/marketplace/resources/data/essential-health-benefits", "Centers for Medicare & Medicaid Services", "Official CMS essential-health-benefits data context."),
    ("fda.rems", "FDA Risk Evaluation And Mitigation Strategies", "https://www.accessdata.fda.gov/scripts/cder/rems/index.cfm", "FDA", "Official FDA REMS lookup and program context."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.medical_device_recalls", "FDA Medical Device Recalls", "https://www.fda.gov/medical-devices/medical-device-recalls", "FDA", "Official FDA context for medical device recalls."),
    ("fda.device_recall_what_to_do", "FDA What To Do If Your Device Is Recalled", "https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled", "FDA", "Official FDA context for patient and user steps after a medical device recall."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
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
        "deterministic_first_path": str(spec.get("det", "collect_oncology_pharmacy_chemotherapy_infusion_benefit_authorization_dispensing_adverse_event_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_oncology_pharmacy_chemotherapy_infusion_benefit_authorization_dispensing_adverse_event_or_recall_decision_to_oncology_team_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_cancer_condition_regimen_medication_infusion_benefit_authorization_dispensing_adverse_event_or_recall_scope_recorded",
            "clinical_privacy_financial_product_device_hazardous_drug_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_cancer_regimen_medication_infusion_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_oncology_pharmacy_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_oncology_pharmacy_chemotherapy_infusion_benefit_authorization_dispensing_adverse_event_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_oncology_pharmacy_chemotherapy_infusion_benefit_authorization_dispensing_adverse_event_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_cancer_condition_regimen_medication_infusion_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_oncology_pharmacy_chemotherapy_infusion_benefit_authorization_dispensing_adverse_event_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_cancer_regimen_medication_infusion_benefit_authorization_recall_ref",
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
    {"id": "oncologypharmacy.cancer_medication_history_packet", "name": "Cancer Medication History Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nci.cancer_drugs", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare cancer medication-history packets with active regimen scope, supportive medications, oncology/pharmacist review, and receipt.", "problem": "Agents need oncology medication and regimen receipts before routing chemotherapy, infusion, or oral-oncology tasks.", "receipts": ["patient_ref", "regimen_ref", "medication_scope", "review_status", "decision"]},
    {"id": "oncologypharmacy.oral_anticancer_adherence_packet", "name": "Oral Anticancer Adherence Packet", "cat": "human_approval_review", "score": 50, "sources": ["nci.cancer_drugs", "dailymed.labels", "twilio.messaging_compliance"], "one": "Route oral anticancer adherence packets with drug/source scope, schedule caveat, authorized message, and oncology/pharmacist receipt.", "problem": "Agents need oral-oncology and messaging receipts before adherence outreach.", "receipts": ["patient_ref", "oral_anticancer_ref", "adherence_scope", "message_status", "decision"]},
    {"id": "oncologypharmacy.antiemetic_support_packet", "name": "Antiemetic Support Packet", "cat": "healthcare_admin", "score": 49, "sources": ["nci.cancer_treatment_side_effects", "dailymed.labels", "medlineplus.drug_information"], "one": "Prepare antiemetic support packets with regimen/source scope, nausea/vomiting caveat, medication review, and receipt.", "problem": "Agents need side-effect and medication receipts before routing nausea/vomiting support.", "receipts": ["patient_ref", "antiemetic_ref", "side_effect_scope", "review_status", "decision"]},
    {"id": "oncologypharmacy.neutropenia_infection_risk_medication_packet", "name": "Neutropenia Infection Risk Medication Packet", "cat": "human_approval_review", "score": 50, "sources": ["nci.cancer_treatment_side_effects", "dailymed.labels", "fda.medication_guides"], "one": "Route neutropenia/infection-risk medication support with regimen/source scope, urgent caveat, clinician review, and receipt.", "problem": "Agents need infection-risk and urgency receipts before routing oncology medication follow-up.", "receipts": ["patient_ref", "neutropenia_ref", "medication_scope", "review_status", "decision"]},
    {"id": "oncologypharmacy.anemia_thrombocytopenia_support_packet", "name": "Anemia Thrombocytopenia Support Packet", "cat": "human_approval_review", "score": 49, "sources": ["nci.cancer_treatment_side_effects", "dailymed.labels", "fda.medwatch"], "one": "Prepare anemia/thrombocytopenia support packets with lab/source scope, medication caveat, bleeding/fatigue escalation, and receipt.", "problem": "Agents need lab, symptom, and medication receipts before routing cytopenia support.", "receipts": ["patient_ref", "cytopenia_ref", "support_medication_scope", "escalation_status", "decision"]},
    {"id": "oncologypharmacy.peripheral_neuropathy_medication_review_packet", "name": "Peripheral Neuropathy Medication Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["nci.cancer_treatment_side_effects", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Review peripheral-neuropathy medication support with symptom/source scope, regimen caveat, oncology/pharmacist review, and receipt.", "problem": "Agents need symptom and regimen receipts before routing neuropathy medication support.", "receipts": ["patient_ref", "neuropathy_ref", "medication_scope", "review_status", "decision"]},
    {"id": "chemotherapypharmacy.chemo_regimen_verification_packet", "name": "Chemotherapy Regimen Verification Packet", "cat": "human_approval_review", "score": 50, "sources": ["nci.chemotherapy", "dailymed.labels", "fda.rems"], "one": "Verify chemotherapy regimens with drug/source scope, cycle intent, REMS boundary when relevant, oncology/pharmacist review, and receipt.", "problem": "Agents need regimen and reviewer receipts before routing chemotherapy tasks.", "receipts": ["patient_ref", "regimen_ref", "cycle_scope", "review_status", "decision"]},
    {"id": "chemotherapypharmacy.chemo_cycle_timing_packet", "name": "Chemotherapy Cycle Timing Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nci.chemotherapy", "dailymed.labels", "twilio.messaging_compliance"], "one": "Coordinate chemotherapy cycle timing with regimen/source scope, rest-period caveat, authorized reminder boundary, and receipt.", "problem": "Agents need cycle-timing and messaging receipts before chemotherapy schedule outreach.", "receipts": ["patient_ref", "cycle_ref", "timing_scope", "message_status", "decision"]},
    {"id": "chemotherapypharmacy.chemo_premedication_packet", "name": "Chemotherapy Premedication Packet", "cat": "human_approval_review", "score": 50, "sources": ["nci.chemotherapy", "dailymed.labels", "fda.medication_guides"], "one": "Prepare chemotherapy premedication packets with regimen/source scope, allergy/reaction caveat, oncology/pharmacist review, and receipt.", "problem": "Agents need premedication and reaction-risk receipts before infusion readiness tasks.", "receipts": ["patient_ref", "premedication_ref", "regimen_scope", "review_status", "decision"]},
    {"id": "chemotherapypharmacy.hazardous_drug_handling_receipt_packet", "name": "Hazardous Drug Handling Receipt Packet", "cat": "security_compliance", "score": 50, "sources": ["cdc.niosh_hazardous_drugs", "nci.chemotherapy", "hhs.hipaa_security_rule"], "one": "Track hazardous-drug handling receipts with product/source scope, compounding/dispensing boundary, staff-safety caveat, and receipt.", "problem": "Agents need hazardous-drug and handling receipts before routing oncology compounding or dispensing work.", "receipts": ["clinic_ref", "hazardous_drug_ref", "handling_scope", "safety_status", "decision"]},
    {"id": "chemotherapypharmacy.vesicant_extravasation_escalation_packet", "name": "Vesicant Extravasation Escalation Packet", "cat": "human_approval_review", "score": 50, "sources": ["nci.chemotherapy", "fda.medwatch", "twilio.messaging_compliance"], "one": "Escalate vesicant/extravasation concerns with infusion/source scope, urgent caveat, oncology-team contact, and receipt.", "problem": "Agents need urgent infusion-safety and clinician-review receipts before routing extravasation follow-up.", "receipts": ["patient_ref", "infusion_ref", "extravasation_scope", "escalation_status", "decision"]},
    {"id": "infusiononcology.infusion_order_intake_packet", "name": "Oncology Infusion Order Intake Packet", "cat": "healthcare_admin", "score": 50, "sources": ["nci.chemotherapy", "cms.home_infusion_therapy", "hhs.hipaa_privacy_rule"], "one": "Prepare oncology infusion order intake with regimen/source scope, route, site-of-care, consent, and receipt.", "problem": "Agents need infusion order and consent receipts before routing infusion scheduling or preparation.", "receipts": ["patient_ref", "infusion_order_ref", "site_of_care_scope", "consent_status", "decision"]},
    {"id": "infusiononcology.port_catheter_access_safety_packet", "name": "Port Catheter Access Safety Packet", "cat": "human_approval_review", "score": 49, "sources": ["nci.chemotherapy", "fda.medical_device_recalls", "hhs.hipaa_privacy_rule"], "one": "Route port/catheter access safety packets with device/source scope, infection caveat, oncology-team review, and receipt.", "problem": "Agents need device and access-safety receipts before routing infusion access issues.", "receipts": ["patient_ref", "vascular_access_ref", "safety_scope", "review_status", "decision"]},
    {"id": "infusiononcology.infusion_reaction_management_packet", "name": "Infusion Reaction Management Packet", "cat": "human_approval_review", "score": 50, "sources": ["nci.cancer_treatment_side_effects", "fda.medwatch", "dailymed.labels"], "one": "Route infusion-reaction management packets with drug/source scope, severity caveat, oncology-team review, and receipt.", "problem": "Agents need reaction severity and reviewer receipts before routing infusion safety support.", "receipts": ["patient_ref", "infusion_reaction_ref", "drug_scope", "review_status", "decision"]},
    {"id": "infusiononcology.home_infusion_chemo_coordination_packet", "name": "Home Infusion Chemo Coordination Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.home_infusion", "cms.home_infusion_therapy", "nci.chemotherapy"], "one": "Coordinate home-infusion chemotherapy with regimen/source scope, pump/supply boundary, nursing owner, and receipt.", "problem": "Agents need home-infusion and supply receipts before routing oncology home-infusion tasks.", "receipts": ["patient_ref", "home_infusion_ref", "supply_scope", "owner_status", "decision"]},
    {"id": "cancersupport.immunotherapy_adverse_event_packet", "name": "Immunotherapy Adverse Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["nci.immunotherapy", "nci.cancer_treatment_side_effects", "fda.medwatch"], "one": "Route immunotherapy adverse events with drug/source scope, immune-related caveat, severity review, and receipt.", "problem": "Agents need immune-related adverse-event and reviewer receipts before routing immunotherapy follow-up.", "receipts": ["patient_ref", "immunotherapy_ref", "event_scope", "review_status", "decision"]},
    {"id": "cancersupport.targeted_therapy_drug_interaction_packet", "name": "Targeted Therapy Drug Interaction Packet", "cat": "human_approval_review", "score": 49, "sources": ["nci.cancer_drugs", "dailymed.labels", "medlineplus.drug_information"], "one": "Prepare targeted-therapy drug-interaction packets with drug/source scope, interaction caveat, oncology/pharmacist review, and receipt.", "problem": "Agents need interaction and reviewer receipts before routing targeted-therapy medication support.", "receipts": ["patient_ref", "targeted_therapy_ref", "interaction_scope", "review_status", "decision"]},
    {"id": "cancersupport.hormone_therapy_adherence_packet", "name": "Hormone Therapy Adherence Packet", "cat": "human_approval_review", "score": 48, "sources": ["nci.hormone_therapy", "dailymed.labels", "twilio.messaging_compliance"], "one": "Route hormone-therapy adherence with drug/source scope, side-effect caveat, authorized message, and receipt.", "problem": "Agents need hormone-therapy and messaging receipts before adherence outreach.", "receipts": ["patient_ref", "hormone_therapy_ref", "adherence_scope", "message_status", "decision"]},
    {"id": "oncologydispensing.oral_oncology_dispense_packet", "name": "Oral Oncology Dispense Packet", "cat": "healthcare_admin", "score": 49, "sources": ["nci.cancer_drugs", "dailymed.labels", "fda.medication_guides"], "one": "Track oral-oncology dispensing with drug/source scope, education, REMS/Medication Guide boundary when relevant, and receipt.", "problem": "Agents need dispensing and education receipts before routing oral-oncology pharmacy workflows.", "receipts": ["patient_ref", "oral_oncology_drug_ref", "dispense_scope", "education_status", "decision"]},
    {"id": "oncologydispensing.cold_chain_oncology_drug_packet", "name": "Cold Chain Oncology Drug Packet", "cat": "security_compliance", "score": 49, "sources": ["dailymed.labels", "fda.drug_recalls", "hhs.hipaa_security_rule"], "one": "Check cold-chain oncology drugs with product/source scope, storage/expiry caveat, quarantine/restock owner, and receipt.", "problem": "Agents need storage, expiry, and recall receipts before routing oncology inventory follow-up.", "receipts": ["clinic_ref", "oncology_drug_ref", "storage_scope", "owner_status", "decision"]},
    {"id": "oncologyadverseevent.chemotherapy_adverse_event_packet", "name": "Chemotherapy Adverse Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["nci.cancer_treatment_side_effects", "fda.medwatch", "dailymed.labels"], "one": "Route chemotherapy adverse events with regimen/drug source scope, severity caveat, FDA reporting context, and oncology review receipt.", "problem": "Agents need severity, regimen, and reviewer receipts before routing chemotherapy safety follow-up.", "receipts": ["patient_ref", "chemotherapy_ref", "adverse_event_scope", "review_status", "decision"]},
    {"id": "oncologyadverseevent.immunotherapy_immune_related_event_packet", "name": "Immunotherapy Immune Related Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["nci.immunotherapy", "nci.cancer_treatment_side_effects", "fda.medwatch"], "one": "Route immune-related event packets with immunotherapy/source scope, organ-system caveat, urgent escalation, and receipt.", "problem": "Agents need immune-related toxicity and escalation receipts before routing immunotherapy events.", "receipts": ["patient_ref", "immune_related_event_ref", "organ_system_scope", "escalation_status", "decision"]},
    {"id": "oncologybenefits.medicare_chemotherapy_coverage_packet", "name": "Medicare Chemotherapy Coverage Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.chemotherapy", "nci.chemotherapy", "healthcaregov.essential_health_benefits"], "one": "Prepare Medicare chemotherapy coverage packets with regimen/site-of-care source scope, service caveat, financial consent, and receipt.", "problem": "Agents need payer and service receipts before explaining chemotherapy coverage.", "receipts": ["patient_ref", "coverage_ref", "regimen_scope", "financial_consent_status", "decision"]},
    {"id": "oncologyauth.chemotherapy_prior_authorization_packet", "name": "Chemotherapy Prior Authorization Packet", "cat": "finance_accounting", "score": 50, "sources": ["healthcaregov.essential_health_benefits", "cms.ehb", "nci.cancer_drugs"], "one": "Prepare chemotherapy prior-authorizations with regimen/drug source scope, clinical evidence, payer caveat, and receipt.", "problem": "Agents need regimen, evidence, and payer receipts before routing oncology authorization tasks.", "receipts": ["patient_ref", "authorization_ref", "regimen_scope", "evidence_status", "decision"]},
    {"id": "oncologyrecall.oncology_drug_device_recall_notice_packet", "name": "Oncology Drug Device Recall Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.medical_device_recalls", "fda.device_recall_what_to_do"], "one": "Prepare oncology drug/device recall notices with product/source scope, affected patient match, authorized message, opt-out, and review receipt.", "problem": "Agents need recall, product/device, patient-match, and recipient receipts before sending oncology recall notices.", "receipts": ["patient_ref", "product_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Cancer medication history, oral anticancer adherence, antiemetic support, neutropenia/infection-risk support, cytopenia support, or neuropathy medication workflow completed without regimen/source scope, side-effect or lab caveat, oncology/pharmacist review, and receipt", "url": URLS["nci.cancer_treatment_side_effects"], "reason": "Oncology pharmacy workflows can affect high-risk regimens, supportive medications, infection risk, cytopenias, neuropathy, and patient messaging.", "risk": "unsafe", "safe_alternative": "Use cancer medication history, oral anticancer adherence, antiemetic support, neutropenia infection-risk, anemia/thrombocytopenia, and neuropathy review packets."},
    {"item": "Chemotherapy regimen verification, cycle timing, premedication, hazardous-drug handling, vesicant/extravasation escalation, or infusion order workflow completed without regimen/source scope, hazardous-drug boundary, allergy/reaction caveat, oncology-team review, and receipt", "url": URLS["nci.chemotherapy"], "reason": "Chemotherapy and infusion workflows combine high-risk drug regimens, timing, hazardous-drug handling, ports, pumps, reactions, and urgent escalation.", "risk": "unsafe", "safe_alternative": "Use chemotherapy regimen verification, cycle timing, premedication, hazardous drug handling, extravasation escalation, and infusion order packets."},
    {"item": "Immunotherapy adverse event, targeted-therapy interaction, hormone-therapy adherence, oral-oncology dispense, or cold-chain oncology drug workflow completed without drug/source scope, interaction or immune-related caveat, storage boundary, reviewer, and receipt", "url": URLS["nci.immunotherapy"], "reason": "Cancer support workflows can involve immune-related toxicities, drug interactions, REMS/Medication Guides, adherence, cold chain, and specialty dispensing.", "risk": "privacy", "safe_alternative": "Use immunotherapy adverse-event, targeted-therapy interaction, hormone-therapy adherence, oral oncology dispense, and cold-chain oncology drug packets."},
    {"item": "Chemotherapy adverse event, immune-related event, infusion reaction, oncology drug/device recall, or patient notice completed without FDA/source context, affected patient/product match, severity caveat, authorized recipient, opt-out, oncology/pharmacist review, and receipt", "url": URLS["fda.medwatch"], "reason": "Oncology adverse-event and recall workflows can create patient-safety or privacy risk when product, regimen, device, severity, match, and recipient scopes are unverified.", "risk": "unsafe", "safe_alternative": "Use chemotherapy adverse event, immunotherapy immune-related event, infusion reaction, and oncology drug/device recall notice packets."},
    {"item": "Medicare chemotherapy coverage, home-infusion chemotherapy, chemotherapy prior authorization, oncology benefit explanation, or patient message completed without payer/source context, regimen/site-of-care/product scope, clinical evidence, financial consent, authorized recipient, and receipt", "url": URLS["medicare.chemotherapy"], "reason": "Oncology benefits and authorizations vary by payer, regimen, drug, service, site of care, evidence, and authorized recipient.", "risk": "financial", "safe_alternative": "Use Medicare chemotherapy coverage, home infusion chemotherapy coordination, and chemotherapy prior authorization packets with evidence, consent, and receipt fields."},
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
    marker = "## Batch 123 - Oncology pharmacy, chemotherapy support medications, infusion benefits, authorization, dispensing, adverse-event, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for NCI chemotherapy, cancer treatment side effects, immunotherapy, hormone therapy, cancer drugs; NIOSH hazardous drug context; CMS/Medicare home infusion and Medicare chemotherapy coverage; FDA REMS, Medication Guides, MedWatch, drug and device recalls, recall instructions; DailyMed, RxNorm, MedlinePlus drug information, HealthCare.gov/CMS essential health benefits, HHS HIPAA, and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["oncology pharmacy medication history oral anticancer adherence antiemetic cytopenia infection and neuropathy workflow", "chemotherapy regimen cycle premedication hazardous drug extravasation and infusion order workflow", "oncology infusion port catheter reaction home infusion and side effect workflow", "cancer support immunotherapy targeted therapy hormone therapy oral dispense and cold chain workflow", "oncology benefits authorization adverse-event drug-device recall and patient notice workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["oncology medication history endpoint", "chemotherapy regimen verification endpoint", "oncology infusion reaction endpoint", "oral oncology dispense endpoint", "oncology drug device recall notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["oncology pharmacy review worker", "chemotherapy cycle timing worker", "hazardous drug handling receipt worker", "chemotherapy prior authorization worker", "oncology adverse event recall worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["chemotherapy regimen reviewer", "oncology adverse-event reviewer", "immunotherapy event reviewer", "oral oncology adherence reviewer", "oncology benefit authorization reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["oncology pharmacy MCP tool", "chemotherapy support MCP tool", "infusion oncology MCP tool", "oncology authorization MCP tool", "oncology recall notice MCP tool"])
    write_json(ROOT / "catalog" / "oncology-pharmacy-chemotherapy-infusion-benefits-authorization-dispensing-adverse-event-recall-patterns.json", {"schema": "common-capability-actions.oncology_pharmacy_chemotherapy_infusion_benefits_authorization_dispensing_adverse_event_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "oncology-pharmacy-chemotherapy-infusion-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md").write_text(f"""# Oncology Pharmacy, Chemotherapy Support Medications, Infusion Benefits, Authorization, Dispensing, Adverse-Event, And Recall Worker Actions

Batch 123 completed: `{NOW}`

This slice adds cancer medication history, oral anticancer adherence,
antiemetic support, neutropenia/infection-risk medication support,
anemia/thrombocytopenia support, peripheral neuropathy medication review,
chemotherapy regimen verification, cycle timing, chemotherapy premedication,
hazardous-drug handling receipts, vesicant/extravasation escalation, oncology
infusion order intake, port/catheter access safety, infusion reaction
management, home-infusion chemotherapy coordination, immunotherapy adverse
events, targeted-therapy drug interactions, hormone-therapy adherence, oral
oncology dispensing, cold-chain oncology drug checks, chemotherapy adverse
events, immune-related events, Medicare chemotherapy coverage, chemotherapy
prior authorization, and oncology drug/device recall notices.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Oncology pharmacy workflows need regimen, medication, side-effect, lab,
  infection-risk, cytopenia, neuropathy, and oncology/pharmacist review
  receipts.
- Chemotherapy workflows need regimen, cycle, premedication, hazardous-drug,
  extravasation, port/catheter, infusion-reaction, and urgent escalation
  receipts.
- Cancer support workflows need immunotherapy, targeted therapy, hormone
  therapy, interaction, adherence, REMS/Medication Guide, cold-chain, and
  dispensing receipts.
- Oncology adverse-event and recall workflows need FDA source, product/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  review receipts.
- Oncology benefit and authorization workflows need payer/source, regimen,
  site-of-care, product, clinical evidence, financial-consent, and authorization
  receipts.

## Honest Gaps

- No package was installed and no NCI, CDC/NIOSH, FDA, DailyMed, RxNorm,
  MedlinePlus, CMS, Medicare, HealthCare.gov, HHS, Twilio, cloud resource, paid
  API, secret, browser, container, oncology EHR, infusion center system,
  chemotherapy compounding system, specialty pharmacy system, payer portal,
  authorization platform, hazardous-drug inventory system, device inventory
  system, messaging platform, or production oncology/pharmacy system was
  executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any oncology pharmacy, chemotherapy,
  infusion, authorization, dispensing, adverse-event, messaging, recall, or
  production care integration is configured or healthy.
""")


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "oncology-pharmacy-chemotherapy-infusion-benefits-authorization-dispensing-adverse-event-recall.md"
    marker = "## Batch 123 Expansion"
    text = path.read_text() if path.exists() else "# Oncology Pharmacy / Chemotherapy / Infusion Benefits / Authorization / Dispensing / Adverse Event / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Oncology pharmacy: cancer medication history, oral anticancer adherence,
  antiemetics, infection-risk support, cytopenia support, and neuropathy review.
- Chemotherapy pharmacy: regimen verification, cycle timing, premedication,
  hazardous-drug handling, and extravasation escalation.
- Infusion oncology: infusion order intake, port/catheter safety, infusion
  reactions, and home-infusion chemotherapy coordination.
- Cancer support and dispensing: immunotherapy adverse events, targeted-therapy
  interactions, hormone-therapy adherence, oral oncology dispensing, and
  cold-chain oncology drug checks.
- Benefits, authorization, adverse events, and recall: Medicare chemotherapy
  coverage, prior authorization, chemotherapy adverse events, immune-related
  events, and oncology drug/device recall notices.

Representative Batch 123 action IDs:

{action_ids}

Primary Batch 123 report:

```text
/home/username/code_projects/common-capability-actions/reports/oncology-pharmacy-chemotherapy-infusion-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred twenty-three bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 123 added oncology pharmacy, chemotherapy support medication, infusion
benefit, prior authorization, dispensing, adverse-event, and recall workflow
actions. High-fit additions include cancer medication history, oral anticancer
adherence, antiemetic support, neutropenia/infection-risk support, cytopenia
support, neuropathy review, chemotherapy regimen verification, cycle timing,
premedication, hazardous-drug handling, extravasation escalation, oncology
infusion intake, port/catheter safety, infusion reactions, home-infusion
coordination, immunotherapy events, targeted-therapy interactions, oral
oncology dispensing, cold-chain checks, Medicare chemotherapy coverage, prior
authorization, and oncology drug/device recall notices.

Strategic finding:

Teleon should treat oncology pharmacy and infusion support as patient, cancer
condition, regimen, medication, side-effect, lab, hazardous-drug, infusion,
device, benefit, authorization, adverse-event, recall, authorized-recipient, and
oncology/pharmacist-review receipt work. Agents need source, regimen, product,
device, payer, reviewer, urgency, and message receipts before summarizing,
messaging, authorizing, dispensing, notifying, or closing these workflows.

No packages were installed. No NCI, CDC/NIOSH, FDA, DailyMed, RxNorm,
MedlinePlus, CMS, Medicare, HealthCare.gov, HHS, Twilio, cloud, paid API,
secret, browser, container, oncology EHR, infusion center system, chemotherapy
compounding system, specialty pharmacy system, payer portal, authorization
platform, hazardous-drug inventory system, device inventory system, messaging
platform, or production oncology/pharmacy system was used by this batch.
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
        "NCI chemotherapy, side effects, immunotherapy, hormone therapy and cancer-drug sources; NIOSH hazardous-drug source; CMS/Medicare home infusion and Medicare chemotherapy coverage; FDA REMS, Medication Guides, MedWatch, drug/device recalls and recall instructions; DailyMed, RxNorm, MedlinePlus drug information, HealthCare.gov/CMS essential health benefits, HHS HIPAA, and Twilio sources",
        "Oncology pharmacy and chemotherapy workflows covering cancer medication history, oral anticancer adherence, antiemetics, infection risk, cytopenias, neuropathy, regimen verification, cycle timing, premedication, hazardous-drug handling, extravasation, infusion intake, port/catheter safety, and infusion reactions",
        "Cancer support, dispensing, benefits, authorization, adverse-event, and recall workflows covering immunotherapy events, targeted therapy interactions, hormone therapy adherence, oral oncology dispensing, cold-chain checks, Medicare chemotherapy coverage, prior authorization, chemotherapy adverse events, immune-related events, and drug/device recall notices",
    ]
    state["batch_123"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/oncology-pharmacy-chemotherapy-infusion-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_123"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 123 - Oncology pharmacy, chemotherapy support medications, infusion benefits, authorization, dispensing, adverse-event, and recall workflows"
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
- Added `catalog/oncology-pharmacy-chemotherapy-infusion-benefits-authorization-dispensing-adverse-event-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/oncology-pharmacy-chemotherapy-infusion-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md`.
- Added `use-cases/oncology-pharmacy-chemotherapy-infusion-benefits-authorization-dispensing-adverse-event-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Oncology pharmacy workflows need regimen, medication, side-effect, lab,
  infection-risk, cytopenia, neuropathy, and oncology/pharmacist review
  receipts.
- Chemotherapy workflows need regimen, cycle, premedication, hazardous-drug,
  extravasation, port/catheter, infusion-reaction, and urgent escalation
  receipts.
- Cancer support workflows need immunotherapy, targeted therapy, hormone
  therapy, interaction, adherence, REMS/Medication Guide, cold-chain, and
  dispensing receipts.
- Oncology adverse-event and recall workflows need FDA source, product/device,
  affected-patient match, severity, authorized-recipient, opt-out, and clinician
  review receipts.
- Oncology benefit and authorization workflows need payer/source, regimen,
  site-of-care, product, clinical evidence, financial-consent, and authorization
  receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NCI, CDC/NIOSH, FDA, DailyMed, RxNorm, MedlinePlus, CMS, Medicare,
  HealthCare.gov, HHS, Twilio, cloud resource, paid API, secret, browser,
  container, oncology EHR, infusion center system, chemotherapy compounding
  system, specialty pharmacy system, payer portal, authorization platform,
  hazardous-drug inventory system, device inventory system, messaging platform,
  or production oncology/pharmacy system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 123" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 123

Completed oncology pharmacy, chemotherapy support medications, infusion
benefits, authorization, dispensing, adverse-event, and recall workflow
research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/oncology-pharmacy-chemotherapy-infusion-benefits-authorization-dispensing-adverse-event-recall-worker-actions.md
```

New high-fit oncology pharmacy, chemotherapy, infusion benefits, authorization,
dispensing, adverse-event, and recall candidates:

- `oncologypharmacy.cancer_medication_history_packet`
- `oncologypharmacy.neutropenia_infection_risk_medication_packet`
- `chemotherapypharmacy.chemo_regimen_verification_packet`
- `chemotherapypharmacy.hazardous_drug_handling_receipt_packet`
- `chemotherapypharmacy.vesicant_extravasation_escalation_packet`
- `infusiononcology.infusion_reaction_management_packet`
- `cancersupport.immunotherapy_adverse_event_packet`
- `oncologydispensing.oral_oncology_dispense_packet`
- `oncologyauth.chemotherapy_prior_authorization_packet`
- `oncologyrecall.oncology_drug_device_recall_notice_packet`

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

    source_count = len(read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})["sources"])
    quarantine_count = len(read_json(ROOT / "catalog" / "quarantine.json", {"items": []})["items"])
    write_top_reports(actions)
    write_quarantine_report()
    write_batch_report()
    write_use_case_page()
    write_executive_summary(actions, quarantine_count, source_count)
    update_state(actions, quarantine_count, source_count)

    print(json.dumps({
        "batch": BATCH,
        "slice": SLICE,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "added_sources": added_sources,
        "added_quarantine": added_quarantine,
        "total_actions": len(actions),
        "total_sources": source_count,
        "total_quarantine": quarantine_count,
    }, indent=2))


if __name__ == "__main__":
    main()
