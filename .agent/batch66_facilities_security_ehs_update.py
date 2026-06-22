#!/usr/bin/env python3
"""Append Batch 66 facilities, workplace, physical security, visitor, access, and EHS actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T03:20:49Z"
BATCH = 66
SLICE = "facilities, workplace operations, physical security, visitor management, access control, and environmental health and safety workflows"
NEXT_SLICE = "education, learning operations, admissions, student support, credentialing, and academic administration workflows"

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
    ("microsoft.graph_place", "Microsoft Graph Place Resource", "https://learn.microsoft.com/en-us/graph/api/resources/place?view=graph-rest-1.0", "Microsoft", "Official Microsoft Graph context for places, rooms, room lists, buildings, floors, and workplace location resources."),
    ("microsoft.graph_room", "Microsoft Graph Room Resource", "https://learn.microsoft.com/en-us/graph/api/resources/room?view=graph-rest-1.0", "Microsoft", "Official Microsoft Graph context for rooms, room metadata, capacity, booking behavior, and workplace space resources."),
    ("microsoft.graph_place_checkin", "Microsoft Graph Place Check-In", "https://learn.microsoft.com/en-us/graph/api/place-post-checkins?view=graph-rest-1.0", "Microsoft", "Official Microsoft Graph context for checking in to places, presence-like workplace occupancy signals, and check-in events."),
    ("google.admin_buildings", "Google Admin SDK Buildings Resource", "https://developers.google.com/admin-sdk/directory/reference/rest/v1/resources.buildings", "Google", "Official Google Admin SDK context for buildings, coordinates, addresses, floors, and workplace building metadata."),
    ("google.admin_calendar_resources", "Google Admin SDK Calendar Resources", "https://developers.google.com/admin-sdk/directory/reference/rest/v1/resources.calendars", "Google", "Official Google Admin SDK context for calendar resources, rooms, equipment, features, capacity, and room/resource metadata."),
    ("envoy.developers", "Envoy Developer Documentation", "https://developers.envoy.com/", "Envoy", "Official Envoy developer entry point for visitor, workplace, employee, and location-related integration surfaces."),
    ("envoy.api_reference", "Envoy API Reference", "https://developers.envoy.com/reference", "Envoy", "Official Envoy API reference context for visitor, invite, sign-in, location, employee, and workplace workflow resources."),
    ("kisi.api_docs", "Kisi API Documentation", "https://api.kisi.io/docs", "Kisi", "Official Kisi context for access control API resources, doors, groups, users, locks, events, and credentials."),
    ("brivo.api_docs", "Brivo API Documentation", "https://apidocs.brivo.com/", "Brivo", "Official Brivo context for access-control API resources, users, groups, cards, sites, doors, schedules, and events."),
    ("openpath.api_docs", "Openpath API Reference", "https://openpath.readme.io/reference", "Openpath", "Official Openpath context for access control API resources, users, entries, groups, credentials, and access events."),
    ("verkada.api_docs", "Verkada API Documentation", "https://apidocs.verkada.com/", "Verkada", "Official Verkada context for physical security API resources, cameras, access control, users, sites, and events."),
    ("meraki.api_overview", "Cisco Meraki API Overview", "https://developer.cisco.com/meraki/api-v1/", "Cisco Meraki", "Official Cisco Meraki context for dashboard API resources, devices, organizations, networks, cameras, sensors, and telemetry."),
    ("meraki.sensor_readings", "Cisco Meraki Sensor Readings Latest", "https://developer.cisco.com/meraki/api-v1/get-device-sensor-readings-latest/", "Cisco Meraki", "Official Meraki context for sensor readings such as temperature, humidity, water, door, and environmental telemetry."),
    ("meraki.camera_analytics", "Cisco Meraki Camera Analytics Overview", "https://developer.cisco.com/meraki/api-v1/get-device-camera-analytics-overview/", "Cisco Meraki", "Official Meraki context for camera analytics overview, people detection/analytics, and camera-derived occupancy or event data."),
    ("safetyculture.api_intro", "SafetyCulture API Introduction", "https://developer.safetyculture.com/reference/the-safetyculture-api", "SafetyCulture", "Official SafetyCulture context for inspection, issue, action, asset, schedule, and checklist API surfaces."),
    ("safetyculture.inspections", "SafetyCulture Inspections API", "https://developer.safetyculture.com/reference/getinspections", "SafetyCulture", "Official SafetyCulture context for inspections, inspection metadata, templates, sites, and completed inspection records."),
    ("safetyculture.actions", "SafetyCulture Actions API", "https://developer.safetyculture.com/reference/getactions", "SafetyCulture", "Official SafetyCulture context for corrective actions, assignees, status, due dates, and safety/quality follow-up work."),
    ("osha.recordkeeping", "OSHA Injury and Illness Recordkeeping", "https://www.osha.gov/recordkeeping", "OSHA", "Official OSHA context for workplace injury/illness recordkeeping, logs, posting, reporting, and regulatory obligations."),
    ("osha.incident_reporting", "OSHA Report a Fatality or Severe Injury", "https://www.osha.gov/report", "OSHA", "Official OSHA context for reporting fatalities, hospitalizations, amputations, eye loss, and time-sensitive severe injury reporting."),
    ("iso.occupational_health_safety", "ISO 45001 Occupational Health and Safety", "https://www.iso.org/iso-45001-occupational-health-and-safety.html", "ISO", "Official ISO context for occupational health and safety management systems, risk reduction, worker safety, and continual improvement."),
    ("servicenow.workplace_service_delivery", "ServiceNow Workplace Service Delivery", "https://www.servicenow.com/docs/bundle/yokohama-workplace-service-delivery/page/product/workplace-service-delivery/concept/workplace-service-delivery.html", "ServiceNow", "Official ServiceNow context for workplace service delivery, employee workplace requests, spaces, reservations, and facilities workflows."),
    ("servicenow.environmental_health_safety", "ServiceNow Environmental Health and Safety", "https://www.servicenow.com/docs/bundle/yokohama-environmental-health-safety/page/product/ehs/concept/environmental-health-and-safety.html", "ServiceNow", "Official ServiceNow context for EHS incidents, observations, inspections, corrective actions, and safety management workflows."),
    ("servicenow.security_incident", "ServiceNow Security Incident Response", "https://www.servicenow.com/docs/bundle/yokohama-security-management/page/product/secops-integration-sir/concept/security-incident-response.html", "ServiceNow", "Official ServiceNow context for security incident response, tasks, cases, evidence, and response workflows relevant to physical-security events."),
    ("nist.sp800_116", "NIST SP 800-116 PIV Card Use", "https://csrc.nist.gov/publications/detail/sp/800-116/rev-1/final", "NIST", "Official NIST context for PIV card use in physical access control systems and identity/access assurance principles."),
    ("nist.sp800_53_pe", "NIST SP 800-53 Physical and Environmental Protection", "https://csrc.nist.gov/publications/detail/sp/800-53/rev-5/final", "NIST", "Official NIST security control catalog context including physical and environmental protection control families."),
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
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_facilities_security_ehs_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_facility_security_or_ehs_action_to_human_review_before_physical_access_safety_or_visitor_mutation")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "facility_security_or_ehs_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + site_person_asset_or_incident_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_facility_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_facilities_security_ehs_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "grant_revoke_or_override_physical_access_without_identity_owner_and_policy_receipts",
                "message_visitor_employee_or_emergency_contact_without_verified_event_and_privacy_review",
                "close_safety_security_or_ehs_case_without_evidence_corrective_action_and_owner_receipts",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "site_person_asset_or_incident_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "facilities.space_master_packet", "name": "Space Master Packet", "cat": "data_validation", "score": 49, "sources": ["microsoft.graph_place", "microsoft.graph_room", "google.admin_buildings", "google.admin_calendar_resources"], "one": "Normalize workplace space records with building, floor, room/resource, capacity, features, address, active state, owner, and booking policy.", "problem": "Agents need space-master receipts before booking, occupancy reporting, or workplace routing.", "receipts": ["space_ref", "building_ref", "capacity", "active_status", "decision"], "forbidden": ["book_or_report_space_without_master_record_and_capacity", "hide_inactive_or_duplicate_room", "route_request_to_wrong_building_or_floor"]},
    {"id": "facilities.room_booking_checkin_packet", "name": "Room Booking Check-In Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["microsoft.graph_room", "microsoft.graph_place_checkin", "google.admin_calendar_resources"], "one": "Gate room booking and check-in state with resource, organizer, time window, capacity, attendee count, check-in event, and release/no-show policy.", "problem": "Agents need booking/check-in receipts before releasing rooms or moving meetings.", "receipts": ["room_ref", "booking_ref", "checkin_status", "attendee_count", "decision"], "forbidden": ["release_or_reassign_room_without_booking_and_checkin_receipt", "ignore_capacity_or_accessibility_need", "move_meeting_without_organizer_policy"]},
    {"id": "facilities.desk_neighborhood_assignment_packet", "name": "Desk Neighborhood Assignment Packet", "cat": "workflow_orchestration", "score": 47, "sources": ["microsoft.graph_place", "servicenow.workplace_service_delivery", "google.admin_calendar_resources"], "one": "Assign desks or neighborhoods with employee/team, eligibility, date, capacity, accessibility, adjacency, cleaning state, and manager/workplace approval.", "problem": "Agents need desk assignment receipts before reserving or reassigning flexible workspace.", "receipts": ["assignment_ref", "employee_ref", "space_ref", "date", "decision"], "forbidden": ["assign_desk_without_eligibility_and_capacity", "hide_accessibility_or_cleaning_requirement", "override_manager_or_workplace_policy"]},
    {"id": "facilities.workplace_service_request_packet", "name": "Workplace Service Request Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["servicenow.workplace_service_delivery", "microsoft.graph_place", "google.admin_buildings"], "one": "Route workplace service requests with requester, space, issue type, priority, SLA, photos/details, facility owner, vendor need, and closure criteria.", "problem": "Agents need request receipts before assigning facilities work.", "receipts": ["request_ref", "space_ref", "priority", "owner_ref", "decision"], "forbidden": ["assign_facility_work_without_space_issue_priority_and_owner", "hide_safety_or_vendor_requirement", "close_request_without_completion_evidence"]},
    {"id": "facilities.occupancy_capacity_packet", "name": "Occupancy Capacity Packet", "cat": "context_verification", "score": 48, "sources": ["microsoft.graph_place_checkin", "meraki.camera_analytics", "microsoft.graph_room"], "one": "Review occupancy with check-ins, bookings, camera/sensor aggregates, room capacity, time window, privacy caveats, and utilization decision.", "problem": "Agents need occupancy receipts before capacity planning, alerts, or room-release automation.", "receipts": ["space_ref", "time_window", "occupancy_count", "capacity", "decision"], "forbidden": ["act_on_occupancy_without_source_window_and_privacy_caveat", "identify_individuals_from_aggregate_sensor_data", "override_capacity_policy"]},
    {"id": "facilities.environmental_sensor_threshold_packet", "name": "Environmental Sensor Threshold Packet", "cat": "notification_alerting", "score": 49, "sources": ["meraki.sensor_readings", "nist.sp800_53_pe", "servicenow.workplace_service_delivery"], "one": "Monitor facility environmental readings with sensor, location, threshold, reading time, trend, affected spaces/assets, owner, and escalation action.", "problem": "Agents need sensor receipts before alerting or dispatching facilities work.", "receipts": ["sensor_ref", "location_ref", "reading", "threshold_status", "decision"], "forbidden": ["alert_or_dispatch_without_sensor_location_and_threshold_receipt", "hide_stale_or_missing_reading", "ignore_physical_environment_protection_policy"]},
    {"id": "facilities.cleaning_turnover_task_packet", "name": "Cleaning Turnover Task Packet", "cat": "workflow_orchestration", "score": 47, "sources": ["servicenow.workplace_service_delivery", "microsoft.graph_room", "microsoft.graph_place_checkin"], "one": "Create cleaning/turnover tasks with space, booking/check-in history, spill/issue reason, priority, cleaner assignment, completion evidence, and reopen path.", "problem": "Agents need turnover receipts before reopening shared workplace spaces.", "receipts": ["task_ref", "space_ref", "booking_ref", "completion_status", "decision"], "forbidden": ["mark_space_ready_without_cleaning_completion_receipt", "ignore_reported_spill_or_safety_issue", "assign_task_to_wrong_space_or_vendor"]},
    {"id": "security.visitor_preregistration_packet", "name": "Visitor Preregistration Packet", "cat": "security_compliance", "score": 50, "sources": ["envoy.developers", "envoy.api_reference", "nist.sp800_116"], "one": "Preregister visitors with host, identity fields, visit purpose, site, time window, NDA/screening needs, access scope, and host approval.", "problem": "Agents need visitor preclearance receipts before inviting or admitting visitors.", "receipts": ["visitor_ref", "host_ref", "site_ref", "visit_window", "decision"], "forbidden": ["admit_visitor_without_host_identity_and_visit_window", "grant_access_beyond_visit_scope", "hide_screening_or_document_requirement"]},
    {"id": "security.visitor_checkin_badge_packet", "name": "Visitor Check-In Badge Packet", "cat": "security_compliance", "score": 50, "sources": ["envoy.api_reference", "kisi.api_docs", "brivo.api_docs"], "one": "Gate visitor check-in and badging with preregistration, identity verification, host notification, badge type, access zones, expiry, and check-out state.", "problem": "Agents need check-in receipts before issuing visitor badges or temporary access.", "receipts": ["visitor_ref", "badge_ref", "identity_status", "expiry_at", "decision"], "forbidden": ["issue_badge_without_identity_and_host_receipt", "grant_unbounded_or_unexpired_visitor_access", "hide_missing_checkout"]},
    {"id": "security.access_request_approval_packet", "name": "Access Request Approval Packet", "cat": "human_approval_review", "score": 50, "sources": ["kisi.api_docs", "brivo.api_docs", "openpath.api_docs", "nist.sp800_116"], "one": "Route physical access requests with person, role, site/door/group, business need, duration, manager/security approvers, and least-privilege decision.", "problem": "Agents need approval receipts before changing access-control groups or credentials.", "receipts": ["access_request_ref", "person_ref", "access_scope", "approver_ref", "decision"], "forbidden": ["grant_access_without_manager_security_and_scope_review", "assign_broad_group_without_least_privilege", "hide_temporary_or_sensitive_area_flag"]},
    {"id": "security.badge_lifecycle_revocation_packet", "name": "Badge Lifecycle Revocation Packet", "cat": "security_compliance", "score": 50, "sources": ["kisi.api_docs", "brivo.api_docs", "openpath.api_docs"], "one": "Manage badge lifecycle with credential ID, person, activation, expiration, lost/stolen state, revocation, replacement, and audit evidence.", "problem": "Agents need badge lifecycle receipts before activating, replacing, or revoking credentials.", "receipts": ["credential_ref", "person_ref", "status", "revocation_status", "decision"], "forbidden": ["activate_or_replace_badge_without_owner_and_identity_receipt", "leave_lost_or_terminated_badge_active", "hide_failed_revocation_event"]},
    {"id": "security.access_group_periodic_review_packet", "name": "Access Group Periodic Review Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["kisi.api_docs", "brivo.api_docs", "openpath.api_docs", "nist.sp800_116"], "one": "Review access groups with membership, role alignment, sensitive zones, inactive users, temporary exceptions, approver attestations, and removal plan.", "problem": "Agents need access-review receipts before certifying physical access hygiene.", "receipts": ["access_group_ref", "member_count", "exception_count", "attestation_status", "decision"], "forbidden": ["certify_access_group_without_membership_and_exception_review", "hide_inactive_or_overprivileged_member", "skip_sensitive_area_attestation"]},
    {"id": "security.door_event_exception_packet", "name": "Door Event Exception Packet", "cat": "notification_alerting", "score": 49, "sources": ["kisi.api_docs", "brivo.api_docs", "openpath.api_docs", "verkada.api_docs"], "one": "Detect door exceptions with event type, door/site, person/credential, forced/held-open state, schedule, camera link, and response owner.", "problem": "Agents need door-event receipts before alerting, dispatching, or opening investigations.", "receipts": ["door_event_ref", "door_ref", "event_type", "response_owner", "decision"], "forbidden": ["dispatch_or_accuse_without_verified_door_event_and_context", "hide_schedule_or_camera_corroboration_gap", "unlock_or_override_without_policy"]},
    {"id": "security.camera_event_evidence_packet", "name": "Camera Event Evidence Packet", "cat": "security_compliance", "score": 48, "sources": ["verkada.api_docs", "meraki.camera_analytics", "servicenow.security_incident"], "one": "Package camera-event evidence with site, camera, time window, event type, privacy scope, linked access event, retention, and case owner.", "problem": "Agents need privacy-scoped evidence receipts before using camera data in investigations.", "receipts": ["camera_event_ref", "camera_ref", "time_window", "case_ref", "decision"], "forbidden": ["share_camera_evidence_without_case_owner_and_privacy_scope", "identify_individuals_without_policy", "hide_retention_or_access_event_link"]},
    {"id": "security.after_hours_access_anomaly_packet", "name": "After Hours Access Anomaly Packet", "cat": "notification_alerting", "score": 48, "sources": ["kisi.api_docs", "brivo.api_docs", "servicenow.security_incident"], "one": "Review after-hours access with person, door/site, schedule, authorization, companion events, camera/sensor context, and escalation decision.", "problem": "Agents need anomaly receipts before alerting security or managers.", "receipts": ["access_event_ref", "person_ref", "site_ref", "schedule_status", "decision"], "forbidden": ["escalate_after_hours_access_without_schedule_and_authorization_context", "hide_approved_exception_or_shift", "trigger_response_from_single_uncorroborated_signal"]},
    {"id": "security.physical_incident_case_packet", "name": "Physical Incident Case Packet", "cat": "security_compliance", "score": 49, "sources": ["servicenow.security_incident", "verkada.api_docs", "nist.sp800_53_pe"], "one": "Open physical-security cases with event evidence, site, people/assets, severity, response tasks, notifications, chain-of-custody, and closure criteria.", "problem": "Agents need case receipts before coordinating physical-security response.", "receipts": ["case_ref", "site_ref", "severity", "evidence_count", "decision"], "forbidden": ["close_physical_security_case_without_evidence_response_and_owner", "share_sensitive_case_without_need_to_know", "hide_chain_of_custody_gap"]},
    {"id": "ehs.inspection_checklist_packet", "name": "EHS Inspection Checklist Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["safetyculture.inspections", "safetyculture.api_intro", "iso.occupational_health_safety"], "one": "Run EHS inspections with template, site/area, inspector, checklist items, scores, photos, failures, corrective actions, and approval state.", "problem": "Agents need inspection receipts before claiming workplace safety compliance.", "receipts": ["inspection_ref", "site_ref", "template_ref", "failure_count", "decision"], "forbidden": ["mark_area_compliant_without_completed_inspection_and_failures_review", "hide_photo_or_evidence_gap", "skip_required_inspector_or_template"]},
    {"id": "ehs.hazard_observation_packet", "name": "Hazard Observation Packet", "cat": "notification_alerting", "score": 49, "sources": ["servicenow.environmental_health_safety", "safetyculture.actions", "iso.occupational_health_safety"], "one": "Capture hazard observations with location, hazard type, severity, photos/evidence, immediate controls, owner, due date, and escalation path.", "problem": "Agents need hazard receipts before assigning corrective work or notifying EHS teams.", "receipts": ["hazard_ref", "site_ref", "severity", "owner_ref", "decision"], "forbidden": ["dismiss_or_close_hazard_without_evidence_and_controls", "hide_high_severity_or_repeat_hazard", "notify_wrong_owner_or_site"]},
    {"id": "ehs.near_miss_incident_packet", "name": "Near Miss Incident Packet", "cat": "security_compliance", "score": 50, "sources": ["servicenow.environmental_health_safety", "osha.recordkeeping", "iso.occupational_health_safety"], "one": "Record near misses and incidents with event time, location, people, injury potential, immediate controls, witness/evidence, reporting status, and owner.", "problem": "Agents need incident receipts before regulatory review, investigation, or corrective action.", "receipts": ["incident_ref", "site_ref", "severity", "reporting_status", "decision"], "forbidden": ["close_incident_without_investigation_and_controls", "hide_recordability_or_reporting_deadline", "message_people_without_privacy_review"]},
    {"id": "ehs.corrective_action_followup_packet", "name": "Corrective Action Follow-Up Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["safetyculture.actions", "servicenow.environmental_health_safety", "iso.occupational_health_safety"], "one": "Track corrective actions with linked hazard/inspection/incident, owner, due date, evidence, verification, overdue status, and closure decision.", "problem": "Agents need corrective-action receipts before closing safety findings.", "receipts": ["corrective_action_ref", "linked_record_ref", "owner_ref", "verification_status", "decision"], "forbidden": ["close_corrective_action_without_evidence_and_verification", "hide_overdue_or_repeat_failure", "detach_action_from_source_finding"]},
    {"id": "ehs.training_certification_packet", "name": "EHS Training Certification Packet", "cat": "security_compliance", "score": 48, "sources": ["iso.occupational_health_safety", "servicenow.environmental_health_safety", "osha.recordkeeping"], "one": "Verify safety training and certifications with worker, role, site, course, expiration, required task/hazard, evidence, and supervisor decision.", "problem": "Agents need training receipts before assigning regulated or hazardous workplace tasks.", "receipts": ["training_ref", "worker_ref", "course_ref", "expiry_status", "decision"], "forbidden": ["assign_hazardous_task_without_required_training_receipt", "hide_expired_or_missing_certification", "accept_unverified_training_evidence"]},
    {"id": "ehs.ppe_inventory_compliance_packet", "name": "PPE Inventory Compliance Packet", "cat": "security_compliance", "score": 48, "sources": ["safetyculture.inspections", "servicenow.environmental_health_safety", "iso.occupational_health_safety"], "one": "Check PPE compliance with hazard/task, required equipment, worker/site stock, issuance, inspection, expiry, shortage, and exception handling.", "problem": "Agents need PPE receipts before approving work in controlled areas.", "receipts": ["ppe_ref", "site_ref", "worker_or_area_ref", "shortage_count", "decision"], "forbidden": ["approve_work_without_required_ppe_availability", "hide_expired_or_failed_ppe", "ignore_site_or_task_specific_requirement"]},
    {"id": "ehs.emergency_drill_packet", "name": "Emergency Drill Packet", "cat": "workflow_orchestration", "score": 47, "sources": ["iso.occupational_health_safety", "servicenow.environmental_health_safety", "microsoft.graph_place"], "one": "Plan and record emergency drills with site, scenario, occupants, wardens, notification plan, participation, issues, corrective actions, and review.", "problem": "Agents need drill receipts before claiming readiness or updating emergency plans.", "receipts": ["drill_ref", "site_ref", "scenario", "participation_count", "decision"], "forbidden": ["claim_readiness_without_drill_evidence_and_corrective_actions", "hide_missed_area_or_participant_gap", "notify_people_without approved drill plan"]},
    {"id": "ehs.regulatory_recordkeeping_packet", "name": "Regulatory Recordkeeping Packet", "cat": "legal_ops", "score": 50, "sources": ["osha.recordkeeping", "osha.incident_reporting", "iso.occupational_health_safety"], "one": "Prepare safety recordkeeping with incident classification, recordability, reporting deadlines, logs, privacy fields, posting/review status, and owner approval.", "problem": "Agents need regulatory receipts before submitting, posting, or closing safety records.", "receipts": ["recordkeeping_ref", "incident_ref", "recordability_status", "deadline_status", "decision"], "forbidden": ["submit_or_close_record_without_recordability_and_deadline_review", "expose_private_health_information", "miss_severe_injury_reporting_window"]},
    {"id": "ehs.exposure_environmental_reading_packet", "name": "Exposure Environmental Reading Packet", "cat": "context_verification", "score": 48, "sources": ["meraki.sensor_readings", "servicenow.environmental_health_safety", "iso.occupational_health_safety"], "one": "Review exposure/environment readings with sensor, site, threshold, worker/area scope, duration, calibration caveat, controls, and escalation decision.", "problem": "Agents need exposure receipts before alerting, evacuating, or closing EHS observations.", "receipts": ["reading_ref", "site_ref", "threshold_status", "duration", "decision"], "forbidden": ["evacuate_or_close_exposure_case_without_sensor_threshold_and_scope", "hide_calibration_or_staleness_caveat", "ignore_required_controls"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "room, desk, occupancy, cleaning, or workplace-service automation acted without authoritative space records, capacity, booking/check-in state, accessibility needs, privacy caveats, and owner receipts", "url": URLS["microsoft.graph_place"], "reason": "Workplace automation affects employee experience, privacy, and site operations.", "risk": "privacy", "safe_alternative": "Use space master, room booking/check-in, desk assignment, workplace service, occupancy, environmental sensor, and cleaning packets."},
    {"item": "visitor, badge, access group, door unlock, or credential lifecycle changed without verified identity, host/manager/security approval, access scope, expiry, least-privilege, and revocation receipts", "url": URLS["kisi.api_docs"], "reason": "Physical access changes can create safety and security risk.", "risk": "unsafe", "safe_alternative": "Use visitor preregistration, check-in/badge, access request approval, badge lifecycle, and access group review packets."},
    {"item": "physical-security alert, camera evidence, after-hours anomaly, or incident case escalated or closed without verified events, site/person scope, privacy review, evidence retention, owner, and response receipts", "url": URLS["verkada.api_docs"], "reason": "Security investigations require careful evidence handling and privacy boundaries.", "risk": "privacy", "safe_alternative": "Use door event, camera evidence, after-hours anomaly, and physical incident case packets."},
    {"item": "EHS inspection, hazard, near miss, corrective action, training, PPE, or emergency drill closed without source evidence, responsible owner, due dates, verification, affected-site scope, and safety review", "url": URLS["safetyculture.inspections"], "reason": "Safety workflow shortcuts can hide hazards or leave controls incomplete.", "risk": "unsafe", "safe_alternative": "Use inspection checklist, hazard observation, near miss, corrective action, training, PPE, and emergency drill packets."},
    {"item": "regulatory safety record, severe-injury report, or exposure/environmental case submitted or closed without recordability, reporting deadline, privacy fields, threshold evidence, and owner approval", "url": URLS["osha.recordkeeping"], "reason": "Regulatory and health/safety records have legal, privacy, and deadline-sensitive requirements.", "risk": "privacy", "safe_alternative": "Use regulatory recordkeeping and exposure/environmental reading packets."},
]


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
    marker = "## Batch 66 - Facilities, workplace operations, physical security, visitor management, access control, and environmental health and safety workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for Microsoft Graph Places/Rooms, Google Admin resources, Envoy, Kisi, Brivo, Openpath, Verkada, Meraki sensors/cameras, SafetyCulture inspections/actions, OSHA recordkeeping/reporting, ISO 45001, ServiceNow Workplace/EHS/Security Incident, and NIST physical access and physical/environmental protection controls.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["workplace space governance workflow", "visitor check-in workflow", "physical access review workflow", "EHS corrective action workflow", "regulatory safety recordkeeping workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["room check-in endpoint", "visitor preregistration endpoint", "door exception alert endpoint", "hazard observation endpoint", "EHS regulatory deadline endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["occupancy aggregation worker", "access group review worker", "camera evidence packaging worker", "EHS corrective action followup worker", "environmental threshold monitor worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["workplace request classifier", "security incident evidence reviewer", "access review exception summarizer", "EHS hazard severity reviewer", "regulatory safety recordkeeping reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["workplace space MCP tool", "visitor check-in MCP tool", "access review MCP tool", "physical incident MCP tool", "EHS inspection MCP tool"])
    write_json(ROOT / "catalog" / "facilities-security-ehs-patterns.json", {"schema": "common-capability-actions.facilities_security_ehs_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "facilities-security-ehs-worker-actions.md").write_text(f"""# Facilities, Workplace Operations, Physical Security, Visitor Management, Access Control, And EHS Worker Actions

