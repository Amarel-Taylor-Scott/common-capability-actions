# Wound Care, Ostomy, Incontinence, Skin Integrity, Supplies, Benefits, And Recall Worker Actions

Batch 109 completed: `2026-06-10T09:50:47Z`

This slice adds wound intake, pressure injury risk, dressing orders,
negative-pressure wound therapy, wound infection escalation, debridement
referrals, diabetic foot ulcer packets, wound home-health visits, wound photo
measurement boundaries, wound supply reorders, ostomy preoperative education,
pouching system fit, peristomal skin issues, ostomy supply reorders, leakage
escalation, incontinence intake, absorbent supplies, catheter supplies,
skin-breakdown prevention, moisture-associated skin damage, turning and
repositioning schedules, barrier-cream protocols, Medicare dressing coverage,
Medicaid wound/ostomy/incontinence supply packets, and supply recall notices.

## Sources

- Medicare Surgical Dressing Services: https://www.medicare.gov/coverage/surgical-dressing-services
- Medicare Ostomy Supplies: https://www.medicare.gov/coverage/ostomy-supplies
- Medicare Home Health Services: https://www.medicare.gov/coverage/home-health-services
- Medicare Commode Chairs: https://www.medicare.gov/coverage/commode-chairs
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- FDA Medical Devices: https://www.fda.gov/medical-devices
- MedlinePlus Pressure Sores: https://medlineplus.gov/pressuresores.html
- MedlinePlus Wounds And Injuries: https://medlineplus.gov/woundsandinjuries.html
- MedlinePlus Diabetic Foot: https://medlineplus.gov/diabeticfoot.html
- MedlinePlus Ostomy: https://medlineplus.gov/ostomy.html
- MedlinePlus Urinary Incontinence: https://medlineplus.gov/urinaryincontinence.html
- MedlinePlus Skin Conditions: https://medlineplus.gov/skinconditions.html
- CDC Diabetes: https://www.cdc.gov/diabetes/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `woundcare.intake_assessment_packet` (50/50): Prepare wound-care intake with wound location/type, measurement scope, order source, privacy boundary, and receipt.
- `woundcare.pressure_injury_risk_packet` (50/50): Track pressure-injury risk with mobility/skin context, prevention plan, review status, and receipt.
- `woundcare.dressing_order_packet` (49/50): Prepare dressing orders with wound type, dressing/supply scope, frequency, coverage caveat, and receipt.
- `woundcare.negative_pressure_wound_therapy_packet` (50/50): Route negative-pressure wound therapy with device/order scope, safety caveat, recall check, and clinician receipt.
- `woundcare.infection_escalation_packet` (50/50): Escalate wound infection concerns with symptom scope, urgency caveat, clinician contact, message boundary, and receipt.
- `woundcare.debridement_referral_packet` (49/50): Prepare debridement or specialty-wound referrals with wound records, consent, recipient scope, and receipt.
- `woundcare.diabetic_foot_ulcer_packet` (50/50): Route diabetic foot ulcer packets with diabetes/foot source, wound scope, urgent-risk caveat, and clinician receipt.
- `woundcare.home_health_visit_packet` (49/50): Coordinate wound home-health visits with care-plan scope, visit schedule, authorized recipient, and message receipt.
- `woundcare.photo_measurement_boundary_packet` (50/50): Review wound-photo and measurement capture with consent, image/storage scope, authorized recipient, and receipt.
- `woundcare.supplies_reorder_packet` (48/50): Send wound-supply reorder reminders with supply schedule, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.
- `ostomy.preop_education_packet` (48/50): Prepare ostomy education packets with procedure context, supply source, patient/caregiver education scope, and receipt.
- `ostomy.pouching_system_fit_packet` (49/50): Track pouching-system fit with stoma/peristomal context, supply scope, leakage caveat, and receipt.
- `ostomy.peristomal_skin_issue_packet` (49/50): Route peristomal skin issues with symptom/photo boundary, clinician review, message scope, and receipt.
- `ostomy.supplies_reorder_packet` (49/50): Send ostomy supply reorder reminders with supply schedule, authorized recipient, opt-out, no-sensitive-content boundary, and receipt.
- `ostomy.leakage_escalation_packet` (49/50): Escalate ostomy leakage issues with appliance/supply scope, urgency caveat, nurse contact, and receipt.
- `incontinence.intake_assessment_packet` (48/50): Prepare incontinence intake with symptoms, mobility/toileting context, privacy boundary, and care-plan receipt.
- `incontinence.absorbent_supplies_packet` (48/50): Coordinate absorbent incontinence supplies with use schedule, payer/source caveat, privacy scope, and receipt.
- `incontinence.catheter_supply_packet` (49/50): Prepare catheter supply packets with order/source scope, device safety caveat, supply schedule, and receipt.
- `incontinence.skin_breakdown_prevention_packet` (49/50): Prepare incontinence skin-breakdown prevention with moisture/skin risk scope, care instructions, and receipt.
- `skinintegrity.moisture_associated_skin_damage_packet` (48/50): Track moisture-associated skin damage with cause/context, skin assessment scope, privacy boundary, and receipt.
- `skinintegrity.turning_repositioning_schedule_packet` (48/50): Coordinate turning/repositioning schedules with pressure-injury risk, caregiver task scope, reminder boundary, and receipt.
- `skinintegrity.barrier_cream_protocol_packet` (48/50): Prepare barrier-cream or skin-protection protocols with skin-risk scope, product caveat, and clinician receipt.
- `woundbenefits.medicare_dressing_coverage_packet` (49/50): Summarize Medicare wound dressing coverage with wound/order scope, supply frequency, supplier caveat, and receipt.
- `woundbenefits.medicaid_supplies_packet` (48/50): Summarize Medicaid supply context with EPSDT/source caveat, wound/ostomy/incontinence scope, eligibility, and receipt.
- `woundrecall.device_supply_recall_notice_packet` (50/50): Send wound/ostomy supply recall notices with device/supply match, FDA source, authorized recipient, opt-out, and receipt.

