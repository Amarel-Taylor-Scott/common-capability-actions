#!/usr/bin/env python3
"""Append Batch 112 pharmacy clinical services, immunization, med-sync, adherence, benefits, authorization, and recall actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 112
SLICE = "pharmacy clinical services, immunizations, medication synchronization, adherence, benefits, prior authorization, and recall workflows"
NEXT_SLICE = "specialty pharmacy, infusion pharmacy, pharmacogenomics, home delivery, cold chain, benefits, authorization, and recall workflows"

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

ALLOWED_CATEGORIES = {
    "data_ingestion",
    "document_conversion",
    "document_decomposition",
    "structured_extraction",
    "web_extraction",
    "browser_automation",
    "api_connector",
    "data_validation",
    "context_verification",
    "context_freshness",
    "search_retrieval",
    "rag_ingestion",
    "embeddings_indexing",
    "compression_context_budgeting",
    "code_intelligence",
    "devops_sre",
    "security_compliance",
    "finance_accounting",
    "hr_payroll",
    "customer_support",
    "sales_marketing_ops",
    "logistics_trade_customs",
    "healthcare_admin",
    "legal_ops",
    "agent_memory_state",
    "agent_sandbox_environment",
    "benchmark_eval_harness",
    "workflow_orchestration",
    "notification_alerting",
    "human_approval_review",
}

SOURCES = [
    ("cdc.immunization_schedules", "CDC Immunization Schedules", "https://www.cdc.gov/vaccines/hcp/imz-schedules/index.html", "CDC", "Official CDC context for child/adolescent and adult immunization schedules."),
    ("cdc.vaccine_information_statements", "CDC Current Vaccine Information Statements", "https://www.cdc.gov/vaccines/hcp/current-vis/index.html", "CDC", "Official CDC context for current vaccine information statements."),
    ("cdc.vaccine_storage_handling_toolkit", "CDC Vaccine Storage And Handling Toolkit", "https://www.cdc.gov/vaccines/hcp/admin/storage/toolkit/storage-handling-toolkit.pdf", "CDC", "Official CDC storage and handling toolkit for vaccine cold-chain practices."),
    ("cdc.vaccines_for_children", "CDC Vaccines For Children Program", "https://www.cdc.gov/vaccines-for-children/", "CDC", "Official CDC context for VFC eligibility and program operations."),
    ("vaers.home", "VAERS", "https://vaers.hhs.gov/", "HHS / CDC / FDA", "Official VAERS adverse-event reporting system context."),
    ("fda.rems", "FDA Risk Evaluation And Mitigation Strategies", "https://www.accessdata.fda.gov/scripts/cder/rems/index.cfm", "FDA", "Official FDA REMS lookup and program context."),
    ("fda.drug_recalls", "FDA Drug Recalls", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls", "FDA", "Official FDA context for drug recalls."),
    ("fda.recalls_market_withdrawals_safety_alerts", "FDA Recalls, Market Withdrawals, And Safety Alerts", "https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts", "FDA", "Official FDA context for recall and safety-alert search."),
    ("fda.drug_shortages", "FDA Drug Shortages", "https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages", "FDA", "Official FDA drug shortage context and shortage database entry point."),
    ("fda.medication_guides", "FDA Medication Guides", "https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides", "FDA", "Official FDA context for Medication Guides."),
    ("fda.medwatch", "FDA MedWatch", "https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program", "FDA", "Official FDA adverse-event reporting context."),
    ("dailymed.labels", "DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "National Library of Medicine", "Official NLM DailyMed drug labeling source."),
    ("nlm.rxnorm", "RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/", "National Library of Medicine", "Official NLM RxNorm terminology context."),
    ("medlineplus.drug_information", "MedlinePlus Drug Information", "https://medlineplus.gov/druginformation.html", "National Library of Medicine", "Official MedlinePlus drug information resource."),
    ("cdc.medication_safety", "CDC Medication Safety Program", "https://www.cdc.gov/medication-safety/", "CDC", "Official CDC context for medication safety."),
    ("medicare.part_d", "Medicare Drug Coverage Part D", "https://www.medicare.gov/drug-coverage-part-d", "Medicare.gov", "Official Medicare context for Part D drug coverage."),
    ("medicare.extra_help_drug_costs", "Medicare Help With Drug Costs", "https://www.medicare.gov/basics/costs/help/drug-costs", "Medicare.gov", "Official Medicare context for Extra Help and drug costs."),
    ("medicaid.prescription_drugs", "Medicaid Prescription Drugs", "https://www.medicaid.gov/medicaid/prescription-drugs", "Centers for Medicare & Medicaid Services", "Official Medicaid.gov context for Medicaid prescription drugs."),
    ("healthcaregov.prior_authorization", "HealthCare.gov Prior Authorization", "https://www.healthcare.gov/glossary/prior-authorization/", "HealthCare.gov", "Official HealthCare.gov prior authorization glossary context."),
    ("healthcaregov.appeal_insurance_decision", "HealthCare.gov Appeal An Insurance Company Decision", "https://www.healthcare.gov/appeal-insurance-company-decision/", "HealthCare.gov", "Official HealthCare.gov appeal context."),
    ("hhs.hipaa_privacy_rule", "HHS HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Privacy Rule requirements."),
    ("hhs.hipaa_security_rule", "HHS HIPAA Security Rule", "https://www.hhs.gov/hipaa/for-professionals/security/index.html", "HHS Office for Civil Rights", "Official HHS context for HIPAA Security Rule safeguards."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant customer messaging and notifications."),
]

URLS = {source_id: url for source_id, _, url, _, _ in SOURCES}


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
        "deterministic_first_path": str(spec.get("det", "collect_pharmacy_clinical_immunization_medsync_adherence_benefit_authorization_or_recall_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_pharmacy_clinical_immunization_medsync_adherence_benefit_authorization_or_recall_decision_to_pharmacist_or_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "patient_medication_vaccine_sync_adherence_benefit_authorization_or_recall_scope_recorded",
            "clinical_pharmacist_privacy_financial_cold_chain_or_message_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + patient_medication_vaccine_sync_adherence_benefit_authorization_recall_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_pharmacy_clinical_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_pharmacy_clinical_immunization_medsync_adherence_benefit_authorization_or_recall_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_pharmacy_clinical_immunization_medsync_adherence_benefit_authorization_or_recall_action_without_source_scope_and_reviewer_receipts",
                "expose_patient_medication_vaccine_adherence_benefit_or_message_data_without_authorized_recipient_review",
                "treat_unreviewed_clinical_pharmacy_vaccine_benefit_authorization_or_recall_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "patient_medication_vaccine_sync_adherence_benefit_authorization_recall_ref",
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
    {"id": "pharmacyclinical.comprehensive_medication_review_packet", "name": "Comprehensive Medication Review Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.part_d", "dailymed.labels", "hhs.hipaa_privacy_rule"], "one": "Prepare comprehensive medication reviews with active list, indication/source scope, patient questions, pharmacist review, and receipt.", "problem": "Agents need medication-list and pharmacist-review receipts before summarizing broad medication therapy issues.", "receipts": ["patient_ref", "medication_list_ref", "review_scope", "pharmacist_review_status", "decision"]},
    {"id": "pharmacyclinical.medication_therapy_management_packet", "name": "Medication Therapy Management Packet", "cat": "healthcare_admin", "score": 50, "sources": ["medicare.part_d", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Route medication therapy management packets with medication problems, action plan scope, patient consent, and receipt.", "problem": "Agents need MTM and consent receipts before routing action plans or prescriber outreach.", "receipts": ["patient_ref", "mtm_ref", "action_plan_scope", "consent_status", "decision"]},
    {"id": "pharmacyclinical.chronic_disease_medication_followup_packet", "name": "Chronic Disease Medication Follow-Up Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cdc.medication_safety", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Coordinate chronic-medication follow-up with condition/medication scope, pharmacist notes, prescriber handoff, and receipt.", "problem": "Agents need chronic-medication and handoff receipts before routing follow-up tasks.", "receipts": ["patient_ref", "condition_ref", "medication_scope", "handoff_status", "decision"]},
    {"id": "pharmacyclinical.point_of_care_testing_referral_packet", "name": "Pharmacy Point Of Care Testing Referral Packet", "cat": "human_approval_review", "score": 48, "sources": ["cdc.medication_safety", "medicare.part_d", "hhs.hipaa_privacy_rule"], "one": "Prepare pharmacy point-of-care testing referrals with service scope, result caveat, provider handoff, and receipt.", "problem": "Agents need testing, caveat, and handoff receipts before routing pharmacy clinical-service results.", "receipts": ["patient_ref", "service_ref", "test_scope", "handoff_status", "decision"]},
    {"id": "pharmacyclinical.immunization_assessment_packet", "name": "Pharmacy Immunization Assessment Packet", "cat": "healthcare_admin", "score": 50, "sources": ["cdc.immunization_schedules", "cdc.vaccine_information_statements", "hhs.hipaa_privacy_rule"], "one": "Assess immunization needs with schedule/source scope, contraindication caveat, VIS status, pharmacist review, and receipt.", "problem": "Agents need schedule and VIS receipts before routing pharmacy immunization recommendations.", "receipts": ["patient_ref", "immunization_assessment_ref", "schedule_scope", "vis_status", "decision"]},
    {"id": "pharmacyclinical.rems_enrollment_verification_packet", "name": "REMS Enrollment Verification Packet", "cat": "legal_ops", "score": 50, "sources": ["fda.rems", "fda.medication_guides", "hhs.hipaa_privacy_rule"], "one": "Verify REMS requirements with drug/source scope, enrollment status, prescriber/pharmacist review, and receipt.", "problem": "Agents need REMS receipts before acting on restricted medication dispensing or counseling tasks.", "receipts": ["patient_ref", "drug_ref", "rems_scope", "enrollment_status", "decision"]},
    {"id": "immunization.adult_schedule_gap_packet", "name": "Adult Immunization Schedule Gap Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cdc.immunization_schedules", "cdc.vaccine_information_statements", "hhs.hipaa_privacy_rule"], "one": "Identify adult immunization gaps with schedule source, history caveat, consent, VIS boundary, and receipt.", "problem": "Agents need adult schedule and consent receipts before recommending vaccine follow-up.", "receipts": ["patient_ref", "schedule_ref", "gap_scope", "consent_status", "decision"]},
    {"id": "immunization.child_adolescent_schedule_gap_packet", "name": "Child Adolescent Immunization Schedule Gap Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cdc.immunization_schedules", "cdc.vaccines_for_children", "hhs.hipaa_privacy_rule"], "one": "Identify child/adolescent immunization gaps with schedule source, guardian consent, VFC caveat, and receipt.", "problem": "Agents need pediatric schedule, guardian, and VFC receipts before routing immunization reminders.", "receipts": ["patient_ref", "schedule_ref", "guardian_consent_status", "vfc_scope", "decision"]},
    {"id": "immunization.vis_delivery_consent_packet", "name": "VIS Delivery Consent Packet", "cat": "legal_ops", "score": 49, "sources": ["cdc.vaccine_information_statements", "cdc.immunization_schedules", "hhs.hipaa_privacy_rule"], "one": "Track vaccine information statement delivery and consent with vaccine/source scope, recipient, timestamp, and receipt.", "problem": "Agents need VIS and consent receipts before documenting or scheduling vaccination.", "receipts": ["patient_ref", "vaccine_ref", "vis_delivery_status", "consent_status", "decision"]},
    {"id": "immunization.vfc_eligibility_packet", "name": "VFC Eligibility Packet", "cat": "finance_accounting", "score": 48, "sources": ["cdc.vaccines_for_children", "cdc.immunization_schedules", "hhs.hipaa_privacy_rule"], "one": "Prepare VFC eligibility packets with age/coverage/source scope, guardian consent, vaccine plan, and receipt.", "problem": "Agents need eligibility and guardian receipts before routing pediatric vaccine cost-support workflows.", "receipts": ["patient_ref", "vfc_ref", "eligibility_scope", "guardian_consent_status", "decision"]},
    {"id": "immunization.vaccine_storage_handling_packet", "name": "Vaccine Storage Handling Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["cdc.vaccine_storage_handling_toolkit", "cdc.vaccines_for_children", "hhs.hipaa_security_rule"], "one": "Track vaccine storage and handling with product/source scope, temperature excursion status, quarantine decision, and receipt.", "problem": "Agents need cold-chain and quarantine receipts before releasing, wasting, or escalating vaccine inventory.", "receipts": ["inventory_ref", "vaccine_ref", "temperature_scope", "quarantine_status", "decision"]},
    {"id": "immunization.vaers_adverse_event_packet", "name": "VAERS Adverse Event Packet", "cat": "human_approval_review", "score": 50, "sources": ["vaers.home", "cdc.vaccine_information_statements", "fda.medwatch"], "one": "Route vaccine adverse-event packets with vaccine/source scope, severity caveat, reporting context, and clinician review receipt.", "problem": "Agents need adverse-event and review receipts before routing VAERS or clinical follow-up tasks.", "receipts": ["patient_ref", "vaccine_ref", "adverse_event_scope", "review_status", "decision"]},
    {"id": "medsync.medication_synchronization_enrollment_packet", "name": "Medication Synchronization Enrollment Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.part_d", "medlineplus.drug_information", "hhs.hipaa_privacy_rule"], "one": "Enroll patients in medication synchronization with medication list, refill dates, consent, payer caveat, and receipt.", "problem": "Agents need med-sync enrollment receipts before aligning refill schedules.", "receipts": ["patient_ref", "medsync_ref", "medication_list_scope", "consent_status", "decision"]},
    {"id": "medsync.refill_alignment_packet", "name": "Refill Alignment Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["medicare.part_d", "fda.drug_shortages", "hhs.hipaa_privacy_rule"], "one": "Align refill dates with medication/source scope, days-supply caveat, shortage check, patient consent, and receipt.", "problem": "Agents need refill, shortage, and consent receipts before changing pickup or delivery plans.", "receipts": ["patient_ref", "refill_ref", "alignment_scope", "shortage_status", "decision"]},
    {"id": "medsync.short_fill_bridge_packet", "name": "Short Fill Bridge Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.part_d", "medicaid.prescription_drugs", "healthcaregov.prior_authorization"], "one": "Prepare short-fill bridge packets with medication, payer, days-supply, cost caveat, authorization status, and receipt.", "problem": "Agents need payer and days-supply receipts before routing short-fill or synchronization bridge requests.", "receipts": ["patient_ref", "medication_ref", "days_supply_scope", "coverage_status", "decision"]},
    {"id": "medsync.pickup_delivery_coordination_packet", "name": "Pickup Delivery Coordination Packet", "cat": "notification_alerting", "score": 48, "sources": ["twilio.messaging_compliance", "hhs.hipaa_privacy_rule", "medicare.part_d"], "one": "Coordinate pickup or delivery with prescription scope, authorized recipient, no-sensitive-content message, opt-out, and receipt.", "problem": "Agents need recipient and messaging receipts before contacting patients about pharmacy pickup or delivery.", "receipts": ["patient_ref", "prescription_ref", "authorized_recipient", "message_status", "decision"]},
    {"id": "adherence.proportion_days_covered_review_packet", "name": "Proportion Days Covered Review Packet", "cat": "data_validation", "score": 49, "sources": ["medicare.part_d", "cdc.medication_safety", "hhs.hipaa_privacy_rule"], "one": "Review adherence using days-covered evidence with medication scope, refill history caveat, pharmacist review, and receipt.", "problem": "Agents need adherence-measure and refill-history receipts before routing adherence interventions.", "receipts": ["patient_ref", "medication_ref", "pdc_scope", "review_status", "decision"]},
    {"id": "adherence.barrier_intervention_packet", "name": "Adherence Barrier Intervention Packet", "cat": "human_approval_review", "score": 49, "sources": ["cdc.medication_safety", "medlineplus.drug_information", "twilio.messaging_compliance"], "one": "Route adherence-barrier interventions with patient-stated barrier, message boundary, pharmacist review, and receipt.", "problem": "Agents need barrier and review receipts before messaging adherence interventions or prescriber handoffs.", "receipts": ["patient_ref", "barrier_ref", "intervention_scope", "message_status", "decision"]},
    {"id": "adherence.nonadherence_risk_escalation_packet", "name": "Nonadherence Risk Escalation Packet", "cat": "human_approval_review", "score": 49, "sources": ["cdc.medication_safety", "medicare.part_d", "hhs.hipaa_privacy_rule"], "one": "Escalate nonadherence risk with medication criticality, refill evidence, pharmacist/prescriber routing, and receipt.", "problem": "Agents need risk and routing receipts before escalating nonadherence concerns.", "receipts": ["patient_ref", "medication_ref", "risk_scope", "routing_status", "decision"]},
    {"id": "pharmacybenefits.part_d_coverage_review_packet", "name": "Part D Coverage Review Packet", "cat": "finance_accounting", "score": 49, "sources": ["medicare.part_d", "medicare.extra_help_drug_costs", "dailymed.labels"], "one": "Review Medicare Part D coverage context with drug/source scope, plan caveat, cost-support status, and receipt.", "problem": "Agents need Part D and cost-support receipts before explaining coverage or routing pharmacy benefit actions.", "receipts": ["patient_ref", "coverage_ref", "drug_scope", "cost_support_status", "decision"]},
    {"id": "pharmacybenefits.extra_help_lis_packet", "name": "Extra Help LIS Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicare.extra_help_drug_costs", "medicare.part_d", "hhs.hipaa_privacy_rule"], "one": "Prepare Extra Help/LIS packets with eligibility/source scope, cost caveat, consent, and receipt.", "problem": "Agents need benefit and consent receipts before routing Medicare drug-cost assistance tasks.", "receipts": ["patient_ref", "benefit_ref", "eligibility_scope", "consent_status", "decision"]},
    {"id": "pharmacybenefits.medicaid_formulary_packet", "name": "Medicaid Formulary Packet", "cat": "finance_accounting", "score": 48, "sources": ["medicaid.prescription_drugs", "healthcaregov.prior_authorization", "medlineplus.drug_information"], "one": "Prepare Medicaid formulary packets with drug/source scope, state-plan caveat, prior-auth status, and receipt.", "problem": "Agents need Medicaid and prior-authorization receipts before explaining drug coverage or alternatives.", "receipts": ["patient_ref", "payer_ref", "drug_scope", "priorauth_status", "decision"]},
    {"id": "pharmacyauth.step_therapy_exception_packet", "name": "Step Therapy Exception Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "healthcaregov.appeal_insurance_decision", "dailymed.labels"], "one": "Prepare step-therapy exception packets with drug/source scope, prior therapy evidence, appeal caveat, and receipt.", "problem": "Agents need exception and evidence receipts before routing pharmacy benefit exception requests.", "receipts": ["patient_ref", "authorization_ref", "drug_scope", "evidence_status", "decision"]},
    {"id": "pharmacyauth.prior_authorization_renewal_packet", "name": "Pharmacy Prior Authorization Renewal Packet", "cat": "finance_accounting", "score": 49, "sources": ["healthcaregov.prior_authorization", "medicare.part_d", "medicaid.prescription_drugs"], "one": "Prepare pharmacy prior-authorization renewal packets with medication, coverage, due date, evidence scope, and receipt.", "problem": "Agents need payer and due-date receipts before tracking or renewing pharmacy prior authorizations.", "receipts": ["patient_ref", "authorization_ref", "renewal_due_at", "evidence_status", "decision"]},
    {"id": "pharmacyrecall.drug_recall_patient_notice_packet", "name": "Drug Recall Patient Notice Packet", "cat": "notification_alerting", "score": 50, "sources": ["fda.drug_recalls", "fda.recalls_market_withdrawals_safety_alerts", "twilio.messaging_compliance"], "one": "Prepare drug-recall patient notices with product/source scope, patient fill match, authorized message, pharmacist review, and receipt.", "problem": "Agents need FDA recall and recipient receipts before notifying patients about drug recalls.", "receipts": ["patient_ref", "product_ref", "recall_scope", "message_status", "decision"]},
]

QUARANTINE = [
    {"item": "Pharmacy clinical review, MTM, chronic-medication follow-up, point-of-care testing, immunization assessment, or REMS verification completed without medication/source scope, patient consent, pharmacist review, REMS or clinical boundary, and receipt", "url": URLS["fda.rems"], "reason": "Pharmacy clinical services can affect medication safety, restricted dispensing, test interpretation, immunization decisions, and prescriber handoffs.", "risk": "unsafe", "safe_alternative": "Use comprehensive medication review, MTM, chronic medication follow-up, point-of-care testing referral, immunization assessment, and REMS verification packets."},
    {"item": "Adult, child, adolescent, VFC, VIS, vaccine storage, or adverse-event workflow completed without schedule/source handle, consent or guardian consent, cold-chain boundary, adverse-event caveat, and receipt", "url": URLS["cdc.immunization_schedules"], "reason": "Immunization workflows need schedule, consent, VIS, eligibility, storage, handling, and adverse-event boundaries.", "risk": "privacy", "safe_alternative": "Use adult schedule gap, child/adolescent schedule gap, VIS delivery consent, VFC eligibility, vaccine storage handling, and VAERS adverse-event packets."},
    {"item": "Medication synchronization, refill alignment, short-fill bridge, pickup, delivery, or adherence workflow completed without medication list, coverage/days-supply context, patient consent, authorized recipient, no-sensitive-content message boundary, and receipt", "url": URLS["medicare.part_d"], "reason": "Medication sync and adherence workflows can alter refill timing, coverage, patient outreach, cost, pickup, delivery, and prescriber handoffs.", "risk": "financial", "safe_alternative": "Use med-sync enrollment, refill alignment, short-fill bridge, pickup/delivery coordination, PDC review, adherence barrier, and nonadherence escalation packets."},
    {"item": "Part D, Extra Help/LIS, Medicaid formulary, step-therapy exception, or prior-authorization renewal workflow completed without payer/source context, drug scope, evidence, financial consent, appeal caveat, and receipt", "url": URLS["healthcaregov.prior_authorization"], "reason": "Pharmacy benefits and authorization workflows vary by plan, drug, payer, formulary, exception criteria, and appeal rights.", "risk": "financial", "safe_alternative": "Use Part D coverage review, Extra Help/LIS, Medicaid formulary, step-therapy exception, and pharmacy prior-authorization renewal packets."},
    {"item": "Drug recall, shortage, safety alert, adverse-event, or patient notice completed without FDA/source context, product/fill match, pharmacist review, authorized recipient, opt-out, no-sensitive-content boundary, and receipt", "url": URLS["fda.drug_recalls"], "reason": "Recall and safety-alert messaging can create patient-safety risk or privacy leakage when product, fill, and recipient scopes are unverified.", "risk": "unsafe", "safe_alternative": "Use drug recall patient notice and adverse-event packets with FDA source and pharmacist review receipts."},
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
    marker = "## Batch 112 - Pharmacy clinical services, immunizations, medication synchronization, adherence, benefits, authorization, and recall workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for CDC immunization schedules, VIS, vaccine storage/handling, VFC, VAERS, FDA REMS, drug recalls, shortage, medication guide, MedWatch, DailyMed, RxNorm, MedlinePlus drug information, CDC medication safety, Medicare Part D and Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization and appeals, HHS HIPAA, NIST privacy, and Twilio messaging contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["pharmacy clinical review MTM REMS and point-of-care workflow", "immunization schedule VIS VFC storage and VAERS workflow", "medication synchronization refill alignment pickup and delivery workflow", "adherence PDC barrier intervention and nonadherence escalation workflow", "pharmacy benefits step-therapy authorization renewal and recall workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["pharmacy MTM packet endpoint", "immunization schedule gap endpoint", "med-sync refill alignment endpoint", "adherence PDC review endpoint", "drug recall patient notice endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["pharmacy medication review worker", "immunization cold-chain reconciliation worker", "med-sync refill queue worker", "adherence intervention worker", "drug recall notice worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["pharmacy medication review summarizer", "immunization schedule gap reviewer", "REMS boundary reviewer", "adherence barrier reviewer", "pharmacy benefit authorization reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["pharmacy MTM MCP tool", "immunization VIS MCP tool", "med-sync MCP tool", "adherence intervention MCP tool", "drug recall notice MCP tool"])
    write_json(ROOT / "catalog" / "pharmacy-clinical-services-immunizations-medication-synchronization-adherence-benefits-authorization-recall-patterns.json", {"schema": "common-capability-actions.pharmacy_clinical_services_immunizations_medication_synchronization_adherence_benefits_authorization_recall_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "pharmacy-clinical-services-immunizations-medication-synchronization-adherence-benefits-authorization-recall-worker-actions.md").write_text(f"""# Pharmacy Clinical Services, Immunizations, Medication Synchronization, Adherence, Benefits, Authorization, And Recall Worker Actions

