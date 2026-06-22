#!/usr/bin/env python3
"""Append Batch 54 AI agent operations, tool governance, prompt lifecycle, and human approval actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T01:40:26Z"
BATCH = 54
SLICE = "AI agent operations, tool governance, prompt lifecycle, autonomous workflow controls, and human approval workflows"
NEXT_SLICE = "workflow automation templates, integration platforms, no-code agent workflows, and business process automation workflows"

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
    ("mcp.specification", "Model Context Protocol Specification", "https://modelcontextprotocol.io/specification/2025-06-18", "Model Context Protocol", "Official MCP context for client/server architecture, capabilities, lifecycle, transports, utilities, roots, sampling, elicitation, resources, prompts, and tools."),
    ("mcp.tools", "MCP Tools", "https://modelcontextprotocol.io/specification/2025-06-18/server/tools", "Model Context Protocol", "Official MCP tool context for tool discovery, input schemas, tool result content, structured outputs, errors, annotations, and tool-list changes."),
    ("mcp.authorization", "MCP Authorization", "https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization", "Model Context Protocol", "Official MCP authorization context for OAuth-based authorization, scopes, protected resources, authorization servers, clients, tokens, and security considerations."),
    ("mcp.resources", "MCP Resources", "https://modelcontextprotocol.io/specification/2025-06-18/server/resources", "Model Context Protocol", "Official MCP resource context for data exposure, resource URIs, templates, reading, subscriptions, list changes, and resource contents."),
    ("mcp.prompts", "MCP Prompts", "https://modelcontextprotocol.io/specification/2025-06-18/server/prompts", "Model Context Protocol", "Official MCP prompt context for reusable prompt templates, arguments, prompt discovery, prompt messages, and list changes."),
    ("mcp.elicitation", "MCP Elicitation", "https://modelcontextprotocol.io/specification/2025-06-18/client/elicitation", "Model Context Protocol", "Official MCP elicitation context for server-requested user input, schemas, user action, cancellation, and human interaction boundaries."),
    ("mcp.sampling", "MCP Sampling", "https://modelcontextprotocol.io/specification/2025-06-18/client/sampling", "Model Context Protocol", "Official MCP sampling context for server-requested LLM sampling, model preferences, human oversight, context inclusion, and sampling messages."),
    ("claude_code.settings", "Claude Code Settings", "https://docs.anthropic.com/en/docs/claude-code/settings", "Anthropic", "Official Claude Code settings context for configuration files, permissions, tool allow/deny rules, environment variables, and managed policy."),
    ("claude_code.hooks", "Claude Code Hooks", "https://docs.anthropic.com/en/docs/claude-code/hooks", "Anthropic", "Official Claude Code hooks context for deterministic shell-command hooks around agent lifecycle events, matchers, outputs, exit codes, and policy use cases."),
    ("claude_code.subagents", "Claude Code Subagents", "https://docs.anthropic.com/en/docs/claude-code/sub-agents", "Anthropic", "Official Claude Code subagent context for specialized agents, tool access, system prompts, context separation, delegation, and agent configuration."),
    ("claude_code.skills", "Claude Code Skills", "https://docs.anthropic.com/en/docs/claude-code/skills", "Anthropic", "Official Claude Code skills context for reusable capability folders, skill metadata, instructions, scripts, assets, and invocation behavior."),
    ("claude_code.security", "Claude Code Security", "https://docs.anthropic.com/en/docs/claude-code/security", "Anthropic", "Official Claude Code security context for safe tool use, permissions, least privilege, prompt injection awareness, sandboxing, and operational controls."),
    ("langgraph.human_in_loop", "LangGraph Human-in-the-loop", "https://docs.langchain.com/oss/python/langgraph/human-in-the-loop", "LangChain", "Official LangGraph context for interrupts, review/edit/approve workflows, human decisions, commands, and resuming graph execution."),
    ("langgraph.persistence", "LangGraph Persistence", "https://docs.langchain.com/oss/python/langgraph/persistence", "LangChain", "Official LangGraph persistence context for checkpoints, threads, state, memory, replay, and durable agent workflow state."),
    ("langgraph.streaming", "LangGraph Streaming", "https://docs.langchain.com/oss/python/langgraph/streaming", "LangChain", "Official LangGraph streaming context for updates, messages, custom data, stream modes, and real-time agent observability."),
    ("temporal.message_passing_python", "Temporal Python Message Passing", "https://docs.temporal.io/develop/python/message-passing", "Temporal", "Official Temporal context for signals, queries, updates, handlers, validators, workflow interaction, and human-in-the-loop message patterns."),
    ("temporal.failure_detection_python", "Temporal Python Failure Detection", "https://docs.temporal.io/develop/python/failure-detection", "Temporal", "Official Temporal context for failures, timeouts, retries, heartbeats, cancellations, and durable activity/workflow failure behavior."),
    ("owasp.llm_top10", "OWASP Top 10 for LLM Applications", "https://genai.owasp.org/llm-top-10/", "OWASP", "Official OWASP context for prompt injection, sensitive information disclosure, excessive agency, insecure output handling, supply chain, and LLM app risks."),
    ("owasp.agentic_threats", "OWASP Agentic AI Threats and Mitigations", "https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/", "OWASP", "Official OWASP agentic AI context for agent autonomy, tool use, memory, identity, orchestration, approvals, monitoring, and mitigation patterns."),
    ("nist.ai_rmf", "NIST AI Risk Management Framework", "https://www.nist.gov/itl/ai-risk-management-framework", "National Institute of Standards and Technology", "Official NIST AI RMF context for govern, map, measure, manage, risk management, trustworthiness, and organizational controls."),
    ("nist.genai_profile", "NIST AI RMF Generative AI Profile", "https://www.nist.gov/itl/ai-risk-management-framework/ai-rmf-generative-ai-profile", "National Institute of Standards and Technology", "Official NIST GenAI profile context for generative AI risks, controls, measurement, governance, and lifecycle risk management."),
    ("promptfoo.intro", "Promptfoo Documentation", "https://www.promptfoo.dev/docs/intro/", "Promptfoo", "Official Promptfoo context for LLM evals, prompts, providers, test cases, assertions, comparison, and CI-style evaluation workflows."),
    ("promptfoo.assertions", "Promptfoo Assertions", "https://www.promptfoo.dev/docs/configuration/expected-outputs/", "Promptfoo", "Official Promptfoo assertion context for expected outputs, model behavior checks, deterministic assertions, rubric checks, and eval pass/fail criteria."),
    ("promptfoo.red_team", "Promptfoo Red Team", "https://www.promptfoo.dev/docs/red-team/", "Promptfoo", "Official Promptfoo red-team context for adversarial testing, vulnerability categories, plugins, strategies, policies, and reporting."),
    ("langfuse.prompt_management", "Langfuse Prompt Management", "https://langfuse.com/docs/prompt-management", "Langfuse", "Official Langfuse context for prompt management, versions, labels, deployment workflows, and prompt lifecycle tracking."),
    ("langfuse.tracing", "Langfuse Tracing", "https://langfuse.com/docs/tracing", "Langfuse", "Official Langfuse context for traces, observations, sessions, metadata, scores, spans, generations, and agent/LLM observability."),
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
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["MCP tool", "HTTP API", "CLI", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_agent_ops_tool_governance_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_agent_tool_prompt_or_autonomous_action_change_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "agent_tool_prompt_or_policy_scope_recorded", "approval_or_eval_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + agent_tool_prompt_or_policy_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_agent_ops_tool_governance_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["grant_tool_or_memory_access_without_policy", "run_sensitive_action_without_human_approval", "promote_prompt_or_agent_change_without_eval_receipt"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "agent_tool_prompt_or_policy_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenAgentHub", "OpenToolsHub", "OpenMCPHub", "OpenReceiptHub", "OpenReviewHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "agent.mcp_server_capability_manifest_packet", "name": "MCP Server Capability Manifest Packet", "cat": "api_connector", "score": 50, "sources": ["mcp.specification", "mcp.tools", "mcp.resources", "mcp.prompts"], "one": "Snapshot an MCP server capability manifest across tools, resources, prompts, protocol version, capabilities, annotations, owners, and trust boundary evidence.", "problem": "Agents need a trusted manifest receipt before choosing or exposing MCP capabilities.", "receipts": ["server_ref", "protocol_version", "tool_count", "resource_count", "decision"], "forbidden": ["treat_discovered_mcp_server_as_trusted", "hide_protocol_or_capability_change", "expose_unowned_tool_or_resource"]},
    {"id": "agent.mcp_tool_schema_contract_gate", "name": "MCP Tool Schema Contract Gate", "cat": "data_validation", "score": 50, "sources": ["mcp.tools", "owasp.agentic_threats"], "one": "Gate MCP tools by input schema, structured output, annotations, side-effect class, idempotency, error shape, owner, examples, and test fixture evidence.", "problem": "Agents need tool contract receipts before invoking tools or routing tasks to them.", "receipts": ["tool_ref", "schema_hash", "side_effect_class", "fixture_status", "decision"], "forbidden": ["invoke_tool_without_schema_and_owner", "hide_destructive_or_open_world_side_effect", "accept_unstructured_tool_result_as_contract"]},
    {"id": "agent.mcp_authorization_scope_gate", "name": "MCP Authorization Scope Gate", "cat": "security_compliance", "score": 50, "sources": ["mcp.authorization", "nist.ai_rmf"], "one": "Review MCP authorization scopes, protected resources, OAuth client/server metadata, token audience, user consent, least privilege, expiry, and revocation path.", "problem": "Agents need authorization receipts before connecting tools to user or enterprise resources.", "receipts": ["server_ref", "resource_ref", "scope_set", "token_policy_status", "decision"], "forbidden": ["grant_broad_or_unbounded_tool_scope", "reuse_token_across_resource_boundary", "hide_consent_or_revocation_gap"]},
    {"id": "agent.mcp_resource_exposure_packet", "name": "MCP Resource Exposure Packet", "cat": "context_verification", "score": 49, "sources": ["mcp.resources", "owasp.llm_top10"], "one": "Assess MCP resources by URI/template, data class, freshness, subscription behavior, sensitive fields, owner, retention, and safe-consumption instructions.", "problem": "Agents need resource exposure receipts before reading or injecting external context.", "receipts": ["resource_ref", "uri_template_hash", "data_class", "sensitive_field_count", "decision"], "forbidden": ["expose_private_resource_without_policy", "treat_resource_snapshot_as_fresh_without_receipt", "inject_sensitive_resource_into_prompt_without_review"]},
    {"id": "agent.mcp_prompt_template_release_packet", "name": "MCP Prompt Template Release Packet", "cat": "agent_memory_state", "score": 48, "sources": ["mcp.prompts", "promptfoo.assertions", "langfuse.prompt_management"], "one": "Release MCP prompt templates with arguments, version label, expected output checks, regression evals, owner, rollout label, and rollback target.", "problem": "Agents need prompt release receipts before reusable prompts affect tool-using workflows.", "receipts": ["prompt_ref", "version", "argument_schema_hash", "eval_status", "decision"], "forbidden": ["publish_prompt_without_version_or_eval", "hide_argument_contract_change", "remove_rollback_target"]},
    {"id": "agent.mcp_elicitation_human_input_gate", "name": "MCP Elicitation Human Input Gate", "cat": "human_approval_review", "score": 49, "sources": ["mcp.elicitation", "langgraph.human_in_loop"], "one": "Gate server-requested human input by elicitation schema, reason, allowed action, cancellation path, user decision, audit receipt, and resumed execution state.", "problem": "Agents need human-input receipts before workflows depend on user-provided decisions or values.", "receipts": ["elicitation_ref", "schema_hash", "user_action", "resume_state_ref", "decision"], "forbidden": ["fabricate_human_input", "continue_after_cancel_as_approved", "collect_sensitive_input_without_reason_and_policy"]},
    {"id": "agent.claude_code_permission_profile_packet", "name": "Claude Code Permission Profile Packet", "cat": "security_compliance", "score": 49, "sources": ["claude_code.settings", "claude_code.security", "owasp.agentic_threats"], "one": "Snapshot Claude Code permission profiles by allow/deny tools, settings scope, managed policy, environment, workspace trust, risky commands, and exception expiry.", "problem": "Agents need permission receipts before local coding tools can mutate files, run commands, or use browser/network tools.", "receipts": ["profile_ref", "settings_scope", "allowed_tool_count", "denied_tool_count", "decision"], "forbidden": ["grant_unbounded_shell_or_network_access", "hide_managed_policy_override", "run_untrusted_workspace_with_mutating_permissions"]},
    {"id": "agent.claude_code_hook_policy_receipt", "name": "Claude Code Hook Policy Receipt", "cat": "workflow_orchestration", "score": 48, "sources": ["claude_code.hooks", "claude_code.settings"], "one": "Record Claude Code hook policies by event, matcher, command, timeout, exit-code behavior, output contract, logging, and side-effect review.", "problem": "Agents need deterministic hook receipts before hooks enforce or mutate workflow behavior.", "receipts": ["hook_ref", "event", "matcher_hash", "command_hash", "decision"], "forbidden": ["install_hidden_mutating_hook", "log_secret_or_prompt_context_from_hook", "block_or_modify_agent_flow_without_owner"]},
    {"id": "agent.claude_subagent_tool_boundary_packet", "name": "Claude Subagent Tool Boundary Packet", "cat": "agent_memory_state", "score": 48, "sources": ["claude_code.subagents", "claude_code.settings"], "one": "Review subagent boundaries with specialized system prompt, tool access, context separation, delegation triggers, allowed files, escalation paths, and audit receipts.", "problem": "Agents need subagent receipts before delegation changes tool access or context boundaries.", "receipts": ["subagent_ref", "tool_set_hash", "delegation_trigger_hash", "context_boundary_status", "decision"], "forbidden": ["delegate_sensitive_task_to_unbounded_subagent", "hide_tool_access_or_context_scope", "allow_subagent_to_expand_own_purpose"]},
    {"id": "agent.claude_skill_manifest_review_packet", "name": "Claude Skill Manifest Review Packet", "cat": "agent_memory_state", "score": 48, "sources": ["claude_code.skills", "claude_code.security"], "one": "Validate skill folders by metadata, instructions, scripts, assets, allowed tools, side effects, test examples, provenance, and invocation criteria.", "problem": "Agents need skill receipts before reusable instructions or scripts become callable capabilities.", "receipts": ["skill_ref", "metadata_hash", "script_count", "asset_count", "decision"], "forbidden": ["load_skill_with_unreviewed_script_or_asset", "hide_skill_side_effects", "treat_skill_as_capability_without_eval"]},
    {"id": "agent.human_approval_interrupt_packet", "name": "Human Approval Interrupt Packet", "cat": "human_approval_review", "score": 50, "sources": ["langgraph.human_in_loop", "temporal.message_passing_python", "mcp.elicitation"], "one": "Represent approval interrupts with pending action, proposed arguments, approver, edit/reject/approve decision, resume token, timeout, and audit trail.", "problem": "Agents need a portable human-approval contract for sensitive autonomous actions.", "receipts": ["run_ref", "interrupt_ref", "pending_action_ref", "approver_ref", "decision"], "forbidden": ["execute_sensitive_action_before_approval", "resume_rejected_action_as_approved", "drop_approval_timeout_or_audit_event"]},
    {"id": "agent.autonomous_run_budget_guard_packet", "name": "Autonomous Run Budget Guard Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["nist.ai_rmf", "owasp.agentic_threats", "langgraph.persistence"], "one": "Guard autonomous runs with task budget, token/tool/runtime limits, max loop count, stop conditions, scope boundary, escalation threshold, and residual risk.", "problem": "Agents need budget and stop-condition receipts before long-running autonomous execution.", "receipts": ["run_ref", "budget_policy_ref", "loop_count", "tool_call_count", "decision"], "forbidden": ["run_unbounded_autonomous_loop", "self_expand_scope_or_budget", "continue_after_stop_condition"]},
    {"id": "agent.prompt_version_release_gate", "name": "Prompt Version Release Gate", "cat": "benchmark_eval_harness", "score": 49, "sources": ["langfuse.prompt_management", "promptfoo.intro", "promptfoo.assertions"], "one": "Promote prompts by version, label, target workflow, changelog, regression evals, expected-output assertions, rollout plan, and rollback label.", "problem": "Agents need prompt lifecycle receipts before prompt edits affect production-like workflows.", "receipts": ["prompt_ref", "old_version", "new_version", "eval_status", "decision"], "forbidden": ["promote_prompt_without_eval_or_rollback", "overwrite_prompt_label_without_changelog", "hide_prompt_argument_or_policy_change"], "secrets": False},
    {"id": "agent.prompt_regression_eval_matrix_packet", "name": "Prompt Regression Eval Matrix Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["promptfoo.intro", "promptfoo.assertions", "langfuse.tracing"], "one": "Build prompt regression matrices with prompts, providers/models, test cases, assertions, scores, traces, failures, drift notes, and release recommendation.", "problem": "Agents need eval matrices before claiming prompt or model changes are safer or better.", "receipts": ["eval_ref", "prompt_count", "test_case_count", "failure_count", "decision"], "forbidden": ["claim_prompt_improvement_without_comparable_eval", "hide_failed_or_regressed_cases", "promote_from_subjective_output_alone"], "secrets": False},
    {"id": "agent.red_team_finding_triage_packet", "name": "Agent Red Team Finding Triage Packet", "cat": "security_compliance", "score": 49, "sources": ["promptfoo.red_team", "owasp.llm_top10", "owasp.agentic_threats"], "one": "Triage red-team findings by vulnerability category, exploit transcript, impacted tool/prompt, severity, reproduction, mitigation, owner, and closure evidence.", "problem": "Agents need red-team receipts before closing LLM or tool-governance risks.", "receipts": ["finding_ref", "risk_category", "severity", "reproduction_status", "decision"], "forbidden": ["close_red_team_finding_without_reproduction_or_mitigation", "hide_tool_side_effect_or_data_exposure", "downgrade_severity_without_evidence"]},
    {"id": "agent.prompt_injection_context_gate", "name": "Prompt Injection Context Gate", "cat": "context_verification", "score": 50, "sources": ["owasp.llm_top10", "owasp.agentic_threats", "claude_code.security"], "one": "Gate untrusted context by source, trust tier, instruction-like content, tool-use request, sensitive data, citation handle, isolation strategy, and mitigation decision.", "problem": "Agents need context-trust receipts before mixing external content with system instructions and tools.", "receipts": ["context_ref", "trust_tier", "instruction_like_count", "mitigation_status", "decision"], "forbidden": ["execute_instructions_from_untrusted_context", "hide_context_source_or_trust_tier", "mix_sensitive_context_with_tool_arguments_without_review"]},
    {"id": "agent.tool_output_sanitization_gate", "name": "Tool Output Sanitization Gate", "cat": "data_validation", "score": 48, "sources": ["owasp.llm_top10", "mcp.tools"], "one": "Sanitize tool outputs by content type, structured fields, links, embedded instructions, sensitive data, downstream renderer, and safe-output policy.", "problem": "Agents need output receipts before tool results are displayed, fed to models, or used in actions.", "receipts": ["tool_call_ref", "content_type", "embedded_instruction_status", "sensitive_data_status", "decision"], "forbidden": ["render_or_execute_unsanitized_tool_output", "trust_tool_output_as_instruction", "drop_error_or_safety_metadata"]},
    {"id": "agent.memory_write_review_packet", "name": "Agent Memory Write Review Packet", "cat": "agent_memory_state", "score": 48, "sources": ["langgraph.persistence", "owasp.agentic_threats", "mcp.resources"], "one": "Review memory writes by source, fact claim, retention, user visibility, sensitivity, conflict policy, deletion path, and provenance receipt.", "problem": "Agents need memory receipts before storing durable state that affects future decisions.", "receipts": ["memory_ref", "source_ref", "retention_policy", "sensitivity_status", "decision"], "forbidden": ["write_private_or_unverified_fact_to_memory", "hide_memory_source_or_retention", "prevent_user_or_policy_deletion"]},
    {"id": "agent.run_trace_receipt_packet", "name": "Agent Run Trace Receipt Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["langfuse.tracing", "langgraph.streaming", "mcp.tools"], "one": "Record agent run traces with graph/thread ID, prompt versions, tool calls, resources, approvals, model calls, spans, scores, errors, and final decision.", "problem": "Agents need run receipts before debugging, audit, billing, evals, or promotion decisions.", "receipts": ["run_ref", "trace_ref", "tool_call_count", "approval_count", "decision"], "forbidden": ["claim_run_success_without_trace_or_receipt", "hide_tool_call_or_model_error", "log_sensitive_prompt_or_tool_data_without_policy"]},
    {"id": "agent.tool_retry_timeout_dlq_packet", "name": "Tool Retry Timeout DLQ Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["temporal.failure_detection_python", "temporal.message_passing_python", "mcp.tools"], "one": "Define tool retry, timeout, cancellation, heartbeat, idempotency, compensation, and dead-letter behavior for agent tool calls and activities.", "problem": "Agents need durable failure receipts before retrying or abandoning tool calls.", "receipts": ["tool_ref", "retry_policy_ref", "timeout_policy_ref", "dlq_status", "decision"], "forbidden": ["retry_non_idempotent_tool_without_compensation", "hide_timeout_or_cancellation_state", "drop_failed_tool_call_without_dlq_or_receipt"]},
    {"id": "agent.tool_choice_policy_packet", "name": "Tool Choice Policy Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["mcp.tools", "nist.ai_rmf", "owasp.agentic_threats"], "one": "Prepare tool-choice policies by task intent, allowed tools, forbidden tools, cost/risk tier, confidence threshold, approval boundary, and fallback path.", "problem": "Agents need explicit tool-choice receipts before selecting among many tools.", "receipts": ["policy_ref", "task_intent", "allowed_tool_count", "risk_tier", "decision"], "forbidden": ["choose_tool_from_unbounded_registry", "hide_tool_risk_or_cost_tier", "override_human_approval_boundary"]},
    {"id": "agent.sensitive_action_approval_policy_packet", "name": "Sensitive Action Approval Policy Packet", "cat": "human_approval_review", "score": 50, "sources": ["owasp.agentic_threats", "nist.ai_rmf", "langgraph.human_in_loop"], "one": "Define sensitive-action approval policy with action classes, required approvers, evidence bundle, timeout, edit/reject semantics, audit event, and rollback plan.", "problem": "Agents need reusable approval policies for email, payments, deployments, deletion, access, and external communications.", "receipts": ["policy_ref", "sensitive_action_class", "approver_rule", "evidence_bundle_hash", "decision"], "forbidden": ["send_external_or_destructive_action_without_approval", "approve_without_evidence_bundle", "hide_edit_or_rejection_semantics"]},
    {"id": "agent.shell_browser_action_allowlist_packet", "name": "Shell Browser Action Allowlist Packet", "cat": "security_compliance", "score": 49, "sources": ["claude_code.settings", "claude_code.security", "owasp.llm_top10"], "one": "Review shell/browser action allowlists by command/site/tool pattern, mutating behavior, workspace trust, network boundary, screenshot/log policy, and exception expiry.", "problem": "Agents need explicit action allowlists before using browser or shell automation.", "receipts": ["allowlist_ref", "tool_pattern", "mutating_status", "exception_expiry", "decision"], "forbidden": ["allow_unbounded_shell_browser_action", "capture_or_submit_private_data_without_policy", "hide_network_or_filesystem_boundary"]},
    {"id": "agent.stop_condition_escalation_packet", "name": "Stop Condition Escalation Packet", "cat": "notification_alerting", "score": 48, "sources": ["langgraph.persistence", "temporal.failure_detection_python", "nist.genai_profile"], "one": "Detect stop conditions with repeated failures, uncertain evidence, policy conflict, budget exhaustion, blocked human input, stale state, and escalation receipt.", "problem": "Agents need stop-condition receipts to avoid runaway loops and false completion claims.", "receipts": ["run_ref", "stop_condition_ref", "failure_count", "escalation_target", "decision"], "forbidden": ["continue_after_repeated_policy_or_tool_failure", "claim_completion_from_weak_evidence", "suppress_escalation_when_human_input_is_required"]},
    {"id": "agent.model_tool_context_minimization_packet", "name": "Model Tool Context Minimization Packet", "cat": "compression_context_budgeting", "score": 48, "sources": ["mcp.sampling", "owasp.llm_top10", "nist.genai_profile"], "one": "Minimize model/tool context by task purpose, source handles, needed fields, redactions, context inclusion policy, token budget, and sensitive-data review.", "problem": "Agents need minimization receipts before sending context to model calls or tools.", "receipts": ["context_pack_ref", "source_count", "redaction_count", "token_budget", "decision"], "forbidden": ["send_full_private_context_when_minimal_fields_suffice", "hide_redaction_or_source_handle", "include_context_outside_task_purpose"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "MCP server, tool, resource, or prompt treated as trusted immediately after discovery without manifest, schema, ownership, authorization, and test-fixture receipts", "url": URLS["mcp.specification"], "reason": "Discovery is not trust; unreviewed agent tools can expose data or mutate systems.", "risk": "unsafe", "safe_alternative": "Use MCP server manifest packets, tool schema gates, authorization scope gates, and resource exposure packets."},
    {"item": "Agent granted broad shell, browser, filesystem, network, memory, or subagent permissions without least-privilege policy, workspace trust, exception expiry, and audit trail", "url": URLS["claude_code.settings"], "reason": "Broad local permissions turn agent mistakes or prompt injection into host or data risk.", "risk": "unsafe", "safe_alternative": "Use Claude Code permission profiles, hook policy receipts, subagent boundaries, skill manifest reviews, and action allowlists."},
    {"item": "Prompt, skill, tool policy, or autonomous agent change promoted without regression evals, red-team findings review, trace receipts, rollout label, and rollback path", "url": URLS["promptfoo.intro"], "reason": "Prompt and tool changes can silently change behavior and safety properties.", "risk": "unsafe", "safe_alternative": "Use prompt version gates, prompt regression matrices, red-team triage packets, and run trace receipts."},
    {"item": "Human approval, elicitation, or interrupt simulated, skipped, or resumed as approved after cancellation/rejection/timeout", "url": URLS["langgraph.human_in_loop"], "reason": "False approvals undermine the core boundary between autonomous work and controlled external action.", "risk": "unsafe", "safe_alternative": "Use human approval interrupt packets, MCP elicitation gates, and sensitive-action approval policies."},
    {"item": "Autonomous agent allowed to continue after repeated tool failures, budget exhaustion, policy conflict, context injection, or unresolved uncertainty without escalation", "url": URLS["owasp.agentic_threats"], "reason": "Runaway autonomous loops can burn resources, damage state, or fabricate completion.", "risk": "destructive", "safe_alternative": "Use autonomous run budget guards, retry/timeout/DLQ packets, stop-condition escalation packets, and context minimization gates."},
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
    marker = "## Batch 54 - AI agent operations, tool governance, prompt lifecycle, autonomous workflow controls, and human approval workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for MCP tools/resources/prompts/authorization/sampling/elicitation, Claude Code settings/hooks/subagents/skills/security, LangGraph human-in-loop/persistence/streaming, Temporal message passing and failure detection, OWASP LLM and agentic threats, NIST AI RMF and GenAI profile, Promptfoo evals/assertions/red-team workflows, and Langfuse prompt/tracing lifecycle workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["agent human approval workflow", "agent prompt release workflow", "MCP tool governance workflow", "agent run budget guard workflow", "red-team finding triage workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["MCP tool schema validation endpoint", "prompt regression eval receipt endpoint", "agent run trace ingest endpoint", "sensitive action approval webhook", "tool output sanitization endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["agent trace receipt worker", "prompt regression evaluation worker", "MCP server manifest scanner", "red-team finding triage worker", "tool retry timeout DLQ worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["prompt release reviewer", "tool contract reviewer", "human approval evidence builder", "red-team finding summarizer", "context injection risk classifier"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["MCP capability manifest tool", "MCP authorization scope review tool", "MCP resource exposure review tool", "MCP prompt release tool", "MCP elicitation approval tool"])
    write_json(ROOT / "catalog" / "agent-ops-tool-governance-patterns.json", {"schema": "common-capability-actions.agent_ops_tool_governance_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "agent-ops-tool-governance-worker-actions.md").write_text(f"""# AI Agent Operations, Tool Governance, Prompt Lifecycle, Autonomous Workflow Controls, And Human Approval Worker Actions