Batch completed: `{NOW}`

This slice adds space master data, room booking/check-ins, desk/neighborhood
assignments, workplace service requests, occupancy/capacity review,
environmental sensor thresholds, cleaning turnover, visitor preregistration,
visitor check-in/badging, access request approvals, badge lifecycle,
access-group reviews, door exceptions, camera evidence, after-hours anomalies,
physical incident cases, EHS inspections, hazards, near misses, corrective
actions, training/certification, PPE compliance, emergency drills, regulatory
recordkeeping, and exposure/environment readings.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Workplace automation needs authoritative space records, capacity, booking,
  check-in, accessibility, privacy, and owner receipts.
- Physical access automation should be least-privilege, time-bounded,
  identity-backed, and auditable before credentials or access groups change.
- Security evidence workflows need privacy scope, retention, chain-of-custody,
  case ownership, and verified event context.
- EHS workflows need inspection evidence, hazard severity, corrective action,
  training/PPE, recordability, deadlines, and verification receipts.

## Honest Gaps

- No package was installed and no Microsoft Graph, Google Admin, Envoy, Kisi,
  Brivo, Openpath, Verkada, Meraki, SafetyCulture, OSHA, ISO, ServiceNow, NIST,
  cloud resource, paid API, secret, browser, container, or production
  facilities/security/EHS system was executed or called by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local facilities/security/EHS integration is
  configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "facilities-security-ehs.md"
    marker = "## Batch 66 Expansion"
    text = path.read_text() if path.exists() else "# Facilities / Workplace / Physical Security / Visitor Management / Access Control / EHS Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Workplace operations: space master data, room booking/check-ins, desk
  assignments, workplace service requests, occupancy, environmental sensors,
  and cleaning turnover.
