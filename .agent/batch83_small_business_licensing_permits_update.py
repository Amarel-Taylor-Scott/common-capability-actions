#!/usr/bin/env python3
"""Append Batch 83 small-business licensing, permit, tax, storefront, and economic-development actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T06:04:50Z"
BATCH = 83
SLICE = "small business licensing, local permits, inspections, tax registration, storefront compliance, and economic-development workflows"
NEXT_SLICE = "professional services, agencies, consultants, client intake, proposals, scopes, retainers, and practice operations workflows"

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
    ("sba.register_business", "SBA Register Your Business", "https://www.sba.gov/business-guide/launch-your-business/register-your-business", "U.S. Small Business Administration", "Official SBA business-guide context for choosing and registering a business name, entity, and state/federal registration steps."),
    ("sba.licenses_permits", "SBA Apply for Licenses and Permits", "https://www.sba.gov/business-guide/launch-your-business/apply-licenses-permits", "U.S. Small Business Administration", "Official SBA business-guide context for federal, state, local, and industry-specific licenses and permits."),
    ("sba.tax_id", "SBA Get Federal and State Tax ID Numbers", "https://www.sba.gov/business-guide/launch-your-business/get-federal-state-tax-id-numbers", "U.S. Small Business Administration", "Official SBA business-guide context for tax ID numbers and registration steps."),
    ("sba.stay_legally_compliant", "SBA Stay Legally Compliant", "https://www.sba.gov/business-guide/manage-your-business/stay-legally-compliant", "U.S. Small Business Administration", "Official SBA business-guide context for ongoing compliance, licenses, taxes, and records."),
    ("sba.business_insurance", "SBA Get Business Insurance", "https://www.sba.gov/business-guide/launch-your-business/get-business-insurance", "U.S. Small Business Administration", "Official SBA business-guide context for insurance types and coverage considerations."),
    ("sba.local_assistance", "SBA Local Assistance", "https://www.sba.gov/local-assistance", "U.S. Small Business Administration", "Official SBA context for local assistance partners, counseling, and small business support."),
    ("sba.federal_contracting", "SBA Federal Contracting", "https://www.sba.gov/federal-contracting", "U.S. Small Business Administration", "Official SBA context for small business federal contracting programs and readiness."),
    ("sba.prepare_emergencies", "SBA Prepare for Emergencies", "https://www.sba.gov/business-guide/manage-your-business/prepare-emergencies", "U.S. Small Business Administration", "Official SBA context for business continuity and emergency preparation."),
    ("irs.ein", "IRS Employer ID Numbers", "https://www.irs.gov/businesses/small-businesses-self-employed/employer-id-numbers", "IRS", "Official IRS context for employer identification numbers and EIN-related small business registration."),
    ("irs.business_taxes", "IRS Business Taxes", "https://www.irs.gov/businesses/small-businesses-self-employed/business-taxes", "IRS", "Official IRS context for common business tax categories and small business tax obligations."),
    ("fincen.boi", "FinCEN Beneficial Ownership Information", "https://www.fincen.gov/boi", "FinCEN", "Official FinCEN context for beneficial ownership information reporting."),
    ("uspto.trademark_basics", "USPTO Trademark Basics", "https://www.uspto.gov/trademarks/basics", "USPTO", "Official USPTO context for trademark basics, names, brands, and mark evidence."),
    ("uspto.apply_online", "USPTO Apply Online", "https://www.uspto.gov/trademarks/apply", "USPTO", "Official USPTO context for applying for trademark registration online."),
    ("dol.workplace_posters", "DOL Workplace Posters", "https://www.dol.gov/general/topics/posters", "U.S. Department of Labor", "Official DOL context for required workplace posters and notices."),
    ("dol.flsa", "DOL Fair Labor Standards Act", "https://www.dol.gov/agencies/whd/flsa", "U.S. Department of Labor", "Official DOL context for FLSA minimum wage, overtime, recordkeeping, and youth employment standards."),
    ("osha.recordkeeping", "OSHA Recordkeeping", "https://www.osha.gov/recordkeeping", "OSHA", "Official OSHA context for work-related injury and illness recordkeeping."),
    ("osha.slips_trips_falls", "OSHA Slips, Trips, and Falls", "https://www.osha.gov/slips-trips-falls", "OSHA", "Official OSHA context for walking-working surface and slip/trip/fall hazards."),
    ("ada.title_iii", "ADA Title III", "https://www.ada.gov/topics/title-iii/", "U.S. Department of Justice", "Official ADA.gov context for public accommodations, commercial facilities, and Title III responsibilities."),
    ("access_board.ada_standards", "U.S. Access Board ADA Standards", "https://www.access-board.gov/ada/", "U.S. Access Board", "Official Access Board context for ADA accessibility standards."),
    ("icc.icodes", "International Code Council I-Codes", "https://www.iccsafe.org/products-and-services/i-codes/", "International Code Council", "ICC context for model building, fire, plumbing, mechanical, and related code families used by jurisdictions."),
    ("nfpa.life_safety_code", "NFPA 101 Life Safety Code", "https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101", "NFPA", "NFPA context for life-safety code concepts used by many authorities having jurisdiction."),
    ("fda.food_code_2022", "FDA Food Code 2022", "https://www.fda.gov/food/fda-food-code/food-code-2022", "FDA", "Official FDA context for the Food Code model used by retail food regulatory programs."),
    ("fda.retail_food_protection", "FDA Retail Food Protection", "https://www.fda.gov/food/retail-food-protection", "FDA", "Official FDA context for retail food protection and regulatory program resources."),
    ("fda.retail_program_standards", "FDA Voluntary National Retail Food Regulatory Program Standards", "https://www.fda.gov/food/voluntary-national-retail-food-regulatory-program-standards", "FDA", "Official FDA context for retail food program standards and inspection program improvement."),
    ("ttb.starting_business", "TTB Starting a New Business", "https://www.ttb.gov/business-central/starting-a-new-business", "Alcohol and Tobacco Tax and Trade Bureau", "Official TTB context for alcohol and tobacco business startup, permits, and regulated operations."),
    ("fema.ready_business", "Ready Business", "https://www.ready.gov/business", "Ready.gov", "Official Ready.gov context for business emergency preparedness and continuity planning."),
    ("census.business_builder", "Census Business Builder", "https://www.census.gov/data/data-tools/cbb.html", "U.S. Census Bureau", "Official Census data tool context for small business market and area research."),
    ("census.geocoding_api", "Census Geocoding Services API", "https://geocoding.geo.census.gov/geocoder/Geocoding_Services_API.html", "U.S. Census Bureau", "Official Census geocoding API context for address and geographic coding."),
    ("eda.funding_programs", "EDA Funding Programs", "https://www.eda.gov/funding/programs", "U.S. Economic Development Administration", "Official EDA context for economic development funding programs."),
    ("grants.search", "Grants.gov Search Grants", "https://www.grants.gov/search-grants", "Grants.gov", "Official Grants.gov context for searching federal grant opportunities."),
    ("sam.entity_registration", "SAM.gov Entity Registration", "https://sam.gov/content/entity-registration", "SAM.gov", "Official SAM.gov context for entity registration required for federal awards and contracting."),
    ("sam.entity_api", "SAM.gov Entity Management API", "https://open.gsa.gov/api/entity-api/", "GSA", "Official OpenGSA context for SAM.gov entity management API metadata."),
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
        "deterministic_first_path": str(spec.get("det", "collect_small_business_license_permit_tax_inspection_storefront_economic_development_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_small_business_license_permit_tax_inspection_storefront_or_economic_development_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "business_location_permit_tax_inspection_or_program_scope_recorded", "policy_registration_compliance_or_funding_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + business_location_license_permit_tax_inspection_program_or_application_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_small_business_license_permit_tax_inspection_storefront_economic_development_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_small_business_license_permit_tax_inspection_storefront_or_economic_development_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "register_file_apply_certify_or_publish_small_business_compliance_action_without_source_scope_terms_and_approval_receipts",
                "expose_business_owner_tax_identity_permit_location_financial_or_application_data_without_authorized_recipient_review",
                "treat_unreviewed_small_business_license_permit_tax_inspection_storefront_or_economic_development_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "business_location_license_permit_tax_inspection_program_or_application_ref", "policy_version", "review_status", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "smallbusiness.entity_registration_dba_packet", "name": "Small Business Entity Registration DBA Packet", "cat": "legal_ops", "score": 49, "sources": ["sba.register_business", "fincen.boi"], "one": "Prepare entity registration and DBA evidence with business name, entity type, jurisdiction, registered agent, BOI caveat, filing status, and approval receipt.", "problem": "Agents need entity and ownership receipts before creating business registration tasks or public business records.", "receipts": ["business_ref", "entity_type", "jurisdiction", "filing_status", "decision"], "forbidden": ["file_or_mark_business_registered_without_entity_name_jurisdiction_agent_boi_caveat_and_approval_receipts", "hide_unverified_owner_or_dba_conflict", "treat_name_search_as_legal_clearance"]},
    {"id": "smallbusiness.ein_tax_id_registration_packet", "name": "EIN Tax ID Registration Packet", "cat": "finance_accounting", "score": 49, "sources": ["sba.tax_id", "irs.ein"], "one": "Coordinate tax ID setup with legal entity, responsible party, federal/state tax ID need, application status, confirmation storage scope, and reviewer approval.", "problem": "Agents need tax ID receipts before asking owners for sensitive EIN or responsible-party data.", "receipts": ["business_ref", "responsible_party_status", "tax_id_need", "application_status", "decision"], "forbidden": ["apply_or_store_tax_id_data_without_entity_responsible_party_need_confirmation_and_review_receipts", "expose_ein_or_ssn_like_data_without_scope", "reuse_tax_id_for_wrong_entity"]},
    {"id": "smallbusiness.license_permit_inventory_packet", "name": "License Permit Inventory Packet", "cat": "data_validation", "score": 50, "sources": ["sba.licenses_permits", "sba.stay_legally_compliant"], "one": "Build a license and permit inventory by business activity, location, jurisdiction, expiration, renewal owner, evidence source, and gap status.", "problem": "Agents need permit inventory receipts before opening, renewing, or expanding small business operations.", "receipts": ["business_ref", "location_ref", "jurisdiction_list", "permit_gap_status", "decision"], "forbidden": ["declare_business_ready_without_activity_location_jurisdiction_license_expiration_and_gap_receipts", "treat_federal_guidance_as_local_permit_decision", "ignore_renewal_or_owner_assignment"]},
    {"id": "smallbusiness.boi_reporting_status_packet", "name": "BOI Reporting Status Packet", "cat": "security_compliance", "score": 49, "sources": ["fincen.boi", "sba.register_business"], "one": "Track BOI reporting status with reporting company screen, beneficial owner data scope, deadline caveat, filing status, receipt storage, and reviewer decision.", "problem": "Agents need BOI receipts before requesting ownership data or marking reporting obligations complete.", "receipts": ["business_ref", "reporting_company_status", "owner_data_scope", "filing_status", "decision"], "forbidden": ["request_file_or_mark_boi_complete_without_company_screen_owner_scope_deadline_and_receipt_review", "expose_beneficial_owner_identity_unnecessarily", "treat_boi_guidance_as_legal_advice"]},
    {"id": "smallbusiness.trademark_name_clearance_packet", "name": "Trademark Name Clearance Packet", "cat": "legal_ops", "score": 48, "sources": ["uspto.trademark_basics", "uspto.apply_online", "sba.register_business"], "one": "Prepare name and mark evidence with business name, goods/services class caveat, USPTO search result, domain/listing conflicts, filing route, and reviewer note.", "problem": "Agents need trademark and registration receipts before recommending names, brands, or mark filings.", "receipts": ["business_ref", "mark_ref", "search_status", "class_caveat_status", "decision"], "forbidden": ["claim_name_or_mark_clear_without_search_scope_goods_services_caveat_and_review_receipts", "file_trademark_application_without_owner_approval", "treat_domain_availability_as_trademark_clearance"]},
    {"id": "taxregistration.state_local_tax_registration_packet", "name": "State Local Tax Registration Packet", "cat": "finance_accounting", "score": 48, "sources": ["sba.tax_id", "irs.business_taxes", "sba.stay_legally_compliant"], "one": "Map state and local tax registrations with business activity, nexus/location, tax type, account status, filing frequency, due date, and owner receipt.", "problem": "Agents need tax-registration receipts before selling, hiring, collecting sales tax, or routing filings.", "receipts": ["business_ref", "location_ref", "tax_type", "registration_status", "decision"], "forbidden": ["collect_or_file_state_local_tax_action_without_activity_location_tax_type_registration_frequency_and_review_receipts", "infer_nexus_without_source_review", "store_tax_credentials_in_notes"]},
    {"id": "taxregistration.payroll_tax_account_packet", "name": "Payroll Tax Account Packet", "cat": "hr_payroll", "score": 49, "sources": ["irs.business_taxes", "dol.flsa", "dol.workplace_posters"], "one": "Prepare payroll tax and employer setup with employee status, EIN, withholding/account registrations, wage/poster obligations, filing cadence, and approval.", "problem": "Agents need payroll setup receipts before onboarding employees or running payroll workflows.", "receipts": ["business_ref", "ein_status", "employee_status", "withholding_account_status", "decision"], "forbidden": ["run_or_configure_payroll_without_ein_employee_status_withholding_registration_wage_and_poster_receipts", "misclassify_workers_without_review", "hide_filing_or_poster_obligation"]},
    {"id": "permits.zoning_use_occupancy_packet", "name": "Zoning Use Occupancy Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["sba.licenses_permits", "icc.icodes", "ada.title_iii"], "one": "Review site use and occupancy evidence with address, proposed use, zoning/occupancy caveat, accessibility scope, application status, and approval receipt.", "problem": "Agents need use and occupancy receipts before recommending a storefront or launching location operations.", "receipts": ["business_ref", "site_address", "use_type", "application_status", "decision"], "forbidden": ["approve_site_or_opening_without_address_use_zoning_occupancy_accessibility_and_application_receipts", "treat_model_code_as_local_approval", "ignore_accessibility_or_change_of_use"]},
    {"id": "permits.building_tenant_improvement_packet", "name": "Building Tenant Improvement Permit Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["icc.icodes", "access_board.ada_standards", "osha.recordkeeping"], "one": "Coordinate tenant improvements with plans, scope, trade permits, accessibility, contractor/license caveat, inspection milestones, and closeout receipt.", "problem": "Agents need construction permit receipts before scheduling buildout or opening a renovated space.", "receipts": ["site_ref", "permit_ref", "plan_status", "inspection_milestone_status", "decision"], "forbidden": ["start_or_close_tenant_improvement_without_scope_plans_trade_permits_accessibility_inspection_and_approval_receipts", "hide_unpermitted_work", "treat_contractor_quote_as_permit"]},
    {"id": "permits.signage_right_of_way_packet", "name": "Signage Right Of Way Permit Packet", "cat": "legal_ops", "score": 47, "sources": ["sba.licenses_permits", "ada.title_iii", "icc.icodes"], "one": "Prepare signage and right-of-way permits with location, dimensions, illumination, sidewalk/egress impact, landlord approval, jurisdiction status, and closeout.", "problem": "Agents need signage receipts before ordering, installing, or publishing storefront signage commitments.", "receipts": ["business_ref", "site_ref", "signage_ref", "permit_status", "decision"], "forbidden": ["install_or_order_signage_without_location_dimensions_egress_landlord_jurisdiction_and_permit_receipts", "block_accessible_route_or_egress", "ignore_illumination_or_right_of_way_rule"]},
    {"id": "permits.sidewalk_cafe_outdoor_dining_packet", "name": "Sidewalk Cafe Outdoor Dining Permit Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["sba.licenses_permits", "ada.title_iii", "fda.retail_food_protection"], "one": "Review outdoor dining permits with site plan, tables/seating, pedestrian clearance, food-service scope, season/date, insurance, and approval receipt.", "problem": "Agents need outdoor-use receipts before adding sidewalk dining, seating, or street vending capacity.", "receipts": ["business_ref", "site_ref", "outdoor_area_ref", "permit_status", "decision"], "forbidden": ["open_sidewalk_cafe_or_outdoor_dining_without_site_plan_clearance_food_scope_dates_insurance_and_permit_receipts", "block_accessible_pedestrian_route", "serve_food_outside_permitted_scope"]},
    {"id": "inspections.fire_life_safety_preinspection_packet", "name": "Fire Life Safety Preinspection Packet", "cat": "security_compliance", "score": 50, "sources": ["nfpa.life_safety_code", "icc.icodes", "fema.ready_business"], "one": "Prepare fire/life-safety preinspection evidence with occupancy, egress, alarms/extinguishers, emergency plan, deficiencies, responsible owner, and recheck.", "problem": "Agents need life-safety receipts before opening, event occupancy, or inspection readiness claims.", "receipts": ["site_ref", "occupancy_ref", "egress_status", "deficiency_status", "decision"], "forbidden": ["mark_fire_life_safety_ready_without_occupancy_egress_alarm_extinguisher_deficiency_and_owner_receipts", "hide_blocked_exit_or_missing_alarm", "treat_generic_checklist_as_ahj_approval"]},
    {"id": "inspections.health_department_food_permit_packet", "name": "Health Department Food Permit Packet", "cat": "security_compliance", "score": 50, "sources": ["fda.food_code_2022", "fda.retail_food_protection"], "one": "Prepare food permit evidence with menu/process, equipment, water/waste, employee health, allergen/temperature controls, application status, and inspection readiness.", "problem": "Agents need food-permit receipts before launching retail food service or changing menu/process scope.", "receipts": ["business_ref", "food_operation_ref", "menu_process_status", "inspection_status", "decision"], "forbidden": ["open_or_expand_food_service_without_menu_process_equipment_water_waste_employee_health_temperature_and_permit_receipts", "hide_special_process_or_allergen_scope", "treat_model_food_code_as_local_permit"]},
    {"id": "inspections.corrective_action_reinspection_packet", "name": "Corrective Action Reinspection Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["fda.retail_program_standards", "osha.recordkeeping", "sba.stay_legally_compliant"], "one": "Track inspection violations with citation, corrective action, owner, due date, evidence/photo/doc, reinspection request, and closure decision.", "problem": "Agents need corrective-action receipts before declaring inspection violations resolved.", "receipts": ["inspection_ref", "violation_ref", "corrective_action_status", "reinspection_status", "decision"], "forbidden": ["close_violation_without_citation_corrective_action_owner_due_date_evidence_and_reinspection_receipts", "fabricate_or_overstate_remediation", "ignore_repeat_or_high_risk_violation"]},
    {"id": "storefront.ada_barrier_removal_packet", "name": "Storefront ADA Barrier Removal Packet", "cat": "security_compliance", "score": 49, "sources": ["ada.title_iii", "access_board.ada_standards"], "one": "Assess storefront accessibility barriers with public-accommodation scope, route/entrance/service counter issue, removal feasibility caveat, plan, owner, and receipt.", "problem": "Agents need ADA barrier receipts before claiming accessibility readiness or scheduling improvements.", "receipts": ["site_ref", "barrier_ref", "feasibility_status", "plan_status", "decision"], "forbidden": ["claim_accessibility_or_close_barrier_without_scope_route_feature_feasibility_plan_and_owner_receipts", "hide_customer-facing_access_barrier", "treat_guidance_as_legal_determination"]},
    {"id": "storefront.workplace_poster_compliance_packet", "name": "Workplace Poster Compliance Packet", "cat": "hr_payroll", "score": 48, "sources": ["dol.workplace_posters", "dol.flsa", "osha.recordkeeping"], "one": "Validate workplace poster requirements with employer location, workforce type, language/accessibility, poster set, update date, display method, and review receipt.", "problem": "Agents need poster receipts before marking employer compliance tasks complete.", "receipts": ["business_ref", "location_ref", "workforce_status", "poster_set_status", "decision"], "forbidden": ["mark_poster_compliance_ready_without_location_workforce_required_posters_language_update_and_display_receipts", "hide_remote_or_multistate_location_gap", "substitute_old_poster_set_without_source_review"]},
    {"id": "storefront.occupancy_capacity_egress_packet", "name": "Storefront Occupancy Capacity Egress Packet", "cat": "security_compliance", "score": 49, "sources": ["nfpa.life_safety_code", "icc.icodes", "ada.title_iii"], "one": "Review occupancy capacity and egress with business use, square footage caveat, exits, accessible route, assembly/event status, posted limit, and approval.", "problem": "Agents need occupancy receipts before events, openings, or capacity changes.", "receipts": ["site_ref", "occupancy_ref", "capacity_status", "egress_status", "decision"], "forbidden": ["publish_or_use_capacity_without_business_use_area_exits_accessible_route_assembly_status_and_approval_receipts", "block_or_ignore_required_exit", "treat_estimate_as_posted_capacity"]},
    {"id": "storefront.insurance_certificate_requirements_packet", "name": "Storefront Insurance Certificate Requirements Packet", "cat": "finance_accounting", "score": 47, "sources": ["sba.business_insurance", "sba.licenses_permits"], "one": "Track insurance requirements with lease/permit/event context, coverage type, limits, additional insured, certificate expiration, renewal owner, and receipt.", "problem": "Agents need insurance receipts before opening, permitting, events, or contractor/vendor access.", "receipts": ["business_ref", "policy_ref", "coverage_status", "certificate_status", "decision"], "forbidden": ["approve_opening_permit_event_or_vendor_access_without_coverage_limit_certificate_expiration_and_review_receipts", "hide_excluded_or_expired_coverage", "treat_quote_as_bound_policy"]},
    {"id": "storefront.emergency_preparedness_continuity_packet", "name": "Storefront Emergency Preparedness Continuity Packet", "cat": "notification_alerting", "score": 48, "sources": ["sba.prepare_emergencies", "fema.ready_business"], "one": "Prepare business continuity evidence with hazards, contacts, communications, critical operations, backup/vendor plan, drill/update cadence, and approval.", "problem": "Agents need preparedness receipts before marking storefront continuity plans complete.", "receipts": ["business_ref", "site_ref", "hazard_profile", "continuity_plan_status", "decision"], "forbidden": ["mark_emergency_plan_complete_without_hazards_contacts_operations_vendor_backup_drill_and_update_receipts", "hide_life_safety_or_accessibility_gap", "notify_unapproved_emergency_channel"]},
    {"id": "licensing.alcohol_tobacco_permit_packet", "name": "Alcohol Tobacco Permit Packet", "cat": "legal_ops", "score": 49, "sources": ["ttb.starting_business", "sba.licenses_permits"], "one": "Screen alcohol/tobacco operations with activity type, product, premises, ownership, federal/state/local permit caveat, age restriction, and reviewer decision.", "problem": "Agents need regulated-product receipts before advising or applying for alcohol/tobacco permits.", "receipts": ["business_ref", "regulated_activity", "premises_ref", "permit_status", "decision"], "forbidden": ["sell_apply_or_mark_ready_for_alcohol_tobacco_without_activity_product_premises_ownership_permit_and_age_restriction_receipts", "ignore_state_or_local_license", "treat_general_business_license_as_ttb_authorization"]},
    {"id": "licensing.professional_license_roster_packet", "name": "Professional License Roster Packet", "cat": "data_validation", "score": 48, "sources": ["sba.licenses_permits", "sba.stay_legally_compliant"], "one": "Maintain professional license rosters with role, license number/source, jurisdiction, expiration, continuing-education caveat, renewal owner, and status.", "problem": "Agents need roster receipts before assigning regulated professionals or advertising licensed services.", "receipts": ["business_ref", "professional_ref", "license_status", "expiration_status", "decision"], "forbidden": ["assign_or_advertise_licensed_service_without_professional_role_license_jurisdiction_expiration_and_review_receipts", "hide_lapsed_or_out_of_jurisdiction_license", "treat_internal_claim_as_verified_license"]},
    {"id": "economicdevelopment.sbdc_counseling_intake_packet", "name": "SBDC Counseling Intake Packet", "cat": "workflow_orchestration", "score": 47, "sources": ["sba.local_assistance", "sba.stay_legally_compliant"], "one": "Prepare local assistance intake with business stage, location, counseling need, confidentiality caveat, documents needed, advisor handoff, and follow-up receipt.", "problem": "Agents need intake receipts before routing small businesses to counseling or local assistance partners.", "receipts": ["business_ref", "location_ref", "assistance_need", "handoff_status", "decision"], "forbidden": ["route_or_schedule_counseling_without_business_stage_location_need_confidentiality_documents_and_handoff_receipts", "send sensitive business data without consent", "promise funding_or_legal_outcome"]},
    {"id": "economicdevelopment.grant_incentive_eligibility_packet", "name": "Grant Incentive Eligibility Packet", "cat": "finance_accounting", "score": 48, "sources": ["eda.funding_programs", "grants.search", "sba.local_assistance"], "one": "Screen grants and incentives with program, applicant type, location, eligibility, match/cost-share caveat, deadline, documents, and reviewer decision.", "problem": "Agents need eligibility receipts before recommending grants, incentives, or application work.", "receipts": ["business_ref", "program_ref", "eligibility_status", "deadline_status", "decision"], "forbidden": ["recommend_or_apply_for_grant_incentive_without_program_applicant_location_eligibility_match_deadline_and_document_receipts", "promise_award_or_eligibility_without_review", "miss_deadline_or_required_match_caveat"]},
    {"id": "economicdevelopment.market_area_demographics_packet", "name": "Market Area Demographics Packet", "cat": "search_retrieval", "score": 47, "sources": ["census.business_builder", "census.geocoding_api"], "one": "Create market-area evidence with business address, trade area, NAICS/category, population/income/business indicators, geography caveat, source date, and summary.", "problem": "Agents need market-area receipts before recommending locations, expansions, or local campaigns.", "receipts": ["business_ref", "address_ref", "geography_ref", "indicator_status", "decision"], "forbidden": ["recommend_location_or_expansion_without_address_geography_category_indicator_source_date_and_caveat_receipts", "overstate_demographics_from_wrong_geography", "hide_stale_or_sparse_data"]},
    {"id": "economicdevelopment.federal_contracting_registration_packet", "name": "Federal Contracting Registration Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["sam.entity_registration", "sam.entity_api", "sba.federal_contracting"], "one": "Coordinate federal contracting readiness with legal entity, UEI/SAM status, reps/certs caveat, NAICS, ownership programs, expiration, and renewal receipt.", "problem": "Agents need registration receipts before bidding, searching opportunities, or routing federal contracting workflows.", "receipts": ["business_ref", "sam_entity_ref", "uei_status", "registration_status", "decision"], "forbidden": ["bid_route_or_mark_federal_contracting_ready_without_entity_uei_sam_naics_repscerts_expiration_and_review_receipts", "expose_entity_admin_credentials", "treat_opportunity_search_as_registration"]},
]

QUARANTINE = [
    {"item": "Business registration, DBA, EIN, state/local tax, BOI, tax account, or trademark action completed without legal entity, jurisdiction, responsible party/owner scope, source, filing status, sensitive-data handling, and approval receipts", "url": URLS["sba.register_business"], "reason": "Business formation and tax workflows collect sensitive owner, tax, and legal identity data.", "risk": "privacy", "safe_alternative": "Use entity registration, EIN/tax ID, tax registration, BOI reporting, and trademark clearance packets."},
    {"item": "License, zoning, occupancy, building, signage, right-of-way, sidewalk cafe, outdoor dining, professional license, or regulated product permit action completed without activity, location, jurisdiction, permit type, local source, application status, and reviewer receipts", "url": URLS["sba.licenses_permits"], "reason": "Permit workflows depend on local authority and can create unauthorized operations if generalized guidance is treated as approval.", "risk": "unsafe", "safe_alternative": "Use license inventory, zoning/use, building tenant improvement, signage, sidewalk cafe, alcohol/tobacco, and professional license roster packets."},
    {"item": "Fire/life-safety, health department, food permit, corrective action, occupancy, ADA, or storefront compliance action completed without site, occupancy/use, code/source, inspection/violation status, corrective evidence, owner, and reinspection receipts", "url": URLS["nfpa.life_safety_code"], "reason": "Storefront and inspection shortcuts can create life-safety, food-safety, accessibility, or opening-readiness risk.", "risk": "unsafe", "safe_alternative": "Use fire/life-safety, food permit, corrective-action, ADA barrier, and occupancy/egress packets."},
    {"item": "Workplace poster, payroll employer setup, insurance, emergency preparedness, or continuity action completed without location/workforce, applicable requirement, certificate or plan, expiration/update cadence, responsible owner, and reviewer receipts", "url": URLS["dol.workplace_posters"], "reason": "Employer and storefront operations require traceable location-specific obligations, plan ownership, and update cadence.", "risk": "privacy", "safe_alternative": "Use payroll tax, workplace poster, insurance certificate, and emergency preparedness packets."},
    {"item": "SBDC handoff, grant/incentive recommendation, market-area analysis, or federal contracting registration action completed without business stage/location, program/source, eligibility, geography, deadline, UEI/SAM status, sensitive-data scope, and approval receipts", "url": URLS["eda.funding_programs"], "reason": "Economic-development workflows can expose sensitive business data or overpromise eligibility/funding/contracting readiness.", "risk": "unsafe", "safe_alternative": "Use SBDC intake, grant/incentive eligibility, market-area demographics, and federal contracting registration packets."},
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
    marker = "## Batch 83 - Small business licensing, local permits, inspections, tax registration, storefront compliance, and economic-development workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for SBA registration, licenses/permits, tax IDs, compliance, insurance, local assistance, federal contracting, and emergency preparation; IRS EIN and business tax contexts; FinCEN BOI; USPTO trademarks; DOL workplace posters and FLSA; OSHA recordkeeping and slips/trips/falls; ADA Title III and Access Board standards; ICC and NFPA code-family contexts; FDA Food Code and retail food protection; TTB regulated business startup; Ready Business; Census Business Builder/geocoding; EDA funding programs; Grants.gov search; and SAM.gov registration/entity API contexts.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["small business registration workflow", "local permit inventory workflow", "storefront inspection readiness workflow", "ADA barrier removal workflow", "economic development eligibility workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["license permit inventory endpoint", "EIN tax ID registration checklist endpoint", "food permit readiness endpoint", "workplace poster compliance endpoint", "grant incentive eligibility endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["license renewal monitor worker", "inspection corrective action tracker worker", "storefront compliance evidence worker", "market area demographics worker", "federal contracting registration status worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["permit caveat reviewer", "inspection violation corrective action summarizer", "ADA barrier removal caveat reviewer", "grant eligibility source reviewer", "business registration sensitive-data redactor"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["small business registration MCP tool", "license permit inventory MCP tool", "inspection readiness MCP tool", "storefront compliance MCP tool", "economic development eligibility MCP tool"])
    write_json(ROOT / "catalog" / "small-business-licensing-permits-tax-storefront-economic-development-patterns.json", {"schema": "common-capability-actions.small_business_licensing_permits_tax_storefront_economic_development_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "small-business-licensing-permits-tax-storefront-economic-development-worker-actions.md").write_text(f"""# Small Business Licensing, Permits, Tax Registration, Storefront Compliance, And Economic-Development Worker Actions

