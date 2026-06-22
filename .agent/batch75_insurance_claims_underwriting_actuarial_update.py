#!/usr/bin/env python3
"""Append Batch 75 insurance claims, underwriting, actuarial, benefits, reinsurance, risk pooling, and broker actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T04:47:11Z"
BATCH = 75
SLICE = "insurance claims, underwriting, actuarial, benefits administration, reinsurance, risk pooling, and broker operations workflows"
NEXT_SLICE = "environmental, climate risk, carbon accounting, sustainability reporting, water, waste, and ESG operations workflows"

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
    "data_ingestion", "document_conversion", "document_decomposition", "structured_extraction", "web_extraction",
    "browser_automation", "api_connector", "data_validation", "context_verification", "context_freshness",
    "search_retrieval", "rag_ingestion", "embeddings_indexing", "compression_context_budgeting", "code_intelligence",
    "devops_sre", "security_compliance", "finance_accounting", "hr_payroll", "customer_support",
    "sales_marketing_ops", "logistics_trade_customs", "healthcare_admin", "legal_ops", "agent_memory_state",
    "agent_sandbox_environment", "benchmark_eval_harness", "workflow_orchestration", "notification_alerting",
    "human_approval_review",
}

SOURCES = [
    ("acord.standards", "ACORD Standards", "https://www.acord.org/standards", "ACORD", "Official ACORD context for insurance data standards, forms, XML, messaging, policy, claims, and broker/carrier data exchange."),
    ("naic.risk_based_capital", "NAIC Risk-Based Capital", "https://content.naic.org/cipr-topics/risk-based-capital", "NAIC", "Official NAIC context for risk-based capital, solvency monitoring, insurance company capital requirements, and risk categories."),
    ("naic.market_conduct", "NAIC Market Conduct Annual Statement", "https://content.naic.org/industry/market-conduct-annual-statement", "NAIC", "Official NAIC context for market conduct reporting, complaints, claims, underwriting, and producer oversight indicators."),
    ("naic.fraud", "NAIC Insurance Fraud", "https://content.naic.org/insurance-topics/insurance-fraud", "NAIC", "Official NAIC context for insurance fraud, suspicious claims, fraud reporting, and consumer protection concerns."),
    ("naic.orsa", "NAIC Own Risk and Solvency Assessment", "https://content.naic.org/cipr-topics/own-risk-and-solvency-assessment-orsa", "NAIC", "Official NAIC context for ORSA, enterprise risk management, solvency assessment, and insurer risk reporting."),
    ("nipr.licensing_center", "NIPR Licensing Center", "https://nipr.com/licensing-center", "NIPR", "Official NIPR context for producer licensing, appointments, license status, renewals, and insurance producer workflows."),
    ("serff.filing_access", "SERFF Filing Access", "https://www.serff.com/", "NAIC SERFF", "Official SERFF context for insurance product rate/form filing, regulator review, and filing access workflows."),
    ("hl7.fhir.claim", "HL7 FHIR Claim", "https://hl7.org/fhir/claim.html", "HL7", "Official FHIR context for claim resources, claim items, diagnoses, procedures, coverage, providers, and adjudication requests."),
    ("hl7.fhir.explanation_of_benefit", "HL7 FHIR ExplanationOfBenefit", "https://hl7.org/fhir/explanationofbenefit.html", "HL7", "Official FHIR context for ExplanationOfBenefit resources, adjudication results, payment, benefit balances, and claim outcomes."),
    ("hl7.fhir.coverage", "HL7 FHIR Coverage", "https://hl7.org/fhir/coverage.html", "HL7", "Official FHIR context for insurance coverage, policyholder, beneficiary, payor, class, cost-to-beneficiary, and eligibility data."),
    ("cms.admin_simplification", "CMS Administrative Simplification", "https://www.cms.gov/priorities/key-initiatives/burden-reduction/administrative-simplification", "CMS", "Official CMS context for HIPAA administrative simplification, healthcare transaction standards, operating rules, and claims/payment workflows."),
    ("cms.appeals_grievances", "CMS Appeals and Grievances", "https://www.cms.gov/medicare/appeals-grievances", "CMS", "Official CMS context for Medicare appeals, grievances, timelines, rights, review levels, and plan/member dispute workflows."),
    ("cms.hcpcs", "CMS HCPCS", "https://www.cms.gov/medicare/coding-billing/healthcare-common-procedure-system", "CMS", "Official CMS context for HCPCS coding, healthcare billing, procedure codes, and claim coding support."),
    ("dol.erisa", "DOL ERISA", "https://www.dol.gov/general/topic/health-plans/erisa", "U.S. Department of Labor", "Official DOL context for ERISA, employee benefit plans, fiduciary responsibilities, plan documents, reporting, and participant rights."),
    ("dol.cobra", "DOL COBRA", "https://www.dol.gov/general/topic/health-plans/cobra", "U.S. Department of Labor", "Official DOL context for COBRA continuation coverage, qualifying events, notices, election periods, and plan administration."),
    ("healthcare.gov.appeals", "HealthCare.gov Appeals", "https://www.healthcare.gov/marketplace-appeals/", "HealthCare.gov", "Official HealthCare.gov context for marketplace appeals, eligibility decisions, coverage disputes, and consumer appeal workflows."),
    ("fema.nfip", "FEMA National Flood Insurance Program", "https://www.fema.gov/flood-insurance", "FEMA", "Official FEMA context for flood insurance, NFIP, flood-risk insurance, policyholders, claims, and mitigation."),
    ("fema.disaster_declarations", "OpenFEMA Disaster Declarations Summaries", "https://www.fema.gov/openfema-data-page/disaster-declarations-summaries-v2", "FEMA", "Official OpenFEMA context for disaster declaration data, incident type, designated areas, declaration dates, and federal disaster identifiers."),
    ("usgs.earthquake_api", "USGS Earthquake API", "https://earthquake.usgs.gov/fdsnws/event/1/", "USGS", "Official USGS context for earthquake event API, magnitude, location, time windows, catalogs, and hazard-event evidence."),
    ("noaa.storm_events", "NOAA Storm Events Database", "https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ncdc:C00773", "NOAA NCEI", "Official NOAA context for storm events, weather hazards, injuries, fatalities, property/crop damage, and event-source evidence."),
    ("ifrs.insurance_contracts_17", "IFRS 17 Insurance Contracts", "https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/", "IFRS Foundation", "Official IFRS context for insurance contracts, measurement, liability for remaining coverage, incurred claims, and financial reporting."),
    ("iais.icp", "IAIS Insurance Core Principles", "https://www.iaisweb.org/activities-topics/standard-setting/insurance-core-principles/", "IAIS", "Official IAIS context for insurance supervision, solvency, risk management, market conduct, reinsurance, and governance principles."),
    ("cms.medicare_secondary_payer", "CMS Medicare Secondary Payer", "https://www.cms.gov/medicare/coordination-benefits-recovery/overview/medicare-secondary-payer", "CMS", "Official CMS context for Medicare Secondary Payer coordination, recovery, payer responsibility, and benefits coordination."),
    ("x12.claims_payments", "X12 Health Care Claim and Payment Standards", "https://x12.org/products", "X12", "Official X12 product context for healthcare EDI transaction standards including claims, remittance, eligibility, prior authorization, and related transactions."),
    ("statebasedsystems.license_manager", "State Based Systems", "https://www.statebasedsystems.com/", "NAIC State Based Systems", "Official SBS context for insurance license management, company appointments, regulatory filings, and state insurance department operations."),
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
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_insurance_claims_underwriting_benefits_reinsurance_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_insurance_claim_underwriting_benefit_reinsurance_broker_or_actuarial_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "policy_claim_benefit_or_risk_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + policy_claim_member_broker_treaty_or_risk_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_insurance_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_insurance_claim_underwriting_benefit_reinsurance_or_broker_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "bind_adjust_pay_deny_rate_cede_or_place_insurance_without_source_policy_and_approval_receipts",
                "expose_policyholder_claimant_member_health_loss_or_broker_data_without_privacy_scope_and_authorized_recipient_review",
                "treat_unreviewed_claim_underwriting_actuarial_benefit_or_reinsurance_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "policy_claim_member_broker_treaty_or_risk_ref", "policy_ref", "review_status", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "insurance.policy_change_endorsement_review_packet", "name": "Policy Change Endorsement Review Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["acord.standards", "serff.filing_access"], "one": "Review policy endorsements with insured, policy term, coverage/limit/deductible changes, premium impact, filed-form authority, effective date, and approval.", "problem": "Agents need endorsement receipts before changing policy terms or notifying insureds.", "receipts": ["policy_ref", "endorsement_ref", "effective_date", "premium_delta", "decision"], "forbidden": ["issue_endorsement_without_policy_form_effective_date_and_approval_receipts", "hide_coverage_limit_or_deductible_change", "apply_unfiled_or_unapproved_form"]},
    {"id": "insurance.renewal_nonrenewal_notice_packet", "name": "Renewal Nonrenewal Notice Packet", "cat": "legal_ops", "score": 49, "sources": ["acord.standards", "naic.market_conduct"], "one": "Prepare renewal, conditional renewal, or nonrenewal evidence with policy, jurisdiction, notice reason, delivery window, underwriting rationale, and reviewer decision.", "problem": "Agents need notice receipts before changing renewal status or sending policyholder communications.", "receipts": ["policy_ref", "notice_type", "notice_deadline", "reason_code", "decision"], "forbidden": ["send_renewal_or_nonrenewal_notice_without_deadline_reason_and_review_receipts", "hide_jurisdiction_or_delivery_caveat", "discriminate_or_use_unapproved_underwriting_reason"]},
    {"id": "insurance.premium_audit_exposure_packet", "name": "Premium Audit Exposure Packet", "cat": "finance_accounting", "score": 48, "sources": ["acord.standards", "naic.market_conduct"], "one": "Assemble premium-audit evidence with classification, payroll/sales/exposure basis, policy term, audit period, prior estimates, variance, dispute route, and invoice decision.", "problem": "Agents need premium-audit receipts before billing additional premium or issuing return premium.", "receipts": ["policy_ref", "audit_period", "exposure_basis", "premium_delta", "decision"], "forbidden": ["bill_audit_premium_without_exposure_and_classification_receipts", "hide_dispute_or_refund_status", "reuse_prior_estimate_as_actual_without_evidence"]},
    {"id": "insurance.certificate_of_insurance_issue_packet", "name": "Certificate Of Insurance Issue Packet", "cat": "data_validation", "score": 48, "sources": ["acord.standards", "nipr.licensing_center"], "one": "Validate certificate requests with insured, policy, limits, holder, endorsements, producer authority, expiration, disclaimer, delivery, and audit trail.", "problem": "Agents need COI receipts before issuing evidence of insurance to third parties.", "receipts": ["insured_ref", "certificate_ref", "holder_ref", "coverage_limit_status", "decision"], "forbidden": ["issue_coi_without_active_policy_producer_and_limit_receipts", "alter_coverage_representation_without_endorsement", "hide_expiration_or_disclaimer"]},
    {"id": "claims.fnol_triage_severity_packet", "name": "FNOL Triage Severity Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["acord.standards", "naic.market_conduct"], "one": "Triage first notice of loss with policy, claimant, loss date, cause, severity, injuries, jurisdiction, coverage flags, assignment, and acknowledgement.", "problem": "Agents need FNOL triage receipts before routing claims or setting customer expectations.", "receipts": ["claim_ref", "policy_ref", "loss_date", "severity", "decision"], "forbidden": ["route_claim_without_policy_loss_and_acknowledgement_receipts", "hide_injury_or_urgent_contact_flag", "deny_coverage_from_fnol_triage_only"]},
    {"id": "claims.litigation_hold_claim_file_packet", "name": "Litigation Hold Claim File Packet", "cat": "legal_ops", "score": 49, "sources": ["naic.market_conduct", "acord.standards"], "one": "Apply claim-file litigation hold with claimant, matter, documents, communications, adjuster notes, retention scope, custodian, and legal review.", "problem": "Agents need litigation-hold receipts before altering, exporting, or summarizing sensitive claim files.", "receipts": ["claim_ref", "matter_ref", "custodian_count", "hold_status", "decision"], "forbidden": ["delete_or_alter_claim_file_under_hold", "share_privileged_claim_notes_without_review", "hide_hold_scope_or_custodian_gap"]},
    {"id": "claims.salvage_recovery_title_packet", "name": "Salvage Recovery Title Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["acord.standards", "naic.market_conduct"], "one": "Manage salvage recovery with total-loss status, asset title, lienholder, valuation, storage fees, auction/recovery route, proceeds, and approval.", "problem": "Agents need salvage receipts before disposing assets or booking recovery value.", "receipts": ["claim_ref", "asset_ref", "title_status", "recovery_estimate", "decision"], "forbidden": ["dispose_salvage_without_title_lien_and_claim_receipts", "hide_storage_or_recovery_fee", "book_recovery_without_proceeds_or_estimate_caveat"]},
    {"id": "claims.healthcare_837_claim_validation_packet", "name": "Healthcare 837 Claim Validation Packet", "cat": "data_validation", "score": 50, "sources": ["hl7.fhir.claim", "cms.admin_simplification", "x12.claims_payments", "cms.hcpcs"], "one": "Validate healthcare claim submissions with member, coverage, provider, diagnoses, procedures, HCPCS/CPT, service dates, prior auth, coordination, and errors.", "problem": "Agents need claim-validation receipts before submitting, correcting, or adjudication-routing health claims.", "receipts": ["claim_ref", "member_ref", "provider_ref", "validation_error_count", "decision"], "forbidden": ["submit_health_claim_without_member_provider_code_and_coverage_receipts", "invent_diagnosis_or_procedure_context", "expose_phi_without_authorized_scope"]},
    {"id": "claims.healthcare_835_remittance_reconciliation_packet", "name": "Healthcare 835 Remittance Reconciliation Packet", "cat": "finance_accounting", "score": 49, "sources": ["hl7.fhir.explanation_of_benefit", "cms.admin_simplification", "x12.claims_payments"], "one": "Reconcile remittance and EOB data with claim, payment, adjustments, denial codes, patient responsibility, payment date, ERA/EOB source, and posting decision.", "problem": "Agents need remittance receipts before posting payments, billing members, or appealing denials.", "receipts": ["claim_ref", "remittance_ref", "payment_amount", "adjustment_count", "decision"], "forbidden": ["post_or_bill_from_remittance_without_eob_payment_and_adjustment_receipts", "hide_denial_or_patient_responsibility", "mix_claims_across_members_or_providers"]},
    {"id": "claims.prior_authorization_medical_necessity_packet", "name": "Prior Authorization Medical Necessity Packet", "cat": "healthcare_admin", "score": 50, "sources": ["hl7.fhir.claim", "hl7.fhir.coverage", "cms.admin_simplification", "cms.hcpcs"], "one": "Prepare prior authorization evidence with member coverage, requested service, diagnosis/procedure codes, medical necessity criteria, provider notes, deadline, and decision.", "problem": "Agents need prior-auth receipts before approving, denying, pending, or requesting more information.", "receipts": ["authorization_ref", "member_ref", "service_code", "criteria_status", "decision"], "forbidden": ["approve_or_deny_prior_auth_without_coverage_code_and_criteria_receipts", "request_excess_phi", "miss_urgent_or_standard_review_deadline"]},
    {"id": "claims.appeal_grievance_deadline_packet", "name": "Appeal Grievance Deadline Packet", "cat": "human_approval_review", "score": 49, "sources": ["cms.appeals_grievances", "healthcare.gov.appeals", "hl7.fhir.explanation_of_benefit"], "one": "Track appeals and grievances with decision notice, issue, member/claim, filing deadline, level, evidence, acknowledgement, reviewer, and outcome.", "problem": "Agents need appeal/grievance receipts before communicating rights, deadlines, or decisions.", "receipts": ["appeal_ref", "claim_or_member_ref", "deadline", "review_level", "decision"], "forbidden": ["close_or_message_appeal_without_deadline_level_and_evidence_receipts", "hide_member_rights_or_next_level", "miss_acknowledgement_or_resolution_clock"]},
    {"id": "claims.catastrophe_event_exposure_match_packet", "name": "Catastrophe Event Exposure Match Packet", "cat": "context_verification", "score": 49, "sources": ["fema.disaster_declarations", "usgs.earthquake_api", "noaa.storm_events", "fema.nfip"], "one": "Match catastrophe events to policies and exposures with event source, peril, location, date/time window, insured assets, policy terms, and alert route.", "problem": "Agents need catastrophe exposure receipts before proactive outreach, reserve adjustments, or claim triage.", "receipts": ["event_ref", "policy_count", "peril", "location_match_status", "decision"], "forbidden": ["notify_or_adjust_reserves_from_unverified_event_match", "hide_event_source_or_confidence", "infer_damage_without_claim_or exposure evidence"]},
    {"id": "underwriting.property_cat_model_input_packet", "name": "Property Cat Model Input Packet", "cat": "data_validation", "score": 49, "sources": ["fema.disaster_declarations", "noaa.storm_events", "usgs.earthquake_api", "naic.risk_based_capital"], "one": "Validate catastrophe model inputs with location, construction, occupancy, values, limits, deductibles, secondary modifiers, hazard layers, and assumption caveats.", "problem": "Agents need cat-model receipts before underwriting, pricing, portfolio accumulation, or capital decisions.", "receipts": ["submission_ref", "location_count", "total_insured_value", "hazard_source", "decision"], "forbidden": ["run_or_use_cat_model_without_location_value_and_modifier_receipts", "hide_missing_geocode_or_hazard_layer", "treat_model_output_as_claim_prediction"]},
    {"id": "underwriting.auto_driver_vehicle_risk_packet", "name": "Auto Driver Vehicle Risk Packet", "cat": "data_validation", "score": 48, "sources": ["acord.standards", "naic.market_conduct"], "one": "Review auto underwriting evidence with drivers, vehicles, garaging, usage, limits, prior losses, violations, telematics caveats, and rating decision.", "problem": "Agents need auto risk receipts before quotes, binds, renewals, or referrals.", "receipts": ["submission_ref", "driver_count", "vehicle_count", "risk_factor_count", "decision"], "forbidden": ["quote_or_bind_auto_without_driver_vehicle_and_usage_receipts", "hide_adverse_action_or_rate_factor_context", "use_unapproved_telematics_or_sensitive_factor"]},
    {"id": "underwriting.life_insurance_evidence_packet", "name": "Life Insurance Evidence Packet", "cat": "human_approval_review", "score": 49, "sources": ["acord.standards", "naic.market_conduct"], "one": "Assemble life underwriting evidence with applicant, coverage amount, age, medical/financial evidence, beneficiary, insurable interest, risk class, and review.", "problem": "Agents need life-underwriting receipts before issuing offers, referrals, or coverage decisions.", "receipts": ["application_ref", "applicant_ref", "coverage_amount", "evidence_count", "decision"], "forbidden": ["approve_or_decline_life_application_without_evidence_and_review_receipts", "request_or_share_unscoped_medical_data", "ignore_beneficiary_or_insurable_interest_gap"]},
    {"id": "underwriting.commercial_submission_loss_run_packet", "name": "Commercial Submission Loss Run Packet", "cat": "document_decomposition", "score": 49, "sources": ["acord.standards", "naic.market_conduct"], "one": "Normalize commercial submissions and loss runs with insured, operations, exposures, coverage, prior claims, large losses, trend caveats, and underwriter review.", "problem": "Agents need submission/loss-run receipts before commercial quote, referral, or portfolio analysis.", "receipts": ["submission_ref", "insured_ref", "loss_run_period", "large_loss_count", "decision"], "forbidden": ["quote_commercial_risk_without_submission_and_loss_run_receipts", "hide_large_loss_or_missing_year", "infer_operations_without_source_evidence"]},
    {"id": "actuarial.ibnr_triangle_data_quality_packet", "name": "IBNR Triangle Data Quality Packet", "cat": "data_validation", "score": 50, "sources": ["ifrs.insurance_contracts_17", "naic.risk_based_capital"], "one": "Validate loss triangles with accident/report/payment periods, paid/incurred values, claim counts, development age, exclusions, outliers, and data-quality decision.", "problem": "Agents need triangle-quality receipts before reserve studies, IBNR estimates, or financial reporting.", "receipts": ["portfolio_ref", "valuation_date", "triangle_hash", "quality_issue_count", "decision"], "forbidden": ["estimate_ibnr_without_triangle_quality_and_scope_receipts", "hide_large_loss_or_method_change", "mix_paid_and_incurred_basis_without_caveat"]},
    {"id": "actuarial.rate_indication_assumption_packet", "name": "Rate Indication Assumption Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["naic.market_conduct", "naic.risk_based_capital", "serff.filing_access"], "one": "Prepare rate indication evidence with experience period, premium/loss, trend, credibility, expenses, profit, catastrophe load, dislocation, and filing caveats.", "problem": "Agents need rate-assumption receipts before pricing recommendations or regulatory filing support.", "receipts": ["program_ref", "experience_period", "trend_assumption", "indication", "decision"], "forbidden": ["recommend_rate_change_without_assumption_and_experience_receipts", "hide_credibility_or_dislocation_caveat", "file_unreviewed_rate_support"]},
    {"id": "actuarial.reserve_adequacy_review_packet", "name": "Reserve Adequacy Review Packet", "cat": "finance_accounting", "score": 50, "sources": ["ifrs.insurance_contracts_17", "naic.risk_based_capital", "iais.icp"], "one": "Review reserve adequacy with valuation date, claims liabilities, risk adjustment, discounting, methods, sensitivities, management actions, and signoff.", "problem": "Agents need reserve receipts before financial reporting, solvency analysis, or management commentary.", "receipts": ["portfolio_ref", "valuation_date", "reserve_estimate", "sensitivity_count", "decision"], "forbidden": ["certify_reserves_without_method_assumption_and_review_receipts", "hide_discounting_or_risk_adjustment", "treat_sensitivity_as_best_estimate"]},
    {"id": "benefits.erisa_plan_document_packet", "name": "ERISA Plan Document Packet", "cat": "legal_ops", "score": 49, "sources": ["dol.erisa", "hl7.fhir.coverage"], "one": "Validate benefit-plan documents with plan sponsor, SPD, eligibility, funding, fiduciary contacts, amendments, effective dates, participant notices, and review.", "problem": "Agents need plan-document receipts before answering benefit eligibility or plan-administration questions.", "receipts": ["plan_ref", "sponsor_ref", "document_version", "effective_date", "decision"], "forbidden": ["answer_plan_rights_without_plan_document_and_effective_date_receipts", "hide_amendment_or_notice_gap", "treat_summary_as_legal_plan_interpretation_without_review"]},
    {"id": "benefits.cobra_qualifying_event_notice_packet", "name": "COBRA Qualifying Event Notice Packet", "cat": "human_approval_review", "score": 49, "sources": ["dol.cobra", "hl7.fhir.coverage"], "one": "Track COBRA qualifying events with participant, event type, coverage, notice deadline, election period, premium, delivery, and administrator decision.", "problem": "Agents need COBRA receipts before sending notices or explaining continuation coverage deadlines.", "receipts": ["participant_ref", "event_ref", "notice_deadline", "election_period", "decision"], "forbidden": ["send_or_close_cobra_notice_without_event_deadline_and_delivery_receipts", "hide_election_or_premium_caveat", "expose_dependent_coverage_data_without_scope"]},
    {"id": "benefits.plan_eligibility_census_reconciliation_packet", "name": "Plan Eligibility Census Reconciliation Packet", "cat": "data_validation", "score": 48, "sources": ["dol.erisa", "hl7.fhir.coverage", "cms.medicare_secondary_payer"], "one": "Reconcile eligibility census data with plan terms, employee/dependent records, coverage tiers, effective dates, Medicare coordination, and variance review.", "problem": "Agents need census receipts before enrollment, carrier feeds, benefits billing, or compliance reporting.", "receipts": ["plan_ref", "census_period", "member_count", "variance_count", "decision"], "forbidden": ["send_census_or_enrollment_feed_without_plan_and_effective_date_receipts", "hide_dependent_or_msp_coordination_gap", "expose_member_data_without_scope"]},
    {"id": "reinsurance.treaty_cession_bordereau_packet", "name": "Treaty Cession Bordereau Packet", "cat": "finance_accounting", "score": 49, "sources": ["acord.standards", "iais.icp", "ifrs.insurance_contracts_17"], "one": "Prepare treaty cession bordereaux with cedent, treaty, risks/claims, premium, commission, loss, attachment, retention, period, and reinsurer review.", "problem": "Agents need cession receipts before reinsurance reporting, settlement, or recoverable booking.", "receipts": ["treaty_ref", "bordereau_period", "premium_ceded", "loss_ceded", "decision"], "forbidden": ["cede_or_settle_reinsurance_without_treaty_and_bordereau_receipts", "hide_attachment_retention_or_commission_caveat", "mix_gross_and_ceded_basis"]},
    {"id": "reinsurance.recoverable_collateral_packet", "name": "Recoverable Collateral Packet", "cat": "context_verification", "score": 49, "sources": ["iais.icp", "naic.risk_based_capital", "ifrs.insurance_contracts_17"], "one": "Review reinsurance recoverables with reinsurer, treaty, claim, aging, dispute, collateral, credit risk, admissibility caveat, and approval.", "problem": "Agents need recoverable receipts before reporting assets, solvency, or collection priorities.", "receipts": ["reinsurer_ref", "recoverable_ref", "aging_bucket", "collateral_status", "decision"], "forbidden": ["report_recoverable_as_clean_asset_without_collateral_and_credit_receipts", "hide_dispute_or_aging_status", "offset_without_treaty_and_claim_support"]},
    {"id": "broker.producer_license_appointment_packet", "name": "Producer License Appointment Packet", "cat": "security_compliance", "score": 50, "sources": ["nipr.licensing_center", "statebasedsystems.license_manager", "naic.market_conduct"], "one": "Validate producer license and appointments with state, line of authority, carrier appointment, expiration, continuing education caveat, status, and review.", "problem": "Agents need producer receipts before quoting, binding, paying commission, or assigning customer service work.", "receipts": ["producer_ref", "state_ref", "line_of_authority", "appointment_status", "decision"], "forbidden": ["assign_bind_or_pay_unlicensed_or_unappointed_producer", "hide_expired_license_or_line_of_authority_gap", "treat_single_state_status_as_national_authority"]},
]

QUARANTINE = [
    {"item": "insurance policy endorsement, renewal/nonrenewal, premium audit, COI, or producer-authority action completed without policy term, filed-form authority, effective date, coverage/limit/premium, producer/license, and approval receipts", "url": URLS["acord.standards"], "reason": "Policy and broker workflows can misrepresent coverage, alter obligations, or pay unlicensed producers.", "risk": "unsafe", "safe_alternative": "Use policy endorsement, renewal/nonrenewal, premium audit, certificate, and producer license appointment packets."},
    {"item": "claim triage, litigation hold, salvage, healthcare claim, remittance, prior authorization, appeal, or catastrophe exposure action completed without coverage, claimant/member, source event, deadline, privacy, and reviewer receipts", "url": URLS["naic.market_conduct"], "reason": "Claims and benefits actions affect payment, denial, rights, litigation, PHI/PII, and customer outcomes.", "risk": "privacy", "safe_alternative": "Use FNOL triage, litigation hold, salvage, healthcare claim, remittance, prior authorization, appeal, and catastrophe exposure packets."},
    {"item": "underwriting submission, auto/life/commercial decision, loss-run review, catastrophe model, or rate indication action completed without exposure, source evidence, approved factors, assumptions, filed-rate context, and underwriter review", "url": URLS["serff.filing_access"], "reason": "Underwriting and pricing shortcuts can create unfair discrimination, unsupported rates, or unfiled product changes.", "risk": "unsafe", "safe_alternative": "Use property cat input, auto risk, life evidence, commercial loss run, and rate indication assumption packets."},
    {"item": "actuarial reserve, IBNR, solvency, RBC, ORSA, or reinsurance recoverable action completed without valuation date, portfolio scope, method, assumptions, sensitivity, credit/collateral, and signoff receipts", "url": URLS["naic.risk_based_capital"], "reason": "Actuarial and solvency workflows affect financial reporting, capital, risk pooling, and recoverable admissibility.", "risk": "unsafe", "safe_alternative": "Use IBNR triangle, reserve adequacy, reinsurance bordereau, recoverable collateral, and ORSA/RBC evidence packets."},
    {"item": "benefit plan, eligibility, COBRA, Medicare coordination, producer license, or appointment action completed without plan/license source, effective date, participant/member scope, notice/deadline, state/line authority, and privacy receipts", "url": URLS["dol.erisa"], "reason": "Benefits and broker administration affect participant rights, continuation coverage, license authority, and protected personal data.", "risk": "privacy", "safe_alternative": "Use ERISA plan document, COBRA notice, eligibility census, MSP coordination, and producer license appointment packets."},
]


def validate_specs() -> None:
    invalid = sorted({str(spec["cat"]) for spec in SPECS if str(spec["cat"]) not in ALLOWED_CATEGORIES})
    if invalid:
        raise SystemExit(f"invalid categories: {invalid}")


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
    marker = "## Batch 75 - Insurance claims, underwriting, actuarial, benefits administration, reinsurance, risk pooling, and broker operations workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for ACORD insurance data exchange, NAIC solvency/market conduct/fraud/ORSA, producer licensing, SERFF filings, FHIR claims/EOB/coverage, CMS HIPAA simplification and appeals, ERISA/COBRA, marketplace appeals, catastrophe events, IFRS 17, IAIS supervision, Medicare Secondary Payer, X12 transactions, and state-based licensing workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["insurance policy endorsement renewal workflow", "claim triage health remittance workflow", "underwriting loss run cat model workflow", "actuarial reserve rate indication workflow", "reinsurance broker licensing workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["claim fnol triage endpoint", "healthcare claim validation endpoint", "prior authorization evidence endpoint", "producer license verification endpoint", "catastrophe exposure match endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["remittance reconciliation worker", "commercial loss run extraction worker", "ibnr triangle quality worker", "treaty bordereau reconciliation worker", "cobra notice deadline worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["coverage caveat reviewer", "claim appeal deadline reviewer", "underwriting assumption reviewer", "reinsurance recoverable caveat explainer", "producer authority reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["insurance policy MCP tool", "claims evidence MCP tool", "underwriting actuarial MCP tool", "benefits administration MCP tool", "reinsurance broker MCP tool"])
    write_json(ROOT / "catalog" / "insurance-claims-underwriting-actuarial-benefits-reinsurance-broker-patterns.json", {"schema": "common-capability-actions.insurance_claims_underwriting_actuarial_benefits_reinsurance_broker_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "insurance-claims-underwriting-actuarial-benefits-reinsurance-broker-worker-actions.md").write_text(f"""# Insurance Claims, Underwriting, Actuarial, Benefits Administration, Reinsurance, Risk Pooling, And Broker Operations Worker Actions

