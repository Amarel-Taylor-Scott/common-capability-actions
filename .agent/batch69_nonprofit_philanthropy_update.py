#!/usr/bin/env python3
"""Append Batch 69 nonprofit, philanthropy, fundraising, donor, program, impact, and volunteer actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T03:48:49Z"
BATCH = 69
SLICE = "nonprofit, philanthropy, fundraising, donor operations, program delivery, impact reporting, and volunteer coordination workflows"
NEXT_SLICE = "media, entertainment, creator economy, publishing operations, rights management, audience analytics, and community moderation workflows"

SCORE_FIELDS = [
    "frequency",
    "contract_clarity",
    "determinism",
    "token_savings",
    "runtime_portability",
    "evaluation_clarity",
    "safety_governance_need",
    "revenue_potential",
    "open_source_availability",
    "demoability",
]

ALLOWED_CATEGORIES = {
    "data_ingestion", "document_conversion", "document_decomposition", "structured_extraction", "web_extraction",
    "browser_automation", "api_connector", "data_validation", "context_verification", "context_freshness",
    "search_retrieval", "rag_ingestion", "embeddings_indexing", "compression_context_budgeting", "code_intelligence",
    "devops_sre", "security_compliance", "finance_accounting", "hr_payroll", "customer_support",
    "sales_marketing_ops", "logistics_trade_customs", "healthcare_admin", "legal_ops", "agent_memory_state",
    "agent_sandbox_environment", "benchmark_eval_harness", "workflow_orchestration", "notification_alerting",
    "human_approval_review",
}

SOURCES = [
    ("irs.teos_search", "IRS Tax Exempt Organization Search", "https://www.irs.gov/charities-non-profits/tax-exempt-organization-search", "IRS", "Official IRS context for tax-exempt organization lookup and public charity status checks."),
    ("irs.eo_bmf_extract", "IRS Exempt Organizations Business Master File Extract", "https://www.irs.gov/charities-non-profits/exempt-organizations-business-master-file-extract-eo-bmf", "IRS", "Official IRS context for exempt organization master file data."),
    ("irs.form990_downloads", "IRS Form 990 Series Downloads", "https://www.irs.gov/charities-non-profits/form-990-series-downloads", "IRS", "Official IRS context for Form 990 e-file datasets and nonprofit financial filings."),
    ("candid.premier_api", "Candid Premier API", "https://developer.candid.org/docs/premier-api", "Candid", "Official Candid developer context for nonprofit profiles, grantmaker, and organization intelligence."),
    ("blackbaud.sky_constituent", "Blackbaud SKY API Constituent", "https://developer.blackbaud.com/skyapi/apis/constituent", "Blackbaud", "Official Blackbaud SKY API context for constituent and relationship data."),
    ("blackbaud.sky_gift", "Blackbaud SKY API Gift", "https://developer.blackbaud.com/skyapi/apis/gift", "Blackbaud", "Official Blackbaud SKY API context for gifts, funds, appeals, campaigns, receipts, and donor transactions."),
    ("blackbaud.sky_event", "Blackbaud SKY API Event", "https://developer.blackbaud.com/skyapi/apis/event", "Blackbaud", "Official Blackbaud SKY API context for fundraising events, participants, fees, and attendance."),
    ("salesforce.nonprofit_cloud", "Salesforce Nonprofit Cloud Documentation", "https://help.salesforce.com/s/articleView?id=ind.nonprofit_cloud.htm&type=5", "Salesforce", "Official Salesforce context for nonprofit constituent, fundraising, program, outcome, and case workflows."),
    ("salesforce.npsp", "Salesforce Nonprofit Success Pack Documentation", "https://developer.salesforce.org/docs/atlas.en-us.npsp.meta/npsp/", "Salesforce", "Official Salesforce nonprofit context for accounts, contacts, opportunities, recurring donations, relationships, and affiliations."),
    ("stripe.api", "Stripe API Documentation", "https://docs.stripe.com/api", "Stripe", "Official Stripe context for payments, customers, checkout, subscriptions, invoices, refunds, and webhooks."),
    ("paypal.rest_api", "PayPal REST API Documentation", "https://developer.paypal.com/api/rest/", "PayPal", "Official PayPal context for orders, payments, subscriptions, webhooks, and donation-adjacent payment flows."),
    ("classy.api", "Classy API Documentation", "https://developers.classy.org/", "Classy", "Official Classy developer context for supporters, donations, campaigns, registrations, and fundraising pages."),
    ("givebutter.api", "Givebutter API Documentation", "https://docs.givebutter.com/", "Givebutter", "Official Givebutter context for campaigns, contacts, transactions, tickets, teams, and fundraising workflows."),
    ("globalgiving.api", "GlobalGiving API", "https://www.globalgiving.org/api/", "GlobalGiving", "Official GlobalGiving context for projects, donations, donors, gift cards, and nonprofit fundraising APIs."),
    ("openreferral.hsds", "Open Referral Human Services Data Specification", "https://docs.openreferral.org/en/latest/hsds/", "Open Referral", "Official HSDS context for human service organizations, programs, services, locations, contacts, and eligibility."),
    ("iati.standard", "IATI Standard", "https://iatistandard.org/en/iati-standard/", "IATI", "Official IATI context for aid activities, participating organizations, transactions, budgets, results, and humanitarian/development reporting."),
    ("volunteermatch.api", "VolunteerMatch API", "https://www.volunteermatch.org/api/", "VolunteerMatch", "Official VolunteerMatch context for volunteer opportunities, organizations, locations, and matching workflows."),
    ("mailchimp.marketing_api", "Mailchimp Marketing API", "https://mailchimp.com/developer/marketing/api/", "Mailchimp", "Official Mailchimp context for audiences, members, tags, campaigns, preferences, and email marketing operations."),
    ("twilio.messaging_api", "Twilio Messaging API", "https://www.twilio.com/docs/messaging/api", "Twilio", "Official Twilio context for consent-sensitive SMS/MMS messaging, delivery status, and notification workflows."),
    ("google.ad_grants", "Google Ad Grants Help", "https://support.google.com/grants/", "Google", "Official Google context for nonprofit ad grants, campaigns, compliance, and account policies."),
    ("ofac.sanctions_lists", "OFAC Sanctions Lists", "https://ofac.treasury.gov/sanctions-list-service", "OFAC", "Official OFAC context for sanctions list data and screening services."),
    ("creative_commons.licenses", "Creative Commons Licenses", "https://creativecommons.org/share-your-work/cclicenses/", "Creative Commons", "Official context for content licensing choices often used in nonprofit publishing and impact materials."),
    ("ifrs.sustainability_disclosures", "IFRS Sustainability Disclosure Standards", "https://www.ifrs.org/issued-standards/ifrs-sustainability-standards-navigator/", "IFRS", "Official context for sustainability-related disclosure structures relevant to impact reporting."),
    ("global_reporting_initiative", "GRI Standards", "https://www.globalreporting.org/standards/", "GRI", "Official context for impact and sustainability reporting standards."),
    ("open_standards_org_360giving", "360Giving Data Standard", "https://standard.threesixtygiving.org/en/latest/", "360Giving", "Official 360Giving context for grantmaking data, awards, recipients, funding organizations, and grant reporting."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for index in range(max(0, 50 - total)):
        values[-1 - index] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def src(*ids: str) -> list[str]:
    return [URLS[source_id] for source_id in ids]


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
    ]


def make_action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    return {
        "action_id": action_id,
        "display_name": str(spec["name"]),
        "category": str(spec["cat"]),
        "one_liner": str(spec["one"]),
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_nonprofit_source_records_validate_scope_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_donor_program_grant_or_volunteer_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "constituent_gift_program_or_volunteer_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "org + constituent_gift_program_grant_or_volunteer_ref + normalized_record_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_nonprofit_refresh_with_same_idempotency_key_and_source_hash")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_nonprofit_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "charge_refund_receipt_contact_or_screen_donor_without_authoritative_source_and_consent_review",
                "publish_impact_program_or_grant_claim_without_evidence_and_approval",
                "assign_volunteer_or_share_beneficiary_data_without_privacy_safety_and_authorization_receipts",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "org_ref", "constituent_or_program_ref", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "nonprofit.tax_exempt_status_packet", "name": "Tax Exempt Status Packet", "cat": "context_verification", "score": 50, "sources": ["irs.teos_search", "irs.eo_bmf_extract", "candid.premier_api"], "one": "Verify nonprofit exempt status with EIN, legal name, ruling/subsection data, revocation caveats, public profile, and timestamped source receipt.", "problem": "Agents need tax-exempt receipts before donor acknowledgments, partner due diligence, or grant eligibility screening.", "receipts": ["ein_ref", "legal_name", "exemption_status", "source_timestamp", "decision"], "forbidden": ["claim_tax_exempt_status_without_irs_or_verified_profile_receipt", "merge_wrong_ein_or_legal_name", "hide_revocation_or_inactive_status"]},
    {"id": "nonprofit.form990_financials_packet", "name": "Form 990 Financials Packet", "cat": "data_ingestion", "score": 48, "sources": ["irs.form990_downloads", "candid.premier_api"], "one": "Extract Form 990 financials with filing year, revenue, expenses, assets, officer/grant data caveats, source filing, and review status.", "problem": "Agents need financial-filing receipts before summaries, due diligence, or nonprofit comparisons.", "receipts": ["ein_ref", "tax_year", "filing_ref", "financial_metric_count", "decision"], "forbidden": ["summarize_financials_without_filing_year_and_source", "hide_amended_or_missing_filing", "infer_rating_without_methodology"]},
    {"id": "donor.constituent_profile_reconciliation_packet", "name": "Donor Constituent Profile Reconciliation Packet", "cat": "context_verification", "score": 50, "sources": ["blackbaud.sky_constituent", "salesforce.npsp", "classy.api"], "one": "Reconcile donor profiles across CRM and fundraising systems with identity, household, contact info, consent, duplicate candidates, and merge decision.", "problem": "Agents need constituent receipts before segmentation, receipts, outreach, or gift attribution.", "receipts": ["constituent_ref", "duplicate_count", "contact_method_count", "consent_status", "decision"], "forbidden": ["merge_constituents_without_identity_and_source_review", "contact_donor_without_consent_or_preference", "overwrite_household_or_relationship_context"]},
    {"id": "donor.household_relationship_packet", "name": "Household Relationship Packet", "cat": "context_verification", "score": 48, "sources": ["blackbaud.sky_constituent", "salesforce.npsp"], "one": "Map household, spouse, organization, affiliation, soft-credit, and relationship links with source system, privacy caveats, and steward approval.", "problem": "Agents need relationship receipts before stewardship, gift recognition, and household-level reporting.", "receipts": ["constituent_ref", "household_ref", "relationship_count", "soft_credit_rule", "decision"], "forbidden": ["assign_household_or_soft_credit_without_relationship_receipt", "expose_private_relationship", "merge_distinct_org_and_person_records"]},
    {"id": "fundraising.gift_intake_receipting_packet", "name": "Gift Intake Receipting Packet", "cat": "finance_accounting", "score": 50, "sources": ["blackbaud.sky_gift", "stripe.api", "paypal.rest_api", "classy.api"], "one": "Process gifts with donor, amount, payment status, designation, receipt copy, tax-deductibility caveat, refund state, and accounting handoff.", "problem": "Agents need gift receipts before donor acknowledgments, ledgers, dashboards, or finance exports.", "receipts": ["gift_ref", "donor_ref", "amount", "payment_status", "decision"], "forbidden": ["issue_tax_receipt_without_payment_and_designation_receipt", "hide_refund_chargeback_or_fee", "attribute_gift_to_wrong_donor_or_campaign"]},
    {"id": "fundraising.recurring_donation_lifecycle_packet", "name": "Recurring Donation Lifecycle Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["stripe.api", "paypal.rest_api", "salesforce.npsp", "blackbaud.sky_gift"], "one": "Manage recurring donations with donor, schedule, payment method token reference, retries, failures, pause/cancel requests, receipts, and CRM sync.", "problem": "Agents need recurring-gift receipts before retrying payments, updating pledges, or sending stewardship messages.", "receipts": ["recurring_gift_ref", "donor_ref", "schedule_ref", "payment_state", "decision"], "forbidden": ["retry_or_cancel_recurring_payment_without_donor_authorization", "store_raw_payment_credentials", "hide_failed_payment_or_cancellation"]},
    {"id": "fundraising.pledge_commitment_packet", "name": "Pledge Commitment Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["blackbaud.sky_gift", "salesforce.npsp"], "one": "Track pledges with commitment amount, schedule, restrictions, reminders, payments, balance, recognition, and donor confirmation.", "problem": "Agents need pledge receipts before reminders, forecast updates, or revenue recognition handoffs.", "receipts": ["pledge_ref", "donor_ref", "schedule_ref", "balance", "decision"], "forbidden": ["treat_unconfirmed_intent_as_pledge", "send_reminder_without_preference_review", "hide_restriction_or_changed_schedule"]},
    {"id": "fundraising.campaign_appeal_attribution_packet", "name": "Campaign Appeal Attribution Packet", "cat": "sales_marketing_ops", "score": 49, "sources": ["blackbaud.sky_gift", "classy.api", "givebutter.api", "mailchimp.marketing_api"], "one": "Attribute donations to campaigns, appeals, source codes, emails, pages, events, and peer-to-peer teams with versioned attribution rules.", "problem": "Agents need attribution receipts before ROI reporting, segmentation, or campaign optimization.", "receipts": ["gift_ref", "campaign_ref", "appeal_ref", "source_code", "decision"], "forbidden": ["change_campaign_attribution_without_rule_version_and_source", "hide_multi_touch_or_unknown_source", "overstate_campaign_return"]},
    {"id": "fundraising.event_registration_attendance_packet", "name": "Fundraising Event Registration Attendance Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["blackbaud.sky_event", "classy.api", "givebutter.api"], "one": "Manage event registrations with attendee, ticket, fee, donation split, check-in, meal/access needs, waiver/consent, and attendance receipt.", "problem": "Agents need event receipts before check-in, post-event stewardship, and donation allocation.", "receipts": ["event_ref", "attendee_ref", "registration_ref", "attendance_state", "decision"], "forbidden": ["check_in_attendee_without_registration_or_waiver_receipt", "mix_ticket_fee_and_donation_without_rule", "expose_accessibility_or_meal_need"]},
    {"id": "fundraising.donor_restriction_designation_packet", "name": "Donor Restriction Designation Packet", "cat": "finance_accounting", "score": 50, "sources": ["blackbaud.sky_gift", "salesforce.npsp", "irs.form990_downloads"], "one": "Validate donor restrictions, funds, purposes, release conditions, accounting codes, campaign links, and stewardship/reporting obligations.", "problem": "Agents need restriction receipts before coding gifts, spending funds, or reporting impact to donors.", "receipts": ["gift_ref", "fund_ref", "restriction_ref", "release_condition", "decision"], "forbidden": ["spend_or_reclassify_restricted_gift_without_donor_and_fund_receipt", "hide_restriction_or_release_condition", "code_gift_to_wrong_fund"]},
    {"id": "donor.communication_consent_preference_packet", "name": "Donor Communication Consent Preference Packet", "cat": "security_compliance", "score": 49, "sources": ["mailchimp.marketing_api", "twilio.messaging_api", "blackbaud.sky_constituent"], "one": "Gate donor communications with channel consent, unsubscribe, SMS opt-in, do-not-contact, segmentation reason, and message approval.", "problem": "Agents need consent receipts before emailing, texting, or segmenting donors and volunteers.", "receipts": ["constituent_ref", "channel", "preference_status", "segment_ref", "decision"], "forbidden": ["send_message_without_channel_consent_and_preference_receipt", "ignore_unsubscribe_or_sms_opt_out", "message_sensitive_segment_without_review"]},
    {"id": "fundraising.matching_gift_eligibility_packet", "name": "Matching Gift Eligibility Packet", "cat": "context_verification", "score": 48, "sources": ["blackbaud.sky_constituent", "blackbaud.sky_gift", "salesforce.npsp"], "one": "Screen matching gift opportunities with employer/affiliation, gift, donor consent, match ratio, deadline, submission channel, and status.", "problem": "Agents need matching-gift receipts before prompting donors or booking expected matches.", "receipts": ["gift_ref", "donor_ref", "employer_ref", "match_status", "decision"], "forbidden": ["solicit_or_book_match_without_employer_and_gift_receipt", "share_donor_employer_without_consent", "hide_deadline_or_required_form"]},
    {"id": "philanthropy.grantmaker_due_diligence_packet", "name": "Grantmaker Due Diligence Packet", "cat": "security_compliance", "score": 49, "sources": ["candid.premier_api", "irs.teos_search", "ofac.sanctions_lists", "open_standards_org_360giving"], "one": "Review grantmaker or grantee eligibility with legal identity, exempt status, sanctions, prior grants, geography, program fit, and reviewer notes.", "problem": "Agents need due-diligence receipts before routing proposals, recommending grants, or accepting funds.", "receipts": ["organization_ref", "ein_or_registration_ref", "screening_result", "fit_score", "decision"], "forbidden": ["recommend_grant_without_identity_tax_and_screening_receipts", "ignore_sanctions_or_revocation", "invent_fit_without_evidence"]},
    {"id": "philanthropy.grant_award_compliance_packet", "name": "Grant Award Compliance Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["open_standards_org_360giving", "iati.standard", "salesforce.nonprofit_cloud"], "one": "Track grant awards with funder, recipient, restrictions, period, milestones, payments, reports, outcomes, and compliance owner.", "problem": "Agents need grant compliance receipts before disbursement, reporting, or milestone reminders.", "receipts": ["grant_ref", "recipient_ref", "period_ref", "milestone_count", "decision"], "forbidden": ["disburse_or_close_grant_without_award_terms_and_report_status", "hide_restriction_or_milestone", "report_result_without_evidence"]},
    {"id": "program.service_directory_publication_packet", "name": "Service Directory Publication Packet", "cat": "data_validation", "score": 49, "sources": ["openreferral.hsds", "salesforce.nonprofit_cloud"], "one": "Publish service directories with organizations, programs, services, locations, eligibility, contacts, hours, languages, and freshness receipt.", "problem": "Agents need service-directory receipts before referring clients or publishing nonprofit program listings.", "receipts": ["service_ref", "program_ref", "location_ref", "freshness_status", "decision"], "forbidden": ["publish_service_without_eligibility_location_and_contact_receipt", "hide_closed_or_stale_service", "refer_client_to_unverified_program"]},
    {"id": "program.client_intake_referral_packet", "name": "Client Intake Referral Packet", "cat": "customer_support", "score": 50, "sources": ["openreferral.hsds", "salesforce.nonprofit_cloud"], "one": "Intake clients and referrals with consent, needs, eligibility, service match, waitlist, case owner, privacy boundary, and follow-up plan.", "problem": "Agents need client-service receipts before routing beneficiaries or sharing case context.", "receipts": ["client_ref", "program_ref", "need_ref", "consent_ref", "decision"], "forbidden": ["refer_or_enroll_client_without_consent_and_eligibility_receipt", "share_sensitive_case_data_without_scope", "promise_service_without_capacity_or_waitlist_context"]},
    {"id": "program.service_delivery_attendance_packet", "name": "Service Delivery Attendance Packet", "cat": "data_ingestion", "score": 48, "sources": ["salesforce.nonprofit_cloud", "openreferral.hsds"], "one": "Record program attendance or service delivery with participant, session, staff/volunteer, service unit, evidence, no-show, and follow-up status.", "problem": "Agents need delivery receipts before program reporting, billing, or case updates.", "receipts": ["delivery_ref", "participant_ref", "program_ref", "service_unit", "decision"], "forbidden": ["count_service_without_attendance_or_delivery_receipt", "hide_no_show_or_duplicate_session", "expose_participant_identity_without_policy"]},
    {"id": "impact.outcome_indicator_evidence_packet", "name": "Outcome Indicator Evidence Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["iati.standard", "global_reporting_initiative", "ifrs.sustainability_disclosures", "salesforce.nonprofit_cloud"], "one": "Validate outcome indicators with baseline, target, method, evidence, population, disaggregation, limitations, reviewer, and publication status.", "problem": "Agents need outcome evidence receipts before impact dashboards, donor reports, or grant narratives.", "receipts": ["indicator_ref", "program_ref", "evidence_count", "method_ref", "decision"], "forbidden": ["publish_outcome_without_method_and_evidence_receipt", "hide_sample_bias_or_limitation", "overclaim_attribution"]},
    {"id": "impact.donor_report_publication_packet", "name": "Donor Report Publication Packet", "cat": "human_approval_review", "score": 48, "sources": ["iati.standard", "global_reporting_initiative", "creative_commons.licenses"], "one": "Prepare donor or public impact reports with metrics, stories, media rights, financial caveats, privacy screen, license, and approver.", "problem": "Agents need publication receipts before sending impact reports or publishing stories.", "receipts": ["report_ref", "metric_count", "story_count", "license_ref", "decision"], "forbidden": ["publish_report_without_metric_story_and_rights_review", "identify_beneficiary_without_consent", "reuse_media_without_license"]},
    {"id": "volunteer.profile_onboarding_packet", "name": "Volunteer Profile Onboarding Packet", "cat": "hr_payroll", "score": 49, "sources": ["volunteermatch.api", "salesforce.nonprofit_cloud"], "one": "Onboard volunteers with profile, skills, availability, interests, location, consent, eligibility requirements, orientation status, and owner review.", "problem": "Agents need volunteer receipts before matching people to opportunities or sensitive roles.", "receipts": ["volunteer_ref", "skill_count", "availability_ref", "onboarding_status", "decision"], "forbidden": ["assign_volunteer_without_profile_consent_and_requirement_review", "ignore_age_or_role_eligibility", "share_private_availability"]},
    {"id": "volunteer.opportunity_match_packet", "name": "Volunteer Opportunity Match Packet", "cat": "search_retrieval", "score": 48, "sources": ["volunteermatch.api", "openreferral.hsds"], "one": "Match volunteers to opportunities with skills, geography, schedule, role requirements, accessibility, risk level, and acceptance status.", "problem": "Agents need matching receipts before inviting or assigning volunteers.", "receipts": ["opportunity_ref", "volunteer_ref", "match_reason", "risk_level", "decision"], "forbidden": ["invite_or_assign_without_skill_schedule_and_risk_review", "hide_accessibility_or_safety_requirement", "match_to_closed_opportunity"]},
    {"id": "volunteer.shift_schedule_attendance_packet", "name": "Volunteer Shift Schedule Attendance Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["volunteermatch.api", "salesforce.nonprofit_cloud"], "one": "Schedule volunteer shifts with role, site, supervisor, capacity, reminders, check-in/out, no-show, hours, and approval receipt.", "problem": "Agents need shift receipts before reminders, attendance, and volunteer-hour reporting.", "receipts": ["shift_ref", "volunteer_ref", "site_ref", "hours", "decision"], "forbidden": ["confirm_shift_without_supervisor_capacity_and_location_receipt", "count_hours_without_check_in_or_approval", "send_reminder_against_preference"]},
    {"id": "volunteer.training_background_gate_packet", "name": "Volunteer Training Background Gate Packet", "cat": "security_compliance", "score": 50, "sources": ["volunteermatch.api", "salesforce.nonprofit_cloud"], "one": "Gate volunteer roles with required training, background-check status reference, certifications, expiry dates, restricted populations, and approval.", "problem": "Agents need safety receipts before assigning volunteers to sensitive or regulated roles.", "receipts": ["volunteer_ref", "role_ref", "training_status", "background_status_ref", "decision"], "forbidden": ["assign_sensitive_role_without_training_and_background_gate", "store_unnecessary_background_detail", "ignore_expired_certification"]},
    {"id": "nonprofit.board_governance_conflict_packet", "name": "Board Governance Conflict Packet", "cat": "legal_ops", "score": 48, "sources": ["irs.form990_downloads", "candid.premier_api"], "one": "Track board governance evidence with officer/director roles, related organizations, conflict disclosures, meeting approvals, and Form 990 caveats.", "problem": "Agents need governance receipts before board summaries, conflict reviews, or due-diligence claims.", "receipts": ["organization_ref", "board_member_ref", "conflict_status", "source_ref", "decision"], "forbidden": ["assert_governance_or_conflict_status_without_source_and_review", "hide_related_party_context", "publish_private_board_note"]},
    {"id": "nonprofit.ad_grant_campaign_compliance_packet", "name": "Ad Grant Campaign Compliance Packet", "cat": "sales_marketing_ops", "score": 48, "sources": ["google.ad_grants", "mailchimp.marketing_api"], "one": "Review nonprofit ad campaigns with mission fit, keywords, landing pages, conversion tracking, policy checks, spend, and owner approval.", "problem": "Agents need ad-grant receipts before creating or optimizing nonprofit acquisition campaigns.", "receipts": ["campaign_ref", "keyword_count", "landing_page_ref", "policy_result", "decision"], "forbidden": ["launch_ad_grant_campaign_without_policy_and_landing_page_review", "misrepresent_mission_or_program", "ignore_conversion_or_spend_limit"]},
]

QUARANTINE = [
    {"item": "donor profile, household, gift, pledge, recurring donation, restriction, campaign attribution, event, or matching-gift action performed without CRM/payment source, consent, attribution, accounting, and receipt review", "url": URLS["blackbaud.sky_gift"], "reason": "Fundraising records affect donor trust, accounting, tax receipts, recognition, and contact permissions.", "risk": "privacy", "safe_alternative": "Use donor reconciliation, gift intake, recurring donation, pledge, campaign attribution, restriction, event, communication preference, and matching-gift packets."},
    {"item": "nonprofit exempt status, Form 990 financials, board governance, grantmaker due diligence, or sanctions screening summarized without source year, legal identity, EIN/registration, caveats, and reviewer decision", "url": URLS["irs.teos_search"], "reason": "Nonprofit due diligence and public claims require exact legal identity and source timing.", "risk": "unsafe", "safe_alternative": "Use tax-exempt status, Form 990, due diligence, governance conflict, and sanctions-aware packets."},
    {"item": "program enrollment, referral, service delivery, or service-directory publication completed without consent, eligibility, location/contact freshness, capacity, privacy, and source receipts", "url": URLS["openreferral.hsds"], "reason": "Program delivery often involves vulnerable beneficiaries and sensitive service needs.", "risk": "privacy", "safe_alternative": "Use service directory, client intake referral, and service delivery attendance packets."},
    {"item": "impact indicators, donor reports, beneficiary stories, or media assets published without evidence method, limitations, rights/license, privacy consent, and approver receipts", "url": URLS["iati.standard"], "reason": "Impact claims can mislead donors or expose beneficiaries if evidence and rights are weak.", "risk": "unsafe", "safe_alternative": "Use outcome indicator evidence and donor report publication packets."},
    {"item": "volunteer onboarding, matching, shift assignment, hours approval, or sensitive-role placement done without consent, role requirements, training/background gate, supervisor, and safety receipts", "url": URLS["volunteermatch.api"], "reason": "Volunteer coordination can create safety, privacy, and duty-of-care risks.", "risk": "privacy", "safe_alternative": "Use volunteer onboarding, opportunity match, shift attendance, and training/background gate packets."},
]


def validate_specs() -> None:
    invalid = sorted({str(spec["cat"]) for spec in SPECS if str(spec["cat"]) not in ALLOWED_CATEGORIES})
    if invalid:
        raise SystemExit(f"invalid categories: {invalid}")


def actions_from_specs() -> list[dict[str, object]]:
    validate_specs()
    return [make_action(spec) for spec in SPECS]


ACTIONS = actions_from_specs()


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(action, sort_keys=True) for action in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for action in actions:
            writer.writerow({
                "action_id": action["action_id"],
                "display_name": action["display_name"],
                "category": action["category"],
                "teleon_fit_score": action["teleon_fit_score"],
                "primary_runtime": (action.get("runtime_classes") or [""])[0],
                "source_count": len(action.get("source_urls") or []),
            })


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {source["source_id"] for source in data["sources"]}
    added = 0
    for source in source_entries():
        if source["source_id"] not in existing:
            data["sources"].append(source)
            existing.add(source["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 69 - Nonprofit, philanthropy, fundraising, donor operations, program delivery, impact reporting, and volunteer coordination workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for nonprofit status, donor CRM, gifts, payments, fundraising campaigns, service delivery, impact reporting, and volunteer workflows.\n\n{rows}\n")
    return added


def update_quarantine() -> int:
    path = ROOT / "catalog" / "quarantine.json"
    data = read_json(path, {"schema": "common-capability-actions.quarantine.v1", "items": []})
    existing = {item["item"] for item in data["items"]}
    added = 0
    for item in QUARANTINE:
        if item["item"] not in existing:
            data["items"].append(item)
            existing.add(item["item"])
            added += 1
    write_json(path, data)
    return added


def append_patterns(path: Path, schema: str, key: str, values: list[str]) -> None:
    data = read_json(path, {"schema": schema, key: []})
    existing = set(data.get(key, []))
    for value in values:
        if value not in existing:
            data.setdefault(key, []).append(value)
            existing.add(value)
    write_json(path, data)


def update_pattern_files() -> None:
    patterns = [str(action["display_name"]) for action in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["nonprofit donor lifecycle workflow", "fundraising campaign attribution workflow", "program delivery referral workflow", "impact reporting evidence workflow", "volunteer shift safety workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["tax exempt verification endpoint", "gift intake receipt endpoint", "donor consent endpoint", "service referral endpoint", "volunteer shift attendance endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["Form 990 ingestion worker", "donor CRM reconciliation worker", "recurring donation lifecycle worker", "impact indicator evidence worker", "volunteer safety gate worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["donor stewardship caveat writer", "grant due diligence reviewer", "impact evidence summarizer", "program eligibility referral reviewer", "volunteer role risk reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["nonprofit status MCP tool", "donor CRM MCP tool", "gift receipt MCP tool", "impact report MCP tool", "volunteer scheduling MCP tool"])
    write_json(ROOT / "catalog" / "nonprofit-philanthropy-fundraising-program-impact-volunteer-patterns.json", {"schema": "common-capability-actions.nonprofit_philanthropy_fundraising_program_impact_volunteer_patterns.v1", "patterns": patterns, "updated_at": NOW})


def top_actions(actions: list[dict[str, object]], count: int, predicate=lambda item: True) -> list[dict[str, object]]:
    return sorted([item for item in actions if predicate(item)], key=lambda item: (-int(item["teleon_fit_score"]), str(item["action_id"])))[:count]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text("# Top 50 Capability Actions\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({action['teleon_fit_score']}/50)" for index, action in enumerate(top_actions(actions, 50), 1)) + "\n")
    (reports / "top-20-agent-tools.md").write_text("# Top 20 Agent Tools\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['one_liner']}" for index, action in enumerate(top_actions(actions, 20, lambda item: "MCP tool" in item.get("agent_interfaces", []) or "HTTP API" in item.get("agent_interfaces", [])), 1)) + "\n")
    (reports / "top-20-quick-demos.md").write_text("# Top 20 Quick Demos\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({', '.join(action.get('runtime_classes', [])[:3])})" for index, action in enumerate(top_actions(actions, 20, lambda item: "local_function" in item.get("runtime_classes", []) or "local_job" in item.get("runtime_classes", []) or "browser_worker" in item.get("runtime_classes", [])), 1)) + "\n")


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "nonprofit-philanthropy-fundraising-program-impact-volunteer-worker-actions.md").write_text(f"""# Nonprofit, Philanthropy, Fundraising, Donor Operations, Program Delivery, Impact Reporting, And Volunteer Worker Actions

