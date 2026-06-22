#!/usr/bin/env python3
"""Append Batch 23 agent orchestration, tool routing, memory, eval, and runtime control actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T22:06:11Z"
BATCH = 23
SLICE = "AI agent orchestration, tool-use routing, multi-agent handoffs, memory/state workers, eval loops, and agent runtime control-plane actions"
NEXT_SLICE = "browser automation agents, computer-use workers, UI testing, visual QA, scraping governance, and web interaction runtime actions"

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


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for i in range(max(0, 50 - total)):
        values[-1 - i] = 4
    return dict(zip(SCORE_FIELDS, values))


SOURCES = [
    ("openai.agents_intro", "OpenAI Agents SDK", "https://openai.github.io/openai-agents-python/", "OpenAI", "Official OpenAI Agents SDK overview covering agents, tools, handoffs, guardrails, sessions, MCP, tracing, human-in-the-loop, and sandbox agents."),
    ("openai.agents_agents", "Agents", "https://openai.github.io/openai-agents-python/agents/", "OpenAI", "Official Agents SDK agent definition documentation."),
    ("openai.agents_handoffs", "Handoffs", "https://openai.github.io/openai-agents-python/handoffs/", "OpenAI", "Official Agents SDK handoff documentation."),
    ("openai.agents_guardrails", "Guardrails", "https://openai.github.io/openai-agents-python/guardrails/", "OpenAI", "Official Agents SDK guardrail documentation."),
    ("openai.agents_tracing", "Tracing", "https://openai.github.io/openai-agents-python/tracing/", "OpenAI", "Official Agents SDK tracing documentation."),
    ("openai.evals", "Working with evals", "https://developers.openai.com/api/docs/guides/evals", "OpenAI", "Official OpenAI evals guide."),
    ("langgraph.overview", "LangGraph overview", "https://docs.langchain.com/oss/python/langgraph/overview", "LangChain", "Official LangGraph overview."),
    ("langgraph.persistence", "Persistence", "https://docs.langchain.com/oss/python/langgraph/persistence", "LangChain", "Official LangGraph persistence and checkpointing documentation."),
    ("langgraph.interrupts", "Interrupts", "https://docs.langchain.com/oss/python/langgraph/interrupts", "LangChain", "Official LangGraph interrupt and human-in-the-loop documentation."),
    ("langgraph.streaming", "Streaming", "https://docs.langchain.com/oss/python/langgraph/streaming", "LangChain", "Official LangGraph streaming documentation."),
    ("autogen.agents", "Agents", "https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/agents.html", "Microsoft", "Official AutoGen AgentChat agent documentation."),
    ("autogen.teams", "Teams", "https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/teams.html", "Microsoft", "Official AutoGen team orchestration documentation."),
    ("autogen.termination", "Termination", "https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/termination.html", "Microsoft", "Official AutoGen termination condition documentation."),
    ("autogen.human_loop", "Human-in-the-Loop", "https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/human-in-the-loop.html", "Microsoft", "Official AutoGen human-in-the-loop documentation."),
    ("crewai.agents", "Agents", "https://docs.crewai.com/en/concepts/agents", "CrewAI", "Official CrewAI agent configuration documentation."),
    ("crewai.tasks", "Tasks", "https://docs.crewai.com/en/concepts/tasks", "CrewAI", "Official CrewAI task documentation."),
    ("crewai.processes", "Processes", "https://docs.crewai.com/en/concepts/processes", "CrewAI", "Official CrewAI process documentation."),
    ("crewai.memory", "Memory", "https://docs.crewai.com/en/concepts/memory", "CrewAI", "Official CrewAI memory documentation."),
    ("llamaindex.agent", "Building an agent", "https://developers.llamaindex.ai/python/framework/understanding/agent/", "LlamaIndex", "Official LlamaIndex agent concept documentation."),
    ("llamaindex.workflows", "Workflows", "https://developers.llamaindex.ai/python/llamaagents/workflows/", "LlamaIndex", "Official LlamaIndex workflow documentation."),
    ("llamaindex.deploying_agents", "Agents", "https://developers.llamaindex.ai/python/framework/module_guides/deploying/agents/", "LlamaIndex", "Official LlamaIndex deploying agents guide."),
    ("llamaindex.agent_memory", "Memory", "https://developers.llamaindex.ai/python/framework/module_guides/deploying/agents/memory/", "LlamaIndex", "Official LlamaIndex agent memory guide."),
    ("semantic_kernel.agent_framework", "Semantic Kernel Agent Framework", "https://learn.microsoft.com/en-us/semantic-kernel/frameworks/agent/", "Microsoft", "Official Semantic Kernel agent framework documentation."),
    ("semantic_kernel.orchestration", "Semantic Kernel Agent Orchestration", "https://learn.microsoft.com/en-us/semantic-kernel/frameworks/agent/agent-orchestration/", "Microsoft", "Official Semantic Kernel multi-agent orchestration documentation."),
    ("semantic_kernel.function_calling", "Function calling with chat completion", "https://learn.microsoft.com/en-us/semantic-kernel/concepts/ai-services/chat-completion/function-calling/", "Microsoft", "Official Semantic Kernel function calling documentation."),
    ("semantic_kernel.observability", "Observability in Semantic Kernel", "https://learn.microsoft.com/en-us/semantic-kernel/concepts/enterprise-readiness/observability/", "Microsoft", "Official Semantic Kernel observability documentation."),
    ("haystack.agent", "Agent", "https://docs.haystack.deepset.ai/docs/agent", "Haystack", "Official Haystack agent documentation."),
    ("pydantic_ai.agents", "Agents", "https://pydantic.dev/docs/ai/core-concepts/agent/", "Pydantic", "Official Pydantic AI agent documentation."),
    ("mcp.tools", "Tools", "https://modelcontextprotocol.io/specification/2025-06-18/server/tools", "Model Context Protocol", "Official MCP tools specification."),
    ("mcp.resources", "Resources", "https://modelcontextprotocol.io/specification/2025-06-18/server/resources", "Model Context Protocol", "Official MCP resources specification."),
    ("mcp.roots", "Roots", "https://modelcontextprotocol.io/specification/2025-06-18/client/roots", "Model Context Protocol", "Official MCP roots specification."),
    ("mcp.authorization", "Authorization", "https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization", "Model Context Protocol", "Official MCP authorization specification."),
    ("smolagents.index", "smolagents", "https://huggingface.co/docs/smolagents/index", "Hugging Face", "Official smolagents overview."),
    ("smolagents.intro_agents", "What are agents?", "https://huggingface.co/docs/smolagents/conceptual_guides/intro_agents", "Hugging Face", "Official smolagents conceptual guide to agents."),
    ("smolagents.guided_tour", "Agents - Guided tour", "https://huggingface.co/docs/smolagents/guided_tour", "Hugging Face", "Official smolagents guided tour."),
    ("smolagents.building_good_agents", "Building good agents", "https://huggingface.co/docs/smolagents/tutorials/building_good_agents", "Hugging Face", "Official smolagents guide for building agents."),
    ("litellm.virtual_keys", "Virtual Keys", "https://docs.litellm.ai/docs/proxy/virtual_keys", "LiteLLM", "Official LiteLLM virtual key documentation."),
    ("litellm.model_access", "Restrict Model Access", "https://docs.litellm.ai/docs/proxy/model_access", "LiteLLM", "Official LiteLLM model access documentation."),
    ("litellm.guardrails", "Guardrails - Quick Start", "https://docs.litellm.ai/docs/proxy/guardrails/quick_start", "LiteLLM", "Official LiteLLM guardrails documentation."),
    ("opentelemetry.genai", "Semantic conventions for generative AI systems", "https://opentelemetry.io/docs/specs/semconv/gen-ai/", "OpenTelemetry", "Official OpenTelemetry GenAI semantic conventions."),
    ("opentelemetry.genai_spans", "Semantic conventions for generative client AI spans", "https://opentelemetry.io/docs/specs/semconv/gen-ai/gen-ai-spans/", "OpenTelemetry", "Official OpenTelemetry GenAI spans documentation."),
    ("langsmith.evaluation", "LangSmith Evaluation", "https://docs.langchain.com/langsmith/evaluation", "LangChain", "Official LangSmith evaluation documentation."),
    ("langsmith.evaluation_concepts", "Evaluation concepts", "https://docs.langchain.com/langsmith/evaluation-concepts", "LangChain", "Official LangSmith evaluation concepts documentation."),
    ("mlflow.genai_eval", "LLM and Agent Evaluation", "https://mlflow.org/docs/latest/genai/eval-monitor/", "MLflow", "Official MLflow LLM and agent evaluation documentation."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def source_entries() -> list[dict[str, object]]:
    return [
        {
            "source_id": sid,
            "title": title,
            "url": url,
            "publisher": publisher,
            "source_type": "official_docs",
            "notes": notes,
        }
        for sid, title, url, publisher, notes in SOURCES
    ]


def contract(action_id: str, suffix: str) -> str:
    words = re.split(r"[._-]+", action_id)
    return "".join(word.capitalize() for word in words) + suffix + ".v1"


def action(
    action_id: str,
    display_name: str,
    category: str,
    one_liner: str,
    problem: str,
    runtime_classes: list[str],
    interfaces: list[str],
    success: list[str],
    forbidden: list[str],
    receipt_fields: list[str],
    openhubs: list[str],
    total_score: int,
    sources: list[str],
    deterministic: str,
    fallback: str,
    idempotency: str,
    retry: str = "retry_read_only_agent_control_evidence_collection_with_same_request_id",
    dlq: str = "dead_letter_missing_agent_runtime_or_policy_manifest",
    implementations: list[str] | None = None,
    notes: str = "",
) -> dict[str, object]:
    return {
        "action_id": action_id,
        "display_name": display_name,
        "category": category,
        "one_liner": one_liner,
        "common_current_implementations": implementations or ["durable_workflow", "queue_worker", "local_function"],
        "agent_problem_it_solves": problem,
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": runtime_classes,
        "agent_interfaces": interfaces,
        "deterministic_first_path": deterministic,
        "fallback_path": fallback,
        "success_criteria": success,
        "idempotency_strategy": idempotency,
        "retry_strategy": retry,
        "dlq_strategy": dlq,
        "security_policy": {"secrets_required": False, "forbidden": forbidden},
        "receipt_fields": receipt_fields,
        "openhubs": openhubs,
        "scores": score(total_score),
        "teleon_fit_score": total_score,
        "source_urls": sources,
        "integration_status": "candidate_adapter",
        "notes": notes,
    }


OPENAI_AGENT = [URLS["openai.agents_intro"], URLS["openai.agents_agents"], URLS["openai.agents_handoffs"], URLS["openai.agents_guardrails"], URLS["openai.agents_tracing"]]
LANGGRAPH = [URLS["langgraph.overview"], URLS["langgraph.persistence"], URLS["langgraph.interrupts"], URLS["langgraph.streaming"]]
AUTOGEN = [URLS["autogen.agents"], URLS["autogen.teams"], URLS["autogen.termination"], URLS["autogen.human_loop"]]
CREWAI = [URLS["crewai.agents"], URLS["crewai.tasks"], URLS["crewai.processes"], URLS["crewai.memory"]]
LLAMAINDEX = [URLS["llamaindex.agent"], URLS["llamaindex.workflows"], URLS["llamaindex.deploying_agents"], URLS["llamaindex.agent_memory"]]
SEMANTIC_KERNEL = [URLS["semantic_kernel.agent_framework"], URLS["semantic_kernel.orchestration"], URLS["semantic_kernel.function_calling"], URLS["semantic_kernel.observability"]]
MCP = [URLS["mcp.tools"], URLS["mcp.resources"], URLS["mcp.roots"], URLS["mcp.authorization"]]
SMOLAGENTS = [URLS["smolagents.index"], URLS["smolagents.intro_agents"], URLS["smolagents.guided_tour"], URLS["smolagents.building_good_agents"]]
EVALS = [URLS["openai.evals"], URLS["langsmith.evaluation"], URLS["langsmith.evaluation_concepts"], URLS["mlflow.genai_eval"]]
OTEL = [URLS["opentelemetry.genai"], URLS["opentelemetry.genai_spans"], URLS["semantic_kernel.observability"], URLS["openai.agents_tracing"]]
LITELLM = [URLS["litellm.virtual_keys"], URLS["litellm.model_access"], URLS["litellm.guardrails"]]


ACTIONS = [
    action("agent.openai_loop_tool_handoff_trace_review", "OpenAI Agent Loop Tool Handoff Trace Review", "workflow_orchestration", "Review an OpenAI Agents SDK run for agent loop boundaries, tool invocation behavior, handoffs, session use, tracing spans, and final-output status.", "Agents need a traceable run receipt before their loops, handoffs, and tool calls can be promoted into Teleon capabilities.", ["durable_workflow", "local_function", "queue_worker", "human_review"], ["MCP tool", "HTTP API", "CLI", "dashboard action"], ["agent_recorded", "tool_calls_recorded", "handoff_recorded", "trace_recorded", "final_output_recorded"], ["promote_untraced_agent_run", "hide_tool_invocations", "handoff_without_target_contract"], ["agent_name", "run_id_hash", "tool_call_count", "handoff_count", "trace_id_hash"], ["OpenAgentHub", "OpenReceiptHub", "OpenHarnessHub", "OpenVerificationHub"], 50, OPENAI_AGENT, "inspect_run_items_tools_handoffs_sessions_and_trace_metadata", "route_missing_trace_or_unknown_handoff_to_agent_review", "agent_name + run_id_hash + model_provider + tool_manifest_hash"),
    action("agent.openai_guardrail_input_output_policy_check", "OpenAI Guardrail Input Output Policy Check", "security_compliance", "Check OpenAI Agents SDK input/output guardrails, tripwire behavior, policy coverage, blocked output handling, and guardrail trace evidence.", "Agents need guardrail receipts before they can handle risky inputs, structured outputs, or external actions.", ["local_function", "durable_workflow", "cloud_function", "human_review"], ["MCP tool", "HTTP API", "CLI", "dashboard action"], ["input_guardrail_recorded", "output_guardrail_recorded", "tripwire_recorded", "blocked_output_recorded", "policy_recorded"], ["disable_guardrail_without_eval", "ignore_tripwire", "emit_blocked_output_without_review"], ["agent_name", "guardrail_hash", "tripwire_status", "policy_version", "decision"], ["OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"], 50, [URLS["openai.agents_guardrails"], URLS["openai.agents_tracing"], URLS["openai.evals"]], "collect_guardrail_definitions_tripwire_results_output_policy_and_trace_spans", "route_guardrail_gap_or_policy_change_to_human_review", "agent_name + guardrail_hash + policy_version"),
    action("agent.openai_session_memory_resume_review", "OpenAI Session Memory Resume Review", "agent_memory_state", "Review OpenAI Agents SDK session state, memory backend, resume cursor, encrypted/session storage, truncation policy, and conversation continuity evidence.", "Agents need memory receipts before reusing state across customer or task boundaries.", ["local_function", "durable_workflow", "queue_worker", "human_review"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["session_recorded", "memory_backend_recorded", "resume_cursor_recorded", "truncation_policy_recorded", "tenant_scope_recorded"], ["reuse_session_across_tenants", "resume_without_state_receipt", "store_sensitive_memory_unencrypted"], ["session_id_hash", "memory_backend", "resume_cursor_hash", "tenant_scope", "decision"], ["OpenStateHub", "OpenReceiptHub", "OpenContextHub", "OpenHardeningHub"], 49, [URLS["openai.agents_intro"], URLS["openai.agents_agents"], URLS["openai.agents_tracing"]], "inspect_session_backend_memory_scope_resume_cursor_and_context_truncation", "route_cross_tenant_or_unencrypted_memory_to_review", "agent_name + session_id_hash + tenant_scope"),
    action("agent.openai_sandbox_manifest_permission_review", "OpenAI Sandbox Manifest Permission Review", "agent_sandbox_environment", "Review sandbox agent manifest permissions, workspace entries, filesystem/shell/memory capabilities, snapshot policy, and resumable session scope.", "Agents need sandbox boundary receipts before operating over files, shell, memory, or workspace state.", ["local_function", "managed_venv", "k8s_job", "human_review"], ["MCP tool", "CLI", "dashboard action", "SDK"], ["manifest_recorded", "permission_scope_recorded", "workspace_recorded", "snapshot_recorded", "session_scope_recorded"], ["grant_shell_without_reason", "mount_secret_paths", "resume_unknown_sandbox_session"], ["manifest_hash", "workspace_hash", "capability_count", "snapshot_hash", "decision"], ["OpenSandboxHub", "OpenReceiptHub", "OpenHardeningHub", "OpenReviewHub"], 49, [URLS["openai.agents_intro"], URLS["openai.agents_agents"]], "parse_sandbox_manifest_permissions_workspace_entries_snapshots_and_session_state", "route_shell_filesystem_or_memory_expansion_to_review", "sandbox_id_hash + manifest_hash + workspace_hash"),
    action("agent.langgraph_checkpoint_thread_resume_review", "LangGraph Checkpoint Thread Resume Review", "agent_memory_state", "Review LangGraph checkpointer, thread ID, persisted state, resume point, time travel version, and checkpoint durability.", "Agents need graph-state receipts before resuming or time-traveling agent workflows.", ["durable_workflow", "local_function", "k8s_job", "human_review"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["checkpointer_recorded", "thread_id_recorded", "checkpoint_recorded", "resume_point_recorded", "durability_recorded"], ["resume_with_wrong_thread_id", "use_memory_checkpointer_in_production_without_notice", "rewrite_checkpoint_without_receipt"], ["graph_hash", "thread_id_hash", "checkpoint_id_hash", "resume_node", "decision"], ["OpenStateHub", "OpenReceiptHub", "OpenVerificationHub", "OpenContextHub"], 50, LANGGRAPH, "collect_checkpointer_thread_checkpoint_resume_and_state_snapshot_metadata", "route_missing_checkpoint_or_cross_thread_resume_to_review", "graph_hash + thread_id_hash + checkpoint_id_hash"),
    action("agent.langgraph_interrupt_human_approval_review", "LangGraph Interrupt Human Approval Review", "human_approval_review", "Review LangGraph interrupts, resume commands, interrupt IDs, approval payload, idempotent pre-interrupt side effects, and human decision receipt.", "Agents need interrupt receipts before pausing for approval or resuming side-effecting graph nodes.", ["durable_workflow", "local_function", "human_review", "queue_worker"], ["MCP tool", "HTTP API", "dashboard action", "event trigger"], ["interrupt_recorded", "resume_command_recorded", "decision_recorded", "pre_interrupt_side_effects_recorded", "thread_id_recorded"], ["side_effect_before_interrupt_without_idempotency", "resume_wrong_interrupt_id", "auto_approve_sensitive_action"], ["graph_hash", "thread_id_hash", "interrupt_id_hash", "decision", "actor_hash"], ["OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"], 50, [URLS["langgraph.interrupts"], URLS["langgraph.persistence"], URLS["langgraph.streaming"]], "collect_interrupt_payload_resume_value_thread_id_and_side_effect_guard", "route_sensitive_or_unmatched_resume_to_human_review", "graph_hash + thread_id_hash + interrupt_id_hash"),
    action("agent.langgraph_stream_event_trace_projection_check", "LangGraph Stream Event Trace Projection Check", "devops_sre", "Check LangGraph stream events, message chunks, state values, subgraph projections, interruption status, and final output trace coverage.", "Agents need streamed event receipts before UI/runtime controllers claim a run is observable or resumable.", ["local_function", "durable_workflow", "browser_worker", "queue_worker"], ["MCP tool", "HTTP API", "CLI", "dashboard action"], ["stream_version_recorded", "message_chunks_recorded", "state_values_recorded", "interrupt_status_recorded", "final_output_recorded"], ["drop_stream_events_without_trace", "hide_subgraph_messages", "mark_run_complete_when_interrupted"], ["graph_hash", "thread_id_hash", "stream_version", "event_count", "completion_status"], ["OpenAgentHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"], 48, [URLS["langgraph.streaming"], URLS["langgraph.interrupts"], URLS["opentelemetry.genai_spans"]], "collect_stream_events_messages_values_subgraphs_interrupts_and_output", "route_missing_final_state_or_hidden_subgraph_to_trace_review", "graph_hash + thread_id_hash + stream_run_hash"),
    action("agent.autogen_team_termination_policy_review", "AutoGen Team Termination Policy Review", "workflow_orchestration", "Review AutoGen team members, speaker/round policy, termination conditions, max turns, handoff rules, and result selection.", "Multi-agent teams need stop-condition receipts before autonomous loops can run safely.", ["durable_workflow", "local_function", "queue_worker", "human_review"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["team_recorded", "member_roles_recorded", "termination_recorded", "max_turns_recorded", "result_selector_recorded"], ["run_team_without_termination", "raise_max_turns_without_budget", "ignore_handoff_failure"], ["team_hash", "agent_count", "termination_hash", "max_turns", "decision"], ["OpenAgentHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenVerificationHub"], 49, AUTOGEN, "collect_team_members_orchestration_type_termination_conditions_and_turn_budget", "route_missing_stop_condition_or_high_turn_budget_to_review", "team_hash + task_hash + termination_hash"),
    action("agent.autogen_human_input_handoff_review", "AutoGen Human Input Handoff Review", "human_approval_review", "Review AutoGen human input modes, handoff messages, approval prompts, agent identity, pending work state, and resume path.", "Agents need human-input receipts before transferring control between people and agent teams.", ["durable_workflow", "local_function", "human_review", "queue_worker"], ["MCP tool", "HTTP API", "dashboard action", "event trigger"], ["human_input_mode_recorded", "handoff_message_recorded", "actor_recorded", "resume_path_recorded", "pending_state_recorded"], ["auto_resume_sensitive_task_without_actor", "handoff_without_context", "lose_pending_state_on_resume"], ["team_hash", "handoff_id_hash", "actor_hash", "resume_status", "decision"], ["OpenReviewHub", "OpenReceiptHub", "OpenStateHub", "OpenVerificationHub"], 48, [URLS["autogen.human_loop"], URLS["autogen.teams"], URLS["autogen.agents"]], "collect_human_input_mode_handoff_context_actor_and_resume_path", "route_unattributed_or_contextless_handoff_to_review", "team_hash + handoff_id_hash + actor_hash"),
    action("agent.crewai_role_goal_tool_limit_review", "CrewAI Role Goal Tool Limit Review", "workflow_orchestration", "Review CrewAI agent role, goal, backstory, tool list, max iterations, execution time, RPM limits, retries, code execution, and delegation flags.", "Crew-style agents need bounded role/tool/runtime receipts before running business tasks.", ["local_function", "durable_workflow", "queue_worker", "human_review"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["role_recorded", "goal_recorded", "tool_list_recorded", "iteration_limit_recorded", "execution_limit_recorded"], ["allow_delegation_without_policy", "enable_code_execution_without_sandbox", "omit_iteration_or_time_limit"], ["agent_name", "role_hash", "tool_manifest_hash", "max_iter", "max_execution_time"], ["OpenAgentHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"], 49, CREWAI, "parse_agent_role_goal_backstory_tools_limits_retries_and_delegation", "route_code_execution_delegation_or_unbounded_run_to_review", "agent_name + role_hash + tool_manifest_hash"),
    action("agent.crewai_process_delegation_replay_review", "CrewAI Process Delegation Replay Review", "workflow_orchestration", "Review CrewAI crew process type, task dependencies, manager/delegation mode, async kickoff, replay target, task outputs, and event listener hooks.", "Agents need process/delegation receipts before replaying or delegating multi-agent task chains.", ["durable_workflow", "local_function", "queue_worker", "human_review"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["process_recorded", "task_graph_recorded", "delegation_recorded", "replay_target_recorded", "output_recorded"], ["replay_task_without_input_receipt", "delegate_without_allowed_roles", "ignore_failed_task_output"], ["crew_hash", "process_type", "task_graph_hash", "replay_target_hash", "decision"], ["OpenHarnessHub", "OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub"], 48, [URLS["crewai.processes"], URLS["crewai.tasks"], URLS["crewai.agents"]], "collect_process_type_task_graph_delegation_replay_and_output_receipts", "route_delegation_or_replay_to_process_review", "crew_hash + process_type + task_graph_hash"),
    action("agent.crewai_memory_context_window_review", "CrewAI Memory Context Window Review", "agent_memory_state", "Review CrewAI short-term, long-term, entity, and contextual memory settings, embedder, context-window summarization, and storage scope.", "Agents need memory/context receipts before persisting or summarizing crew knowledge.", ["local_function", "durable_workflow", "queue_worker", "human_review"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["memory_type_recorded", "embedder_recorded", "storage_scope_recorded", "context_window_recorded", "summarization_recorded"], ["persist_private_memory_without_scope", "summarize_held_out_warning_away", "reuse_memory_across_tenants"], ["crew_hash", "memory_backend", "embedder_hash", "storage_scope", "decision"], ["OpenStateHub", "OpenContextHub", "OpenReceiptHub", "OpenHardeningHub"], 48, [URLS["crewai.memory"], URLS["crewai.agents"]], "collect_memory_types_embedder_context_window_summarization_and_storage_scope", "route_private_or_cross_tenant_memory_to_review", "crew_hash + memory_backend + storage_scope"),
    action("agent.llamaindex_tool_retrieval_plan_review", "LlamaIndex Tool Retrieval Plan Review", "search_retrieval", "Review LlamaIndex agent tools, retrievers, query engines, tool metadata, planning route, response mode, and retrieval source handles.", "Agents need tool/retrieval receipts before using RAG context to choose actions or answer users.", ["local_function", "durable_workflow", "queue_worker", "cloud_function"], ["MCP tool", "HTTP API", "CLI", "SDK"], ["tool_metadata_recorded", "retriever_recorded", "query_engine_recorded", "source_handles_recorded", "route_recorded"], ["answer_without_source_handles", "call_mutating_tool_as_retrieval", "hide_tool_selection_reason"], ["agent_name", "tool_manifest_hash", "retriever_hash", "source_count", "decision"], ["OpenContextHub", "OpenToolsHub", "OpenReceiptHub", "OpenVerificationHub"], 49, LLAMAINDEX, "collect_agent_tools_retrievers_query_engines_planning_route_and_source_handles", "route_missing_sources_or_mutating_tool_to_review", "agent_name + tool_manifest_hash + retriever_hash"),
    action("agent.llamaindex_workflow_event_step_review", "LlamaIndex Workflow Event Step Review", "workflow_orchestration", "Review LlamaIndex workflow events, steps, context, start/stop events, handler outputs, timeout, and emitted artifacts.", "Agents need workflow event receipts before promoting event-driven LlamaIndex agents.", ["durable_workflow", "local_function", "queue_worker", "cloud_function"], ["MCP tool", "HTTP API", "CLI", "SDK"], ["workflow_recorded", "event_types_recorded", "steps_recorded", "context_recorded", "artifact_recorded"], ["drop_unhandled_event", "ignore_timeout", "emit_artifact_without_schema"], ["workflow_hash", "event_type_hash", "step_count", "timeout", "decision"], ["OpenAgentHub", "OpenReceiptHub", "OpenHarnessHub", "OpenVerificationHub"], 48, [URLS["llamaindex.workflows"], URLS["llamaindex.agent"]], "collect_workflow_events_steps_context_timeout_and_artifact_outputs", "route_unhandled_event_or_missing_schema_to_review", "workflow_hash + event_type_hash + version"),
    action("agent.llamaindex_memory_persistence_review", "LlamaIndex Memory Persistence Review", "agent_memory_state", "Review LlamaIndex agent memory, chat history, block types, session persistence, truncation, and long-term storage policy.", "Agents need memory receipts before persisting chat/task state or reusing it in future runs.", ["local_function", "durable_workflow", "queue_worker", "human_review"], ["MCP tool", "CLI", "HTTP API", "SDK"], ["memory_recorded", "session_recorded", "chat_history_recorded", "truncation_recorded", "storage_policy_recorded"], ["persist_sensitive_chat_without_scope", "reuse_session_without_owner", "drop_critical_context_during_truncation"], ["agent_name", "session_hash", "memory_backend", "message_count", "decision"], ["OpenStateHub", "OpenContextHub", "OpenReceiptHub", "OpenHardeningHub"], 48, [URLS["llamaindex.agent_memory"], URLS["llamaindex.deploying_agents"]], "collect_memory_backend_session_chat_history_truncation_and_storage_policy", "route_sensitive_memory_or_context_loss_to_review", "agent_name + session_hash + memory_backend"),
    action("agent.semantic_kernel_orchestration_pattern_review", "Semantic Kernel Orchestration Pattern Review", "workflow_orchestration", "Review Semantic Kernel orchestration pattern choice, members, manager, runtime, input/output transforms, callbacks, and result retrieval.", "Agents need orchestration pattern receipts before switching between sequential, concurrent, handoff, group chat, and magentic flows.", ["durable_workflow", "local_function", "queue_worker", "human_review"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["pattern_recorded", "member_agents_recorded", "runtime_recorded", "callbacks_recorded", "result_recorded"], ["switch_pattern_without_eval", "run_group_chat_without_stop_condition", "drop_result_retrieval_receipt"], ["orchestration_hash", "pattern", "member_count", "runtime", "decision"], ["OpenAgentHub", "OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub"], 49, SEMANTIC_KERNEL, "collect_pattern_members_runtime_callbacks_transforms_and_result_receipts", "route_pattern_change_or_missing_stop_condition_to_review", "orchestration_hash + pattern + member_manifest_hash"),
    action("agent.semantic_kernel_function_call_schema_review", "Semantic Kernel Function Call Schema Review", "data_validation", "Review Semantic Kernel function/plugin exposure, JSON schema, function choice behavior, max iterations, tool result handling, and hidden helper functions.", "Agents need function-calling schema receipts before exposing business operations to model-selected tools.", ["local_function", "cloud_function", "durable_workflow", "human_review"], ["MCP tool", "HTTP API", "CLI", "SDK"], ["plugin_recorded", "function_schema_recorded", "function_choice_recorded", "iteration_limit_recorded", "tool_result_recorded"], ["expose_helper_or_private_function", "allow_checkout_without_approval", "omit_tool_result_validation"], ["plugin_name", "function_hash", "schema_hash", "choice_behavior", "decision"], ["OpenToolsHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"], 49, [URLS["semantic_kernel.function_calling"], URLS["semantic_kernel.agent_framework"]], "parse_plugin_functions_json_schema_function_choice_and_tool_result_loop", "route_sensitive_function_or_schema_gap_to_review", "plugin_name + function_hash + schema_hash"),
    action("agent.haystack_tool_pipeline_contract_review", "Haystack Tool Pipeline Contract Review", "workflow_orchestration", "Review Haystack agent tools, pipeline components, routing loop, invocation results, max steps, and tool/pipeline input-output contracts.", "Agents need component/tool contracts before routing work through Haystack pipelines.", ["local_function", "durable_workflow", "queue_worker", "cloud_function"], ["MCP tool", "HTTP API", "CLI", "SDK"], ["tool_recorded", "pipeline_component_recorded", "max_steps_recorded", "input_contract_recorded", "output_contract_recorded"], ["run_unbounded_agent_loop", "call_pipeline_without_schema", "hide_tool_error"], ["agent_hash", "tool_manifest_hash", "pipeline_hash", "max_steps", "decision"], ["OpenToolsHub", "OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub"], 47, [URLS["haystack.agent"]], "collect_agent_tools_pipeline_components_max_steps_inputs_outputs_and_results", "route_contract_gap_or_unbounded_loop_to_review", "agent_hash + pipeline_hash + tool_manifest_hash"),
    action("agent.pydantic_ai_dependency_output_retry_review", "Pydantic AI Dependency Output Retry Review", "data_validation", "Review Pydantic AI agent dependencies, output type, tool definitions, result validation, retry behavior, and run context scope.", "Agents need typed dependency/output receipts before being reused as reliable structured capabilities.", ["local_function", "managed_venv", "cloud_function", "durable_workflow"], ["MCP tool", "HTTP API", "CLI", "SDK"], ["dependency_type_recorded", "output_type_recorded", "tool_schema_recorded", "validation_recorded", "retry_recorded"], ["disable_output_validation", "retry_side_effecting_tool_without_key", "inject_unscoped_dependency"], ["agent_name", "dependency_hash", "output_schema_hash", "retry_policy_hash", "decision"], ["OpenSkillsHub", "OpenToolsHub", "OpenReceiptHub", "OpenVerificationHub"], 48, [URLS["pydantic_ai.agents"]], "collect_dependency_types_output_schema_tools_run_context_and_validation_retries", "route_validation_or_dependency_scope_gap_to_review", "agent_name + output_schema_hash + dependency_hash"),
    action("agent.mcp_tool_catalog_permission_review", "MCP Tool Catalog Permission Review", "security_compliance", "Review MCP tools/list output, tool schemas, tool annotations, output schemas, error modes, user confirmation policy, access control, and audit logging.", "Agents need MCP tool exposure receipts before model-controlled tool invocation.", ["local_function", "cloud_function", "k8s_job", "human_review"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["tools_list_recorded", "input_schema_recorded", "output_schema_recorded", "confirmation_policy_recorded", "audit_policy_recorded"], ["trust_unverified_tool_annotations", "call_sensitive_tool_without_confirmation", "skip_output_schema_validation"], ["server_hash", "tool_name", "input_schema_hash", "output_schema_hash", "decision"], ["OpenMCPHub", "OpenToolsHub", "OpenReceiptHub", "OpenHardeningHub"], 50, [URLS["mcp.tools"], URLS["mcp.authorization"]], "collect_mcp_tool_list_schemas_annotations_confirmation_and_audit_policy", "route_sensitive_or_untrusted_tool_to_human_review", "server_hash + tool_name + schema_hash"),
    action("agent.mcp_resource_root_scope_review", "MCP Resource Root Scope Review", "context_verification", "Review MCP resources, subscriptions, URI schemes, annotations, roots, authorization scope, and host-selected context inclusion.", "Agents need resource/root receipts before reading private or workspace context through MCP.", ["local_function", "k8s_job", "cloud_function", "human_review"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["resource_capability_recorded", "uri_scheme_recorded", "root_scope_recorded", "authorization_recorded", "subscription_recorded"], ["read_resource_outside_roots", "auto_include_private_context_without_policy", "trust_resource_annotation_from_untrusted_server"], ["server_hash", "resource_uri_hash", "root_hash", "auth_scope", "decision"], ["OpenMCPHub", "OpenContextHub", "OpenReceiptHub", "OpenHardeningHub"], 50, MCP, "collect_resource_list_uri_annotations_subscriptions_roots_and_authorization_scopes", "route_root_escape_or_private_context_to_review", "server_hash + resource_uri_hash + root_hash"),
    action("agent.smolagents_code_agent_sandbox_review", "smolagents Code Agent Sandbox Review", "agent_sandbox_environment", "Review smolagents code-agent tools, execution backend, sandbox mode, model provider, memory, telemetry, and code action limits.", "Code agents need sandbox and tool receipts before allowing model-written actions to execute.", ["local_function", "managed_venv", "k8s_job", "human_review"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["code_agent_recorded", "sandbox_backend_recorded", "tool_list_recorded", "memory_recorded", "telemetry_recorded"], ["run_code_agent_without_sandbox", "allow_arbitrary_tool_imports", "omit_action_timeout"], ["agent_hash", "sandbox_backend", "tool_manifest_hash", "model_provider", "decision"], ["OpenSandboxHub", "OpenAgentHub", "OpenReceiptHub", "OpenHardeningHub"], 49, SMOLAGENTS, "collect_code_agent_tools_model_backend_sandbox_memory_and_telemetry_settings", "route_unsandboxed_code_or_unbounded_action_to_review", "agent_hash + sandbox_backend + tool_manifest_hash"),
    action("llm.model_gateway_budget_access_guard", "Model Gateway Budget Access Guard", "security_compliance", "Review LiteLLM virtual keys, model access groups, budget limits, guardrails, spend tracking, and per-agent routing policy.", "Agents need gateway receipts before routing model calls across providers or budget lanes.", ["cloud_function", "local_function", "edge_function", "k8s_job"], ["HTTP API", "MCP tool", "CLI", "dashboard action"], ["virtual_key_recorded", "model_access_recorded", "budget_recorded", "guardrail_recorded", "spend_recorded"], ["use_shared_unbounded_key", "route_to_unapproved_model", "skip_budget_guard_for_agent_loop"], ["key_hash", "model_group", "budget_policy_hash", "guardrail_hash", "decision"], ["OpenEndpointHub", "OpenEnvHub", "OpenReceiptHub", "OpenHardeningHub"], 49, LITELLM, "collect_virtual_key_model_access_budget_guardrail_and_spend_policy", "route_shared_key_or_budget_gap_to_gateway_review", "key_hash + model_group + budget_policy_hash"),
    action("eval.agent_trace_dataset_regression_gate", "Agent Trace Dataset Regression Gate", "benchmark_eval_harness", "Review agent traces against eval datasets, graders, expected tool paths, trajectory checks, score thresholds, and promotion gate decisions.", "Agents need eval receipts before new prompts, tools, models, or policies replace old behavior.", ["local_function", "durable_workflow", "k8s_job", "human_review"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["dataset_recorded", "trace_recorded", "grader_recorded", "threshold_recorded", "promotion_decision_recorded"], ["promote_without_eval", "hide_failed_trajectory", "change_grader_without_baseline"], ["eval_id", "dataset_hash", "trace_set_hash", "score", "decision"], ["OpenBenchmarkHub", "OpenHarnessHub", "OpenReceiptHub", "OpenReviewHub"], 50, EVALS + [URLS["openai.agents_tracing"]], "compare_agent_traces_against_eval_dataset_graders_and_thresholds", "route_regression_or_changed_grader_to_review", "eval_id + dataset_hash + candidate_hash"),
    action("observability.genai_span_trace_receipt", "GenAI Span Trace Receipt", "devops_sre", "Record GenAI agent/model/tool spans, attributes, metrics, errors, trace IDs, provider metadata, and redaction policy for agent runs.", "Agents need trace receipts before cost, latency, safety, and reliability claims are trusted.", ["local_function", "cloud_function", "k8s_job", "durable_workflow"], ["MCP tool", "HTTP API", "CLI", "dashboard action"], ["trace_id_recorded", "span_attributes_recorded", "model_recorded", "tool_span_recorded", "redaction_recorded"], ["export_raw_sensitive_prompt_without_policy", "drop_error_spans", "mix_trace_versions_without_marker"], ["trace_id_hash", "span_count", "model_provider", "tool_span_count", "decision"], ["OpenReceiptHub", "OpenVerificationHub", "OpenOptimizationHub", "OpenHardeningHub"], 50, OTEL, "collect_genai_spans_agent_tool_model_metrics_errors_and_redaction_policy", "route_missing_error_span_or_unredacted_trace_to_observability_review", "trace_id_hash + semconv_version + run_id_hash"),
]


QUARANTINE = [
    {
        "item": "agent run promoted without trace, tool-call receipt, handoff contract, final-output status, and eval threshold evidence",
        "url": "https://openai.github.io/openai-agents-python/tracing/",
        "reason": "Untraced agent loops hide failed tool calls, unsafe handoffs, incorrect final states, and regressions.",
        "risk": "unsafe",
        "safe_alternative": "Use agent loop trace reviews and agent trace dataset regression gates.",
    },
    {
        "item": "MCP tool or resource exposed to a model without schema validation, user confirmation policy, root-scope review, authorization scope, and audit logging",
        "url": "https://modelcontextprotocol.io/specification/2025-06-18/server/tools",
        "reason": "Model-controlled tools and resources can touch external systems or private context unless exposure, scope, and results are governed.",
        "risk": "privacy",
        "safe_alternative": "Use MCP tool catalog permission reviews and MCP resource root scope reviews.",
    },
    {
        "item": "agent memory reused across users, tenants, or purposes without storage scope, retention, redaction, truncation, and resume-cursor receipts",
        "url": "https://docs.langchain.com/oss/python/langgraph/persistence",
        "reason": "Unscoped memory can leak context, preserve stale facts, or resume the wrong task state.",
        "risk": "privacy",
        "safe_alternative": "Use session memory resume reviews, checkpoint thread reviews, and memory persistence reviews.",
    },
    {
        "item": "code-executing or sandbox-capable agent enabled without sandbox manifest, permission boundary, timeout, tool allowlist, and artifact snapshot policy",
        "url": "https://huggingface.co/docs/smolagents/index",
        "reason": "Code agents can execute model-generated actions, so runtime boundaries must be explicit before use.",
        "risk": "unsafe",
        "safe_alternative": "Use sandbox manifest permission reviews and code agent sandbox reviews.",
    },
    {
        "item": "model gateway route using shared, unbounded, or unrestricted keys without budget, model access, guardrail, spend, and per-agent policy receipts",
        "url": "https://docs.litellm.ai/docs/proxy/virtual_keys",
        "reason": "Unbounded model routes can create cost spikes, policy bypass, unexpected provider exposure, and unaudited agent loops.",
        "risk": "shared_key",
        "safe_alternative": "Use model gateway budget access guards with per-agent virtual key and model group policies.",
    },
]


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(a, sort_keys=True) for a in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for a in actions:
            writer.writerow(
                {
                    "action_id": a["action_id"],
                    "display_name": a["display_name"],
                    "category": a["category"],
                    "teleon_fit_score": a["teleon_fit_score"],
                    "primary_runtime": (a.get("runtime_classes") or [""])[0],
                    "source_count": len(a.get("source_urls") or []),
                }
            )


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {s["source_id"] for s in data["sources"]}
    added = 0
    for src in source_entries():
        if src["source_id"] not in existing:
            data["sources"].append(src)
            existing.add(src["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 23 - Agent orchestration, tool routing, memory, eval loops, and runtime control"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(
            text.rstrip()
            + f"\n\n{marker}\n\n"
            + "Official sources used for AI agent orchestration, tool-use routing, handoffs, memory/state workers, sandbox boundaries, model gateways, GenAI tracing, and eval loops.\n\n"
            + rows
            + "\n"
        )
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
    patterns = [
        "OpenAI agent loop tool handoff trace review",
        "OpenAI guardrail input output policy check",
        "OpenAI session memory resume review",
        "OpenAI sandbox manifest permission review",
        "LangGraph checkpoint thread resume review",
        "LangGraph interrupt human approval review",
        "LangGraph stream event trace projection check",
        "AutoGen team termination policy review",
        "AutoGen human input handoff review",
        "CrewAI role goal tool limit review",
        "CrewAI process delegation replay review",
        "CrewAI memory context window review",
        "LlamaIndex tool retrieval plan review",
        "LlamaIndex workflow event step review",
        "LlamaIndex memory persistence review",
        "Semantic Kernel orchestration pattern review",
        "Semantic Kernel function call schema review",
        "Haystack tool pipeline contract review",
        "Pydantic AI dependency output retry review",
        "MCP tool catalog permission review",
        "MCP resource root scope review",
        "smolagents code agent sandbox review",
        "model gateway budget access guard",
        "agent trace dataset regression gate",
        "GenAI span trace receipt",
    ]
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["MCP tool catalog permission review", "MCP resource root scope review", "MCP authorization scope review", "MCP schema validation and audit workflow"])
    append_patterns(
        ROOT / "catalog" / "workflow-patterns.json",
        "common-capability-actions.workflow_patterns.v1",
        "patterns",
        [
            "agent loop trace and eval gate workflow",
            "multi-agent handoff approval workflow",
            "agent memory resume and checkpoint workflow",
            "tool catalog schema and permission workflow",
            "model gateway budget guard workflow",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "cloud-function-patterns.json",
        "common-capability-actions.cloud_function_patterns.v1",
        "patterns",
        [
            "agent trace ingest endpoint",
            "tool permission preflight endpoint",
            "model gateway budget check endpoint",
            "eval result promotion gate endpoint",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "k8s-worker-patterns.json",
        "common-capability-actions.k8s_worker_patterns.v1",
        "patterns",
        [
            "agent eval batch worker",
            "agent trace normalization worker",
            "tool catalog drift worker",
            "memory checkpoint compaction worker",
        ],
    )
    write_json(
        ROOT / "catalog" / "agent-runtime-control-patterns.json",
        {"schema": "common-capability-actions.agent_runtime_control_patterns.v1", "patterns": patterns, "updated_at": NOW},
    )


def top_actions(actions: list[dict[str, object]], n: int, predicate=lambda a: True) -> list[dict[str, object]]:
    return sorted([a for a in actions if predicate(a)], key=lambda a: (-int(a["teleon_fit_score"]), str(a["action_id"])))[:n]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text(
        "# Top 50 Capability Actions\n\n"
        + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']}/50)" for i, a in enumerate(top_actions(actions, 50), 1))
        + "\n"
    )
    (reports / "top-20-agent-tools.md").write_text(
        "# Top 20 Agent Tools\n\n"
        + "\n".join(f"{i}. `{a['action_id']}` - {a['one_liner']}" for i, a in enumerate(top_actions(actions, 20, lambda a: "MCP tool" in a.get("agent_interfaces", []) or "HTTP API" in a.get("agent_interfaces", [])), 1))
        + "\n"
    )
    (reports / "top-20-quick-demos.md").write_text(
        "# Top 20 Quick Demos\n\n"
        + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({', '.join(a.get('runtime_classes', [])[:3])})" for i, a in enumerate(top_actions(actions, 20, lambda a: "local_function" in a.get("runtime_classes", []) or "local_job" in a.get("runtime_classes", []) or "browser_worker" in a.get("runtime_classes", [])), 1))
        + "\n"
    )


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{a['action_id']}` ({a['teleon_fit_score']}/50): {a['one_liner']}" for a in ACTIONS)
    top_lines = "\n".join(f"- `{a['action_id']}` - {a['display_name']}" for a in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "agent-runtime-control-worker-actions.md").write_text(
        f"""# Agent Orchestration, Tool Routing, Memory, Eval, And Runtime Control Actions