Batch 112 completed: `{NOW}`

This slice adds pharmacy clinical service reviews, medication therapy
management, chronic medication follow-up, point-of-care testing referral,
immunization assessment, REMS verification, adult and child/adolescent schedule
gap packets, VIS delivery consent, VFC eligibility, vaccine storage/handling,
VAERS adverse-event routing, medication synchronization enrollment, refill
alignment, short-fill bridge, pickup/delivery coordination, adherence PDC
review, adherence barrier intervention, nonadherence escalation, Part D
coverage review, Extra Help/LIS, Medicaid formulary review, step-therapy
exception, pharmacy prior-authorization renewal, and drug recall patient-notice
workflows.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Pharmacy clinical workflows need medication-list, indication, REMS,
  pharmacist-review, prescriber-handoff, consent, and counseling receipts.
- Immunization workflows need schedule, VIS, guardian consent, VFC,
  cold-chain, quarantine, adverse-event, and reporting-context receipts.
- Medication synchronization workflows need days-supply, refill-date, shortage,
  payer, patient-consent, pickup/delivery, and message-boundary receipts.
- Adherence workflows need days-covered, refill-history, barrier,
  nonadherence-risk, pharmacist-review, and prescriber-routing receipts.
- Benefit, authorization, exception, and recall workflows need payer/source,
  drug/product, evidence, appeal, fill-match, authorized-recipient, opt-out, and
  pharmacist-review receipts.