## Highest-Fit Candidates

- `woundcare.diabetic_foot_ulcer_packet` - Diabetic Foot Ulcer Packet
- `woundcare.infection_escalation_packet` - Wound Infection Escalation Packet
- `woundcare.intake_assessment_packet` - Wound Care Intake Assessment Packet
- `woundcare.negative_pressure_wound_therapy_packet` - Negative Pressure Wound Therapy Packet
- `woundcare.photo_measurement_boundary_packet` - Wound Photo Measurement Boundary Packet
- `woundcare.pressure_injury_risk_packet` - Pressure Injury Risk Packet
- `woundrecall.device_supply_recall_notice_packet` - Wound Ostomy Supply Recall Notice Packet
- `incontinence.catheter_supply_packet` - Catheter Supply Packet
- `incontinence.skin_breakdown_prevention_packet` - Incontinence Skin Breakdown Prevention Packet
- `ostomy.leakage_escalation_packet` - Ostomy Leakage Escalation Packet
- `ostomy.peristomal_skin_issue_packet` - Peristomal Skin Issue Packet
- `ostomy.pouching_system_fit_packet` - Ostomy Pouching System Fit Packet

## Teleon Takeaways

- Wound workflows need assessment, measurement, photo, dressing, device therapy,
  infection, referral, home-health, supply, and clinician review receipts.
- Ostomy workflows need education, pouching fit, peristomal skin, leakage,
  supply schedule, privacy, and escalation receipts.
- Incontinence and skin-integrity workflows need sensitive intake, device/supply,
  moisture, pressure-risk, repositioning, barrier-product, caregiver, and
  privacy receipts.
- Benefits and recall workflows need payer/source, wound/supply/device scope,
  supplier documentation, financial consent, authorized-recipient, opt-out,
  no-sensitive-copy, and message receipts.

## Honest Gaps

- No package was installed and no Medicare, Medicaid, HealthCare.gov, FDA,
  MedlinePlus, CDC, HHS, NIST, Twilio, cloud resource, paid API, secret,
  browser, container, wound-care system, ostomy supplier, catheter supplier,
  DME supplier, EHR, home-health agency system, payer portal, benefits platform,
  medical-device recall feed, messaging system, or production wound/ostomy/
  incontinence system was executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any wound, ostomy, incontinence,
  skin-integrity, benefits, recall, messaging, payer, supplier, or production
  care integration is configured or healthy.
