#!/usr/bin/env python3
"""Append Batch 81 home, utility, telecom, smart-home, and residential safety actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T05:47:31Z"
BATCH = 81
SLICE = "home services, utilities customer operations, telecom and cable support, broadband installs, smart home, and residential safety workflows"
NEXT_SLICE = "local commerce, marketplace services, classifieds, bookings, memberships, loyalty, and merchant operations workflows"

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
    ("fcc.broadband_labels", "FCC Broadband Consumer Labels", "https://www.fcc.gov/broadbandlabels", "FCC", "Official FCC context for broadband consumer labels, plan terms, speeds, prices, fees, and required disclosures."),
    ("fcc.consumer_complaints_center", "FCC Consumer Complaint Center", "https://consumercomplaints.fcc.gov/hc/en-us", "FCC", "Official FCC complaint context for communications services, broadband, phone, TV, accessibility, and emergency communication issues."),
    ("fcc.phone_number_porting", "FCC Number Porting", "https://www.fcc.gov/consumers/guides/porting-keeping-your-phone-number-when-you-change-providers", "FCC", "Official FCC consumer guidance for keeping a phone number when changing providers."),
    ("fcc.customer_privacy_cpni", "FCC Customer Proprietary Network Information", "https://www.fcc.gov/general/customer-proprietary-network-information", "FCC", "Official FCC context for CPNI privacy and customer telecommunications information."),
    ("fcc.cable_television", "FCC Cable Television Consumer Guide", "https://www.fcc.gov/consumers/guides/cable-television", "FCC", "Official FCC consumer guidance for cable television service, billing, and service practices."),
    ("fcc.911_e911", "FCC 911 and E911 Services", "https://www.fcc.gov/general/911-and-e911-services", "FCC", "Official FCC context for 911 and enhanced 911 service obligations and emergency communication concepts."),
    ("ftc.cooling_off_rule", "FTC Cooling-Off Rule", "https://www.ftc.gov/legal-library/browse/rules/cooling-period-sales-made-home-or-other-locations", "U.S. Federal Trade Commission", "Official FTC legal-library context for cooling-off periods for certain sales made at homes or other locations."),
    ("ftc.advertising_marketing_internet", "FTC Advertising and Marketing on the Internet", "https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road", "U.S. Federal Trade Commission", "Official FTC business guidance for online advertising, claims, disclosures, and consumer-facing offers."),
    ("ftc.negative_option_rule", "FTC Negative Option Rule", "https://www.ftc.gov/legal-library/browse/rules/negative-option-rule", "U.S. Federal Trade Commission", "Official FTC legal-library context for negative-option programs, subscriptions, recurring billing, disclosures, and cancellation practices."),
    ("ftc.mail_order_rule", "FTC Mail, Internet, or Telephone Order Merchandise Rule", "https://www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule", "U.S. Federal Trade Commission", "Official FTC legal-library context for shipment promises, delay notices, cancellation, and refunds for remote orders."),
    ("epa.lead_rrp", "EPA Renovation, Repair and Painting Program", "https://www.epa.gov/lead/renovation-repair-and-painting-program", "U.S. EPA", "Official EPA context for lead-safe renovation, repair, and painting program requirements."),
    ("epa.mold", "EPA Mold", "https://www.epa.gov/mold", "U.S. EPA", "Official EPA context for mold, moisture control, and cleanup guidance."),
    ("epa.indoor_air_quality", "EPA Indoor Air Quality", "https://www.epa.gov/indoor-air-quality-iaq", "U.S. EPA", "Official EPA context for indoor air quality and residential environmental health topics."),
    ("epa.radon", "EPA Radon", "https://www.epa.gov/radon", "U.S. EPA", "Official EPA context for radon risk, testing, and mitigation."),
    ("doe.home_energy_assessments", "DOE Energy Saver Home Energy Assessments", "https://www.energy.gov/energysaver/home-energy-assessments", "U.S. Department of Energy", "Official DOE Energy Saver context for home energy assessments and retrofit opportunity discovery."),
    ("energystar.smart_thermostats", "ENERGY STAR Smart Thermostats", "https://www.energystar.gov/products/smart_thermostats", "ENERGY STAR", "Official ENERGY STAR product context for smart thermostats, savings claims, and product setup evidence."),
    ("ready.power_outages", "Ready.gov Power Outages", "https://www.ready.gov/power-outages", "Ready.gov", "Official preparedness guidance context for power outages, generator safety, and home readiness."),
    ("usfa.smoke_alarms", "USFA Smoke Alarms", "https://www.usfa.fema.gov/prevention/home-fires/prepare-for-fire/smoke-alarms/", "U.S. Fire Administration", "Official USFA context for smoke alarm installation, testing, and home fire preparedness."),
    ("usfa.escape_planning", "USFA Escape Planning", "https://www.usfa.fema.gov/prevention/home-fires/prepare-for-fire/escape-planning/", "U.S. Fire Administration", "Official USFA context for home fire escape plans and drills."),
    ("cpsc.carbon_monoxide", "CPSC Carbon Monoxide Information Center", "https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Carbon-Monoxide-Information-Center", "U.S. Consumer Product Safety Commission", "Official CPSC context for carbon monoxide hazards, alarms, and generator safety."),
    ("cpsc.recalls", "CPSC Recalls", "https://www.cpsc.gov/Recalls", "U.S. Consumer Product Safety Commission", "Official CPSC context for consumer product recalls and recall notices."),
    ("osha.electrical", "OSHA Electrical", "https://www.osha.gov/electrical", "OSHA", "Official OSHA context for electrical safety hazards and controls."),
    ("osha.control_hazardous_energy", "OSHA Control of Hazardous Energy", "https://www.osha.gov/control-hazardous-energy", "OSHA", "Official OSHA context for lockout/tagout and control of hazardous energy during servicing and maintenance."),
    ("nist.iot_cybersecurity", "NIST Cybersecurity for IoT Program", "https://www.nist.gov/itl/applied-cybersecurity/nist-cybersecurity-iot-program", "NIST", "Official NIST context for IoT cybersecurity guidance, device baselines, and consumer-connected-device security considerations."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and privacy engineering."),
    ("pci.dss_standards", "PCI Security Standards", "https://www.pcisecuritystandards.org/standards/", "PCI Security Standards Council", "Official PCI standards context for payment card data security."),
    ("cfpb.consumer_complaints", "CFPB Consumer Complaint Database", "https://www.consumerfinance.gov/data-research/consumer-complaints/", "CFPB", "Official CFPB context for consumer complaint submission, publication, and financial-service complaint analysis."),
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
        "deterministic_first_path": str(spec.get("det", "collect_home_utility_telecom_smarthome_residential_safety_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_home_utility_telecom_smarthome_or_residential_safety_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "account_address_device_service_or_work_order_scope_recorded", "policy_safety_privacy_billing_or_service_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + customer_account_address_device_service_work_order_or_ticket_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_home_utility_telecom_smarthome_residential_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_home_utility_telecom_smarthome_or_residential_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "authorize_home_service_utility_telecom_smarthome_or_residential_safety_action_without_source_scope_and_approval_receipts",
                "expose_customer_account_address_device_location_payment_or_privacy_data_without_authorized_recipient_review",
                "treat_unreviewed_home_utility_telecom_smarthome_or_residential_safety_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "customer_account_address_device_service_or_work_order_ref", "policy_version", "review_status", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "home.service_estimate_scope_authorization_packet", "name": "Home Service Estimate Scope Authorization Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.cooling_off_rule", "ftc.advertising_marketing_internet"], "one": "Validate home-service estimates with scope, address, price/fees, cancellation/cooling-off caveat, access window, change authorization, and customer approval.", "problem": "Agents need estimate and authorization receipts before booking or expanding paid in-home work.", "receipts": ["customer_ref", "service_address", "estimate_ref", "authorization_status", "decision"], "forbidden": ["book_or_expand_home_service_without_scope_fee_cancellation_access_and_customer_authorization_receipts", "hide_cooling_off_or_cancellation_terms", "start_work_from_unapproved_verbal_scope"]},
    {"id": "home.lead_safe_renovation_rrp_packet", "name": "Lead Safe Renovation RRP Packet", "cat": "security_compliance", "score": 50, "sources": ["epa.lead_rrp"], "one": "Prepare renovation evidence with property age, disturbed surface, lead-safe/RRP applicability, contractor certification, occupant notice, containment plan, and closeout.", "problem": "Agents need lead-safe receipts before scheduling renovation, repair, or painting tasks in older housing.", "receipts": ["property_ref", "surface_scope", "rrp_applicability_status", "contractor_cert_status", "decision"], "forbidden": ["schedule_or_close_lead_disturbing_work_without_property_age_surface_scope_certification_notice_and_containment_receipts", "hide_unknown_lead_status", "treat_general_home_repair_as_lead_safe_review"]},
    {"id": "home.mold_moisture_cleanup_triage_packet", "name": "Mold Moisture Cleanup Triage Packet", "cat": "context_verification", "score": 48, "sources": ["epa.mold", "epa.indoor_air_quality"], "one": "Triage mold and moisture service requests with source of moisture, area, material, occupant concern, cleanup/remediation path, ventilation caveat, and review status.", "problem": "Agents need moisture and cleanup receipts before recommending remediation or dispatching home-service crews.", "receipts": ["property_ref", "moisture_source_status", "affected_area", "cleanup_route", "decision"], "forbidden": ["recommend_or_close_mold_cleanup_without_moisture_source_area_material_and_review_receipts", "claim_medical_safety_without_authority", "ignore_active_water_intrusion"]},
    {"id": "home.radon_test_mitigation_packet", "name": "Radon Test Mitigation Packet", "cat": "security_compliance", "score": 49, "sources": ["epa.radon"], "one": "Track radon workflows with property, test kit/lab or device, sampling period, result, mitigation threshold caveat, contractor referral, and follow-up receipt.", "problem": "Agents need radon evidence receipts before advising mitigation, retesting, or home-safety follow-up.", "receipts": ["property_ref", "test_ref", "sample_period", "result_status", "decision"], "forbidden": ["advise_radon_mitigation_or_clearance_without_test_method_period_result_and_source_receipts", "substitute_unverified_device_reading_for_reviewed_result", "hide_follow_up_test_requirement"]},
    {"id": "home.smoke_alarm_installation_test_packet", "name": "Smoke Alarm Installation Test Packet", "cat": "security_compliance", "score": 49, "sources": ["usfa.smoke_alarms"], "one": "Validate smoke alarm placement, device age, battery/power status, interconnect caveat, test date, occupant acknowledgement, and replacement/follow-up decision.", "problem": "Agents need smoke-alarm receipts before marking residential fire-safety tasks complete.", "receipts": ["property_ref", "alarm_locations", "test_status", "replacement_status", "decision"], "forbidden": ["close_smoke_alarm_task_without_location_device_age_power_test_and_replacement_receipts", "hide_failed_or_expired_alarm", "treat_photo_only_as_functional_test"]},
    {"id": "home.carbon_monoxide_generator_safety_packet", "name": "Carbon Monoxide Generator Safety Packet", "cat": "security_compliance", "score": 50, "sources": ["cpsc.carbon_monoxide", "ready.power_outages"], "one": "Review carbon monoxide and generator safety with CO alarm status, fuel-burning appliance/generator context, placement, ventilation warning, outage plan, and escalation.", "problem": "Agents need CO and generator safety receipts before sending outage guidance or closing safety checklists.", "receipts": ["property_ref", "co_alarm_status", "generator_status", "ventilation_warning_status", "decision"], "forbidden": ["send_or_close_generator_guidance_without_co_alarm_generator_location_ventilation_and_outage_receipts", "suggest_indoor_or_enclosed_generator_use", "hide_failed_co_alarm_or_symptom_escalation"]},
    {"id": "home.energy_assessment_retrofit_packet", "name": "Home Energy Assessment Retrofit Packet", "cat": "context_verification", "score": 48, "sources": ["doe.home_energy_assessments", "energystar.smart_thermostats"], "one": "Convert home energy assessment findings into retrofit candidates with building context, usage data caveat, measures, savings caveat, priority, rebate hint, and homeowner approval.", "problem": "Agents need energy-assessment receipts before proposing retrofits or automation schedules.", "receipts": ["property_ref", "assessment_ref", "measure_list", "savings_caveat_status", "decision"], "forbidden": ["recommend_or_order_energy_retrofit_without_assessment_measure_source_savings_caveat_and_owner_approval_receipts", "claim_guaranteed_savings_without evidence", "ignore_health_or_safety_precondition"]},
    {"id": "home.smart_thermostat_rebate_setup_packet", "name": "Smart Thermostat Rebate Setup Packet", "cat": "data_validation", "score": 48, "sources": ["energystar.smart_thermostats", "nist.iot_cybersecurity"], "one": "Validate smart thermostat setup with model, compatibility, utility/rebate terms, owner account, privacy/security baseline, scheduling consent, and completion receipt.", "problem": "Agents need device, rebate, and permission receipts before configuring smart-home energy controls.", "receipts": ["property_ref", "device_ref", "compatibility_status", "rebate_status", "decision"], "forbidden": ["configure_or_claim_rebate_without_device_compatibility_owner_permission_security_and_rebate_receipts", "change_schedule_without_owner_consent", "store_device_credentials_in_notes"]},
    {"id": "home.disaster_power_outage_home_safety_packet", "name": "Disaster Power Outage Home Safety Packet", "cat": "notification_alerting", "score": 49, "sources": ["ready.power_outages", "usfa.escape_planning"], "one": "Prepare outage safety notifications with household, emergency contacts, medical/equipment caveat, generator/CO warnings, communication plan, and post-outage follow-up.", "problem": "Agents need outage-safety receipts before broadcasting instructions or escalating residential safety tasks.", "receipts": ["property_ref", "household_ref", "outage_ref", "notification_status", "decision"], "forbidden": ["send_outage_safety_instructions_without_household_context_contact_scope_co_warning_and_follow_up_receipts", "omit_medical_device_or_generator_caveat", "notify_unapproved_channel"]},
    {"id": "utilities.outage_notification_restoration_credit_packet", "name": "Utility Outage Notification Restoration Credit Packet", "cat": "notification_alerting", "score": 48, "sources": ["ready.power_outages", "cfpb.consumer_complaints"], "one": "Track utility outage cases with account/service address, outage start, restoration estimate, notifications, spoilage/credit policy caveat, complaint path, and closure.", "problem": "Agents need outage and policy receipts before promising credits or closing restoration communications.", "receipts": ["account_ref", "service_address", "outage_ref", "notification_status", "decision"], "forbidden": ["promise_or_deny_outage_credit_without_account_outage_policy_notification_and_review_receipts", "hide_restoration_uncertainty", "notify_wrong_service_address_or_channel"]},
    {"id": "utilities.high_bill_usage_investigation_packet", "name": "Utility High Bill Usage Investigation Packet", "cat": "customer_support", "score": 48, "sources": ["doe.home_energy_assessments", "cfpb.consumer_complaints"], "one": "Investigate high utility bills with account, meter/read history, weather/usage context, rate/fee caveat, appliance/load clues, dispute path, and response.", "problem": "Agents need usage and source-policy receipts before explaining bills or routing disputes.", "receipts": ["account_ref", "billing_period", "meter_read_status", "usage_context_status", "decision"], "forbidden": ["explain_or_close_high_bill_case_without_meter_rate_usage_weather_and_dispute_receipts", "claim_meter_error_without_evidence", "hide_payment_or_dispute_path"]},
    {"id": "utilities.payment_arrangement_disconnect_notice_packet", "name": "Utility Payment Arrangement Disconnect Notice Packet", "cat": "finance_accounting", "score": 49, "sources": ["cfpb.consumer_complaints", "ftc.advertising_marketing_internet"], "one": "Review utility payment arrangements and disconnect notices with account, arrears, notice date, assistance/arrangement terms, payment status, communication receipt, and approval.", "problem": "Agents need payment and notice receipts before proposing arrangements or escalating disconnect-risk cases.", "receipts": ["account_ref", "arrears_status", "notice_date", "arrangement_status", "decision"], "forbidden": ["set_or_close_payment_arrangement_or_disconnect_case_without_account_notice_terms_payment_and_communication_receipts", "hide_fee_or_shutoff_timing", "collect_payment_data_outside_authorized_route"]},
    {"id": "utilities.meter_access_service_order_packet", "name": "Utility Meter Access Service Order Packet", "cat": "workflow_orchestration", "score": 47, "sources": ["osha.electrical", "nist.privacy_framework"], "one": "Coordinate meter access with service address, access permission, safety/electrical caveat, appointment window, technician identity, privacy scope, and closeout.", "problem": "Agents need access and safety receipts before dispatching meter reads, exchanges, or service orders.", "receipts": ["account_ref", "service_address", "access_permission_status", "technician_ref", "decision"], "forbidden": ["dispatch_or_close_meter_service_without_address_access_permission_safety_and_privacy_receipts", "enter_property_without_approved_access", "hide_electrical_or_locked_access_hazard"]},
    {"id": "telecom.broadband_consumer_label_offer_packet", "name": "Broadband Consumer Label Offer Packet", "cat": "legal_ops", "score": 50, "sources": ["fcc.broadband_labels", "ftc.advertising_marketing_internet"], "one": "Validate broadband offers with label, plan price, speed, fees, data terms, promo/end date, taxes caveat, and customer acknowledgement.", "problem": "Agents need label and offer receipts before recommending broadband plans or publishing offers.", "receipts": ["offer_ref", "label_ref", "price_terms_status", "speed_terms_status", "decision"], "forbidden": ["recommend_or_publish_broadband_offer_without_label_price_speed_fee_data_and_acknowledgement_receipts", "hide_promo_end_or_required_fee", "mix_stale_label_with_current_offer"]},
    {"id": "telecom.broadband_install_premise_access_packet", "name": "Broadband Install Premise Access Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["fcc.consumer_complaints_center", "osha.electrical"], "one": "Coordinate broadband installation with account, service address, premise access, equipment, technician window, wiring/electrical caveat, customer notice, and closeout.", "problem": "Agents need install and access receipts before dispatching broadband technicians or changing service appointments.", "receipts": ["account_ref", "service_address", "install_order_ref", "access_status", "decision"], "forbidden": ["dispatch_or_close_broadband_install_without_account_address_access_equipment_window_and_safety_receipts", "hide_inside_wiring_or_access_requirement", "change_service_without_customer_notice"]},
    {"id": "telecom.speed_performance_complaint_packet", "name": "Speed Performance Complaint Packet", "cat": "customer_support", "score": 48, "sources": ["fcc.consumer_complaints_center", "fcc.broadband_labels"], "one": "Analyze broadband speed/performance complaints with plan label, device/test context, outage/congestion caveat, service ticket, customer response, and escalation path.", "problem": "Agents need speed-test and plan-label receipts before promising fixes or filing complaint summaries.", "receipts": ["account_ref", "plan_label_ref", "test_context", "ticket_ref", "decision"], "forbidden": ["close_speed_complaint_without_plan_label_test_context_outage_check_ticket_and_response_receipts", "claim_guaranteed_speed_without_context", "ignore_equipment_or_wifi_caveat"]},
    {"id": "telecom.equipment_return_billing_packet", "name": "Telecom Equipment Return Billing Packet", "cat": "finance_accounting", "score": 48, "sources": ["fcc.consumer_complaints_center", "ftc.mail_order_rule"], "one": "Reconcile telecom equipment returns with device serial, return label, receipt scan, billing adjustment, non-return fee caveat, dispute status, and closeout.", "problem": "Agents need equipment and billing receipts before charging, reversing, or escalating return fees.", "receipts": ["account_ref", "device_serial", "return_label_ref", "billing_adjustment_status", "decision"], "forbidden": ["charge_or_reverse_equipment_fee_without_serial_return_tracking_billing_and_dispute_receipts", "hide_non_return_fee_or_deadline", "match_by_account_only_when_device_serial_required"]},
    {"id": "telecom.cable_tv_billing_package_change_packet", "name": "Cable TV Billing Package Change Packet", "cat": "legal_ops", "score": 48, "sources": ["fcc.cable_television", "ftc.advertising_marketing_internet"], "one": "Review cable package changes with account, channel/tier, price/fee impact, promo term, customer authorization, notice, billing effective date, and confirmation.", "problem": "Agents need package and billing receipts before changing cable service or responding to billing complaints.", "receipts": ["account_ref", "package_ref", "price_impact_status", "authorization_status", "decision"], "forbidden": ["change_or_explain_cable_package_without_package_price_promo_authorization_notice_and_billing_receipts", "hide_fee_or_channel_change", "apply_package_change_to_wrong_account"]},
    {"id": "telecom.cpni_account_auth_packet", "name": "CPNI Account Auth Packet", "cat": "security_compliance", "score": 50, "sources": ["fcc.customer_privacy_cpni", "nist.privacy_framework"], "one": "Validate telecom account access with customer identity, account role, CPNI scope, authentication method, disclosure purpose, audit log, and denial/approval.", "problem": "Agents need CPNI and identity receipts before discussing telecom account details or making service changes.", "receipts": ["account_ref", "customer_ref", "auth_status", "cpni_scope", "decision"], "forbidden": ["disclose_or_change_telecom_account_without_identity_account_role_cpni_scope_auth_and_audit_receipts", "share_call_or_service_detail_with_unauthorized_recipient", "reuse_auth_for_different_purpose"]},
    {"id": "telecom.number_porting_unlock_packet", "name": "Number Porting Unlock Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["fcc.phone_number_porting"], "one": "Coordinate phone number porting with account, number, authorization/PIN, lock status, carrier handoff, timing caveat, customer notice, and completion receipt.", "problem": "Agents need porting receipts before releasing numbers or escalating transfer issues.", "receipts": ["account_ref", "phone_number_ref", "authorization_status", "port_status", "decision"], "forbidden": ["release_or_block_number_port_without_account_number_authorization_pin_lock_and_customer_notice_receipts", "hide_porting_timing_or_service_interruption_caveat", "send_port_info_to_unauthorized_party"]},
    {"id": "telecom.emergency_911_outage_escalation_packet", "name": "Emergency 911 Outage Escalation Packet", "cat": "notification_alerting", "score": 50, "sources": ["fcc.911_e911", "ready.power_outages"], "one": "Escalate telecom emergency-service outages with affected area/account, 911/E911 impact, outage start, alternate-contact notice, restoration status, and incident receipt.", "problem": "Agents need emergency-outage receipts before issuing urgent notices or closing telecom outage incidents.", "receipts": ["incident_ref", "affected_area", "e911_impact_status", "notification_status", "decision"], "forbidden": ["close_911_or_emergency_service_outage_without_affected_area_impact_notice_restoration_and_incident_receipts", "hide_911_limitations_or_alternate_contact_path", "downgrade_emergency_escalation_without_review"]},
    {"id": "smarthome.iot_device_security_setup_packet", "name": "Smart Home IoT Device Security Setup Packet", "cat": "security_compliance", "score": 49, "sources": ["nist.iot_cybersecurity", "nist.privacy_framework"], "one": "Set up smart-home devices with owner, device identity, firmware/security baseline, network/access permissions, cloud account, data collection caveat, and approval.", "problem": "Agents need IoT security receipts before configuring connected devices or granting integrations.", "receipts": ["owner_ref", "device_ref", "firmware_status", "permission_status", "decision"], "forbidden": ["configure_iot_device_without_owner_device_firmware_permission_privacy_and_account_receipts", "store_device_or_wifi_credentials_in_notes", "grant_broad_cloud_access_without_review"]},
    {"id": "smarthome.camera_audio_privacy_handoff_packet", "name": "Smart Home Camera Audio Privacy Handoff Packet", "cat": "context_verification", "score": 49, "sources": ["nist.privacy_framework", "fcc.customer_privacy_cpni"], "one": "Review camera/audio handoff with device, location, recording mode, access users, sharing policy, notification/signage caveat, retention, and owner approval.", "problem": "Agents need recording and privacy receipts before installing, sharing, or transferring smart-home camera/audio access.", "receipts": ["owner_ref", "device_ref", "recording_mode", "authorized_users_status", "decision"], "forbidden": ["enable_or_transfer_camera_audio_without_device_location_recording_access_retention_and_owner_receipts", "share_livestream_or_recordings_with_unauthorized_user", "hide_audio_recording_or_retention_status"]},
    {"id": "residential.recall_appliance_remedy_packet", "name": "Residential Recall Appliance Remedy Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["cpsc.recalls", "cpsc.carbon_monoxide"], "one": "Coordinate appliance recall remedies with product, model/serial, hazard, notice, stop-use instruction, household contact, repair/refund/replacement route, and completion.", "problem": "Agents need appliance recall receipts before contacting households, scheduling repairs, or closing remedies.", "receipts": ["product_ref", "model_serial_ref", "recall_ref", "remedy_status", "decision"], "forbidden": ["close_appliance_recall_without_product_serial_hazard_notice_contact_and_remedy_receipts", "hide_stop_use_or_co_hazard_instruction", "substitute_remedy_without_review"]},
    {"id": "residential.home_fire_escape_plan_packet", "name": "Home Fire Escape Plan Packet", "cat": "security_compliance", "score": 48, "sources": ["usfa.escape_planning", "usfa.smoke_alarms"], "one": "Create home fire escape plans with floor/room context, exits, meeting place, occupant needs, smoke alarm test link, drill status, and review receipt.", "problem": "Agents need escape-plan receipts before marking residential preparedness tasks complete.", "receipts": ["property_ref", "occupant_context", "exit_plan_status", "drill_status", "decision"], "forbidden": ["close_escape_plan_without_floor_context_exit_meeting_place_occupant_needs_alarm_and_drill_receipts", "ignore_accessibility_or_child_elder_pet_context", "treat_generic_plan_as_household_specific"]},
]

QUARANTINE = [
    {"item": "Home service estimate, scope change, cooling-off, contractor appointment, or in-home access action completed without customer authorization, scope, price/fee/cancellation terms, access window, address, and reviewer receipts", "url": URLS["ftc.cooling_off_rule"], "reason": "Home-service automation can create paid commitments, access risk, or misleading claims without customer evidence.", "risk": "privacy", "safe_alternative": "Use home service estimate/scope authorization packets with signed scope, terms, address, access, and approval receipts."},
    {"item": "Lead/RRP, mold/moisture, radon, smoke alarm, carbon monoxide, generator, outage, or residential fire-safety action completed without address/area, source authority, test/inspection status, hazard/corrective action, and reviewer receipts", "url": URLS["epa.lead_rrp"], "reason": "Residential safety workflows can create health and life-safety risk when source evidence and task-specific checks are missing.", "risk": "unsafe", "safe_alternative": "Use lead-safe renovation, mold/moisture, radon, smoke alarm, CO/generator, outage, and escape-plan packets."},
    {"item": "Utility outage, restoration, high-bill investigation, payment arrangement, disconnect notice, or meter access action completed without customer/account, tariff/policy/source, notice window, payment/credit status, service address, and communication receipts", "url": URLS["cfpb.consumer_complaints"], "reason": "Utility operations can affect essential services, payments, credits, and property access.", "risk": "unsafe", "safe_alternative": "Use utility outage, high-bill, payment arrangement, disconnect notice, and meter-access packets."},
    {"item": "Telecom/cable/broadband install, offer, label, complaint, equipment return, CPNI auth, porting, or 911 escalation action completed without account, service address, source label/policy, device/equipment, identity/auth, and notification receipts", "url": URLS["fcc.broadband_labels"], "reason": "Telecom workflows mix regulated account privacy, billing, service access, equipment, and emergency communications.", "risk": "privacy", "safe_alternative": "Use broadband label, install, speed complaint, equipment return, cable package, CPNI, porting, and 911 outage packets."},
    {"item": "Smart-home camera, audio, security, thermostat, IoT setup, handoff, or appliance recall action completed without device identity, firmware/security baseline, account owner, permissions, recording/privacy status, recall/remedy status, and user approval receipts", "url": URLS["nist.iot_cybersecurity"], "reason": "Smart-home automation can expose household privacy, device credentials, sensor data, recordings, and safety remedies.", "risk": "privacy", "safe_alternative": "Use smart-home IoT security, camera/audio privacy handoff, smart thermostat, and residential recall remedy packets."},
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
    marker = "## Batch 81 - Home services, utilities, telecom, smart-home, and residential safety workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for FCC broadband labels, complaints, CPNI, cable TV, porting, and 911 contexts; FTC cooling-off, online advertising, negative option, and mail-order contexts; EPA lead RRP, mold, IAQ, and radon contexts; DOE and ENERGY STAR energy workflows; Ready.gov power-outage preparedness; USFA smoke alarms and escape plans; CPSC carbon monoxide and recalls; OSHA electrical and LOTO; NIST IoT/privacy; PCI DSS; and CFPB complaint contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["home service scope authorization workflow", "utility outage and bill investigation workflow", "telecom broadband label and install workflow", "smart-home device security workflow", "residential fire and CO safety workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["broadband label offer validation endpoint", "utility outage notification endpoint", "smart-home device setup receipt endpoint", "home safety checklist endpoint", "equipment return billing reconciliation endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["utility outage restoration credit worker", "telecom equipment return billing worker", "residential recall remedy worker", "home energy assessment retrofit worker", "broadband speed complaint evidence worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["home service scope caveat reviewer", "utility high bill evidence reviewer", "broadband label offer reviewer", "smart-home privacy caveat reviewer", "residential safety source reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["home service authorization MCP tool", "utility outage MCP tool", "broadband label MCP tool", "smart-home setup MCP tool", "residential safety MCP tool"])
    write_json(ROOT / "catalog" / "home-utilities-telecom-smarthome-residential-safety-patterns.json", {"schema": "common-capability-actions.home_utilities_telecom_smarthome_residential_safety_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "home-utilities-telecom-smarthome-residential-safety-worker-actions.md").write_text(f"""# Home Services, Utilities, Telecom, Smart-Home, And Residential Safety Worker Actions

