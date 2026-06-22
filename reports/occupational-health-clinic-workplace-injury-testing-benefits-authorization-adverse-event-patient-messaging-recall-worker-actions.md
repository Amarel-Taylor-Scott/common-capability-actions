# Occupational Health Clinic, Workplace Injury, Testing, Benefits, Authorization, Adverse-Event, Patient Messaging, And Recall Worker Actions

Batch 153 completed: `2026-06-10T15:49:47Z`

This slice adds occupational-health clinic injury intake, first-aid versus
medical-treatment boundary review, return-to-work restrictions, hazard
communication/SDS exposure packets, respirator clearance, hearing conservation,
heat-stress medication-risk review, bloodborne exposure follow-up, needlestick
and body-fluid exposure packets, chemical exposure medication review,
musculoskeletal injury medication packets, eye/skin exposure first-aid
packets, DOT drug/alcohol chain-of-custody packets, drug-free workplace result
review, fitness-for-duty exams, employee immunization clearance, respiratory
virus work restrictions, workers' compensation medical evidence, OWCP federal
injury benefits, work-injury treatment authorization, physical therapy referral
authorization, workplace medication adverse events, return-to-work instruction
messages, exposure follow-up messages, and workplace medication/device recall
notices.

## Sources

- OSHA Recordkeeping: https://www.osha.gov/recordkeeping
- OSHA Bloodborne Pathogens: https://www.osha.gov/bloodborne-pathogens
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Respiratory Protection: https://www.osha.gov/respiratory-protection
- OSHA Occupational Noise Exposure: https://www.osha.gov/noise
- OSHA Occupational Heat Exposure: https://www.osha.gov/heat-exposure
- CDC NIOSH: https://www.cdc.gov/niosh/
- CDC NIOSH Hierarchy Of Controls: https://www.cdc.gov/niosh/topics/hierarchy/default.html
- DOT Office Of Drug And Alcohol Policy And Compliance: https://www.transportation.gov/odapc
- SAMHSA Drug-Free Workplace Programs: https://www.samhsa.gov/substance-use/drug-free-workplace
- EEOC Disability-Related Inquiries And Medical Examinations Of Employees: https://www.eeoc.gov/laws/guidance/enforcement-guidance-disability-related-inquiries-and-medical-examinations-employees
- DOL Office Of Workers' Compensation Programs: https://www.dol.gov/agencies/owcp
- CDC Respiratory Viruses: https://www.cdc.gov/respiratory-viruses/
- CDC Current Vaccine Information Statements: https://www.cdc.gov/vaccines/hcp/current-vis/index.html
- VAERS: https://vaers.hhs.gov/
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## New Actions

- `occupationalhealth.clinic_injury_intake_recordability_packet` (50/50): Prepare occupational injury intake packets with employee/patient identity, incident source, recordability caveat, privacy boundary, and receipt.
- `occupationalhealth.first_aid_medical_treatment_boundary_packet` (50/50): Classify first-aid versus medical-treatment boundaries with incident/source scope, treatment detail, recordkeeping caveat, and receipt.
- `occupationalhealth.return_to_work_restriction_packet` (49/50): Prepare return-to-work restriction packets with functional limits, job demands, privacy boundary, accommodation caveat, and receipt.
- `occupationalhealth.hazard_communication_sds_exposure_packet` (50/50): Prepare hazardous-chemical exposure packets with SDS/source scope, route, PPE/control context, medication caveat, and receipt.
- `occupationalhealth.respirator_medical_clearance_packet` (50/50): Route respirator medical-clearance packets with job exposure, respirator type, medical-exam boundary, privacy scope, and reviewer receipt.
- `occupationalhealth.hearing_conservation_audiogram_packet` (49/50): Validate hearing-conservation packets with noise exposure, audiogram source, standard-threshold-shift caveat, privacy boundary, and receipt.
- `occupationalhealth.heat_stress_medication_risk_packet` (50/50): Route heat-stress medication-risk packets with heat exposure, workload, medication context, personal-risk caveat, and reviewer receipt.
- `workplaceinjury.bloodborne_exposure_followup_packet` (50/50): Route bloodborne exposure follow-up with exposure source, route, consent/privacy boundaries, follow-up timeline, and reviewer receipt.
- `workplaceinjury.needlestick_body_fluid_exposure_packet` (50/50): Route needlestick/body-fluid exposure packets with device/source, exposure route, severity, reporting context, and clinician receipt.
- `workplaceinjury.chemical_exposure_sds_medication_packet` (50/50): Route chemical exposure and medication packets with SDS, exposure route, medication interaction caveat, symptom severity, and receipt.
- `workplaceinjury.musculoskeletal_injury_medication_packet` (49/50): Prepare musculoskeletal injury medication packets with injury scope, OTC/Rx context, work restriction, recordability caveat, and receipt.
- `workplaceinjury.eye_skin_exposure_first_aid_packet` (49/50): Prepare eye/skin exposure first-aid packets with chemical/source scope, first-aid action, escalation caveat, and recordkeeping receipt.
- `occupationaltesting.dot_drug_alcohol_chain_of_custody_packet` (50/50): Prepare DOT drug/alcohol testing chain-of-custody packets with test reason, collector, specimen, MRO boundary, privacy, and receipt.
- `occupationaltesting.drug_free_workplace_result_review_packet` (49/50): Route drug-free workplace result reviews with policy, test result, medical-review boundary, accommodation caveat, and receipt.
- `occupationaltesting.fitness_for_duty_medical_exam_packet` (50/50): Prepare fitness-for-duty medical exam packets with job-related scope, exam boundary, restriction output, privacy, and review receipt.
- `employeehealth.immunization_clearance_packet` (49/50): Prepare employee immunization clearance packets with vaccine record, VIS context, adverse-event caveat, privacy boundary, and receipt.
- `employeehealth.respiratory_virus_work_restriction_packet` (49/50): Prepare respiratory-virus work restriction packets with symptom/test source, restriction, return criteria, message boundary, and receipt.
- `workcomp.claim_medical_evidence_packet` (50/50): Prepare workers' compensation medical-evidence packets with injury source, treatment, work status, privacy boundary, and receipt.
- `workcomp.owcp_federal_injury_benefit_packet` (49/50): Prepare OWCP federal injury benefit packets with employee, incident, medical evidence, work capacity, benefit caveat, and receipt.
- `occupationalauth.work_injury_treatment_authorization_packet` (49/50): Prepare work-injury treatment authorization packets with injury, requested treatment, medication context, medical necessity, and payer receipt.
- `occupationalauth.physical_therapy_referral_authorization_packet` (48/50): Prepare physical-therapy referral authorization packets with injury source, functional limitation, requested visits, payer status, and receipt.
- `occupationaladverseevent.workplace_medication_adverse_event_packet` (50/50): Route workplace medication adverse-event packets with exposure, drug, symptom severity, work activity context, FDA reporting caveat, and receipt.
- `occupationalmessaging.return_to_work_instruction_message_packet` (48/50): Prepare return-to-work instruction messages with authorized recipient, functional-limit-only content, opt-out, privacy boundary, and receipt.
- `occupationalmessaging.exposure_followup_message_packet` (48/50): Prepare occupational exposure follow-up messages with exposure source, authorized recipient, no-sensitive-content boundary, opt-out, and receipt.
- `occupationalrecall.workplace_medication_device_recall_notice_packet` (50/50): Prepare workplace medication/device recall notices with FDA source, product match, exposed employee match, authorized recipient, and reviewer receipt.

