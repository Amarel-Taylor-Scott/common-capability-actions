#!/usr/bin/env python3
"""Append Batch 80 consumer service, field service, repair, subscriptions, warranties, and returns actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T05:33:29Z"
BATCH = 80
SLICE = "consumer services, field service, repair dispatch, appointments, subscriptions, warranties, and returns workflows"
NEXT_SLICE = "home services, utilities customer operations, telecom and cable support, broadband installs, smart home, and residential safety workflows"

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
    ("ftc.negative_option_rule", "FTC Negative Option Rule", "https://www.ftc.gov/legal-library/browse/rules/negative-option-rule", "U.S. Federal Trade Commission", "Official FTC legal-library context for negative-option programs, subscriptions, recurring billing, disclosures, and cancellation practices."),
    ("ftc.mail_order_rule", "FTC Mail, Internet, or Telephone Order Merchandise Rule", "https://www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule", "U.S. Federal Trade Commission", "Official FTC legal-library context for shipment promises, delay notices, cancellation, and refunds for remote orders."),
    ("ftc.warranty_law_guide", "FTC Businessperson's Guide to Federal Warranty Law", "https://www.ftc.gov/business-guidance/resources/businesspersons-guide-federal-warranty-law", "U.S. Federal Trade Commission", "Official FTC business guidance for written warranties, implied warranties, service contracts, and warranty disclosures."),
    ("ftc.magnuson_moss_warranty_act", "Magnuson-Moss Warranty Act", "https://www.ftc.gov/legal-library/browse/statutes/magnuson-moss-warranty-federal-trade-commission-improvements-act", "U.S. Federal Trade Commission", "Official FTC legal-library context for Magnuson-Moss Warranty Act requirements."),
    ("ftc.nixing_the_fix", "Nixing the Fix FTC Report", "https://www.ftc.gov/reports/nixing-fix-ftc-report-congress-repair-restrictions", "U.S. Federal Trade Commission", "Official FTC report context for repair restrictions and consumer repair markets."),
    ("ftc.rosca", "Restore Online Shoppers' Confidence Act", "https://www.ftc.gov/legal-library/browse/statutes/restore-online-shoppers-confidence-act", "U.S. Federal Trade Commission", "Official FTC legal-library context for online post-transaction sales, consent, and recurring charges."),
    ("ftc.cooling_off_rule", "FTC Cooling-Off Rule", "https://www.ftc.gov/legal-library/browse/rules/cooling-period-sales-made-home-or-other-locations", "U.S. Federal Trade Commission", "Official FTC legal-library context for cooling-off periods for certain sales made at homes or other locations."),
    ("ftc.advertising_marketing_internet", "FTC Advertising and Marketing on the Internet", "https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road", "U.S. Federal Trade Commission", "Official FTC business guidance for online advertising, claims, disclosures, and consumer-facing offers."),
    ("ftc.refunds", "FTC Refunds", "https://www.ftc.gov/enforcement/refunds", "U.S. Federal Trade Commission", "Official FTC context for consumer refund programs and refund administration examples."),
    ("cpsc.recalls", "CPSC Recalls", "https://www.cpsc.gov/Recalls", "U.S. Consumer Product Safety Commission", "Official CPSC context for consumer product recalls and recall notices."),
    ("cpsc.saferproducts", "SaferProducts.gov", "https://www.saferproducts.gov/", "U.S. Consumer Product Safety Commission", "Official CPSC public database context for consumer product safety reports."),
    ("cpsc.business_education", "CPSC Business Education", "https://www.cpsc.gov/Business--Manufacturing/Business-Education", "U.S. Consumer Product Safety Commission", "Official CPSC business education context for product safety, reporting, recalls, and compliance."),
    ("nhtsa.recalls", "NHTSA Recalls", "https://www.nhtsa.gov/recalls", "NHTSA", "Official NHTSA context for vehicle and equipment recalls, safety issues, and remedy lookup."),
    ("epa.section608", "EPA Section 608 Technician Certification", "https://www.epa.gov/section608", "U.S. EPA", "Official EPA context for stationary refrigeration and air-conditioning service, refrigerant handling, and technician certification."),
    ("epa.section608_technician_certification", "EPA Section 608 Technician Certification Requirements", "https://www.epa.gov/section608/section-608-technician-certification", "U.S. EPA", "Official EPA context for Section 608 technician certification requirements."),
    ("osha.control_hazardous_energy", "OSHA Control of Hazardous Energy", "https://www.osha.gov/control-hazardous-energy", "OSHA", "Official OSHA context for lockout/tagout and control of hazardous energy during servicing and maintenance."),
    ("osha.electrical", "OSHA Electrical", "https://www.osha.gov/electrical", "OSHA", "Official OSHA context for electrical safety hazards and controls."),
    ("osha.hazcom", "OSHA Hazard Communication", "https://www.osha.gov/hazcom", "OSHA", "Official OSHA context for hazard communication, labels, safety data sheets, and chemical hazards."),
    ("osha.ppe", "OSHA Personal Protective Equipment", "https://www.osha.gov/personal-protective-equipment", "OSHA", "Official OSHA context for PPE hazard assessment and use."),
    ("osha.recordkeeping", "OSHA Recordkeeping", "https://www.osha.gov/recordkeeping", "OSHA", "Official OSHA context for work-related injury and illness recordkeeping."),
    ("fcc.unwanted_calls_texts", "FCC Stop Unwanted Robocalls and Texts", "https://www.fcc.gov/consumers/guides/stop-unwanted-robocalls-and-texts", "FCC", "Official FCC consumer guidance context for unwanted calls, texts, consent, and call/text complaints."),
    ("cfpb.consumer_complaints", "CFPB Consumer Complaint Database", "https://www.consumerfinance.gov/data-research/consumer-complaints/", "CFPB", "Official CFPB context for consumer complaint submission, publication, and financial-service complaint analysis."),
    ("usps.returns", "USPS Returns", "https://www.usps.com/business/returns.htm", "USPS", "Official USPS context for returns shipping services and return logistics."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and privacy engineering."),
    ("pci.dss_standards", "PCI Security Standards", "https://www.pcisecuritystandards.org/standards/", "PCI Security Standards Council", "Official PCI standards context for payment card data security."),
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
        "deterministic_first_path": str(spec.get("det", "collect_consumer_fieldservice_repair_subscription_warranty_returns_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_consumer_service_fieldservice_repair_subscription_warranty_or_return_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "customer_asset_order_subscription_or_work_order_scope_recorded", "policy_safety_or_financial_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + customer_order_asset_subscription_work_order_or_rma_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_consumer_fieldservice_repair_subscription_warranty_returns_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_consumer_service_fieldservice_repair_subscription_warranty_or_return_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "charge_cancel_refund_deny_warranty_dispatch_or_close_repair_without_policy_source_and_approval_receipts",
                "expose_customer_payment_identity_device_contact_or_location_data_without_privacy_scope_and_authorized_recipient_review",
                "treat_unreviewed_consumer_service_fieldservice_repair_subscription_warranty_or_return_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "customer_order_asset_subscription_work_order_or_rma_ref", "policy_version", "review_status", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "consumer.appointment_booking_reschedule_packet", "name": "Appointment Booking Reschedule Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["ftc.advertising_marketing_internet", "nist.privacy_framework"], "one": "Manage service appointment booking and rescheduling with customer, time window, location, service scope, fee/cancellation terms, consented contact channel, and decision.", "problem": "Agents need appointment receipts before changing customer commitments or sending reminders.", "receipts": ["customer_ref", "appointment_ref", "time_window", "contact_channel_status", "decision"], "forbidden": ["book_or_reschedule_without_service_scope_time_window_fee_and_contact_consent_receipts", "hide_cancellation_fee_or_access_requirement", "send_unapproved_reminder_channel"]},
    {"id": "consumer.service_identity_privacy_intake_packet", "name": "Service Identity Privacy Intake Packet", "cat": "context_verification", "score": 49, "sources": ["nist.privacy_framework", "pci.dss_standards"], "one": "Collect consumer service intake with identity check, purpose, minimal data, payment separation, household/contact scope, retention, and reviewer status.", "problem": "Agents need privacy receipts before personalizing support, dispatching technicians, or sharing service history.", "receipts": ["customer_ref", "purpose_ref", "identity_check_status", "data_minimization_status", "decision"], "forbidden": ["use_or_share_customer_service_data_without_identity_purpose_minimization_and_review_receipts", "mix_payment_card_data_into_service_notes", "retain_sensitive_household_notes_without_scope"]},
    {"id": "consumer.contact_preference_consent_packet", "name": "Contact Preference Consent Packet", "cat": "security_compliance", "score": 49, "sources": ["fcc.unwanted_calls_texts", "nist.privacy_framework"], "one": "Validate customer contact preference with phone/email/SMS channel, consent source, opt-out status, transactional purpose, time window, and audit receipt.", "problem": "Agents need contact-consent receipts before calls, texts, appointment reminders, or save offers.", "receipts": ["customer_ref", "channel_ref", "consent_status", "opt_out_status", "decision"], "forbidden": ["call_or_text_customer_without_channel_consent_opt_out_and_purpose_receipts", "ignore_revoked_or_stale_consent", "mix_marketing_and_transactional_purposes_without_label"]},
    {"id": "consumer.complaint_resolution_escalation_packet", "name": "Complaint Resolution Escalation Packet", "cat": "customer_support", "score": 48, "sources": ["cfpb.consumer_complaints", "ftc.refunds"], "one": "Route consumer complaints with issue, product/service, evidence, desired resolution, escalation clock, regulator/source caveat, response, and closeout.", "problem": "Agents need complaint receipts before escalation, refund promises, or regulator-style reporting summaries.", "receipts": ["complaint_ref", "customer_ref", "issue_type", "resolution_status", "decision"], "forbidden": ["close_or_escalate_complaint_without_issue_evidence_resolution_and_response_receipts", "promise_refund_or_regulatory_outcome_without_authority", "expose_complaint_data_beyond_scope"]},
    {"id": "consumer.remote_support_session_privacy_packet", "name": "Remote Support Session Privacy Packet", "cat": "context_verification", "score": 48, "sources": ["nist.privacy_framework", "pci.dss_standards"], "one": "Review remote support evidence with session purpose, device/account scope, screen-share consent, recording status, payment redaction, session log, and closure.", "problem": "Agents need remote-support receipts before controlling devices, viewing screens, or storing session artifacts.", "receipts": ["session_ref", "customer_ref", "consent_status", "scope_status", "decision"], "forbidden": ["start_or_store_remote_support_session_without_scope_consent_redaction_and_closeout_receipts", "capture_payment_or_secret_data", "reuse_session_token_or_recording_without_review"]},
    {"id": "fieldservice.dispatch_skill_parts_route_packet", "name": "Dispatch Skill Parts Route Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["osha.ppe", "osha.electrical"], "one": "Match field-service dispatch with work order, technician skill, hazard/PPE flags, parts/tools readiness, route, appointment window, and customer confirmation.", "problem": "Agents need dispatch receipts before assigning technicians or promising arrival windows.", "receipts": ["work_order_ref", "technician_ref", "parts_status", "hazard_flag_status", "decision"], "forbidden": ["dispatch_technician_without_skill_parts_route_hazard_and_customer_window_receipts", "hide_ppe_or_electrical_hazard_flag", "assign_unqualified_or_unavailable_technician"]},
    {"id": "fieldservice.arrival_window_eta_exception_packet", "name": "Arrival Window ETA Exception Packet", "cat": "notification_alerting", "score": 47, "sources": ["ftc.advertising_marketing_internet", "nist.privacy_framework"], "one": "Track ETA exceptions with appointment, technician route, delay reason, customer contact preference, revised window, fee impact, and notification receipt.", "problem": "Agents need ETA receipts before sending delay updates or changing service windows.", "receipts": ["appointment_ref", "work_order_ref", "delay_reason", "notification_status", "decision"], "forbidden": ["change_arrival_window_without_delay_reason_customer_contact_and_revised_window_receipts", "hide_fee_or_access_impact", "notify_unapproved_contact_channel"]},
    {"id": "fieldservice.lockout_tagout_safety_packet", "name": "Lockout Tagout Safety Packet", "cat": "security_compliance", "score": 50, "sources": ["osha.control_hazardous_energy", "osha.recordkeeping"], "one": "Validate servicing safety with hazardous energy sources, lockout/tagout steps, authorized employee, verification, affected people, incident caveat, and release decision.", "problem": "Agents need LOTO receipts before starting, pausing, or closing service on energized equipment.", "receipts": ["work_order_ref", "asset_ref", "energy_source_count", "verification_status", "decision"], "forbidden": ["start_or_close_service_without_loto_energy_source_authorized_person_and_verification_receipts", "hide_bypass_or_uncontrolled_energy_gap", "treat_training_record_as_task_specific_loto"]},
    {"id": "fieldservice.electrical_service_safety_packet", "name": "Electrical Service Safety Packet", "cat": "security_compliance", "score": 49, "sources": ["osha.electrical", "osha.ppe"], "one": "Review electrical service safety with asset, voltage/energy hazard, qualified worker status, PPE, test instrument, de-energized/energized status, and approval.", "problem": "Agents need electrical safety receipts before dispatching or closing electrical repair tasks.", "receipts": ["work_order_ref", "asset_ref", "electrical_hazard_status", "qualified_worker_status", "decision"], "forbidden": ["assign_or_close_electrical_work_without_hazard_qualified_worker_ppe_and_test_receipts", "hide_energized_work_or_arc_hazard", "treat_customer_description_as_verified_safe_condition"]},
    {"id": "fieldservice.hazcom_ppe_material_packet", "name": "HazCom PPE Material Packet", "cat": "security_compliance", "score": 48, "sources": ["osha.hazcom", "osha.ppe"], "one": "Prepare hazardous-material service evidence with chemical/product, SDS, label status, exposure route, PPE, disposal/cleanup note, and technician acknowledgement.", "problem": "Agents need HazCom/PPE receipts before sending technicians into chemical or material exposure jobs.", "receipts": ["work_order_ref", "material_ref", "sds_status", "ppe_status", "decision"], "forbidden": ["dispatch_or_close_hazmat_service_without_sds_label_ppe_and_acknowledgement_receipts", "hide_unknown_material_or_exposure_route", "substitute_product_without_sds_review"]},
    {"id": "fieldservice.refrigerant_section608_service_packet", "name": "Refrigerant Section 608 Service Packet", "cat": "security_compliance", "score": 49, "sources": ["epa.section608", "epa.section608_technician_certification"], "one": "Track refrigeration/AC service evidence with appliance, refrigerant, technician certification, leak/repair activity, recovery equipment, service record, and compliance status.", "problem": "Agents need refrigerant receipts before dispatching HVAC work, closing service, or invoicing refrigerant tasks.", "receipts": ["work_order_ref", "appliance_ref", "refrigerant_ref", "technician_cert_status", "decision"], "forbidden": ["perform_or_close_refrigerant_service_without_appliance_refrigerant_certification_and_service_record_receipts", "hide_leak_repair_or_recovery_gap", "assign_uncertified_technician_to_regulated_task"]},
    {"id": "fieldservice.work_completion_customer_signoff_packet", "name": "Work Completion Customer Signoff Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["ftc.warranty_law_guide", "pci.dss_standards"], "one": "Close work orders with completed task, replaced parts, warranty effect, safety check, customer signoff, payment/authorization status, and follow-up route.", "problem": "Agents need completion receipts before invoicing, warranty updates, or customer satisfaction workflows.", "receipts": ["work_order_ref", "customer_ref", "completion_status", "payment_status", "decision"], "forbidden": ["close_or_invoice_work_without_task_parts_warranty_payment_and_customer_signoff_receipts", "hide_unfinished_safety_check", "store_payment_data_in_work_notes"]},
    {"id": "repair.repair_estimate_authorization_packet", "name": "Repair Estimate Authorization Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.warranty_law_guide", "ftc.advertising_marketing_internet"], "one": "Review repair estimate with diagnosis, labor, parts, fees, warranty effect, decline/approve path, expiration, customer authorization, and decision.", "problem": "Agents need estimate receipts before starting paid repairs or changing repair scope.", "receipts": ["repair_ref", "customer_ref", "estimate_ref", "authorization_status", "decision"], "forbidden": ["start_or_expand_paid_repair_without_estimate_fee_warranty_and_customer_authorization_receipts", "hide_diagnostic_or_shop_fee", "substitute_parts_without_estimate_update"]},
    {"id": "repair.device_data_privacy_packet", "name": "Device Data Privacy Packet", "cat": "context_verification", "score": 49, "sources": ["nist.privacy_framework", "ftc.nixing_the_fix"], "one": "Prepare device repair data privacy evidence with device, unlock/access scope, backup/wipe status, sensitive-data warning, technician access, and closeout.", "problem": "Agents need device-data receipts before diagnosing, imaging, or repairing customer electronics.", "receipts": ["repair_ref", "device_ref", "access_scope", "data_protection_status", "decision"], "forbidden": ["access_or_copy_customer_device_data_without_scope_consent_backup_and_closeout_receipts", "store_credentials_or_secrets", "use_device_data_for_unrelated_purpose"]},
    {"id": "repair.repair_restriction_warranty_review_packet", "name": "Repair Restriction Warranty Review Packet", "cat": "human_approval_review", "score": 48, "sources": ["ftc.nixing_the_fix", "ftc.magnuson_moss_warranty_act"], "one": "Assess repair restriction or warranty denial evidence with product, warranty terms, authorized/independent repair, tie-in caveat, parts availability, and reviewer decision.", "problem": "Agents need repair-restriction receipts before denying coverage or advising customers about repair options.", "receipts": ["product_ref", "warranty_ref", "repair_option_ref", "restriction_status", "decision"], "forbidden": ["deny_or_discourage_repair_without_warranty_term_restriction_and_review_receipts", "make_tie_in_warranty_claim_without_legal_review", "hide_independent_repair_or_parts_option"]},
    {"id": "repair.parts_serial_recall_screen_packet", "name": "Parts Serial Recall Screen Packet", "cat": "data_validation", "score": 49, "sources": ["cpsc.recalls", "nhtsa.recalls", "cpsc.saferproducts"], "one": "Screen parts and serialized products against recall/remedy evidence with model, serial, lot/date, safety notice, remedy status, and customer action.", "problem": "Agents need recall-screen receipts before installing parts, returning products, or closing safety-adjacent repairs.", "receipts": ["product_or_part_ref", "serial_or_lot_ref", "recall_status", "remedy_status", "decision"], "forbidden": ["install_or_return_product_without_part_serial_recall_and_remedy_receipts", "hide_open_recall_or_safety_report", "match_by_model_only_when_serial_or_lot_required"]},
    {"id": "subscription.negative_option_disclosure_packet", "name": "Negative Option Disclosure Packet", "cat": "legal_ops", "score": 50, "sources": ["ftc.negative_option_rule", "ftc.advertising_marketing_internet"], "one": "Validate subscription offer disclosures with recurring charge, billing frequency, material terms, cancellation method, consent capture, channel, and approval.", "problem": "Agents need negative-option receipts before publishing recurring billing offers.", "receipts": ["subscription_offer_ref", "billing_frequency", "material_terms_status", "consent_status", "decision"], "forbidden": ["publish_negative_option_offer_without_recurring_charge_terms_cancel_method_and_consent_receipts", "hide_material_terms_or_billing_frequency", "precheck_or_infer_consent_without_source"]},
    {"id": "subscription.rosca_enrollment_consent_packet", "name": "ROSCA Enrollment Consent Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.rosca", "ftc.negative_option_rule"], "one": "Review online subscription enrollment with seller, post-transaction offer, billing terms, express informed consent, payment source, confirmation, and audit trail.", "problem": "Agents need ROSCA receipts before enrolling customers or sending recurring-charge confirmations.", "receipts": ["enrollment_ref", "customer_ref", "seller_ref", "consent_status", "decision"], "forbidden": ["enroll_or_charge_online_subscription_without_express_informed_consent_and_terms_receipts", "hide_third_party_seller_or_payment_source", "reuse_consent_across_offer_versions"]},
    {"id": "subscription.trial_conversion_notice_packet", "name": "Trial Conversion Notice Packet", "cat": "human_approval_review", "score": 48, "sources": ["ftc.negative_option_rule", "ftc.rosca"], "one": "Track free trial conversion evidence with trial start/end, price after trial, reminder/notice status, consent, cancellation path, and charge decision.", "problem": "Agents need trial-conversion receipts before charging customers after promotional periods.", "receipts": ["subscription_ref", "trial_period", "notice_status", "cancellation_path_status", "decision"], "forbidden": ["convert_trial_to_paid_without_trial_terms_notice_consent_and_cancel_path_receipts", "hide_price_after_trial", "charge_after_cancel_or_revoked_consent"]},
    {"id": "subscription.cancel_save_offer_review_packet", "name": "Cancel Save Offer Review Packet", "cat": "customer_support", "score": 47, "sources": ["ftc.negative_option_rule", "fcc.unwanted_calls_texts"], "one": "Review cancellation flow with customer intent, retention offer, contact consent, friction points, effective cancellation date, confirmation, and refund/credit caveat.", "problem": "Agents need cancellation receipts before save offers, cancellation confirmations, or retention callbacks.", "receipts": ["subscription_ref", "customer_ref", "cancel_request_ref", "confirmation_status", "decision"], "forbidden": ["delay_or_redirect_cancellation_without_cancel_request_confirmation_and_policy_receipts", "send_save_offer_without_contact_consent", "hide_effective_cancel_date_or_remaining_charge"]},
    {"id": "subscription.recurring_billing_dispute_packet", "name": "Recurring Billing Dispute Packet", "cat": "finance_accounting", "score": 48, "sources": ["ftc.negative_option_rule", "pci.dss_standards", "cfpb.consumer_complaints"], "one": "Reconcile recurring billing disputes with subscription, authorization, charge date, cancellation status, payment route, evidence, provisional credit/refund, and decision.", "problem": "Agents need billing-dispute receipts before refunding, rebilling, or responding to chargeback-like complaints.", "receipts": ["subscription_ref", "charge_ref", "authorization_status", "dispute_status", "decision"], "forbidden": ["rebill_or_deny_dispute_without_authorization_charge_cancel_and_payment_receipts", "store_card_data_in_dispute_notes", "hide_prior_cancel_or_opt_out_evidence"]},
    {"id": "warranty.magnuson_moss_coverage_packet", "name": "Magnuson-Moss Warranty Coverage Packet", "cat": "legal_ops", "score": 50, "sources": ["ftc.magnuson_moss_warranty_act", "ftc.warranty_law_guide"], "one": "Validate warranty coverage with product, purchase date, written warranty, implied/service contract caveats, remedy, exclusions, repair history, and reviewer decision.", "problem": "Agents need warranty receipts before approving, denying, or explaining coverage.", "receipts": ["product_ref", "warranty_ref", "purchase_ref", "coverage_status", "decision"], "forbidden": ["approve_or_deny_warranty_without_product_purchase_terms_exclusion_and_remedy_receipts", "hide_implied_warranty_or_service_contract_caveat", "treat_general_policy_as_specific_coverage_decision"]},
    {"id": "warranty.claim_entitlement_rma_packet", "name": "Warranty Claim Entitlement RMA Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["ftc.warranty_law_guide", "usps.returns"], "one": "Create warranty RMA evidence with entitlement, serial/lot, proof of purchase, defect claim, remedy route, shipping label, inspection plan, and customer notice.", "problem": "Agents need entitlement receipts before issuing RMAs, labels, replacements, or repairs.", "receipts": ["claim_ref", "product_ref", "rma_ref", "entitlement_status", "decision"], "forbidden": ["issue_rma_replacement_or_repair_without_entitlement_serial_purchase_and_remedy_receipts", "hide_shipping_cost_or inspection requirement", "reuse_rma_for_different_product"]},
    {"id": "returns.mail_order_delay_refund_packet", "name": "Mail Order Delay Refund Packet", "cat": "finance_accounting", "score": 49, "sources": ["ftc.mail_order_rule", "ftc.refunds"], "one": "Review remote-order delay/refund evidence with promised ship date, delay notice, customer consent, cancellation, payment/refund route, and closeout.", "problem": "Agents need mail-order receipts before changing ship promises, canceling, or refunding delayed orders.", "receipts": ["order_ref", "promised_ship_date", "delay_notice_status", "refund_status", "decision"], "forbidden": ["delay_cancel_or_refund_order_without_ship_promise_delay_notice_consent_and_payment_receipts", "hide_backorder_or revised date", "treat_customer silence as consent where policy requires response"]},
    {"id": "returns.product_recall_remedy_packet", "name": "Product Recall Remedy Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cpsc.recalls", "cpsc.business_education", "nhtsa.recalls"], "one": "Coordinate recall remedy with product, serial/lot/VIN, recall notice, customer contact, stop-use instruction, repair/refund/replacement option, and completion receipt.", "problem": "Agents need recall-remedy receipts before customer outreach, replacement shipments, or remedy closure.", "receipts": ["recall_ref", "customer_ref", "product_or_vehicle_ref", "remedy_status", "decision"], "forbidden": ["close_recall_remedy_without_notice_product_identifier_contact_and_remedy_completion_receipts", "hide_stop_use_or_safety_instruction", "substitute_non_equivalent_remedy_without_review"]},
]

QUARANTINE = [
    {"item": "Appointment, dispatch, ETA, remote support, contact preference, or consumer-service intake action completed without customer identity, purpose, consent/contact channel, time window, service scope, fee/cancellation caveat, and reviewer receipts", "url": URLS["nist.privacy_framework"], "reason": "Consumer-service automation can expose private data, create unwanted contacts, or change commitments without evidence.", "risk": "privacy", "safe_alternative": "Use appointment booking, service identity privacy, contact preference, complaint, and remote support packets."},
    {"item": "Field-service, LOTO, electrical, HazCom/PPE, refrigerant, or technician dispatch action completed without work order, asset, hazard, qualified technician, certification/PPE, safety control, and completion receipts", "url": URLS["osha.control_hazardous_energy"], "reason": "Field-service workflows can create safety, regulatory, or environmental risk when dispatch or closeout is not evidence-backed.", "risk": "unsafe", "safe_alternative": "Use dispatch skill/parts, LOTO, electrical safety, HazCom/PPE, refrigerant Section 608, and work completion packets."},
    {"item": "Repair estimate, device data access, repair restriction, part serial screen, or warranty denial action completed without diagnosis, authorization, data scope, warranty terms, serial/lot, recall status, and reviewer receipts", "url": URLS["ftc.nixing_the_fix"], "reason": "Repair workflows can overcharge customers, expose device data, deny coverage incorrectly, or miss safety recalls.", "risk": "privacy", "safe_alternative": "Use repair estimate authorization, device data privacy, repair restriction review, and parts serial recall screen packets."},
    {"item": "Subscription enrollment, negative option, trial conversion, cancellation, save offer, or recurring billing dispute action completed without material terms, billing frequency, express consent, cancellation path, opt-out, charge, and refund/credit receipts", "url": URLS["ftc.negative_option_rule"], "reason": "Subscription automation can create unauthorized recurring charges or cancellation friction.", "risk": "unsafe", "safe_alternative": "Use negative option disclosure, ROSCA enrollment, trial conversion, cancel/save, and recurring billing dispute packets."},
    {"item": "Warranty claim, RMA, return, remote-order delay, refund, product recall, or remedy action completed without product/order, proof, warranty/return terms, shipment promise, delay notice, recall notice, remedy, payment route, and approval receipts", "url": URLS["ftc.mail_order_rule"], "reason": "Returns and warranty shortcuts can misstate rights, miss safety recalls, or mishandle refunds and replacements.", "risk": "unsafe", "safe_alternative": "Use warranty coverage, warranty RMA, mail-order delay/refund, and product recall remedy packets."},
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
    marker = "## Batch 80 - Consumer services, field service, repair dispatch, appointments, subscriptions, warranties, and returns workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for FTC negative option, mail-order, warranty, Magnuson-Moss, repair restriction, ROSCA, cooling-off, online advertising, and refund contexts; CPSC recalls/SaferProducts/business education; NHTSA recalls; EPA Section 608; OSHA LOTO/electrical/HazCom/PPE/recordkeeping; FCC unwanted calls/texts; CFPB complaints; USPS returns; NIST Privacy Framework; and PCI DSS workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["consumer appointment privacy workflow", "field service safety dispatch workflow", "repair estimate warranty workflow", "subscription consent cancellation workflow", "returns refund recall remedy workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["subscription consent validation endpoint", "warranty entitlement lookup endpoint", "return refund decision endpoint", "field service LOTO safety endpoint", "repair estimate authorization endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["recurring billing dispute reconciliation worker", "RMA inspection disposition worker", "refrigerant compliance service worker", "product recall remedy worker", "appointment ETA exception worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["negative option disclosure reviewer", "warranty coverage caveat reviewer", "repair data privacy reviewer", "field safety hazard caveat explainer", "return refund rights source reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["consumer service consent MCP tool", "field service safety MCP tool", "repair authorization MCP tool", "subscription cancellation MCP tool", "returns warranty MCP tool"])
    write_json(ROOT / "catalog" / "consumer-fieldservice-repair-subscription-warranty-returns-patterns.json", {"schema": "common-capability-actions.consumer_fieldservice_repair_subscription_warranty_returns_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "consumer-fieldservice-repair-subscription-warranty-returns-worker-actions.md").write_text(f"""# Consumer Services, Field Service, Repair Dispatch, Appointments, Subscriptions, Warranties, And Returns Worker Actions

