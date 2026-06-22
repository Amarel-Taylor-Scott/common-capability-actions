# Education, Campus, Grants, And Research-Admin Worker Actions

Batch completed: `2026-06-10T06:52:00Z`

This slice adds roster, LTI, gradebook, assignment, submission, learning
analytics, student account, campus room/resource, accessibility, FERPA, public
institution outcome, grant application, award monitoring, ORCID, DOI, ROR, and
research metadata capability candidates.

## Sources

- 1EdTech OneRoster: https://www.1edtech.org/standards/oneroster
- 1EdTech Learning Tools Interoperability: https://www.1edtech.org/standards/lti
- 1EdTech Caliper Analytics: https://www.1edtech.org/standards/caliper
- Google Classroom API: https://developers.google.com/workspace/classroom/reference/rest
- Microsoft Graph Education APIs: https://learn.microsoft.com/en-us/graph/api/resources/education-overview?view=graph-rest-1.0
- Canvas LMS REST API: https://canvas.instructure.com/doc/api/
- Moodle Web Service API Functions: https://docs.moodle.org/dev/Web_service_API_functions
- Ed-Fi API Design Guidelines: https://docs.ed-fi.org/reference/data-exchange/api-guidelines/design-and-implementation-guidelines/api-design-guidelines/
- Google Workspace Admin SDK Directory API: https://developers.google.com/workspace/admin/directory/reference/rest
- Google Calendar Events API: https://developers.google.com/workspace/calendar/api/v3/reference/events
- Grants.gov Applicant System-to-System: https://www.grants.gov/system-to-system/applicant-system-to-system
- NIH RePORTER API: https://api.reporter.nih.gov/
- ORCID API Tutorial: Read Data on a Record: https://info.orcid.org/documentation/api-tutorials/api-tutorial-read-data-on-a-record/
- Crossref REST API: https://www.crossref.org/documentation/retrieve-metadata/rest-api/
- DataCite REST API: https://support.datacite.org/docs/api
- ROR REST API: https://ror.readme.io/docs/rest-api
- Family Educational Rights and Privacy Act Regulations: https://studentprivacy.ed.gov/ferpa
- Web Content Accessibility Guidelines 2.2: https://www.w3.org/TR/WCAG22/
- IPEDS Use The Data: https://nces.ed.gov/ipeds/use-the-data
- College Scorecard API Documentation: https://collegescorecard.ed.gov/data/api-documentation/
- OpenAlex API Overview: https://developers.openalex.org/

## New Actions