Batch completed: `{NOW}`

This slice adds nonprofit exempt-status and Form 990 review, donor CRM
reconciliation, gifts, recurring donations, pledges, campaign attribution,
events, restricted funds, communication preferences, matching gifts, grant due
diligence, grant compliance, service directories, client referral, service
delivery, impact indicators, donor reports, volunteer onboarding, volunteer
matching, shifts, safety gates, governance conflicts, and ad-grant compliance.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "nonprofit-philanthropy-fundraising-program-impact-volunteer.md"
    marker = "## Batch 69 Expansion"
    text = path.read_text() if path.exists() else "# Nonprofit / Philanthropy / Fundraising / Program / Impact / Volunteer Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Nonprofit verification and due diligence: tax-exempt status, Form 990
  financials, grantmaker/grantee screening, board governance, and sanctions
  caveats.
- Fundraising and donor operations: constituent reconciliation, households,
  gifts, recurring donations, pledges, campaigns, events, restrictions,
  preferences, matching gifts, and ad-grant compliance.
- Program delivery and impact: service directories, client referrals, service
  attendance, outcome evidence, donor reports, media rights, and public impact
  caveats.
- Volunteer coordination: onboarding, opportunity matching, shifts, hours,
  training/background gates, role requirements, and safety review.

Representative Batch 69 action IDs:

