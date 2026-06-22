# Community Social Services, Shelters, Benefits Navigation, Case Management, And Resource Referral Worker Actions

Batch 100 completed: `2026-06-10T08:41:37Z`

This slice adds community-service intake, release-of-information, multi-agency
case planning, benefits screening, transportation voucher referral, emergency
shelter bed intake, coordinated entry and HMIS, shelter diversion, domestic
violence safe referral, veteran homelessness referral, SNAP, WIC, TANF,
Medicaid, SSI/disability, LIHEAP/utility assistance, FEMA disaster assistance,
TEFAP/food pantry referral, case-management service planning, appointment
follow-up, client document vaults, referral warm handoffs, 211 service matching,
closed-loop referrals, and VITA/TCE tax-prep referrals.

## Sources

- USA.gov Benefits: https://www.usa.gov/benefits
- Benefits.gov Benefit Finder: https://www.benefits.gov/benefit-finder
- USA.gov Food Assistance: https://www.usa.gov/food-help
- USA.gov Housing Help: https://www.usa.gov/housing-help
- USA.gov Help With Utility Bills: https://www.usa.gov/help-with-utility-bills
- HUD Continuum of Care Program: https://www.hud.gov/program_offices/comm_planning/coc
- HUD Homeless Management Information Systems: https://www.hud.gov/program_offices/comm_planning/hmis
- HUD Emergency Solutions Grants Program: https://www.hud.gov/program_offices/comm_planning/esg
- USDA Supplemental Nutrition Assistance Program: https://www.fns.usda.gov/snap/supplemental-nutrition-assistance-program
- USDA WIC: https://www.fns.usda.gov/wic
- USDA Emergency Food Assistance Program: https://www.fns.usda.gov/tefap/emergency-food-assistance-program
- Medicaid.gov Medicaid: https://www.medicaid.gov/medicaid/index.html
- SSA Supplemental Security Income: https://www.ssa.gov/ssi/
- SSA Disability Benefits: https://www.ssa.gov/disability/
- VA Homeless Veterans: https://www.va.gov/homeless/
- FEMA Individual Assistance: https://www.fema.gov/assistance/individual
- IRS Free Tax Return Preparation: https://www.irs.gov/individuals/free-tax-return-preparation-for-qualifying-taxpayers
- ACF Temporary Assistance for Needy Families: https://www.acf.hhs.gov/ofa/programs/temporary-assistance-needy-families-tanf
- ACF Family Violence Prevention and Services Act: https://www.acf.hhs.gov/ofvps/programs/fvpsa
- SAMHSA 988 Suicide & Crisis Lifeline: https://www.samhsa.gov/find-help/988
- 211: https://www.211.org/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `socialservices.community_needs_intake_packet` (49/50): Collect community-service intake with household needs, consent, referral scope, privacy boundary, and source receipt.
- `socialservices.release_information_consent_packet` (50/50): Prepare release-of-information packets with recipient, purpose, data scope, expiration, revocation path, and receipt.
- `socialservices.multi_agency_case_plan_packet` (50/50): Coordinate multi-agency case plans with goals, responsible parties, consent boundaries, follow-up cadence, and receipt.
- `socialservices.benefits_screening_prioritization_packet` (49/50): Prioritize benefits screening with household facts, official program source, uncertainty caveat, privacy scope, and receipt.
- `socialservices.transportation_voucher_referral_packet` (48/50): Route transportation-voucher referrals with appointment purpose, eligibility caveat, pickup/contact scope, and message receipt.
- `shelter.emergency_bed_intake_packet` (50/50): Prepare emergency shelter bed intake with household composition, safety flags, eligibility caveat, privacy scope, and receipt.
- `shelter.coordinated_entry_hmis_packet` (50/50): Prepare coordinated-entry and HMIS records with consent, assessment scope, prioritization caveat, data-sharing boundary, and receipt.
- `shelter.diversion_safety_plan_packet` (49/50): Review shelter diversion options with safe-contact plan, alternative housing resource, crisis caveat, and reviewer receipt.
- `shelter.domestic_violence_safe_referral_packet` (50/50): Route domestic-violence shelter referrals with safe-contact boundary, confidential location handling, crisis caveat, and receipt.
- `shelter.veteran_homelessness_referral_packet` (49/50): Route veteran homelessness referrals with veteran status source, housing need, program fit, consent, and receipt.
- `benefitsnav.snap_document_packet` (49/50): Prepare SNAP document checklists with household, income, identity, state-application caveat, and receipt.
- `benefitsnav.wic_referral_packet` (48/50): Route WIC referrals with participant category, clinic/contact source, eligibility caveat, message consent, and receipt.
- `benefitsnav.tanf_cash_assistance_packet` (49/50): Prepare TANF cash-assistance navigation with household facts, state-program caveat, document checklist, and receipt.
- `benefitsnav.medicaid_application_packet` (49/50): Prepare Medicaid application support with household facts, eligibility caveat, health-data privacy scope, and receipt.
- `benefitsnav.ssi_disability_packet` (49/50): Prepare SSI/disability benefit packets with identity, disability/work caveat, document checklist, and receipt.
- `benefitsnav.liheap_utility_assistance_packet` (48/50): Route utility-assistance requests with bill type, shutoff risk, household caveat, local provider source, and receipt.
- `benefitsnav.fema_disaster_assistance_packet` (49/50): Prepare disaster-assistance packets with incident, household impact, FEMA source, privacy boundary, and receipt.
- `foodassistance.food_pantry_tefap_packet` (48/50): Route food-pantry or TEFAP referrals with household size, dietary/access needs, pantry source, and receipt.
- `casemanagement.goal_service_plan_packet` (49/50): Create case-management service plans with goals, tasks, responsible parties, consent boundaries, review date, and receipt.
- `casemanagement.appointment_reminder_followup_packet` (48/50): Send case-management reminders with client consent, appointment scope, no-sensitive-content boundary, and receipt.
- `casemanagement.client_document_vault_packet` (50/50): Manage client document vaults with document class, benefit purpose, access scope, retention caveat, and receipt.
- `casemanagement.referral_warm_handoff_packet` (50/50): Create referral warm handoffs with client consent, receiving provider, handoff summary, contact method, and receipt.
- `resourcereferral.211_service_match_packet` (49/50): Match 211-style service needs to resource categories with location, eligibility caveat, source timestamp, and receipt.
- `resourcereferral.closed_loop_referral_packet` (50/50): Track closed-loop referrals with consent, receiving provider, status updates, follow-up cadence, and receipt.
- `community.vita_tax_prep_referral_packet` (48/50): Route VITA/TCE tax-prep referrals with income caveat, document checklist, privacy boundary, appointment source, and receipt.