Batch 75 completed: `{NOW}`

This slice adds policy endorsement review, renewal/nonrenewal notices, premium
audit exposure, certificate of insurance validation, producer licensing,
FNOL triage, claim-file litigation hold, salvage recovery, healthcare 837 claim
validation, healthcare 835/EOB remittance reconciliation, prior authorization,
appeals and grievances, catastrophe exposure matching, property cat-model input,
auto/life/commercial underwriting evidence, IBNR triangle quality, rate
indication assumptions, reserve adequacy, ERISA plan documents, COBRA notices,
benefits eligibility census reconciliation, reinsurance bordereaux,
recoverable collateral, and producer license/appointment validation.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Policy and broker workflows need policy term, filed-form authority, effective
  date, coverage/limit/premium, producer authority, license, and approval
  receipts.
- Claims and benefits workflows need coverage, claimant/member, source event,
  medical/claim evidence, appeal deadline, privacy scope, and reviewer
  receipts.
- Underwriting and actuarial workflows need exposure, loss history, assumptions,
  approved factors, model inputs, valuation date, method, sensitivity, and
  signoff receipts.
- Reinsurance and solvency workflows need treaty, bordereau, attachment,
  retention, gross/ceded basis, recoverable aging, collateral, credit risk, and
  admissibility receipts.