- Physical security: visitor preregistration, visitor badging, access request
  approvals, credential lifecycle, access group reviews, door exceptions,
  camera evidence, anomaly review, and incident cases.
- EHS operations: inspections, hazards, near misses, corrective actions,
  training, PPE, emergency drills, regulatory recordkeeping, and exposure
  readings.

Representative Batch 66 action IDs:

{action_ids}

Primary Batch 66 report:

```text
/home/username/code_projects/common-capability-actions/reports/facilities-security-ehs-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: sixty-six bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 66 added facilities, workplace operations, physical security, visitor
management, access control, and environmental health and safety workflow
actions. High-fit additions include space master data, room booking/check-ins,
desk/neighborhood assignments, workplace service requests, occupancy/capacity,
environmental thresholds, cleaning turnover, visitor preregistration, visitor
badging, physical access approvals, badge lifecycle, access-group reviews, door
events, camera evidence, after-hours anomalies, physical incident cases, EHS
inspections, hazards, near misses, corrective actions, training, PPE,
emergency drills, regulatory recordkeeping, and exposure readings.

Strategic finding:

Teleon should treat facilities, physical security, and EHS automation as
governed physical-world work. Agents need space, identity, access, visitor,
sensor, camera, inspection, hazard, privacy, recordkeeping, and owner receipts
before changing access, messaging people, closing incidents, or claiming
workplace safety/compliance state.

No packages were installed. No Microsoft Graph, Google Admin, Envoy, Kisi,
Brivo, Openpath, Verkada, Meraki, SafetyCulture, OSHA, ISO, ServiceNow, NIST,
cloud resource, paid API, secret, browser, container, or production
facilities/security/EHS system was used by this batch.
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
        "Microsoft Graph Places/Rooms, Google Admin resources, Envoy, Kisi, Brivo, Openpath, Verkada, Meraki, SafetyCulture, OSHA, ISO, ServiceNow, and NIST docs for workplace, physical security, access control, visitor, and EHS workflows",
        "Facilities workflows covering space master data, room check-ins, desk assignment, workplace requests, occupancy, environmental sensors, and cleaning turnover",
        "Physical security and EHS workflows covering visitors, badges, access requests, access reviews, door events, camera evidence, incidents, inspections, hazards, corrective actions, training, PPE, drills, and regulatory records",
    ]
    state["batch_66"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/facilities-security-ehs-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_66"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 66 - Facilities, workplace operations, physical security, visitor management, access control, and environmental health and safety workflows"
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
- Added `catalog/facilities-security-ehs-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/facilities-security-ehs-worker-actions.md`.
- Added `use-cases/facilities-security-ehs.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Workplace operations need space, capacity, booking, check-in, accessibility,
  privacy, sensor, and owner receipts.
- Physical access changes need identity, host/manager/security approvals,
  least privilege, expiry, revocation, and access-review receipts.
- Physical-security cases need verified events, privacy scope, evidence
  retention, chain-of-custody, and response ownership.
- EHS workflows need inspection, hazard, corrective action, training, PPE,
  recordability, deadline, and verification receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No facilities, access control, EHS, cloud resource, paid API, secret,
  browser, container, or production system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 66" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 66

Completed facilities, workplace operations, physical security, visitor
management, access control, and environmental health and safety workflow
research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/facilities-security-ehs-worker-actions.md
```

New high-fit facilities/security/EHS candidates:

- `facilities.space_master_packet`
- `facilities.environmental_sensor_threshold_packet`
- `security.visitor_checkin_badge_packet`
- `security.access_request_approval_packet`
- `security.badge_lifecycle_revocation_packet`
- `security.door_event_exception_packet`
- `security.physical_incident_case_packet`
- `ehs.inspection_checklist_packet`
- `ehs.near_miss_incident_packet`
- `ehs.regulatory_recordkeeping_packet`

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

    print(json.dumps({
        "batch": BATCH,
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": source_added,
        "new_quarantine": quarantine_added,
    }, indent=2))


if __name__ == "__main__":
    main()