Batch 83 completed: `{NOW}`

This slice adds small-business entity/DBA registration, EIN/tax ID setup,
license/permit inventory, BOI reporting status, trademark/name clearance,
state/local tax registration, payroll tax setup, zoning/use/occupancy, tenant
improvement, signage/right-of-way, sidewalk cafe/outdoor dining, fire/life
safety preinspection, health department food permits, corrective-action
reinspection, ADA barrier removal, workplace posters, occupancy/egress,
insurance certificate requirements, emergency preparedness, alcohol/tobacco
permits, professional license rosters, SBDC counseling intake, grant/incentive
eligibility, market-area demographics, and federal contracting registration
workflows.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Formation and tax workflows need entity, jurisdiction, owner/responsible
  party, BOI, EIN, tax type, filing cadence, sensitive-data scope, and approval
  receipts.
- Permit and storefront workflows need location, activity/use, jurisdiction,
  permit type, application state, accessibility, occupancy, insurance, and local
  authority caveat receipts.
- Inspection workflows need site, occupancy/use, code/source, violation,
  corrective action, owner, evidence, reinspection, and closure receipts.
- Economic-development workflows need business stage/location, program/source,
  eligibility, geography, deadline, UEI/SAM status, sensitive-data scope, and
  review receipts.

## Honest Gaps