Batch 81 completed: `{NOW}`

This slice adds home-service estimate authorization, lead-safe renovation,
mold/moisture triage, radon testing/mitigation, smoke-alarm testing,
carbon-monoxide/generator safety, home energy assessment, smart thermostat
rebate setup, power-outage safety, utility outage/credit, high-bill
investigation, payment arrangement/disconnect notice, meter access, broadband
consumer-label offer, broadband install access, speed-performance complaint,
equipment return billing, cable package change, CPNI account authentication,
number porting, emergency 911 outage escalation, smart-home IoT security,
camera/audio privacy handoff, appliance recall remedy, and home fire escape
plan workflows.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Home-service workflows need service address, scope, estimate, fee,
  cancellation/cooling-off caveat, property access, hazard context, and customer
  approval receipts.
- Utility workflows need account, service address, outage/meter/bill evidence,
  notice window, payment or credit status, source policy, and communication
  receipts.
- Telecom workflows need account identity, CPNI scope, broadband label, service
  address, equipment serial, plan terms, porting authorization, and emergency
  communication receipts.
- Smart-home and residential safety workflows need device identity, owner
  account, firmware/security baseline, recording/privacy status, recall/remedy
  state, hazard/test evidence, and user approval receipts.

## Honest Gaps

- No package was installed and no FCC, FTC, EPA, DOE, ENERGY STAR, Ready.gov,
  USFA, CPSC, OSHA, NIST, PCI, CFPB, cloud resource, paid API, secret, browser,
  container, utility, telecom provider, broadband provider, contractor platform,
  smart-home account, payment processor, or production residential-safety system
  was executed or called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any local utility, telecom, broadband,
  home-service, smart-home, or residential-safety integration is configured or
  healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "home-utilities-telecom-smarthome-residential-safety.md"
    marker = "## Batch 81 Expansion"
    text = path.read_text() if path.exists() else "# Home / Utilities / Telecom / Smart-Home / Residential Safety Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Home services: estimate/scope authorization, lead-safe renovation,
  mold/moisture triage, radon testing, smoke alarms, CO/generator safety,
  energy assessment, and thermostat rebate setup.
