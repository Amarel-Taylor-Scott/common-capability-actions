# Product Analytics, Onboarding, Activation, Adoption, Retention, And Product-Led Growth Worker Actions

Batch completed: `2026-06-10T02:44:13Z`

This slice adds event taxonomy, identity/group scope, activation funnels,
onboarding milestones, first-value events, feature adoption metrics, feature
flag rollout readiness, in-app messaging, product tours, nudge fatigue,
retention cohorts, churn-risk signals, segment/cohort sync, product surveys,
session replay privacy, path/dropoff analysis, lifecycle stage transitions,
self-serve upgrade prompts, trial onboarding health, feature-request signals,
release impact analysis, experiment exposure-to-metric linkage, activation
scorecards, PQL handoffs, and PLG operating reviews.

## Sources

- PostHog Product Analytics: https://posthog.com/docs/product-analytics
- PostHog Funnels: https://posthog.com/docs/product-analytics/funnels
- PostHog Retention: https://posthog.com/docs/product-analytics/retention
- PostHog Feature Flags: https://posthog.com/docs/feature-flags
- PostHog Surveys: https://posthog.com/docs/surveys
- PostHog Session Replay: https://posthog.com/docs/session-replay
- Mixpanel JavaScript SDK: https://docs.mixpanel.com/docs/tracking-methods/sdks/javascript
- Mixpanel Funnels: https://docs.mixpanel.com/docs/reports/funnels
- Mixpanel Retention: https://docs.mixpanel.com/docs/reports/retention
- Mixpanel Cohorts: https://docs.mixpanel.com/docs/users/cohorts
- Mixpanel Identity Management: https://docs.mixpanel.com/docs/tracking-methods/id-management
- Statsig Funnel Analysis: https://docs.statsig.com/product-analytics/funnels
- Statsig Retention Analysis: https://docs.statsig.com/product-analytics/retention
- Statsig Feature Gates: https://docs.statsig.com/feature-flags/overview
- Statsig Experiments: https://docs.statsig.com/experiments/overview
- Statsig Segments: https://docs.statsig.com/segments/overview
- Firebase Analytics Events: https://firebase.google.com/docs/analytics/events
- Firebase Analytics User Properties: https://firebase.google.com/docs/analytics/user-properties
- Firebase In-App Messaging: https://firebase.google.com/docs/in-app-messaging/get-started
- Firebase A/B Testing: https://firebase.google.com/docs/ab-testing
- Firebase Remote Config: https://firebase.google.com/docs/remote-config
- Segment Track Spec: https://segment.com/docs/connections/spec/track/
- Segment Protocols Overview: https://segment.com/docs/protocols/
- Google Analytics Data API: https://developers.google.com/analytics/devguides/reporting/data/v1
- LaunchDarkly Feature Flags: https://launchdarkly.com/docs/home/flags
- LaunchDarkly Experimentation Documentation: https://launchdarkly.com/docs/home/releases/experiments
- Optimizely Full Stack Experimentation Create Experiment: https://docs.developers.optimizely.com/full-stack-experimentation/docs/create-an-experiment

## New Actions

