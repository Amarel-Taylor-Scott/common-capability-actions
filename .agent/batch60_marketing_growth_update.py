#!/usr/bin/env python3
"""Append Batch 60 marketing, growth, attribution, lifecycle, consent, and experimentation actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T02:35:29Z"
BATCH = 60
SLICE = "marketing operations, campaigns, attribution, lifecycle messaging, consent, analytics, and growth experimentation workflows"
NEXT_SLICE = "product analytics, onboarding, activation funnels, feature adoption, in-app messaging, retention, and product-led growth workflows"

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
    ("hubspot.marketing_email", "HubSpot Marketing Email API Guide", "https://developers.hubspot.com/docs/api-reference/marketing-emails-v3/guide", "HubSpot", "Official HubSpot context for marketing email assets, campaign-like email operations, content, scheduling, and email automation surfaces."),
    ("hubspot.forms", "HubSpot Marketing Forms API Guide", "https://developers.hubspot.com/docs/api-reference/marketing-forms-v3/guide", "HubSpot", "Official HubSpot context for marketing forms, submissions, fields, lifecycle capture, and landing-page conversion collection."),
    ("hubspot.lists", "HubSpot Lists API Guide", "https://developers.hubspot.com/docs/api-reference/crm-lists-v3/guide", "HubSpot", "Official HubSpot context for static and dynamic list membership, segmentation, filters, and CRM list workflows."),
    ("hubspot.marketing_events", "HubSpot Marketing Events API Guide", "https://developers.hubspot.com/docs/api-reference/events-marketing-events-v3/guide", "HubSpot", "Official HubSpot context for marketing event records, attendees, registration state, and event attribution workflows."),
    ("mailchimp.campaigns", "Mailchimp Marketing API Campaigns", "https://mailchimp.com/developer/marketing/api/campaigns/", "Mailchimp", "Official Mailchimp context for campaign creation, content, scheduling, sending, testing, and campaign lifecycle operations."),
    ("mailchimp.lists", "Mailchimp Marketing API Lists", "https://mailchimp.com/developer/marketing/api/lists/", "Mailchimp", "Official Mailchimp context for audiences/lists, members, unsubscribe status, merge fields, segments, tags, and list hygiene."),
    ("mailchimp.reports", "Mailchimp Marketing API Reports", "https://mailchimp.com/developer/marketing/api/reports/", "Mailchimp", "Official Mailchimp context for campaign reporting, opens, clicks, bounces, unsubscribes, and performance metrics."),
    ("klaviyo.campaigns", "Klaviyo Campaigns API Overview", "https://developers.klaviyo.com/en/reference/campaigns_api_overview", "Klaviyo", "Official Klaviyo context for campaigns, campaign messages, scheduling, status, channels, and marketing send orchestration."),
    ("klaviyo.flows", "Klaviyo Flows API Overview", "https://developers.klaviyo.com/en/reference/flows_api_overview", "Klaviyo", "Official Klaviyo context for lifecycle flows, trigger and flow structures, flow messages, status, and automation workflow inspection."),
    ("klaviyo.profiles", "Klaviyo Profiles API Overview", "https://developers.klaviyo.com/en/reference/profiles_api_overview", "Klaviyo", "Official Klaviyo context for profiles, identifiers, subscriptions, custom properties, and customer state used in segmentation/personalization."),
    ("klaviyo.events", "Klaviyo Events API Overview", "https://developers.klaviyo.com/en/reference/events_api_overview", "Klaviyo", "Official Klaviyo context for event ingestion, metric references, profile linkage, and lifecycle trigger evidence."),
    ("braze.campaigns", "Braze Export Campaign Details Endpoint", "https://www.braze.com/docs/api/endpoints/export/campaigns/get_campaign_details", "Braze", "Official Braze context for campaign details, channel metadata, messages, and campaign export state."),
    ("braze.canvas", "Braze Export Canvas Details Endpoint", "https://www.braze.com/docs/api/endpoints/export/canvas/get_canvas_details", "Braze", "Official Braze context for cross-channel Canvas journeys, steps, variants, channels, and lifecycle automation metadata."),
    ("braze.users_track", "Braze User Track Endpoint", "https://www.braze.com/docs/api/endpoints/user_data/post_user_track", "Braze", "Official Braze context for user profile updates, custom events, purchases, attributes, and event/profile ingestion contracts."),
    ("customerio.track_api", "Customer.io Track API", "https://docs.customer.io/integrations/api/track/", "Customer.io", "Official Customer.io context for identifying people, tracking events, attributes, timestamps, and customer lifecycle data ingestion."),
    ("customerio.campaigns", "Customer.io App API Campaigns", "https://docs.customer.io/api/app/#operation/listCampaigns", "Customer.io", "Official Customer.io context for campaign metadata, lifecycle campaigns, workflow inventory, and app-level campaign operations."),
    ("segment.track_spec", "Segment Track Spec", "https://segment.com/docs/connections/spec/track/", "Segment", "Official Segment context for event tracking payloads, user IDs, anonymous IDs, properties, context, and event naming."),
    ("segment.protocols", "Segment Protocols Overview", "https://segment.com/docs/protocols/", "Segment", "Official Segment context for tracking plans, data validation, event governance, schema controls, and data-quality policies."),
    ("ga4.measurement_protocol", "Google Analytics 4 Measurement Protocol", "https://developers.google.com/analytics/devguides/collection/protocol/ga4", "Google Analytics", "Official GA4 context for sending events to Google Analytics servers with events, user/device identifiers, timestamps, and validation behavior."),
    ("ga4.data_api", "Google Analytics Data API", "https://developers.google.com/analytics/devguides/reporting/data/v1", "Google Analytics", "Official GA4 context for querying analytics reports, dimensions, metrics, date ranges, filters, and funnel/performance analysis."),
    ("google_ads.conversions", "Google Ads API Conversions Overview", "https://developers.google.com/google-ads/api/docs/conversions/overview", "Google Ads", "Official Google Ads context for conversion uploads, conversion actions, click identifiers, and conversion measurement."),
    ("meta.conversions_api", "Meta Marketing API Conversions API", "https://developers.facebook.com/docs/marketing-api/conversions-api/", "Meta", "Official Meta context for server-side conversion events, user data, event matching, deduplication, and attribution payloads."),
    ("linkedin.conversions_api", "LinkedIn Marketing Conversions API", "https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads-reporting/conversions-api?view=li-lms-2025-05", "LinkedIn", "Official LinkedIn context for conversion events, conversion rules, event IDs, timestamps, and advertising reporting integration."),
    ("amplitude.experiment", "Amplitude Experiment API", "https://amplitude.com/docs/apis/experiment", "Amplitude", "Official Amplitude context for experiment management, variants, deployments, flags, and experiment decisioning/analysis surfaces."),
    ("optimizely.experiments", "Optimizely Full Stack Experimentation Create Experiment", "https://docs.developers.optimizely.com/full-stack-experimentation/docs/create-an-experiment", "Optimizely", "Official Optimizely context for experiments, variations, audiences, metrics, and experimentation configuration."),
    ("launchdarkly.experiments", "LaunchDarkly Experimentation Documentation", "https://launchdarkly.com/docs/home/releases/experiments", "LaunchDarkly", "Official LaunchDarkly context for experiments, metrics, feature flags, targeting, and controlled rollout/measurement workflows."),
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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_marketing_growth_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_marketing_growth_action_to_human_review_before_external_send_or_write")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "marketing_growth_scope_recorded", "consent_policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + campaign_or_audience_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_marketing_growth_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "send_or_activate_campaign_without_consent_and_suppression_review",
                "emit_conversion_or_analytics_event_without_tracking_plan_and_dedupe_key",
                "claim_attribution_or_experiment_result_without_source_window_and_caveats",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "campaign_or_audience_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenEnrichmentHub", "OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenOptimizationHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "marketing.campaign_brief_intake_packet", "name": "Campaign Brief Intake Packet", "cat": "sales_marketing_ops", "score": 49, "sources": ["mailchimp.campaigns", "hubspot.marketing_email", "klaviyo.campaigns", "braze.campaigns"], "one": "Normalize campaign briefs with objective, audience, channel, offer, owner, dates, creative, compliance needs, KPI, and approval state.", "problem": "Agents need a complete campaign contract before drafting assets, building lists, or scheduling sends.", "receipts": ["campaign_ref", "brief_hash", "owner_ref", "kpi_ref", "decision"], "forbidden": ["activate_campaign_without_brief_owner_kpi_or_approval", "hide_missing_offer_or_audience", "schedule_send_from_unapproved_brief"]},
    {"id": "marketing.audience_segment_definition_packet", "name": "Audience Segment Definition Packet", "cat": "sales_marketing_ops", "score": 50, "sources": ["hubspot.lists", "mailchimp.lists", "klaviyo.profiles", "braze.users_track"], "one": "Define target segments with list criteria, profile fields, inclusion/exclusion rules, suppression, estimated size, source handles, and owner review.", "problem": "Agents need segment receipts before creating audiences or targeting lifecycle messages.", "receipts": ["segment_ref", "criteria_hash", "estimated_size", "suppression_count", "decision"], "forbidden": ["target_audience_without_segment_definition", "ignore_exclusion_or_suppression_rule", "hide_low_confidence_profile_match"]},
    {"id": "marketing.consent_suppression_gate", "name": "Consent Suppression Gate", "cat": "security_compliance", "score": 50, "sources": ["mailchimp.lists", "klaviyo.profiles", "customerio.track_api", "segment.protocols"], "one": "Gate marketing actions with subscription status, consent source, unsubscribe, bounce, deletion, region, channel, suppression list, and policy decision.", "problem": "Agents need consent and suppression receipts before any outbound marketing or lifecycle activation.", "receipts": ["audience_ref", "channel", "consent_status", "suppression_count", "decision"], "forbidden": ["send_to_unsubscribed_suppressed_or_deleted_profile", "ignore_channel_or_region_consent_policy", "hide_bounce_or_complaint_status"]},
    {"id": "marketing.email_campaign_preflight_packet", "name": "Email Campaign Preflight Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["mailchimp.campaigns", "hubspot.marketing_email", "klaviyo.campaigns", "mailchimp.reports"], "one": "Preflight email campaigns with subject/from/reply-to, audience, content links, personalization tokens, test send, suppression, schedule, and approval.", "problem": "Agents need a send-readiness receipt before scheduling or dispatching marketing email.", "receipts": ["campaign_ref", "audience_ref", "preflight_status", "test_send_ref", "decision"], "forbidden": ["send_email_without_test_suppression_and_approval", "use_missing_or_sensitive_personalization_token", "schedule_with_broken_link_or_missing_owner"]},
    {"id": "marketing.lifecycle_flow_entry_exit_packet", "name": "Lifecycle Flow Entry Exit Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["klaviyo.flows", "braze.canvas", "customerio.campaigns"], "one": "Document lifecycle automation entry and exit rules with trigger events, audience, frequency, wait steps, exclusion rules, messages, and owner approval.", "problem": "Agents need flow boundary receipts before turning lifecycle journeys on or changing automation logic.", "receipts": ["flow_ref", "entry_rule_hash", "exit_rule_hash", "message_count", "decision"], "forbidden": ["activate_flow_without_entry_exit_and_suppression_rules", "change_wait_or_branch_logic_without_review", "trap_profile_in_lifecycle_loop"]},
    {"id": "marketing.sms_push_channel_policy_packet", "name": "SMS Push Channel Policy Packet", "cat": "security_compliance", "score": 49, "sources": ["braze.users_track", "klaviyo.campaigns", "customerio.track_api"], "one": "Review SMS/push channel readiness with channel consent, quiet hours, region, frequency limits, copy length, deep links, opt-out, and approver.", "problem": "Agents need channel-specific policy receipts before creating high-interruption lifecycle messages.", "receipts": ["message_ref", "channel", "quiet_hours_status", "frequency_status", "decision"], "forbidden": ["send_sms_or_push_without_channel_consent", "ignore_quiet_hours_or_frequency_cap", "omit_optout_or_bad_deep_link"]},
    {"id": "marketing.event_tracking_plan_packet", "name": "Event Tracking Plan Packet", "cat": "data_validation", "score": 50, "sources": ["segment.track_spec", "segment.protocols", "ga4.measurement_protocol", "klaviyo.events"], "one": "Create event tracking plans with event name, properties, identity fields, destinations, validation rules, examples, owners, and versioned schema.", "problem": "Agents need event schema receipts before emitting analytics or lifecycle trigger events.", "receipts": ["tracking_plan_ref", "event_name", "schema_version", "destination_count", "decision"], "forbidden": ["emit_event_without_tracking_plan_or_owner", "change_event_semantics_without_version", "drop_required_identity_or_timestamp_fields"]},
    {"id": "marketing.utm_campaign_taxonomy_packet", "name": "UTM Campaign Taxonomy Packet", "cat": "data_validation", "score": 48, "sources": ["ga4.data_api", "mailchimp.campaigns", "google_ads.conversions"], "one": "Validate UTM conventions with source, medium, campaign, content, term, channel map, naming policy, destination URL, and reporting impact.", "problem": "Agents need taxonomy receipts before publishing links or reporting campaign performance.", "receipts": ["campaign_ref", "url_count", "taxonomy_version", "invalid_link_count", "decision"], "forbidden": ["publish_tracking_url_without_taxonomy_check", "mix_campaign_naming_conventions", "hide_broken_destination_or_missing_utm"]},
    {"id": "marketing.conversion_api_payload_packet", "name": "Conversion API Payload Packet", "cat": "data_validation", "score": 49, "sources": ["meta.conversions_api", "google_ads.conversions", "linkedin.conversions_api", "ga4.measurement_protocol"], "one": "Prepare server-side conversion payloads with event name, timestamp, consent, user data policy, dedupe key, click IDs, order/value, and destination validation.", "problem": "Agents need conversion payload receipts before sending attribution events to ad platforms.", "receipts": ["conversion_ref", "event_name", "dedupe_key", "destination_count", "decision"], "forbidden": ["send_conversion_without_consent_or_dedupe_key", "include_unapproved_user_data", "claim_ad_attribution_from_unvalidated_payload"]},
    {"id": "marketing.attribution_touchpoint_reconcile_packet", "name": "Attribution Touchpoint Reconcile Packet", "cat": "context_verification", "score": 49, "sources": ["ga4.data_api", "mailchimp.reports", "hubspot.marketing_events", "google_ads.conversions"], "one": "Reconcile attribution touchpoints across campaigns, events, conversion windows, channel sources, duplicate touches, model caveats, and report timestamps.", "problem": "Agents need attribution receipts before claiming source, channel, or campaign contribution.", "receipts": ["attribution_ref", "touchpoint_count", "model_ref", "window_ref", "decision"], "forbidden": ["claim_attribution_without_source_window_and_model", "double_count_duplicate_touchpoints", "hide_lag_or_platform_discrepancy"]},
    {"id": "marketing.landing_page_form_capture_packet", "name": "Landing Page Form Capture Packet", "cat": "data_ingestion", "score": 49, "sources": ["hubspot.forms", "hubspot.lists", "segment.track_spec", "customerio.track_api"], "one": "Capture landing-page form submissions with form fields, consent, source URL, UTM data, validation errors, list membership, and downstream routing.", "problem": "Agents need form intake receipts before creating leads, adding profiles, or routing campaign responses.", "receipts": ["form_ref", "submission_count", "consent_status", "routing_status", "decision"], "forbidden": ["store_or_route_form_submission_without_consent_and_validation", "drop_utm_or_source_url", "auto_enroll_from_unverified_form"]},
    {"id": "marketing.list_hygiene_bounce_unsubscribe_packet", "name": "List Hygiene Bounce Unsubscribe Packet", "cat": "security_compliance", "score": 50, "sources": ["mailchimp.lists", "mailchimp.reports", "klaviyo.profiles"], "one": "Audit list hygiene with hard bounces, unsubscribes, complaints, suppressed profiles, stale members, merge fields, and remediation action.", "problem": "Agents need list hygiene receipts before reusing or expanding audiences.", "receipts": ["list_ref", "member_count", "bounce_count", "unsubscribe_count", "decision"], "forbidden": ["reuse_list_without_bounce_unsubscribe_and_suppression_check", "reactivate_suppressed_profile_without_policy", "hide_complaint_or_deliverability_issue"]},
    {"id": "marketing.personalization_token_review_packet", "name": "Personalization Token Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["hubspot.marketing_email", "mailchimp.lists", "klaviyo.profiles"], "one": "Review personalization fields with token availability, fallback copy, sensitive-field policy, sample render, audience coverage, and approver.", "problem": "Agents need token review receipts before personalizing marketing messages at scale.", "receipts": ["asset_ref", "token_count", "coverage_rate", "sample_render_ref", "decision"], "forbidden": ["send_personalized_asset_without_token_fallbacks", "use_sensitive_or_unapproved_profile_field", "hide_low_token_coverage"]},
    {"id": "marketing.ab_experiment_design_packet", "name": "A/B Experiment Design Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["amplitude.experiment", "optimizely.experiments", "launchdarkly.experiments"], "one": "Design experiments with hypothesis, metric, unit, variants, traffic allocation, holdout, duration, guardrails, decision rule, and owner.", "problem": "Agents need experiment contracts before launching or interpreting growth tests.", "receipts": ["experiment_ref", "hypothesis_hash", "metric_ref", "allocation_ref", "decision"], "forbidden": ["launch_experiment_without_hypothesis_metric_and_guardrail", "change_variant_or_allocation_without_version", "omit_holdout_or_stop_rule"]},
    {"id": "marketing.experiment_assignment_integrity_packet", "name": "Experiment Assignment Integrity Packet", "cat": "data_validation", "score": 48, "sources": ["amplitude.experiment", "optimizely.experiments", "launchdarkly.experiments", "segment.track_spec"], "one": "Check experiment assignment integrity with subject key, variant, flag state, exposure event, dedupe, sample ratio, timestamp, and anomaly flags.", "problem": "Agents need exposure-quality receipts before analyzing experiment results.", "receipts": ["experiment_ref", "assignment_count", "exposure_count", "anomaly_count", "decision"], "forbidden": ["analyze_experiment_without_assignment_and_exposure_integrity", "ignore_sample_ratio_or_dedupe_errors", "change_subject_key_mid_experiment"]},
    {"id": "marketing.campaign_performance_report_packet", "name": "Campaign Performance Report Packet", "cat": "sales_marketing_ops", "score": 48, "sources": ["mailchimp.reports", "ga4.data_api", "klaviyo.campaigns", "braze.campaigns"], "one": "Build campaign performance reports with send, delivery, open, click, unsubscribe, conversion, revenue, cost, date range, caveats, and source links.", "problem": "Agents need report receipts before summarizing campaign results or recommending budget changes.", "receipts": ["report_ref", "campaign_count", "metric_count", "date_range", "decision"], "forbidden": ["publish_report_without_source_links_and_date_range", "compare_incompatible_metrics_without_caveat", "hide_deliverability_or_unsubscribe_cost"]},
    {"id": "marketing.deliverability_domain_health_packet", "name": "Deliverability Domain Health Packet", "cat": "notification_alerting", "score": 48, "sources": ["mailchimp.reports", "mailchimp.lists", "hubspot.marketing_email"], "one": "Monitor deliverability health with bounces, complaints, unsubscribes, domain/from identity, send volume, performance trend, and remediation alert.", "problem": "Agents need deliverability receipts before scaling sends or diagnosing performance drops.", "receipts": ["domain_ref", "send_volume", "bounce_rate", "complaint_rate", "decision"], "forbidden": ["increase_send_volume_without_deliverability_health_check", "ignore_complaints_or_bounces", "hide_domain_or_from_identity_issue"]},
    {"id": "marketing.creative_asset_approval_packet", "name": "Creative Asset Approval Packet", "cat": "human_approval_review", "score": 48, "sources": ["mailchimp.campaigns", "hubspot.marketing_email", "braze.campaigns"], "one": "Gate creative assets with campaign brief, channel, claims, legal/compliance notes, image/text links, accessibility checks, owner, and approval receipt.", "problem": "Agents need creative approvals before publishing or sending marketing assets.", "receipts": ["asset_ref", "campaign_ref", "claim_count", "approver_ref", "decision"], "forbidden": ["publish_asset_without_claim_and_brand_review", "use_unapproved_offer_or_disclaimer", "skip_accessibility_or_link_check"]},
    {"id": "marketing.frequency_cap_fatigue_packet", "name": "Frequency Cap Fatigue Packet", "cat": "security_compliance", "score": 49, "sources": ["braze.canvas", "klaviyo.flows", "customerio.campaigns", "mailchimp.lists"], "one": "Check contact fatigue with recent sends, channels, frequency cap, lifecycle stage, engagement, suppression, quiet period, and exception policy.", "problem": "Agents need frequency receipts before sending or adding users to another flow.", "receipts": ["profile_ref", "recent_send_count", "cap_status", "quiet_period_status", "decision"], "forbidden": ["send_or_enroll_after_frequency_cap_or_quiet_period", "ignore_low_engagement_or_fatigue", "hide_cross_channel_send_history"]},
    {"id": "marketing.cross_channel_journey_packet", "name": "Cross Channel Journey Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["braze.canvas", "klaviyo.flows", "customerio.campaigns", "hubspot.marketing_events"], "one": "Map cross-channel journeys with steps, channels, branches, entry/exit rules, conversion goals, fallback paths, suppression, and owner review.", "problem": "Agents need journey receipts before changing coordinated email, SMS, push, ad, or event follow-up flows.", "receipts": ["journey_ref", "step_count", "channel_count", "branch_count", "decision"], "forbidden": ["change_cross_channel_journey_without_step_and_branch_receipts", "ignore_exit_rule_or_suppression", "create_conflicting_messages_across_channels"]},
    {"id": "marketing.analytics_identity_resolution_packet", "name": "Analytics Identity Resolution Packet", "cat": "context_verification", "score": 49, "sources": ["segment.track_spec", "customerio.track_api", "ga4.measurement_protocol", "klaviyo.profiles"], "one": "Resolve analytics identities with user ID, anonymous ID, profile ID, email hash policy, device/context fields, merge rules, and conflict evidence.", "problem": "Agents need identity receipts before joining events, profiles, attribution, or lifecycle state.", "receipts": ["identity_ref", "identifier_count", "conflict_count", "merge_policy_ref", "decision"], "forbidden": ["join_events_or_profiles_without_identity_policy", "merge_distinct_people_without_conflict_review", "include_unapproved_personal_data"]},
    {"id": "marketing.marketing_qualified_lead_handoff_packet", "name": "Marketing Qualified Lead Handoff Packet", "cat": "sales_marketing_ops", "score": 49, "sources": ["hubspot.forms", "hubspot.lists", "hubspot.marketing_events", "ga4.data_api"], "one": "Prepare MQL handoffs with form/event activity, list membership, score reason, consent, source campaign, owner route, SLA, and sales context.", "problem": "Agents need handoff receipts before creating sales follow-up or changing lifecycle stage.", "receipts": ["lead_ref", "score_ref", "source_campaign_ref", "owner_ref", "decision"], "forbidden": ["handoff_lead_without_consent_source_and_score_reason", "skip_owner_route_or_sla", "hide_duplicate_or_existing_customer_status"]},
    {"id": "marketing.privacy_deletion_suppression_packet", "name": "Privacy Deletion Suppression Packet", "cat": "security_compliance", "score": 50, "sources": ["segment.protocols", "mailchimp.lists", "klaviyo.profiles", "customerio.track_api"], "one": "Propagate privacy deletion and suppression requests with profile identifiers, system list, timestamp, downstream status, retry receipt, and exception review.", "problem": "Agents need deletion and suppression receipts before continuing marketing or analytics processing.", "receipts": ["privacy_request_ref", "profile_ref", "system_count", "suppression_status", "decision"], "forbidden": ["continue_processing_after_deletion_or_suppression_request", "drop_system_from_suppression_propagation", "hide_failed_delete_or_suppression_retry"]},
    {"id": "marketing.cohort_retention_analysis_packet", "name": "Cohort Retention Analysis Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["ga4.data_api", "klaviyo.events", "segment.track_spec"], "one": "Build retention cohorts with entry event, cohort date, activity event, time buckets, exclusions, identity caveats, and source query receipt.", "problem": "Agents need cohort receipts before explaining retention, lifecycle, or growth performance.", "receipts": ["cohort_ref", "entry_event", "activity_event", "bucket_count", "decision"], "forbidden": ["claim_retention_without_cohort_definition_and_query_receipt", "mix_identity_rules_across_cohorts", "hide_sample_or_tracking_plan_caveat"]},
    {"id": "marketing.growth_hypothesis_backlog_packet", "name": "Growth Hypothesis Backlog Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["amplitude.experiment", "optimizely.experiments", "launchdarkly.experiments", "ga4.data_api"], "one": "Manage growth backlogs with hypothesis, affected funnel step, evidence, expected impact, effort, guardrails, owner, experiment readiness, and decision state.", "problem": "Agents need backlog receipts before prioritizing, launching, or pruning growth experiments.", "receipts": ["hypothesis_ref", "funnel_step", "evidence_count", "readiness_status", "decision"], "forbidden": ["launch_growth_test_without_backlog_and_evidence_receipt", "prioritize_by_unverified_impact_claim", "drop_guardrail_or_owner_context"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "marketing campaign, list, journey, or flow activated without consent, suppression, audience definition, owner, test, send limits, and approval receipts", "url": URLS["mailchimp.campaigns"], "reason": "Outbound marketing can create compliance, deliverability, brand, and customer trust risk.", "risk": "privacy", "safe_alternative": "Use campaign brief, segment definition, consent/suppression, email preflight, lifecycle boundary, and frequency-cap packets."},
    {"item": "conversion API, analytics, lifecycle, or tracking events emitted without consent policy, tracking plan, dedupe key, timestamp, identity policy, and destination validation", "url": URLS["meta.conversions_api"], "reason": "Bad event payloads corrupt attribution, experimentation, lifecycle triggers, and privacy controls.", "risk": "privacy", "safe_alternative": "Use event tracking plan, conversion payload, analytics identity, and privacy suppression packets."},
    {"item": "attribution, campaign performance, cohort, or experiment claims made without source windows, metric definitions, holdouts, assignment integrity, date ranges, and caveats", "url": URLS["ga4.data_api"], "reason": "Marketing analytics are easy to overstate when source windows, models, and measurement caveats are missing.", "risk": "unsafe", "safe_alternative": "Use attribution reconciliation, experiment design, assignment integrity, campaign report, and cohort retention packets."},
    {"item": "personalization tokens, offers, creative claims, or assets published without field availability, fallback copy, sensitive-data review, brand/legal approval, and sample rendering", "url": URLS["hubspot.marketing_email"], "reason": "Personalized marketing can expose missing fields, sensitive data, false claims, or unapproved offers at scale.", "risk": "unsafe", "safe_alternative": "Use personalization token review, creative approval, campaign brief, and email preflight packets."},
    {"item": "lifecycle messaging continued after unsubscribe, suppression, deletion, complaint, bounce, fatigue frequency cap, quiet period, or privacy request", "url": URLS["klaviyo.profiles"], "reason": "Continuing to process or message suppressed profiles violates user expectations and can trigger compliance or deliverability failures.", "risk": "privacy", "safe_alternative": "Use consent suppression, list hygiene, frequency cap, and privacy deletion/suppression packets."},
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
    marker = "## Batch 60 - Marketing operations, campaigns, attribution, lifecycle messaging, consent, analytics, and growth experimentation workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for HubSpot marketing email/forms/lists/events, Mailchimp campaigns/lists/reports, Klaviyo campaigns/flows/profiles/events, Braze campaigns/Canvas/user tracking, Customer.io tracking/campaigns, Segment tracking/protocols, GA4 Measurement Protocol/Data API, Google Ads/Meta/LinkedIn conversion APIs, and Amplitude/Optimizely/LaunchDarkly experimentation workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["campaign brief workflow", "lifecycle flow governance workflow", "cross-channel journey governance workflow", "MQL handoff workflow", "growth hypothesis backlog workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["campaign preflight endpoint", "consent suppression gate endpoint", "conversion payload validator endpoint", "landing page form capture endpoint", "privacy suppression propagation endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["marketing list hygiene worker", "campaign report aggregation worker", "attribution reconciliation worker", "experiment assignment integrity worker", "cohort retention analysis worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["campaign brief reviewer", "marketing copy preflight reviewer", "attribution caveat writer", "experiment hypothesis reviewer", "growth backlog prioritization reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["campaign preflight MCP tool", "consent suppression MCP tool", "tracking plan MCP tool", "conversion payload MCP tool", "experiment design MCP tool"])
    write_json(ROOT / "catalog" / "marketing-growth-patterns.json", {"schema": "common-capability-actions.marketing_growth_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "marketing-growth-worker-actions.md").write_text(f"""# Marketing Operations, Campaigns, Attribution, Lifecycle Messaging, Consent, Analytics, And Growth Experimentation Worker Actions