- `education.roster_sync_oneroster_packet` (50/50): Normalize class, course, user, enrollment, organization, teacher, student, and term roster records with OneRoster and platform source receipts.
- `education.course_section_membership_delta_receipt` (49/50): Detect course-section membership adds, drops, teacher changes, cross-listing, role changes, and stale enrollment deltas with policy receipts.
- `education.lti_tool_launch_security_packet` (50/50): Verify LTI launch claims, issuer, audience, deployment, context, roles, nonce, redirect, tool placement, accessibility, and user-scope boundaries.
- `education.lti_grade_passback_approval_gate` (50/50): Gate LTI grade passback by line item, learner, score, max score, activity progress, grading progress, due date, teacher policy, and audit receipt.
- `education.classroom_assignment_material_publish_gate` (49/50): Gate assignment or material publishing by course, assignees, due date, rubric, attachments, drive/resource scope, accessibility check, and publish timing.
- `education.student_submission_return_feedback_gate` (49/50): Gate submission return actions by student, attempt, attachments, grade, rubric, feedback, plagiarism/similarity marker, release timing, and reviewer decision.
- `education.gradebook_result_reconciliation_packet` (50/50): Reconcile gradebook line items, results, categories, score scales, missing submissions, late policies, and platform discrepancies across SIS/LMS/tool sources.
- `education.guardian_invitation_scope_gate` (48/50): Gate guardian invitation and guardian visibility changes by student, guardian contact, institution policy, consent, directory-information status, and audit trail.
- `education.learning_analytics_caliper_event_normalize` (49/50): Normalize learning activity events by actor, action, object, generated data, profile, session, timestamp, context, and privacy scope.
- `education.early_warning_learning_activity_signal` (49/50): Prepare early-warning packets from activity, submissions, grades, attendance-adjacent signals, missing work, trend windows, intervention history, and review status.
- `education.lms_course_copy_backup_progress_receipt` (47/50): Track LMS course copy, backup, restore, migration, module import, file copy, and async progress with source status and retry receipts.
- `campus.student_account_lifecycle_gate` (50/50): Gate student account create, suspend, rename, alias, group, org-unit, license, role, and sign-out actions using roster and policy receipts.
- `campus.room_resource_calendar_reservation_guard` (48/50): Guard campus room/resource reservations with calendar free/busy, resource attendee, accessibility, capacity, attachments, conference data, guest visibility, and conflict receipts.
- `campus.digital_accessibility_course_content_audit` (48/50): Audit course pages, assignments, attachments, media, captions, headings, labels, contrast, focus order, timing, and error-prevention markers against WCAG criteria.
- `student_services.ferpa_disclosure_consent_review_gate` (50/50): Gate student-record disclosures by requester, student/parent/eligible-student status, consent, exception, directory-information policy, redisclosure limit, and recordkeeping.
- `student_services.education_record_access_amendment_packet` (48/50): Prepare education-record access, inspection, copy-fee, amendment, hearing, evidence, decision, and response packets with deadlines and scope limits.
- `student_services.institution_program_outcome_snapshot` (47/50): Snapshot institution and program cost, admissions, enrollment, completion, earnings, location, field-of-study, and cohort metadata with source-year markers.
- `student_services.ipeds_peer_benchmark_packet` (47/50): Build IPEDS peer benchmark packets for enrollment, completions, graduation rates, employees, revenue, tuition, aid, admissions, and institutional peer groups.
- `grants.opportunity_discovery_normalize_receipt` (49/50): Normalize grant opportunities by agency, opportunity number, eligibility, dates, package, forms, funding mechanism, CFDA/assistance listing, and source status.
- `grants.application_package_intake_hash` (49/50): Hash and inventory grant application packages, forms, attachments, certifications, budget files, narratives, page limits, accessibility flags, and submission readiness.
- `grants.submission_approval_gate` (50/50): Gate grant submissions by applicant organization, PI identity, ORCID, ROR/UEI-like organization evidence, forms, certificates, hashes, deadline, and authorized representative.
- `research.nih_award_portfolio_monitor` (48/50): Monitor NIH award portfolios by organization, PI, project number, opportunity, fiscal year, funding, publications, active status, and reporting fields.
- `research.orcid_profile_public_record_verify` (48/50): Verify public ORCID summaries, works, fundings, employments, educations, affiliations, visibility, put codes, DOI links, and source provenance.
- `research.doi_metadata_publication_resolve` (48/50): Resolve DOI metadata across Crossref/DataCite/OpenAlex with title, authors, funders, license, updates, retractions/corrections, references, related identifiers, and source agency.
- `research.organization_affiliation_ror_reconcile` (48/50): Reconcile organization and affiliation names to ROR records with status, aliases, relationships, domains, locations, external IDs, and confidence receipts.

## Highest-Fit Candidates

- `campus.student_account_lifecycle_gate` - Student Account Lifecycle Gate
- `education.gradebook_result_reconciliation_packet` - Gradebook Result Reconciliation Packet
- `education.lti_grade_passback_approval_gate` - LTI Grade Passback Approval Gate
- `education.lti_tool_launch_security_packet` - LTI Tool Launch Security Packet
- `education.roster_sync_oneroster_packet` - Roster Sync OneRoster Packet
- `grants.submission_approval_gate` - Grant Submission Approval Gate
- `student_services.ferpa_disclosure_consent_review_gate` - FERPA Disclosure Consent Review Gate
- `education.classroom_assignment_material_publish_gate` - Classroom Assignment Material Publish Gate
- `education.course_section_membership_delta_receipt` - Course Section Membership Delta Receipt
- `education.early_warning_learning_activity_signal` - Early Warning Learning Activity Signal
- `education.learning_analytics_caliper_event_normalize` - Learning Analytics Caliper Event Normalize
- `education.student_submission_return_feedback_gate` - Student Submission Return Feedback Gate

## Teleon Takeaways

- Education automation needs hard boundaries between read-only evidence packets
  and official mutations such as enrollments, access changes, grades, guardian
  invitations, submissions, grant submissions, and student-record disclosures.
- LMS, SIS, LTI, and roster integrations are contract-heavy and map naturally
  to queue workers, cloud functions, K8s jobs, and human-review gates.
- Research administration benefits from identifier reconciliation around ORCID,
  DOI, ROR, Grants.gov, NIH RePORTER, Crossref, DataCite, and OpenAlex rather
  than model-only attribution.
- FERPA, WCAG, consent, accessibility, and funder/institutional authority must
  be first-class receipts.

## Honest Gaps

- No package was installed and no Google Workspace, Microsoft Graph, Canvas,
  Moodle, Ed-Fi, Grants.gov, NIH, ORCID, Crossref, DataCite, ROR, OpenAlex,
  College Scorecard, IPEDS, cloud resource, paid API, secret, browser,
  container, student, guardian, researcher, grant, LMS, SIS, or campus account
  was executed or called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local education, grant, campus, or research
  integration is configured or healthy.