## Highest-Fit Candidates

- `casemanagement.client_document_vault_packet` - Case Management Client Document Vault Packet
- `casemanagement.referral_warm_handoff_packet` - Case Management Referral Warm Handoff Packet
- `resourcereferral.closed_loop_referral_packet` - Closed Loop Resource Referral Packet
- `shelter.coordinated_entry_hmis_packet` - Shelter Coordinated Entry HMIS Packet
- `shelter.domestic_violence_safe_referral_packet` - Shelter Domestic Violence Safe Referral Packet
- `shelter.emergency_bed_intake_packet` - Shelter Emergency Bed Intake Packet
- `socialservices.multi_agency_case_plan_packet` - Multi-Agency Social Services Case Plan Packet
- `socialservices.release_information_consent_packet` - Social Services Release Information Consent Packet
- `benefitsnav.fema_disaster_assistance_packet` - FEMA Disaster Assistance Packet
- `benefitsnav.medicaid_application_packet` - Medicaid Application Packet
- `benefitsnav.snap_document_packet` - SNAP Benefits Document Packet
- `benefitsnav.ssi_disability_packet` - SSI Disability Benefits Packet

## Teleon Takeaways

- Community-service workflows need consent, data-scope, household, income,
  housing, health, location, referral, and privacy receipts.
- Shelter and homelessness workflows need coordinated-entry, HMIS, safety,
  safe-contact, confidential-location, household, eligibility, and human-review
  receipts.
- Benefits navigation workflows need official program source, state/local
  caveats, document checklists, household facts, privacy boundaries, and review
  receipts.
- Case-management and resource-referral workflows need warm-handoff,
  closed-loop status, source timestamp, provider, follow-up, and client consent
  receipts.

## Honest Gaps

- No package was installed and no USA.gov, Benefits.gov, HUD, USDA, Medicaid,
  SSA, VA, FEMA, IRS, ACF, SAMHSA, 211, HHS, NIST, Twilio, cloud resource, paid
  API, secret, browser, container, HMIS, shelter management system, benefits
  eligibility system, case-management system, resource directory, payment
  system, messaging system, or production social-services system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any community social services, shelter,
  benefits, case-management, referral, HMIS, tax, utility, food, housing, crisis,
  messaging, or production resource-navigation integration is configured or
  healthy.
