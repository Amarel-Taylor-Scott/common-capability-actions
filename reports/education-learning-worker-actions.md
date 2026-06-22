# Education, Learning Operations, Admissions, Student Support, Credentialing, And Academic Administration Worker Actions

Batch completed: `2026-06-10T03:28:22Z`

This slice adds course catalog/sections, roster sync, enrollment status, LMS
course shells, assignment publication, submissions/gradebook, grade passback,
learning outcomes, LTI launch, Caliper learning events, attendance and
participation, accommodations, academic integrity cases, student support,
advising alerts, degree audits, admissions intake/checklists/transcript
evaluation/decision release/offer acceptance, Open Badge issuance, verifiable
credentials, credential revocation, and FERPA privacy consent.

## Sources

- Canvas LMS Courses API: https://canvas.instructure.com/doc/api/courses.html
- Canvas LMS Assignments API: https://canvas.instructure.com/doc/api/assignments.html
- Canvas LMS Enrollments API: https://canvas.instructure.com/doc/api/enrollments.html
- Canvas LMS Submissions API: https://canvas.instructure.com/doc/api/submissions.html
- Canvas LMS Outcomes API: https://canvas.instructure.com/doc/api/outcomes.html
- Canvas LMS SIS Imports API: https://canvas.instructure.com/doc/api/sis_imports.html
- Moodle External API: https://moodledev.io/docs/apis/subsystems/external
- Moodle Enrolment API: https://moodledev.io/docs/apis/subsystems/enrol
- Moodle Gradebook API: https://moodledev.io/docs/apis/subsystems/grade
- Google Classroom Courses API: https://developers.google.com/classroom/reference/rest/v1/courses
- Google Classroom CourseWork API: https://developers.google.com/classroom/reference/rest/v1/courses.courseWork
- Google Classroom StudentSubmissions API: https://developers.google.com/classroom/reference/rest/v1/courses.courseWork.studentSubmissions
- Google Classroom Guardians API: https://developers.google.com/classroom/reference/rest/v1/userProfiles.guardians
- Microsoft Graph educationClass Resource: https://learn.microsoft.com/en-us/graph/api/resources/educationclass?view=graph-rest-1.0
- Microsoft Graph educationAssignment Resource: https://learn.microsoft.com/en-us/graph/api/resources/educationassignment?view=graph-rest-1.0
- Microsoft Graph educationSubmission Resource: https://learn.microsoft.com/en-us/graph/api/resources/educationsubmission?view=graph-rest-1.0
- Microsoft Graph educationUser Resource: https://learn.microsoft.com/en-us/graph/api/resources/educationuser?view=graph-rest-1.0
- 1EdTech OneRoster: https://www.imsglobal.org/activity/onerosterlis
- 1EdTech Learning Tools Interoperability: https://www.imsglobal.org/activity/learning-tools-interoperability
- 1EdTech Caliper Analytics: https://www.imsglobal.org/activity/caliper
- 1EdTech Open Badges 3.0: https://www.imsglobal.org/spec/ob/v3p0/
- W3C Verifiable Credentials Data Model 2.0: https://www.w3.org/TR/vc-data-model-2.0/
- Ed-Fi API Guidelines: https://docs.ed-fi.org/reference/data-exchange/api-guidelines/
- Clever API Reference: https://dev.clever.com/reference/
- FERPA Student Privacy: https://studentprivacy.ed.gov/ferpa
- ServiceNow Student Experience: https://www.servicenow.com/docs/bundle/yokohama-student-experience/page/product/student-experience/concept/student-experience.html

## New Actions