Batch completed: `{NOW}`

This slice adds campaign intake, segmentation, consent/suppression gates,
email/SMS/push preflight, lifecycle flow boundaries, event tracking plans, UTM
taxonomy, conversion payloads, attribution reconciliation, landing-page form
capture, list hygiene, personalization review, experiment design and assignment
integrity, campaign performance reporting, deliverability health, creative
approval, frequency caps, cross-channel journey mapping, analytics identity
resolution, MQL handoff, privacy suppression, cohort retention analysis, and
growth hypothesis backlog governance.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Marketing automation should treat external sends, audience targeting,
  lifecycle flows, conversion events, and analytics claims as governed work.
- Consent, suppression, unsubscribe, deletion, bounce, complaint, fatigue, and
  quiet-hour state should be first-class CapabilityTask evidence.
- Attribution, campaign reporting, cohort retention, and experiment conclusions
  need source windows, metric definitions, identity policy, and caveat receipts.
- Growth experiments need explicit hypotheses, guardrails, assignment integrity,
  owner review, and promotion gates before agents launch or interpret tests.

## Honest Gaps

- No package was installed and no HubSpot, Mailchimp, Klaviyo, Braze,
  Customer.io, Segment, Google Analytics, Google Ads, Meta, LinkedIn, Amplitude,
  Optimizely, LaunchDarkly, cloud resource, paid API, secret, browser,
  container, or production marketing system was executed or called by this
  batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local marketing integration is configured or
  healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "marketing-growth.md"
    marker = "## Batch 60 Expansion"
    text = path.read_text() if path.exists() else "# Marketing Operations / Growth / Lifecycle / Attribution Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Campaign operations: campaign briefs, audience definitions, email preflight,
  creative approvals, deliverability checks, performance reports, and UTM
  taxonomy validation.
