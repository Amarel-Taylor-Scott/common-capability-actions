# Customer Support Knowledge Bases, Help Centers, Ticket Deflection, Support QA, Escalation, And Customer-Success Worker Actions

Batch completed: `2026-06-10T02:14:12Z`

This slice adds help-center manifests, article freshness, locale coverage,
visibility gates, ticket intake/classification/routing, SLA breach detection,
escalation runbooks, macro review, AI deflection quality, bot handoff,
conversation summaries, reply approvals, CSAT/sentiment, duplicate merge,
root-cause tagging, QA scorecards, coaching, refund/return policy
reconciliation, incident updates, customer health, renewal/expansion signals,
and community/forum deflection actions.

## Sources

- Zendesk Help Center Articles API: https://developer.zendesk.com/api-reference/help_center/help-center-api/articles/
- Zendesk Help Center Search API: https://developer.zendesk.com/api-reference/help_center/help-center-api/search/
- Zendesk Tickets API: https://developer.zendesk.com/api-reference/ticketing/tickets/tickets/
- Zendesk Triggers API: https://developer.zendesk.com/api-reference/ticketing/business-rules/triggers/
- Zendesk Automations API: https://developer.zendesk.com/api-reference/ticketing/business-rules/automations/
- Zendesk SLA Policies API: https://developer.zendesk.com/api-reference/ticketing/business-rules/sla_policies/
- Zendesk Macros API: https://developer.zendesk.com/api-reference/ticketing/business-rules/macros/
- Zendesk Satisfaction Ratings API: https://developer.zendesk.com/api-reference/ticketing/ticket-management/satisfaction_ratings/
- Intercom Articles API: https://developers.intercom.com/docs/references/rest-api/api.intercom.io/Articles/listarticles
- Intercom Conversations API: https://developers.intercom.com/docs/references/rest-api/api.intercom.io/conversations/listconversations/
- Intercom Tickets API: https://developers.intercom.com/docs/references/rest-api/api.intercom.io/tickets/listtickets
- Intercom AI Content: https://developers.intercom.com/docs/references/rest-api/api.intercom.io/AI-Content/listcontentimports
- Freshdesk Tickets API: https://developers.freshdesk.com/api/#tickets
- Freshdesk Solutions API: https://developers.freshdesk.com/api/#solutions
- Freshdesk SLA Policies: https://support.freshdesk.com/support/solutions/articles/50000003223-setting-up-sla-policies
- Help Scout Conversations API: https://developer.helpscout.com/mailbox-api/endpoints/conversations/list/
- Help Scout Docs API: https://developer.helpscout.com/docs-api/
- Help Scout Saved Replies API: https://developer.helpscout.com/mailbox-api/endpoints/saved-replies/list/
- Help Scout Reports API: https://developer.helpscout.com/mailbox-api/endpoints/reports/
- Jira Service Management SLAs: https://support.atlassian.com/jira-service-management-cloud/docs/set-up-sla-goals/
- Salesforce Case Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_case.htm
- Salesforce Knowledge Article Version: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_knowledgearticleversion.htm
- HubSpot Tickets API: https://developers.hubspot.com/docs/api-reference/crm-tickets-v3/guide
- HubSpot Knowledge Base Articles: https://knowledge.hubspot.com/knowledge-base/create-and-customize-knowledge-base-articles
- Gainsight Scorecards: https://support.gainsight.com/gainsight_nxt/Scorecards
- Ragas Metrics: https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/

## New Actions

