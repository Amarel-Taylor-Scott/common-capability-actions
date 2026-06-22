# Product Analytics And Growth Worker Actions

Batch completed: `2026-06-09T17:25:00Z`

This slice catalogs product analytics, feature-flag, experimentation,
notification, audience-sync, personalization, and recommendation worker actions
that can become Teleon CapabilityTasks.

## Sources

- Feature flags: https://posthog.com/docs/feature-flags
- Capture events: https://posthog.com/docs/product-analytics/capture-events
- Flag variations: https://launchdarkly.com/docs/home/flags/variations
- Progressive rollouts: https://launchdarkly.com/docs/home/releases/progressive-rollouts
- Evaluation API: https://openfeature.dev/docs/reference/concepts/evaluation-api/
- GrowthBook Documentation: https://docs.growthbook.io/
- Statsig Docs: https://docs.statsig.com/
- OneSignal Docs: https://documentation.onesignal.com/docs
- Create message API: https://documentation.onesignal.com/reference/create-message
- RudderStack JavaScript SDK: https://www.rudderstack.com/docs/sources/event-streams/sdks/rudderstack-javascript-sdk/
- How Amazon Personalize works: https://docs.aws.amazon.com/personalize/latest/dg/how-it-works.html
- Firebase Remote Config: https://firebase.google.com/docs/remote-config
- Feature toggles: https://docs.getunleash.io/reference/feature-toggles

## New Actions

- `product.event_ingest_normalize` (49/50): Receive product analytics events, validate required fields, normalize identity/context, and emit a durable event receipt.
- `product.identity_alias_merge_receipt` (48/50): Link anonymous, device, account, and user identifiers under an approved alias policy with before/after identity graph receipts.
- `product.group_account_link_receipt` (47/50): Attach a user or event stream to an organization, workspace, team, or account group with source and policy receipts.
- `product.consent_privacy_filter` (50/50): Filter analytics, notification, audience, and personalization events against consent, suppression, and destination allowlist policy.
- `product.feature_flag_snapshot` (49/50): Snapshot feature flag definitions, targeting rules, variations, owners, environments, and lifecycle metadata into an auditable manifest.
- `product.flag_evaluation_receipt` (50/50): Evaluate a feature flag for a subject/context and emit variation, reason, rule, policy version, and fallback receipts.
- `product.flag_rollout_policy_check` (49/50): Evaluate proposed percentage, segment, environment, and blast-radius changes before rollout or progressive release.
- `product.stale_flag_review_route` (47/50): Detect stale, orphaned, fully rolled out, or ownerless flags and create cleanup review packets with usage evidence.
- `product.experiment_assignment_receipt` (50/50): Assign a subject to an experiment variant with seed, bucketing unit, eligibility, exposure, and exclusion receipts.
- `product.experiment_exposure_event_validate` (48/50): Validate exposure events against assignment records, experiment version, bucketing unit, and dedupe rules.
- `product.experiment_guardrail_metric_snapshot` (49/50): Snapshot experiment primary, secondary, and guardrail metrics with windows, denominator definitions, lineage, and freshness receipts.
- `product.sample_ratio_mismatch_check` (49/50): Check assigned and exposed experiment populations for sample-ratio mismatch against expected allocation and eligibility policy.
- `product.experiment_stop_decision_pack` (48/50): Assemble a stop, ship, rollback, continue, or ramp decision packet with metric snapshots, SRM, guardrails, novelty, and approval routing.
- `product.cohort_membership_refresh` (48/50): Recompute cohort or segment membership from versioned rules, consent policy, identity graph, and source data freshness receipts.
- `product.funnel_conversion_snapshot` (47/50): Compute a versioned funnel snapshot with steps, conversion rates, exclusions, filters, time window, and lineage receipts.
- `product.retention_cohort_snapshot` (47/50): Compute retention cohorts by signup/event window with denominator, activity definition, censoring, and lineage receipts.
- `product.notification_preference_gate` (50/50): Check channel opt-in, topic subscription, suppression, quiet hours, frequency caps, and campaign policy before a notification send.
- `product.notification_send_dry_run` (49/50): Render and validate a proposed notification send without delivery, recording audience count, template variables, links, and policy decisions.
- `product.campaign_audience_sync_gate` (48/50): Validate and sync an approved audience to a messaging, ads, CRM, or experimentation destination with consent and diff receipts.
- `product.recommendation_candidate_batch` (48/50): Generate recommendation candidates from approved datasets or item catalogs with eligibility, filter, model, and freshness receipts.
- `product.recommendation_feedback_ingest` (48/50): Ingest impressions, clicks, conversions, dismissals, and negative feedback from recommendations with attribution and dedupe receipts.

## Highest-Fit Candidates

- `product.consent_privacy_filter` - Consent Privacy Filter
- `product.experiment_assignment_receipt` - Experiment Assignment Receipt
- `product.flag_evaluation_receipt` - Flag Evaluation Receipt
- `product.notification_preference_gate` - Notification Preference Gate
- `product.event_ingest_normalize` - Product Event Ingest Normalize
- `product.experiment_guardrail_metric_snapshot` - Experiment Guardrail Metric Snapshot
- `product.feature_flag_snapshot` - Feature Flag Snapshot
- `product.flag_rollout_policy_check` - Flag Rollout Policy Check
- `product.notification_send_dry_run` - Notification Send Dry Run
- `product.sample_ratio_mismatch_check` - Sample Ratio Mismatch Check
- `product.campaign_audience_sync_gate` - Campaign Audience Sync Gate
- `product.cohort_membership_refresh` - Cohort Membership Refresh

## Teleon Takeaways

- Product analytics should be modeled as receipt-backed event, identity, group,
  cohort, metric, and experiment workers rather than free-form agent analysis.
- Feature flags and remote config need evaluation receipts, rollout policy
  gates, stale-flag review loops, owner metadata, guardrail checks, and
  approval routing before production mutation.
- Experiments need assignment, exposure, guardrail, SRM, metric snapshot, and
  decision-pack capabilities before agents recommend stop, ship, ramp, or
  rollback.
- Growth messaging and audience export need hard consent, preference,
  suppression, frequency-cap, destination allowlist, dry-run, and approval
  gates.
- Recommendation systems need dataset, candidate, filter, feedback, and
  objective receipts before personalization becomes agent-controlled.

## Honest Gaps

- No analytics, flag, notification, recommendation, cloud, K8s, or paid
  provider APIs were called.
- No packages were installed and no production cohorts, notifications,
  experiments, flags, or recommendations were modified.
- Sources were used as public documentation starting points, not as proof that
  any vendor integration is implemented locally.