{action_ids}

Primary Batch 69 report:

```text
/home/username/code_projects/common-capability-actions/reports/nonprofit-philanthropy-fundraising-program-impact-volunteer-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: sixty-nine bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 69 added nonprofit, philanthropy, fundraising, donor operations, program
delivery, impact reporting, and volunteer coordination workflow actions.
High-fit additions include tax-exempt status, Form 990 financials, donor
profile reconciliation, household relationships, gift intake/receipting,
recurring donations, pledges, campaign attribution, fundraising event
attendance, restricted funds, donor communication preferences, matching gifts,
grant due diligence, grant award compliance, service directories, client
referrals, service delivery, outcome evidence, donor report publication,
volunteer onboarding, opportunity matching, shift attendance, training and
background gates, board conflicts, and ad-grant compliance.

Strategic finding:

Teleon should treat nonprofit automation as donor-trust, program-safety, and
impact-evidence workflow. Agents need CRM/payment/source records, consent,
privacy, accounting, tax caveats, restrictions, service eligibility, volunteer
safety gates, evidence methods, media rights, and approver receipts before
charging donors, contacting constituents, publishing impact claims, or
assigning volunteers.

No packages were installed. No nonprofit CRM, fundraising, payment, volunteer,
messaging, ad, cloud, paid API, secret, browser, container, or production
system was used by this batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({
        "current_slice": SLICE,
        "last_batch_completed_at": NOW,
        "last_updated": NOW,
        "current_batch": BATCH,
        "catalog_entries": len(actions),
        "action_count": len(actions),
        "capability_action_count": len(actions),
        "source_count": source_count,
        "quarantine_count": quarantine_count,
        "quarantine_items": quarantine_count,
        "next_slice": NEXT_SLICE,
    })
    focus = [
        "IRS, Candid, Blackbaud, Salesforce, Stripe, PayPal, Classy, Givebutter, GlobalGiving, Open Referral, IATI, VolunteerMatch, Mailchimp, Twilio, Google Ad Grants, OFAC, Creative Commons, IFRS, GRI, and 360Giving official sources",
        "Nonprofit workflows covering tax-exempt status, Form 990s, donor CRM, gifts, recurring donations, pledges, restrictions, campaigns, events, communication consent, matching gifts, grants, service delivery, impact evidence, volunteer coordination, governance, and ad grants",
        "Governance constraints covering donor consent, payment/receipt evidence, accounting/tax caveats, beneficiary privacy, volunteer safety, source evidence, media rights, sanctions, and impact-report approval",
    ]
    state["batch_69"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/nonprofit-philanthropy-fundraising-program-impact-volunteer-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_69"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 69 - Nonprofit, philanthropy, fundraising, donor operations, program delivery, impact reporting, and volunteer coordination workflows"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(text.rstrip() + f"""

{marker}

Completed: `{NOW}`

Research slice: {SLICE}.

New actions added: {len(ACTIONS)}.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/nonprofit-philanthropy-fundraising-program-impact-volunteer-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/nonprofit-philanthropy-fundraising-program-impact-volunteer-worker-actions.md`.
- Added `use-cases/nonprofit-philanthropy-fundraising-program-impact-volunteer.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Donor operations need CRM, payment, contact preference, accounting, tax, and
  attribution receipts before outreach or receipt issuance.
- Program delivery needs consent, eligibility, capacity, case/referral, and
  service-delivery receipts before beneficiary routing or reporting.
- Volunteer coordination needs training/background, role requirement,
  supervisor, shift, hours, and safety receipts.
- Impact reporting needs source evidence, limitations, rights/license, privacy
  consent, and approver receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No nonprofit CRM, fundraising, payment, volunteer, messaging, ad, cloud
  resource, paid API, secret, browser, container, or production system was
  called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 69" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 69

Completed nonprofit, philanthropy, fundraising, donor operations, program
delivery, impact reporting, and volunteer coordination workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/nonprofit-philanthropy-fundraising-program-impact-volunteer-worker-actions.md
```