## Honest Gaps

- No package was installed and no CDC, VAERS, FDA, DailyMed, RxNorm,
  MedlinePlus, Medicare, Medicaid, HealthCare.gov, HHS, NIST, Twilio, cloud
  resource, paid API, secret, browser, container, pharmacy system, EHR,
  e-prescribing network, payer portal, authorization platform, vaccine
  registry, messaging platform, or production pharmacy system was executed or
  called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any pharmacy, immunization, med-sync,
  adherence, benefit, authorization, messaging, recall, or production care
  integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "pharmacy-clinical-services-immunizations-medication-synchronization-adherence-benefits-authorization-recall.md"
    marker = "## Batch 112 Expansion"
    text = path.read_text() if path.exists() else "# Pharmacy Clinical Services / Immunizations / Medication Sync / Adherence / Benefits / Authorization / Recall Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Pharmacy clinical services: comprehensive medication review, MTM, chronic
  medication follow-up, point-of-care testing referral, immunization
  assessment, and REMS verification.
- Immunizations: adult and pediatric schedule gaps, VIS delivery, VFC
  eligibility, storage/handling, and VAERS adverse-event routing.
- Medication synchronization: enrollment, refill alignment, short-fill bridge,
  pickup/delivery coordination, and shortage-aware sync.
- Adherence: PDC review, barrier interventions, and nonadherence escalation.
- Benefits and recall: Part D, Extra Help/LIS, Medicaid formulary,
  step-therapy exceptions, prior-authorization renewal, and drug recall notices.

