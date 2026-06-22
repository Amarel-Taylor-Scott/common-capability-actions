# Education, Workforce, Credentialing, Admissions, Student Services, And Learning Ops Worker Actions

Batch completed: `2026-06-09T23:55:40Z`

This slice adds Ed-Fi roster gates, OneRoster reconciliation, LTI launch gates,
Classroom coursework publishing gates, Microsoft Graph education assignment
receipts, Canvas gradebook sync packets, Moodle external service gates, FERPA
review gates, student-data security packets, CEDS mapping packets, Caliper and
xAPI learning analytics packets, CASE competency alignment, Open Badge
issuance gates, CLR transcript packets, CTDL registry publication gates, O*NET
and CareerOneStop workforce match packets, College Scorecard and IPEDS
admissions packets, application material completeness gates, accommodations,
advising, financial-aid, and curriculum accessibility packets.

## Sources

- Ed-Fi Data Standard: https://docs.ed-fi.org/reference/data-exchange/data-standard/
- CEDS Data Model: https://ceds.ed.gov/dataModel.aspx
- CEDS Connect: https://ceds.ed.gov/connect.aspx
- 1EdTech OneRoster: https://www.1edtech.org/standards/oneroster
- 1EdTech Learning Tools Interoperability: https://www.1edtech.org/standards/lti
- 1EdTech Open Badges: https://www.1edtech.org/standards/open-badges
- 1EdTech Comprehensive Learner Record: https://www.1edtech.org/standards/clr
- 1EdTech Caliper Analytics: https://www.1edtech.org/standards/caliper
- 1EdTech CASE: https://www.1edtech.org/standards/case
- Google Classroom API: https://developers.google.com/workspace/classroom
- Microsoft Graph Education APIs: https://learn.microsoft.com/en-us/graph/api/resources/education-overview
- Canvas LMS REST API: https://canvas.instructure.com/doc/api/
- Moodle External Services: https://moodledev.io/docs/5.0/apis/subsystems/external
- IPEDS Use The Data: https://nces.ed.gov/ipeds/use-the-data
- College Scorecard Data: https://collegescorecard.ed.gov/data/
- Student Privacy FERPA Guidance: https://studentprivacy.ed.gov/resources/eligible-student-guide-family-educational-rights-and-privacy-act-ferpa
- Student Privacy Data Security Checklist: https://studentprivacy.ed.gov/resources/data-security-checklist
- Credential Engine CTDL Handbook: https://credreg.net/ctdl/handbook
- O*NET Web Services: https://services.onetcenter.org/
- CareerOneStop Web API: https://www.careeronestop.org/Developers/WebAPI/web-api.aspx
- ADL Experience API Standard: https://www.adlnet.gov/projects/xapi/
- Federal Student Aid FAFSA School-State Data: https://studentaid.gov/data-center/student/application-volume/fafsa-school-state

## New Actions

