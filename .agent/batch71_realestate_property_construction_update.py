#!/usr/bin/env python3
"""Append Batch 71 real estate, property, construction, facilities, tenant, and asset lifecycle actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T04:05:43Z"
BATCH = 71
SLICE = "real estate, property management, construction operations, facilities maintenance, tenant services, and asset lifecycle workflows"
NEXT_SLICE = "transportation, mobility, transit operations, fleet services, parking, tolling, route planning, and micromobility workflows"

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
    ("reso.data_dictionary", "RESO Data Dictionary", "https://www.reso.org/data-dictionary/", "RESO", "Official RESO context for standardized real-estate listing, property, member, media, and transaction fields."),
    ("reso.web_api", "RESO Web API", "https://www.reso.org/web-api/", "RESO", "Official RESO context for real-estate API transport and standardized listing-data exchange."),
    ("oscre.standards", "OSCRE Industry Data Model Standards", "https://www.oscre.org/standards/", "OSCRE", "Official OSCRE context for real estate, occupancy, lease, property, space, asset, and facilities data standards."),
    ("hud.fair_housing_act", "HUD Fair Housing Act Overview", "https://www.hud.gov/program_offices/fair_housing_equal_opp/fair_housing_act_overview", "HUD", "Official HUD context for fair-housing protections, housing access, advertising, and accommodation-sensitive decisions."),
    ("hud.nspire_standards", "HUD NSPIRE Standards", "https://www.hud.gov/program_offices/public_indian_housing/reac/nspire/standards", "HUD", "Official HUD context for physical inspection standards and property-condition assessment."),
    ("ftc.consumer_reports_landlords", "FTC Using Consumer Reports: What Landlords Need to Know", "https://www.ftc.gov/business-guidance/resources/using-consumer-reports-what-landlords-need-know", "FTC", "Official FTC context for landlord use of consumer reports, tenant screening, and adverse-action duties."),
    ("cfpb.consumer_reports", "CFPB Consumer Reporting Companies", "https://www.consumerfinance.gov/consumer-tools/credit-reports-and-scores/consumer-reporting-companies/", "CFPB", "Official CFPB context for consumer reporting companies and report sources."),
    ("procore.rest_api", "Procore REST API Overview", "https://developers.procore.com/documentation/rest-api-overview", "Procore", "Official Procore context for construction project APIs and REST patterns."),
    ("autodesk.acc_api", "Autodesk Construction Cloud API", "https://aps.autodesk.com/developer/overview/construction-cloud-api", "Autodesk Platform Services", "Official Autodesk context for Construction Cloud APIs, project data, issues, files, and model workflows."),
    ("buildingsmart.ifc", "buildingSMART IFC", "https://technical.buildingsmart.org/standards/ifc/", "buildingSMART International", "Official buildingSMART context for Industry Foundation Classes and BIM data exchange."),
    ("buildingsmart.bcf", "buildingSMART BCF", "https://technical.buildingsmart.org/standards/bcf/", "buildingSMART International", "Official buildingSMART context for BIM Collaboration Format issues and model coordination."),
    ("nibs.cobie", "NIBS COBie", "https://www.nibs.org/projects/cobie", "National Institute of Building Sciences", "Official NIBS context for Construction-Operations Building information exchange."),
    ("energy_star.portfolio_manager_webservices", "ENERGY STAR Portfolio Manager Web Services", "https://portfoliomanager.energystar.gov/webservices/home", "ENERGY STAR", "Official Portfolio Manager web-services context for properties, meters, benchmarking, and energy/water data exchange."),
    ("project_haystack.docs", "Project Haystack Documentation", "https://project-haystack.org/doc/docHaystack/Overview", "Project Haystack", "Official Project Haystack context for semantic tagging of building equipment, points, sensors, and operational data."),
    ("brick.schema", "Brick Schema", "https://docs.brickschema.org/", "Brick Schema", "Official Brick Schema context for building metadata, equipment, locations, sensors, points, and relationships."),
    ("openadr.specifications", "OpenADR Specifications", "https://www.openadr.org/specification", "OpenADR Alliance", "Official OpenADR context for demand-response event communication and energy-grid interaction."),
    ("osha.recordkeeping_forms", "OSHA Recordkeeping Forms", "https://www.osha.gov/recordkeeping/forms", "OSHA", "Official OSHA context for incident recordkeeping forms and workplace injury/illness reporting."),
    ("epa.indoor_air_quality", "EPA Indoor Air Quality", "https://www.epa.gov/indoor-air-quality-iaq", "EPA", "Official EPA context for indoor air quality, building health, and IAQ guidance."),
    ("iso.asset_management_55001", "ISO 55001 Asset Management", "https://www.iso.org/standard/55089.html", "ISO", "Official ISO context for asset-management system requirements."),
    ("ifma.fm_body_of_knowledge", "IFMA Facility Management Body of Knowledge", "https://www.ifma.org/resources/fm-bok/", "IFMA", "Official IFMA context for facility-management practice areas and operational knowledge."),
    ("cisa.facility_security", "CISA Security of Soft Targets and Crowded Places", "https://www.cisa.gov/topics/physical-security/security-soft-targets-and-crowded-places", "CISA", "Official CISA context for physical security planning and facility risk awareness."),
    ("epa.energystar_buildings", "ENERGY STAR Buildings and Plants", "https://www.energystar.gov/buildings", "ENERGY STAR", "Official ENERGY STAR context for building energy performance and benchmarking programs."),
    ("nist.cyber_physical_systems", "NIST Cyber-Physical Systems", "https://www.nist.gov/cps", "NIST", "Official NIST context for cyber-physical systems and connected building/operational technology concerns."),
    ("ibc.icc_codes", "International Code Council Codes", "https://www.iccsafe.org/products-and-services/i-codes/2018-i-codes/ibc/", "ICC", "Official ICC context for model building-code references."),
    ("gs1.epcis", "GS1 EPCIS Standard", "https://www.gs1.org/standards/epcis", "GS1", "Official GS1 context for Electronic Product Code Information Services and custody/event traceability."),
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
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_property_construction_facilities_asset_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_property_construction_tenant_or_facility_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "property_project_asset_or_tenant_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "portfolio_property_project_asset_or_tenant_ref + normalized_record_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_property_facility_refresh_with_same_idempotency_key_and_source_hash")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_property_construction_facility_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "publish_list_screen_lease_build_repair_or_dispose_without_source_policy_and_approval_receipts",
                "change_physical_space_work_order_or_asset_state_without_safety_owner_and_closure_evidence",
                "share_tenant_applicant_or_building_security_data_without_privacy_scope_and_authorized_recipient_review",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "property_project_asset_or_tenant_ref", "scope_ref", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "realestate.listing_compliance_publish_packet", "name": "Listing Compliance Publish Packet", "cat": "security_compliance", "score": 50, "sources": ["reso.data_dictionary", "reso.web_api", "hud.fair_housing_act"], "one": "Gate listing publication with property fields, media, price/status, broker/source authority, fair-housing language, attribution, and update receipt.", "problem": "Agents need listing receipts before publishing or syndicating property marketing data.", "receipts": ["listing_ref", "property_ref", "source_authority", "fair_housing_status", "decision"], "forbidden": ["publish_listing_without_broker_source_and_fair_housing_review", "hide_stale_status_or_price", "reuse_media_without_rights"]},
    {"id": "realestate.offer_disclosure_deadline_packet", "name": "Offer Disclosure Deadline Packet", "cat": "legal_ops", "score": 48, "sources": ["reso.data_dictionary", "hud.fair_housing_act"], "one": "Track offer, contingency, disclosure, counter, signature, expiration, fair-housing caveat, and agent/broker review status.", "problem": "Agents need offer/deadline receipts before reminders, summaries, or transaction-status updates.", "receipts": ["offer_ref", "listing_ref", "deadline_count", "disclosure_status", "decision"], "forbidden": ["advise_on_offer_or_deadline_without_transaction_source_and_review", "hide_contingency_or_disclosure_gap", "send_unapproved_negotiation_message"]},
    {"id": "property.rent_roll_reconciliation_packet", "name": "Rent Roll Reconciliation Packet", "cat": "finance_accounting", "score": 49, "sources": ["oscre.standards", "hud.fair_housing_act"], "one": "Reconcile rent rolls with units, tenants, lease terms, charges, concessions, balances, occupancy status, deposits, and accounting period.", "problem": "Agents need rent-roll receipts before reporting NOI, arrears, vacancy, or tenant financial state.", "receipts": ["property_ref", "period_ref", "unit_count", "balance_variance", "decision"], "forbidden": ["report_rent_roll_without_unit_lease_and_balance_reconciliation", "hide_concession_or_occupancy_caveat", "expose_tenant_financial_data_without_scope"]},
    {"id": "property.lease_abstract_obligation_packet", "name": "Lease Abstract Obligation Packet", "cat": "document_decomposition", "score": 49, "sources": ["oscre.standards", "hud.fair_housing_act"], "one": "Extract lease obligations with parties, premises, term, rent, options, notices, maintenance, insurance, restrictions, renewal, and reviewer caveats.", "problem": "Agents need lease receipts before calculating obligations, notices, or tenant/landlord duties.", "receipts": ["lease_ref", "party_count", "obligation_count", "option_count", "decision"], "forbidden": ["treat_unreviewed_lease_summary_as_legal_advice", "hide_option_notice_or_maintenance_clause", "apply_clause_to_wrong_unit_or_party"]},
    {"id": "property.tenant_screening_adverse_action_packet", "name": "Tenant Screening Adverse Action Packet", "cat": "legal_ops", "score": 50, "sources": ["ftc.consumer_reports_landlords", "cfpb.consumer_reports", "hud.fair_housing_act"], "one": "Gate tenant screening decisions with applicant, consumer-report source, criteria, adverse-action notice, dispute path, fair-housing review, and approval.", "problem": "Agents need screening receipts before denial, conditional approval, or applicant communication.", "receipts": ["applicant_ref", "screening_source_ref", "criteria_ref", "notice_status", "decision"], "forbidden": ["deny_or_condition_application_without_screening_and_notice_receipts", "discriminate_or_proxy_sensitive_class", "hide_dispute_or_report_source"]},
    {"id": "property.move_in_condition_packet", "name": "Move-In Condition Packet", "cat": "data_validation", "score": 48, "sources": ["hud.nspire_standards", "oscre.standards"], "one": "Record move-in condition with unit, inspection checklist, photos, meter/key handoff, defects, tenant acknowledgement, and repair commitments.", "problem": "Agents need move-in receipts before occupancy, work orders, or deposit baseline records.", "receipts": ["unit_ref", "tenant_ref", "inspection_ref", "defect_count", "decision"], "forbidden": ["mark_unit_move_in_ready_without_condition_and_acknowledgement_receipt", "hide_open_defects_or_safety_items", "attach_photos_to_wrong_unit"]},
    {"id": "property.move_out_security_deposit_packet", "name": "Move-Out Security Deposit Packet", "cat": "finance_accounting", "score": 49, "sources": ["hud.nspire_standards", "oscre.standards"], "one": "Prepare move-out and deposit disposition with condition delta, charges, receipts, legal deadlines, forwarding address, approvals, and dispute path.", "problem": "Agents need deposit receipts before sending deductions, refunds, or closeout notices.", "receipts": ["lease_ref", "move_out_ref", "deposit_ref", "deduction_count", "decision"], "forbidden": ["withhold_deposit_without_condition_delta_and_charge_receipts", "miss_deadline_or_notice_requirement", "hide_dispute_or_refund_state"]},
    {"id": "tenant.maintenance_request_sla_packet", "name": "Tenant Maintenance Request SLA Packet", "cat": "customer_support", "score": 49, "sources": ["oscre.standards", "ifma.fm_body_of_knowledge"], "one": "Route tenant maintenance requests with unit, issue category, urgency, access permission, SLA, vendor/tech assignment, status updates, and closure evidence.", "problem": "Agents need tenant maintenance receipts before dispatch, escalation, or tenant communication.", "receipts": ["request_ref", "unit_ref", "urgency", "sla_status", "decision"], "forbidden": ["dispatch_or_close_request_without_scope_access_and_closure_receipts", "ignore_health_safety_urgency", "send_unapproved_tenant_notice"]},
    {"id": "tenant.reasonable_accommodation_request_packet", "name": "Reasonable Accommodation Request Packet", "cat": "human_approval_review", "score": 50, "sources": ["hud.fair_housing_act", "oscre.standards"], "one": "Handle accommodation requests with tenant/applicant, requested change, documentation boundary, property impact, interactive-process notes, privacy, and decision.", "problem": "Agents need fair-housing receipts before accepting, denying, or communicating accommodation decisions.", "receipts": ["request_ref", "tenant_or_applicant_ref", "accommodation_scope", "reviewer_ref", "decision"], "forbidden": ["approve_or_deny_accommodation_without_human_review_and_privacy_scope", "request_excess_medical_detail", "retaliate_or_disclose_sensitive_context"]},
    {"id": "tenant.lease_renewal_notice_packet", "name": "Lease Renewal Notice Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["oscre.standards", "hud.fair_housing_act"], "one": "Prepare renewal packets with lease dates, notice window, rent change, options, local policy caveats, tenant preference, owner approval, and delivery receipt.", "problem": "Agents need renewal receipts before sending tenant notices or changing lease terms.", "receipts": ["lease_ref", "tenant_ref", "notice_window", "rent_change", "decision"], "forbidden": ["send_renewal_or_nonrenewal_notice_without_lease_deadline_and_owner_review", "hide_rent_or_option_change", "violate_fair_housing_or_local_policy"]},
    {"id": "tenant.rent_delinquency_payment_plan_packet", "name": "Rent Delinquency Payment Plan Packet", "cat": "finance_accounting", "score": 48, "sources": ["oscre.standards", "hud.fair_housing_act"], "one": "Review rent delinquency with ledger, notices, payment plan terms, assistance referrals, hardship notes, fees, legal hold, and owner approval.", "problem": "Agents need delinquency receipts before tenant outreach, payment plans, or escalation.", "receipts": ["tenant_ref", "ledger_ref", "delinquency_amount", "plan_status", "decision"], "forbidden": ["send_collection_or_payment_plan_without_ledger_and_policy_review", "hide_assistance_or_hardship_context", "escalate_legal_action_without_approval"]},
    {"id": "construction.rfi_response_due_packet", "name": "Construction RFI Response Due Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["procore.rest_api", "autodesk.acc_api"], "one": "Track RFIs with project, spec/drawing refs, question, responsible contractor/designer, due date, impacts, answer, and distribution status.", "problem": "Agents need RFI receipts before reminders, schedule-impact notes, or response publication.", "receipts": ["project_ref", "rfi_ref", "due_date", "impact_status", "decision"], "forbidden": ["publish_rfi_answer_without_responsible_reviewer_and_distribution_receipt", "hide_cost_or_schedule_impact", "route_to_wrong_drawing_or_spec"]},
    {"id": "construction.submittal_review_gate_packet", "name": "Construction Submittal Review Gate Packet", "cat": "human_approval_review", "score": 49, "sources": ["procore.rest_api", "autodesk.acc_api"], "one": "Gate submittals with spec section, package, version, reviewer, status, comments, resubmittal cycle, distribution, and procurement impact.", "problem": "Agents need submittal receipts before approving, rejecting, or releasing procurement/install steps.", "receipts": ["project_ref", "submittal_ref", "spec_ref", "review_status", "decision"], "forbidden": ["approve_or_reject_submittal_without_reviewer_and_version_receipt", "hide_resubmittal_or_exception", "release_installation_from_unapproved_submittal"]},
    {"id": "construction.change_order_exposure_packet", "name": "Construction Change Order Exposure Packet", "cat": "finance_accounting", "score": 50, "sources": ["procore.rest_api", "autodesk.acc_api"], "one": "Assemble change exposure with scope, cost estimate, schedule impact, related RFIs/submittals, contract line, contingency, approvals, and status.", "problem": "Agents need change-order receipts before committing cost, schedule, or contract changes.", "receipts": ["project_ref", "change_ref", "cost_impact", "schedule_impact", "decision"], "forbidden": ["commit_change_without_scope_cost_schedule_and_approval_receipts", "hide_contingency_or_pending_status", "double_count_related_change_event"]},
    {"id": "construction.daily_log_safety_packet", "name": "Construction Daily Log Safety Packet", "cat": "data_ingestion", "score": 48, "sources": ["procore.rest_api", "osha.recordkeeping_forms"], "one": "Capture daily logs with crews, weather, deliveries, equipment, safety incidents, observations, visitors, work performed, and superintendent approval.", "problem": "Agents need daily-log receipts before progress reports, claims, or safety follow-up.", "receipts": ["project_ref", "daily_log_ref", "crew_count", "incident_count", "decision"], "forbidden": ["publish_daily_log_without_superintendent_or_safety_review", "hide_incident_or_near_miss", "invent_progress_or_attendance"]},
    {"id": "construction.punch_list_closeout_packet", "name": "Construction Punch List Closeout Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["procore.rest_api", "autodesk.acc_api"], "one": "Close punch items with location, trade, photos, deficiency, assignee, due date, verification, owner/architect signoff, and warranty handoff.", "problem": "Agents need punch-list receipts before substantial completion or closeout claims.", "receipts": ["project_ref", "punch_item_ref", "trade_ref", "verification_status", "decision"], "forbidden": ["close_punch_item_without_verification_and_signoff", "hide_open_deficiency_or_photo_gap", "assign_to_wrong_trade_or_location"]},
    {"id": "construction.bim_bcf_issue_packet", "name": "BIM BCF Issue Packet", "cat": "data_validation", "score": 48, "sources": ["buildingsmart.bcf", "autodesk.acc_api"], "one": "Track BIM coordination issues with viewpoints, components, comments, priority, assignee, status, model version, and resolution evidence.", "problem": "Agents need BCF receipts before claiming model coordination issues are resolved.", "receipts": ["model_ref", "bcf_issue_ref", "component_count", "status", "decision"], "forbidden": ["close_bim_issue_without_model_version_and_viewpoint_receipt", "hide_unresolved_clash_or_comment", "assign_issue_to_wrong_discipline"]},
    {"id": "construction.ifc_model_handover_packet", "name": "IFC Model Handover Packet", "cat": "data_validation", "score": 49, "sources": ["buildingsmart.ifc", "nibs.cobie", "autodesk.acc_api"], "one": "Validate IFC handover with model version, spaces, systems, elements, classifications, property sets, validation errors, and owner acceptance.", "problem": "Agents need model-handover receipts before FM ingestion or asset registry updates.", "receipts": ["model_ref", "ifc_version", "element_count", "validation_status", "decision"], "forbidden": ["accept_model_handover_without_version_and_validation_receipts", "hide_missing_asset_or_space_data", "ingest_unreviewed_model_to_operations"]},
    {"id": "facilities.cobie_asset_handover_packet", "name": "COBie Asset Handover Packet", "cat": "data_ingestion", "score": 49, "sources": ["nibs.cobie", "buildingsmart.ifc", "iso.asset_management_55001"], "one": "Ingest COBie handover data with facilities, floors, spaces, systems, types, components, warranties, spares, contacts, and acceptance status.", "problem": "Agents need COBie receipts before creating operational asset registries or PM schedules.", "receipts": ["handover_ref", "facility_ref", "component_count", "warranty_count", "decision"], "forbidden": ["ingest_asset_register_without_handover_validation", "drop_warranty_spare_or_contact_data", "accept_unmapped_spaces_or_components"]},
    {"id": "facilities.bms_point_mapping_packet", "name": "BMS Point Mapping Packet", "cat": "context_verification", "score": 49, "sources": ["project_haystack.docs", "brick.schema", "nist.cyber_physical_systems"], "one": "Map building-management points to equipment, sensors, zones, units, tags, relationships, control intent, and OT/security review.", "problem": "Agents need point-mapping receipts before analytics, alarms, or automation against building systems.", "receipts": ["building_ref", "point_count", "equipment_ref", "tag_status", "decision"], "forbidden": ["control_or_analyze_bms_points_without_semantic_and_security_receipts", "mix_sensor_units_or_zones", "expose_ot_topology_without_review"]},
    {"id": "facilities.hvac_alarm_fault_triage_packet", "name": "HVAC Alarm Fault Triage Packet", "cat": "notification_alerting", "score": 49, "sources": ["project_haystack.docs", "brick.schema", "energy_star.portfolio_manager_webservices"], "one": "Triage HVAC faults with equipment, points, alarm threshold, occupancy/energy context, priority, work order, override state, and resolution receipt.", "problem": "Agents need HVAC-fault receipts before dispatching, suppressing alarms, or recommending control changes.", "receipts": ["equipment_ref", "alarm_ref", "priority", "work_order_ref", "decision"], "forbidden": ["suppress_or_act_on_alarm_without_point_equipment_and_owner_review", "ignore_occupancy_or_safety_context", "recommend_control_change_without_approval"]},
    {"id": "facilities.iaq_exception_review_packet", "name": "IAQ Exception Review Packet", "cat": "security_compliance", "score": 48, "sources": ["epa.indoor_air_quality", "project_haystack.docs", "brick.schema"], "one": "Review indoor-air-quality exceptions with sensors, zones, thresholds, occupancy, ventilation context, work order, notification scope, and reviewer decision.", "problem": "Agents need IAQ receipts before resident/employee notices, remediation, or trend claims.", "receipts": ["zone_ref", "sensor_ref", "threshold_ref", "occupancy_context", "decision"], "forbidden": ["claim_iaq_problem_or_resolution_without_sensor_zone_and_review_receipts", "ignore_calibration_or_context", "send_health_notice_without_approval"]},
    {"id": "facilities.demand_response_event_packet", "name": "Demand Response Event Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["openadr.specifications", "energy_star.portfolio_manager_webservices"], "one": "Handle demand-response events with site, meters, event window, baseline, shed strategy, occupant constraints, opt-out/override, and settlement receipt.", "problem": "Agents need demand-response receipts before scheduling load shed or reporting event performance.", "receipts": ["site_ref", "event_ref", "meter_ref", "shed_target", "decision"], "forbidden": ["execute_or_report_demand_response_without_event_baseline_and_override_receipts", "ignore_occupant_safety_or_comfort", "hide_opt_out_or_settlement_caveat"]},
    {"id": "asset.warranty_claim_evidence_packet", "name": "Warranty Claim Evidence Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["nibs.cobie", "iso.asset_management_55001", "gs1.epcis"], "one": "Prepare warranty claims with asset, serial/lot, installation date, warranty terms, failure evidence, maintenance history, custody, and claim decision.", "problem": "Agents need warranty receipts before filing claims or replacing assets under coverage.", "receipts": ["asset_ref", "warranty_ref", "failure_ref", "custody_status", "decision"], "forbidden": ["file_claim_without_asset_serial_warranty_and_failure_receipts", "hide_maintenance_or_custody_gap", "reuse_claim_evidence_for_wrong_asset"]},
    {"id": "asset.capex_renewal_prioritization_packet", "name": "Capex Renewal Prioritization Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["iso.asset_management_55001", "energy_star.portfolio_manager_webservices", "ifma.fm_body_of_knowledge"], "one": "Rank renewal candidates with asset condition, age, risk, energy impact, downtime, maintenance cost, compliance, budget scenario, and reviewer decision.", "problem": "Agents need capex evidence receipts before recommending renewals or capital budgets.", "receipts": ["portfolio_ref", "asset_ref", "risk_score", "budget_scenario", "decision"], "forbidden": ["recommend_capex_without_condition_risk_cost_and_owner_review", "hide_compliance_or_downtime_context", "overstate_energy_or_savings_impact"]},
]

QUARANTINE = [
    {"item": "real-estate listing, offer, disclosure, lease, rent roll, screening, or tenant notice action completed without source authority, fair-housing review, legal deadline, privacy scope, and broker/owner approval", "url": URLS["hud.fair_housing_act"], "reason": "Real-estate and tenant actions can affect housing access, legal rights, financial obligations, and protected-class risk.", "risk": "privacy", "safe_alternative": "Use listing compliance, offer disclosure, rent roll, lease abstract, tenant screening, renewal, and delinquency packets."},
    {"item": "move-in, move-out, deposit, tenant maintenance, accommodation, or repair communication closed without inspection, condition, access, health/safety, privacy, deadline, and dispute receipts", "url": URLS["hud.nspire_standards"], "reason": "Property operations affect habitability, tenant privacy, deposits, and safety obligations.", "risk": "unsafe", "safe_alternative": "Use move-in condition, move-out deposit, maintenance SLA, and accommodation packets."},
    {"item": "construction RFI, submittal, change order, daily log, punch item, BIM issue, or model handover changed or closed without version, reviewer, scope, cost/schedule, safety, and distribution receipts", "url": URLS["procore.rest_api"], "reason": "Construction workflow shortcuts can create cost, schedule, quality, contract, and safety exposure.", "risk": "unsafe", "safe_alternative": "Use RFI, submittal, change order, daily log, punch list, BCF issue, and IFC handover packets."},
    {"item": "building controls, HVAC alarms, IAQ, demand response, or operational point mappings acted on without point/equipment semantics, calibration/context, OT/security, occupant, and owner receipts", "url": URLS["project_haystack.docs"], "reason": "Facilities automation touches physical systems, occupant health/comfort, energy cost, and operational technology.", "risk": "unsafe", "safe_alternative": "Use BMS point mapping, HVAC fault triage, IAQ exception, and demand-response packets."},
    {"item": "asset handover, warranty claim, disposal, renewal, or capex prioritization performed without asset identity, custody, warranty, condition, risk, cost, compliance, and owner evidence", "url": URLS["iso.asset_management_55001"], "reason": "Asset lifecycle decisions affect custody, compliance, budgets, operational continuity, and accounting.", "risk": "unsafe", "safe_alternative": "Use COBie asset handover, warranty claim, and capex renewal prioritization packets."},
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
    marker = "## Batch 71 - Real estate, property management, construction operations, facilities maintenance, tenant services, and asset lifecycle workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for listings, leases, tenant services, construction project controls, BIM handover, facilities, building controls, energy, IAQ, and asset lifecycle workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["property lease tenant operations workflow", "construction RFI submittal change workflow", "BIM IFC COBie handover workflow", "building controls alarm workflow", "asset warranty capex lifecycle workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["listing compliance endpoint", "tenant maintenance SLA endpoint", "construction RFI deadline endpoint", "BMS point mapping endpoint", "asset warranty evidence endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["rent roll reconciliation worker", "lease obligation extraction worker", "IFC COBie ingestion worker", "HVAC fault triage worker", "capex renewal scoring worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["lease obligation caveat reviewer", "construction change impact summarizer", "tenant communication policy reviewer", "BIM issue closeout reviewer", "capex prioritization evidence explainer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["property lease MCP tool", "construction project controls MCP tool", "BIM handover MCP tool", "facilities BMS MCP tool", "asset lifecycle MCP tool"])
    write_json(ROOT / "catalog" / "realestate-property-construction-facilities-tenant-asset-patterns.json", {"schema": "common-capability-actions.realestate_property_construction_facilities_tenant_asset_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "realestate-property-construction-facilities-tenant-asset-worker-actions.md").write_text(f"""# Real Estate, Property Management, Construction, Facilities, Tenant Services, And Asset Lifecycle Worker Actions