- No package was installed and no SBA, IRS, FinCEN, USPTO, DOL, OSHA, ADA,
  Access Board, ICC, NFPA, FDA, TTB, Ready.gov, Census, EDA, Grants.gov,
  SAM.gov, cloud resource, paid API, secret, browser, container, tax system,
  business registry, permitting portal, inspection system, grant system, or
  production storefront system was executed or called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any small-business registration, license,
  permit, inspection, tax, storefront, grant, SAM, or economic-development
  integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "small-business-licensing-permits-tax-storefront-economic-development.md"
    marker = "## Batch 83 Expansion"
    text = path.read_text() if path.exists() else "# Small Business / Licensing / Permits / Tax / Storefront / Economic Development Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Formation and tax: entity/DBA registration, EIN/tax ID, license inventory,
  BOI status, trademark/name clearance, state/local tax registration, and
  payroll employer setup.
- Permits and storefront compliance: zoning/use/occupancy, tenant improvement,
  signage, sidewalk/outdoor dining, ADA barriers, posters, occupancy/egress,
  insurance, emergency continuity, alcohol/tobacco, and professional licenses.
- Inspections: fire/life safety, health department food permits, and corrective
  action/reinspection.
- Economic development: SBDC intake, grants/incentives, market-area
  demographics, and federal contracting registration.