Batch completed: `{NOW}`

This slice catalogs AI agent loop receipts, handoff and tool-routing checks,
guardrail policy checks, session/memory/checkpoint reviews, sandbox manifest
reviews, multi-agent team termination and human-handoff controls, MCP tool and
resource permission checks, model gateway budget controls, GenAI trace
receipts, and agent eval regression gates.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Agent frameworks should feed Teleon typed run receipts: agent identity, tool
  manifest, handoff target, state cursor, trace ID, guardrail result, and eval
  decision.
- Tool-use routing must be governed separately from model reasoning; MCP,
  function calling, and framework tools all need schema, permission, timeout,
  confirmation, output validation, and audit evidence.
- Agent memory and checkpoints are stateful runtime bindings, not truth. They
  need tenant scope, retention, redaction, resume cursor, and freshness policy.
- Multi-agent systems need explicit stop conditions, handoff contracts, turn
  budgets, human-input receipts, and result selection rules.
- Evals and GenAI traces are promotion evidence only. They should gate
  replacement candidates, not silently activate them.

## Honest Gaps

- No model provider, agent framework, MCP server, gateway, evaluator, browser,
  container, cloud resource, paid API, secret, or production endpoint was
  called.
- No agent, tool, session, memory store, sandbox, model key, MCP resource,
  gateway route, trace exporter, eval dataset, or guardrail was created,
  changed, executed, promoted, or deleted.