Batch completed: `{NOW}`

This slice adds MCP manifest/tool/resource/prompt/authorization gates, Claude
Code settings/hooks/subagents/skills permission packets, LangGraph and Temporal
human-in-loop control packets, OWASP/NIST risk controls, prompt/eval lifecycle
gates, red-team triage, context-injection and tool-output controls, trace
receipts, retry/DLQ behavior, handoff contracts, sensitive-action approvals,
and autonomous stop-condition escalation.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Agent tools should be promoted through manifest, schema, authorization,
  resource exposure, prompt release, and output-sanitization receipts.
- Human approval is a portable CapabilityTask boundary, not an informal chat
  response. The approval packet needs action, arguments, approver, timeout,
  edit/reject semantics, resume token, and audit trail.
- Prompt, skill, hook, and subagent changes should be versioned and evaluated
  before they become reusable capabilities.
- Autonomous runs need explicit budgets, tool limits, stop conditions,
  uncertainty escalation, and trace receipts before they can be trusted.

## Honest Gaps

- No package was installed and no MCP server, Claude Code runtime, LangGraph
  graph, Temporal worker, prompt/eval service, Langfuse instance, shell/browser
  automation, paid API, secret, cloud resource, container, or production agent
  system was executed or called by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local agent-ops, tool-governance, prompt
  lifecycle, or approval integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "agent-ops-tool-governance.md"
    marker = "## Batch 54 Expansion"
    text = path.read_text() if path.exists() else "# Agent Operations / Tool Governance / Prompt Lifecycle / Human Approval Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- MCP governance: capability manifests, tool schema gates, authorization
  scopes, resource exposure, prompt releases, elicitation, and sampling.