## Honest Gaps

- No package was installed and no insurer, broker, producer, claims system,
  health plan, EDI gateway, reinsurance system, regulator portal, benefits
  administrator, actuarial model, cloud resource, paid API, secret, browser,
  container, or production insurance system was executed or called by this
  batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any local insurance, claims,
  underwriting, benefits, reinsurance, broker, or actuarial integration is
  configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "insurance-claims-underwriting-actuarial-benefits-reinsurance-broker.md"
    marker = "## Batch 75 Expansion"
    text = path.read_text() if path.exists() else "# Insurance / Claims / Underwriting / Actuarial / Benefits / Reinsurance / Broker Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Policy and broker operations: endorsements, renewals/nonrenewals, premium
  audits, certificates, producer licensing, and
  appointments.
- Claims and benefits: FNOL triage, litigation holds, salvage, healthcare
  claims/remittance, prior authorization, appeals, ERISA, COBRA, and eligibility
  census reconciliation.
- Underwriting and actuarial: catastrophe exposure, property cat-model inputs,
  auto/life/commercial submissions, loss runs, IBNR triangles, rate indications,
  and reserve adequacy.
- Reinsurance and solvency: treaty bordereaux, recoverables, collateral,
  solvency/capital context, IFRS 17, IAIS principles, and cession evidence.

