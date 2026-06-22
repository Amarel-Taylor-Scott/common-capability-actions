# Marketing Operations, Campaigns, Attribution, Lifecycle Messaging, Consent, Analytics, And Growth Experimentation Worker Actions

Batch completed: `2026-06-10T02:35:29Z`

This slice adds campaign intake, segmentation, consent/suppression gates,
email/SMS/push preflight, lifecycle flow boundaries, event tracking plans, UTM
taxonomy, conversion payloads, attribution reconciliation, landing-page form
capture, list hygiene, personalization review, experiment design and assignment
integrity, campaign performance reporting, deliverability health, creative
approval, frequency caps, cross-channel journey mapping, analytics identity
resolution, MQL handoff, privacy suppression, cohort retention analysis, and
growth hypothesis backlog governance.

## Sources

- HubSpot Marketing Email API Guide: https://developers.hubspot.com/docs/api-reference/marketing-emails-v3/guide
- HubSpot Marketing Forms API Guide: https://developers.hubspot.com/docs/api-reference/marketing-forms-v3/guide
- HubSpot Lists API Guide: https://developers.hubspot.com/docs/api-reference/crm-lists-v3/guide
- HubSpot Marketing Events API Guide: https://developers.hubspot.com/docs/api-reference/events-marketing-events-v3/guide
- Mailchimp Marketing API Campaigns: https://mailchimp.com/developer/marketing/api/campaigns/
- Mailchimp Marketing API Lists: https://mailchimp.com/developer/marketing/api/lists/
- Mailchimp Marketing API Reports: https://mailchimp.com/developer/marketing/api/reports/
- Klaviyo Campaigns API Overview: https://developers.klaviyo.com/en/reference/campaigns_api_overview
- Klaviyo Flows API Overview: https://developers.klaviyo.com/en/reference/flows_api_overview
- Klaviyo Profiles API Overview: https://developers.klaviyo.com/en/reference/profiles_api_overview
- Klaviyo Events API Overview: https://developers.klaviyo.com/en/reference/events_api_overview
- Braze Export Campaign Details Endpoint: https://www.braze.com/docs/api/endpoints/export/campaigns/get_campaign_details
- Braze Export Canvas Details Endpoint: https://www.braze.com/docs/api/endpoints/export/canvas/get_canvas_details
- Braze User Track Endpoint: https://www.braze.com/docs/api/endpoints/user_data/post_user_track
- Customer.io Track API: https://docs.customer.io/integrations/api/track/
- Customer.io App API Campaigns: https://docs.customer.io/api/app/#operation/listCampaigns
- Segment Track Spec: https://segment.com/docs/connections/spec/track/
- Segment Protocols Overview: https://segment.com/docs/protocols/
- Google Analytics 4 Measurement Protocol: https://developers.google.com/analytics/devguides/collection/protocol/ga4
- Google Analytics Data API: https://developers.google.com/analytics/devguides/reporting/data/v1
- Google Ads API Conversions Overview: https://developers.google.com/google-ads/api/docs/conversions/overview
- Meta Marketing API Conversions API: https://developers.facebook.com/docs/marketing-api/conversions-api/
- LinkedIn Marketing Conversions API: https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads-reporting/conversions-api?view=li-lms-2025-05
- Amplitude Experiment API: https://amplitude.com/docs/apis/experiment
- Optimizely Full Stack Experimentation Create Experiment: https://docs.developers.optimizely.com/full-stack-experimentation/docs/create-an-experiment
- LaunchDarkly Experimentation Documentation: https://launchdarkly.com/docs/home/releases/experiments

## New Actions