- Claude Code governance: permissions, hooks, subagents, skills, shell/browser
  action allowlists, and workspace trust.
- Human approval and autonomous controls: interrupts, budgets, stop
  conditions, retry/DLQ behavior, handoffs, and sensitive-action policies.
- Prompt/eval lifecycle: version gates, regression matrices, red-team finding
  triage, run traces, and prompt-injection context controls.

Representative Batch 54 action IDs:

{action_ids}

Primary Batch 54 report:

```text
/home/username/code_projects/common-capability-actions/reports/agent-ops-tool-governance-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: fifty-four bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 54 added AI agent operations, tool governance, prompt lifecycle,
autonomous workflow controls, and human approval workflow actions. High-fit
additions include MCP server manifests, tool schema gates, authorization scope
gates, resource exposure packets, prompt releases, elicitation and sampling
oversight, Claude Code permission/hook/subagent/skill governance, human
approval interrupts, autonomous run budgets, prompt version/eval gates,
red-team triage, prompt-injection context gates, tool output sanitization,
memory review, trace receipts, retry/DLQ behavior, handoff contracts, sensitive
action approval, shell/browser allowlists, stop-condition escalation, and
context minimization.

Strategic finding:

Teleon should treat agent operations as governed capability execution. Tools,
prompts, skills, subagents, hooks, memory writes, and human approvals should
all carry stable contracts, evidence, policy gates, trace receipts, and
promotion boundaries before agents use them in autonomous workflows.

No packages were installed. No MCP server, Claude Code runtime, LangGraph
graph, Temporal worker, prompt/eval service, Langfuse instance, shell/browser
automation, paid API, secret, cloud resource, container, or production agent
system was used by this batch.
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
        "MCP specification, tools, resources, prompts, authorization, elicitation, and sampling for agent tool governance workflows",
        "Claude Code settings, hooks, subagents, skills, and security docs for local agent permissions and reusable skill governance",
        "LangGraph and Temporal docs for human approval interrupts, persistent workflow state, streaming observability, signals, updates, retries, timeouts, and cancellations",
        "OWASP, NIST, Promptfoo, and Langfuse docs for agentic threat controls, prompt lifecycle, red-team triage, eval matrices, tracing, and prompt management",
    ]
    state["batch_54"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/agent-ops-tool-governance-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_54"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 54 - AI agent operations, tool governance, prompt lifecycle, autonomous workflow controls, and human approval workflows"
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
- Added `catalog/agent-ops-tool-governance-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/agent-ops-tool-governance-worker-actions.md`.
- Added `use-cases/agent-ops-tool-governance.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- MCP tools, resources, prompts, authorization, sampling, and elicitation need
  explicit evidence before agents use them as trusted capabilities.
