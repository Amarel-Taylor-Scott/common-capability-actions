#!/usr/bin/env python3
"""Append Batch 34 insurance, risk, real estate, facilities, and asset actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T04:18:00Z"
BATCH = 34
SLICE = "insurance, risk, claims, underwriting, real estate, facilities, and asset-management worker actions"
NEXT_SLICE = "manufacturing, supply chain, warehouse, field service, fleet, and IoT worker actions"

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
    ("naic.about", "NAIC About", "https://content.naic.org/about", "NAIC", "Insurance regulatory support, data, analysis, and consumer-protection context."),
    ("acord.standards", "ACORD Data Standards", "https://www.acord.org/standards-architecture/acord-data-standards", "ACORD", "Insurance data standards and forms context."),
    ("fema.nri", "FEMA National Risk Index / RAPT Transition", "https://hazards.fema.gov/nri/", "FEMA", "National Risk Index data transition and Resilience Analysis and Planning Tool context."),
    ("nws.api", "National Weather Service API", "https://www.weather.gov/documentation/services-web-api", "National Weather Service", "Forecast, alert, observation, and linked-data API documentation."),
    ("noaa.storm_events", "NOAA Storm Events Database", "https://www.ncei.noaa.gov/stormevents/", "NOAA NCEI", "Official Storm Data source records for severe weather and damage event context."),
    ("usgs.earthquake_api", "USGS Earthquake Catalog API", "https://earthquake.usgs.gov/fdsnws/event/1/", "USGS", "FDSN Event Web Service implementation for earthquake searches and GeoJSON/CSV/XML outputs."),
    ("reso.web_api", "RESO Web API", "https://www.reso.org/reso-web-api/", "RESO", "Real estate Web API standards, OData, metadata, query, and replication context."),
    ("reso.data_dictionary", "RESO Data Dictionary", "https://www.reso.org/data-dictionary/", "RESO", "Universal real-estate data language and data consistency context."),
    ("mismo.residential_specifications", "MISMO Residential Specifications", "https://www.mismo.org/standards-and-resources/residential-specifications", "MISMO", "Mortgage payload and residential specification standards context."),
    ("energy_star.portfolio_manager_api", "ENERGY STAR Portfolio Manager Web Services", "https://portfoliomanager.energystar.gov/webservices/home", "ENERGY STAR / EPA", "RESTful services for benchmarking buildings and exchanging energy metrics."),
    ("epa.echo_web_services", "EPA ECHO Web Services", "https://echo.epa.gov/tools/web-services", "EPA", "Public query-only REST-like services for environmental facility and compliance data."),
    ("osha.establishment_search", "OSHA Establishment Search", "https://www.osha.gov/ords/imis/establishment.html", "OSHA", "Official inspection, citation, and establishment-search context."),
    ("open311.standard", "Open311", "https://www.open311.org/", "Open311", "Open standard for civic issue and service request tracking."),
    ("snipeit.api", "Snipe-IT API Overview", "https://snipe-it.readme.io/reference/api-overview", "Snipe-IT", "JSON REST API context for asset inventory actions."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for i in range(max(0, 50 - total)):
        values[-1 - i] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
    ]


def src(*ids: str) -> list[str]:
    return [URLS[i] for i in ids]


def action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    receipts = list(spec.get("receipts", ["source_hash", "artifact_hash", "decision"]))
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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_risk_property_facility_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_coverage_financial_claim_or_safety_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "freshness_timestamp_recorded", "decision_or_review_status_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + asset_or_policy_or_property_ref + source_hash + policy_version + effective_date")),
        "retry_strategy": "retry_read_only_refresh_or_draft_step_with_same_scope_source_hash_and_time_window",
        "dlq_strategy": "dead_letter_unverifiable_stale_policy_blocked_or_authority_missing_action_after_retry_budget",
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", False)),
            "forbidden": list(spec.get("forbidden", ["make_binding_coverage_or_financial_decision_without_review", "hide_source_freshness_or_geocode_precision", "execute_physical_or_safety_action_without_work_order_approval"])),
        },
        "receipt_fields": receipts,
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenReconciliationHub", "OpenVerificationHub", "OpenReviewHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "insurance.policy_intake_coverage_snapshot", "name": "Policy Intake Coverage Snapshot", "cat": "structured_extraction", "score": 49, "sources": ["naic.about", "acord.standards"], "one": "Snapshot policy intake fields, insured, location, coverage, limits, deductibles, endorsements, exclusions, effective dates, and authority status.", "problem": "Agents need policy evidence before claim, underwriting, renewal, or coverage triage.", "receipts": ["policy_hash", "insured_ref", "coverage_count", "limit_count", "authority_status"], "forbidden": ["change_policy_terms_without_approval", "represent_coverage_without_policy_source", "hide_exclusion_or_endorsement"]},
    {"id": "insurance.acord_policy_schema_validate", "name": "ACORD Policy Schema Validate", "cat": "data_validation", "score": 48, "sources": ["acord.standards", "naic.about"], "one": "Validate insurance policy or submission payloads against ACORD-style identifiers, parties, coverage, location, loss, producer, carrier, and transaction metadata.", "problem": "Agents need schema receipts before moving insurance data between systems.", "receipts": ["payload_hash", "standard_ref", "validation_error_count", "party_count", "decision"], "forbidden": ["drop_required_insurance_identifier", "invent_missing_policy_field", "ignore_schema_error"]},
    {"id": "insurance.underwriting_submission_completeness_gate", "name": "Underwriting Submission Completeness Gate", "cat": "human_approval_review", "score": 49, "sources": ["acord.standards", "naic.about", "fema.nri"], "one": "Gate underwriting submissions by applicant, risk location, exposures, prior loss, limits, attachments, hazard overlays, missing fields, and reviewer decision.", "problem": "Agents need complete submission packets before underwriting review.", "receipts": ["submission_hash", "missing_field_count", "attachment_count", "risk_location_count", "decision"], "forbidden": ["bind_quote_without_underwriter_review", "ignore_missing_attachment", "hide_prior_loss_or_hazard_marker"]},
    {"id": "insurance.exposure_geocode_hazard_overlay", "name": "Exposure Geocode Hazard Overlay", "cat": "context_verification", "score": 49, "sources": ["fema.nri", "nws.api", "usgs.earthquake_api"], "one": "Overlay exposure locations with hazard, flood, weather-alert, earthquake, geocode precision, time window, and source-freshness receipts.", "problem": "Agents need geospatial hazard evidence before risk scoring or claim routing.", "receipts": ["exposure_ref", "geocode_precision", "hazard_source_count", "time_window", "snapshot_hash"], "forbidden": ["treat_low_precision_geocode_as_exact", "use_stale_hazard_data_without_marker", "hide_source_conflict"]},
    {"id": "insurance.catastrophe_event_alert_packet", "name": "Catastrophe Event Alert Packet", "cat": "notification_alerting", "score": 49, "sources": ["nws.api", "noaa.storm_events", "usgs.earthquake_api", "fema.nri"], "one": "Prepare catastrophe event packets with affected locations, active alerts, observed events, source windows, likely exposure count, escalation route, and stale markers.", "problem": "Agents need source-backed catastrophe alerts instead of raw weather or earthquake feed summaries.", "receipts": ["event_ref", "affected_location_count", "alert_count", "source_window", "escalation_status"], "forbidden": ["trigger_customer_claim_decision_from_alert_only", "ignore_alert_expiration", "hide_unverified_or_preliminary_event_status"], "runtimes": ["cron_worker", "queue_worker", "cloud_function", "human_review"]},
    {"id": "claims.first_notice_loss_intake_packet", "name": "First Notice Of Loss Intake Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["acord.standards", "naic.about", "nws.api"], "one": "Create FNOL packets with policy, claimant, loss date, loss location, cause, description, media, weather context, duplicate check, and triage decision.", "problem": "Agents need loss intake receipts before claim creation or routing.", "receipts": ["fnol_hash", "policy_ref", "loss_location_ref", "media_count", "triage_decision"], "forbidden": ["create_duplicate_claim_without_check", "hide_claimant_consent_or_identity_scope", "deny_or_pay_claim_from_intake_only"]},
    {"id": "claims.coverage_deductible_preflight", "name": "Coverage Deductible Preflight", "cat": "context_verification", "score": 49, "sources": ["acord.standards", "naic.about"], "one": "Preflight claim coverage using policy source, loss date, peril, location, limits, deductibles, exclusions, endorsements, and review-required markers.", "problem": "Agents need coverage evidence before suggesting next claim steps.", "receipts": ["policy_hash", "claim_hash", "peril", "deductible_ref", "review_required"], "forbidden": ["issue_coverage_determination_without_adjuster_review", "ignore_exclusion_or_endorsement", "hide_policy_version"]},
    {"id": "claims.damage_photo_document_evidence_pack", "name": "Damage Photo Document Evidence Pack", "cat": "document_decomposition", "score": 48, "sources": ["acord.standards", "noaa.storm_events"], "one": "Package claim photos, repair estimates, invoices, receipts, metadata, redactions, source hashes, chain-of-custody, and reviewer notes.", "problem": "Agents need verifiable claim evidence packets before summarizing damage.", "receipts": ["claim_hash", "media_count", "document_count", "redaction_status", "custody_hash"], "forbidden": ["process_private_media_without_scope", "alter_claim_media_without_custody_marker", "invent_damage_not_visible_or_documented"], "runtimes": ["local_function", "queue_worker", "k8s_job", "human_review"]},
    {"id": "claims.adjuster_assignment_sla_receipt", "name": "Adjuster Assignment SLA Receipt", "cat": "workflow_orchestration", "score": 48, "sources": ["naic.about"], "one": "Assign claim work by severity, geography, peril, workload, license/specialty, service-level target, escalation status, and reviewer override.", "problem": "Agents need transparent claim routing receipts for workload and SLA control.", "receipts": ["claim_hash", "severity", "assignee_ref", "sla_due_at", "decision"], "forbidden": ["assign_to_unlicensed_or_unapproved_adjuster", "hide_workload_or_sla_breach", "change_assignment_without_receipt"]},
    {"id": "claims.reserve_change_approval_gate", "name": "Reserve Change Approval Gate", "cat": "human_approval_review", "score": 50, "sources": ["naic.about"], "one": "Gate claim reserve changes by claim, policy, coverage, estimate, payment history, authority level, reason code, approver, and audit trail.", "problem": "Agents must not mutate reserves without financial authority and review evidence.", "receipts": ["claim_hash", "reserve_before", "reserve_after", "authority_status", "decision"], "forbidden": ["change_reserve_without_authority", "hide_payment_or_estimate_basis", "bypass_approval_threshold"]},
    {"id": "claims.subrogation_recovery_opportunity_packet", "name": "Subrogation Recovery Opportunity Packet", "cat": "finance_accounting", "score": 47, "sources": ["acord.standards", "naic.about"], "one": "Detect subrogation opportunities with loss cause, third party, police/report evidence, payment amount, liability marker, statute window, and review decision.", "problem": "Agents need recovery evidence packets before creating subrogation work.", "receipts": ["claim_hash", "third_party_ref", "payment_total", "deadline", "decision"], "forbidden": ["contact_third_party_without_approval", "assert_liability_without_evidence", "hide_limitation_deadline"]},
    {"id": "claims.fraud_indicator_review_packet", "name": "Fraud Indicator Review Packet", "cat": "security_compliance", "score": 49, "sources": ["naic.about", "noaa.storm_events"], "one": "Create fraud-indicator review packets with source-backed inconsistency checks, duplicate signals, timing, media metadata, weather/event context, and reviewer decision.", "problem": "Agents need fraud review packets without making final accusations.", "receipts": ["claim_hash", "indicator_count", "source_count", "review_required", "decision"], "forbidden": ["accuse_policyholder_without_review", "use_protected_class_or_unapproved_signal", "hide_false_positive_uncertainty"]},
    {"id": "risk.property_hazard_risk_score_snapshot", "name": "Property Hazard Risk Score Snapshot", "cat": "context_freshness", "score": 49, "sources": ["fema.nri", "nws.api", "noaa.storm_events", "usgs.earthquake_api"], "one": "Snapshot property hazard risk with location, FEMA/NRI context, weather-event history, earthquake proximity, geocode quality, source date, and stale marker.", "problem": "Agents need repeatable hazard evidence instead of one-off web research for every property.", "receipts": ["property_ref", "geocode_precision", "hazard_layer_count", "source_date", "risk_snapshot_hash"], "forbidden": ["treat_risk_score_as_final_underwriting_decision", "hide_stale_or_missing_hazard_layer", "overstate_low_precision_location"]},
    {"id": "risk.weather_event_source_diff_monitor", "name": "Weather Event Source Diff Monitor", "cat": "context_freshness", "score": 48, "sources": ["nws.api", "noaa.storm_events"], "one": "Diff weather alerts, observations, and Storm Events records by location, event type, issue time, expiration, damage narrative, and status.", "problem": "Agents need stable weather-event receipts as official sources update.", "receipts": ["location_ref", "event_type", "source_window", "diff_hash", "freshness_status"], "forbidden": ["present_preliminary_alert_as_final_storm_record", "ignore_expiration_or_update_time", "hide_source_diff"]},
    {"id": "risk.earthquake_event_source_diff_monitor", "name": "Earthquake Event Source Diff Monitor", "cat": "context_freshness", "score": 48, "sources": ["usgs.earthquake_api"], "one": "Diff earthquake catalog results by event id, magnitude, depth, alert level, review status, update time, product type, and source payload hash.", "problem": "Agents need earthquake-event freshness receipts before risk, safety, or claim workflows.", "receipts": ["event_id", "magnitude", "review_status", "updated_at", "diff_hash"], "forbidden": ["treat_automatic_event_as_reviewed_without_marker", "ignore_deleted_or_superseded_event", "hide_catalog_or_contributor"]},
    {"id": "realestate.reso_listing_ingest_validate", "name": "RESO Listing Ingest Validate", "cat": "data_ingestion", "score": 49, "sources": ["reso.web_api", "reso.data_dictionary"], "one": "Ingest real estate listings through RESO-style metadata, query, replication, property, media, member, office, status, and Data Dictionary checks.", "problem": "Agents need listing normalization receipts before search, valuation, or customer-facing publishing.", "receipts": ["listing_ref", "metadata_hash", "dictionary_version", "record_count", "validation_error_count"], "forbidden": ["use_unlicensed_mls_data", "drop_listing_status_or_source", "ignore_data_dictionary_mismatch"], "runtimes": ["queue_worker", "cloud_function", "k8s_job", "local_function"]},
    {"id": "realestate.property_valuation_comparable_packet", "name": "Property Valuation Comparable Packet", "cat": "context_verification", "score": 48, "sources": ["reso.web_api", "reso.data_dictionary", "mismo.residential_specifications"], "one": "Prepare valuation comparable packets with subject property, listing/sale comps, adjustment rationale, data-source handles, date windows, and review-required markers.", "problem": "Agents need evidence packets for valuation support without issuing unsupported financial conclusions.", "receipts": ["subject_property_ref", "comparable_count", "date_window", "adjustment_count", "review_required"], "forbidden": ["issue_appraisal_or_credit_decision_without_qualified_review", "hide_stale_or_unlicensed_comparable", "invent_comparable_adjustment"]},
    {"id": "realestate.mismo_mortgage_payload_validate", "name": "MISMO Mortgage Payload Validate", "cat": "data_validation", "score": 48, "sources": ["mismo.residential_specifications"], "one": "Validate mortgage payloads for borrower, property, loan, appraisal, closing, party, document, and compliance fields against MISMO-style residential specifications.", "problem": "Agents need mortgage payload receipts before moving loan data across systems.", "receipts": ["payload_hash", "specification_ref", "validation_error_count", "party_count", "decision"], "forbidden": ["make_credit_decision_from_schema_check", "drop_borrower_or_property_identifier", "hide_validation_error"]},
    {"id": "facilities.work_order_triage_route", "name": "Facilities Work Order Triage Route", "cat": "workflow_orchestration", "score": 49, "sources": ["open311.standard", "snipeit.api"], "one": "Route work orders by asset, site, service category, priority, safety flag, requester, SLA, duplicate request, technician queue, and approval status.", "problem": "Agents need transparent facilities triage before dispatching work.", "receipts": ["work_order_hash", "site_ref", "asset_ref", "priority", "assignment_status"], "forbidden": ["dispatch_safety_sensitive_work_without_approval", "hide_duplicate_or_sla_breach", "mutate_asset_without_work_order"]},
    {"id": "facilities.preventive_maintenance_schedule_receipt", "name": "Preventive Maintenance Schedule Receipt", "cat": "workflow_orchestration", "score": 48, "sources": ["snipeit.api", "energy_star.portfolio_manager_api"], "one": "Create maintenance schedule receipts with asset, location, interval, meter/energy context, due date, parts, technician skill, completion evidence, and exception status.", "problem": "Agents need auditable preventive-maintenance schedules instead of ad hoc reminders.", "receipts": ["asset_ref", "location_ref", "due_at", "schedule_hash", "exception_status"], "forbidden": ["skip_required_maintenance_without_approval", "hide_overdue_or_failed_task", "mark_complete_without_evidence"]},
    {"id": "facilities.energy_benchmark_snapshot", "name": "Facilities Energy Benchmark Snapshot", "cat": "context_freshness", "score": 48, "sources": ["energy_star.portfolio_manager_api"], "one": "Snapshot building energy benchmarking metrics, meters, property identifiers, score/metric versions, reporting period, alerts, and data-exchange receipt.", "problem": "Agents need building energy evidence before reporting, optimization, or compliance workflows.", "receipts": ["property_ref", "meter_count", "reporting_period", "metric_count", "snapshot_hash"], "forbidden": ["claim_energy_improvement_without_baseline", "ignore_portfolio_manager_alert", "publish_metric_without_period_or_source"]},
    {"id": "facilities.safety_incident_osha_packet", "name": "Facilities Safety Incident OSHA Packet", "cat": "security_compliance", "score": 49, "sources": ["osha.establishment_search"], "one": "Prepare safety incident packets with establishment, inspection/citation context, incident details, corrective actions, witness docs, deadlines, and reviewer decision.", "problem": "Agents need safety evidence packets without making legal or regulatory conclusions.", "receipts": ["incident_hash", "establishment_ref", "citation_count", "corrective_action_count", "decision"], "forbidden": ["file_or_modify_regulatory_report_without_approval", "hide_citation_status_or_update", "expose_worker_sensitive_data_without_scope"]},
    {"id": "facilities.environmental_compliance_echo_snapshot", "name": "Environmental Compliance ECHO Snapshot", "cat": "context_freshness", "score": 48, "sources": ["epa.echo_web_services"], "one": "Snapshot EPA ECHO facility compliance signals with facility identifiers, media program, permit, enforcement, noncompliance, data-refresh time, and source links.", "problem": "Agents need official environmental compliance context before facility risk review.", "receipts": ["facility_ref", "program_count", "permit_count", "enforcement_count", "freshness_status"], "forbidden": ["treat_screening_as_final_compliance_determination", "hide_data_refresh_or_program_scope", "ignore_facility_identifier_conflict"]},
    {"id": "asset.hardware_asset_lifecycle_receipt", "name": "Hardware Asset Lifecycle Receipt", "cat": "data_validation", "score": 48, "sources": ["snipeit.api"], "one": "Track hardware assets through model, serial, tag, assignee, location, status, checkout/checkin, warranty, depreciation class, audit, and custody events.", "problem": "Agents need asset custody receipts before inventory, onboarding, offboarding, or maintenance actions.", "receipts": ["asset_ref", "serial_hash", "status", "custody_event_count", "decision"], "forbidden": ["change_asset_owner_without_receipt", "log_secret_or_device_credentials", "dispose_asset_without_approval"]},
    {"id": "asset.asset_maintenance_depreciation_packet", "name": "Asset Maintenance Depreciation Packet", "cat": "finance_accounting", "score": 47, "sources": ["snipeit.api", "energy_star.portfolio_manager_api"], "one": "Prepare asset maintenance and depreciation packets with acquisition, warranty, maintenance history, useful life, book class, replacement risk, and approval decision.", "problem": "Agents need finance-plus-maintenance evidence before replacement, write-off, or lifecycle recommendations.", "receipts": ["asset_ref", "maintenance_event_count", "warranty_status", "depreciation_class", "decision"], "forbidden": ["write_off_or_replace_asset_without_approval", "hide_missing_purchase_or_custody_record", "make_tax_or_accounting_conclusion_without_review"]},
]

ACTIONS = [action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "insurance underwriting, coverage, reserve, payout, denial, cancellation, or premium decision made without policy source, authority level, jurisdiction, reviewer, and audit receipt", "url": URLS["naic.about"], "reason": "Insurance decisions are high-stakes financial and regulatory actions.", "risk": "unsafe", "safe_alternative": "Emit coverage, underwriting, reserve, and claim evidence packets routed through licensed or authorized review gates."},
    {"item": "claim evidence, damage photos, repair documents, or claimant communications processed without consent/scope, redaction, source hashes, and chain-of-custody receipt", "url": URLS["acord.standards"], "reason": "Claim artifacts can include personal, financial, property, and sensitive incident information.", "risk": "privacy", "safe_alternative": "Use claim evidence packets with redaction status, custody hashes, scoped access, and reviewer decisions."},
    {"item": "hazard, flood, weather, earthquake, or catastrophe score treated as deterministic truth without source URL, geocode precision, time window, stale marker, and event status", "url": URLS["fema.nri"], "reason": "Risk sources update over time, can be preliminary, and depend on location precision and source interpretation.", "risk": "unsafe", "safe_alternative": "Use source-diff monitors and risk snapshots that preserve freshness, precision, source conflicts, and review-required markers."},
    {"item": "real estate listing, valuation comparable, appraisal, or mortgage payload used for financial, credit, or public publishing decisions without licensing, source, compliance, and qualified review", "url": URLS["reso.web_api"], "reason": "Real estate and mortgage workflows depend on licensed data, standards, and regulated financial contexts.", "risk": "license_unclear", "safe_alternative": "Use RESO/MISMO validation and valuation evidence packets with explicit data-license, review, and compliance markers."},
    {"item": "facilities, asset, safety, environmental, maintenance, disposal, or field-work action executed without work order, owner approval, safety/legal constraints, rollback/closure evidence, and custody receipt", "url": URLS["osha.establishment_search"], "reason": "Physical operations and regulated facilities workflows can affect safety, compliance, cost, and asset custody.", "risk": "destructive", "safe_alternative": "Use work-order triage, safety incident packets, ECHO snapshots, maintenance receipts, and asset lifecycle approval gates."},
]


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(a, sort_keys=True) for a in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for a in actions:
            writer.writerow({
                "action_id": a["action_id"],
                "display_name": a["display_name"],
                "category": a["category"],
                "teleon_fit_score": a["teleon_fit_score"],
                "primary_runtime": (a.get("runtime_classes") or [""])[0],
                "source_count": len(a.get("source_urls") or []),
            })


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {s["source_id"] for s in data["sources"]}
    added = 0
    for source in source_entries():
        if source["source_id"] not in existing:
            data["sources"].append(source)
            existing.add(source["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 34 - Insurance, risk, claims, real estate, facilities, and asset management"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and standards-oriented sources used for insurance policy/claims, hazard/risk, real estate, mortgage, facilities, environmental compliance, safety, and asset-lifecycle worker actions.\n\n{rows}\n")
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
    patterns = [str(a["display_name"]) for a in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["FNOL claim intake workflow", "underwriting completeness workflow", "facilities work order triage workflow", "asset lifecycle custody workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["weather hazard alert packet endpoint", "RESO listing validation endpoint", "ENERGY STAR benchmark refresh endpoint", "EPA ECHO facility snapshot endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["claim evidence packet worker", "property hazard overlay worker", "listing ingestion validation worker", "asset lifecycle audit worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["coverage evidence summary", "claim damage evidence summary", "property hazard source summary", "facility compliance evidence summary"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["insurance policy evidence MCP tool", "claim intake MCP tool", "property hazard MCP tool", "facility compliance MCP tool", "asset lifecycle MCP tool"])
    write_json(ROOT / "catalog" / "insurance-risk-realestate-facilities-asset-patterns.json", {"schema": "common-capability-actions.insurance_risk_realestate_facilities_asset_patterns.v1", "patterns": patterns, "updated_at": NOW})


def top_actions(actions: list[dict[str, object]], n: int, predicate=lambda a: True) -> list[dict[str, object]]:
    return sorted([a for a in actions if predicate(a)], key=lambda a: (-int(a["teleon_fit_score"]), str(a["action_id"])))[:n]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text("# Top 50 Capability Actions\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']}/50)" for i, a in enumerate(top_actions(actions, 50), 1)) + "\n")
    (reports / "top-20-agent-tools.md").write_text("# Top 20 Agent Tools\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['one_liner']}" for i, a in enumerate(top_actions(actions, 20, lambda a: "MCP tool" in a.get("agent_interfaces", []) or "HTTP API" in a.get("agent_interfaces", [])), 1)) + "\n")
    (reports / "top-20-quick-demos.md").write_text("# Top 20 Quick Demos\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({', '.join(a.get('runtime_classes', [])[:3])})" for i, a in enumerate(top_actions(actions, 20, lambda a: "local_function" in a.get("runtime_classes", []) or "local_job" in a.get("runtime_classes", []) or "browser_worker" in a.get("runtime_classes", [])), 1)) + "\n")


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{a['action_id']}` ({a['teleon_fit_score']}/50): {a['one_liner']}" for a in ACTIONS)
    top_lines = "\n".join(f"- `{a['action_id']}` - {a['display_name']}" for a in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "insurance-risk-realestate-facilities-asset-worker-actions.md").write_text(f"""# Insurance, Risk, Real Estate, Facilities, And Asset Worker Actions

