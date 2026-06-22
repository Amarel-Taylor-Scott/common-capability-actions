#!/usr/bin/env python3
"""Append Batch 58 customer support KB, help center, ticket deflection, support QA, escalation, and CS actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T02:14:12Z"
BATCH = 58
SLICE = "customer support knowledge bases, help centers, ticket deflection, support QA, escalation, and customer-success workflows"
NEXT_SLICE = "sales operations, revenue operations, account research, prospecting, enrichment, CRM hygiene, and pipeline workflows"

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
    ("zendesk.help_center_articles", "Zendesk Help Center Articles API", "https://developer.zendesk.com/api-reference/help_center/help-center-api/articles/", "Zendesk", "Official Zendesk Help Center context for articles, translations, sections, labels, drafts, promoted status, and help-center content metadata."),
    ("zendesk.help_center_search", "Zendesk Help Center Search API", "https://developer.zendesk.com/api-reference/help_center/help-center-api/search/", "Zendesk", "Official Zendesk Help Center search context for search terms, labels, locales, filters, article results, snippets, and result paging."),
    ("zendesk.tickets", "Zendesk Tickets API", "https://developer.zendesk.com/api-reference/ticketing/tickets/tickets/", "Zendesk", "Official Zendesk ticket context for ticket fields, requester, assignee, status, priority, tags, comments, satisfaction, and channel data."),
    ("zendesk.triggers", "Zendesk Triggers API", "https://developer.zendesk.com/api-reference/ticketing/business-rules/triggers/", "Zendesk", "Official Zendesk trigger context for conditions, actions, active state, categories, positions, and support automation rules."),
    ("zendesk.automations", "Zendesk Automations API", "https://developer.zendesk.com/api-reference/ticketing/business-rules/automations/", "Zendesk", "Official Zendesk automation context for time-based business rules, conditions, actions, active state, and support workflow automation."),
    ("zendesk.sla_policies", "Zendesk SLA Policies API", "https://developer.zendesk.com/api-reference/ticketing/business-rules/sla_policies/", "Zendesk", "Official Zendesk SLA policy context for metrics, targets, conditions, policy filters, and service-level tracking."),
    ("zendesk.macros", "Zendesk Macros API", "https://developer.zendesk.com/api-reference/ticketing/business-rules/macros/", "Zendesk", "Official Zendesk macro context for canned actions, comments, ticket-field updates, active state, restrictions, and support response reuse."),
    ("zendesk.satisfaction_ratings", "Zendesk Satisfaction Ratings API", "https://developer.zendesk.com/api-reference/ticketing/ticket-management/satisfaction_ratings/", "Zendesk", "Official Zendesk CSAT context for satisfaction ratings, comments, reasons, requester feedback, and ticket linkage."),
    ("intercom.articles", "Intercom Articles API", "https://developers.intercom.com/docs/references/rest-api/api.intercom.io/Articles/listarticles", "Intercom", "Official Intercom articles context for help center content, collections, article state, authors, translations, and update timestamps."),
    ("intercom.conversations", "Intercom Conversations API", "https://developers.intercom.com/docs/references/rest-api/api.intercom.io/conversations/listconversations/", "Intercom", "Official Intercom conversation context for conversations, contacts, admins, parts, state, tags, assignments, priority, and conversation history."),
    ("intercom.tickets", "Intercom Tickets API", "https://developers.intercom.com/docs/references/rest-api/api.intercom.io/tickets/listtickets", "Intercom", "Official Intercom ticket context for ticket types, state, contacts, teammates, attributes, assignment, and customer support workflows."),
    ("intercom.ai_content", "Intercom AI Content", "https://developers.intercom.com/docs/references/rest-api/api.intercom.io/AI-Content/listcontentimports", "Intercom", "Official Intercom AI-content context for content imports, article knowledge, AI support content, and content-source management."),
    ("freshdesk.tickets", "Freshdesk Tickets API", "https://developers.freshdesk.com/api/#tickets", "Freshdesk", "Official Freshdesk ticket context for requester, responder, status, priority, source, tags, custom fields, conversations, and ticket actions."),
    ("freshdesk.solutions", "Freshdesk Solutions API", "https://developers.freshdesk.com/api/#solutions", "Freshdesk", "Official Freshdesk solution article context for folders, categories, articles, translations, visibility, draft/published state, and knowledge base management."),
    ("freshdesk.sla", "Freshdesk SLA Policies", "https://support.freshdesk.com/support/solutions/articles/50000003223-setting-up-sla-policies", "Freshdesk", "Official Freshdesk SLA context for SLA policies, priorities, business hours, ticket targets, escalations, and support commitments."),
    ("helpscout.conversations", "Help Scout Conversations API", "https://developer.helpscout.com/mailbox-api/endpoints/conversations/list/", "Help Scout", "Official Help Scout conversation context for conversations, mailboxes, customers, status, assignee, tags, threads, and support inbox workflows."),
    ("helpscout.docs", "Help Scout Docs API", "https://developer.helpscout.com/docs-api/", "Help Scout", "Official Help Scout Docs context for knowledge-base sites, collections, categories, articles, revisions, visibility, and docs publishing."),
    ("helpscout.saved_replies", "Help Scout Saved Replies API", "https://developer.helpscout.com/mailbox-api/endpoints/saved-replies/list/", "Help Scout", "Official Help Scout saved-reply context for reusable response templates, mailboxes, folders, and support-agent reply assets."),
    ("helpscout.reports", "Help Scout Reports API", "https://developer.helpscout.com/mailbox-api/endpoints/reports/", "Help Scout", "Official Help Scout reporting context for conversation, productivity, happiness, company, and user/team support metrics."),
    ("jira.service_management_sla", "Jira Service Management SLAs", "https://support.atlassian.com/jira-service-management-cloud/docs/set-up-sla-goals/", "Atlassian", "Official Jira Service Management SLA context for goals, calendars, conditions, elapsed time, and support service-level behavior."),
    ("salesforce.case_object", "Salesforce Case Object", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_case.htm", "Salesforce", "Official Salesforce Case context for case status, priority, owner, contact/account, origin, escalation, and support-case lifecycle."),
    ("salesforce.knowledge_article", "Salesforce Knowledge Article Version", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_knowledgearticleversion.htm", "Salesforce", "Official Salesforce Knowledge context for article versions, publish status, language, visibility, validation status, and support knowledge."),
    ("hubspot.tickets", "HubSpot Tickets API", "https://developers.hubspot.com/docs/api-reference/crm-tickets-v3/guide", "HubSpot", "Official HubSpot ticket context for ticket records, properties, pipelines, associations, owners, and CRM support workflows."),
    ("hubspot.knowledge_base", "HubSpot Knowledge Base Articles", "https://knowledge.hubspot.com/knowledge-base/create-and-customize-knowledge-base-articles", "HubSpot", "Official HubSpot knowledge-base context for article creation, categories/subcategories, publishing, SEO, and help-center organization."),
    ("gainsight.scorecards", "Gainsight Scorecards", "https://support.gainsight.com/gainsight_nxt/Scorecards", "Gainsight", "Official Gainsight scorecard context for customer health scores, measures, groups, exceptions, comments, and customer-success risk workflows."),
    ("ragas.metrics", "Ragas Metrics", "https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/", "Ragas", "Official Ragas context for faithfulness, answer relevancy, context precision/recall, aspect critique, and RAG evaluation metrics."),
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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_support_customer_success_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_support_reply_escalation_or_customer_success_action_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "support_kb_ticket_or_customer_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + support_kb_ticket_or_customer_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_support_customer_success_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["send_customer_reply_without_policy", "change_ticket_status_or_sla_without_receipt", "publish_or_use_kb_article_without_freshness_and_visibility_review"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "support_kb_ticket_or_customer_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenContextHub", "OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub", "OpenEnrichmentHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "support.help_center_article_manifest_packet", "name": "Help Center Article Manifest Packet", "cat": "customer_support", "score": 50, "sources": ["zendesk.help_center_articles", "intercom.articles", "freshdesk.solutions", "helpscout.docs"], "one": "Snapshot help-center articles with title, body/source handle, locale, category/section, labels, visibility, author, status, updated time, and owner.", "problem": "Agents need article manifests before using support knowledge as answer context.", "receipts": ["article_ref", "locale", "visibility_status", "updated_at", "decision"], "forbidden": ["answer_from_unmanifested_article", "hide_article_visibility_or_status", "use_draft_or_restricted_article_without_review"]},
    {"id": "support.article_freshness_staleness_packet", "name": "Article Freshness Staleness Packet", "cat": "context_freshness", "score": 49, "sources": ["zendesk.help_center_articles", "hubspot.knowledge_base", "salesforce.knowledge_article"], "one": "Assess article freshness by last updated date, product/version tags, owner review cadence, stale labels, broken links, ticket references, and update decision.", "problem": "Agents need freshness receipts before deflecting tickets with knowledge-base articles.", "receipts": ["article_ref", "updated_at", "review_due_at", "staleness_status", "decision"], "forbidden": ["deflect_ticket_with_stale_or_unreviewed_article", "hide_missing_owner_or_review_date", "ignore_product_version_mismatch"]},
    {"id": "support.kb_translation_locale_coverage_packet", "name": "KB Translation Locale Coverage Packet", "cat": "customer_support", "score": 47, "sources": ["zendesk.help_center_articles", "intercom.articles", "freshdesk.solutions"], "one": "Track article translation coverage by locale, source article, translation status, publish state, fallback locale, reviewer, and missing critical topics.", "problem": "Agents need locale receipts before serving localized support answers.", "receipts": ["article_ref", "locale_count", "missing_locale_count", "fallback_policy", "decision"], "forbidden": ["serve_machine_or_fallback_translation_without_marker", "hide_missing_critical_locale", "publish_translation_without_review"]},
    {"id": "support.article_visibility_segment_gate", "name": "Article Visibility Segment Gate", "cat": "security_compliance", "score": 49, "sources": ["zendesk.help_center_articles", "freshdesk.solutions", "salesforce.knowledge_article"], "one": "Gate article retrieval by user segment, brand/product, customer entitlement, article visibility, publish status, language, and restricted content policy.", "problem": "Agents need visibility gates before retrieving support knowledge for customers.", "receipts": ["article_ref", "segment_ref", "entitlement_status", "publish_status", "decision"], "forbidden": ["serve_internal_or_segment_restricted_article_to_customer", "ignore_brand_product_entitlement", "hide_visibility_or_language_mismatch"]},
    {"id": "support.ticket_intake_channel_normalization_packet", "name": "Ticket Intake Channel Normalization Packet", "cat": "customer_support", "score": 49, "sources": ["zendesk.tickets", "freshdesk.tickets", "helpscout.conversations", "intercom.conversations"], "one": "Normalize incoming tickets/conversations by channel, requester/contact, account, subject/body, attachments, language, consent, source system, and dedupe key.", "problem": "Agents need normalized intake receipts before classifying, routing, or replying.", "receipts": ["ticket_ref", "channel", "requester_ref", "dedupe_key_status", "decision"], "forbidden": ["classify_ticket_without_channel_and_requester_receipt", "drop_attachment_or_consent_context", "merge_conversations_without_dedupe_key"]},
    {"id": "support.ticket_classification_priority_packet", "name": "Ticket Classification Priority Packet", "cat": "customer_support", "score": 49, "sources": ["zendesk.tickets", "freshdesk.tickets", "intercom.tickets"], "one": "Classify tickets by issue type, product area, severity, priority, sentiment, customer tier, language, confidence, evidence, and human-review need.", "problem": "Agents need classification receipts before routing or escalating customer issues.", "receipts": ["ticket_ref", "category", "priority", "confidence", "decision"], "forbidden": ["set_priority_or_category_without_evidence", "hide_low_confidence_classification", "ignore_customer_tier_or_safety_signal"]},
    {"id": "support.ticket_assignment_routing_packet", "name": "Ticket Assignment Routing Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["zendesk.triggers", "freshdesk.tickets", "salesforce.case_object"], "one": "Route tickets by queue/team, assignee, skill/product, priority, language, workload, customer tier, business hours, and routing rule evidence.", "problem": "Agents need routing receipts before changing ticket ownership.", "receipts": ["ticket_ref", "queue_ref", "assignee_ref", "routing_rule_ref", "decision"], "forbidden": ["assign_ticket_without_routing_rule_or_owner", "hide_queue_capacity_or_language_gap", "route_vip_or_escalated_case_to_unqualified_queue"]},
    {"id": "support.sla_policy_breach_packet", "name": "SLA Policy Breach Packet", "cat": "notification_alerting", "score": 50, "sources": ["zendesk.sla_policies", "freshdesk.sla", "jira.service_management_sla"], "one": "Track SLA target and breach risk by policy, metric, priority, requester tier, calendar/business hours, elapsed time, pause conditions, and escalation status.", "problem": "Agents need SLA receipts before paging teams or promising response times.", "receipts": ["ticket_ref", "sla_policy_ref", "metric", "breach_risk", "decision"], "forbidden": ["claim_sla_met_without_calendar_and_policy_receipt", "ignore_pause_or_priority_conditions", "suppress_breach_without_owner"]},
    {"id": "support.escalation_runbook_packet", "name": "Escalation Runbook Packet", "cat": "notification_alerting", "score": 49, "sources": ["zendesk.automations", "jira.service_management_sla", "salesforce.case_object"], "one": "Prepare escalations with trigger condition, severity, owner, runbook, notification target, customer update policy, timeline, and acknowledgement receipt.", "problem": "Agents need escalation receipts before involving engineering, management, or incident teams.", "receipts": ["ticket_ref", "severity", "runbook_ref", "ack_status", "decision"], "forbidden": ["escalate_without_runbook_or_owner", "notify_customer_with_unapproved_status", "close_escalation_without_ack_or_resolution"]},
    {"id": "support.macro_saved_reply_review_packet", "name": "Macro Saved Reply Review Packet", "cat": "customer_support", "score": 48, "sources": ["zendesk.macros", "helpscout.saved_replies", "freshdesk.tickets"], "one": "Review reusable replies/macros by intent, article links, fields updated, personalization variables, tone, legal/policy claims, locale, and approval status.", "problem": "Agents need macro receipts before drafting or sending reusable support replies.", "receipts": ["macro_ref", "intent", "field_update_count", "approval_status", "decision"], "forbidden": ["send_macro_with_unreviewed_policy_or_legal_claim", "hide_ticket_field_side_effects", "use_wrong_locale_or_product_reply"]},
    {"id": "support.ai_answer_deflection_quality_packet", "name": "AI Answer Deflection Quality Packet", "cat": "benchmark_eval_harness", "score": 50, "sources": ["intercom.ai_content", "zendesk.help_center_search", "ragas.metrics"], "one": "Evaluate AI deflection answers with retrieved articles, citations, answer confidence, unsupported claims, escalation option, customer feedback, and resolution signal.", "problem": "Agents need deflection quality receipts before using AI to avoid tickets.", "receipts": ["deflection_ref", "article_count", "citation_count", "unsupported_claim_count", "decision"], "forbidden": ["deflect_without_source_citations_or_escalation_path", "hide_low_confidence_or_unsupported_claim", "count_unresolved_deflection_as_success"]},
    {"id": "support.bot_handoff_context_packet", "name": "Bot Handoff Context Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["intercom.conversations", "zendesk.tickets", "helpscout.conversations"], "one": "Package bot-to-human handoff context with conversation summary, attempted answers, customer intent, sentiment, attachments, article refs, priority, and next action.", "problem": "Agents need handoff receipts before transferring bot interactions to humans.", "receipts": ["conversation_ref", "handoff_reason", "attempted_answer_count", "priority", "decision"], "forbidden": ["handoff_without_attempted_answer_or_summary", "hide_customer_sentiment_or_attachment", "drop_article_refs_or_failed_bot_steps"]},
    {"id": "support.conversation_thread_summarization_packet", "name": "Conversation Thread Summarization Packet", "cat": "compression_context_budgeting", "score": 48, "sources": ["intercom.conversations", "helpscout.conversations", "zendesk.tickets"], "one": "Summarize long support threads with customer issue, timeline, prior replies, commitments, attachments, unresolved questions, sentiment, and source-linked excerpts.", "problem": "Agents need thread summaries before drafting replies or escalating.", "receipts": ["conversation_ref", "message_count", "summary_hash", "open_question_count", "decision"], "forbidden": ["draft_reply_from_summary_without_source_links", "omit_commitment_or_unresolved_question", "hide_customer_sentiment_or_escalation_history"]},
    {"id": "support.reply_draft_approval_packet", "name": "Reply Draft Approval Packet", "cat": "human_approval_review", "score": 50, "sources": ["zendesk.tickets", "intercom.conversations", "helpscout.conversations"], "one": "Gate customer replies by draft text, citations, ticket state changes, promises/refunds, tone, policy checks, approver, send channel, and audit receipt.", "problem": "Agents need approval receipts before sending external support messages.", "receipts": ["ticket_ref", "draft_ref", "send_channel", "approver_ref", "decision"], "forbidden": ["send_external_reply_without_approval_or_policy_gate", "promise_refund_credit_or_timeline_without_authority", "hide_ticket_field_changes_from_reply"]},
    {"id": "support.customer_sentiment_csat_packet", "name": "Customer Sentiment CSAT Packet", "cat": "customer_support", "score": 48, "sources": ["zendesk.satisfaction_ratings", "helpscout.reports", "freshdesk.tickets"], "one": "Capture customer sentiment and CSAT with rating, free-text comment, ticket linkage, reason code, agent/team, resolution state, and follow-up need.", "problem": "Agents need sentiment/CSAT receipts before coaching, escalation, or churn-risk actions.", "receipts": ["ticket_ref", "rating", "sentiment", "reason_code", "decision"], "forbidden": ["act_on_csat_without_ticket_and_resolution_context", "hide_negative_comment_or_reason", "use_sentiment_to_score_agent_without_review"]},
    {"id": "support.csat_survey_quality_packet", "name": "CSAT Survey Quality Packet", "cat": "benchmark_eval_harness", "score": 47, "sources": ["zendesk.satisfaction_ratings", "helpscout.reports"], "one": "Review CSAT survey quality with response rate, sampling window, bias risk, duplicate responses, reason-code coverage, benchmark caveats, and reporting decision.", "problem": "Agents need survey-quality receipts before using CSAT as operational evidence.", "receipts": ["survey_ref", "response_count", "response_rate", "bias_status", "decision"], "forbidden": ["use_low_response_csat_as_truth_without_caveat", "hide_sampling_or_duplicate_bias", "compare_teams_without_context"]},
    {"id": "support.ticket_duplicate_merge_packet", "name": "Ticket Duplicate Merge Packet", "cat": "context_verification", "score": 48, "sources": ["zendesk.tickets", "freshdesk.tickets", "helpscout.conversations"], "one": "Detect duplicate tickets/conversations with requester, subject, body similarity, order/account, timestamps, product, linked issues, merge target, and audit trail.", "problem": "Agents need duplicate receipts before merging or closing tickets.", "receipts": ["ticket_ref", "duplicate_candidate_count", "merge_target_ref", "confidence", "decision"], "forbidden": ["merge_distinct_customer_issues", "close_duplicate_without_source_receipt", "hide_conflicting_requester_or_order_context"]},
    {"id": "support.root_cause_tagging_packet", "name": "Root Cause Tagging Packet", "cat": "structured_extraction", "score": 48, "sources": ["zendesk.tickets", "intercom.tickets", "salesforce.case_object"], "one": "Tag root causes with product area, defect/education/billing/policy class, evidence snippets, linked incident/bug, confidence, and reviewer status.", "problem": "Agents need root-cause receipts before routing support insights to product or engineering.", "receipts": ["ticket_ref", "root_cause", "product_area", "linked_issue_ref", "decision"], "forbidden": ["tag_root_cause_without_evidence_or_confidence", "hide_low_confidence_or_missing_product_area", "create_product_signal_from_unreviewed_ticket"]},
    {"id": "support.support_qa_scorecard_packet", "name": "Support QA Scorecard Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["helpscout.reports", "zendesk.tickets", "freshdesk.tickets"], "one": "Score support interactions by policy compliance, empathy, accuracy, citation quality, resolution, escalation, customer tone, reviewer notes, and coaching action.", "problem": "Agents need QA receipts before evaluating support quality or triggering coaching.", "receipts": ["conversation_ref", "scorecard_ref", "score", "reviewer_ref", "decision"], "forbidden": ["score_agent_without_policy_and_context", "hide_review_notes_or_disagreement", "use_qa_score_for_punitive_action_without_review"]},
    {"id": "support.agent_coaching_feedback_packet", "name": "Agent Coaching Feedback Packet", "cat": "human_approval_review", "score": 47, "sources": ["helpscout.reports", "zendesk.macros"], "one": "Prepare coaching feedback with QA findings, example snippets, policy references, suggested macro/article changes, agent acknowledgement, and follow-up status.", "problem": "Agents need coaching receipts before turning QA into team guidance.", "receipts": ["agent_ref", "qa_ref", "coaching_topic", "ack_status", "decision"], "forbidden": ["coach_from_anonymized_or_unverified_snippet", "publish_feedback_without_context_or_policy_reference", "hide_agent_acknowledgement_status"]},
    {"id": "support.refund_return_policy_reconcile_packet", "name": "Refund Return Policy Reconcile Packet", "cat": "customer_support", "score": 49, "sources": ["zendesk.tickets", "hubspot.tickets", "freshdesk.tickets"], "one": "Reconcile refund/return requests with policy, order/account evidence, eligibility, amount, approval authority, customer reply, and finance/ops handoff.", "problem": "Agents need policy receipts before promising or initiating refunds and returns.", "receipts": ["ticket_ref", "policy_ref", "eligibility_status", "approval_ref", "decision"], "forbidden": ["promise_or_issue_refund_without_policy_and_approval", "hide_order_or_eligibility_gap", "route_finance_action_without_audit"]},
    {"id": "support.status_incident_customer_update_packet", "name": "Status Incident Customer Update Packet", "cat": "notification_alerting", "score": 49, "sources": ["zendesk.triggers", "intercom.conversations", "jira.service_management_sla"], "one": "Coordinate incident customer updates with affected tickets, incident link, approved status text, audience, channel, timing, owner, and acknowledgement tracking.", "problem": "Agents need status-update receipts before sending incident communications.", "receipts": ["incident_ref", "affected_ticket_count", "message_ref", "audience_scope", "decision"], "forbidden": ["send_incident_update_without_approved_message", "notify_wrong_customer_segment", "hide_affected_ticket_scope_or_ack_status"]},
    {"id": "support.customer_health_risk_packet", "name": "Customer Health Risk Packet", "cat": "sales_marketing_ops", "score": 48, "sources": ["gainsight.scorecards", "hubspot.tickets", "salesforce.case_object"], "one": "Compute customer health risk from support volume, severity, CSAT, SLA breaches, open escalations, product area, account tier, scorecard measures, and owner.", "problem": "Agents need health receipts before creating churn-risk or customer-success actions.", "receipts": ["account_ref", "health_score", "risk_factor_count", "owner_ref", "decision"], "forbidden": ["flag_customer_risk_without_support_and_scorecard_evidence", "hide_open_escalation_or_sla_breach", "trigger_cs_action_without_owner"]},
    {"id": "support.renewal_expansion_signal_packet", "name": "Renewal Expansion Signal Packet", "cat": "sales_marketing_ops", "score": 47, "sources": ["gainsight.scorecards", "hubspot.tickets", "salesforce.case_object"], "one": "Identify renewal/expansion signals from resolved blockers, recurring support themes, satisfaction, account tier, product usage notes, health score, and CSM review.", "problem": "Agents need support-derived signal receipts before surfacing revenue actions.", "receipts": ["account_ref", "signal_type", "support_evidence_count", "csm_review_status", "decision"], "forbidden": ["create_revenue_signal_from_unreviewed_support_data", "hide_active_blocker_or_negative_csat", "contact_customer_without_csm_review"]},
    {"id": "support.community_forum_deflection_packet", "name": "Community Forum Deflection Packet", "cat": "customer_support", "score": 47, "sources": ["zendesk.help_center_search", "hubspot.knowledge_base", "intercom.articles"], "one": "Map forum/help-center deflection with search query, clicked article, accepted answer, unresolved path, ticket creation, article gap, and knowledge-update recommendation.", "problem": "Agents need deflection receipts before claiming help-center or community self-service success.", "receipts": ["query_ref", "article_ref", "accepted_status", "ticket_created_status", "decision"], "forbidden": ["count_click_as_resolution_without_feedback_or_ticket_signal", "hide_failed_deflection_or_article_gap", "recommend_article_update_without_query_evidence"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "help-center article, macro, saved reply, or AI-content source used for customer answers without visibility, freshness, locale, owner, citation, and approval receipts", "url": URLS["zendesk.help_center_articles"], "reason": "Support knowledge can be stale, restricted, localized incorrectly, or policy-sensitive.", "risk": "unsafe", "safe_alternative": "Use article manifests, freshness packets, locale coverage, visibility gates, macro review, and deflection-quality packets."},
    {"item": "ticket classified, assigned, merged, closed, escalated, or reprioritized without requester/channel context, confidence, SLA/customer-tier evidence, dedupe checks, and audit receipt", "url": URLS["zendesk.tickets"], "reason": "Ticket workflow automation can misroute customer issues or hide unresolved work.", "risk": "unsafe", "safe_alternative": "Use intake normalization, classification, routing, duplicate merge, SLA breach, and escalation runbook packets."},
    {"item": "customer-facing reply, refund promise, incident update, or account action sent automatically without policy check, source citations, authority, approval, and audit trail", "url": URLS["helpscout.conversations"], "reason": "External support communications create customer commitments and compliance risk.", "risk": "unsafe", "safe_alternative": "Use reply approval, refund policy reconciliation, incident update, and bot handoff packets."},
    {"item": "AI ticket deflection or bot handoff counted as success without article citations, unsupported-claim checks, customer feedback, resolution signal, and escalation path", "url": URLS["intercom.ai_content"], "reason": "Deflection metrics can hide unresolved customer pain and hallucinated support answers.", "risk": "unsafe", "safe_alternative": "Use AI answer deflection quality, RAG grounding, bot handoff, and community deflection packets."},
    {"item": "support QA, CSAT, health score, renewal signal, or coaching action used to evaluate teams or trigger revenue workflows without context, caveats, reviewer notes, and owner review", "url": URLS["gainsight.scorecards"], "reason": "Customer-success and support metrics can create bad incentives when detached from evidence.", "risk": "unsafe", "safe_alternative": "Use CSAT quality, support QA scorecard, coaching feedback, customer health risk, and renewal signal packets."},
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
    marker = "## Batch 58 - Customer support knowledge bases, help centers, ticket deflection, support QA, escalation, and customer-success workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for Zendesk Guide/tickets/triggers/automations/SLA/macros/CSAT, Intercom articles/conversations/tickets/AI content, Freshdesk tickets/solutions/SLA, Help Scout conversations/docs/saved replies/reports, Jira Service Management SLAs, Salesforce Case/Knowledge, HubSpot tickets/knowledge base, and Gainsight scorecards.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["ticket deflection quality workflow", "support SLA escalation workflow", "customer reply approval workflow", "support QA scorecard workflow", "customer health risk workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["help center article freshness endpoint", "ticket classification receipt endpoint", "SLA breach alert endpoint", "reply approval webhook", "CSAT health signal endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["support knowledge freshness worker", "ticket duplicate detection worker", "AI deflection evaluation worker", "support QA scoring worker", "customer health aggregation worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["support reply reviewer", "ticket classification explainer", "support thread summarizer", "macro policy reviewer", "customer health risk summarizer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["support article manifest MCP tool", "ticket classification MCP tool", "SLA escalation MCP tool", "reply approval MCP tool", "customer health signal MCP tool"])
    write_json(ROOT / "catalog" / "support-customer-success-patterns.json", {"schema": "common-capability-actions.support_customer_success_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "support-customer-success-worker-actions.md").write_text(f"""# Customer Support Knowledge Bases, Help Centers, Ticket Deflection, Support QA, Escalation, And Customer-Success Worker Actions

