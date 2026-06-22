# Workflow Automation Templates, Integration Platforms, No-Code Agent Workflows, And Business Process Automation Worker Actions

Batch completed: `2026-06-10T01:48:39Z`

This slice adds workflow template intake, connector manifests, credential scope
review, trigger contracts, webhook validation, action side-effect packets,
branch/loop/fanout controls, human approval pauses, error handling, execution
replay, version rollback, no-code AI/agent prompt steps, CRM/support/finance/
forms/SLA/calendar/chat/repo/ticket/table automation, connector policy, and
BPMN process conformance actions.

## Sources

- n8n Workflows: https://docs.n8n.io/workflows/
- n8n Workflow Templates: https://docs.n8n.io/workflows/templates/
- n8n Credentials: https://docs.n8n.io/credentials/
- n8n Executions: https://docs.n8n.io/workflows/executions/
- n8n Error Handling: https://docs.n8n.io/flow-logic/error-handling/
- n8n Advanced AI: https://docs.n8n.io/advanced-ai/
- Zapier Platform Build: https://docs.zapier.com/platform/build
- Zapier Platform Triggers: https://docs.zapier.com/platform/build/triggers
- Zapier Platform Creates and Searches: https://docs.zapier.com/platform/build/creates
- Make Scenarios: https://www.make.com/en/help/scenarios/getting-started-with-scenarios
- Make Webhooks: https://www.make.com/en/help/tools/webhooks
- Pipedream Workflows: https://pipedream.com/docs/workflows/
- Pipedream Sources: https://pipedream.com/docs/sources/
- Activepieces Flows: https://www.activepieces.com/docs/building-flows/overview
- Airtable Automations Overview: https://support.airtable.com/docs/automations-overview
- Power Automate Cloud Flows: https://learn.microsoft.com/en-us/power-automate/get-started-logic-flow
- GitHub Actions Workflow Syntax: https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions
- GitHub Actions Events: https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/events-that-trigger-workflows
- Slack Workflows: https://api.slack.com/automation/workflows
- Jira Automation: https://support.atlassian.com/cloud-automation/docs/what-is-automation/
- HubSpot Workflows: https://knowledge.hubspot.com/workflows/create-workflows
- Salesforce Flow Builder: https://help.salesforce.com/s/articleView?id=sf.flow_builder.htm&type=5
- Apps Script Triggers: https://developers.google.com/apps-script/guides/triggers
- Workato Recipes: https://docs.workato.com/recipes.html
- Camunda BPMN Primer: https://docs.camunda.io/docs/components/modeler/bpmn/bpmn-primer/

## New Actions