Batch completed: `{NOW}`

This slice adds insurance policy, underwriting, claims, hazard/risk,
catastrophe event, real estate, mortgage, facilities, safety, environmental
compliance, and asset-lifecycle capability candidates.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Insurance and claims automation should produce policy, coverage, intake,
  reserve, fraud, recovery, and evidence packets rather than final coverage,
  denial, payout, reserve, or underwriting decisions.
- Risk workflows need source freshness, geocode precision, alert/event status,
  time windows, and stale markers because hazard feeds and event sources update
  over time.
- Real estate and mortgage workers should preserve data licensing, RESO/MISMO
  schema/version metadata, property identifiers, and review-required markers.
- Facilities and asset workflows are physical-operation workflows: work orders,
  safety constraints, environmental compliance, maintenance proof, lifecycle
  custody, and owner approvals are first-class receipts.

## Honest Gaps

- No package was installed and no insurer system, claims system, MLS, mortgage
  system, ENERGY STAR account, EPA/OSHA production workflow, Snipe-IT instance,
  cloud resource, paid API, secret, browser, container, or production property,
  claim, worker, facility, or asset data was executed or called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "risk-insurance-real-estate-facilities.md"
    marker = "## Batch 34 Expansion"
    text = path.read_text() if path.exists() else "# Risk / Insurance / Real Estate / Facilities Use Cases\n"
    if marker not in text:
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Insurance operations: policy coverage snapshots, ACORD-style payload
  validation, underwriting submission completeness gates, exposure/geocode
  hazard overlays, and catastrophe event alert packets.