Representative Batch 112 action IDs:

{action_ids}

Primary Batch 112 report:

```text
/home/username/code_projects/common-capability-actions/reports/pharmacy-clinical-services-immunizations-medication-synchronization-adherence-benefits-authorization-recall-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: one hundred twelve bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 112 added pharmacy clinical services, immunizations, medication
synchronization, adherence, benefits, prior authorization, and recall workflow
actions. High-fit additions include comprehensive medication review, MTM,
chronic medication follow-up, point-of-care testing referral, immunization
assessment, REMS verification, adult and pediatric schedule gaps, VIS delivery,
VFC eligibility, vaccine storage/handling, VAERS adverse-event routing, med-sync
enrollment, refill alignment, short-fill bridge, pickup/delivery coordination,
PDC adherence review, adherence barrier intervention, nonadherence escalation,
Part D coverage review, Extra Help/LIS, Medicaid formulary, step-therapy
exception, prior-authorization renewal, and drug recall notices.

Strategic finding:

Teleon should treat pharmacy clinical work as medication-list, vaccine schedule,
VIS, REMS, cold-chain, adherence, refill, payer, authorization, recall,
authorized-recipient, and pharmacist-review receipt work. Agents need patient,
medication, vaccine, inventory, refill, adherence, benefit, authorization,
product, source, review, and message receipts before summarizing, messaging,
dispensing, aligning refills, escalating adherence risk, authorizing, or closing
these workflows.

No packages were installed. No CDC, VAERS, FDA, DailyMed, RxNorm, MedlinePlus,
Medicare, Medicaid, HealthCare.gov, HHS, NIST, Twilio, cloud, paid API, secret,
browser, container, pharmacy system, EHR, e-prescribing network, payer portal,
authorization platform, vaccine registry, messaging platform, or production
pharmacy system was used by this batch.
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
        "CDC immunization schedules, VIS, storage/handling, VFC, VAERS, FDA REMS/recalls/shortages/Medication Guides/MedWatch, DailyMed, RxNorm, MedlinePlus drug information, CDC medication safety, Medicare Part D/Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization/appeals, HHS HIPAA, NIST, and Twilio sources",
        "Pharmacy clinical workflows covering comprehensive medication review, MTM, chronic medication follow-up, point-of-care testing referral, immunization assessment, and REMS verification",
        "Immunization, medication synchronization, adherence, benefits, authorization, and recall workflows covering schedule gaps, VIS, VFC, storage, VAERS, refill alignment, short fills, pickup/delivery, PDC, adherence barriers, Part D, LIS, Medicaid formulary, step therapy, prior authorization renewal, and drug recall notices",
    ]
    state["batch_112"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/pharmacy-clinical-services-immunizations-medication-synchronization-adherence-benefits-authorization-recall-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_112"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 112 - Pharmacy clinical services, immunizations, medication synchronization, adherence, benefits, authorization, and recall workflows"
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
- Added `catalog/pharmacy-clinical-services-immunizations-medication-synchronization-adherence-benefits-authorization-recall-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/pharmacy-clinical-services-immunizations-medication-synchronization-adherence-benefits-authorization-recall-worker-actions.md`.
- Added `use-cases/pharmacy-clinical-services-immunizations-medication-synchronization-adherence-benefits-authorization-recall.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Pharmacy clinical workflows need medication-list, indication, REMS,
  pharmacist-review, prescriber-handoff, consent, and counseling receipts.
