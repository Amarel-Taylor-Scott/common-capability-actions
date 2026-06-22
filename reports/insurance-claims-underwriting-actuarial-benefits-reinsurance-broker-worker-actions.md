# Insurance Claims, Underwriting, Actuarial, Benefits Administration, Reinsurance, Risk Pooling, And Broker Operations Worker Actions

Batch 75 completed: `2026-06-10T04:47:11Z`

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

- ACORD Standards: https://www.acord.org/standards
- NAIC Risk-Based Capital: https://content.naic.org/cipr-topics/risk-based-capital
- NAIC Market Conduct Annual Statement: https://content.naic.org/industry/market-conduct-annual-statement
- NAIC Insurance Fraud: https://content.naic.org/insurance-topics/insurance-fraud
- NAIC Own Risk and Solvency Assessment: https://content.naic.org/cipr-topics/own-risk-and-solvency-assessment-orsa
- NIPR Licensing Center: https://nipr.com/licensing-center
- SERFF Filing Access: https://www.serff.com/
- HL7 FHIR Claim: https://hl7.org/fhir/claim.html
- HL7 FHIR ExplanationOfBenefit: https://hl7.org/fhir/explanationofbenefit.html
- HL7 FHIR Coverage: https://hl7.org/fhir/coverage.html
- CMS Administrative Simplification: https://www.cms.gov/priorities/key-initiatives/burden-reduction/administrative-simplification
- CMS Appeals and Grievances: https://www.cms.gov/medicare/appeals-grievances
- CMS HCPCS: https://www.cms.gov/medicare/coding-billing/healthcare-common-procedure-system
- DOL ERISA: https://www.dol.gov/general/topic/health-plans/erisa
- DOL COBRA: https://www.dol.gov/general/topic/health-plans/cobra
- HealthCare.gov Appeals: https://www.healthcare.gov/marketplace-appeals/
- FEMA National Flood Insurance Program: https://www.fema.gov/flood-insurance
- OpenFEMA Disaster Declarations Summaries: https://www.fema.gov/openfema-data-page/disaster-declarations-summaries-v2
- USGS Earthquake API: https://earthquake.usgs.gov/fdsnws/event/1/
- NOAA Storm Events Database: https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ncdc:C00773
- IFRS 17 Insurance Contracts: https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/
- IAIS Insurance Core Principles: https://www.iaisweb.org/activities-topics/standard-setting/insurance-core-principles/
- CMS Medicare Secondary Payer: https://www.cms.gov/medicare/coordination-benefits-recovery/overview/medicare-secondary-payer
- X12 Health Care Claim and Payment Standards: https://x12.org/products
- State Based Systems: https://www.statebasedsystems.com/

## New Actions

