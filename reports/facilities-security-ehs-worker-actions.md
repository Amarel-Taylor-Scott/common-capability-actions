# Facilities, Workplace Operations, Physical Security, Visitor Management, Access Control, And EHS Worker Actions

Batch completed: `2026-06-10T03:20:49Z`

This slice adds space master data, room booking/check-ins, desk/neighborhood
assignments, workplace service requests, occupancy/capacity review,
environmental sensor thresholds, cleaning turnover, visitor preregistration,
visitor check-in/badging, access request approvals, badge lifecycle,
access-group reviews, door exceptions, camera evidence, after-hours anomalies,
physical incident cases, EHS inspections, hazards, near misses, corrective
actions, training/certification, PPE compliance, emergency drills, regulatory
recordkeeping, and exposure/environment readings.

## Sources

- Microsoft Graph Place Resource: https://learn.microsoft.com/en-us/graph/api/resources/place?view=graph-rest-1.0
- Microsoft Graph Room Resource: https://learn.microsoft.com/en-us/graph/api/resources/room?view=graph-rest-1.0
- Microsoft Graph Place Check-In: https://learn.microsoft.com/en-us/graph/api/place-post-checkins?view=graph-rest-1.0
- Google Admin SDK Buildings Resource: https://developers.google.com/admin-sdk/directory/reference/rest/v1/resources.buildings
- Google Admin SDK Calendar Resources: https://developers.google.com/admin-sdk/directory/reference/rest/v1/resources.calendars
- Envoy Developer Documentation: https://developers.envoy.com/
- Envoy API Reference: https://developers.envoy.com/reference
- Kisi API Documentation: https://api.kisi.io/docs
- Brivo API Documentation: https://apidocs.brivo.com/
- Openpath API Reference: https://openpath.readme.io/reference
- Verkada API Documentation: https://apidocs.verkada.com/
- Cisco Meraki API Overview: https://developer.cisco.com/meraki/api-v1/
- Cisco Meraki Sensor Readings Latest: https://developer.cisco.com/meraki/api-v1/get-device-sensor-readings-latest/
- Cisco Meraki Camera Analytics Overview: https://developer.cisco.com/meraki/api-v1/get-device-camera-analytics-overview/
- SafetyCulture API Introduction: https://developer.safetyculture.com/reference/the-safetyculture-api
- SafetyCulture Inspections API: https://developer.safetyculture.com/reference/getinspections
- SafetyCulture Actions API: https://developer.safetyculture.com/reference/getactions
- OSHA Injury and Illness Recordkeeping: https://www.osha.gov/recordkeeping
- OSHA Report a Fatality or Severe Injury: https://www.osha.gov/report
- ISO 45001 Occupational Health and Safety: https://www.iso.org/iso-45001-occupational-health-and-safety.html
- ServiceNow Workplace Service Delivery: https://www.servicenow.com/docs/bundle/yokohama-workplace-service-delivery/page/product/workplace-service-delivery/concept/workplace-service-delivery.html
- ServiceNow Environmental Health and Safety: https://www.servicenow.com/docs/bundle/yokohama-environmental-health-safety/page/product/ehs/concept/environmental-health-and-safety.html
- ServiceNow Security Incident Response: https://www.servicenow.com/docs/bundle/yokohama-security-management/page/product/secops-integration-sir/concept/security-incident-response.html
- NIST SP 800-116 PIV Card Use: https://csrc.nist.gov/publications/detail/sp/800-116/rev-1/final
- NIST SP 800-53 Physical and Environmental Protection: https://csrc.nist.gov/publications/detail/sp/800-53/rev-5/final

## New Actions

