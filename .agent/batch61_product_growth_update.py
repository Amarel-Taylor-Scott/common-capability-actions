#!/usr/bin/env python3
"""Append Batch 61 product analytics, onboarding, activation, adoption, retention, and PLG actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T02:44:13Z"
BATCH = 61
SLICE = "product analytics, onboarding, activation funnels, feature adoption, in-app messaging, retention, and product-led growth workflows"
NEXT_SLICE = "billing, subscription, entitlement, usage metering, pricing, invoicing, and revenue retention workflows"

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
    ("posthog.product_analytics", "PostHog Product Analytics", "https://posthog.com/docs/product-analytics", "PostHog", "Official PostHog context for product analytics events, insights, users, groups, dashboards, and product usage measurement."),
    ("posthog.funnels", "PostHog Funnels", "https://posthog.com/docs/product-analytics/funnels", "PostHog", "Official PostHog context for funnel steps, conversion windows, breakdowns, exclusions, and activation/dropoff analysis."),
    ("posthog.retention", "PostHog Retention", "https://posthog.com/docs/product-analytics/retention", "PostHog", "Official PostHog context for retention cohorts, returning users, cohort periods, and product retention analysis."),
    ("posthog.feature_flags", "PostHog Feature Flags", "https://posthog.com/docs/feature-flags", "PostHog", "Official PostHog context for feature flag targeting, rollouts, variants, evaluation, and product experimentation infrastructure."),
    ("posthog.surveys", "PostHog Surveys", "https://posthog.com/docs/surveys", "PostHog", "Official PostHog context for in-product surveys, targeting, question configuration, and feedback collection."),
    ("posthog.session_replay", "PostHog Session Replay", "https://posthog.com/docs/session-replay", "PostHog", "Official PostHog context for session recordings, masking, sampling, privacy controls, and behavioral analysis."),
    ("mixpanel.javascript_sdk", "Mixpanel JavaScript SDK", "https://docs.mixpanel.com/docs/tracking-methods/sdks/javascript", "Mixpanel", "Official Mixpanel context for event tracking, user identity, properties, groups, and browser-side product analytics instrumentation."),
    ("mixpanel.funnels", "Mixpanel Funnels", "https://docs.mixpanel.com/docs/reports/funnels", "Mixpanel", "Official Mixpanel context for funnel reports, steps, conversion, breakdowns, exclusions, and funnel analysis."),
    ("mixpanel.retention", "Mixpanel Retention", "https://docs.mixpanel.com/docs/reports/retention", "Mixpanel", "Official Mixpanel context for retention reports, cohorts, recurring behavior, and product retention analysis."),
    ("mixpanel.cohorts", "Mixpanel Cohorts", "https://docs.mixpanel.com/docs/users/cohorts", "Mixpanel", "Official Mixpanel context for cohorts, cohort criteria, user grouping, syncs, and audience definitions."),
    ("mixpanel.identity_management", "Mixpanel Identity Management", "https://docs.mixpanel.com/docs/tracking-methods/id-management", "Mixpanel", "Official Mixpanel context for distinct IDs, identity merges, aliases, and user identity management."),
    ("statsig.funnels", "Statsig Funnel Analysis", "https://docs.statsig.com/product-analytics/funnels", "Statsig", "Official Statsig context for funnel analysis, step definitions, conversion, and product activation/dropoff measurement."),
    ("statsig.retention", "Statsig Retention Analysis", "https://docs.statsig.com/product-analytics/retention", "Statsig", "Official Statsig context for product retention analysis, cohorts, intervals, and recurring usage measurement."),
    ("statsig.feature_flags", "Statsig Feature Gates", "https://docs.statsig.com/feature-flags/overview", "Statsig", "Official Statsig context for feature gates, targeting, rollouts, user segmentation, and controlled exposure."),
    ("statsig.experiments", "Statsig Experiments", "https://docs.statsig.com/experiments/overview", "Statsig", "Official Statsig context for experiments, metrics, variants, exposures, assignments, and experimentation workflow."),
    ("statsig.segments", "Statsig Segments", "https://docs.statsig.com/segments/overview", "Statsig", "Official Statsig context for segments, targeting rules, dynamic audiences, and feature/experiment eligibility."),
    ("firebase.analytics_events", "Firebase Analytics Events", "https://firebase.google.com/docs/analytics/events", "Firebase", "Official Firebase context for analytics events, event parameters, recommended events, and product behavior instrumentation."),
    ("firebase.analytics_user_properties", "Firebase Analytics User Properties", "https://firebase.google.com/docs/analytics/user-properties", "Firebase", "Official Firebase context for user properties, segmentation, personalization, and analytics attributes."),
    ("firebase.in_app_messaging", "Firebase In-App Messaging", "https://firebase.google.com/docs/in-app-messaging/get-started", "Firebase", "Official Firebase context for in-app messages, app-instance targeting, triggering, and in-product message delivery."),
    ("firebase.ab_testing", "Firebase A/B Testing", "https://firebase.google.com/docs/ab-testing", "Firebase", "Official Firebase context for experiments, variants, targeting, goals, and product/growth testing."),
    ("firebase.remote_config", "Firebase Remote Config", "https://firebase.google.com/docs/remote-config", "Firebase", "Official Firebase context for remote configuration, parameters, targeting, rollouts, and feature behavior changes."),
    ("segment.track_spec", "Segment Track Spec", "https://segment.com/docs/connections/spec/track/", "Segment", "Official Segment context for track events, user IDs, anonymous IDs, event properties, context, and event naming."),
    ("segment.protocols", "Segment Protocols Overview", "https://segment.com/docs/protocols/", "Segment", "Official Segment context for tracking plans, schema validation, event governance, and data-quality policies."),
    ("ga4.data_api", "Google Analytics Data API", "https://developers.google.com/analytics/devguides/reporting/data/v1", "Google Analytics", "Official GA4 context for analytics report queries, dimensions, metrics, filters, funnels, and product performance analysis."),
    ("launchdarkly.flags", "LaunchDarkly Feature Flags", "https://launchdarkly.com/docs/home/flags", "LaunchDarkly", "Official LaunchDarkly context for feature flags, targeting, rollouts, environments, flag state, and controlled product changes."),
    ("launchdarkly.experiments", "LaunchDarkly Experimentation Documentation", "https://launchdarkly.com/docs/home/releases/experiments", "LaunchDarkly", "Official LaunchDarkly context for experiments, metrics, feature flags, targeting, and controlled rollout/measurement workflows."),
    ("optimizely.experiments", "Optimizely Full Stack Experimentation Create Experiment", "https://docs.developers.optimizely.com/full-stack-experimentation/docs/create-an-experiment", "Optimizely", "Official Optimizely context for experiments, variations, audiences, metrics, and experimentation configuration."),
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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_product_growth_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_product_growth_change_to_human_review_before_external_targeting_or_write")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "product_growth_scope_recorded", "identity_and_privacy_policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + product_area_or_cohort_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_product_growth_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "change_feature_flag_or_remote_config_without_rollout_and_guardrail_receipt",
                "target_in_app_message_without_segment_consent_and_frequency_review",
                "claim_activation_retention_or_adoption_without_event_taxonomy_and_identity_caveats",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "product_area_or_cohort_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenEnrichmentHub", "OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenOptimizationHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "product.event_taxonomy_governance_packet", "name": "Event Taxonomy Governance Packet", "cat": "data_validation", "score": 50, "sources": ["segment.track_spec", "segment.protocols", "firebase.analytics_events", "posthog.product_analytics"], "one": "Govern product event names, properties, owners, examples, destinations, versioning, validation rules, and deprecation policy.", "problem": "Agents need event taxonomy receipts before emitting or interpreting product analytics events.", "receipts": ["tracking_plan_ref", "event_count", "schema_version", "validation_status", "decision"], "forbidden": ["emit_or_interpret_event_without_taxonomy_owner_and_version", "change_event_semantics_without_deprecation_policy", "drop_required_event_properties"]},
    {"id": "product.user_identity_group_scope_packet", "name": "User Identity Group Scope Packet", "cat": "context_verification", "score": 50, "sources": ["mixpanel.identity_management", "mixpanel.javascript_sdk", "segment.track_spec", "firebase.analytics_user_properties"], "one": "Resolve product identities with anonymous ID, user ID, group/account ID, alias/merge rules, user properties, conflict evidence, and privacy policy.", "problem": "Agents need identity receipts before joining product events, accounts, cohorts, or lifecycle state.", "receipts": ["identity_ref", "identifier_count", "group_ref", "conflict_count", "decision"], "forbidden": ["merge_distinct_users_or_groups_without_conflict_review", "join_events_without_identity_policy", "include_unapproved_personal_data"]},
    {"id": "product.activation_funnel_definition_packet", "name": "Activation Funnel Definition Packet", "cat": "benchmark_eval_harness", "score": 50, "sources": ["posthog.funnels", "mixpanel.funnels", "statsig.funnels", "ga4.data_api"], "one": "Define activation funnels with ordered steps, conversion window, population, exclusions, identity rules, success metric, and caveats.", "problem": "Agents need funnel-definition receipts before diagnosing activation or proposing onboarding changes.", "receipts": ["funnel_ref", "step_count", "window_ref", "population_ref", "decision"], "forbidden": ["claim_activation_without_funnel_definition_and_window", "mix_identity_rules_across_steps", "hide_exclusion_or_sample_caveat"]},
    {"id": "product.onboarding_checklist_milestone_packet", "name": "Onboarding Checklist Milestone Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["firebase.in_app_messaging", "posthog.funnels", "mixpanel.funnels"], "one": "Track onboarding checklist milestones with required events, completion rules, reminders, eligibility, owner, and user-visible state.", "problem": "Agents need milestone receipts before nudging users or updating onboarding status.", "receipts": ["checklist_ref", "milestone_count", "completion_rule_hash", "nudge_status", "decision"], "forbidden": ["mark_onboarding_complete_without_required_events", "nudge_user_without_eligibility_and_frequency_review", "hide_blocked_or_skipped_milestone"]},
    {"id": "product.first_value_event_packet", "name": "First Value Event Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["posthog.funnels", "mixpanel.funnels", "firebase.analytics_events"], "one": "Define first-value events with product area, qualifying event, property filters, time-to-value window, cohort, exclusions, and source query.", "problem": "Agents need first-value receipts before optimizing onboarding, activation, or trial health.", "receipts": ["first_value_ref", "event_name", "window_ref", "cohort_ref", "decision"], "forbidden": ["optimize_time_to_value_without_event_definition", "count_non_qualifying_events", "hide_exclusion_or_instrumentation_gap"]},
    {"id": "product.feature_adoption_metric_packet", "name": "Feature Adoption Metric Packet", "cat": "data_validation", "score": 49, "sources": ["posthog.product_analytics", "mixpanel.javascript_sdk", "firebase.analytics_events", "statsig.feature_flags"], "one": "Define feature adoption metrics with exposure event, usage event, eligible population, frequency threshold, account/user rollup, and caveats.", "problem": "Agents need adoption receipts before declaring a feature adopted or recommending investment.", "receipts": ["feature_ref", "exposure_event", "usage_event", "eligible_population_ref", "decision"], "forbidden": ["claim_feature_adoption_without_exposure_and_usage_events", "mix_user_and_account_rollups_without_policy", "ignore_ineligible_or_internal_users"]},
    {"id": "product.feature_flag_rollout_readiness_packet", "name": "Feature Flag Rollout Readiness Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["posthog.feature_flags", "statsig.feature_flags", "launchdarkly.flags", "firebase.remote_config"], "one": "Gate rollout changes with flag state, targeting, percentage, environments, owner, guardrail metrics, rollback plan, and approval.", "problem": "Agents need rollout-readiness receipts before changing feature flags or remote configuration.", "receipts": ["flag_ref", "environment", "rollout_percentage", "guardrail_count", "decision"], "forbidden": ["change_flag_or_remote_config_without_guardrails_and_rollback", "target_unreviewed_segment", "skip_environment_or_owner_review"]},
    {"id": "product.in_app_message_targeting_packet", "name": "In-App Message Targeting Packet", "cat": "sales_marketing_ops", "score": 49, "sources": ["firebase.in_app_messaging", "firebase.analytics_user_properties", "posthog.surveys"], "one": "Gate in-app messages with audience, trigger event, eligibility, frequency cap, copy, deep link, suppression, and owner approval.", "problem": "Agents need targeting receipts before showing in-product prompts, messages, surveys, or nudges.", "receipts": ["message_ref", "audience_ref", "trigger_event", "frequency_status", "decision"], "forbidden": ["show_in_app_message_without_targeting_and_frequency_review", "interrupt_ineligible_user", "use_broken_deep_link_or_unapproved_copy"]},
    {"id": "product.product_tour_step_integrity_packet", "name": "Product Tour Step Integrity Packet", "cat": "data_validation", "score": 48, "sources": ["firebase.in_app_messaging", "posthog.funnels", "mixpanel.funnels"], "one": "Validate product tour steps with entry rule, UI target, completion event, skip/exit path, deep link, localization state, and broken-step checks.", "problem": "Agents need tour integrity receipts before changing onboarding tours or guides.", "receipts": ["tour_ref", "step_count", "broken_step_count", "completion_event_count", "decision"], "forbidden": ["publish_tour_with_missing_ui_target_or_completion_event", "trap_user_without_skip_or_exit_path", "hide_localization_or_deep_link_failure"]},
    {"id": "product.nudge_frequency_fatigue_packet", "name": "Nudge Frequency Fatigue Packet", "cat": "security_compliance", "score": 49, "sources": ["firebase.in_app_messaging", "posthog.surveys", "mixpanel.cohorts"], "one": "Check product nudge fatigue with recent prompts, channels, dismissed messages, cohort, engagement, frequency caps, quiet windows, and exception policy.", "problem": "Agents need fatigue receipts before adding more in-product prompts or onboarding nudges.", "receipts": ["user_or_cohort_ref", "recent_nudge_count", "dismissal_rate", "cap_status", "decision"], "forbidden": ["show_nudge_after_frequency_cap_or_quiet_window", "ignore_dismissals_or_low_engagement", "hide_cross_channel_prompt_history"]},
    {"id": "product.retention_cohort_definition_packet", "name": "Retention Cohort Definition Packet", "cat": "benchmark_eval_harness", "score": 50, "sources": ["posthog.retention", "mixpanel.retention", "statsig.retention", "ga4.data_api"], "one": "Define retention cohorts with entry event, return event, period, identity scope, exclusions, account/user rollup, and source query receipt.", "problem": "Agents need retention cohort receipts before explaining retention or proposing lifecycle changes.", "receipts": ["cohort_ref", "entry_event", "return_event", "period", "decision"], "forbidden": ["claim_retention_without_cohort_definition_and_query", "mix_user_and_account_retention_without_policy", "hide_instrumentation_or_sample_gap"]},
    {"id": "product.churn_risk_signal_packet", "name": "Churn Risk Signal Packet", "cat": "notification_alerting", "score": 48, "sources": ["posthog.retention", "mixpanel.retention", "statsig.retention"], "one": "Detect churn risk from declining usage, missing core events, account inactivity, support/survey signals, segment, owner, and recommended intervention.", "problem": "Agents need churn-risk receipts before routing success alerts or product nudges.", "receipts": ["account_or_user_ref", "signal_count", "recency_window", "intervention_ref", "decision"], "forbidden": ["escalate_churn_risk_without_usage_baseline_and_segment", "ignore_internal_or_ineligible_accounts", "hide_conflicting_positive_signal"]},
    {"id": "product.user_segment_cohort_sync_packet", "name": "User Segment Cohort Sync Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["mixpanel.cohorts", "statsig.segments", "firebase.analytics_user_properties", "segment.protocols"], "one": "Sync product cohorts and segments with criteria, membership count, destination, sync cadence, privacy policy, drift checks, and rollback plan.", "problem": "Agents need sync receipts before using cohorts for targeting, flags, experiments, or messaging.", "receipts": ["segment_ref", "criteria_hash", "membership_count", "destination_count", "decision"], "forbidden": ["sync_segment_without_criteria_privacy_and_destination_review", "target_stale_or_drifted_cohort", "overwrite_destination_membership_without_rollback"]},
    {"id": "product.product_survey_feedback_packet", "name": "Product Survey Feedback Packet", "cat": "customer_support", "score": 48, "sources": ["posthog.surveys", "firebase.in_app_messaging", "mixpanel.cohorts"], "one": "Collect survey feedback with target cohort, question schema, trigger, response, consent, sentiment/theme extraction, source link, and follow-up owner.", "problem": "Agents need survey receipts before summarizing user feedback or creating product follow-up tasks.", "receipts": ["survey_ref", "response_count", "theme_count", "followup_owner_ref", "decision"], "forbidden": ["summarize_feedback_without_question_schema_and_source", "collect_response_without_targeting_and_consent_review", "hide_low_response_or_sampling_bias"]},
    {"id": "product.session_replay_privacy_review_packet", "name": "Session Replay Privacy Review Packet", "cat": "security_compliance", "score": 49, "sources": ["posthog.session_replay", "posthog.product_analytics", "segment.protocols"], "one": "Review session replay use with masking, sampling, retention, sensitive-field policy, cohort, access controls, and analysis purpose.", "problem": "Agents need privacy receipts before using behavioral recordings as evidence.", "receipts": ["replay_policy_ref", "masking_status", "sampling_rate", "access_policy_ref", "decision"], "forbidden": ["inspect_session_replay_without_masking_and_access_policy", "capture_sensitive_fields", "use_replay_for_unapproved_purpose"]},
    {"id": "product.path_analysis_dropoff_packet", "name": "Path Analysis Dropoff Packet", "cat": "context_verification", "score": 48, "sources": ["posthog.product_analytics", "mixpanel.funnels", "ga4.data_api"], "one": "Analyze product paths and dropoffs with start event, destination, path depth, population, exclusions, sample size, and source query caveats.", "problem": "Agents need path-analysis receipts before recommending navigation, UX, or onboarding changes.", "receipts": ["path_ref", "start_event", "dropoff_step", "sample_size", "decision"], "forbidden": ["recommend_ux_change_without_path_query_and_sample_caveat", "mix_paths_across_inconsistent_populations", "hide_tracking_gap_or_bot_internal_traffic"]},
    {"id": "product.lifecycle_stage_transition_packet", "name": "Lifecycle Stage Transition Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["posthog.funnels", "mixpanel.cohorts", "firebase.analytics_user_properties"], "one": "Gate lifecycle transitions with activation, adoption, retention, expansion, or risk criteria, required events, owner, destination sync, and audit receipt.", "problem": "Agents need stage-transition receipts before changing user/account lifecycle labels or actions.", "receipts": ["user_or_account_ref", "from_stage", "to_stage", "criteria_hash", "decision"], "forbidden": ["change_lifecycle_stage_without_required_events_and_owner", "skip_destination_sync_or_audit", "hide_conflicting_stage_signal"]},
    {"id": "product.self_serve_upgrade_prompt_packet", "name": "Self Serve Upgrade Prompt Packet", "cat": "human_approval_review", "score": 48, "sources": ["firebase.in_app_messaging", "posthog.feature_flags", "mixpanel.cohorts"], "one": "Review upgrade prompts with eligibility, usage threshold, entitlement gap, cohort, copy, pricing caveat, frequency, suppression, and approval.", "problem": "Agents need upgrade-prompt receipts before surfacing monetization nudges inside the product.", "receipts": ["prompt_ref", "cohort_ref", "threshold_ref", "approver_ref", "decision"], "forbidden": ["show_upgrade_prompt_without_eligibility_and_pricing_review", "target_existing_paid_or_suppressed_user", "overprompt_after_dismissal_or_frequency_cap"]},
    {"id": "product.trial_onboarding_health_packet", "name": "Trial Onboarding Health Packet", "cat": "notification_alerting", "score": 49, "sources": ["posthog.funnels", "mixpanel.retention", "firebase.in_app_messaging"], "one": "Score trial onboarding health with activation events, time remaining, blocked steps, usage trend, invite/collaboration state, owner, and intervention.", "problem": "Agents need trial-health receipts before routing success actions or in-app help.", "receipts": ["trial_ref", "activation_status", "days_remaining", "blocked_step_count", "decision"], "forbidden": ["route_trial_intervention_without_activation_and_time_context", "ignore_blocked_steps_or_invite_state", "hide_low_confidence_usage_signal"]},
    {"id": "product.feature_request_signal_packet", "name": "Feature Request Signal Packet", "cat": "customer_support", "score": 47, "sources": ["posthog.surveys", "posthog.product_analytics", "mixpanel.cohorts"], "one": "Convert product feedback into feature-request signals with user/account context, usage evidence, segment, frequency, revenue/plan caveat, and product owner.", "problem": "Agents need request-signal receipts before creating roadmap or backlog items from feedback.", "receipts": ["request_signal_ref", "user_or_account_ref", "evidence_count", "segment_ref", "decision"], "forbidden": ["create_roadmap_item_without_feedback_and_usage_evidence", "hide_low_frequency_or_segment_bias", "treat_single_request_as_validated_demand"]},
    {"id": "product.release_impact_analysis_packet", "name": "Release Impact Analysis Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["posthog.feature_flags", "launchdarkly.flags", "ga4.data_api", "mixpanel.funnels"], "one": "Analyze release impact with feature flag state, exposure cohort, pre/post windows, activation/adoption/retention metrics, guardrails, and caveats.", "problem": "Agents need release-impact receipts before declaring a launch successful or harmful.", "receipts": ["release_ref", "exposure_count", "metric_count", "window_ref", "decision"], "forbidden": ["declare_release_impact_without_exposure_and_pre_post_windows", "ignore_guardrail_or_rollout_state", "compare_different_populations_without_caveat"]},
    {"id": "product.experiment_exposure_to_metric_packet", "name": "Experiment Exposure To Metric Packet", "cat": "data_validation", "score": 49, "sources": ["statsig.experiments", "firebase.ab_testing", "launchdarkly.experiments", "optimizely.experiments"], "one": "Link experiment exposure to metrics with unit, variant, assignment time, exposure event, metric window, guardrails, dedupe, and analysis caveats.", "problem": "Agents need exposure-to-metric receipts before interpreting product experiments.", "receipts": ["experiment_ref", "exposure_count", "metric_ref", "guardrail_count", "decision"], "forbidden": ["analyze_experiment_without_exposure_to_metric_linkage", "mix_assignment_units_or_metric_windows", "ignore_guardrail_or_sample_ratio_issue"]},
    {"id": "product.activation_scorecard_packet", "name": "Activation Scorecard Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["posthog.funnels", "mixpanel.funnels", "statsig.funnels", "firebase.analytics_events"], "one": "Build activation scorecards with first-value events, funnel conversion, time-to-value, blocked steps, segment breakdown, trend, and recommendation receipt.", "problem": "Agents need activation scorecards before prioritizing onboarding changes.", "receipts": ["scorecard_ref", "funnel_ref", "metric_count", "segment_count", "decision"], "forbidden": ["prioritize_onboarding_change_without_scorecard_evidence", "hide_segment_or_time_to_value_caveat", "mix_instrumentation_versions"]},
    {"id": "product.product_qualified_lead_packet", "name": "Product Qualified Lead Packet", "cat": "sales_marketing_ops", "score": 49, "sources": ["posthog.product_analytics", "mixpanel.cohorts", "segment.track_spec", "ga4.data_api"], "one": "Prepare PQL handoffs with usage threshold, account/user identity, activation status, feature adoption, intent signal, plan/entitlement caveat, owner route, and SLA.", "problem": "Agents need product-qualified lead receipts before sales or success outreach.", "receipts": ["pql_ref", "account_or_user_ref", "threshold_ref", "owner_ref", "decision"], "forbidden": ["handoff_pql_without_usage_threshold_and_identity_receipt", "target_ineligible_or_suppressed_account", "hide_entitlement_or_existing_customer_caveat"]},
    {"id": "product.plg_operating_review_packet", "name": "PLG Operating Review Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["posthog.product_analytics", "mixpanel.retention", "statsig.funnels", "ga4.data_api"], "one": "Assemble PLG operating reviews with activation, adoption, retention, PQLs, experiments, in-app messages, guardrails, source links, and decision log.", "problem": "Agents need source-backed PLG review packets before recommending roadmap, growth, or go-to-market actions.", "receipts": ["review_ref", "metric_count", "experiment_count", "recommendation_count", "decision"], "forbidden": ["recommend_plg_action_without_source_backed_operating_review", "hide_metric_definition_or_identity_caveat", "mix_unreviewed_experiment_and_observational_results"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "product analytics events, cohorts, lifecycle stages, or PQLs interpreted without event taxonomy, identity policy, user/account rollup, source query, and privacy receipts", "url": URLS["segment.protocols"], "reason": "Bad analytics foundations corrupt activation, adoption, retention, PQL, and product-growth decisions.", "risk": "privacy", "safe_alternative": "Use event taxonomy, identity scope, activation funnel, retention cohort, and PQL packets."},
    {"item": "feature flags, remote config, rollout percentages, or experiment variants changed without owner, environment, guardrails, rollback plan, exposure tracking, and approval receipts", "url": URLS["launchdarkly.flags"], "reason": "Product behavior changes can break user workflows and distort experiment evidence.", "risk": "destructive", "safe_alternative": "Use feature flag rollout readiness, release impact, and experiment exposure-to-metric packets."},
    {"item": "in-app messages, onboarding nudges, product tours, surveys, or upgrade prompts targeted without eligibility, frequency caps, suppression, copy review, and user-visible state receipts", "url": URLS["firebase.in_app_messaging"], "reason": "In-product prompts can degrade user experience or create unfair monetization pressure.", "risk": "unsafe", "safe_alternative": "Use in-app message targeting, product tour integrity, nudge fatigue, survey feedback, and upgrade prompt packets."},
    {"item": "session replay or behavioral recording inspected without masking, sampling, retention, access-control, sensitive-field, and approved-purpose receipts", "url": URLS["posthog.session_replay"], "reason": "Behavioral recordings can expose sensitive user behavior if privacy controls are missing.", "risk": "privacy", "safe_alternative": "Use session replay privacy review packets with strict masking and purpose controls."},
    {"item": "activation, retention, adoption, churn, release impact, or PLG operating-review claims made without cohort definitions, conversion windows, metric definitions, sample caveats, and source links", "url": URLS["posthog.retention"], "reason": "Product analytics conclusions are easy to overstate when measurement scope and caveats are omitted.", "risk": "unsafe", "safe_alternative": "Use activation scorecard, retention cohort, churn risk, release impact, and PLG operating review packets."},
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
    marker = "## Batch 61 - Product analytics, onboarding, activation funnels, feature adoption, in-app messaging, retention, and product-led growth workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for PostHog product analytics/funnels/retention/feature flags/surveys/session replay, Mixpanel tracking/funnels/retention/cohorts/identity, Statsig funnels/retention/feature flags/experiments/segments, Firebase Analytics/In-App Messaging/A/B Testing/Remote Config, Segment tracking/protocols, GA4 Data API, LaunchDarkly flags/experiments, and Optimizely experimentation workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["activation funnel governance workflow", "feature flag rollout governance workflow", "in-app nudge targeting workflow", "PQL handoff workflow", "PLG operating review workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["product event taxonomy validator endpoint", "activation scorecard endpoint", "feature rollout preflight endpoint", "PQL handoff endpoint", "cohort retention report endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["product analytics cohort sync worker", "activation funnel aggregation worker", "retention cohort analysis worker", "feature adoption metric worker", "PLG operating review worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["activation funnel caveat writer", "feature rollout reviewer", "product nudge fatigue reviewer", "PQL handoff reviewer", "PLG operating review summarizer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["product event taxonomy MCP tool", "activation funnel MCP tool", "feature flag rollout MCP tool", "retention cohort MCP tool", "PQL handoff MCP tool"])
    write_json(ROOT / "catalog" / "product-growth-patterns.json", {"schema": "common-capability-actions.product_growth_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "product-growth-worker-actions.md").write_text(f"""# Product Analytics, Onboarding, Activation, Adoption, Retention, And Product-Led Growth Worker Actions