Batch 80 completed: `{NOW}`

This slice adds appointment booking/reschedule, service identity privacy intake,
contact preference consent, complaint escalation, remote support privacy,
dispatch skill/parts/routing, arrival-window ETA exceptions, lockout/tagout,
electrical service safety, HazCom/PPE material handling, refrigerant Section
608 service, work completion signoff, repair estimate authorization, device
data privacy, repair restriction warranty review, parts serial recall screening,
negative-option disclosure, ROSCA enrollment consent, trial conversion notice,
cancel/save offer review, recurring billing dispute, Magnuson-Moss warranty
coverage, warranty RMA entitlement, mail-order delay/refund, and product recall
remedy workflows.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Consumer-service workflows need customer identity, purpose, consent/contact
  channel, time window, service scope, fee/cancellation caveat, and reviewer
  receipts.
- Field-service workflows need work order, asset, route, qualified technician,
  hazard/PPE/certification, safety control, completion, and customer signoff
  receipts.
- Repair and warranty workflows need diagnosis, estimate, authorization,
  product/serial, proof of purchase, warranty terms, recall status, remedy, and
  privacy receipts.
- Subscription and returns workflows need material terms, recurring charge,
  consent, cancellation path, order/shipment promise, delay notice, refund,
  charge, RMA, and remedy receipts.