- Utilities: outage/restoration credit, high-bill investigation, payment
  arrangement/disconnect notice, and meter access service orders.
- Telecom and cable: broadband consumer labels, installs, speed complaints,
  equipment returns, package changes, CPNI authentication, number porting, and
  911 outage escalation.
- Smart-home and residential safety: IoT security setup, camera/audio privacy
  handoff, appliance recall remedies, and home fire escape plans.

Representative Batch 81 action IDs:

{action_ids}

Primary Batch 81 report:

```text
/home/username/code_projects/common-capability-actions/reports/home-utilities-telecom-smarthome-residential-safety-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: eighty-one bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 81 added home services, utilities customer operations, telecom and cable
support, broadband installs, smart-home, and residential safety workflow
actions. High-fit additions include home service estimate authorization,
lead-safe renovation, mold/moisture triage, radon testing, smoke alarms,
carbon-monoxide/generator safety, energy assessment, smart thermostat rebate
setup, utility outage/credit, high-bill investigation, payment arrangement,
meter access, broadband label offer, broadband install access, speed complaint,
equipment return billing, cable package change, CPNI account auth, number
porting, 911 outage escalation, IoT device security, camera/audio privacy,
appliance recall remedy, and home fire escape plan packets.

Strategic finding:

Teleon should treat home, utility, telecom, smart-home, and residential-safety
automation as receipt-heavy consumer operations. Agents need account, service
address, device, property, hazard, plan label, identity/auth, consent,
payment/credit, policy/source, notice, and human-review receipts before
changing services, dispatching technicians, configuring devices, promising
credits, handling telecom account details, or closing safety workflows.

No packages were installed. No FCC, FTC, EPA, DOE, ENERGY STAR, Ready.gov,
USFA, CPSC, OSHA, NIST, PCI, CFPB, cloud, paid API, secret, browser, container,
utility, telecom provider, broadband provider, contractor platform, smart-home
account, payment processor, or production residential-safety system was used by
this batch.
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
        "FCC broadband labels, consumer complaints, CPNI, cable television, number porting, and 911/E911 sources; FTC cooling-off, online advertising, negative option, and mail-order sources; EPA lead RRP, mold, IAQ, and radon; DOE home energy assessments; ENERGY STAR smart thermostats; Ready.gov power outages; USFA smoke alarms and escape plans; CPSC carbon monoxide and recalls; OSHA electrical/LOTO; NIST IoT/privacy; PCI DSS; and CFPB complaints",
        "Home and residential safety workflows covering service estimates, lead-safe renovation, mold/moisture, radon, smoke alarms, carbon monoxide/generators, energy assessments, thermostats, outage safety, appliance recalls, and fire escape plans",
        "Utility, telecom, cable, broadband, and smart-home workflows covering outage/credits, high bills, payment arrangements, meter access, broadband labels, installs, speed complaints, equipment returns, cable package changes, CPNI auth, number porting, 911 outages, IoT setup, and camera/audio privacy",
    ]
    state["batch_81"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/home-utilities-telecom-smarthome-residential-safety-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_81"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 81 - Home services, utilities, telecom, smart-home, and residential safety workflows"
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
- Added `catalog/home-utilities-telecom-smarthome-residential-safety-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/home-utilities-telecom-smarthome-residential-safety-worker-actions.md`.
- Added `use-cases/home-utilities-telecom-smarthome-residential-safety.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Home-service workflows need service address, scope, estimate, fee,
  cancellation/cooling-off caveat, access window, hazard context, and customer
  authorization receipts.