- Claims operations: FNOL intake, coverage/deductible preflight, damage evidence
  packets, adjuster assignment receipts, reserve approval gates, subrogation
  opportunity packets, and fraud-indicator review packets.
- Risk intelligence: property hazard snapshots, weather-event source diffs, and
  earthquake-event source diffs with freshness and source-conflict markers.
- Real estate and mortgage: RESO listing ingest validation, property valuation
  comparable packets, and MISMO-style mortgage payload validation.
- Facilities and asset management: work-order triage, preventive maintenance,
  energy benchmarking, OSHA safety packets, EPA ECHO environmental snapshots,
  hardware asset lifecycle receipts, and maintenance/depreciation packets.

Primary Batch 34 report:

```text
/home/username/code_projects/common-capability-actions/reports/insurance-risk-realestate-facilities-asset-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: thirty-four bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 34 added insurance, risk, claims, underwriting, real estate, facilities,
and asset-management actions. High-fit additions include FNOL intake packets,
reserve-change approval gates, policy coverage snapshots, underwriting
completeness gates, catastrophe alert packets, property hazard snapshots, RESO
listing validation, work-order triage, OSHA safety packets, EPA ECHO facility
snapshots, and hardware asset lifecycle receipts.

Strategic finding:

Teleon should treat regulated property, insurance, and physical-operations
work as evidence-first capability governance. Stable CapabilityTasks can use
different insurers, claims systems, hazard feeds, real estate standards, asset
systems, safety/compliance sources, cloud functions, K8s workers, and human
review paths only when source handles, freshness, precision, data-license,
authority, approval, and custody receipts are preserved.

No packages were installed. No insurer system, claims system, MLS, mortgage
system, ENERGY STAR account, EPA/OSHA production workflow, Snipe-IT instance,
cloud resource, paid API, secret, browser, container, or production property,
claim, worker, facility, or asset data was used by this batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({"current_slice": SLICE, "last_batch_completed_at": NOW, "last_updated": NOW, "current_batch": BATCH, "catalog_entries": len(actions), "capability_action_count": len(actions), "source_count": source_count, "quarantine_count": quarantine_count, "next_slice": NEXT_SLICE})
    state["batch_34"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/insurance-risk-realestate-facilities-asset-worker-actions.md", "source_focus": ["NAIC and ACORD for insurance policy, claim, underwriting, and schema patterns", "FEMA, NWS, NOAA Storm Events, and USGS for hazard, catastrophe, weather, and earthquake evidence", "RESO and MISMO for real estate/listing/mortgage payload patterns", "ENERGY STAR, EPA ECHO, OSHA, Open311, and Snipe-IT for facilities, safety, environmental, and asset operations"]}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_34"]["primary_report"], "source_focus": state["batch_34"]["source_focus"]}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 34 - Insurance, risk, claims, real estate, facilities, and asset management"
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
- Added `catalog/insurance-risk-realestate-facilities-asset-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/insurance-risk-realestate-facilities-asset-worker-actions.md`.
- Added `use-cases/risk-insurance-real-estate-facilities.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Insurance actions should become evidence packets and approval gates, not autonomous coverage, reserve, payout, denial, or underwriting decisions.
- Hazard/risk workflows need source freshness, geocode precision, time windows, and event status receipts.
- Real estate and mortgage workers must preserve data-license and standards-version evidence.
- Facilities and asset workflows need work orders, safety constraints, maintenance proof, environmental/safety source handles, and custody receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No insurer system, claims system, MLS, mortgage system, ENERGY STAR account,
  EPA/OSHA production workflow, Snipe-IT instance, cloud resource, paid API,
  secret, browser, container, or production property, claim, worker, facility,
  or asset data was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 34" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 34