Batch completed: `{NOW}`

This slice adds help-center manifests, article freshness, locale coverage,
visibility gates, ticket intake/classification/routing, SLA breach detection,
escalation runbooks, macro review, AI deflection quality, bot handoff,
conversation summaries, reply approvals, CSAT/sentiment, duplicate merge,
root-cause tagging, QA scorecards, coaching, refund/return policy
reconciliation, incident updates, customer health, renewal/expansion signals,
and community/forum deflection actions.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "support-customer-success.md"
    marker = "## Batch 58 Expansion"
    text = path.read_text() if path.exists() else "# Customer Support / Help Center / Ticket Deflection / Support QA / Customer Success Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Help centers and support knowledge: article manifests, freshness, locale
  coverage, visibility, macros, AI content, and deflection quality.
- Ticket operations: intake normalization, classification, assignment,
  duplicates, root cause, SLA breach, escalation, and status updates.
- External communications: reply drafting, approvals, refund/return policy,
  incident messages, and customer-safe handoff context.
- Support QA and customer success: CSAT, QA scorecards, coaching, health risk,
  renewal/expansion signals, and forum deflection.

Representative Batch 58 action IDs:

{action_ids}

Primary Batch 58 report:

```text
/home/username/code_projects/common-capability-actions/reports/support-customer-success-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: fifty-eight bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 58 added customer support knowledge base, help center, ticket deflection,
support QA, escalation, and customer-success workflow actions. High-fit
additions include help-center manifests, article freshness, locale coverage,
visibility gates, ticket intake, classification, routing, SLA breach detection,
escalation runbooks, macro review, AI deflection quality, bot handoff, thread
summaries, reply approvals, CSAT/sentiment, duplicate merge, root-cause tagging,
QA scorecards, coaching, refund policy reconciliation, incident updates,
customer health risk, renewal signals, and forum deflection.

Strategic finding:

Teleon should treat customer support automation as governed customer-impacting
work. Knowledge content, ticket state, replies, escalations, QA, CSAT, and
customer-success signals need source-backed receipts and human approval
boundaries before agents act externally.

No packages were installed. No Zendesk, Intercom, Freshdesk, Help Scout, Jira
Service Management, Salesforce, HubSpot, Gainsight, cloud resource, paid API,
secret, browser, container, or production support/customer-success system was
used by this batch.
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
        "Zendesk, Intercom, Freshdesk, Help Scout, HubSpot, and Salesforce docs for help-center articles, tickets, conversations, macros, AI content, saved replies, and support KB workflows",
        "Zendesk/Freshdesk/Jira SLA and automation docs for SLA breach, escalation, triggers, automations, and ticket routing workflows",
        "Help Scout reports, Zendesk satisfaction ratings, Gainsight scorecards, HubSpot/Salesforce customer records for support QA, CSAT, customer health, renewal, and customer-success workflows",
    ]
    state["batch_58"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/support-customer-success-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_58"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 58 - Customer support knowledge bases, help centers, ticket deflection, support QA, escalation, and customer-success workflows"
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
- Added `catalog/support-customer-success-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/support-customer-success-worker-actions.md`.
- Added `use-cases/support-customer-success.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Help-center and macro content needs freshness, visibility, locale, citation,
  and owner receipts before customer-facing use.
- Ticket automation needs intake, classification, routing, SLA, escalation,
  duplicate, root-cause, and audit receipts.
- External customer replies, refunds, returns, and incident messages need
  approval, policy, source, and authority receipts.
- Support QA and customer-success signals need caveats and reviewer evidence
  before driving coaching or revenue workflows.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No support platform, customer-success system, cloud resource, paid API,
  secret, browser, container, or production customer system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 58" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 58

Completed customer support knowledge bases, help centers, ticket deflection,
support QA, escalation, and customer-success workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/support-customer-success-worker-actions.md
```

New high-fit support/customer-success candidates:

- `support.help_center_article_manifest_packet`
- `support.article_freshness_staleness_packet`
- `support.ticket_intake_channel_normalization_packet`
- `support.ticket_classification_priority_packet`
- `support.sla_policy_breach_packet`
- `support.ai_answer_deflection_quality_packet`
- `support.reply_draft_approval_packet`
- `support.support_qa_scorecard_packet`
- `support.customer_health_risk_packet`
- `support.community_forum_deflection_packet`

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
