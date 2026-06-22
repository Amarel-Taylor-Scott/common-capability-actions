#!/usr/bin/env python3
"""Append Batch 59 sales operations, RevOps, account research, prospecting, enrichment, CRM hygiene, and pipeline actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T02:24:19Z"
BATCH = 59
SLICE = "sales operations, revenue operations, account research, prospecting, enrichment, CRM hygiene, and pipeline workflows"
NEXT_SLICE = "marketing operations, campaigns, attribution, lifecycle messaging, consent, analytics, and growth experimentation workflows"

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

SOURCES = [
    ("salesforce.lead", "Salesforce Lead Object", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_lead.htm", "Salesforce", "Official Salesforce Lead context for prospect records, company/contact fields, conversion, status, owner, source, and lead lifecycle."),
    ("salesforce.contact", "Salesforce Contact Object", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_contact.htm", "Salesforce", "Official Salesforce Contact context for people records, account linkage, owner, email/phone fields, opt-out fields, and CRM identity."),
    ("salesforce.account", "Salesforce Account Object", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_account.htm", "Salesforce", "Official Salesforce Account context for company/customer records, ownership, hierarchy, industry, account source, and firmographic fields."),
    ("salesforce.opportunity", "Salesforce Opportunity Object", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_opportunity.htm", "Salesforce", "Official Salesforce Opportunity context for stage, amount, close date, probability, owner, forecast category, and pipeline records."),
    ("salesforce.campaign_member", "Salesforce CampaignMember Object", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_campaignmember.htm", "Salesforce", "Official Salesforce CampaignMember context for campaign membership, lead/contact linkage, status, response, and attribution-related CRM state."),
    ("salesforce.task", "Salesforce Task Object", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_task.htm", "Salesforce", "Official Salesforce Task context for activities, calls, emails, due dates, status, owners, and relationship to leads/contacts/accounts/opportunities."),
    ("hubspot.contacts", "HubSpot Contacts API Guide", "https://developers.hubspot.com/docs/api-reference/crm-contacts-v3/guide", "HubSpot", "Official HubSpot contact context for contact records, properties, create/update/search, associations, and CRM lifecycle operations."),
    ("hubspot.companies", "HubSpot Companies API Guide", "https://developers.hubspot.com/docs/api-reference/crm-companies-v3/guide", "HubSpot", "Official HubSpot company context for company records, properties, domains, associations, and CRM account data."),
    ("hubspot.deals", "HubSpot Deals API Guide", "https://developers.hubspot.com/docs/api-reference/crm-deals-v3/guide", "HubSpot", "Official HubSpot deal context for deal records, properties, pipelines, stages, associations, and revenue workflows."),
    ("hubspot.associations", "HubSpot Associations API Guide", "https://developers.hubspot.com/docs/api-reference/crm-associations-v4/guide", "HubSpot", "Official HubSpot association context for CRM object relationships, association labels, object links, and relationship management."),
    ("hubspot.owners", "HubSpot Owners API Guide", "https://developers.hubspot.com/docs/api-reference/crm-crm-owners-v3/guide", "HubSpot", "Official HubSpot owner context for CRM users/owners, ownership fields, team membership, and assignment routing."),
    ("hubspot.pipelines", "HubSpot Pipelines API Guide", "https://developers.hubspot.com/docs/api-reference/crm-pipelines-v3/guide", "HubSpot", "Official HubSpot pipeline context for pipelines, stages, display order, metadata, and deal/ticket pipeline configuration."),
    ("pipedrive.leads", "Pipedrive Leads API", "https://developers.pipedrive.com/docs/api/v1/Leads", "Pipedrive", "Official Pipedrive leads context for lead records, title, owner, person, organization, value, expected close date, and lifecycle."),
    ("pipedrive.deals", "Pipedrive Deals API", "https://developers.pipedrive.com/docs/api/v1/Deals", "Pipedrive", "Official Pipedrive deals context for deal records, stages, status, value, activities, participants, owner, and pipeline movement."),
    ("pipedrive.persons", "Pipedrive Persons API", "https://developers.pipedrive.com/docs/api/v1/Persons", "Pipedrive", "Official Pipedrive person context for contact people, emails, phones, owner, organization, and related activities/deals."),
    ("pipedrive.organizations", "Pipedrive Organizations API", "https://developers.pipedrive.com/docs/api/v1/Organizations", "Pipedrive", "Official Pipedrive organization context for company records, owner, address, people, deals, and account data."),
    ("pipedrive.stages", "Pipedrive Stages API", "https://developers.pipedrive.com/docs/api/v1/Stages", "Pipedrive", "Official Pipedrive stage context for pipeline stages, order, probability, rotten flag, and deal-stage semantics."),
    ("pipedrive.activities", "Pipedrive Activities API", "https://developers.pipedrive.com/docs/api/v1/Activities", "Pipedrive", "Official Pipedrive activity context for calls, meetings, tasks, due dates, completion, participants, and activity tracking."),
    ("peopledatalabs.person_enrichment", "People Data Labs Person Enrichment API", "https://docs.peopledatalabs.com/docs/person-enrichment-api", "People Data Labs", "Official People Data Labs context for person enrichment, matching, data fields, confidence, and enrichment workflows."),
    ("peopledatalabs.company_enrichment", "People Data Labs Company Enrichment API", "https://docs.peopledatalabs.com/docs/company-enrichment-api", "People Data Labs", "Official People Data Labs context for company enrichment, domains, firmographics, employee counts, industry, and company matching."),
    ("apollo.people_search", "Apollo People Search API", "https://docs.apollo.io/reference/people-search", "Apollo", "Official Apollo context for people search, search filters, contacts, employment data, pagination, and prospecting workflows."),
    ("apollo.organization_search", "Apollo Organization Search API", "https://docs.apollo.io/reference/organization-search", "Apollo", "Official Apollo context for organization search, company filters, domains, employee counts, industries, and account research."),
    ("outreach.prospects", "Outreach Prospects API", "https://api.outreach.io/api/v2/docs#prospect", "Outreach", "Official Outreach context for prospect records, contact fields, account linkage, owner, sequences, tags, and sales engagement state."),
    ("salesloft.people", "Salesloft People API", "https://developers.salesloft.com/api.html#!/People", "Salesloft", "Official Salesloft context for people records, cadence membership, email/phone fields, CRM IDs, owner, and sales engagement data."),
    ("zoominfo.enrich", "ZoomInfo Enrich API", "https://api-docs.zoominfo.com/#tag/Enrich", "ZoomInfo", "Official ZoomInfo context for contact/company enrichment, match inputs, output fields, and enrichment workflows."),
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
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_sales_revops_pipeline_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_sales_prospecting_crm_or_pipeline_action_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "sales_account_prospect_crm_or_pipeline_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + sales_account_prospect_crm_or_pipeline_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_sales_revops_pipeline_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["send_or_enroll_prospect_without_consent_review", "merge_or_overwrite_crm_record_without_duplicate_receipt", "change_pipeline_stage_or_forecast_without_owner_review"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "sales_account_prospect_crm_or_pipeline_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenEnrichmentHub", "OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenOptimizationHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "sales.account_research_source_packet", "name": "Account Research Source Packet", "cat": "sales_marketing_ops", "score": 50, "sources": ["salesforce.account", "hubspot.companies", "pipedrive.organizations", "peopledatalabs.company_enrichment"], "one": "Collect account research with company identity, domain, firmographics, owner, source URLs, enrichment confidence, CRM match, and review status.", "problem": "Agents need account research receipts before creating or updating target accounts.", "receipts": ["account_ref", "domain", "source_count", "enrichment_confidence", "decision"], "forbidden": ["create_account_without_source_or_domain_evidence", "overwrite_firmographics_without_provenance", "hide_low_confidence_company_match"]},
    {"id": "sales.icp_fit_scoring_packet", "name": "ICP Fit Scoring Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["salesforce.account", "hubspot.companies", "apollo.organization_search"], "one": "Score account ICP fit with industry, size, geography, tech/segment fields, exclusions, scoring rule version, evidence, and owner review.", "problem": "Agents need ICP receipts before prioritizing accounts or routing prospects.", "receipts": ["account_ref", "score", "rule_version", "exclusion_status", "decision"], "forbidden": ["score_account_without_rule_version_or_evidence", "hide_disqualifying_exclusion", "route_from_unreviewed_icp_score"]},
    {"id": "sales.company_firmographic_enrichment_packet", "name": "Company Firmographic Enrichment Packet", "cat": "sales_marketing_ops", "score": 49, "sources": ["peopledatalabs.company_enrichment", "zoominfo.enrich", "hubspot.companies"], "one": "Enrich companies with domain, name, industry, employee count, location, revenue-like fields, source vendor, match confidence, and CRM write plan.", "problem": "Agents need firmographic enrichment receipts before updating account records.", "receipts": ["company_ref", "vendor_ref", "field_count", "match_confidence", "decision"], "forbidden": ["write_enrichment_without_vendor_and_confidence", "overwrite_verified_field_without_policy", "hide_stale_or_conflicting_firmographic_data"]},
    {"id": "sales.contact_enrichment_provenance_packet", "name": "Contact Enrichment Provenance Packet", "cat": "sales_marketing_ops", "score": 49, "sources": ["peopledatalabs.person_enrichment", "apollo.people_search", "salesforce.contact", "hubspot.contacts"], "one": "Enrich contacts with name, title, company, email/phone fields, employment match, source vendor, confidence, timestamp, and restricted-field policy.", "problem": "Agents need person-data provenance before creating contacts or outreach tasks.", "receipts": ["contact_ref", "vendor_ref", "field_count", "confidence", "decision"], "forbidden": ["create_or_update_contact_without_provenance", "write_sensitive_person_data_without_policy", "hide_conflicting_job_or_company_match"]},
    {"id": "sales.email_phone_consent_optout_packet", "name": "Email Phone Consent Optout Packet", "cat": "security_compliance", "score": 50, "sources": ["salesforce.contact", "hubspot.contacts", "outreach.prospects", "salesloft.people"], "one": "Check outreach permission with opt-out fields, consent source, channel, suppression list, region, prior bounce/unsubscribe state, and approval decision.", "problem": "Agents need consent and suppression receipts before external outreach.", "receipts": ["person_ref", "channel", "opt_out_status", "consent_source", "decision"], "forbidden": ["send_or_enroll_without_optout_and_suppression_check", "ignore_region_or_channel_policy", "hide_bounce_or_unsubscribe_history"]},
    {"id": "sales.prospect_list_dedupe_packet", "name": "Prospect List Dedupe Packet", "cat": "data_validation", "score": 49, "sources": ["salesforce.lead", "hubspot.contacts", "pipedrive.persons", "apollo.people_search"], "one": "Deduplicate prospect lists by email, domain, company, person name, CRM IDs, existing lead/contact, owner, suppression, and confidence.", "problem": "Agents need dedupe receipts before importing or sequencing prospects.", "receipts": ["list_ref", "row_count", "duplicate_count", "suppression_count", "decision"], "forbidden": ["import_duplicate_or_suppressed_prospects", "hide_existing_crm_match", "merge_person_records_without_confidence"]},
    {"id": "sales.crm_lead_contact_merge_packet", "name": "CRM Lead Contact Merge Packet", "cat": "context_verification", "score": 49, "sources": ["salesforce.lead", "salesforce.contact", "hubspot.contacts"], "one": "Review lead/contact merge candidates by email, account/company, owner, lifecycle stage, activity history, field conflicts, consent, and merge target.", "problem": "Agents need merge receipts before combining CRM identities.", "receipts": ["merge_candidate_ref", "field_conflict_count", "activity_count", "merge_target_ref", "decision"], "forbidden": ["merge_distinct_people_or_accounts", "drop_consent_or_activity_history", "overwrite_owner_or_lifecycle_without_review"]},
    {"id": "sales.lead_to_account_match_packet", "name": "Lead To Account Match Packet", "cat": "context_verification", "score": 49, "sources": ["salesforce.lead", "salesforce.account", "hubspot.associations", "pipedrive.organizations"], "one": "Match leads to accounts using domain, company name, parent account, region, account owner, open opportunities, duplicates, and match confidence.", "problem": "Agents need account-match receipts before routing leads or converting them.", "receipts": ["lead_ref", "account_ref", "match_confidence", "conflict_status", "decision"], "forbidden": ["convert_or_route_lead_without_account_match_receipt", "ignore_existing_open_opportunity", "hide_conflicting_domain_or_company_name"]},
    {"id": "sales.account_hierarchy_buying_committee_packet", "name": "Account Hierarchy Buying Committee Packet", "cat": "context_verification", "score": 48, "sources": ["salesforce.account", "salesforce.contact", "hubspot.associations", "pipedrive.organizations"], "one": "Map account hierarchies and buying committees with parent/child accounts, contacts, roles, decision makers, influencers, open deals, source evidence, and owner review.", "problem": "Agents need relationship receipts before planning account strategy or routing buying-committee work.", "receipts": ["account_ref", "related_account_count", "contact_role_count", "open_deal_count", "decision"], "forbidden": ["infer_buying_committee_without_source_evidence", "hide_parent_child_account_conflict", "route_strategy_from_unreviewed_contact_roles"]},
    {"id": "sales.owner_assignment_territory_packet", "name": "Owner Assignment Territory Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["hubspot.owners", "salesforce.account", "pipedrive.organizations"], "one": "Assign owners by territory, segment, account tier, workload, named-account list, product line, conflict rules, and override approval.", "problem": "Agents need routing receipts before changing sales ownership.", "receipts": ["record_ref", "owner_ref", "territory_rule_ref", "override_status", "decision"], "forbidden": ["assign_owner_without_territory_or_conflict_rule", "hide_named_account_or_workload_conflict", "override_owner_without_approval"]},
    {"id": "sales.pipeline_stage_policy_packet", "name": "Pipeline Stage Policy Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["salesforce.opportunity", "hubspot.pipelines", "pipedrive.stages"], "one": "Gate opportunity/deal stage changes by current stage, target stage, required fields, exit criteria, close date, amount, next step, and owner review.", "problem": "Agents need stage-policy receipts before mutating pipeline state.", "receipts": ["opportunity_ref", "from_stage", "to_stage", "required_field_status", "decision"], "forbidden": ["move_stage_without_exit_criteria_or_owner", "hide_missing_amount_close_date_or_next_step", "skip_required_fields"]},
    {"id": "sales.stale_opportunity_next_step_packet", "name": "Stale Opportunity Next Step Packet", "cat": "notification_alerting", "score": 48, "sources": ["salesforce.opportunity", "hubspot.deals", "pipedrive.deals", "pipedrive.activities"], "one": "Detect stale opportunities with last activity, missing next step, close date drift, stage age, owner, customer response, and reminder/escalation action.", "problem": "Agents need stale-pipeline receipts before creating follow-up or escalation tasks.", "receipts": ["opportunity_ref", "stage_age_days", "last_activity_at", "next_step_status", "decision"], "forbidden": ["escalate_or_nudge_without_activity_and_stage_context", "hide_close_date_drift", "create_task_for_closed_or_disqualified_deal"]},
    {"id": "sales.pipeline_forecast_receipt_packet", "name": "Pipeline Forecast Receipt Packet", "cat": "finance_accounting", "score": 48, "sources": ["salesforce.opportunity", "hubspot.deals", "pipedrive.deals"], "one": "Prepare forecast receipts with opportunity amount, close date, stage, probability, forecast category, owner, commit status, caveats, and change history.", "problem": "Agents need forecast evidence before changing revenue projections.", "receipts": ["forecast_ref", "opportunity_count", "amount_sum", "confidence", "decision"], "forbidden": ["change_forecast_without_stage_amount_close_date_evidence", "hide_owner_caveat_or_change_history", "compare_forecasts_across_inconsistent_stages"]},
    {"id": "sales.campaign_member_attribution_packet", "name": "Campaign Member Attribution Packet", "cat": "sales_marketing_ops", "score": 48, "sources": ["salesforce.campaign_member", "hubspot.contacts", "hubspot.deals"], "one": "Link campaign responses to leads/contacts/deals with member status, touch date, source, response evidence, duplicate touch policy, and attribution caveat.", "problem": "Agents need attribution receipts before claiming marketing-sourced pipeline.", "receipts": ["campaign_member_ref", "person_ref", "deal_ref", "status", "decision"], "forbidden": ["claim_attribution_without_campaign_member_or_touch_evidence", "double_count_duplicate_touch", "hide_attribution_model_caveat"]},
    {"id": "sales.sales_activity_sync_packet", "name": "Sales Activity Sync Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["salesforce.task", "pipedrive.activities", "hubspot.associations"], "one": "Sync calls/emails/meetings/tasks with activity type, due/completed state, owner, related person/account/deal, source system, idempotency key, and conflict policy.", "problem": "Agents need activity receipts before updating CRM engagement history.", "receipts": ["activity_ref", "activity_type", "related_record_count", "sync_status", "decision"], "forbidden": ["sync_activity_without_related_record_or_idempotency", "overwrite_completed_state_without_policy", "hide_failed_or_duplicate_activity"]},
    {"id": "sales.sequence_enrollment_approval_packet", "name": "Sequence Enrollment Approval Packet", "cat": "human_approval_review", "score": 50, "sources": ["outreach.prospects", "salesloft.people", "salesforce.lead"], "one": "Gate sequence/cadence enrollment with prospect identity, consent/opt-out, list source, ICP fit, message family, owner, send limits, and approver.", "problem": "Agents need approval receipts before enrolling prospects in outbound workflows.", "receipts": ["prospect_ref", "sequence_ref", "opt_out_status", "approver_ref", "decision"], "forbidden": ["enroll_prospect_without_consent_and_source_review", "ignore_send_limits_or_region_policy", "hide_message_family_or_owner"]},
    {"id": "sales.outbound_reply_draft_review_packet", "name": "Outbound Reply Draft Review Packet", "cat": "human_approval_review", "score": 50, "sources": ["salesforce.lead", "hubspot.contacts", "outreach.prospects"], "one": "Review outbound reply drafts with recipient, source context, personalization fields, claims, offer, unsubscribe language, owner, and send approval.", "problem": "Agents need human review before sending external sales communications.", "receipts": ["draft_ref", "recipient_ref", "claim_count", "approver_ref", "decision"], "forbidden": ["send_external_sales_email_without_review", "make_unverified_claim_or_offer", "omit_unsubscribe_or_owner_context"]},
    {"id": "sales.meeting_booking_handoff_packet", "name": "Meeting Booking Handoff Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["salesforce.task", "pipedrive.activities", "hubspot.contacts"], "one": "Prepare meeting handoffs with attendee/contact/account/deal links, agenda, source conversation, qualification summary, calendar task, owner, and next-step receipt.", "problem": "Agents need meeting handoff receipts before creating sales tasks or bookings.", "receipts": ["meeting_ref", "attendee_count", "account_ref", "owner_ref", "decision"], "forbidden": ["book_or_handoff_meeting_without_account_and_owner", "hide_source_conversation_or_qualification_gap", "create_duplicate_calendar_or_task"]},
    {"id": "sales.account_signal_monitor_packet", "name": "Account Signal Monitor Packet", "cat": "search_retrieval", "score": 48, "sources": ["salesforce.account", "hubspot.companies", "apollo.organization_search"], "one": "Monitor account signals with source, event type, account match, recency, relevance, confidence, owner, and suggested action policy.", "problem": "Agents need signal receipts before nudging sales teams or creating tasks.", "receipts": ["signal_ref", "account_ref", "event_type", "confidence", "decision"], "forbidden": ["create_task_from_unverified_or_stale_signal", "hide_account_match_conflict", "act_on_signal_without_owner"]},
    {"id": "sales.buyer_intent_signal_review_packet", "name": "Buyer Intent Signal Review Packet", "cat": "sales_marketing_ops", "score": 48, "sources": ["apollo.organization_search", "hubspot.companies", "salesforce.account"], "one": "Review buyer-intent signals by topic, account, source, recency, scoring method, existing opportunity, suppression, and follow-up recommendation.", "problem": "Agents need intent receipts before prioritizing accounts or outbound activity.", "receipts": ["intent_ref", "account_ref", "topic", "score", "decision"], "forbidden": ["treat_intent_score_as_truth_without_source_and_recency", "ignore_existing_opportunity_or_suppression", "create_outreach_without_owner_review"]},
    {"id": "sales.revops_field_mapping_packet", "name": "RevOps Field Mapping Packet", "cat": "data_validation", "score": 49, "sources": ["salesforce.lead", "hubspot.contacts", "pipedrive.persons"], "one": "Map CRM fields across systems with source field, destination field, type, transform, null handling, owner, conflict policy, and test record evidence.", "problem": "Agents need field mapping receipts before syncing CRM data.", "receipts": ["mapping_ref", "source_system", "destination_system", "field_count", "decision"], "forbidden": ["sync_crm_fields_without_mapping_and_null_policy", "overwrite_field_with_type_mismatch", "hide_transform_or_conflict_behavior"]},
    {"id": "sales.crm_required_field_completeness_packet", "name": "CRM Required Field Completeness Packet", "cat": "data_validation", "score": 48, "sources": ["salesforce.opportunity", "hubspot.deals", "pipedrive.deals"], "one": "Check required CRM fields by object, pipeline/stage, owner, amount, close date, source, next step, associations, and remediation task.", "problem": "Agents need completeness receipts before forecasting, routing, or reporting pipeline.", "receipts": ["record_ref", "object_type", "missing_field_count", "remediation_status", "decision"], "forbidden": ["forecast_or_route_incomplete_crm_record", "hide_missing_required_field", "auto_fill_required_fields_without_source"]},
    {"id": "sales.territory_conflict_resolution_packet", "name": "Territory Conflict Resolution Packet", "cat": "human_approval_review", "score": 48, "sources": ["hubspot.owners", "salesforce.account", "pipedrive.organizations"], "one": "Resolve territory conflicts with competing owners, account hierarchy, region, named-account rules, source records, proposed owner, and approver.", "problem": "Agents need conflict receipts before changing disputed ownership.", "receipts": ["account_ref", "current_owner_count", "proposed_owner_ref", "approver_ref", "decision"], "forbidden": ["reassign_disputed_account_without_approval", "hide_account_hierarchy_or_named_account_rule", "drop_current_owner_context"]},
    {"id": "sales.proposal_quote_handoff_packet", "name": "Proposal Quote Handoff Packet", "cat": "sales_marketing_ops", "score": 47, "sources": ["salesforce.opportunity", "hubspot.deals", "pipedrive.deals"], "one": "Prepare proposal/quote handoffs with opportunity, products/scope, pricing assumptions, approvals, customer requirements, legal/procurement notes, and next action.", "problem": "Agents need handoff receipts before sales-to-finance/legal proposal work.", "receipts": ["opportunity_ref", "scope_hash", "approval_status", "next_action_ref", "decision"], "forbidden": ["send_or_request_quote_without_scope_and_approval", "hide_pricing_or_legal_assumption", "handoff_wrong_opportunity_or_customer"]},
    {"id": "sales.pipeline_quality_scorecard_packet", "name": "Pipeline Quality Scorecard Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["salesforce.opportunity", "hubspot.deals", "pipedrive.deals", "pipedrive.stages"], "one": "Score pipeline quality by stage hygiene, close-date realism, amount confidence, next step, activity recency, owner, forecast category, and exception notes.", "problem": "Agents need pipeline QA receipts before coaching, cleanup, or forecast actions.", "receipts": ["pipeline_ref", "deal_count", "score", "exception_count", "decision"], "forbidden": ["rank_or_clean_pipeline_without_scorecard_evidence", "hide_stage_or_close_date_exceptions", "use_score_for_punitive_action_without_review"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "prospect or contact imported, enriched, sequenced, emailed, called, or assigned without provenance, opt-out/suppression, region/channel policy, owner, and approval receipts", "url": URLS["salesforce.lead"], "reason": "Outbound and prospecting workflows can create privacy, compliance, and customer-trust risk.", "risk": "privacy", "safe_alternative": "Use contact enrichment provenance, consent/opt-out, prospect dedupe, sequence approval, and reply review packets."},
    {"item": "CRM account, lead, contact, company, person, or organization merged or overwritten without duplicate evidence, field conflict review, ownership, activity history, and rollback plan", "url": URLS["hubspot.contacts"], "reason": "CRM identity mistakes corrupt downstream ownership, attribution, support, and revenue reporting.", "risk": "destructive", "safe_alternative": "Use prospect dedupe, lead/contact merge, lead-to-account matching, and field mapping packets."},
    {"item": "opportunity/deal stage, owner, close date, amount, probability, forecast category, or pipeline quality score changed without required fields, exit criteria, activity evidence, and owner review", "url": URLS["salesforce.opportunity"], "reason": "Pipeline mutations affect revenue forecasts and sales-team accountability.", "risk": "unsafe", "safe_alternative": "Use stage policy, stale opportunity, forecast, required-field completeness, and pipeline quality scorecard packets."},
    {"item": "campaign attribution, buyer-intent score, account signal, or ICP score used as truth without source recency, scoring rule, duplicate-touch policy, suppression, and caveat receipts", "url": URLS["salesforce.campaign_member"], "reason": "Go-to-market signals are probabilistic and can create bad prioritization if overtrusted.", "risk": "unsafe", "safe_alternative": "Use ICP fit scoring, campaign attribution, account signal, and buyer intent review packets."},
    {"item": "proposal, quote, territory reassignment, account routing, or meeting handoff initiated automatically without account/opportunity scope, owner, approvals, and conflict evidence", "url": URLS["hubspot.owners"], "reason": "Sales workflow handoffs create commitments and ownership changes that need accountable review.", "risk": "unsafe", "safe_alternative": "Use owner assignment, territory conflict resolution, meeting booking handoff, and proposal quote handoff packets."},
]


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
    marker = "## Batch 59 - Sales operations, revenue operations, account research, prospecting, enrichment, CRM hygiene, and pipeline workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for Salesforce lead/contact/account/opportunity/campaign/task objects, HubSpot contacts/companies/deals/associations/owners/pipelines, Pipedrive leads/deals/persons/organizations/stages/activities, People Data Labs and ZoomInfo enrichment, Apollo account/person search, Outreach prospects, and Salesloft people workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["account research workflow", "CRM hygiene workflow", "pipeline stage policy workflow", "outbound sequence approval workflow", "forecast quality workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["account enrichment receipt endpoint", "prospect dedupe endpoint", "CRM required field checker endpoint", "pipeline stale deal alert endpoint", "sequence approval webhook"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["CRM enrichment sync worker", "prospect list dedupe worker", "pipeline quality scorecard worker", "account signal monitor worker", "campaign attribution reconciliation worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["account research summarizer", "ICP fit explainer", "outbound draft reviewer", "pipeline exception summarizer", "CRM merge conflict reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["account research MCP tool", "prospect dedupe MCP tool", "CRM field completeness MCP tool", "pipeline quality MCP tool", "sequence approval MCP tool"])
    write_json(ROOT / "catalog" / "sales-revops-pipeline-patterns.json", {"schema": "common-capability-actions.sales_revops_pipeline_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "sales-revops-pipeline-worker-actions.md").write_text(f"""# Sales Operations, Revenue Operations, Account Research, Prospecting, Enrichment, CRM Hygiene, And Pipeline Worker Actions