Batch completed: `{NOW}`

This slice adds event taxonomy, identity/group scope, activation funnels,
onboarding milestones, first-value events, feature adoption metrics, feature
flag rollout readiness, in-app messaging, product tours, nudge fatigue,
retention cohorts, churn-risk signals, segment/cohort sync, product surveys,
session replay privacy, path/dropoff analysis, lifecycle stage transitions,
self-serve upgrade prompts, trial onboarding health, feature-request signals,
release impact analysis, experiment exposure-to-metric linkage, activation
scorecards, PQL handoffs, and PLG operating reviews.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Product analytics should be governed at the event taxonomy, identity,
  cohort, funnel, and metric-definition layer before agents draw conclusions.
- Feature flags, remote configuration, and experiment variants need guardrails,
  exposure tracking, rollback plans, and owner approval before runtime changes.
- In-app messages, tours, nudges, surveys, and upgrade prompts are
  user-visible actions that need eligibility, frequency, copy, suppression, and
  approval receipts.
- PLG workflows should connect activation, adoption, retention, churn, PQL, and
  release-impact evidence into operating reviews rather than isolated metrics.

## Honest Gaps

- No package was installed and no PostHog, Mixpanel, Statsig, Firebase,
  Segment, Google Analytics, LaunchDarkly, Optimizely, cloud resource, paid API,
  secret, browser, container, or production product analytics system was
  executed or called by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local product analytics integration is
  configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "product-growth.md"
    marker = "## Batch 61 Expansion"
    text = path.read_text() if path.exists() else "# Product Analytics / Onboarding / Activation / Retention / Product-Led Growth Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Analytics foundations: event taxonomy, identity/group scope, lifecycle stage
  transitions, segment/cohort sync, and source-backed query receipts.
