# Nonprofit, Philanthropy, Fundraising, Donor Operations, Program Delivery, Impact Reporting, And Volunteer Worker Actions

Batch completed: `2026-06-10T03:48:49Z`

This slice adds nonprofit exempt-status and Form 990 review, donor CRM
reconciliation, gifts, recurring donations, pledges, campaign attribution,
events, restricted funds, communication preferences, matching gifts, grant due
diligence, grant compliance, service directories, client referral, service
delivery, impact indicators, donor reports, volunteer onboarding, volunteer
matching, shifts, safety gates, governance conflicts, and ad-grant compliance.

## Sources

- IRS Tax Exempt Organization Search: https://www.irs.gov/charities-non-profits/tax-exempt-organization-search
- IRS Exempt Organizations Business Master File Extract: https://www.irs.gov/charities-non-profits/exempt-organizations-business-master-file-extract-eo-bmf
- IRS Form 990 Series Downloads: https://www.irs.gov/charities-non-profits/form-990-series-downloads
- Candid Premier API: https://developer.candid.org/docs/premier-api
- Blackbaud SKY API Constituent: https://developer.blackbaud.com/skyapi/apis/constituent
- Blackbaud SKY API Gift: https://developer.blackbaud.com/skyapi/apis/gift
- Blackbaud SKY API Event: https://developer.blackbaud.com/skyapi/apis/event
- Salesforce Nonprofit Cloud Documentation: https://help.salesforce.com/s/articleView?id=ind.nonprofit_cloud.htm&type=5
- Salesforce Nonprofit Success Pack Documentation: https://developer.salesforce.org/docs/atlas.en-us.npsp.meta/npsp/
- Stripe API Documentation: https://docs.stripe.com/api
- PayPal REST API Documentation: https://developer.paypal.com/api/rest/
- Classy API Documentation: https://developers.classy.org/
- Givebutter API Documentation: https://docs.givebutter.com/
- GlobalGiving API: https://www.globalgiving.org/api/
- Open Referral Human Services Data Specification: https://docs.openreferral.org/en/latest/hsds/
- IATI Standard: https://iatistandard.org/en/iati-standard/
- VolunteerMatch API: https://www.volunteermatch.org/api/
- Mailchimp Marketing API: https://mailchimp.com/developer/marketing/api/
- Twilio Messaging API: https://www.twilio.com/docs/messaging/api
- Google Ad Grants Help: https://support.google.com/grants/
- OFAC Sanctions Lists: https://ofac.treasury.gov/sanctions-list-service
- Creative Commons Licenses: https://creativecommons.org/share-your-work/cclicenses/
- IFRS Sustainability Disclosure Standards: https://www.ifrs.org/issued-standards/ifrs-sustainability-standards-navigator/
- GRI Standards: https://www.globalreporting.org/standards/
- 360Giving Data Standard: https://standard.threesixtygiving.org/en/latest/

## New Actions

