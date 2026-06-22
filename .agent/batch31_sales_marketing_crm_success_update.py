#!/usr/bin/env python3
"""Append Batch 31 sales, marketing, CRM, growth, success, and revops actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T02:24:11Z"
BATCH = 31
SLICE = "sales, marketing, CRM, growth, customer-success, and revenue-operations worker actions"
NEXT_SLICE = "HR, recruiting, payroll, workforce, learning, and people-ops worker actions"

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
    ("salesforce.lead", "Salesforce Lead Object", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_lead.htm", "Salesforce", "Lead object fields and CRM lead lifecycle reference."),
    ("salesforce.opportunity", "Salesforce Opportunity Object", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_opportunity.htm", "Salesforce", "Opportunity object fields for pipeline, stage, amount, probability, and close date workflows."),
    ("salesforce.campaignmember", "Salesforce CampaignMember Object", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_campaignmember.htm", "Salesforce", "Campaign membership relationships for campaign attribution and audience operations."),
    ("salesforce.task", "Salesforce Task Object", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_task.htm", "Salesforce", "CRM activity and task object reference."),
    ("salesforce.opportunity_contact_role", "Salesforce OpportunityContactRole Object", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_opportunitycontactrole.htm", "Salesforce", "Opportunity-to-contact role mapping reference."),
    ("salesforce.duplicate_management", "Salesforce Duplicate Management", "https://help.salesforce.com/s/articleView?id=sf.managing_duplicates_overview.htm&type=5", "Salesforce", "Duplicate management concepts for CRM record review."),
    ("hubspot.contacts", "HubSpot CRM Contacts", "https://developers.hubspot.com/docs/api-reference/crm-contacts-v3/guide", "HubSpot", "HubSpot CRM contacts guide."),
    ("hubspot.companies", "HubSpot CRM Companies", "https://developers.hubspot.com/docs/api-reference/crm-companies-v3/guide", "HubSpot", "HubSpot CRM companies guide."),
    ("hubspot.deals", "HubSpot CRM Deals", "https://developers.hubspot.com/docs/api-reference/crm-deals-v3/guide", "HubSpot", "HubSpot CRM deals guide."),
    ("hubspot.associations", "HubSpot CRM Associations", "https://developers.hubspot.com/docs/api-reference/crm-associations-v4/guide", "HubSpot", "HubSpot CRM association guide for contacts, companies, deals, and tickets."),
    ("hubspot.owners", "HubSpot CRM Owners", "https://developers.hubspot.com/docs/api-reference/crm-owners-v3/guide", "HubSpot", "HubSpot owner assignment guide."),
    ("hubspot.marketing_events", "HubSpot Marketing Events", "https://developers.hubspot.com/docs/api-reference/marketing-marketing-events-v3/guide", "HubSpot", "Marketing event ingestion and attribution guide."),
    ("mailchimp.members", "Mailchimp Marketing API List Members", "https://mailchimp.com/developer/marketing/api/list-members/", "Mailchimp", "Audience member, subscription, tag, and list member API reference."),
    ("mailchimp.campaigns", "Mailchimp Marketing API Campaigns", "https://mailchimp.com/developer/marketing/api/campaigns/", "Mailchimp", "Campaign create, content, checklist, test, schedule, and send API reference."),
    ("braze.send_messages", "Braze Send Messages API", "https://www.braze.com/docs/api/endpoints/messaging/send_messages/post_send_messages", "Braze", "API-triggered message send endpoint documentation."),
    ("braze.users_track", "Braze User Track API", "https://www.braze.com/docs/api/endpoints/user_data/post_user_track", "Braze", "User attributes, events, and purchase track endpoint documentation."),
    ("google_ads.conversions", "Google Ads API Conversions", "https://developers.google.com/google-ads/api/docs/conversions/overview", "Google", "Google Ads conversion management overview."),
    ("google_ads.customer_match", "Google Ads API Customer Match", "https://developers.google.com/google-ads/api/docs/remarketing/audience-segments/customer-match/get-started", "Google", "Customer Match requirements and upload workflow documentation."),
    ("zendesk.tickets", "Zendesk Tickets API", "https://developer.zendesk.com/api-reference/ticketing/tickets/tickets/", "Zendesk", "Ticket object and ticketing API reference."),
    ("zendesk.webhooks", "Zendesk Webhooks", "https://developer.zendesk.com/documentation/webhooks/", "Zendesk", "Webhook event delivery documentation."),
    ("intercom.conversations", "Intercom Conversations API", "https://developers.intercom.com/docs/references/rest-api/api.intercom.io/conversations/conversation/", "Intercom", "Conversation object and customer communication reference."),
    ("intercom.webhooks", "Intercom Webhooks", "https://developers.intercom.com/docs/references/rest-api/webhooks/webhook-models/", "Intercom", "Webhook model documentation for customer conversation events."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for i in range(max(0, 50 - total)):
        values[-1 - i] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
    ]


def src(*ids: str) -> list[str]:
    return [URLS[i] for i in ids]


def action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    receipts = list(spec.get("receipts", ["record_hash", "source_count", "decision"]))
    return {
        "action_id": action_id,
        "display_name": str(spec["name"]),
        "category": str(spec["cat"]),
        "one_liner": str(spec["one"]),
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "durable_workflow"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["MCP tool", "HTTP API", "CLI", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_gtm_customer_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_external_send_crm_mutation_or_low_confidence_signal_to_human_review")),
        "success_criteria": list(spec.get("success", [f"{receipts[0]}_recorded", "source_handles_recorded", "decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + object_ref + policy_version + window")),
        "retry_strategy": "retry_read_only_or_draft_step_with_same_scope_and_policy_hash",
        "dlq_strategy": "dead_letter_policy_blocked_unverifiable_or_external_send_after_retry_budget",
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", False)),
            "forbidden": list(spec.get("forbidden", ["send_external_message_without_approval", "mutate_crm_without_receipt", "ignore_consent_or_suppression"])),
        },
        "receipt_fields": receipts,
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenReconciliationHub", "OpenVerificationHub", "OpenReviewHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "crm.lead_source_attribution_receipt", "name": "CRM Lead Source Attribution Receipt", "cat": "sales_marketing_ops", "score": 49, "sources": ["salesforce.lead", "hubspot.contacts", "hubspot.marketing_events"], "one": "Normalize lead source, campaign, form, referrer, UTM, first-touch, last-touch, and evidence handles into a CRM attribution receipt.", "problem": "Agents need attribution evidence before ranking, routing, or summarizing leads.", "receipts": ["lead_hash", "source_type", "campaign_ref", "utm_hash", "decision"], "forbidden": ["invent_lead_source", "overwrite_manual_attribution_without_review", "drop_utm_or_form_evidence"], "idem": "lead_hash + attribution_policy_version + event_window"},
    {"id": "crm.account_contact_role_map_receipt", "name": "CRM Account Contact Role Map Receipt", "cat": "sales_marketing_ops", "score": 48, "sources": ["salesforce.opportunity_contact_role", "hubspot.associations", "hubspot.companies"], "one": "Map contacts, companies, opportunities, buying roles, influence, primary flags, and missing relationship gaps with review receipts.", "problem": "Agents need source-backed relationship graphs before sales strategy or account plans.", "receipts": ["account_hash", "contact_count", "role_count", "gap_count", "decision"], "forbidden": ["invent_buyer_role", "merge_relationships_without_review", "hide_missing_primary_contact"]},
    {"id": "crm.opportunity_stage_change_approval_gate", "name": "CRM Opportunity Stage Change Approval Gate", "cat": "human_approval_review", "score": 50, "sources": ["salesforce.opportunity", "hubspot.deals"], "one": "Gate opportunity stage changes by current stage, target stage, amount, probability, close date, exit criteria, evidence, and approver decision.", "problem": "Agents must not alter pipeline state without explicit stage evidence.", "receipts": ["opportunity_hash", "old_stage", "new_stage", "exit_criteria_status", "decision"], "forbidden": ["advance_stage_without_exit_criteria", "change_amount_or_close_date_without_receipt", "hide_forecast_impact"], "runtimes": ["durable_workflow", "queue_worker", "cloud_function", "human_review"]},
    {"id": "crm.pipeline_forecast_snapshot", "name": "CRM Pipeline Forecast Snapshot", "cat": "context_freshness", "score": 49, "sources": ["salesforce.opportunity", "hubspot.deals"], "one": "Snapshot pipeline by stage, owner, amount, probability, close date, forecast category, stale deals, pushed deals, and definition version.", "problem": "Agents need fresh pipeline context before forecasting or prioritizing revenue work.", "receipts": ["forecast_window", "deal_count", "pipeline_amount", "stale_count", "freshness_status"], "forbidden": ["present_forecast_as_certain", "ignore_stale_deals", "hide_definition_version"], "runtimes": ["cron_worker", "queue_worker", "cloud_function", "local_function"]},
    {"id": "crm.quote_to_contract_handoff_packet", "name": "CRM Quote To Contract Handoff Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["salesforce.opportunity", "hubspot.deals", "salesforce.task"], "one": "Prepare quote-to-contract handoff evidence with opportunity, quote terms, products, discounts, approvers, legal status, e-signature state, and next owner.", "problem": "Agents need a governed sales-to-legal handoff rather than freeform contract requests.", "receipts": ["opportunity_hash", "quote_hash", "discount_status", "legal_route", "decision"], "forbidden": ["send_contract_terms_without_approval", "hide_discount_exception", "skip_legal_review"]},
    {"id": "crm.activity_meeting_sync_receipt", "name": "CRM Activity Meeting Sync Receipt", "cat": "data_ingestion", "score": 47, "sources": ["salesforce.task", "hubspot.contacts", "hubspot.deals"], "one": "Sync meeting, call, task, and email activity into CRM records with participants, owner, related objects, timestamp, summary hash, and privacy flags.", "problem": "Agents need CRM activity receipts without overexposing full conversation context.", "receipts": ["activity_hash", "participant_count", "owner_ref", "related_object_count", "privacy_status"], "forbidden": ["store_unredacted_private_conversation", "attach_activity_to_wrong_account", "create_duplicate_activity"], "runtimes": ["queue_worker", "cloud_function", "local_function", "human_review"]},
    {"id": "crm.owner_territory_assignment_check", "name": "CRM Owner Territory Assignment Check", "cat": "sales_marketing_ops", "score": 48, "sources": ["hubspot.owners", "salesforce.lead", "salesforce.opportunity"], "one": "Check lead, account, deal, and ticket ownership against territory, segment, capacity, round-robin, exception, and escalation policy.", "problem": "Agents need routing receipts before assigning prospects or customers to owners.", "receipts": ["record_hash", "owner_ref", "territory", "assignment_reason", "decision"], "forbidden": ["reassign_owner_without_policy", "ignore_capacity_or_exception", "hide_assignment_reason"]},
    {"id": "crm.record_merge_candidate_review", "name": "CRM Record Merge Candidate Review", "cat": "human_approval_review", "score": 50, "sources": ["salesforce.duplicate_management", "hubspot.contacts", "hubspot.companies"], "one": "Review duplicate lead, contact, company, or deal records with match keys, conflicting fields, ownership, related objects, survivor proposal, and approval state.", "problem": "Agents need safe duplicate review before destructive CRM merge operations.", "receipts": ["candidate_hash", "match_count", "conflict_count", "survivor_ref", "decision"], "forbidden": ["merge_records_without_approval", "drop_related_objects", "overwrite_conflicting_field_without_review"]},
    {"id": "revops.lead_to_account_matching_review", "name": "Lead To Account Matching Review", "cat": "sales_marketing_ops", "score": 49, "sources": ["salesforce.lead", "hubspot.companies", "hubspot.associations"], "one": "Match inbound leads to existing accounts with domain, email, company name, region, subsidiary, confidence, conflict state, and review decision.", "problem": "Agents need account matching evidence before routing, enrichment, or account-based workflows.", "receipts": ["lead_hash", "account_candidate_count", "match_confidence", "conflict_count", "decision"], "forbidden": ["create_duplicate_account_without_preflight", "attach_lead_to_low_confidence_account", "hide_subsidiary_conflict"]},
    {"id": "revops.routing_assignment_sla_receipt", "name": "Routing Assignment SLA Receipt", "cat": "workflow_orchestration", "score": 49, "sources": ["salesforce.lead", "hubspot.owners", "zendesk.tickets"], "one": "Route leads, tickets, or success requests with source, priority, segment, owner, SLA clock, acceptance state, reassignment state, and breach risk.", "problem": "Agents need assignment and SLA receipts before claiming work was routed.", "receipts": ["item_hash", "priority", "owner_ref", "sla_due_at", "status"], "forbidden": ["route_without_owner_policy", "hide_sla_breach", "drop_reassignment_history"], "runtimes": ["durable_workflow", "queue_worker", "cloud_function", "cron_worker"]},
    {"id": "revops.territory_quota_coverage_check", "name": "Territory Quota Coverage Check", "cat": "context_verification", "score": 47, "sources": ["salesforce.opportunity", "hubspot.owners"], "one": "Check territory coverage by owner, segment, pipeline, quota, open opportunities, capacity, assignment gaps, and exception status.", "problem": "Agents need coverage evidence before suggesting territory, quota, or routing changes.", "receipts": ["territory", "owner_count", "pipeline_amount", "quota_amount", "gap_count"], "forbidden": ["change_quota_without_approval", "ignore_owner_capacity", "present_stale_coverage_as_current"]},
    {"id": "marketing.campaign_send_checklist_gate", "name": "Marketing Campaign Send Checklist Gate", "cat": "human_approval_review", "score": 50, "sources": ["mailchimp.campaigns", "braze.send_messages"], "one": "Gate campaign sends by audience, content, links, personalization, suppression list, frequency cap, test send, checklist result, and approval decision.", "problem": "Agents must not send customer-facing campaigns without preflight evidence.", "receipts": ["campaign_hash", "audience_hash", "checklist_status", "test_send_status", "decision"], "forbidden": ["send_campaign_without_approval", "ignore_send_checklist_error", "skip_suppression_or_frequency_cap"], "runtimes": ["durable_workflow", "queue_worker", "human_review", "cloud_function"]},
    {"id": "marketing.audience_consent_suppression_sync", "name": "Audience Consent Suppression Sync", "cat": "security_compliance", "score": 50, "sources": ["mailchimp.members", "braze.users_track", "google_ads.customer_match"], "one": "Sync audience membership with consent, unsubscribe, suppression, opt-out, do-not-contact, region, destination policy, and diff receipts.", "problem": "Agents need a privacy gate before exporting or activating customer audiences.", "receipts": ["audience_hash", "destination", "consent_filtered_count", "suppressed_count", "decision"], "forbidden": ["export_without_consent_filter", "ignore_unsubscribe_or_suppression", "sync_sensitive_segment_to_unapproved_destination"], "runtimes": ["queue_worker", "cloud_function", "k8s_job", "human_review"]},
    {"id": "marketing.lifecycle_journey_trigger_receipt", "name": "Marketing Lifecycle Journey Trigger Receipt", "cat": "workflow_orchestration", "score": 48, "sources": ["mailchimp.members", "braze.users_track", "braze.send_messages"], "one": "Trigger lifecycle journeys from product, CRM, or support events with eligibility, consent, event freshness, cooldown, variant, and destination receipt.", "problem": "Agents need deterministic journey-entry receipts instead of re-deciding lifecycle messaging in prompts.", "receipts": ["user_hash", "event_type", "journey_ref", "eligibility_status", "decision"], "forbidden": ["trigger_journey_without_consent", "ignore_cooldown_or_frequency", "send_sensitive_event_without_policy"]},
    {"id": "marketing.email_bounce_unsubscribe_reconcile", "name": "Email Bounce Unsubscribe Reconcile", "cat": "data_validation", "score": 49, "sources": ["mailchimp.members", "braze.users_track"], "one": "Reconcile bounce, unsubscribe, complaint, suppression, and subscription status across marketing, CRM, support, and data warehouse systems.", "problem": "Agents need suppression truth before recommending or sending messages.", "receipts": ["email_hash", "system_count", "status", "conflict_count", "decision"], "forbidden": ["resubscribe_without_evidence", "send_to_suppressed_contact", "hide_complaint_or_hard_bounce"], "runtimes": ["cron_worker", "queue_worker", "cloud_function", "local_function"]},
    {"id": "marketing.ad_conversion_upload_health_check", "name": "Ad Conversion Upload Health Check", "cat": "context_freshness", "score": 48, "sources": ["google_ads.conversions"], "one": "Check offline or enhanced conversion upload health with conversion action, source event, match keys, upload status, errors, lag, and retry route.", "problem": "Agents need ad measurement health receipts before optimizing campaign spend.", "receipts": ["conversion_action", "event_count", "error_count", "lag_minutes", "status"], "forbidden": ["upload_conversion_without_source_event", "ignore_user_data_policy", "hide_failed_uploads"], "runtimes": ["cron_worker", "queue_worker", "cloud_function", "k8s_job"]},
    {"id": "marketing.customer_match_audience_policy_gate", "name": "Customer Match Audience Policy Gate", "cat": "security_compliance", "score": 50, "sources": ["google_ads.customer_match", "mailchimp.members"], "one": "Gate Customer Match or matched-audience uploads by hashed identifiers, consent, membership duration, user-data policy, destination account, and reviewer decision.", "problem": "Agents need strong governance before using customer identifiers in advertising systems.", "receipts": ["audience_hash", "hashed_identifier_count", "policy_status", "destination_account", "decision"], "forbidden": ["upload_unhashed_identifier", "skip_consent_or_customer_match_policy", "reuse_audience_outside_allowed_purpose"], "runtimes": ["durable_workflow", "queue_worker", "human_review", "cloud_function"]},
    {"id": "marketing.utm_campaign_attribution_snapshot", "name": "UTM Campaign Attribution Snapshot", "cat": "context_verification", "score": 47, "sources": ["hubspot.marketing_events", "google_ads.conversions", "salesforce.campaignmember"], "one": "Snapshot UTM, campaign member, marketing event, conversion, lead, and opportunity attribution links with source freshness and gap counts.", "problem": "Agents need attribution lineage before drawing ROI conclusions.", "receipts": ["campaign_ref", "event_count", "conversion_count", "gap_count", "freshness_status"], "forbidden": ["claim_roi_without_attribution_lineage", "ignore_utm_conflict", "drop_unattributed_event_gap"]},
    {"id": "marketing.content_approval_publish_packet", "name": "Marketing Content Approval Publish Packet", "cat": "human_approval_review", "score": 48, "sources": ["mailchimp.campaigns", "braze.send_messages"], "one": "Prepare content approval packets with draft, audience, links, brand checks, legal/compliance status, scheduled time, rollback, and final publish decision.", "problem": "Agents need publication evidence before external campaign or content release.", "receipts": ["content_hash", "channel", "brand_check_status", "approval_status", "decision"], "forbidden": ["publish_without_brand_or_legal_review", "hide_link_or_claim_change", "skip_rollback_plan"]},
    {"id": "growth.referral_reward_fraud_review", "name": "Referral Reward Fraud Review", "cat": "security_compliance", "score": 47, "sources": ["hubspot.contacts", "salesforce.lead"], "one": "Review referral rewards with referrer, referee, account age, conversion event, duplicate signals, abuse rules, payout eligibility, and decision receipt.", "problem": "Agents need anti-abuse checks before granting growth incentives.", "receipts": ["referral_hash", "referrer_hash", "conversion_event", "risk_score", "decision"], "forbidden": ["approve_reward_without_conversion_evidence", "ignore_self_referral_or_duplicate", "send_payout_without_review"]},
    {"id": "growth.free_trial_activation_nudge_gate", "name": "Free Trial Activation Nudge Gate", "cat": "sales_marketing_ops", "score": 47, "sources": ["braze.users_track", "braze.send_messages", "hubspot.contacts"], "one": "Gate activation nudges by product event, trial age, owner, consent, lifecycle state, cooldown, experiment, and message draft receipt.", "problem": "Agents need lifecycle and consent checks before sending activation prompts.", "receipts": ["user_hash", "trial_day", "activation_gap", "cooldown_status", "decision"], "forbidden": ["message_without_consent", "ignore_trial_state_or_cooldown", "send_sensitive_personalized_claim_without_evidence"]},
    {"id": "success.customer_health_score_snapshot", "name": "Customer Health Score Snapshot", "cat": "customer_support", "score": 49, "sources": ["hubspot.companies", "zendesk.tickets", "intercom.conversations"], "one": "Snapshot customer health from usage, support load, sentiment, onboarding, renewal, billing, champion, risk, and definition-version evidence.", "problem": "Agents need source-backed account health before creating success plans.", "receipts": ["account_hash", "health_score", "risk_count", "source_count", "definition_version"], "forbidden": ["present_health_score_without_definition", "ignore_stale_or_missing_usage", "hide_support_risk"]},
    {"id": "success.renewal_risk_packet", "name": "Renewal Risk Packet", "cat": "customer_support", "score": 49, "sources": ["hubspot.deals", "zendesk.tickets", "intercom.conversations"], "one": "Prepare renewal risk evidence with contract date, usage, support history, stakeholder changes, open blockers, sentiment, owner, and mitigation plan.", "problem": "Agents need renewal evidence before escalating or recommending commercial actions.", "receipts": ["account_hash", "renewal_date", "risk_level", "blocker_count", "decision"], "forbidden": ["claim_churn_risk_without_sources", "ignore_open_support_blocker", "send_commercial_offer_without_approval"]},
    {"id": "success.expansion_opportunity_signal_pack", "name": "Expansion Opportunity Signal Pack", "cat": "sales_marketing_ops", "score": 48, "sources": ["hubspot.deals", "hubspot.companies", "salesforce.opportunity"], "one": "Package expansion signals from usage, seats, feature adoption, support asks, stakeholder fit, product tier, account plan, and next-best-action review.", "problem": "Agents need structured expansion evidence before opening or routing upsell opportunities.", "receipts": ["account_hash", "signal_count", "fit_score", "owner_ref", "decision"], "forbidden": ["open_upsell_without_signal_evidence", "ignore_customer_success_risk", "route_outreach_without_approval"]},
    {"id": "success.qbr_account_summary_packet", "name": "QBR Account Summary Packet", "cat": "customer_support", "score": 48, "sources": ["hubspot.companies", "zendesk.tickets", "intercom.conversations"], "one": "Assemble QBR account packets with goals, usage, outcomes, tickets, blockers, roadmap asks, adoption gaps, renewal context, and source receipts.", "problem": "Agents need reusable account-summary packs instead of regenerating QBR context from scratch.", "receipts": ["account_hash", "source_count", "usage_window", "open_blocker_count", "summary_hash"], "forbidden": ["include_private_notes_without_scope", "invent_customer_goal_or_outcome", "drop_unresolved_blocker"]},
]

ACTIONS = [action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "CRM stage, owner, territory, merge, or relationship mutation executed without source record, diff, owner approval, idempotency key, and audit receipt", "url": URLS["salesforce.opportunity"], "reason": "CRM mutations affect pipeline, attribution, commissions, routing, customer ownership, and forecast truth.", "risk": "destructive", "safe_alternative": "Use CRM stage, owner, territory, association, and merge review gates with source receipts and human approval."},
    {"item": "External campaign, journey, ad audience, or Customer Match upload executed without consent, suppression, frequency, destination, and policy receipts", "url": URLS["google_ads.customer_match"], "reason": "Marketing activation can contact or target people without valid consent or policy coverage.", "risk": "privacy", "safe_alternative": "Use audience consent/suppression sync, campaign send checklist, lifecycle trigger, and Customer Match policy gates."},
    {"item": "Lead, contact, or account enrichment and matching performed from private or unscoped personal data without evidence, opt-out, dedupe, and review", "url": URLS["hubspot.contacts"], "reason": "GTM enrichment can expose personal data and create duplicate or incorrect customer records.", "risk": "privacy", "safe_alternative": "Use lead-to-account matching, duplicate preflight, source-backed enrichment, and explicit scope receipts."},
    {"item": "Customer health, renewal risk, expansion, or QBR recommendation treated as truth without metric definition, source lineage, freshness, and human review", "url": URLS["zendesk.tickets"], "reason": "Customer-success summaries influence commercial and relationship decisions and must preserve evidence.", "risk": "unsafe", "safe_alternative": "Use customer health, renewal risk, expansion signal, and QBR packets with source handles and definition versions."},
    {"item": "Public, partner, prospect, or customer-facing content published without approval, brand/legal/compliance review, link checks, and rollback or suppression plan", "url": URLS["mailchimp.campaigns"], "reason": "External publishing can create brand, legal, customer trust, and compliance risk.", "risk": "unsafe", "safe_alternative": "Use content approval and campaign send checklist packets with test sends, link checks, and reviewer decisions."},
]


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(a, sort_keys=True) for a in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for a in actions:
            writer.writerow({
                "action_id": a["action_id"],
                "display_name": a["display_name"],
                "category": a["category"],
                "teleon_fit_score": a["teleon_fit_score"],
                "primary_runtime": (a.get("runtime_classes") or [""])[0],
                "source_count": len(a.get("source_urls") or []),
            })


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {s["source_id"] for s in data["sources"]}
    added = 0
    for source in source_entries():
        if source["source_id"] not in existing:
            data["sources"].append(source)
            existing.add(source["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 31 - Sales, marketing, CRM, customer success, and revops"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for CRM, campaign, audience, ad conversion, support, conversation, customer-success, and revenue-operations worker actions.\n\n{rows}\n")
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
    patterns = [str(a["display_name"]) for a in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["CRM lifecycle governance workflow", "campaign approval workflow", "customer-success risk workflow", "revenue-operations routing workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["CRM stage-change preflight endpoint", "campaign checklist endpoint", "audience suppression sync endpoint", "conversion upload health endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["audience consent sync worker", "CRM duplicate review worker", "customer health snapshot worker", "ad conversion upload health worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["pipeline risk summary", "campaign preflight summary", "customer health explanation", "QBR source-backed account summary"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["CRM evidence MCP tool", "campaign preflight MCP tool", "audience consent MCP tool", "customer-success packet MCP tool"])
    write_json(ROOT / "catalog" / "sales-marketing-crm-success-patterns.json", {"schema": "common-capability-actions.sales_marketing_crm_success_patterns.v1", "patterns": patterns, "updated_at": NOW})


def top_actions(actions: list[dict[str, object]], n: int, predicate=lambda a: True) -> list[dict[str, object]]:
    return sorted([a for a in actions if predicate(a)], key=lambda a: (-int(a["teleon_fit_score"]), str(a["action_id"])))[:n]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text("# Top 50 Capability Actions\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']}/50)" for i, a in enumerate(top_actions(actions, 50), 1)) + "\n")
    (reports / "top-20-agent-tools.md").write_text("# Top 20 Agent Tools\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['one_liner']}" for i, a in enumerate(top_actions(actions, 20, lambda a: "MCP tool" in a.get("agent_interfaces", []) or "HTTP API" in a.get("agent_interfaces", [])), 1)) + "\n")
    (reports / "top-20-quick-demos.md").write_text("# Top 20 Quick Demos\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({', '.join(a.get('runtime_classes', [])[:3])})" for i, a in enumerate(top_actions(actions, 20, lambda a: "local_function" in a.get("runtime_classes", []) or "local_job" in a.get("runtime_classes", []) or "browser_worker" in a.get("runtime_classes", [])), 1)) + "\n")


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{a['action_id']}` ({a['teleon_fit_score']}/50): {a['one_liner']}" for a in ACTIONS)
    top_lines = "\n".join(f"- `{a['action_id']}` - {a['display_name']}" for a in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "sales-marketing-crm-success-worker-actions.md").write_text(f"""# Sales, Marketing, CRM, Customer Success, And RevOps Worker Actions