- `workflow.automation_template_intake_packet` (50/50): Capture reusable workflow templates with purpose, trigger, actions, required credentials, side effects, owner, test fixture, rollback path, and adoption signal.
- `workflow.connector_capability_manifest_packet` (50/50): Snapshot connector capabilities by triggers, actions, searches, auth modes, scopes, rate limits, supported objects, side effects, owner, and testing evidence.
- `workflow.credential_scope_rotation_packet` (50/50): Review workflow credentials by connector, auth type, scope, owner, sharing, expiry, rotation schedule, least privilege, and usage inventory.
- `workflow.trigger_event_contract_gate` (49/50): Gate workflow triggers by event source, payload schema, dedupe key, replay behavior, polling/webhook mode, freshness, sample payloads, and owner.
- `workflow.webhook_trigger_validation_packet` (49/50): Validate incoming webhooks by URL binding, secret/signature status, payload schema, method, replay window, dedupe key, source IP policy, and response behavior.
- `workflow.action_step_side_effect_packet` (49/50): Classify workflow action steps by target object, create/update/delete/send behavior, idempotency key, rollback option, approval need, and output contract.
- `workflow.filter_branch_condition_gate` (48/50): Review conditional branches by predicate, source fields, null handling, route order, default branch, test fixtures, owner, and unreachable path evidence.
- `workflow.loop_batch_fanout_packet` (48/50): Control loop and fanout steps with item source, batch size, concurrency, ordering, rate limits, partial failure behavior, retry policy, and completion criteria.
- `workflow.human_approval_pause_packet` (50/50): Represent workflow approval pauses with pending action, approver, evidence bundle, edit/reject/approve semantics, timeout, reminder policy, and resume receipt.
- `workflow.error_handler_route_packet` (49/50): Route workflow errors by failed step, exception class, retry count, owner, notification target, incident/ticket link, dead-letter payload, and remediation status.
- `workflow.execution_history_replay_packet` (49/50): Prepare execution replay packets with original trigger payload, step outputs, credentials redaction, status, timing, retry history, deterministic fixture, and replay decision.
- `workflow.version_publish_rollback_packet` (49/50): Gate workflow publish events by version, diff, trigger/action changes, tests, approvals, rollout target, active/inactive state, and rollback version.
- `workflow.no_code_agent_prompt_step_gate` (49/50): Review no-code AI/agent steps by prompt, tools, memory, model/provider, input fields, output schema, eval fixture, human review, and downstream side effects.
- `workflow.crm_lead_routing_packet` (48/50): Automate lead routing with enrollment trigger, qualification fields, owner assignment, dedupe, SLA timer, notification, CRM write receipt, and exception path.
- `workflow.support_ticket_triage_automation_packet` (48/50): Triages tickets with trigger, customer/source metadata, category, priority, assignment, SLA, Slack/escalation path, duplicate handling, and audit receipt.
- `workflow.invoice_receipt_sync_packet` (48/50): Sync invoice/receipt records by source, vendor/customer, amount, currency, tax fields, attachment, destination ledger, duplicate key, approval status, and error route.
- `workflow.form_submission_enrichment_packet` (48/50): Process form submissions with payload schema, spam/consent fields, enrichment calls, normalized record, destination table/CRM, duplicate handling, and reviewer path.
- `workflow.sla_notification_escalation_packet` (48/50): Escalate SLA risks with timer trigger, breached object, owner, channel, message template, dedupe, quiet hours, acknowledgement, and closure receipt.
- `workflow.calendar_meeting_followup_packet` (47/50): Automate meeting followups with calendar trigger, attendee consent, CRM/contact match, summary source, task creation, email draft/send policy, and audit log.
- `workflow.slack_approval_workflow_packet` (48/50): Implement Slack approval workflows with trigger, approver group, request payload, message blocks, decision buttons, timeout, audit event, and downstream action gate.
- `workflow.github_issue_pr_automation_packet` (48/50): Automate issue/PR workflows with event trigger, permissions, labels, assignees, checks, comments, branch/environment policy, and loop-prevention receipt.
- `workflow.jira_ticket_transition_policy_packet` (48/50): Gate ticket transitions by trigger, current status, target status, required fields, assignee, SLA, approval, linked incident/change, and audit log.
- `workflow.airtable_record_sync_packet` (47/50): Sync Airtable records with trigger table/view, field mapping, formula/lookup fields, dedupe key, destination write, permission scope, and conflict strategy.
- `workflow.power_automate_connector_policy_packet` (48/50): Review connector policy for cloud flows by connector, credential owner, DLP/data class, environment, trigger/action scope, approval need, and audit status.
- `workflow.bpmn_process_model_conformance_packet` (47/50): Map business workflows to process semantics with start/end events, tasks, gateways, sequence flows, human tasks, exceptions, SLAs, and conformance gaps.

## Highest-Fit Candidates

- `workflow.automation_template_intake_packet` - Automation Template Intake Packet
- `workflow.connector_capability_manifest_packet` - Connector Capability Manifest Packet
- `workflow.credential_scope_rotation_packet` - Credential Scope Rotation Packet
- `workflow.human_approval_pause_packet` - Human Approval Pause Packet
- `workflow.action_step_side_effect_packet` - Action Step Side Effect Packet
- `workflow.error_handler_route_packet` - Error Handler Route Packet
- `workflow.execution_history_replay_packet` - Execution History Replay Packet
- `workflow.no_code_agent_prompt_step_gate` - No Code Agent Prompt Step Gate
- `workflow.trigger_event_contract_gate` - Trigger Event Contract Gate
- `workflow.version_publish_rollback_packet` - Workflow Version Publish Rollback Packet
- `workflow.webhook_trigger_validation_packet` - Webhook Trigger Validation Packet
- `workflow.crm_lead_routing_packet` - CRM Lead Routing Packet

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