- `education.course_catalog_section_packet` (49/50): Normalize courses, sections, terms, instructors, meeting metadata, source IDs, capacity, publication state, and catalog owner review.
- `education.roster_sync_packet` (50/50): Sync rosters with SIS batch, users, courses, sections, enrollment roles/states, deletes, term scope, and reconciliation receipt.
- `education.enrollment_status_packet` (49/50): Verify enrollment state with student identity, role, course/section, start/end dates, status, holds, source authority, and audit receipt.
- `education.lms_course_shell_packet` (48/50): Prepare LMS course shells with term, template, instructors, content copy source, visibility, tool links, roster readiness, and launch checklist.
- `education.assignment_publication_packet` (49/50): Publish assignments with title, instructions, due dates, points, rubric/outcomes, submission type, accommodations, visibility, and instructor approval.
- `education.submission_gradebook_packet` (50/50): Validate submissions and gradebook updates with assignment, student, attempt, score, feedback, late/missing status, grader, timestamp, and audit.
- `education.grade_passback_packet` (49/50): Reconcile grade passback with LMS assignment, SIS grade item, score scale, student identity, course section, status, and error report.
- `education.learning_outcome_alignment_packet` (48/50): Map learning outcomes to courses, assignments, rubrics, assessment evidence, mastery thresholds, reporting groups, and review status.
- `education.lti_tool_launch_packet` (50/50): Gate LTI launches with platform/tool, deployment, claims, roles, course context, user privacy, scopes, deep links, and security review.
- `education.caliper_learning_event_packet` (48/50): Ingest learning analytics events with actor, action, object, event time, course context, sensor/source, privacy handling, and validation status.
- `education.attendance_participation_packet` (48/50): Summarize attendance/participation signals with submissions, activity events, check-ins, absence codes, course policy, and advisor visibility.
- `education.student_accommodation_packet` (50/50): Apply accommodations with student, course, assignment/exam scope, accommodation type, effective dates, privacy boundary, instructor notice, and approver.
- `education.academic_integrity_case_packet` (49/50): Assemble academic integrity cases with submission, evidence, policy, student/course context, privacy scope, faculty review, and outcome/appeal status.
- `education.student_support_case_packet` (48/50): Route student support cases with student identity, issue type, privacy category, service owner, SLA, supporting records, and resolution criteria.
- `education.advising_early_alert_packet` (49/50): Generate advising alerts with academic signals, participation, missing work, risk threshold, support context, outreach policy, and advisor owner.
- `education.degree_audit_progress_packet` (48/50): Review degree/program progress with requirements, completed courses, transfer credits, GPA/standing caveats, exceptions, advisor notes, and audit date.
- `admissions.application_intake_packet` (48/50): Intake admissions applications with applicant identity, program/term, checklist, residency/citizenship flags, fees, source documents, and privacy scope.
- `admissions.document_checklist_packet` (48/50): Track required documents with applicant, program, document type, receipt status, authenticity review, deadline, exception, and reviewer decision.
- `admissions.transcript_evaluation_packet` (49/50): Evaluate transcripts with institution, coursework, grades/credits, authenticity, equivalency rules, evaluator, exceptions, and transfer-credit decision.
- `admissions.decision_release_packet` (50/50): Gate admissions decisions with application state, reviewer approvals, checklist completeness, program capacity, conditions, communication copy, and release authorization.
- `admissions.offer_acceptance_enrollment_packet` (48/50): Process offer acceptance with applicant, program/term, deposit/intent status, conditions, identity match, enrollment handoff, and onboarding checklist.
- `credentialing.open_badge_issuance_packet` (49/50): Issue badges with achievement, issuer, recipient, evidence, criteria, expiration, verification method, revocation support, and approval.
- `credentialing.verifiable_credential_packet` (49/50): Prepare verifiable credentials with issuer, holder, claims, evidence, proof, status method, privacy disclosure, and verifier use case.
- `credentialing.credential_revocation_packet` (48/50): Manage credential revocation with credential ID, issuer, holder notice, reason, status-list update, evidence, appeal/exception path, and approver.
- `education.ferpa_privacy_consent_packet` (50/50): Gate education-record disclosure with student, record type, recipient, purpose, consent/legal basis, guardian boundary, retention, and audit decision.

## Highest-Fit Candidates

- `admissions.decision_release_packet` - Admissions Decision Release Packet
- `education.ferpa_privacy_consent_packet` - FERPA Privacy Consent Packet
- `education.lti_tool_launch_packet` - LTI Tool Launch Packet
- `education.roster_sync_packet` - Roster Sync Packet
- `education.student_accommodation_packet` - Student Accommodation Packet
- `education.submission_gradebook_packet` - Submission Gradebook Packet
- `admissions.transcript_evaluation_packet` - Transcript Evaluation Packet
- `credentialing.open_badge_issuance_packet` - Open Badge Issuance Packet
- `credentialing.verifiable_credential_packet` - Verifiable Credential Packet
- `education.academic_integrity_case_packet` - Academic Integrity Case Packet
- `education.advising_early_alert_packet` - Advising Early Alert Packet
- `education.assignment_publication_packet` - Assignment Publication Packet

## Teleon Takeaways

- Education automation needs authoritative SIS/LMS/course/section identity,
  enrollment state, role mapping, term scope, and reconciliation receipts.
- Gradebook, advising, support, accommodations, and integrity workflows are
  privacy-sensitive education-record workflows that need FERPA-aware gating.
- Admissions decisions and transcript evaluations need checklist,
  evaluator/reviewer, program/term, conditions, and release receipts.
- Credentials need issuer, holder, achievement criteria, evidence, proof,
  status, revocation, and privacy receipts.

## Honest Gaps

- No package was installed and no Canvas, Moodle, Google Classroom, Microsoft
  Graph Education, 1EdTech, W3C, Ed-Fi, Clever, FERPA service, ServiceNow,
  cloud resource, paid API, secret, browser, container, or production education
  system was executed or called by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local education integration is configured or
  healthy.
