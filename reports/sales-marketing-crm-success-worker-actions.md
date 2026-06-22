# Sales, Marketing, CRM, Customer Success, And RevOps Worker Actions

Batch completed: `2026-06-10T02:24:11Z`

This slice extends GTM automation into CRM governance, campaign activation,
audience consent, ad conversion health, growth loops, customer success, QBRs,
renewals, and revenue-operations routing.

## Sources

- Salesforce Lead Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_lead.htm
- Salesforce Opportunity Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_opportunity.htm
- Salesforce CampaignMember Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_campaignmember.htm
- Salesforce Task Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_task.htm
- Salesforce OpportunityContactRole Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_opportunitycontactrole.htm
- Salesforce Duplicate Management: https://help.salesforce.com/s/articleView?id=sf.managing_duplicates_overview.htm&type=5
- HubSpot CRM Contacts: https://developers.hubspot.com/docs/api-reference/crm-contacts-v3/guide
- HubSpot CRM Companies: https://developers.hubspot.com/docs/api-reference/crm-companies-v3/guide
- HubSpot CRM Deals: https://developers.hubspot.com/docs/api-reference/crm-deals-v3/guide
- HubSpot CRM Associations: https://developers.hubspot.com/docs/api-reference/crm-associations-v4/guide
- HubSpot CRM Owners: https://developers.hubspot.com/docs/api-reference/crm-owners-v3/guide
- HubSpot Marketing Events: https://developers.hubspot.com/docs/api-reference/marketing-marketing-events-v3/guide
- Mailchimp Marketing API List Members: https://mailchimp.com/developer/marketing/api/list-members/
- Mailchimp Marketing API Campaigns: https://mailchimp.com/developer/marketing/api/campaigns/
- Braze Send Messages API: https://www.braze.com/docs/api/endpoints/messaging/send_messages/post_send_messages
- Braze User Track API: https://www.braze.com/docs/api/endpoints/user_data/post_user_track
- Google Ads API Conversions: https://developers.google.com/google-ads/api/docs/conversions/overview
- Google Ads API Customer Match: https://developers.google.com/google-ads/api/docs/remarketing/audience-segments/customer-match/get-started
- Zendesk Tickets API: https://developer.zendesk.com/api-reference/ticketing/tickets/tickets/
- Zendesk Webhooks: https://developer.zendesk.com/documentation/webhooks/
- Intercom Conversations API: https://developers.intercom.com/docs/references/rest-api/api.intercom.io/conversations/conversation/
- Intercom Webhooks: https://developers.intercom.com/docs/references/rest-api/webhooks/webhook-models/

## New Actions