## Highest-Fit Candidates

- `occupationaladverseevent.workplace_medication_adverse_event_packet` - Workplace Medication Adverse Event Packet
- `occupationalhealth.clinic_injury_intake_recordability_packet` - Occupational Health Clinic Injury Intake Recordability Packet
- `occupationalhealth.first_aid_medical_treatment_boundary_packet` - First Aid Medical Treatment Boundary Packet
- `occupationalhealth.hazard_communication_sds_exposure_packet` - Hazard Communication SDS Exposure Packet
- `occupationalhealth.heat_stress_medication_risk_packet` - Heat Stress Medication Risk Packet
- `occupationalhealth.respirator_medical_clearance_packet` - Respirator Medical Clearance Packet
- `occupationalrecall.workplace_medication_device_recall_notice_packet` - Workplace Medication Device Recall Notice Packet
- `occupationaltesting.dot_drug_alcohol_chain_of_custody_packet` - DOT Drug Alcohol Chain Of Custody Packet
- `occupationaltesting.fitness_for_duty_medical_exam_packet` - Fitness For Duty Medical Exam Packet
- `workcomp.claim_medical_evidence_packet` - Workers Compensation Claim Medical Evidence Packet
- `workplaceinjury.bloodborne_exposure_followup_packet` - Bloodborne Exposure Follow-Up Packet
- `workplaceinjury.chemical_exposure_sds_medication_packet` - Chemical Exposure SDS Medication Packet

## Teleon Takeaways

- Occupational clinic workflows need employee/patient, incident, injury,
  treatment, recordability, hazard, respirator, noise, heat, privacy, and
  reviewer receipts.
- Workplace exposure workflows need source, route, SDS, body-fluid, device,
  medication, symptom, severity, escalation, and reporting receipts.
- Occupational testing workflows need authority, chain-of-custody, specimen,
  MRO, policy, exam-boundary, job-relatedness, accommodation, and privacy
  receipts.
- Benefits, authorization, adverse-event, messaging, and recall workflows need
  injury evidence, treatment, work capacity, payer, FDA source, authorized
  recipient, opt-out, product match, and reviewer receipts.

## Honest Gaps

- No package was installed and no OSHA, CDC/NIOSH, DOT, SAMHSA, EEOC, DOL,
  VAERS, FDA, DailyMed, RxNorm, MedlinePlus, HHS, Twilio, cloud resource, paid
  API, secret, browser, container, occupational health clinic, employer system,
  workers' compensation system, testing vendor, EHR, pharmacy, payer portal,
  authorization platform, messaging platform, or production care system was
  executed or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any occupational health, workplace
  injury, testing, benefit, authorization, adverse-event, messaging, recall, or
  production care integration is configured or healthy.