- Immunization workflows need schedule, VIS, guardian consent, VFC,
  cold-chain, quarantine, adverse-event, and reporting-context receipts.
- Medication synchronization workflows need days-supply, refill-date, shortage,
  payer, patient-consent, pickup/delivery, and message-boundary receipts.
- Adherence workflows need days-covered, refill-history, barrier,
  nonadherence-risk, pharmacist-review, and prescriber-routing receipts.
- Benefit, authorization, exception, and recall workflows need payer/source,
  drug/product, evidence, appeal, fill-match, authorized-recipient, opt-out, and
  pharmacist-review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No CDC, VAERS, FDA, DailyMed, RxNorm, MedlinePlus, Medicare, Medicaid,
  HealthCare.gov, HHS, NIST, Twilio, cloud resource, paid API, secret, browser,
  container, pharmacy system, EHR, e-prescribing network, payer portal,
  authorization platform, vaccine registry, messaging platform, or production
  pharmacy system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 112" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 112

Completed pharmacy clinical services, immunizations, medication
synchronization, adherence, benefits, authorization, and recall workflow
research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/pharmacy-clinical-services-immunizations-medication-synchronization-adherence-benefits-authorization-recall-worker-actions.md
```

New high-fit pharmacy clinical, immunization, med-sync, adherence, benefits,
authorization, and recall candidates:

- `pharmacyclinical.comprehensive_medication_review_packet`
- `pharmacyclinical.medication_therapy_management_packet`
- `pharmacyclinical.immunization_assessment_packet`
- `pharmacyclinical.rems_enrollment_verification_packet`
- `immunization.vaccine_storage_handling_packet`
- `immunization.vaers_adverse_event_packet`
- `medsync.medication_synchronization_enrollment_packet`
- `adherence.proportion_days_covered_review_packet`
- `pharmacyauth.prior_authorization_renewal_packet`
- `pharmacyrecall.drug_recall_patient_notice_packet`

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