Batch completed: `{NOW}`

This slice adds account research, ICP scoring, company/contact enrichment,
consent and suppression checks, prospect dedupe, lead/contact merges,
lead-to-account matching, owner/territory routing, stage policy, stale
opportunities, forecasts, campaign attribution, activity sync, sequence
approval, outbound reply review, meeting handoffs, account and intent signals,
field mapping, required-field completeness, territory conflicts, proposal/quote
handoffs, and pipeline quality scorecards.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Sales automation should treat prospecting and enrichment as governed external
  contact workflows with provenance, opt-out, suppression, and owner receipts.
- CRM hygiene needs merge, association, field mapping, required-field, and
  duplicate evidence before agents update records.
- Pipeline and forecast workflows need stage policy, owner review, next-step
  evidence, and change-history receipts.
- Account and intent signals are probabilistic; they need source, recency,
  scoring-rule, suppression, and caveat receipts before action.

## Honest Gaps

- No package was installed and no Salesforce, HubSpot, Pipedrive, People Data
  Labs, Apollo, Outreach, Salesloft, ZoomInfo, cloud resource, paid API, secret,
  browser, container, or production sales/revenue system was executed or called
  by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local sales or RevOps integration is configured
  or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "sales-revops-pipeline.md"
    marker = "## Batch 59 Expansion"
    text = path.read_text() if path.exists() else "# Sales Operations / Revenue Operations / Prospecting / CRM Hygiene / Pipeline Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Account and prospect research: account manifests, ICP fit, firmographic and
  contact enrichment, provenance, consent, suppression, and dedupe.
