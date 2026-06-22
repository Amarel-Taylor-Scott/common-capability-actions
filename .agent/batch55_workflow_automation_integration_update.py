#!/usr/bin/env python3
"""Append Batch 55 workflow automation, integration platform, no-code agent workflow, and BPA actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T01:48:39Z"
BATCH = 55
SLICE = "workflow automation templates, integration platforms, no-code agent workflows, and business process automation workflows"
NEXT_SLICE = "data integration connectors, ETL and ELT pipelines, reverse ETL, CDC, sync reliability, and data quality workflows"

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
    ("n8n.workflows", "n8n Workflows", "https://docs.n8n.io/workflows/", "n8n", "Official n8n context for workflows, nodes, triggers, actions, executions, credentials, templates, and workflow design."),
    ("n8n.templates", "n8n Workflow Templates", "https://docs.n8n.io/workflows/templates/", "n8n", "Official n8n template context for importing, sharing, adapting, and operationalizing reusable workflow templates."),
    ("n8n.credentials", "n8n Credentials", "https://docs.n8n.io/credentials/", "n8n", "Official n8n credential context for credential storage, sharing, OAuth, API keys, and connector authentication."),
    ("n8n.executions", "n8n Executions", "https://docs.n8n.io/workflows/executions/", "n8n", "Official n8n execution context for workflow execution history, status, input/output data, manual runs, retries, and debugging."),
    ("n8n.error_handling", "n8n Error Handling", "https://docs.n8n.io/flow-logic/error-handling/", "n8n", "Official n8n error-handling context for error workflows, stop-and-error behavior, retries, workflow failures, and execution diagnostics."),
    ("n8n.ai", "n8n Advanced AI", "https://docs.n8n.io/advanced-ai/", "n8n", "Official n8n AI workflow context for AI nodes, agents, prompts, tools, chains, memory, and no-code AI automation."),
    ("zapier.platform_build", "Zapier Platform Build", "https://docs.zapier.com/platform/build", "Zapier", "Official Zapier Platform context for app integrations, triggers, creates/actions, searches, authentication, input fields, and testing."),
    ("zapier.triggers", "Zapier Platform Triggers", "https://docs.zapier.com/platform/build/triggers", "Zapier", "Official Zapier trigger context for polling, REST hooks, trigger definitions, samples, deduplication, and data shape."),
    ("zapier.actions", "Zapier Platform Creates and Searches", "https://docs.zapier.com/platform/build/creates", "Zapier", "Official Zapier action context for creates, input fields, API calls, output data, and side effects."),
    ("make.scenarios", "Make Scenarios", "https://www.make.com/en/help/scenarios/getting-started-with-scenarios", "Make", "Official Make context for scenarios, modules, routes, filters, scheduling, execution, and automation composition."),
    ("make.webhooks", "Make Webhooks", "https://www.make.com/en/help/tools/webhooks", "Make", "Official Make webhook context for custom webhooks, instant triggers, payloads, scenarios, and incoming event handling."),
    ("pipedream.workflows", "Pipedream Workflows", "https://pipedream.com/docs/workflows/", "Pipedream", "Official Pipedream context for workflows, triggers, steps, code, actions, events, deployments, and execution controls."),
    ("pipedream.sources", "Pipedream Sources", "https://pipedream.com/docs/sources/", "Pipedream", "Official Pipedream source context for event sources, polling, webhooks, subscriptions, emits, and event collection."),
    ("activepieces.flows", "Activepieces Flows", "https://www.activepieces.com/docs/building-flows/overview", "Activepieces", "Official Activepieces context for flows, triggers, actions, pieces, connections, branching, loops, and flow building."),
    ("airtable.automations", "Airtable Automations Overview", "https://support.airtable.com/docs/automations-overview", "Airtable", "Official Airtable automation context for triggers, actions, conditions, record updates, email/Slack actions, and automation runs."),
    ("powerautomate.cloud_flows", "Power Automate Cloud Flows", "https://learn.microsoft.com/en-us/power-automate/get-started-logic-flow", "Microsoft", "Official Power Automate context for cloud flows, triggers, actions, connectors, conditions, approvals, and automation design."),
    ("github.actions_syntax", "GitHub Actions Workflow Syntax", "https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions", "GitHub Docs", "Official GitHub Actions syntax context for workflows, jobs, steps, events, permissions, environments, concurrency, and reusable automation."),
    ("github.actions_events", "GitHub Actions Events", "https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/events-that-trigger-workflows", "GitHub Docs", "Official GitHub Actions event context for workflow triggers, pull requests, issues, schedules, dispatch, and webhook-like events."),
    ("slack.workflows", "Slack Workflows", "https://api.slack.com/automation/workflows", "Slack", "Official Slack workflow context for workflow apps, functions, triggers, steps, datastores, and human collaboration automation."),
    ("jira.automation", "Jira Automation", "https://support.atlassian.com/cloud-automation/docs/what-is-automation/", "Atlassian", "Official Atlassian automation context for rules, triggers, conditions, actions, branches, smart values, audit logs, and issue automation."),
    ("hubspot.workflows", "HubSpot Workflows", "https://knowledge.hubspot.com/workflows/create-workflows", "HubSpot", "Official HubSpot workflow context for enrollment triggers, actions, branches, delays, re-enrollment, and CRM automation."),
    ("salesforce.flow_builder", "Salesforce Flow Builder", "https://help.salesforce.com/s/articleView?id=sf.flow_builder.htm&type=5", "Salesforce", "Official Salesforce Flow Builder context for flows, elements, resources, triggers, records, screens, decisions, and business process automation."),
    ("google.apps_script_triggers", "Apps Script Triggers", "https://developers.google.com/apps-script/guides/triggers", "Google Developers", "Official Apps Script trigger context for simple/installable triggers, events, restrictions, authorization, and script automation."),
    ("workato.recipes", "Workato Recipes", "https://docs.workato.com/recipes.html", "Workato", "Official Workato recipe context for triggers, actions, connectors, recipe jobs, errors, reruns, and business workflow automation."),
    ("camunda.bpmn", "Camunda BPMN Primer", "https://docs.camunda.io/docs/components/modeler/bpmn/bpmn-primer/", "Camunda", "Official Camunda BPMN context for process models, events, tasks, gateways, sequence flows, and business-process semantics."),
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
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "durable_workflow", "cloud_function"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_workflow_automation_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_workflow_template_connector_or_business_process_change_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "workflow_connector_trigger_or_process_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + workflow_connector_trigger_or_process_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_workflow_automation_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["publish_mutating_workflow_without_owner_review", "connect_credential_without_scope_receipt", "execute_external_action_without_approval_boundary"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "workflow_connector_trigger_or_process_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenTemplatesHub", "OpenToolsHub", "OpenMCPHub", "OpenReceiptHub", "OpenReviewHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "workflow.automation_template_intake_packet", "name": "Automation Template Intake Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["n8n.templates", "zapier.platform_build", "make.scenarios"], "one": "Capture reusable workflow templates with purpose, trigger, actions, required credentials, side effects, owner, test fixture, rollback path, and adoption signal.", "problem": "Agents need template receipts before turning no-code examples into standard Teleon capabilities.", "receipts": ["template_ref", "trigger_ref", "action_count", "credential_count", "decision"], "forbidden": ["publish_template_without_owner_or_test_fixture", "hide_required_credential_or_side_effect", "claim_template_standard_without_usage_evidence"]},
    {"id": "workflow.connector_capability_manifest_packet", "name": "Connector Capability Manifest Packet", "cat": "api_connector", "score": 50, "sources": ["zapier.platform_build", "workato.recipes", "activepieces.flows"], "one": "Snapshot connector capabilities by triggers, actions, searches, auth modes, scopes, rate limits, supported objects, side effects, owner, and testing evidence.", "problem": "Agents need connector manifests before selecting integration actions across workflow platforms.", "receipts": ["connector_ref", "trigger_count", "action_count", "auth_mode_set", "decision"], "forbidden": ["treat_connector_discovery_as_trust", "hide_rate_limit_or_scope", "invoke_unowned_or_untested_connector"]},
    {"id": "workflow.credential_scope_rotation_packet", "name": "Credential Scope Rotation Packet", "cat": "security_compliance", "score": 50, "sources": ["n8n.credentials", "zapier.platform_build", "google.apps_script_triggers"], "one": "Review workflow credentials by connector, auth type, scope, owner, sharing, expiry, rotation schedule, least privilege, and usage inventory.", "problem": "Agents need credential receipts before binding workflows to external systems.", "receipts": ["credential_ref", "connector_ref", "scope_set", "rotation_status", "decision"], "forbidden": ["share_or_use_broad_credential_without_policy", "hide_credential_owner_or_scope", "run_workflow_with_expired_or_unrotated_secret"]},
    {"id": "workflow.trigger_event_contract_gate", "name": "Trigger Event Contract Gate", "cat": "data_validation", "score": 49, "sources": ["zapier.triggers", "pipedream.sources", "github.actions_events"], "one": "Gate workflow triggers by event source, payload schema, dedupe key, replay behavior, polling/webhook mode, freshness, sample payloads, and owner.", "problem": "Agents need event contracts before relying on triggers for business workflows.", "receipts": ["trigger_ref", "event_source", "schema_hash", "dedupe_key_status", "decision"], "forbidden": ["trigger_without_sample_payload_or_dedupe_key", "hide_polling_or_replay_behavior", "treat_stale_trigger_payload_as_current"]},
    {"id": "workflow.webhook_trigger_validation_packet", "name": "Webhook Trigger Validation Packet", "cat": "api_connector", "score": 49, "sources": ["make.webhooks", "pipedream.workflows", "n8n.workflows"], "one": "Validate incoming webhooks by URL binding, secret/signature status, payload schema, method, replay window, dedupe key, source IP policy, and response behavior.", "problem": "Agents need webhook receipts before exposing workflow endpoints.", "receipts": ["webhook_ref", "method", "signature_status", "schema_hash", "decision"], "forbidden": ["expose_unsigned_mutating_webhook", "accept_payload_without_schema_or_dedupe_review", "hide_public_endpoint_or_replay_window"]},
    {"id": "workflow.action_step_side_effect_packet", "name": "Action Step Side Effect Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["zapier.actions", "n8n.workflows", "pipedream.workflows"], "one": "Classify workflow action steps by target object, create/update/delete/send behavior, idempotency key, rollback option, approval need, and output contract.", "problem": "Agents need side-effect receipts before executing actions against external systems.", "receipts": ["step_ref", "target_system", "side_effect_class", "idempotency_status", "decision"], "forbidden": ["execute_create_update_delete_or_send_without_side_effect_class", "retry_non_idempotent_action_without_guard", "hide_rollback_or_approval_gap"]},
    {"id": "workflow.filter_branch_condition_gate", "name": "Filter Branch Condition Gate", "cat": "workflow_orchestration", "score": 48, "sources": ["make.scenarios", "activepieces.flows", "salesforce.flow_builder"], "one": "Review conditional branches by predicate, source fields, null handling, route order, default branch, test fixtures, owner, and unreachable path evidence.", "problem": "Agents need branch receipts before depending on no-code routing logic.", "receipts": ["branch_ref", "predicate_hash", "test_case_count", "default_path_status", "decision"], "forbidden": ["route_business_process_without_default_or_test_cases", "hide_null_or_missing_field_behavior", "drop_unreachable_path_evidence"]},
    {"id": "workflow.loop_batch_fanout_packet", "name": "Loop Batch Fanout Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["activepieces.flows", "pipedream.workflows", "n8n.workflows"], "one": "Control loop and fanout steps with item source, batch size, concurrency, ordering, rate limits, partial failure behavior, retry policy, and completion criteria.", "problem": "Agents need batch receipts before automating large connector operations.", "receipts": ["loop_ref", "item_count", "batch_size", "concurrency_limit", "decision"], "forbidden": ["fanout_unbounded_external_actions", "ignore_rate_limit_or_partial_failure", "claim_completion_without_item_level_receipts"]},
    {"id": "workflow.human_approval_pause_packet", "name": "Human Approval Pause Packet", "cat": "human_approval_review", "score": 50, "sources": ["powerautomate.cloud_flows", "slack.workflows", "camunda.bpmn"], "one": "Represent workflow approval pauses with pending action, approver, evidence bundle, edit/reject/approve semantics, timeout, reminder policy, and resume receipt.", "problem": "Agents need portable approval pauses for no-code workflows that touch money, customers, access, or external communications.", "receipts": ["approval_ref", "pending_action_ref", "approver_ref", "timeout_policy", "decision"], "forbidden": ["resume_workflow_without_approval_receipt", "treat_timeout_as_approval", "hide_evidence_bundle_or_rejection_reason"]},
    {"id": "workflow.error_handler_route_packet", "name": "Error Handler Route Packet", "cat": "notification_alerting", "score": 49, "sources": ["n8n.error_handling", "workato.recipes", "jira.automation"], "one": "Route workflow errors by failed step, exception class, retry count, owner, notification target, incident/ticket link, dead-letter payload, and remediation status.", "problem": "Agents need error-route receipts before declaring automated workflows production-ready.", "receipts": ["workflow_ref", "failed_step_ref", "error_class", "notification_target", "decision"], "forbidden": ["swallow_failed_workflow_without_alert_or_dlq", "retry_forever_without_owner", "hide_failed_payload_or_remediation_status"]},
    {"id": "workflow.execution_history_replay_packet", "name": "Execution History Replay Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["n8n.executions", "pipedream.workflows", "workato.recipes"], "one": "Prepare execution replay packets with original trigger payload, step outputs, credentials redaction, status, timing, retry history, deterministic fixture, and replay decision.", "problem": "Agents need execution history receipts to debug, test, or replay no-code workflows safely.", "receipts": ["execution_ref", "trigger_payload_hash", "step_count", "replay_status", "decision"], "forbidden": ["replay_mutating_workflow_without_sandbox_or_idempotency", "expose_credentials_or_private_payload", "debug_without_step_output_receipts"]},
    {"id": "workflow.version_publish_rollback_packet", "name": "Workflow Version Publish Rollback Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["n8n.workflows", "github.actions_syntax", "powerautomate.cloud_flows"], "one": "Gate workflow publish events by version, diff, trigger/action changes, tests, approvals, rollout target, active/inactive state, and rollback version.", "problem": "Agents need version receipts before changing live workflow automation.", "receipts": ["workflow_ref", "old_version", "new_version", "test_status", "decision"], "forbidden": ["publish_live_workflow_without_diff_test_and_rollback", "hide_trigger_or_credential_change", "delete_rollback_target"]},
    {"id": "workflow.no_code_agent_prompt_step_gate", "name": "No Code Agent Prompt Step Gate", "cat": "agent_memory_state", "score": 49, "sources": ["n8n.ai", "n8n.workflows", "zapier.actions"], "one": "Review no-code AI/agent steps by prompt, tools, memory, model/provider, input fields, output schema, eval fixture, human review, and downstream side effects.", "problem": "Agents need AI-step receipts before LLM outputs drive workflow actions.", "receipts": ["ai_step_ref", "prompt_hash", "tool_count", "output_schema_status", "decision"], "forbidden": ["let_llm_output_trigger_external_action_without_schema_or_review", "hide_prompt_or_memory_context", "skip_eval_fixture_for_agent_step"]},
    {"id": "workflow.crm_lead_routing_packet", "name": "CRM Lead Routing Packet", "cat": "sales_marketing_ops", "score": 48, "sources": ["hubspot.workflows", "salesforce.flow_builder", "zapier.actions"], "one": "Automate lead routing with enrollment trigger, qualification fields, owner assignment, dedupe, SLA timer, notification, CRM write receipt, and exception path.", "problem": "Agents need CRM routing receipts before standardizing sales automation actions.", "receipts": ["lead_ref", "crm_ref", "assignment_rule", "sla_status", "decision"], "forbidden": ["route_lead_without_dedupe_or_owner_rule", "overwrite_crm_owner_without_policy", "hide_failed_crm_write"]},
    {"id": "workflow.support_ticket_triage_automation_packet", "name": "Support Ticket Triage Automation Packet", "cat": "customer_support", "score": 48, "sources": ["jira.automation", "hubspot.workflows", "slack.workflows"], "one": "Triages tickets with trigger, customer/source metadata, category, priority, assignment, SLA, Slack/escalation path, duplicate handling, and audit receipt.", "problem": "Agents need support triage receipts before routing customer issues automatically.", "receipts": ["ticket_ref", "priority", "assignee_ref", "sla_status", "decision"], "forbidden": ["assign_or_close_ticket_without_priority_and_owner_receipt", "hide_duplicate_or_escalation_gap", "notify_customer_without_approval_policy"]},
    {"id": "workflow.invoice_receipt_sync_packet", "name": "Invoice Receipt Sync Packet", "cat": "finance_accounting", "score": 48, "sources": ["zapier.actions", "make.scenarios", "workato.recipes"], "one": "Sync invoice/receipt records by source, vendor/customer, amount, currency, tax fields, attachment, destination ledger, duplicate key, approval status, and error route.", "problem": "Agents need finance sync receipts before automating accounting updates.", "receipts": ["invoice_ref", "source_system", "destination_system", "duplicate_key_status", "decision"], "forbidden": ["write_finance_record_without_duplicate_and_approval_check", "drop_attachment_or_tax_field", "hide_failed_ledger_sync"]},
    {"id": "workflow.form_submission_enrichment_packet", "name": "Form Submission Enrichment Packet", "cat": "data_ingestion", "score": 48, "sources": ["airtable.automations", "zapier.triggers", "n8n.workflows"], "one": "Process form submissions with payload schema, spam/consent fields, enrichment calls, normalized record, destination table/CRM, duplicate handling, and reviewer path.", "problem": "Agents need form-ingestion receipts before turning submissions into operational records.", "receipts": ["submission_ref", "schema_hash", "consent_status", "destination_ref", "decision"], "forbidden": ["ingest_form_without_consent_or_spam_review", "enrich_person_without_policy", "write_duplicate_or_unmapped_record"]},
    {"id": "workflow.sla_notification_escalation_packet", "name": "SLA Notification Escalation Packet", "cat": "notification_alerting", "score": 48, "sources": ["jira.automation", "slack.workflows", "hubspot.workflows"], "one": "Escalate SLA risks with timer trigger, breached object, owner, channel, message template, dedupe, quiet hours, acknowledgement, and closure receipt.", "problem": "Agents need escalation receipts before automating operational notifications.", "receipts": ["sla_ref", "owner_ref", "channel_ref", "ack_status", "decision"], "forbidden": ["page_or_notify_without_owner_and_dedupe", "ignore_quiet_hours_or_acknowledgement", "close_escalation_without_resolution"]},
    {"id": "workflow.calendar_meeting_followup_packet", "name": "Calendar Meeting Followup Packet", "cat": "sales_marketing_ops", "score": 47, "sources": ["google.apps_script_triggers", "zapier.actions", "hubspot.workflows"], "one": "Automate meeting followups with calendar trigger, attendee consent, CRM/contact match, summary source, task creation, email draft/send policy, and audit log.", "problem": "Agents need followup receipts before sending or drafting customer communications.", "receipts": ["meeting_ref", "attendee_count", "crm_match_status", "send_policy", "decision"], "forbidden": ["send_followup_without_consent_or_review_policy", "write_crm_task_to_wrong_contact", "hide_summary_source"]},
    {"id": "workflow.slack_approval_workflow_packet", "name": "Slack Approval Workflow Packet", "cat": "human_approval_review", "score": 48, "sources": ["slack.workflows", "powerautomate.cloud_flows", "camunda.bpmn"], "one": "Implement Slack approval workflows with trigger, approver group, request payload, message blocks, decision buttons, timeout, audit event, and downstream action gate.", "problem": "Agents need collaboration-native approval receipts before mutating systems from chat.", "receipts": ["approval_ref", "channel_ref", "approver_group", "decision_event", "decision"], "forbidden": ["treat_chat_message_as_approval_without_button_or_audit", "approve_from_unverified_user", "execute_downstream_action_after_rejection"]},
    {"id": "workflow.github_issue_pr_automation_packet", "name": "GitHub Issue PR Automation Packet", "cat": "code_intelligence", "score": 48, "sources": ["github.actions_syntax", "github.actions_events", "zapier.actions"], "one": "Automate issue/PR workflows with event trigger, permissions, labels, assignees, checks, comments, branch/environment policy, and loop-prevention receipt.", "problem": "Agents need repo automation receipts before changing developer workflow state.", "receipts": ["repo_ref", "event_name", "permission_scope", "loop_prevention_status", "decision"], "forbidden": ["grant_workflow_broad_repo_permissions", "post_or_label_without_loop_guard", "bypass_branch_or_environment_policy"]},
    {"id": "workflow.jira_ticket_transition_policy_packet", "name": "Jira Ticket Transition Policy Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["jira.automation", "camunda.bpmn"], "one": "Gate ticket transitions by trigger, current status, target status, required fields, assignee, SLA, approval, linked incident/change, and audit log.", "problem": "Agents need ticket-transition receipts before moving operational work across process states.", "receipts": ["ticket_ref", "from_status", "to_status", "required_field_status", "decision"], "forbidden": ["transition_ticket_without_required_fields_or_approval", "hide_sla_or_linked_change_context", "close_work_without_resolution_evidence"]},
    {"id": "workflow.airtable_record_sync_packet", "name": "Airtable Record Sync Packet", "cat": "data_validation", "score": 47, "sources": ["airtable.automations", "make.scenarios", "zapier.actions"], "one": "Sync Airtable records with trigger table/view, field mapping, formula/lookup fields, dedupe key, destination write, permission scope, and conflict strategy.", "problem": "Agents need table-sync receipts before moving semi-structured business data.", "receipts": ["table_ref", "field_mapping_hash", "dedupe_key_status", "conflict_strategy", "decision"], "forbidden": ["sync_table_without_field_mapping_and_conflict_policy", "overwrite_lookup_or_formula_fields_without_review", "hide_duplicate_record_conflict"]},
    {"id": "workflow.power_automate_connector_policy_packet", "name": "Power Automate Connector Policy Packet", "cat": "security_compliance", "score": 48, "sources": ["powerautomate.cloud_flows", "zapier.platform_build", "n8n.credentials"], "one": "Review connector policy for cloud flows by connector, credential owner, DLP/data class, environment, trigger/action scope, approval need, and audit status.", "problem": "Agents need connector policy receipts before standardizing enterprise workflow actions.", "receipts": ["connector_ref", "environment_ref", "data_class", "approval_status", "decision"], "forbidden": ["connect_restricted_data_source_without_policy", "hide_environment_or_owner", "cross_dlp_boundary_without_review"]},
    {"id": "workflow.bpmn_process_model_conformance_packet", "name": "BPMN Process Model Conformance Packet", "cat": "workflow_orchestration", "score": 47, "sources": ["camunda.bpmn", "salesforce.flow_builder", "powerautomate.cloud_flows"], "one": "Map business workflows to process semantics with start/end events, tasks, gateways, sequence flows, human tasks, exceptions, SLAs, and conformance gaps.", "problem": "Agents need process-model receipts before turning business processes into automations.", "receipts": ["process_ref", "task_count", "gateway_count", "exception_path_count", "decision"], "forbidden": ["automate_process_without_exception_or_human_task_model", "hide_unmodeled_manual_work", "claim_bpmn_conformance_without_path_review"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "workflow template, recipe, Zap, scenario, flow, or action copied from a public gallery and treated as production-ready without owner, credential, test fixture, side-effect, and rollback receipts", "url": URLS["n8n.templates"], "reason": "Template discovery is not a trust or operational-readiness signal.", "risk": "unsafe", "safe_alternative": "Use automation template intake packets, connector manifests, action side-effect packets, and version publish rollback gates."},
    {"item": "workflow credential or connector authorized with broad scopes, shared owner, missing rotation, or unclear data class and then reused across business workflows", "url": URLS["n8n.credentials"], "reason": "No-code workflow credentials often become high-impact cross-system access paths.", "risk": "secret_leak", "safe_alternative": "Use credential scope rotation packets and connector policy packets before workflow activation."},
    {"item": "webhook, trigger, or polling workflow exposed without payload schema, signature/secret, dedupe key, replay behavior, source ownership, and rate limit review", "url": URLS["make.webhooks"], "reason": "Weak trigger contracts cause duplicate writes, spoofed events, and inconsistent workflow state.", "risk": "unsafe", "safe_alternative": "Use trigger event contract gates, webhook validation packets, and execution replay packets."},
    {"item": "LLM or no-code agent step allowed to create, update, delete, send, or route records from unstructured output without schema, eval fixture, human review, and downstream side-effect policy", "url": URLS["n8n.ai"], "reason": "Agentic workflow steps can turn model uncertainty into external business actions.", "risk": "unsafe", "safe_alternative": "Use no-code agent prompt step gates, action side-effect packets, human approval pauses, and error-route packets."},
    {"item": "business workflow run declared successful while failed branches, partial fanout, hidden manual work, unmodeled exceptions, or stale execution history remain unresolved", "url": URLS["camunda.bpmn"], "reason": "Business process automation requires complete path, exception, and audit evidence.", "risk": "unsafe", "safe_alternative": "Use loop batch fanout packets, error handler routes, execution replay, BPMN conformance packets, and SLA escalation packets."},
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
    marker = "## Batch 55 - Workflow automation templates, integration platforms, no-code agent workflows, and business process automation workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for n8n workflows/templates/credentials/executions/error handling/AI automation, Zapier Platform triggers/actions, Make scenarios/webhooks, Pipedream workflows/sources, Activepieces flows, Airtable automations, Power Automate cloud flows, GitHub Actions workflows/events, Slack workflows, Jira Automation, HubSpot workflows, Salesforce Flow Builder, Apps Script triggers, Workato recipes, and Camunda BPMN process modeling.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["workflow template intake workflow", "connector manifest workflow", "trigger event contract workflow", "no-code agent step gate workflow", "BPMN conformance workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["workflow webhook validation endpoint", "connector manifest receipt endpoint", "workflow execution replay endpoint", "workflow version rollback endpoint", "SLA escalation endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["workflow execution history replay worker", "connector credential inventory worker", "workflow error route worker", "template adoption metrics worker", "business process conformance worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["workflow template reviewer", "connector side-effect classifier", "trigger schema explainer", "no-code agent step reviewer", "BPMN exception path summarizer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["workflow template intake MCP tool", "connector manifest MCP tool", "trigger validation MCP tool", "workflow replay MCP tool", "business process conformance MCP tool"])
    write_json(ROOT / "catalog" / "workflow-automation-integration-patterns.json", {"schema": "common-capability-actions.workflow_automation_integration_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "workflow-automation-integration-worker-actions.md").write_text(f"""# Workflow Automation Templates, Integration Platforms, No-Code Agent Workflows, And Business Process Automation Worker Actions