Completed insurance, risk, claims, underwriting, real estate, facilities, and asset-management worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/insurance-risk-realestate-facilities-asset-worker-actions.md
```

New high-fit regulated-property and physical-ops candidates:

- `claims.first_notice_loss_intake_packet`
- `claims.reserve_change_approval_gate`
- `insurance.policy_intake_coverage_snapshot`
- `insurance.underwriting_submission_completeness_gate`
- `insurance.catastrophe_event_alert_packet`
- `risk.property_hazard_risk_score_snapshot`
- `realestate.reso_listing_ingest_validate`
- `facilities.work_order_triage_route`
- `facilities.safety_incident_osha_packet`
- `asset.hardware_asset_lifecycle_receipt`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
    actions = load_actions()
    canonical = {a["action_id"]: a for a in ACTIONS}
    updated_existing = 0
    for index, existing in enumerate(actions):
        candidate = canonical.get(existing["action_id"])
        if candidate is not None and existing != candidate:
            actions[index] = candidate
            updated_existing += 1
    existing_ids = {a["action_id"] for a in actions}
    new_actions = [a for a in ACTIONS if a["action_id"] not in existing_ids]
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
    print(json.dumps({"batch": BATCH, "entries": len(actions), "sources": source_count, "quarantine": quarantine_count, "new_actions": len(new_actions), "updated_existing": updated_existing, "new_sources": source_added, "new_quarantine": quarantine_added}, indent=2))


if __name__ == "__main__":
    main()