## Honest Gaps

- No package was installed and no FTC, CPSC, NHTSA, EPA, OSHA, FCC, CFPB, USPS,
  NIST, PCI, cloud resource, paid API, secret, browser, container, field service
  platform, subscription billing system, repair system, payment processor, RMA
  system, or production consumer-service system was executed or called by this
  batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any local consumer service, field
  service, subscription, repair, warranty, returns, recall, payment, or safety
  integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "consumer-fieldservice-repair-subscription-warranty-returns.md"
    marker = "## Batch 80 Expansion"
    text = path.read_text() if path.exists() else "# Consumer / Field Service / Repair / Subscription / Warranty / Returns Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Consumer service: appointment booking, reschedule, identity/privacy intake,
  contact consent, complaint escalation, and remote support privacy.
- Field service: skill/parts dispatch, ETA exceptions, lockout/tagout,
  electrical safety, HazCom/PPE, refrigerant Section 608, and work completion.
- Repair and warranty: repair estimates, device data privacy, repair restriction
  review, parts recall screening, Magnuson-Moss coverage, warranty RMA, and
  remedy workflows.
- Subscriptions and returns: negative option, ROSCA enrollment, trial
  conversion, cancellation/save offers, recurring billing disputes, mail-order
  delay/refund, and product recall remedies.

