# Real Estate, Property Management, Construction, Facilities, Tenant Services, And Asset Lifecycle Worker Actions

Batch completed: `2026-06-10T04:05:43Z`

This slice adds listing compliance, offer/disclosure deadlines, rent rolls,
lease abstract obligations, tenant screening, move-in/move-out condition and
deposit handling, tenant maintenance, accommodations, renewals, delinquency,
construction RFIs, submittals, change exposure, daily logs, punch lists, BCF
issues, IFC/COBie handover, BMS point mapping, HVAC alarms, IAQ exceptions,
demand response, warranty claims, and capex renewal prioritization.

## Sources

- RESO Data Dictionary: https://www.reso.org/data-dictionary/
- RESO Web API: https://www.reso.org/web-api/
- OSCRE Industry Data Model Standards: https://www.oscre.org/standards/
- HUD Fair Housing Act Overview: https://www.hud.gov/program_offices/fair_housing_equal_opp/fair_housing_act_overview
- HUD NSPIRE Standards: https://www.hud.gov/program_offices/public_indian_housing/reac/nspire/standards
- FTC Using Consumer Reports: What Landlords Need to Know: https://www.ftc.gov/business-guidance/resources/using-consumer-reports-what-landlords-need-know
- CFPB Consumer Reporting Companies: https://www.consumerfinance.gov/consumer-tools/credit-reports-and-scores/consumer-reporting-companies/
- Procore REST API Overview: https://developers.procore.com/documentation/rest-api-overview
- Autodesk Construction Cloud API: https://aps.autodesk.com/developer/overview/construction-cloud-api
- buildingSMART IFC: https://technical.buildingsmart.org/standards/ifc/
- buildingSMART BCF: https://technical.buildingsmart.org/standards/bcf/
- NIBS COBie: https://www.nibs.org/projects/cobie
- ENERGY STAR Portfolio Manager Web Services: https://portfoliomanager.energystar.gov/webservices/home
- Project Haystack Documentation: https://project-haystack.org/doc/docHaystack/Overview
- Brick Schema: https://docs.brickschema.org/
- OpenADR Specifications: https://www.openadr.org/specification
- OSHA Recordkeeping Forms: https://www.osha.gov/recordkeeping/forms
- EPA Indoor Air Quality: https://www.epa.gov/indoor-air-quality-iaq
- ISO 55001 Asset Management: https://www.iso.org/standard/55089.html
- IFMA Facility Management Body of Knowledge: https://www.ifma.org/resources/fm-bok/
- CISA Security of Soft Targets and Crowded Places: https://www.cisa.gov/topics/physical-security/security-soft-targets-and-crowded-places
- ENERGY STAR Buildings and Plants: https://www.energystar.gov/buildings
- NIST Cyber-Physical Systems: https://www.nist.gov/cps
- International Code Council Codes: https://www.iccsafe.org/products-and-services/i-codes/2018-i-codes/ibc/
- GS1 EPCIS Standard: https://www.gs1.org/standards/epcis

## New Actions