- `insurance.policy_change_endorsement_review_packet` (49/50): Review policy endorsements with insured, policy term, coverage/limit/deductible changes, premium impact, filed-form authority, effective date, and approval.
- `insurance.renewal_nonrenewal_notice_packet` (49/50): Prepare renewal, conditional renewal, or nonrenewal evidence with policy, jurisdiction, notice reason, delivery window, underwriting rationale, and reviewer decision.
- `insurance.premium_audit_exposure_packet` (48/50): Assemble premium-audit evidence with classification, payroll/sales/exposure basis, policy term, audit period, prior estimates, variance, dispute route, and invoice decision.
- `insurance.certificate_of_insurance_issue_packet` (48/50): Validate certificate requests with insured, policy, limits, holder, endorsements, producer authority, expiration, disclaimer, delivery, and audit trail.
- `claims.fnol_triage_severity_packet` (49/50): Triage first notice of loss with policy, claimant, loss date, cause, severity, injuries, jurisdiction, coverage flags, assignment, and acknowledgement.
- `claims.litigation_hold_claim_file_packet` (49/50): Apply claim-file litigation hold with claimant, matter, documents, communications, adjuster notes, retention scope, custodian, and legal review.
- `claims.salvage_recovery_title_packet` (48/50): Manage salvage recovery with total-loss status, asset title, lienholder, valuation, storage fees, auction/recovery route, proceeds, and approval.
- `claims.healthcare_837_claim_validation_packet` (50/50): Validate healthcare claim submissions with member, coverage, provider, diagnoses, procedures, HCPCS/CPT, service dates, prior auth, coordination, and errors.
- `claims.healthcare_835_remittance_reconciliation_packet` (49/50): Reconcile remittance and EOB data with claim, payment, adjustments, denial codes, patient responsibility, payment date, ERA/EOB source, and posting decision.
- `claims.prior_authorization_medical_necessity_packet` (50/50): Prepare prior authorization evidence with member coverage, requested service, diagnosis/procedure codes, medical necessity criteria, provider notes, deadline, and decision.
- `claims.appeal_grievance_deadline_packet` (49/50): Track appeals and grievances with decision notice, issue, member/claim, filing deadline, level, evidence, acknowledgement, reviewer, and outcome.
- `claims.catastrophe_event_exposure_match_packet` (49/50): Match catastrophe events to policies and exposures with event source, peril, location, date/time window, insured assets, policy terms, and alert route.
- `underwriting.property_cat_model_input_packet` (49/50): Validate catastrophe model inputs with location, construction, occupancy, values, limits, deductibles, secondary modifiers, hazard layers, and assumption caveats.
- `underwriting.auto_driver_vehicle_risk_packet` (48/50): Review auto underwriting evidence with drivers, vehicles, garaging, usage, limits, prior losses, violations, telematics caveats, and rating decision.
- `underwriting.life_insurance_evidence_packet` (49/50): Assemble life underwriting evidence with applicant, coverage amount, age, medical/financial evidence, beneficiary, insurable interest, risk class, and review.
- `underwriting.commercial_submission_loss_run_packet` (49/50): Normalize commercial submissions and loss runs with insured, operations, exposures, coverage, prior claims, large losses, trend caveats, and underwriter review.
- `actuarial.ibnr_triangle_data_quality_packet` (50/50): Validate loss triangles with accident/report/payment periods, paid/incurred values, claim counts, development age, exclusions, outliers, and data-quality decision.
- `actuarial.rate_indication_assumption_packet` (49/50): Prepare rate indication evidence with experience period, premium/loss, trend, credibility, expenses, profit, catastrophe load, dislocation, and filing caveats.
- `actuarial.reserve_adequacy_review_packet` (50/50): Review reserve adequacy with valuation date, claims liabilities, risk adjustment, discounting, methods, sensitivities, management actions, and signoff.
- `benefits.erisa_plan_document_packet` (49/50): Validate benefit-plan documents with plan sponsor, SPD, eligibility, funding, fiduciary contacts, amendments, effective dates, participant notices, and review.
- `benefits.cobra_qualifying_event_notice_packet` (49/50): Track COBRA qualifying events with participant, event type, coverage, notice deadline, election period, premium, delivery, and administrator decision.
- `benefits.plan_eligibility_census_reconciliation_packet` (48/50): Reconcile eligibility census data with plan terms, employee/dependent records, coverage tiers, effective dates, Medicare coordination, and variance review.
- `reinsurance.treaty_cession_bordereau_packet` (49/50): Prepare treaty cession bordereaux with cedent, treaty, risks/claims, premium, commission, loss, attachment, retention, period, and reinsurer review.
- `reinsurance.recoverable_collateral_packet` (49/50): Review reinsurance recoverables with reinsurer, treaty, claim, aging, dispute, collateral, credit risk, admissibility caveat, and approval.
- `broker.producer_license_appointment_packet` (50/50): Validate producer license and appointments with state, line of authority, carrier appointment, expiration, continuing education caveat, status, and review.

## Highest-Fit Candidates

- `actuarial.ibnr_triangle_data_quality_packet` - IBNR Triangle Data Quality Packet
- `actuarial.reserve_adequacy_review_packet` - Reserve Adequacy Review Packet
- `broker.producer_license_appointment_packet` - Producer License Appointment Packet
- `claims.healthcare_837_claim_validation_packet` - Healthcare 837 Claim Validation Packet
- `claims.prior_authorization_medical_necessity_packet` - Prior Authorization Medical Necessity Packet
- `actuarial.rate_indication_assumption_packet` - Rate Indication Assumption Packet
- `benefits.cobra_qualifying_event_notice_packet` - COBRA Qualifying Event Notice Packet
- `benefits.erisa_plan_document_packet` - ERISA Plan Document Packet
- `claims.appeal_grievance_deadline_packet` - Appeal Grievance Deadline Packet
- `claims.catastrophe_event_exposure_match_packet` - Catastrophe Event Exposure Match Packet
- `claims.fnol_triage_severity_packet` - FNOL Triage Severity Packet
- `claims.healthcare_835_remittance_reconciliation_packet` - Healthcare 835 Remittance Reconciliation Packet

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