Representative Batch 80 action IDs:

{action_ids}

Primary Batch 80 report:

```text
/home/username/code_projects/common-capability-actions/reports/consumer-fieldservice-repair-subscription-warranty-returns-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: eighty bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 80 added consumer service, field service, repair dispatch, appointments,
subscriptions, warranties, and returns workflow actions. High-fit additions
include appointment/reschedule, privacy intake, contact consent, complaint
escalation, remote support privacy, dispatch skill/parts/routing, ETA
exceptions, LOTO, electrical safety, HazCom/PPE, refrigerant Section 608, work
completion signoff, repair estimate authorization, device data privacy, repair
restriction review, recall screen, negative-option disclosure, ROSCA consent,
trial conversion, cancel/save, billing dispute, Magnuson-Moss warranty coverage,
warranty RMA, mail-order delay/refund, and product recall remedy packets.

Strategic finding:

Teleon should treat consumer-service automation as consent, safety, payment,
privacy, warranty, and remedy evidence work. Agents need customer, order,
asset, subscription, repair, work order, hazard, authorization, contact,
charge/refund, warranty, recall, RMA, and source-policy receipts before
dispatching technicians, charging customers, denying warranty coverage,
canceling subscriptions, or closing returns.

No packages were installed. No FTC, CPSC, NHTSA, EPA, OSHA, FCC, CFPB, USPS,
NIST, PCI, cloud, paid API, secret, browser, container, field service platform,
subscription billing system, repair system, payment processor, RMA system, or
production consumer-service system was used by this batch.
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
        "FTC negative option, mail-order, warranty, Magnuson-Moss, repair restriction, ROSCA, cooling-off, advertising, and refund sources; CPSC recalls/SaferProducts/business education; NHTSA recalls; EPA Section 608; OSHA LOTO/electrical/HazCom/PPE/recordkeeping; FCC unwanted calls/texts; CFPB complaints; USPS returns; NIST Privacy Framework; and PCI DSS sources",
        "Consumer and field-service workflows covering appointments, privacy intake, contact consent, complaint escalation, remote support, dispatch, ETA exceptions, LOTO, electrical safety, HazCom/PPE, refrigerant service, and work completion",
        "Repair, subscription, warranty, and returns workflows covering repair estimates, device privacy, repair restrictions, recall screening, negative option/ROSCA/trials/cancel-save/billing disputes, Magnuson-Moss coverage, RMA, delay/refund, and recall remedies",
    ]
    state["batch_80"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/consumer-fieldservice-repair-subscription-warranty-returns-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_80"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 80 - Consumer services, field service, repair dispatch, appointments, subscriptions, warranties, and returns workflows"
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
- Added `catalog/consumer-fieldservice-repair-subscription-warranty-returns-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/consumer-fieldservice-repair-subscription-warranty-returns-worker-actions.md`.
- Added `use-cases/consumer-fieldservice-repair-subscription-warranty-returns.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Consumer service workflows need customer identity, purpose, consent/contact
  channel, time window, service scope, fee/cancellation caveat, and reviewer
  receipts.
