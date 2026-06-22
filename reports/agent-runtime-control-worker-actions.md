# Agent Orchestration, Tool Routing, Memory, Eval, And Runtime Control Actions

Batch completed: `2026-06-09T22:06:11Z`

This slice catalogs AI agent loop receipts, handoff and tool-routing checks,
guardrail policy checks, session/memory/checkpoint reviews, sandbox manifest
reviews, multi-agent team termination and human-handoff controls, MCP tool and
resource permission checks, model gateway budget controls, GenAI trace
receipts, and agent eval regression gates.

## Sources

- OpenAI Agents SDK: https://openai.github.io/openai-agents-python/
- Agents: https://openai.github.io/openai-agents-python/agents/
- Handoffs: https://openai.github.io/openai-agents-python/handoffs/
- Guardrails: https://openai.github.io/openai-agents-python/guardrails/
- Tracing: https://openai.github.io/openai-agents-python/tracing/
- Working with evals: https://developers.openai.com/api/docs/guides/evals
- LangGraph overview: https://docs.langchain.com/oss/python/langgraph/overview
- Persistence: https://docs.langchain.com/oss/python/langgraph/persistence
- Interrupts: https://docs.langchain.com/oss/python/langgraph/interrupts
- Streaming: https://docs.langchain.com/oss/python/langgraph/streaming
- Agents: https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/agents.html
- Teams: https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/teams.html
- Termination: https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/termination.html
- Human-in-the-Loop: https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/human-in-the-loop.html
- Agents: https://docs.crewai.com/en/concepts/agents
- Tasks: https://docs.crewai.com/en/concepts/tasks
- Processes: https://docs.crewai.com/en/concepts/processes
- Memory: https://docs.crewai.com/en/concepts/memory
- Building an agent: https://developers.llamaindex.ai/python/framework/understanding/agent/
- Workflows: https://developers.llamaindex.ai/python/llamaagents/workflows/
- Agents: https://developers.llamaindex.ai/python/framework/module_guides/deploying/agents/
- Memory: https://developers.llamaindex.ai/python/framework/module_guides/deploying/agents/memory/
- Semantic Kernel Agent Framework: https://learn.microsoft.com/en-us/semantic-kernel/frameworks/agent/
- Semantic Kernel Agent Orchestration: https://learn.microsoft.com/en-us/semantic-kernel/frameworks/agent/agent-orchestration/
- Function calling with chat completion: https://learn.microsoft.com/en-us/semantic-kernel/concepts/ai-services/chat-completion/function-calling/
- Observability in Semantic Kernel: https://learn.microsoft.com/en-us/semantic-kernel/concepts/enterprise-readiness/observability/
- Agent: https://docs.haystack.deepset.ai/docs/agent
- Agents: https://pydantic.dev/docs/ai/core-concepts/agent/
- Tools: https://modelcontextprotocol.io/specification/2025-06-18/server/tools
- Resources: https://modelcontextprotocol.io/specification/2025-06-18/server/resources
- Roots: https://modelcontextprotocol.io/specification/2025-06-18/client/roots
- Authorization: https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization
- smolagents: https://huggingface.co/docs/smolagents/index
- What are agents?: https://huggingface.co/docs/smolagents/conceptual_guides/intro_agents
- Agents - Guided tour: https://huggingface.co/docs/smolagents/guided_tour
- Building good agents: https://huggingface.co/docs/smolagents/tutorials/building_good_agents
- Virtual Keys: https://docs.litellm.ai/docs/proxy/virtual_keys
- Restrict Model Access: https://docs.litellm.ai/docs/proxy/model_access
- Guardrails - Quick Start: https://docs.litellm.ai/docs/proxy/guardrails/quick_start
- Semantic conventions for generative AI systems: https://opentelemetry.io/docs/specs/semconv/gen-ai/
- Semantic conventions for generative client AI spans: https://opentelemetry.io/docs/specs/semconv/gen-ai/gen-ai-spans/
- LangSmith Evaluation: https://docs.langchain.com/langsmith/evaluation
- Evaluation concepts: https://docs.langchain.com/langsmith/evaluation-concepts
- LLM and Agent Evaluation: https://mlflow.org/docs/latest/genai/eval-monitor/

## New Actions