- CRM hygiene: lead/contact merges, lead-to-account matching, associations,
  owner/territory assignment, field mappings, and required-field completeness.
- Pipeline operations: stage policy, stale opportunity detection, forecasts,
  campaign attribution, activity sync, proposals, and quality scorecards.
- Outbound controls: sequence enrollment approval, draft reply review, meeting
  handoffs, account signals, buyer intent, and revenue caveats.

Representative Batch 59 action IDs:

{action_ids}

Primary Batch 59 report:

```text
/home/username/code_projects/common-capability-actions/reports/sales-revops-pipeline-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: fifty-nine bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 59 added sales operations, revenue operations, account research,
prospecting, enrichment, CRM hygiene, and pipeline workflow actions. High-fit
additions include account research, ICP fit, firmographic enrichment, contact
enrichment provenance, consent/opt-out checks, prospect dedupe, CRM merge,
lead-to-account matching, owner/territory assignment, stage policy, stale
opportunity detection, forecasts, campaign attribution, activity sync, sequence
approval, outbound reply review, meeting handoffs, account and intent signals,
field mappings, required-field completeness, territory conflicts, proposal
handoffs, and pipeline quality scorecards.

Strategic finding:

Teleon should treat go-to-market automation as customer-impacting governed work.
Prospecting, enrichment, CRM mutation, ownership, outbound messaging, pipeline
movement, and forecasts require source-backed receipts, consent/suppression
checks, owner review, and policy gates before agents act.

No packages were installed. No Salesforce, HubSpot, Pipedrive, People Data Labs,
Apollo, Outreach, Salesloft, ZoomInfo, cloud resource, paid API, secret,
browser, container, or production sales/revenue system was used by this batch.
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
        "capability_action_count": len(actions),
        "source_count": source_count,
        "quarantine_count": quarantine_count,
        "quarantine_items": quarantine_count,
        "next_slice": NEXT_SLICE,
    })
    focus = [
        "Salesforce, HubSpot, and Pipedrive docs for CRM lead/contact/account/opportunity/deal/person/company/activity/pipeline objects and sales lifecycle workflows",
        "People Data Labs, Apollo, ZoomInfo, Outreach, and Salesloft docs for prospecting, enrichment, account search, engagement, cadence/sequence, and contact provenance workflows",
        "CRM hygiene and RevOps workflows covering dedupe, owner assignment, field mappings, campaign attribution, forecasting, required-field completeness, and pipeline quality receipts",
    ]
    state["batch_59"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/sales-revops-pipeline-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_59"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 59 - Sales operations, revenue operations, account research, prospecting, enrichment, CRM hygiene, and pipeline workflows"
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
- Added `catalog/sales-revops-pipeline-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/sales-revops-pipeline-worker-actions.md`.
- Added `use-cases/sales-revops-pipeline.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Prospecting needs provenance, consent, opt-out, suppression, owner, and
  approval receipts before external outreach.