Batch completed: `{NOW}`

This slice adds listing compliance, offer/disclosure deadlines, rent rolls,
lease abstract obligations, tenant screening, move-in/move-out condition and
deposit handling, tenant maintenance, accommodations, renewals, delinquency,
construction RFIs, submittals, change exposure, daily logs, punch lists, BCF
issues, IFC/COBie handover, BMS point mapping, HVAC alarms, IAQ exceptions,
demand response, warranty claims, and capex renewal prioritization.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Property workflows need source authority, fair-housing review, legal
  deadline, privacy, financial, and owner/broker approval receipts.
- Construction workflows need version, reviewer, distribution, cost, schedule,
  safety, and closeout receipts before project-control actions mutate state.
- Facilities workflows need semantic point/equipment mapping, OT/security,
  occupant, calibration, work-order, and owner receipts before alarms or
  building-control recommendations.
- Asset lifecycle workflows need handover, serial/custody, warranty,
  condition, risk, cost, energy, compliance, and owner-review evidence.

## Honest Gaps

- No package was installed and no RESO, OSCRE, HUD, FTC, CFPB, Procore,
  Autodesk, buildingSMART, COBie, ENERGY STAR, Project Haystack, Brick,
  OpenADR, OSHA, EPA, ISO, IFMA, CISA, ICC, GS1, cloud resource, paid API,
  secret, browser, container, or production property system was executed or
  called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any local property or facilities
  integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "realestate-property-construction-facilities-tenant-asset.md"
    marker = "## Batch 71 Expansion"
    text = path.read_text() if path.exists() else "# Real Estate / Property / Construction / Facilities / Tenant / Asset Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Property and tenant operations: listing compliance, offers/disclosures,
  rent rolls, lease obligations, screening, move-in/move-out condition,
  maintenance, accommodations, renewals, and delinquency workflows.