- Utility workflows need account, service address, outage/meter/bill evidence,
  notice window, payment/credit status, source policy, and communication
  receipts.
- Telecom workflows need identity/auth, CPNI scope, broadband label, service
  address, equipment serial, plan terms, porting authorization, and emergency
  communication receipts.
- Smart-home and residential safety workflows need device identity, owner
  account, firmware/security baseline, recording/privacy status, recall/remedy
  state, hazard/test evidence, and user approval receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No FCC, FTC, EPA, DOE, ENERGY STAR, Ready.gov, USFA, CPSC, OSHA, NIST, PCI,
  CFPB, cloud resource, paid API, secret, browser, container, utility, telecom
  provider, broadband provider, contractor platform, smart-home account, payment
  processor, or production residential-safety system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 81" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 81

Completed home services, utilities customer operations, telecom and cable
support, broadband installs, smart-home, and residential safety workflow
research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/home-utilities-telecom-smarthome-residential-safety-worker-actions.md
```

New high-fit home, utility, telecom, smart-home, and residential safety
candidates:

- `home.service_estimate_scope_authorization_packet`
- `home.lead_safe_renovation_rrp_packet`
- `home.carbon_monoxide_generator_safety_packet`
- `home.energy_assessment_retrofit_packet`
- `utilities.outage_notification_restoration_credit_packet`
- `utilities.high_bill_usage_investigation_packet`
- `utilities.payment_arrangement_disconnect_notice_packet`
- `telecom.broadband_consumer_label_offer_packet`
- `telecom.broadband_install_premise_access_packet`
- `telecom.cpni_account_auth_packet`
- `telecom.number_porting_unlock_packet`
- `telecom.emergency_911_outage_escalation_packet`
- `smarthome.iot_device_security_setup_packet`
- `smarthome.camera_audio_privacy_handoff_packet`
- `residential.recall_appliance_remedy_packet`
- `residential.home_fire_escape_plan_packet`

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