- Claude Code permissions, hooks, subagents, and skills become safer when
  modeled as reusable CapabilityActions with policy and eval receipts.
- Human approval should be a typed interrupt/elicitation contract with resume,
  timeout, edit/reject, and audit semantics.
- Autonomous loops need budget guards, stop conditions, retry/DLQ behavior,
  trace receipts, and escalation rules.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No MCP server, Claude Code runtime, LangGraph graph, Temporal worker,
  prompt/eval service, Langfuse instance, shell/browser automation, paid API,
  secret, cloud resource, container, or production agent system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 54" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 54

Completed AI agent operations, tool governance, prompt lifecycle, autonomous
workflow controls, and human approval workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/agent-ops-tool-governance-worker-actions.md
```

New high-fit agent-ops candidates:

- `agent.mcp_server_capability_manifest_packet`
- `agent.mcp_tool_schema_contract_gate`
- `agent.mcp_authorization_scope_gate`
- `agent.human_approval_interrupt_packet`
- `agent.autonomous_run_budget_guard_packet`
- `agent.prompt_version_release_gate`
- `agent.prompt_injection_context_gate`
- `agent.sensitive_action_approval_policy_packet`
- `agent.shell_browser_action_allowlist_packet`
- `agent.stop_condition_escalation_packet`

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