- `marketing.campaign_brief_intake_packet` (49/50): Normalize campaign briefs with objective, audience, channel, offer, owner, dates, creative, compliance needs, KPI, and approval state.
- `marketing.audience_segment_definition_packet` (50/50): Define target segments with list criteria, profile fields, inclusion/exclusion rules, suppression, estimated size, source handles, and owner review.
- `marketing.consent_suppression_gate` (50/50): Gate marketing actions with subscription status, consent source, unsubscribe, bounce, deletion, region, channel, suppression list, and policy decision.
- `marketing.email_campaign_preflight_packet` (49/50): Preflight email campaigns with subject/from/reply-to, audience, content links, personalization tokens, test send, suppression, schedule, and approval.
- `marketing.lifecycle_flow_entry_exit_packet` (49/50): Document lifecycle automation entry and exit rules with trigger events, audience, frequency, wait steps, exclusion rules, messages, and owner approval.
- `marketing.sms_push_channel_policy_packet` (49/50): Review SMS/push channel readiness with channel consent, quiet hours, region, frequency limits, copy length, deep links, opt-out, and approver.
- `marketing.event_tracking_plan_packet` (50/50): Create event tracking plans with event name, properties, identity fields, destinations, validation rules, examples, owners, and versioned schema.
- `marketing.utm_campaign_taxonomy_packet` (48/50): Validate UTM conventions with source, medium, campaign, content, term, channel map, naming policy, destination URL, and reporting impact.
- `marketing.conversion_api_payload_packet` (49/50): Prepare server-side conversion payloads with event name, timestamp, consent, user data policy, dedupe key, click IDs, order/value, and destination validation.
- `marketing.attribution_touchpoint_reconcile_packet` (49/50): Reconcile attribution touchpoints across campaigns, events, conversion windows, channel sources, duplicate touches, model caveats, and report timestamps.
- `marketing.landing_page_form_capture_packet` (49/50): Capture landing-page form submissions with form fields, consent, source URL, UTM data, validation errors, list membership, and downstream routing.
- `marketing.list_hygiene_bounce_unsubscribe_packet` (50/50): Audit list hygiene with hard bounces, unsubscribes, complaints, suppressed profiles, stale members, merge fields, and remediation action.
- `marketing.personalization_token_review_packet` (49/50): Review personalization fields with token availability, fallback copy, sensitive-field policy, sample render, audience coverage, and approver.
- `marketing.ab_experiment_design_packet` (49/50): Design experiments with hypothesis, metric, unit, variants, traffic allocation, holdout, duration, guardrails, decision rule, and owner.
- `marketing.experiment_assignment_integrity_packet` (48/50): Check experiment assignment integrity with subject key, variant, flag state, exposure event, dedupe, sample ratio, timestamp, and anomaly flags.
- `marketing.campaign_performance_report_packet` (48/50): Build campaign performance reports with send, delivery, open, click, unsubscribe, conversion, revenue, cost, date range, caveats, and source links.
- `marketing.deliverability_domain_health_packet` (48/50): Monitor deliverability health with bounces, complaints, unsubscribes, domain/from identity, send volume, performance trend, and remediation alert.
- `marketing.creative_asset_approval_packet` (48/50): Gate creative assets with campaign brief, channel, claims, legal/compliance notes, image/text links, accessibility checks, owner, and approval receipt.
- `marketing.frequency_cap_fatigue_packet` (49/50): Check contact fatigue with recent sends, channels, frequency cap, lifecycle stage, engagement, suppression, quiet period, and exception policy.
- `marketing.cross_channel_journey_packet` (48/50): Map cross-channel journeys with steps, channels, branches, entry/exit rules, conversion goals, fallback paths, suppression, and owner review.
- `marketing.analytics_identity_resolution_packet` (49/50): Resolve analytics identities with user ID, anonymous ID, profile ID, email hash policy, device/context fields, merge rules, and conflict evidence.
- `marketing.marketing_qualified_lead_handoff_packet` (49/50): Prepare MQL handoffs with form/event activity, list membership, score reason, consent, source campaign, owner route, SLA, and sales context.
- `marketing.privacy_deletion_suppression_packet` (50/50): Propagate privacy deletion and suppression requests with profile identifiers, system list, timestamp, downstream status, retry receipt, and exception review.
- `marketing.cohort_retention_analysis_packet` (48/50): Build retention cohorts with entry event, cohort date, activity event, time buckets, exclusions, identity caveats, and source query receipt.
- `marketing.growth_hypothesis_backlog_packet` (48/50): Manage growth backlogs with hypothesis, affected funnel step, evidence, expected impact, effort, guardrails, owner, experiment readiness, and decision state.

## Highest-Fit Candidates

- `marketing.audience_segment_definition_packet` - Audience Segment Definition Packet
- `marketing.consent_suppression_gate` - Consent Suppression Gate
- `marketing.event_tracking_plan_packet` - Event Tracking Plan Packet
- `marketing.list_hygiene_bounce_unsubscribe_packet` - List Hygiene Bounce Unsubscribe Packet
- `marketing.privacy_deletion_suppression_packet` - Privacy Deletion Suppression Packet
- `marketing.ab_experiment_design_packet` - A/B Experiment Design Packet
- `marketing.analytics_identity_resolution_packet` - Analytics Identity Resolution Packet
- `marketing.attribution_touchpoint_reconcile_packet` - Attribution Touchpoint Reconcile Packet
- `marketing.campaign_brief_intake_packet` - Campaign Brief Intake Packet
- `marketing.conversion_api_payload_packet` - Conversion API Payload Packet
- `marketing.email_campaign_preflight_packet` - Email Campaign Preflight Packet
- `marketing.frequency_cap_fatigue_packet` - Frequency Cap Fatigue Packet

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
