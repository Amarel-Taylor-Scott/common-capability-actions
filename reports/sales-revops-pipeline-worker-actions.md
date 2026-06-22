# Sales Operations, Revenue Operations, Account Research, Prospecting, Enrichment, CRM Hygiene, And Pipeline Worker Actions

Batch completed: `2026-06-10T02:24:19Z`

This slice adds account research, ICP scoring, company/contact enrichment,
consent and suppression checks, prospect dedupe, lead/contact merges,
lead-to-account matching, owner/territory routing, stage policy, stale
opportunities, forecasts, campaign attribution, activity sync, sequence
approval, outbound reply review, meeting handoffs, account and intent signals,
field mapping, required-field completeness, territory conflicts, proposal/quote
handoffs, and pipeline quality scorecards.

## Sources

- Salesforce Lead Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_lead.htm
- Salesforce Contact Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_contact.htm
- Salesforce Account Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_account.htm
- Salesforce Opportunity Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_opportunity.htm
- Salesforce CampaignMember Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_campaignmember.htm
- Salesforce Task Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_task.htm
- HubSpot Contacts API Guide: https://developers.hubspot.com/docs/api-reference/crm-contacts-v3/guide
- HubSpot Companies API Guide: https://developers.hubspot.com/docs/api-reference/crm-companies-v3/guide
- HubSpot Deals API Guide: https://developers.hubspot.com/docs/api-reference/crm-deals-v3/guide
- HubSpot Associations API Guide: https://developers.hubspot.com/docs/api-reference/crm-associations-v4/guide
- HubSpot Owners API Guide: https://developers.hubspot.com/docs/api-reference/crm-crm-owners-v3/guide
- HubSpot Pipelines API Guide: https://developers.hubspot.com/docs/api-reference/crm-pipelines-v3/guide
- Pipedrive Leads API: https://developers.pipedrive.com/docs/api/v1/Leads
- Pipedrive Deals API: https://developers.pipedrive.com/docs/api/v1/Deals
- Pipedrive Persons API: https://developers.pipedrive.com/docs/api/v1/Persons
- Pipedrive Organizations API: https://developers.pipedrive.com/docs/api/v1/Organizations
- Pipedrive Stages API: https://developers.pipedrive.com/docs/api/v1/Stages
- Pipedrive Activities API: https://developers.pipedrive.com/docs/api/v1/Activities
- People Data Labs Person Enrichment API: https://docs.peopledatalabs.com/docs/person-enrichment-api
- People Data Labs Company Enrichment API: https://docs.peopledatalabs.com/docs/company-enrichment-api
- Apollo People Search API: https://docs.apollo.io/reference/people-search
- Apollo Organization Search API: https://docs.apollo.io/reference/organization-search
- Outreach Prospects API: https://api.outreach.io/api/v2/docs#prospect
- Salesloft People API: https://developers.salesloft.com/api.html#!/People
- ZoomInfo Enrich API: https://api-docs.zoominfo.com/#tag/Enrich

## New Actions