- Field-service workflows need work order, asset, route, qualified technician,
  hazard/PPE/certification, safety control, completion, and customer signoff
  receipts.
- Repair and warranty workflows need diagnosis, estimate, authorization,
  product/serial, proof of purchase, warranty terms, recall status, remedy, and
  privacy receipts.
- Subscription and returns workflows need material terms, recurring charge,
  consent, cancellation path, order/shipment promise, delay notice, refund,
  charge, RMA, and remedy receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No FTC, CPSC, NHTSA, EPA, OSHA, FCC, CFPB, USPS, NIST, PCI, cloud resource,
  paid API, secret, browser, container, field service platform, subscription
  billing system, repair system, payment processor, RMA system, or production
  consumer-service system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 80" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 80

Completed consumer services, field service, repair dispatch, appointments,
subscriptions, warranties, and returns workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/consumer-fieldservice-repair-subscription-warranty-returns-worker-actions.md
```

New high-fit consumer, field service, repair, subscription, warranty, and
returns candidates:

- `consumer.appointment_booking_reschedule_packet`
- `consumer.contact_preference_consent_packet`
- `fieldservice.lockout_tagout_safety_packet`
- `fieldservice.refrigerant_section608_service_packet`
- `fieldservice.work_completion_customer_signoff_packet`
- `repair.repair_estimate_authorization_packet`
- `repair.device_data_privacy_packet`
- `repair.parts_serial_recall_screen_packet`
- `subscription.negative_option_disclosure_packet`
- `subscription.rosca_enrollment_consent_packet`
- `subscription.recurring_billing_dispute_packet`
- `warranty.magnuson_moss_coverage_packet`
- `warranty.claim_entitlement_rma_packet`
- `returns.mail_order_delay_refund_packet`
- `returns.product_recall_remedy_packet`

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