- `product.event_taxonomy_governance_packet` (50/50): Govern product event names, properties, owners, examples, destinations, versioning, validation rules, and deprecation policy.
- `product.user_identity_group_scope_packet` (50/50): Resolve product identities with anonymous ID, user ID, group/account ID, alias/merge rules, user properties, conflict evidence, and privacy policy.
- `product.activation_funnel_definition_packet` (50/50): Define activation funnels with ordered steps, conversion window, population, exclusions, identity rules, success metric, and caveats.
- `product.onboarding_checklist_milestone_packet` (49/50): Track onboarding checklist milestones with required events, completion rules, reminders, eligibility, owner, and user-visible state.
- `product.first_value_event_packet` (49/50): Define first-value events with product area, qualifying event, property filters, time-to-value window, cohort, exclusions, and source query.
- `product.feature_adoption_metric_packet` (49/50): Define feature adoption metrics with exposure event, usage event, eligible population, frequency threshold, account/user rollup, and caveats.
- `product.feature_flag_rollout_readiness_packet` (50/50): Gate rollout changes with flag state, targeting, percentage, environments, owner, guardrail metrics, rollback plan, and approval.
- `product.in_app_message_targeting_packet` (49/50): Gate in-app messages with audience, trigger event, eligibility, frequency cap, copy, deep link, suppression, and owner approval.
- `product.product_tour_step_integrity_packet` (48/50): Validate product tour steps with entry rule, UI target, completion event, skip/exit path, deep link, localization state, and broken-step checks.
- `product.nudge_frequency_fatigue_packet` (49/50): Check product nudge fatigue with recent prompts, channels, dismissed messages, cohort, engagement, frequency caps, quiet windows, and exception policy.
- `product.retention_cohort_definition_packet` (50/50): Define retention cohorts with entry event, return event, period, identity scope, exclusions, account/user rollup, and source query receipt.
- `product.churn_risk_signal_packet` (48/50): Detect churn risk from declining usage, missing core events, account inactivity, support/survey signals, segment, owner, and recommended intervention.
- `product.user_segment_cohort_sync_packet` (48/50): Sync product cohorts and segments with criteria, membership count, destination, sync cadence, privacy policy, drift checks, and rollback plan.
- `product.product_survey_feedback_packet` (48/50): Collect survey feedback with target cohort, question schema, trigger, response, consent, sentiment/theme extraction, source link, and follow-up owner.
- `product.session_replay_privacy_review_packet` (49/50): Review session replay use with masking, sampling, retention, sensitive-field policy, cohort, access controls, and analysis purpose.
- `product.path_analysis_dropoff_packet` (48/50): Analyze product paths and dropoffs with start event, destination, path depth, population, exclusions, sample size, and source query caveats.
- `product.lifecycle_stage_transition_packet` (49/50): Gate lifecycle transitions with activation, adoption, retention, expansion, or risk criteria, required events, owner, destination sync, and audit receipt.
- `product.self_serve_upgrade_prompt_packet` (48/50): Review upgrade prompts with eligibility, usage threshold, entitlement gap, cohort, copy, pricing caveat, frequency, suppression, and approval.
- `product.trial_onboarding_health_packet` (49/50): Score trial onboarding health with activation events, time remaining, blocked steps, usage trend, invite/collaboration state, owner, and intervention.
- `product.feature_request_signal_packet` (47/50): Convert product feedback into feature-request signals with user/account context, usage evidence, segment, frequency, revenue/plan caveat, and product owner.
- `product.release_impact_analysis_packet` (49/50): Analyze release impact with feature flag state, exposure cohort, pre/post windows, activation/adoption/retention metrics, guardrails, and caveats.
- `product.experiment_exposure_to_metric_packet` (49/50): Link experiment exposure to metrics with unit, variant, assignment time, exposure event, metric window, guardrails, dedupe, and analysis caveats.
- `product.activation_scorecard_packet` (49/50): Build activation scorecards with first-value events, funnel conversion, time-to-value, blocked steps, segment breakdown, trend, and recommendation receipt.
- `product.product_qualified_lead_packet` (49/50): Prepare PQL handoffs with usage threshold, account/user identity, activation status, feature adoption, intent signal, plan/entitlement caveat, owner route, and SLA.
- `product.plg_operating_review_packet` (48/50): Assemble PLG operating reviews with activation, adoption, retention, PQLs, experiments, in-app messages, guardrails, source links, and decision log.

## Highest-Fit Candidates

- `product.activation_funnel_definition_packet` - Activation Funnel Definition Packet
- `product.event_taxonomy_governance_packet` - Event Taxonomy Governance Packet
- `product.feature_flag_rollout_readiness_packet` - Feature Flag Rollout Readiness Packet
- `product.retention_cohort_definition_packet` - Retention Cohort Definition Packet
- `product.user_identity_group_scope_packet` - User Identity Group Scope Packet
- `product.activation_scorecard_packet` - Activation Scorecard Packet
- `product.experiment_exposure_to_metric_packet` - Experiment Exposure To Metric Packet
- `product.feature_adoption_metric_packet` - Feature Adoption Metric Packet
- `product.first_value_event_packet` - First Value Event Packet
- `product.in_app_message_targeting_packet` - In-App Message Targeting Packet
- `product.lifecycle_stage_transition_packet` - Lifecycle Stage Transition Packet
- `product.nudge_frequency_fatigue_packet` - Nudge Frequency Fatigue Packet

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