- `realestate.listing_compliance_publish_packet` (50/50): Gate listing publication with property fields, media, price/status, broker/source authority, fair-housing language, attribution, and update receipt.
- `realestate.offer_disclosure_deadline_packet` (48/50): Track offer, contingency, disclosure, counter, signature, expiration, fair-housing caveat, and agent/broker review status.
- `property.rent_roll_reconciliation_packet` (49/50): Reconcile rent rolls with units, tenants, lease terms, charges, concessions, balances, occupancy status, deposits, and accounting period.
- `property.lease_abstract_obligation_packet` (49/50): Extract lease obligations with parties, premises, term, rent, options, notices, maintenance, insurance, restrictions, renewal, and reviewer caveats.
- `property.tenant_screening_adverse_action_packet` (50/50): Gate tenant screening decisions with applicant, consumer-report source, criteria, adverse-action notice, dispute path, fair-housing review, and approval.
- `property.move_in_condition_packet` (48/50): Record move-in condition with unit, inspection checklist, photos, meter/key handoff, defects, tenant acknowledgement, and repair commitments.
- `property.move_out_security_deposit_packet` (49/50): Prepare move-out and deposit disposition with condition delta, charges, receipts, legal deadlines, forwarding address, approvals, and dispute path.
- `tenant.maintenance_request_sla_packet` (49/50): Route tenant maintenance requests with unit, issue category, urgency, access permission, SLA, vendor/tech assignment, status updates, and closure evidence.
- `tenant.reasonable_accommodation_request_packet` (50/50): Handle accommodation requests with tenant/applicant, requested change, documentation boundary, property impact, interactive-process notes, privacy, and decision.
- `tenant.lease_renewal_notice_packet` (48/50): Prepare renewal packets with lease dates, notice window, rent change, options, local policy caveats, tenant preference, owner approval, and delivery receipt.
- `tenant.rent_delinquency_payment_plan_packet` (48/50): Review rent delinquency with ledger, notices, payment plan terms, assistance referrals, hardship notes, fees, legal hold, and owner approval.
- `construction.rfi_response_due_packet` (49/50): Track RFIs with project, spec/drawing refs, question, responsible contractor/designer, due date, impacts, answer, and distribution status.
- `construction.submittal_review_gate_packet` (49/50): Gate submittals with spec section, package, version, reviewer, status, comments, resubmittal cycle, distribution, and procurement impact.
- `construction.change_order_exposure_packet` (50/50): Assemble change exposure with scope, cost estimate, schedule impact, related RFIs/submittals, contract line, contingency, approvals, and status.
- `construction.daily_log_safety_packet` (48/50): Capture daily logs with crews, weather, deliveries, equipment, safety incidents, observations, visitors, work performed, and superintendent approval.
- `construction.punch_list_closeout_packet` (48/50): Close punch items with location, trade, photos, deficiency, assignee, due date, verification, owner/architect signoff, and warranty handoff.
- `construction.bim_bcf_issue_packet` (48/50): Track BIM coordination issues with viewpoints, components, comments, priority, assignee, status, model version, and resolution evidence.
- `construction.ifc_model_handover_packet` (49/50): Validate IFC handover with model version, spaces, systems, elements, classifications, property sets, validation errors, and owner acceptance.
- `facilities.cobie_asset_handover_packet` (49/50): Ingest COBie handover data with facilities, floors, spaces, systems, types, components, warranties, spares, contacts, and acceptance status.
- `facilities.bms_point_mapping_packet` (49/50): Map building-management points to equipment, sensors, zones, units, tags, relationships, control intent, and OT/security review.
- `facilities.hvac_alarm_fault_triage_packet` (49/50): Triage HVAC faults with equipment, points, alarm threshold, occupancy/energy context, priority, work order, override state, and resolution receipt.
- `facilities.iaq_exception_review_packet` (48/50): Review indoor-air-quality exceptions with sensors, zones, thresholds, occupancy, ventilation context, work order, notification scope, and reviewer decision.
- `facilities.demand_response_event_packet` (48/50): Handle demand-response events with site, meters, event window, baseline, shed strategy, occupant constraints, opt-out/override, and settlement receipt.
- `asset.warranty_claim_evidence_packet` (48/50): Prepare warranty claims with asset, serial/lot, installation date, warranty terms, failure evidence, maintenance history, custody, and claim decision.
- `asset.capex_renewal_prioritization_packet` (49/50): Rank renewal candidates with asset condition, age, risk, energy impact, downtime, maintenance cost, compliance, budget scenario, and reviewer decision.

## Highest-Fit Candidates

- `construction.change_order_exposure_packet` - Construction Change Order Exposure Packet
- `property.tenant_screening_adverse_action_packet` - Tenant Screening Adverse Action Packet
- `realestate.listing_compliance_publish_packet` - Listing Compliance Publish Packet
- `tenant.reasonable_accommodation_request_packet` - Reasonable Accommodation Request Packet
- `asset.capex_renewal_prioritization_packet` - Capex Renewal Prioritization Packet
- `construction.ifc_model_handover_packet` - IFC Model Handover Packet
- `construction.rfi_response_due_packet` - Construction RFI Response Due Packet
- `construction.submittal_review_gate_packet` - Construction Submittal Review Gate Packet
- `facilities.bms_point_mapping_packet` - BMS Point Mapping Packet
- `facilities.cobie_asset_handover_packet` - COBie Asset Handover Packet
- `facilities.hvac_alarm_fault_triage_packet` - HVAC Alarm Fault Triage Packet
- `property.lease_abstract_obligation_packet` - Lease Abstract Obligation Packet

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