- `crm.lead_source_attribution_receipt` (49/50): Normalize lead source, campaign, form, referrer, UTM, first-touch, last-touch, and evidence handles into a CRM attribution receipt.
- `crm.account_contact_role_map_receipt` (48/50): Map contacts, companies, opportunities, buying roles, influence, primary flags, and missing relationship gaps with review receipts.
- `crm.opportunity_stage_change_approval_gate` (50/50): Gate opportunity stage changes by current stage, target stage, amount, probability, close date, exit criteria, evidence, and approver decision.
- `crm.pipeline_forecast_snapshot` (49/50): Snapshot pipeline by stage, owner, amount, probability, close date, forecast category, stale deals, pushed deals, and definition version.
- `crm.quote_to_contract_handoff_packet` (48/50): Prepare quote-to-contract handoff evidence with opportunity, quote terms, products, discounts, approvers, legal status, e-signature state, and next owner.
- `crm.activity_meeting_sync_receipt` (47/50): Sync meeting, call, task, and email activity into CRM records with participants, owner, related objects, timestamp, summary hash, and privacy flags.
- `crm.owner_territory_assignment_check` (48/50): Check lead, account, deal, and ticket ownership against territory, segment, capacity, round-robin, exception, and escalation policy.
- `crm.record_merge_candidate_review` (50/50): Review duplicate lead, contact, company, or deal records with match keys, conflicting fields, ownership, related objects, survivor proposal, and approval state.
- `revops.lead_to_account_matching_review` (49/50): Match inbound leads to existing accounts with domain, email, company name, region, subsidiary, confidence, conflict state, and review decision.
- `revops.routing_assignment_sla_receipt` (49/50): Route leads, tickets, or success requests with source, priority, segment, owner, SLA clock, acceptance state, reassignment state, and breach risk.
- `revops.territory_quota_coverage_check` (47/50): Check territory coverage by owner, segment, pipeline, quota, open opportunities, capacity, assignment gaps, and exception status.
- `marketing.campaign_send_checklist_gate` (50/50): Gate campaign sends by audience, content, links, personalization, suppression list, frequency cap, test send, checklist result, and approval decision.
- `marketing.audience_consent_suppression_sync` (50/50): Sync audience membership with consent, unsubscribe, suppression, opt-out, do-not-contact, region, destination policy, and diff receipts.
- `marketing.lifecycle_journey_trigger_receipt` (48/50): Trigger lifecycle journeys from product, CRM, or support events with eligibility, consent, event freshness, cooldown, variant, and destination receipt.
- `marketing.email_bounce_unsubscribe_reconcile` (49/50): Reconcile bounce, unsubscribe, complaint, suppression, and subscription status across marketing, CRM, support, and data warehouse systems.
- `marketing.ad_conversion_upload_health_check` (48/50): Check offline or enhanced conversion upload health with conversion action, source event, match keys, upload status, errors, lag, and retry route.
- `marketing.customer_match_audience_policy_gate` (50/50): Gate Customer Match or matched-audience uploads by hashed identifiers, consent, membership duration, user-data policy, destination account, and reviewer decision.
- `marketing.utm_campaign_attribution_snapshot` (47/50): Snapshot UTM, campaign member, marketing event, conversion, lead, and opportunity attribution links with source freshness and gap counts.
- `marketing.content_approval_publish_packet` (48/50): Prepare content approval packets with draft, audience, links, brand checks, legal/compliance status, scheduled time, rollback, and final publish decision.
- `growth.referral_reward_fraud_review` (47/50): Review referral rewards with referrer, referee, account age, conversion event, duplicate signals, abuse rules, payout eligibility, and decision receipt.
- `growth.free_trial_activation_nudge_gate` (47/50): Gate activation nudges by product event, trial age, owner, consent, lifecycle state, cooldown, experiment, and message draft receipt.
- `success.customer_health_score_snapshot` (49/50): Snapshot customer health from usage, support load, sentiment, onboarding, renewal, billing, champion, risk, and definition-version evidence.
- `success.renewal_risk_packet` (49/50): Prepare renewal risk evidence with contract date, usage, support history, stakeholder changes, open blockers, sentiment, owner, and mitigation plan.
- `success.expansion_opportunity_signal_pack` (48/50): Package expansion signals from usage, seats, feature adoption, support asks, stakeholder fit, product tier, account plan, and next-best-action review.
- `success.qbr_account_summary_packet` (48/50): Assemble QBR account packets with goals, usage, outcomes, tickets, blockers, roadmap asks, adoption gaps, renewal context, and source receipts.

## Highest-Fit Candidates

- `crm.opportunity_stage_change_approval_gate` - CRM Opportunity Stage Change Approval Gate
- `crm.record_merge_candidate_review` - CRM Record Merge Candidate Review
- `marketing.audience_consent_suppression_sync` - Audience Consent Suppression Sync
- `marketing.campaign_send_checklist_gate` - Marketing Campaign Send Checklist Gate
- `marketing.customer_match_audience_policy_gate` - Customer Match Audience Policy Gate
- `crm.lead_source_attribution_receipt` - CRM Lead Source Attribution Receipt
- `crm.pipeline_forecast_snapshot` - CRM Pipeline Forecast Snapshot
- `marketing.email_bounce_unsubscribe_reconcile` - Email Bounce Unsubscribe Reconcile
- `revops.lead_to_account_matching_review` - Lead To Account Matching Review
- `revops.routing_assignment_sla_receipt` - Routing Assignment SLA Receipt
- `success.customer_health_score_snapshot` - Customer Health Score Snapshot
- `success.renewal_risk_packet` - Renewal Risk Packet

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