- Official public docs were used as source context for candidate capability
  design, not as proof that any specific agent runtime is configured correctly
  or operating safely.
"""
    )


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(
        f"""# Executive Summary

Current status: twenty-three bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 23 added agent orchestration, tool routing, memory/state, MCP permission,
sandbox, model gateway, trace, and eval-loop actions. The highest-fit additions
include MCP tool/resource permission reviews, LangGraph checkpoint and interrupt
reviews, OpenAI agent loop and guardrail reviews, GenAI span receipts, and agent
trace dataset regression gates.

Strategic finding:

Teleon should treat an agent run as a governed runtime candidate, not as a
trusted capability. The stable CapabilityTask needs receipts for tool exposure,
handoffs, guardrails, memory scope, trace coverage, model gateway policy, and
eval thresholds before an agentic implementation can be promoted.

No packages were installed. No browsers, crawlers, containers, cloud resources,
secrets, paid APIs, model providers, MCP servers, gateways, eval engines, agent
runtimes, or untrusted code were used by this batch.
"""
    )


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state["current_slice"] = SLICE
    state["last_batch_completed_at"] = NOW
    state["last_updated"] = NOW
    state["current_batch"] = BATCH
    state["catalog_entries"] = len(actions)
    state["capability_action_count"] = len(actions)
    state["source_count"] = source_count
    state["quarantine_count"] = quarantine_count
    state["next_slice"] = NEXT_SLICE
    state["batch_23"] = {
        "slice": SLICE,
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": "reports/agent-runtime-control-worker-actions.md",
        "source_focus": [
            "OpenAI Agents SDK, LangGraph, AutoGen, CrewAI, LlamaIndex, Semantic Kernel, Haystack, Pydantic AI, and smolagents",
            "MCP tools/resources/roots/authorization, LiteLLM gateway policy, OpenTelemetry GenAI spans, OpenAI evals, LangSmith, and MLflow GenAI evals",
            "Tool routing, handoffs, memory/checkpoints, sandbox boundaries, model gateway budgets, trace receipts, and eval gates",
        ],
    }
    state["last_batch"] = {
        "batch": BATCH,
        "completed_at": NOW,
        "slice": SLICE,
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": state["batch_23"]["primary_report"],
        "source_focus": state["batch_23"]["source_focus"],
    }
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 23 - Agent orchestration, tool routing, memory, eval loops, and runtime control"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(
            text.rstrip()
            + f"""