- `support.help_center_article_manifest_packet` (50/50): Snapshot help-center articles with title, body/source handle, locale, category/section, labels, visibility, author, status, updated time, and owner.
- `support.article_freshness_staleness_packet` (49/50): Assess article freshness by last updated date, product/version tags, owner review cadence, stale labels, broken links, ticket references, and update decision.
- `support.kb_translation_locale_coverage_packet` (47/50): Track article translation coverage by locale, source article, translation status, publish state, fallback locale, reviewer, and missing critical topics.
- `support.article_visibility_segment_gate` (49/50): Gate article retrieval by user segment, brand/product, customer entitlement, article visibility, publish status, language, and restricted content policy.
- `support.ticket_intake_channel_normalization_packet` (49/50): Normalize incoming tickets/conversations by channel, requester/contact, account, subject/body, attachments, language, consent, source system, and dedupe key.
- `support.ticket_classification_priority_packet` (49/50): Classify tickets by issue type, product area, severity, priority, sentiment, customer tier, language, confidence, evidence, and human-review need.
- `support.ticket_assignment_routing_packet` (49/50): Route tickets by queue/team, assignee, skill/product, priority, language, workload, customer tier, business hours, and routing rule evidence.
- `support.sla_policy_breach_packet` (50/50): Track SLA target and breach risk by policy, metric, priority, requester tier, calendar/business hours, elapsed time, pause conditions, and escalation status.
- `support.escalation_runbook_packet` (49/50): Prepare escalations with trigger condition, severity, owner, runbook, notification target, customer update policy, timeline, and acknowledgement receipt.
- `support.macro_saved_reply_review_packet` (48/50): Review reusable replies/macros by intent, article links, fields updated, personalization variables, tone, legal/policy claims, locale, and approval status.
- `support.ai_answer_deflection_quality_packet` (50/50): Evaluate AI deflection answers with retrieved articles, citations, answer confidence, unsupported claims, escalation option, customer feedback, and resolution signal.
- `support.bot_handoff_context_packet` (49/50): Package bot-to-human handoff context with conversation summary, attempted answers, customer intent, sentiment, attachments, article refs, priority, and next action.
- `support.conversation_thread_summarization_packet` (48/50): Summarize long support threads with customer issue, timeline, prior replies, commitments, attachments, unresolved questions, sentiment, and source-linked excerpts.
- `support.reply_draft_approval_packet` (50/50): Gate customer replies by draft text, citations, ticket state changes, promises/refunds, tone, policy checks, approver, send channel, and audit receipt.
- `support.customer_sentiment_csat_packet` (48/50): Capture customer sentiment and CSAT with rating, free-text comment, ticket linkage, reason code, agent/team, resolution state, and follow-up need.
- `support.csat_survey_quality_packet` (47/50): Review CSAT survey quality with response rate, sampling window, bias risk, duplicate responses, reason-code coverage, benchmark caveats, and reporting decision.
- `support.ticket_duplicate_merge_packet` (48/50): Detect duplicate tickets/conversations with requester, subject, body similarity, order/account, timestamps, product, linked issues, merge target, and audit trail.
- `support.root_cause_tagging_packet` (48/50): Tag root causes with product area, defect/education/billing/policy class, evidence snippets, linked incident/bug, confidence, and reviewer status.
- `support.support_qa_scorecard_packet` (49/50): Score support interactions by policy compliance, empathy, accuracy, citation quality, resolution, escalation, customer tone, reviewer notes, and coaching action.
- `support.agent_coaching_feedback_packet` (47/50): Prepare coaching feedback with QA findings, example snippets, policy references, suggested macro/article changes, agent acknowledgement, and follow-up status.
- `support.refund_return_policy_reconcile_packet` (49/50): Reconcile refund/return requests with policy, order/account evidence, eligibility, amount, approval authority, customer reply, and finance/ops handoff.
- `support.status_incident_customer_update_packet` (49/50): Coordinate incident customer updates with affected tickets, incident link, approved status text, audience, channel, timing, owner, and acknowledgement tracking.
- `support.customer_health_risk_packet` (48/50): Compute customer health risk from support volume, severity, CSAT, SLA breaches, open escalations, product area, account tier, scorecard measures, and owner.
- `support.renewal_expansion_signal_packet` (47/50): Identify renewal/expansion signals from resolved blockers, recurring support themes, satisfaction, account tier, product usage notes, health score, and CSM review.
- `support.community_forum_deflection_packet` (47/50): Map forum/help-center deflection with search query, clicked article, accepted answer, unresolved path, ticket creation, article gap, and knowledge-update recommendation.

## Highest-Fit Candidates

- `support.ai_answer_deflection_quality_packet` - AI Answer Deflection Quality Packet
- `support.help_center_article_manifest_packet` - Help Center Article Manifest Packet
- `support.reply_draft_approval_packet` - Reply Draft Approval Packet
- `support.sla_policy_breach_packet` - SLA Policy Breach Packet
- `support.article_freshness_staleness_packet` - Article Freshness Staleness Packet
- `support.article_visibility_segment_gate` - Article Visibility Segment Gate
- `support.bot_handoff_context_packet` - Bot Handoff Context Packet
- `support.escalation_runbook_packet` - Escalation Runbook Packet
- `support.refund_return_policy_reconcile_packet` - Refund Return Policy Reconcile Packet
- `support.status_incident_customer_update_packet` - Status Incident Customer Update Packet
- `support.support_qa_scorecard_packet` - Support QA Scorecard Packet
- `support.ticket_assignment_routing_packet` - Ticket Assignment Routing Packet

## Teleon Takeaways

- Support automation needs ticket, article, customer, SLA, reply, and approval
  receipts before agents can act externally.
- AI deflection is not resolved work unless citations, unsupported-claim
  checks, customer feedback, and escalation paths are recorded.
- Support QA and customer-success metrics need caveats, reviewer notes, and
  owner review before driving coaching or revenue actions.
- Help-center content should carry visibility, freshness, locale, and owner
  receipts before retrieval or macro use.

## Honest Gaps

- No package was installed and no Zendesk, Intercom, Freshdesk, Help Scout,
  Jira Service Management, Salesforce, HubSpot, Gainsight, cloud resource,
  paid API, secret, browser, container, or production support/customer-success
  system was executed or called by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local support or customer-success integration
  is configured or healthy.