- `nonprofit.tax_exempt_status_packet` (50/50): Verify nonprofit exempt status with EIN, legal name, ruling/subsection data, revocation caveats, public profile, and timestamped source receipt.
- `nonprofit.form990_financials_packet` (48/50): Extract Form 990 financials with filing year, revenue, expenses, assets, officer/grant data caveats, source filing, and review status.
- `donor.constituent_profile_reconciliation_packet` (50/50): Reconcile donor profiles across CRM and fundraising systems with identity, household, contact info, consent, duplicate candidates, and merge decision.
- `donor.household_relationship_packet` (48/50): Map household, spouse, organization, affiliation, soft-credit, and relationship links with source system, privacy caveats, and steward approval.
- `fundraising.gift_intake_receipting_packet` (50/50): Process gifts with donor, amount, payment status, designation, receipt copy, tax-deductibility caveat, refund state, and accounting handoff.
- `fundraising.recurring_donation_lifecycle_packet` (49/50): Manage recurring donations with donor, schedule, payment method token reference, retries, failures, pause/cancel requests, receipts, and CRM sync.
- `fundraising.pledge_commitment_packet` (48/50): Track pledges with commitment amount, schedule, restrictions, reminders, payments, balance, recognition, and donor confirmation.
- `fundraising.campaign_appeal_attribution_packet` (49/50): Attribute donations to campaigns, appeals, source codes, emails, pages, events, and peer-to-peer teams with versioned attribution rules.
- `fundraising.event_registration_attendance_packet` (48/50): Manage event registrations with attendee, ticket, fee, donation split, check-in, meal/access needs, waiver/consent, and attendance receipt.
- `fundraising.donor_restriction_designation_packet` (50/50): Validate donor restrictions, funds, purposes, release conditions, accounting codes, campaign links, and stewardship/reporting obligations.
- `donor.communication_consent_preference_packet` (49/50): Gate donor communications with channel consent, unsubscribe, SMS opt-in, do-not-contact, segmentation reason, and message approval.
- `fundraising.matching_gift_eligibility_packet` (48/50): Screen matching gift opportunities with employer/affiliation, gift, donor consent, match ratio, deadline, submission channel, and status.
- `philanthropy.grantmaker_due_diligence_packet` (49/50): Review grantmaker or grantee eligibility with legal identity, exempt status, sanctions, prior grants, geography, program fit, and reviewer notes.
- `philanthropy.grant_award_compliance_packet` (49/50): Track grant awards with funder, recipient, restrictions, period, milestones, payments, reports, outcomes, and compliance owner.
- `program.service_directory_publication_packet` (49/50): Publish service directories with organizations, programs, services, locations, eligibility, contacts, hours, languages, and freshness receipt.
- `program.client_intake_referral_packet` (50/50): Intake clients and referrals with consent, needs, eligibility, service match, waitlist, case owner, privacy boundary, and follow-up plan.
- `program.service_delivery_attendance_packet` (48/50): Record program attendance or service delivery with participant, session, staff/volunteer, service unit, evidence, no-show, and follow-up status.
- `impact.outcome_indicator_evidence_packet` (49/50): Validate outcome indicators with baseline, target, method, evidence, population, disaggregation, limitations, reviewer, and publication status.
- `impact.donor_report_publication_packet` (48/50): Prepare donor or public impact reports with metrics, stories, media rights, financial caveats, privacy screen, license, and approver.
- `volunteer.profile_onboarding_packet` (49/50): Onboard volunteers with profile, skills, availability, interests, location, consent, eligibility requirements, orientation status, and owner review.
- `volunteer.opportunity_match_packet` (48/50): Match volunteers to opportunities with skills, geography, schedule, role requirements, accessibility, risk level, and acceptance status.
- `volunteer.shift_schedule_attendance_packet` (49/50): Schedule volunteer shifts with role, site, supervisor, capacity, reminders, check-in/out, no-show, hours, and approval receipt.
- `volunteer.training_background_gate_packet` (50/50): Gate volunteer roles with required training, background-check status reference, certifications, expiry dates, restricted populations, and approval.
- `nonprofit.board_governance_conflict_packet` (48/50): Track board governance evidence with officer/director roles, related organizations, conflict disclosures, meeting approvals, and Form 990 caveats.
- `nonprofit.ad_grant_campaign_compliance_packet` (48/50): Review nonprofit ad campaigns with mission fit, keywords, landing pages, conversion tracking, policy checks, spend, and owner approval.

## Highest-Fit Candidates

- `donor.constituent_profile_reconciliation_packet` - Donor Constituent Profile Reconciliation Packet
- `fundraising.donor_restriction_designation_packet` - Donor Restriction Designation Packet
- `fundraising.gift_intake_receipting_packet` - Gift Intake Receipting Packet
- `nonprofit.tax_exempt_status_packet` - Tax Exempt Status Packet
- `program.client_intake_referral_packet` - Client Intake Referral Packet
- `volunteer.training_background_gate_packet` - Volunteer Training Background Gate Packet
- `donor.communication_consent_preference_packet` - Donor Communication Consent Preference Packet
- `fundraising.campaign_appeal_attribution_packet` - Campaign Appeal Attribution Packet
- `fundraising.recurring_donation_lifecycle_packet` - Recurring Donation Lifecycle Packet
- `impact.outcome_indicator_evidence_packet` - Outcome Indicator Evidence Packet
- `philanthropy.grant_award_compliance_packet` - Grant Award Compliance Packet
- `philanthropy.grantmaker_due_diligence_packet` - Grantmaker Due Diligence Packet

## Teleon Takeaways

- Nonprofit automation combines donor trust, privacy, accounting, consent,
  program-service delivery, beneficiary safety, and public-impact evidence.
- Gifts, pledges, recurring donations, restrictions, and campaign attribution
  need CRM, payment, receipt, accounting, refund, tax caveat, and consent
  receipts.
- Program delivery and volunteer coordination need eligibility, capacity,
  consent, role requirements, training/background gate, supervisor, and safety
  receipts.
- Impact reports and donor stories need source evidence, limitations, media
  rights, privacy consent, and approver receipts.

## Honest Gaps

- No package was installed and no IRS, Candid, Blackbaud, Salesforce, Stripe,
  PayPal, Classy, Givebutter, GlobalGiving, Open Referral, IATI,
  VolunteerMatch, Mailchimp, Twilio, Google, OFAC, Creative Commons, IFRS,
  GRI, 360Giving, cloud resource, paid API, secret, browser, container, or
  production nonprofit system was executed or called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any local nonprofit integration is
  configured or healthy.