New high-fit nonprofit candidates:

- `nonprofit.tax_exempt_status_packet`
- `donor.constituent_profile_reconciliation_packet`
- `fundraising.gift_intake_receipting_packet`
- `fundraising.recurring_donation_lifecycle_packet`
- `fundraising.donor_restriction_designation_packet`
- `program.client_intake_referral_packet`
- `impact.outcome_indicator_evidence_packet`
- `volunteer.training_background_gate_packet`
- `nonprofit.board_governance_conflict_packet`
- `nonprofit.ad_grant_campaign_compliance_packet`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
    actions = load_actions()
    canonical = {action["action_id"]: action for action in ACTIONS}
    updated_existing = 0
    for index, existing in enumerate(actions):
        candidate = canonical.get(existing["action_id"])
        if candidate is not None and existing != candidate:
            actions[index] = candidate
            updated_existing += 1

    existing_ids = {action["action_id"] for action in actions}
    new_actions = [action for action in ACTIONS if action["action_id"] not in existing_ids]
    actions.extend(new_actions)
    actions = sorted(actions, key=lambda item: item["action_id"])

    added_sources = update_sources()
    added_quarantine = update_quarantine()
    update_pattern_files()
    write_actions(actions)
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()
    write_use_case_page()

    source_count = len(read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})["sources"])
    quarantine_count = len(read_json(ROOT / "catalog" / "quarantine.json", {"items": []})["items"])
    write_executive_summary(actions, quarantine_count, source_count)
    update_state(actions, quarantine_count, source_count)

    print(json.dumps({
        "batch": BATCH,
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": added_sources,
        "new_quarantine": added_quarantine,
    }, indent=2))


if __name__ == "__main__":
    main()