- CRM hygiene depends on duplicate, merge, association, field mapping, owner,
  activity-history, and rollback evidence.
- Pipeline actions need stage criteria, required fields, activity recency,
  owner review, forecast caveats, and change history.
- Intent, ICP, attribution, and account signals should remain evidence, not
  automatic truth or automatic permission to contact.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No sales/revenue platform, enrichment provider, cloud resource, paid API,
  secret, browser, container, or production CRM system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 59" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 59

Completed sales operations, revenue operations, account research, prospecting,
enrichment, CRM hygiene, and pipeline workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/sales-revops-pipeline-worker-actions.md
```

New high-fit sales/revops candidates:

- `sales.account_research_source_packet`
- `sales.contact_enrichment_provenance_packet`
- `sales.email_phone_consent_optout_packet`
- `sales.prospect_list_dedupe_packet`
- `sales.lead_to_account_match_packet`
- `sales.pipeline_stage_policy_packet`
- `sales.sequence_enrollment_approval_packet`
- `sales.outbound_reply_draft_review_packet`
- `sales.revops_field_mapping_packet`
- `sales.pipeline_quality_scorecard_packet`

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
    write_actions(actions)

    source_added = update_sources()
    quarantine_added = update_quarantine()
    update_pattern_files()
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()
    write_use_case_page()

    source_registry = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    quarantine = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    source_count = len(source_registry.get("sources", []))
    quarantine_count = len(quarantine.get("items", []))
    update_state(actions, quarantine_count, source_count)
    write_executive_summary(actions, quarantine_count, source_count)

    print(json.dumps({
        "batch": BATCH,
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": source_added,
        "new_quarantine": quarantine_added,
    }, indent=2))


if __name__ == "__main__":
    main()