- `education.edfi_student_roster_sync_gate` (50/50): Gate Ed-Fi student roster synchronization by school year, student, section, enrollment, descriptors, API binding version, CEDS alignment, and FERPA review.
- `education.oneroster_roster_gradebook_reconcile` (50/50): Reconcile OneRoster users, orgs, courses, classes, enrollments, resources, line items, results, and score scales across SIS/LMS/tool boundaries.
- `education.lti_tool_launch_registration_gate` (50/50): Gate LTI tool registration and launch by issuer, client ID, deployment, JWKS, redirect URIs, scopes, roles, context claims, privacy, and admin approval.
- `education.classroom_coursework_publish_gate` (49/50): Gate Google Classroom coursework publication by course, teachers, students, guardians, assignment materials, grade category, due date, turn-in state, and Pub/Sub freshness.
- `education.microsoft_teams_assignment_lifecycle_receipt` (49/50): Track Microsoft Graph education assignments, submissions, resources, grades, feedback, school roster, teacher/student roles, permissions, and admin consent.
- `education.canvas_assignment_gradebook_sync_packet` (49/50): Prepare Canvas assignment and gradebook sync packets with course, section, assignment, submissions, SIS IDs, pagination, throttling, OAuth, permissions, and grade-posting state.
- `education.moodle_external_service_function_gate` (48/50): Gate Moodle external service functions by function declaration, web-service token, protocol, file handling, plugin scope, permissions, mobile-app exposure, and security review.
- `education.ferpa_directory_information_review_gate` (50/50): Gate directory-information disclosure by eligible student/parent rights, education-record status, notice, opt-out, purpose, requester, redaction, and retention evidence.
- `education.student_data_security_checklist_packet` (49/50): Prepare student data security packets with system inventory, access controls, data minimization, vendor boundaries, incident handling, encryption, audit logging, and education agency procedures.
- `education.ceds_mapping_connection_packet` (49/50): Prepare CEDS mapping packets for P-20W data elements, ontology classes, IDS/warehouse structures, Connect metrics, reporting definitions, and source-system fields.
- `education.learning_analytics_caliper_event_packet` (48/50): Normalize Caliper learning analytics events by profile, actor, action, object, event time, session, generated data, tool, course, consent, and privacy scope.
- `education.xapi_statement_lrs_conformance_packet` (49/50): Validate xAPI statements and LRS behavior by actor, verb, object, context, result, timestamp, profile, endpoint, conformance, authorization, and privacy controls.
- `education.case_competency_alignment_packet` (48/50): Align content, assessments, courses, and credentials to academic standards or competencies with framework IDs, competency text, hierarchy, alignment type, evidence, and review status.
- `credentialing.open_badge_issuance_verification_gate` (50/50): Gate Open Badge issuance by issuer, earner, achievement, criteria, evidence, alignment, endorsement, expiration, signature, wallet/API transfer, and verification status.
- `credentialing.clr_transcript_packet` (49/50): Prepare CLR transcript packets with learner identity, achievements, assertions, credentials, evidence, issuer metadata, signatures, endorsements, privacy basis, and release approval.
- `credentialing.ctdl_credential_registry_publish_gate` (49/50): Gate credential registry publication by CTID, credential type, organization, learning opportunity, assessment, competency, quality assurance, JSON-LD graph, language map, and profile constraints.
- `workforce.onet_occupation_skill_match_packet` (49/50): Match occupations, tasks, skills, tools, technologies, work activities, job zones, and related occupations to learner credentials, courses, or experience evidence.
- `workforce.careeronestop_program_job_match_packet` (48/50): Prepare workforce match packets with training programs, occupations, jobs, salaries, certifications, locations, demand signals, and program outcome context.
- `admissions.college_scorecard_program_fit_packet` (49/50): Summarize college or field-of-study fit by institution, program, costs, aid, completion, debt, repayment, earnings, OPEID/IPEDS crosswalk, and data update status.
- `admissions.ipeds_institution_profile_packet` (48/50): Prepare institution profile packets with UNITID, admissions, enrollment, tuition, financial aid, completions, graduation rates, peer comparisons, and survey-year context.
- `admissions.application_material_completeness_gate` (48/50): Gate admissions application material checks by applicant, program, transcript, test or waiver status, recommendations, essays, deadlines, residency, privacy basis, and reviewer decision.
- `studentservices.accommodation_request_review_packet` (50/50): Prepare accommodation request review packets with learner request, course/tool context, disability-service review, accessibility needs, affected assignments, privacy basis, and implementation status.
- `studentservices.advising_degree_progress_packet` (49/50): Prepare advising packets with program requirements, completed credentials, course history, transfer credit, competencies, degree progress, risk flags, and student consent context.
- `studentservices.financial_aid_fafsa_status_packet` (48/50): Prepare financial-aid status packets with FAFSA application-volume context, student aid deadlines, school/state trends, cost/aid outcome context, privacy basis, and counselor review.
- `learningops.curriculum_resource_accessibility_packet` (49/50): Validate curriculum resources by course, standard/competency alignment, platform link, file/resource metadata, accessibility checks, permissions, student-data boundary, and publication state.

## Highest-Fit Candidates

- `credentialing.open_badge_issuance_verification_gate` - Open Badge Issuance Verification Gate
- `education.edfi_student_roster_sync_gate` - Ed-Fi Student Roster Sync Gate
- `education.ferpa_directory_information_review_gate` - FERPA Directory Information Review Gate
- `education.lti_tool_launch_registration_gate` - LTI Tool Launch Registration Gate
- `education.oneroster_roster_gradebook_reconcile` - OneRoster Roster Gradebook Reconcile
- `studentservices.accommodation_request_review_packet` - Student Accommodation Request Review Packet
- `admissions.college_scorecard_program_fit_packet` - College Scorecard Program Fit Packet
- `credentialing.clr_transcript_packet` - Comprehensive Learner Record Transcript Packet
- `credentialing.ctdl_credential_registry_publish_gate` - CTDL Credential Registry Publish Gate
- `education.canvas_assignment_gradebook_sync_packet` - Canvas Assignment Gradebook Sync Packet
- `education.ceds_mapping_connection_packet` - CEDS Mapping Connection Packet
- `education.classroom_coursework_publish_gate` - Google Classroom Coursework Publish Gate

## Teleon Takeaways

- Education workflows are student-record workflows first: roster, assignment,
  gradebook, advising, accommodations, and financial aid need FERPA/privacy,
  role, consent, source-system, and audit receipts.
- Edtech integrations should be modeled as governed capability adapters with
  launch scopes, admin consent, tenant context, permissions, pagination,
  throttling, token boundaries, and rollback paths.
- Digital credentials and learner records need issuer authority, evidence,
  criteria, verifiable proofs, framework alignment, release basis, and graph
  validation before publication or sharing.
- Workforce and admissions recommendations must preserve metric provenance,
  update dates, aggregate-data limits, program/occupation context, and human
  review before learner-facing advice.

## Honest Gaps

- No package was installed and no Ed-Fi, CEDS, 1EdTech, Google Classroom,
  Microsoft Graph, Canvas, Moodle, NCES, College Scorecard, Student Privacy,
  Credential Engine, O*NET, CareerOneStop, ADL, Federal Student Aid, LMS,
  SIS, LRS, credential registry, admissions system, financial-aid system,
  cloud resource, paid API, secret, browser, container, or production
  education/workforce system was executed or called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local education or workforce integration is
  configured or healthy.