- `facilities.space_master_packet` (49/50): Normalize workplace space records with building, floor, room/resource, capacity, features, address, active state, owner, and booking policy.
- `facilities.room_booking_checkin_packet` (48/50): Gate room booking and check-in state with resource, organizer, time window, capacity, attendee count, check-in event, and release/no-show policy.
- `facilities.desk_neighborhood_assignment_packet` (47/50): Assign desks or neighborhoods with employee/team, eligibility, date, capacity, accessibility, adjacency, cleaning state, and manager/workplace approval.
- `facilities.workplace_service_request_packet` (48/50): Route workplace service requests with requester, space, issue type, priority, SLA, photos/details, facility owner, vendor need, and closure criteria.
- `facilities.occupancy_capacity_packet` (48/50): Review occupancy with check-ins, bookings, camera/sensor aggregates, room capacity, time window, privacy caveats, and utilization decision.
- `facilities.environmental_sensor_threshold_packet` (49/50): Monitor facility environmental readings with sensor, location, threshold, reading time, trend, affected spaces/assets, owner, and escalation action.
- `facilities.cleaning_turnover_task_packet` (47/50): Create cleaning/turnover tasks with space, booking/check-in history, spill/issue reason, priority, cleaner assignment, completion evidence, and reopen path.
- `security.visitor_preregistration_packet` (50/50): Preregister visitors with host, identity fields, visit purpose, site, time window, NDA/screening needs, access scope, and host approval.
- `security.visitor_checkin_badge_packet` (50/50): Gate visitor check-in and badging with preregistration, identity verification, host notification, badge type, access zones, expiry, and check-out state.
- `security.access_request_approval_packet` (50/50): Route physical access requests with person, role, site/door/group, business need, duration, manager/security approvers, and least-privilege decision.
- `security.badge_lifecycle_revocation_packet` (50/50): Manage badge lifecycle with credential ID, person, activation, expiration, lost/stolen state, revocation, replacement, and audit evidence.
- `security.access_group_periodic_review_packet` (49/50): Review access groups with membership, role alignment, sensitive zones, inactive users, temporary exceptions, approver attestations, and removal plan.
- `security.door_event_exception_packet` (49/50): Detect door exceptions with event type, door/site, person/credential, forced/held-open state, schedule, camera link, and response owner.
- `security.camera_event_evidence_packet` (48/50): Package camera-event evidence with site, camera, time window, event type, privacy scope, linked access event, retention, and case owner.
- `security.after_hours_access_anomaly_packet` (48/50): Review after-hours access with person, door/site, schedule, authorization, companion events, camera/sensor context, and escalation decision.
- `security.physical_incident_case_packet` (49/50): Open physical-security cases with event evidence, site, people/assets, severity, response tasks, notifications, chain-of-custody, and closure criteria.
- `ehs.inspection_checklist_packet` (49/50): Run EHS inspections with template, site/area, inspector, checklist items, scores, photos, failures, corrective actions, and approval state.
- `ehs.hazard_observation_packet` (49/50): Capture hazard observations with location, hazard type, severity, photos/evidence, immediate controls, owner, due date, and escalation path.
- `ehs.near_miss_incident_packet` (50/50): Record near misses and incidents with event time, location, people, injury potential, immediate controls, witness/evidence, reporting status, and owner.
- `ehs.corrective_action_followup_packet` (49/50): Track corrective actions with linked hazard/inspection/incident, owner, due date, evidence, verification, overdue status, and closure decision.
- `ehs.training_certification_packet` (48/50): Verify safety training and certifications with worker, role, site, course, expiration, required task/hazard, evidence, and supervisor decision.
- `ehs.ppe_inventory_compliance_packet` (48/50): Check PPE compliance with hazard/task, required equipment, worker/site stock, issuance, inspection, expiry, shortage, and exception handling.
- `ehs.emergency_drill_packet` (47/50): Plan and record emergency drills with site, scenario, occupants, wardens, notification plan, participation, issues, corrective actions, and review.
- `ehs.regulatory_recordkeeping_packet` (50/50): Prepare safety recordkeeping with incident classification, recordability, reporting deadlines, logs, privacy fields, posting/review status, and owner approval.
- `ehs.exposure_environmental_reading_packet` (48/50): Review exposure/environment readings with sensor, site, threshold, worker/area scope, duration, calibration caveat, controls, and escalation decision.

## Highest-Fit Candidates

- `ehs.near_miss_incident_packet` - Near Miss Incident Packet
- `ehs.regulatory_recordkeeping_packet` - Regulatory Recordkeeping Packet
- `security.access_request_approval_packet` - Access Request Approval Packet
- `security.badge_lifecycle_revocation_packet` - Badge Lifecycle Revocation Packet
- `security.visitor_checkin_badge_packet` - Visitor Check-In Badge Packet
- `security.visitor_preregistration_packet` - Visitor Preregistration Packet
- `ehs.corrective_action_followup_packet` - Corrective Action Follow-Up Packet
- `ehs.hazard_observation_packet` - Hazard Observation Packet
- `ehs.inspection_checklist_packet` - EHS Inspection Checklist Packet
- `facilities.environmental_sensor_threshold_packet` - Environmental Sensor Threshold Packet
- `facilities.space_master_packet` - Space Master Packet
- `security.access_group_periodic_review_packet` - Access Group Periodic Review Packet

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