Batch completed: `{NOW}`

This slice adds workflow template intake, connector manifests, credential scope
review, trigger contracts, webhook validation, action side-effect packets,
branch/loop/fanout controls, human approval pauses, error handling, execution
replay, version rollback, no-code AI/agent prompt steps, CRM/support/finance/
forms/SLA/calendar/chat/repo/ticket/table automation, connector policy, and
BPMN process conformance actions.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- No-code workflow templates should be treated as candidate capabilities until
  trigger, action, credential, side-effect, owner, test, and rollback receipts
  exist.
- Connector catalogs need capability manifests and credential-scope receipts
  before agents choose actions across systems.
- Business process automation requires explicit exception paths, human
  approvals, execution replay, partial-failure handling, and process-model
  conformance evidence.
- LLM/agent steps in no-code workflow builders need prompt, tool, memory,
  output-schema, eval, and downstream side-effect gates.

## Honest Gaps

- No package was installed and no n8n, Zapier, Make, Pipedream, Activepieces,
  Airtable, Power Automate, GitHub Actions, Slack, Jira, HubSpot, Salesforce,
  Apps Script, Workato, Camunda, cloud resource, paid API, secret, browser,
  container, or production workflow system was executed or called by this
  batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local workflow automation integration is
  configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "workflow-automation-integration.md"
    marker = "## Batch 55 Expansion"
    text = path.read_text() if path.exists() else "# Workflow Automation / Integration Platforms / No-Code Agent Workflow Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Reusable workflow templates: intake, ownership, trigger/action maps,
  credentials, tests, rollout, rollback, and adoption evidence.