Representative Batch 83 action IDs:

{action_ids}

Primary Batch 83 report:

```text
/home/username/code_projects/common-capability-actions/reports/small-business-licensing-permits-tax-storefront-economic-development-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: eighty-three bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 83 added small business licensing, local permits, inspections, tax
registration, storefront compliance, and economic-development workflow actions.
High-fit additions include entity registration, EIN/tax ID setup, license
inventory, BOI reporting, trademark/name clearance, tax registration, payroll
tax setup, zoning/use/occupancy, tenant improvements, signage/right-of-way,
sidewalk/outdoor dining, fire/life-safety preinspection, health department food
permit, corrective-action reinspection, ADA barrier removal, workplace posters,
occupancy/egress, insurance certificate requirements, emergency preparedness,
alcohol/tobacco permits, professional license rosters, SBDC counseling,
grant/incentive eligibility, market-area demographics, and federal contracting
registration packets.

Strategic finding:

Teleon should treat small-business launch and storefront operations as
jurisdiction-sensitive evidence work. Agents need entity, owner, tax,
jurisdiction, activity, site, permit, inspection, accessibility, life-safety,
food-safety, insurance, program, deadline, UEI/SAM, and review receipts before
claiming readiness, filing sensitive registrations, recommending permits,
opening a location, pursuing grants, or routing federal contracting workflows.

No packages were installed. No SBA, IRS, FinCEN, USPTO, DOL, OSHA, ADA, Access
Board, ICC, NFPA, FDA, TTB, Ready.gov, Census, EDA, Grants.gov, SAM.gov, cloud,
paid API, secret, browser, container, tax system, business registry, permitting
portal, inspection system, grant system, or production storefront system was
used by this batch.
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
        "SBA registration, licenses/permits, tax IDs, legal compliance, insurance, local assistance, federal contracting, and emergency preparation; IRS EIN/business taxes; FinCEN BOI; USPTO trademarks; DOL workplace posters/FLSA; OSHA recordkeeping and slips/trips/falls; ADA Title III and Access Board standards; ICC/NFPA code-family contexts; FDA Food Code and retail food protection; TTB regulated business startup; Ready Business; Census Business Builder/geocoding; EDA funding; Grants.gov; and SAM.gov sources",
        "Small-business formation and tax workflows covering entity/DBA, EIN, licenses, BOI, trademark/name clearance, state/local tax registrations, and payroll employer setup",
        "Permit, inspection, storefront, and economic-development workflows covering zoning/use, tenant improvements, signage, outdoor dining, fire/life safety, food permits, corrective actions, ADA barriers, posters, occupancy/egress, insurance, emergency continuity, regulated products, professional licenses, SBDC, grants/incentives, market areas, and SAM registration",
    ]
    state["batch_83"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/small-business-licensing-permits-tax-storefront-economic-development-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_83"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 83 - Small business licensing, permits, tax registration, storefront compliance, and economic-development workflows"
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
- Added `catalog/small-business-licensing-permits-tax-storefront-economic-development-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/small-business-licensing-permits-tax-storefront-economic-development-worker-actions.md`.
- Added `use-cases/small-business-licensing-permits-tax-storefront-economic-development.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Formation and tax workflows need entity, jurisdiction, owner/responsible
  party, BOI, EIN, tax type, filing cadence, sensitive-data scope, and approval
  receipts.