- Construction operations: RFIs, submittals, change exposure, daily logs,
  punch lists, BCF coordination, IFC handover, and project closeout.
- Facilities and building systems: COBie handover, BMS point mapping, HVAC
  alarms, IAQ exceptions, demand response, energy context, and OT/security
  review.
- Asset lifecycle: warranty claims, asset custody, condition/risk evidence,
  capex renewal, compliance, and owner approval.

Representative Batch 71 action IDs:

{action_ids}

Primary Batch 71 report:

```text
/home/username/code_projects/common-capability-actions/reports/realestate-property-construction-facilities-tenant-asset-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: seventy-one bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 71 added real estate, property management, construction operations,
facilities maintenance, tenant services, and asset lifecycle workflow actions.
High-fit additions include listing compliance, offer disclosure deadlines, rent
roll reconciliation, lease abstracts, tenant screening, move-in condition,
move-out deposit disposition, tenant maintenance SLAs, accommodation requests,
lease renewals, rent delinquency plans, construction RFIs, submittals, change
orders, daily logs, punch lists, BCF issues, IFC model handover, COBie asset
handover, BMS point mapping, HVAC faults, IAQ exceptions, demand response,
warranty claims, and capex renewal prioritization.

Strategic finding:

Teleon should treat property and facilities automation as physical-world,
legal, financial, safety, and custody workflow. Agents need source authority,
fair-housing review, lease/tenant privacy, construction version and approval
evidence, BIM handover validation, semantic building-system mapping, OT/safety
review, warranty/custody evidence, and capex owner approvals before changing
property, project, tenant, facility, or asset state.

No packages were installed. No property, construction, facilities, OT, cloud,
paid API, secret, browser, container, or production system was used by this
batch.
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
        "RESO, OSCRE, HUD, FTC, CFPB, Procore, Autodesk, buildingSMART, COBie, ENERGY STAR, Project Haystack, Brick, OpenADR, OSHA, EPA, ISO, IFMA, CISA, ICC, and GS1 official sources",
        "Property workflows covering listings, offers/disclosures, rent rolls, leases, tenant screening, move-in/out, maintenance, accommodations, renewal, and delinquency",
        "Construction/facilities workflows covering RFIs, submittals, changes, logs, punch lists, BCF/IFC/COBie handover, BMS semantic point mapping, HVAC/IAQ/demand response, warranty, and capex renewal",
    ]
    state["batch_71"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/realestate-property-construction-facilities-tenant-asset-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_71"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 71 - Real estate, property management, construction operations, facilities maintenance, tenant services, and asset lifecycle workflows"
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
- Added `catalog/realestate-property-construction-facilities-tenant-asset-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/realestate-property-construction-facilities-tenant-asset-worker-actions.md`.
- Added `use-cases/realestate-property-construction-facilities-tenant-asset.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Property and tenant operations need fair-housing, lease/deadline, privacy,
  source authority, owner/broker, and financial receipts.
- Construction operations need project/version, reviewer, scope, cost,
  schedule, safety, distribution, and closeout receipts.
- Facilities operations need semantic point/equipment mapping, OT/security,
  occupant, calibration, and owner receipts.
- Asset lifecycle operations need identity, warranty, custody, condition, risk,
  cost, compliance, and capex approval receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No property, construction, facilities, OT, cloud resource, paid API, secret,
  browser, container, or production system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 71" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 71

Completed real estate, property management, construction operations,
facilities maintenance, tenant services, and asset lifecycle workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/realestate-property-construction-facilities-tenant-asset-worker-actions.md
```

New high-fit property/facilities candidates:

- `realestate.listing_compliance_publish_packet`
- `property.tenant_screening_adverse_action_packet`
- `tenant.reasonable_accommodation_request_packet`
- `construction.change_order_exposure_packet`
- `construction.ifc_model_handover_packet`
- `facilities.cobie_asset_handover_packet`
- `facilities.bms_point_mapping_packet`
- `facilities.hvac_alarm_fault_triage_packet`
- `asset.warranty_claim_evidence_packet`
- `asset.capex_renewal_prioritization_packet`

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