{marker}

Completed: `{NOW}`

Research slice: {SLICE}.

New actions added: {len(ACTIONS)}.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/agent-runtime-control-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/agent-runtime-control-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Agent runs need trace, handoff, tool-call, memory, guardrail, and eval
  receipts before promotion.
- MCP tools and resources need schema, root-scope, authorization, confirmation,
  timeout, output validation, and audit controls.
- Agent memory/checkpoints need tenant scope, redaction, retention, resume
  cursor, and freshness policy.
- Multi-agent loops need explicit stop conditions, turn budgets, handoff
  contracts, and human input receipts.
- Model gateways need per-agent keys, model access, budgets, guardrails, spend
  tracking, and route receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No model provider, agent framework, MCP server, gateway, evaluator, browser,
  container, cloud resource, paid API, secret, or runtime was called.

Next research slice: {NEXT_SLICE}.
"""
        )

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 23" not in status_text:
        status_path.write_text(
            status_text.rstrip()
            + f"""

## Batch 23

Completed AI agent orchestration, tool-use routing, multi-agent handoff,
memory/state, eval-loop, and agent runtime control-plane research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/agent-runtime-control-worker-actions.md
```

New high-fit agent runtime candidates:

- `agent.openai_loop_tool_handoff_trace_review`
- `agent.openai_guardrail_input_output_policy_check`
- `agent.langgraph_checkpoint_thread_resume_review`
- `agent.langgraph_interrupt_human_approval_review`
- `agent.mcp_tool_catalog_permission_review`
- `agent.mcp_resource_root_scope_review`
- `eval.agent_trace_dataset_regression_gate`
- `observability.genai_span_trace_receipt`
- `agent.crewai_role_goal_tool_limit_review`
- `llm.model_gateway_budget_access_guard`

Next recommended slice:

```text
{NEXT_SLICE}
```
"""
        )


def main() -> None:
    actions = load_actions()
    canonical = {a["action_id"]: a for a in ACTIONS}
    updated_existing = 0
    for index, existing in enumerate(actions):
        candidate = canonical.get(existing["action_id"])
        if candidate is not None and existing != candidate:
            actions[index] = candidate
            updated_existing += 1
    existing_ids = {a["action_id"] for a in actions}
    new_actions = [a for a in ACTIONS if a["action_id"] not in existing_ids]
    actions.extend(new_actions)
    write_actions(actions)

    source_added = update_sources()
    quarantine_added = update_quarantine()
    update_pattern_files()
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()

    source_registry = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    quarantine = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    source_count = len(source_registry.get("sources", []))
    quarantine_count = len(quarantine.get("items", []))
    update_state(actions, quarantine_count, source_count)
    write_executive_summary(actions, quarantine_count, source_count)

    print(
        json.dumps(
            {
                "batch": BATCH,
                "entries": len(actions),
                "sources": source_count,
                "quarantine": quarantine_count,
                "new_actions": len(new_actions),
                "updated_existing": updated_existing,
                "new_sources": source_added,
                "new_quarantine": quarantine_added,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