- `sales.account_research_source_packet` (50/50): Collect account research with company identity, domain, firmographics, owner, source URLs, enrichment confidence, CRM match, and review status.
- `sales.icp_fit_scoring_packet` (49/50): Score account ICP fit with industry, size, geography, tech/segment fields, exclusions, scoring rule version, evidence, and owner review.
- `sales.company_firmographic_enrichment_packet` (49/50): Enrich companies with domain, name, industry, employee count, location, revenue-like fields, source vendor, match confidence, and CRM write plan.
- `sales.contact_enrichment_provenance_packet` (49/50): Enrich contacts with name, title, company, email/phone fields, employment match, source vendor, confidence, timestamp, and restricted-field policy.
- `sales.email_phone_consent_optout_packet` (50/50): Check outreach permission with opt-out fields, consent source, channel, suppression list, region, prior bounce/unsubscribe state, and approval decision.
- `sales.prospect_list_dedupe_packet` (49/50): Deduplicate prospect lists by email, domain, company, person name, CRM IDs, existing lead/contact, owner, suppression, and confidence.
- `sales.crm_lead_contact_merge_packet` (49/50): Review lead/contact merge candidates by email, account/company, owner, lifecycle stage, activity history, field conflicts, consent, and merge target.
- `sales.lead_to_account_match_packet` (49/50): Match leads to accounts using domain, company name, parent account, region, account owner, open opportunities, duplicates, and match confidence.
- `sales.account_hierarchy_buying_committee_packet` (48/50): Map account hierarchies and buying committees with parent/child accounts, contacts, roles, decision makers, influencers, open deals, source evidence, and owner review.
- `sales.owner_assignment_territory_packet` (49/50): Assign owners by territory, segment, account tier, workload, named-account list, product line, conflict rules, and override approval.
- `sales.pipeline_stage_policy_packet` (49/50): Gate opportunity/deal stage changes by current stage, target stage, required fields, exit criteria, close date, amount, next step, and owner review.
- `sales.stale_opportunity_next_step_packet` (48/50): Detect stale opportunities with last activity, missing next step, close date drift, stage age, owner, customer response, and reminder/escalation action.
- `sales.pipeline_forecast_receipt_packet` (48/50): Prepare forecast receipts with opportunity amount, close date, stage, probability, forecast category, owner, commit status, caveats, and change history.
- `sales.campaign_member_attribution_packet` (48/50): Link campaign responses to leads/contacts/deals with member status, touch date, source, response evidence, duplicate touch policy, and attribution caveat.
- `sales.sales_activity_sync_packet` (48/50): Sync calls/emails/meetings/tasks with activity type, due/completed state, owner, related person/account/deal, source system, idempotency key, and conflict policy.
- `sales.sequence_enrollment_approval_packet` (50/50): Gate sequence/cadence enrollment with prospect identity, consent/opt-out, list source, ICP fit, message family, owner, send limits, and approver.
- `sales.outbound_reply_draft_review_packet` (50/50): Review outbound reply drafts with recipient, source context, personalization fields, claims, offer, unsubscribe language, owner, and send approval.
- `sales.meeting_booking_handoff_packet` (48/50): Prepare meeting handoffs with attendee/contact/account/deal links, agenda, source conversation, qualification summary, calendar task, owner, and next-step receipt.
- `sales.account_signal_monitor_packet` (48/50): Monitor account signals with source, event type, account match, recency, relevance, confidence, owner, and suggested action policy.
- `sales.buyer_intent_signal_review_packet` (48/50): Review buyer-intent signals by topic, account, source, recency, scoring method, existing opportunity, suppression, and follow-up recommendation.
- `sales.revops_field_mapping_packet` (49/50): Map CRM fields across systems with source field, destination field, type, transform, null handling, owner, conflict policy, and test record evidence.
- `sales.crm_required_field_completeness_packet` (48/50): Check required CRM fields by object, pipeline/stage, owner, amount, close date, source, next step, associations, and remediation task.
- `sales.territory_conflict_resolution_packet` (48/50): Resolve territory conflicts with competing owners, account hierarchy, region, named-account rules, source records, proposed owner, and approver.
- `sales.proposal_quote_handoff_packet` (47/50): Prepare proposal/quote handoffs with opportunity, products/scope, pricing assumptions, approvals, customer requirements, legal/procurement notes, and next action.
- `sales.pipeline_quality_scorecard_packet` (49/50): Score pipeline quality by stage hygiene, close-date realism, amount confidence, next step, activity recency, owner, forecast category, and exception notes.

## Highest-Fit Candidates

- `sales.account_research_source_packet` - Account Research Source Packet
- `sales.email_phone_consent_optout_packet` - Email Phone Consent Optout Packet
- `sales.outbound_reply_draft_review_packet` - Outbound Reply Draft Review Packet
- `sales.sequence_enrollment_approval_packet` - Sequence Enrollment Approval Packet
- `sales.company_firmographic_enrichment_packet` - Company Firmographic Enrichment Packet
- `sales.contact_enrichment_provenance_packet` - Contact Enrichment Provenance Packet
- `sales.crm_lead_contact_merge_packet` - CRM Lead Contact Merge Packet
- `sales.icp_fit_scoring_packet` - ICP Fit Scoring Packet
- `sales.lead_to_account_match_packet` - Lead To Account Match Packet
- `sales.owner_assignment_territory_packet` - Owner Assignment Territory Packet
- `sales.pipeline_quality_scorecard_packet` - Pipeline Quality Scorecard Packet
- `sales.pipeline_stage_policy_packet` - Pipeline Stage Policy Packet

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