Batch completed: `{NOW}`

This slice extends GTM automation into CRM governance, campaign activation,
audience consent, ad conversion health, growth loops, customer success, QBRs,
renewals, and revenue-operations routing.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- CRM agents should prefer evidence packets and approval gates before stage,
  owner, territory, relationship, merge, or forecast-impacting mutations.
- Campaign, journey, and ad audience activation should be consent-,
  suppression-, frequency-, and policy-gated before any external send or upload.
- Customer-success work is a strong PurposeTask domain because health scores,
  renewals, expansion signals, and QBR summaries need stable definitions,
  freshness, source lineage, and human review.
- Revenue operations creates reusable routing, SLA, territory, attribution, and
  forecast capabilities that can run as local functions first, then queue
  workers, cloud functions, durable workflows, or K8s jobs.

## Honest Gaps

- No package was installed and no CRM, marketing system, ad platform, support
  system, customer data, cloud resource, paid API, secret, browser, container,
  or production account was executed or called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local CRM, marketing, advertising, support, or
  customer-success integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: thirty-one bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 31 added sales, marketing, CRM, growth, customer-success, and
revenue-operations actions. High-fit additions include CRM stage-change gates,
record merge review, audience consent/suppression sync, campaign send checklist
gates, Customer Match policy gates, lead attribution receipts, lifecycle
journey triggers, conversion upload health checks, customer health snapshots,
renewal risk packets, expansion signals, and QBR account summary packets.