Representative Batch 75 action IDs:

{action_ids}

Primary Batch 75 report:

```text
/home/username/code_projects/common-capability-actions/reports/insurance-claims-underwriting-actuarial-benefits-reinsurance-broker-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: seventy-five bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 75 added insurance claims, underwriting, actuarial, benefits
administration, reinsurance, risk pooling, and broker operations workflow
actions. High-fit additions include policy endorsements, renewals, premium
audits, certificates, producer licensing, FNOL triage, litigation holds, salvage,
healthcare 837/835 validation, prior authorization, appeals, catastrophe
exposure matching, property cat-model inputs, auto/life/commercial underwriting,
IBNR triangle quality, rate indications, reserve adequacy, ERISA plan documents,
COBRA notices, eligibility census reconciliation, reinsurance bordereaux,
recoverable collateral, and producer license/appointment validation.

Strategic finding:

Teleon should treat insurance automation as coverage, rights, solvency,
privacy, and licensed-authority workflow. Agents need policy, claim, member,
producer, treaty, exposure, model, valuation, deadline, privacy, approval, and
source-version receipts before binding, changing, paying, denying, ceding,
rating, reserving, or representing insurance obligations.

No packages were installed. No insurer, claims, health plan, broker, reinsurer,
regulator, benefits admin, actuarial model, cloud, paid API, secret, browser,
container, or production insurance system was used by this batch.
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
        "ACORD, NAIC, NIPR, SERFF, State Based Systems, HL7 FHIR, CMS, DOL, HealthCare.gov, FEMA, USGS, NOAA, IFRS 17, IAIS, and X12 official sources",
        "Insurance workflows covering policy endorsements, renewals, premium audits, certificates, producer licensing, claims, health claims/remittance, prior authorization, appeals, and catastrophe exposure",
        "Risk workflows covering underwriting, commercial loss runs, cat-model inputs, actuarial triangles, rate indications, reserves, ERISA/COBRA benefits, reinsurance bordereaux, recoverables, and producer licensing",
    ]
    state["batch_75"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/insurance-claims-underwriting-actuarial-benefits-reinsurance-broker-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_75"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 75 - Insurance claims, underwriting, actuarial, benefits administration, reinsurance, risk pooling, and broker operations workflows"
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
- Added `catalog/insurance-claims-underwriting-actuarial-benefits-reinsurance-broker-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/insurance-claims-underwriting-actuarial-benefits-reinsurance-broker-worker-actions.md`.
- Added `use-cases/insurance-claims-underwriting-actuarial-benefits-reinsurance-broker.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Policy and broker workflows need policy term, filed-form authority, effective
  date, coverage/limit/premium, producer authority, license, and approval
  receipts.