- Activation and adoption: funnels, onboarding milestones, first-value events,
  feature adoption metrics, trial health, activation scorecards, and PQL
  handoffs.
- In-product experience governance: feature flag rollout readiness, in-app
  message targeting, product tours, nudge fatigue, surveys, session replay
  privacy, and self-serve upgrade prompts.
- PLG operating loops: retention cohorts, churn-risk signals, path/dropoff
  analysis, release impact, experiment exposure-to-metric linkage, feature
  request signals, and PLG operating reviews.

Representative Batch 61 action IDs:

{action_ids}

Primary Batch 61 report:

```text
/home/username/code_projects/common-capability-actions/reports/product-growth-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: sixty-one bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 61 added product analytics, onboarding, activation funnels, feature
adoption, in-app messaging, retention, and product-led growth workflow actions.
High-fit additions include event taxonomy governance, user identity/group
scope, activation funnels, onboarding milestones, first-value events, feature
adoption metrics, feature flag rollout readiness, in-app message targeting,
product tour integrity, nudge fatigue, retention cohorts, churn-risk signals,
segment/cohort sync, product surveys, session replay privacy, path/dropoff
analysis, lifecycle stage transitions, self-serve upgrade prompts, trial
health, feature request signals, release impact, experiment exposure-to-metric
linkage, activation scorecards, PQL handoffs, and PLG operating reviews.

Strategic finding:

Teleon should treat product-led growth as governed product-changing work.
Analytics conclusions, rollout changes, in-product nudges, lifecycle state,
PQL handoffs, and PLG operating reviews require event taxonomy, identity,
privacy, guardrail, cohort, source-query, and approval receipts before agents
act.

No packages were installed. No PostHog, Mixpanel, Statsig, Firebase, Segment,
Google Analytics, LaunchDarkly, Optimizely, cloud resource, paid API, secret,
browser, container, or production product analytics system was used by this
batch.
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
        "PostHog, Mixpanel, Statsig, Firebase, Segment, and GA4 docs for product analytics events, funnels, retention, cohorts, identity, surveys, and in-app messaging",
        "LaunchDarkly, PostHog, Statsig, Firebase Remote Config, Firebase A/B Testing, and Optimizely docs for feature flags, rollouts, experiments, variants, exposure, and guardrail workflows",
        "Product-led growth workflows covering activation scorecards, trial health, PQL handoffs, churn-risk signals, self-serve upgrade prompts, and PLG operating reviews",
    ]
    state["batch_61"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/product-growth-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_61"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 61 - Product analytics, onboarding, activation funnels, feature adoption, in-app messaging, retention, and product-led growth workflows"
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
- Added `catalog/product-growth-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/product-growth-worker-actions.md`.
- Added `use-cases/product-growth.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Product analytics require event taxonomy, identity, group/account rollup,
  source query, and privacy receipts before agents interpret metrics.
- Feature flags, remote config, and experiments need owner, environment,
  guardrail, exposure, rollback, and approval receipts before product changes.
- In-app nudges, tours, surveys, and upgrade prompts need eligibility,
  frequency, suppression, copy, and user-visible state receipts.
- PLG workflows should tie activation, retention, adoption, churn, PQLs,
  experiments, and release impact into one governed operating-review loop.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No product analytics platform, feature flag platform, experimentation
  platform, cloud resource, paid API, secret, browser, container, or production
  system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 61" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 61

Completed product analytics, onboarding, activation funnels, feature adoption,
in-app messaging, retention, and product-led growth workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/product-growth-worker-actions.md
```

New high-fit product-growth candidates:

- `product.event_taxonomy_governance_packet`
- `product.user_identity_group_scope_packet`
- `product.activation_funnel_definition_packet`
- `product.feature_flag_rollout_readiness_packet`
- `product.retention_cohort_definition_packet`
- `product.session_replay_privacy_review_packet`
- `product.experiment_exposure_to_metric_packet`
- `product.activation_scorecard_packet`
- `product.product_qualified_lead_packet`
- `product.plg_operating_review_packet`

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