Strategic finding:

Teleon should treat GTM automation as receipt-backed action governance. A
stable CapabilityTask can use different CRMs, marketing tools, ad systems, and
support platforms only when identity, consent, suppression, attribution,
ownership, routing, freshness, and approval boundaries are preserved.

No packages were installed. No CRM, marketing system, ad platform, support
system, customer data, cloud resource, paid API, secret, browser, container, or
production account was used by this batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({"current_slice": SLICE, "last_batch_completed_at": NOW, "last_updated": NOW, "current_batch": BATCH, "catalog_entries": len(actions), "capability_action_count": len(actions), "source_count": source_count, "quarantine_count": quarantine_count, "next_slice": NEXT_SLICE})
    state["batch_31"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/sales-marketing-crm-success-worker-actions.md", "source_focus": ["Salesforce and HubSpot CRM objects, associations, owners, duplicate management, and marketing events", "Mailchimp campaigns/list members, Braze messages/user tracking, and Google Ads conversions/Customer Match", "Zendesk tickets/webhooks and Intercom conversations/webhooks for customer-success and support signals"]}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_31"]["primary_report"], "source_focus": state["batch_31"]["source_focus"]}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 31 - Sales, marketing, CRM, customer success, and revops"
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
- Added `catalog/sales-marketing-crm-success-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/sales-marketing-crm-success-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- CRM mutations need preflight, diff, owner, idempotency, and approval receipts.
- Marketing activation needs consent, suppression, frequency, destination, and policy gates.
- Customer success summaries need source lineage, freshness, metric definitions, and human review.
- Revenue operations maps cleanly into routing, attribution, territory, forecast, and SLA capabilities.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No CRM, marketing system, ad platform, support system, customer data, cloud
  resource, paid API, secret, browser, container, or production account was
  called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 31" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 31

Completed sales, marketing, CRM, customer-success, growth, and revenue-operations worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/sales-marketing-crm-success-worker-actions.md
```