- Integration connectors: capability manifests, credential scopes, webhooks,
  event contracts, side-effect classification, and policy gates.
- Business process automation: approvals, branches, loops, error handlers,
  execution replay, SLA escalation, process-state transitions, and BPMN
  conformance.
- No-code AI/agent workflows: prompt/tool/memory/output-schema review before
  LLM outputs drive external system actions.

Representative Batch 55 action IDs:

{action_ids}

Primary Batch 55 report:

```text
/home/username/code_projects/common-capability-actions/reports/workflow-automation-integration-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: fifty-five bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 55 added workflow automation template, integration platform, no-code
agent workflow, and business process automation actions. High-fit additions
include automation template intake, connector manifests, credential scope and
rotation, trigger event contracts, webhook validation, action side-effect
classification, branch and fanout controls, approval pauses, error routes,
execution replay, version rollback, no-code agent prompt gates, CRM/support/
finance/forms/SLA/calendar/chat/repo/ticket/table automation, connector
policy, and BPMN conformance packets.

Strategic finding:

Teleon should treat no-code and integration workflows as governed capability
assembly. Workflow templates, triggers, connectors, credentials, action steps,
branching logic, human approvals, execution history, and process models should
all carry evidence receipts before agents standardize them as capabilities.

No packages were installed. No n8n, Zapier, Make, Pipedream, Activepieces,
Airtable, Power Automate, GitHub Actions, Slack, Jira, HubSpot, Salesforce,
Apps Script, Workato, Camunda, cloud resource, paid API, secret, browser,
container, or production workflow system was used by this batch.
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
        "n8n, Zapier, Make, Pipedream, Activepieces, Airtable, Power Automate, Workato, and Apps Script docs for workflow templates, connectors, credentials, triggers, webhooks, actions, executions, and error handling",
        "Slack workflows, Jira Automation, HubSpot workflows, Salesforce Flow Builder, GitHub Actions, and Camunda BPMN for business process automation, approvals, tickets, CRM, repo workflows, and process conformance",
        "No-code AI workflow docs for prompt/tool/memory/output-schema gates before LLM outputs drive connector side effects",
    ]
    state["batch_55"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/workflow-automation-integration-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_55"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 55 - Workflow automation templates, integration platforms, no-code agent workflows, and business process automation workflows"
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
- Added `catalog/workflow-automation-integration-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/workflow-automation-integration-worker-actions.md`.
- Added `use-cases/workflow-automation-integration.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- No-code templates need owner, credential, trigger, action, side-effect,
  test, rollback, and adoption receipts before standardization.
- Connectors need manifests that expose triggers, actions, auth scopes, rate
  limits, side effects, and supported objects.
- Business process automation needs exception paths, human approvals, replay,
  error routing, partial-failure handling, and process conformance evidence.
- No-code AI steps need prompt/tool/memory/output-schema and downstream
  side-effect gates.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No workflow platform, connector, cloud resource, paid API, secret, browser,
  container, or production workflow system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 55" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 55

Completed workflow automation templates, integration platforms, no-code agent
workflows, and business process automation research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/workflow-automation-integration-worker-actions.md
```

New high-fit workflow automation candidates:

- `workflow.automation_template_intake_packet`
- `workflow.connector_capability_manifest_packet`
- `workflow.credential_scope_rotation_packet`
- `workflow.trigger_event_contract_gate`
- `workflow.webhook_trigger_validation_packet`
- `workflow.action_step_side_effect_packet`
- `workflow.human_approval_pause_packet`
- `workflow.execution_history_replay_packet`
- `workflow.no_code_agent_prompt_step_gate`
- `workflow.bpmn_process_model_conformance_packet`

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
