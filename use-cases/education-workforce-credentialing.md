# Education / Workforce / Credentialing / Student Services Use Cases

## Batch 45 Expansion

High-fit CapabilityAction families:

- Student data and learning operations: Ed-Fi, CEDS, OneRoster, Classroom,
  Microsoft Graph Education, Canvas, Moodle, LTI, FERPA, and data-security
  packets.
- Learning analytics and standards: Caliper events, xAPI/LRS conformance,
  CASE competency alignment, curriculum resource accessibility, and CEDS
  metric mappings.
- Digital credentials: Open Badge issuance, CLR transcript packets, CTDL
  registry publication, credential graph validation, and issuer/learner release
  receipts.
- Admissions, advising, financial aid, and workforce: College Scorecard, IPEDS,
  O*NET, CareerOneStop, FAFSA aggregate trend context, application materials,
  advising, accommodations, and program/job fit packets.

Representative Batch 45 action IDs:

- `education.edfi_student_roster_sync_gate`
- `education.oneroster_roster_gradebook_reconcile`
- `education.lti_tool_launch_registration_gate`
- `education.classroom_coursework_publish_gate`
- `education.microsoft_teams_assignment_lifecycle_receipt`
- `education.canvas_assignment_gradebook_sync_packet`
- `education.moodle_external_service_function_gate`
- `education.ferpa_directory_information_review_gate`
- `education.student_data_security_checklist_packet`
- `education.ceds_mapping_connection_packet`
- `education.learning_analytics_caliper_event_packet`
- `education.xapi_statement_lrs_conformance_packet`
- `education.case_competency_alignment_packet`
- `credentialing.open_badge_issuance_verification_gate`
- `credentialing.clr_transcript_packet`
- `credentialing.ctdl_credential_registry_publish_gate`
- `workforce.onet_occupation_skill_match_packet`
- `workforce.careeronestop_program_job_match_packet`
- `admissions.college_scorecard_program_fit_packet`
- `admissions.ipeds_institution_profile_packet`
- `admissions.application_material_completeness_gate`
- `studentservices.accommodation_request_review_packet`
- `studentservices.advising_degree_progress_packet`
- `studentservices.financial_aid_fafsa_status_packet`
- `learningops.curriculum_resource_accessibility_packet`

Primary Batch 45 report:

```text
/home/username/code_projects/common-capability-actions/reports/education-workforce-credentialing-worker-actions.md
```