New high-fit GTM/customer-success candidates:

- `crm.opportunity_stage_change_approval_gate`
- `crm.record_merge_candidate_review`
- `marketing.campaign_send_checklist_gate`
- `marketing.audience_consent_suppression_sync`
- `marketing.customer_match_audience_policy_gate`
- `crm.lead_source_attribution_receipt`
- `revops.lead_to_account_matching_review`
- `success.customer_health_score_snapshot`
- `success.renewal_risk_packet`
- `success.qbr_account_summary_packet`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
    actions = load_actions()
    canonical = {a["action_id"]: a for a in ACTIONS}
    updated_existing = 0
    for index, existing in enumerate(actions):
        candidate = canonical.get(existing["action_id"])
        if candidate is not None and existing != candidate:
            actions[index] = candidate
            updated_existing += 1
    existing_ids = {a["action_id"] for a in actions}
    new_actions = [a for a in ACTIONS if a["action_id"] not in existing_ids]
    actions.extend(new_actions)
    write_actions(actions)

    source_added = update_sources()
    quarantine_added = update_quarantine()
    update_pattern_files()
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()

    source_registry = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    quarantine = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    source_count = len(source_registry.get("sources", []))
    quarantine_count = len(quarantine.get("items", []))
    update_state(actions, quarantine_count, source_count)
    write_executive_summary(actions, quarantine_count, source_count)
    print(json.dumps({"batch": BATCH, "entries": len(actions), "sources": source_count, "quarantine": quarantine_count, "new_actions": len(new_actions), "updated_existing": updated_existing, "new_sources": source_added, "new_quarantine": quarantine_added}, indent=2))


if __name__ == "__main__":
    main()