- Lifecycle governance: consent/suppression gates, flow entry/exit rules,
  SMS/push policy, frequency caps, cross-channel journeys, MQL handoffs, and
  privacy suppression propagation.
- Analytics and attribution: tracking plans, conversion payloads, attribution
  reconciliation, identity resolution, campaign reporting, and cohort retention
  analysis.
- Experimentation: A/B test design, assignment integrity, guardrail metrics,
  growth hypothesis backlog, and evidence-gated promotion decisions.

Representative Batch 60 action IDs:

{action_ids}

Primary Batch 60 report:

```text
/home/username/code_projects/common-capability-actions/reports/marketing-growth-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: sixty bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 60 added marketing operations, campaigns, attribution, lifecycle
messaging, consent, analytics, and growth experimentation workflow actions.
High-fit additions include campaign brief intake, audience segment definitions,
consent and suppression gates, email campaign preflight, lifecycle flow
entry/exit rules, SMS/push channel policy, event tracking plans, UTM taxonomy,
conversion payload validation, attribution reconciliation, landing-page form
capture, list hygiene, personalization review, experiment design, assignment
integrity, campaign reports, deliverability health, creative approval,
frequency caps, cross-channel journeys, analytics identity resolution, MQL
handoff, privacy suppression, cohort retention analysis, and growth hypothesis
backlog governance.

Strategic finding:

Teleon should treat marketing automation as governed customer-impacting work.
Audience targeting, external sends, lifecycle activation, conversion events,
analytics claims, and growth experiments require consent/suppression checks,
source-backed receipts, identity policies, caveats, owner review, and
promotion gates before agents act.

No packages were installed. No HubSpot, Mailchimp, Klaviyo, Braze, Customer.io,
Segment, Google Analytics, Google Ads, Meta, LinkedIn, Amplitude, Optimizely,
LaunchDarkly, cloud resource, paid API, secret, browser, container, or
production marketing system was used by this batch.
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
        "HubSpot, Mailchimp, Klaviyo, Braze, and Customer.io docs for campaigns, lists, profiles, lifecycle journeys, marketing email, forms, events, and channel automation",
        "Segment, GA4, Google Ads, Meta, and LinkedIn docs for event tracking, measurement protocol, conversion payloads, dedupe, attribution, and analytics reporting",
        "Amplitude, Optimizely, and LaunchDarkly docs for experiments, variations, assignments, guardrails, and growth decision workflows",
    ]
    state["batch_60"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/marketing-growth-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_60"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 60 - Marketing operations, campaigns, attribution, lifecycle messaging, consent, analytics, and growth experimentation workflows"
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
- Added `catalog/marketing-growth-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/marketing-growth-worker-actions.md`.
- Added `use-cases/marketing-growth.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Marketing sends and lifecycle activations need consent, suppression,
  unsubscribe, deletion, bounce, complaint, fatigue, quiet-hour, owner, and
  approval receipts before action.
- Tracking and conversion payloads need event schemas, identity policy,
  consent state, dedupe keys, timestamps, destination validation, and retry
  evidence.
- Attribution, campaign performance, cohorts, and experiments need source
  windows, metric definitions, assignment integrity, holdouts, and caveats.
- Growth hypotheses should become governed backlog items before experiments or
  rollout changes are launched.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No marketing platform, analytics provider, ad platform, experimentation
  platform, cloud resource, paid API, secret, browser, container, or production
  system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 60" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 60

Completed marketing operations, campaigns, attribution, lifecycle messaging,
consent, analytics, and growth experimentation workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/marketing-growth-worker-actions.md
```

New high-fit marketing/growth candidates:

- `marketing.audience_segment_definition_packet`
- `marketing.consent_suppression_gate`
- `marketing.event_tracking_plan_packet`
- `marketing.conversion_api_payload_packet`
- `marketing.list_hygiene_bounce_unsubscribe_packet`
- `marketing.privacy_deletion_suppression_packet`
- `marketing.email_campaign_preflight_packet`
- `marketing.ab_experiment_design_packet`
- `marketing.attribution_touchpoint_reconcile_packet`
- `marketing.marketing_qualified_lead_handoff_packet`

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