- Permit and storefront workflows need location, activity/use, jurisdiction,
  permit type, application state, accessibility, occupancy, insurance, and local
  authority caveat receipts.
- Inspection workflows need site, occupancy/use, code/source, violation,
  corrective action, owner, evidence, reinspection, and closure receipts.
- Economic-development workflows need business stage/location, program/source,
  eligibility, geography, deadline, UEI/SAM status, sensitive-data scope, and
  review receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No SBA, IRS, FinCEN, USPTO, DOL, OSHA, ADA, Access Board, ICC, NFPA, FDA,
  TTB, Ready.gov, Census, EDA, Grants.gov, SAM.gov, cloud resource, paid API,
  secret, browser, container, tax system, business registry, permitting portal,
  inspection system, grant system, or production storefront system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 83" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 83

Completed small business licensing, local permits, inspections, tax
registration, storefront compliance, and economic-development workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/small-business-licensing-permits-tax-storefront-economic-development-worker-actions.md
```

New high-fit small business, permit, tax, inspection, storefront, and
economic-development candidates:

- `smallbusiness.entity_registration_dba_packet`
- `smallbusiness.ein_tax_id_registration_packet`
- `smallbusiness.license_permit_inventory_packet`
- `smallbusiness.boi_reporting_status_packet`
- `taxregistration.state_local_tax_registration_packet`
- `taxregistration.payroll_tax_account_packet`
- `permits.zoning_use_occupancy_packet`
- `permits.building_tenant_improvement_packet`
- `permits.sidewalk_cafe_outdoor_dining_packet`
- `inspections.fire_life_safety_preinspection_packet`
- `inspections.health_department_food_permit_packet`
- `storefront.ada_barrier_removal_packet`
- `storefront.workplace_poster_compliance_packet`
- `storefront.occupancy_capacity_egress_packet`
- `licensing.alcohol_tobacco_permit_packet`
- `licensing.professional_license_roster_packet`
- `economicdevelopment.grant_incentive_eligibility_packet`
- `economicdevelopment.federal_contracting_registration_packet`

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