- `agent.openai_loop_tool_handoff_trace_review` (50/50): Review an OpenAI Agents SDK run for agent loop boundaries, tool invocation behavior, handoffs, session use, tracing spans, and final-output status.
- `agent.openai_guardrail_input_output_policy_check` (50/50): Check OpenAI Agents SDK input/output guardrails, tripwire behavior, policy coverage, blocked output handling, and guardrail trace evidence.
- `agent.openai_session_memory_resume_review` (49/50): Review OpenAI Agents SDK session state, memory backend, resume cursor, encrypted/session storage, truncation policy, and conversation continuity evidence.
- `agent.openai_sandbox_manifest_permission_review` (49/50): Review sandbox agent manifest permissions, workspace entries, filesystem/shell/memory capabilities, snapshot policy, and resumable session scope.
- `agent.langgraph_checkpoint_thread_resume_review` (50/50): Review LangGraph checkpointer, thread ID, persisted state, resume point, time travel version, and checkpoint durability.
- `agent.langgraph_interrupt_human_approval_review` (50/50): Review LangGraph interrupts, resume commands, interrupt IDs, approval payload, idempotent pre-interrupt side effects, and human decision receipt.
- `agent.langgraph_stream_event_trace_projection_check` (48/50): Check LangGraph stream events, message chunks, state values, subgraph projections, interruption status, and final output trace coverage.
- `agent.autogen_team_termination_policy_review` (49/50): Review AutoGen team members, speaker/round policy, termination conditions, max turns, handoff rules, and result selection.
- `agent.autogen_human_input_handoff_review` (48/50): Review AutoGen human input modes, handoff messages, approval prompts, agent identity, pending work state, and resume path.
- `agent.crewai_role_goal_tool_limit_review` (49/50): Review CrewAI agent role, goal, backstory, tool list, max iterations, execution time, RPM limits, retries, code execution, and delegation flags.
- `agent.crewai_process_delegation_replay_review` (48/50): Review CrewAI crew process type, task dependencies, manager/delegation mode, async kickoff, replay target, task outputs, and event listener hooks.
- `agent.crewai_memory_context_window_review` (48/50): Review CrewAI short-term, long-term, entity, and contextual memory settings, embedder, context-window summarization, and storage scope.
- `agent.llamaindex_tool_retrieval_plan_review` (49/50): Review LlamaIndex agent tools, retrievers, query engines, tool metadata, planning route, response mode, and retrieval source handles.
- `agent.llamaindex_workflow_event_step_review` (48/50): Review LlamaIndex workflow events, steps, context, start/stop events, handler outputs, timeout, and emitted artifacts.
- `agent.llamaindex_memory_persistence_review` (48/50): Review LlamaIndex agent memory, chat history, block types, session persistence, truncation, and long-term storage policy.
- `agent.semantic_kernel_orchestration_pattern_review` (49/50): Review Semantic Kernel orchestration pattern choice, members, manager, runtime, input/output transforms, callbacks, and result retrieval.
- `agent.semantic_kernel_function_call_schema_review` (49/50): Review Semantic Kernel function/plugin exposure, JSON schema, function choice behavior, max iterations, tool result handling, and hidden helper functions.
- `agent.haystack_tool_pipeline_contract_review` (47/50): Review Haystack agent tools, pipeline components, routing loop, invocation results, max steps, and tool/pipeline input-output contracts.
- `agent.pydantic_ai_dependency_output_retry_review` (48/50): Review Pydantic AI agent dependencies, output type, tool definitions, result validation, retry behavior, and run context scope.
- `agent.mcp_tool_catalog_permission_review` (50/50): Review MCP tools/list output, tool schemas, tool annotations, output schemas, error modes, user confirmation policy, access control, and audit logging.
- `agent.mcp_resource_root_scope_review` (50/50): Review MCP resources, subscriptions, URI schemes, annotations, roots, authorization scope, and host-selected context inclusion.
- `agent.smolagents_code_agent_sandbox_review` (49/50): Review smolagents code-agent tools, execution backend, sandbox mode, model provider, memory, telemetry, and code action limits.
- `llm.model_gateway_budget_access_guard` (49/50): Review LiteLLM virtual keys, model access groups, budget limits, guardrails, spend tracking, and per-agent routing policy.
- `eval.agent_trace_dataset_regression_gate` (50/50): Review agent traces against eval datasets, graders, expected tool paths, trajectory checks, score thresholds, and promotion gate decisions.
- `observability.genai_span_trace_receipt` (50/50): Record GenAI agent/model/tool spans, attributes, metrics, errors, trace IDs, provider metadata, and redaction policy for agent runs.

## Highest-Fit Candidates

- `agent.langgraph_checkpoint_thread_resume_review` - LangGraph Checkpoint Thread Resume Review
- `agent.langgraph_interrupt_human_approval_review` - LangGraph Interrupt Human Approval Review
- `agent.mcp_resource_root_scope_review` - MCP Resource Root Scope Review
- `agent.mcp_tool_catalog_permission_review` - MCP Tool Catalog Permission Review
- `agent.openai_guardrail_input_output_policy_check` - OpenAI Guardrail Input Output Policy Check
- `agent.openai_loop_tool_handoff_trace_review` - OpenAI Agent Loop Tool Handoff Trace Review
- `eval.agent_trace_dataset_regression_gate` - Agent Trace Dataset Regression Gate
- `observability.genai_span_trace_receipt` - GenAI Span Trace Receipt
- `agent.autogen_team_termination_policy_review` - AutoGen Team Termination Policy Review
- `agent.crewai_role_goal_tool_limit_review` - CrewAI Role Goal Tool Limit Review
- `agent.llamaindex_tool_retrieval_plan_review` - LlamaIndex Tool Retrieval Plan Review
- `agent.openai_sandbox_manifest_permission_review` - OpenAI Sandbox Manifest Permission Review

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