- Claims and benefits workflows need coverage, claimant/member, source event,
  medical/claim evidence, appeal deadline, privacy, and reviewer receipts.
- Underwriting and actuarial workflows need exposure, loss history, assumptions,
  approved factors, model inputs, valuation date, method, sensitivity, and
  signoff receipts.
- Reinsurance and solvency workflows need treaty, bordereau, attachment,
  retention, gross/ceded basis, recoverable aging, collateral, credit risk, and
  admissibility receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No insurer, broker, producer, claims system, health plan, EDI gateway,
  reinsurance system, regulator portal, benefits administrator, actuarial
  model, cloud resource, paid API, secret, browser, container, or production
  insurance system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 75" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 75

Completed insurance claims, underwriting, actuarial, benefits administration,
reinsurance, risk pooling, and broker operations workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/insurance-claims-underwriting-actuarial-benefits-reinsurance-broker-worker-actions.md
```

New high-fit insurance candidates:

- `insurance.policy_change_endorsement_review_packet`
- `insurance.renewal_nonrenewal_notice_packet`
- `claims.fnol_triage_severity_packet`
- `claims.healthcare_837_claim_validation_packet`
- `claims.healthcare_835_remittance_reconciliation_packet`
- `claims.prior_authorization_medical_necessity_packet`
- `claims.appeal_grievance_deadline_packet`
- `underwriting.property_cat_model_input_packet`
- `underwriting.commercial_submission_loss_run_packet`
- `actuarial.ibnr_triangle_data_quality_packet`
- `actuarial.reserve_adequacy_review_packet`
- `benefits.erisa_plan_document_packet`
- `benefits.cobra_qualifying_event_notice_packet`
- `reinsurance.treaty_cession_bordereau_packet`
- `broker.producer_license_appointment_packet`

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
