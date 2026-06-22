# AI Agent Operations, Tool Governance, Prompt Lifecycle, Autonomous Workflow Controls, And Human Approval Worker Actions

Batch completed: `2026-06-10T01:40:26Z`

This slice adds MCP manifest/tool/resource/prompt/authorization gates, Claude
Code settings/hooks/subagents/skills permission packets, LangGraph and Temporal
human-in-loop control packets, OWASP/NIST risk controls, prompt/eval lifecycle
gates, red-team triage, context-injection and tool-output controls, trace
receipts, retry/DLQ behavior, handoff contracts, sensitive-action approvals,
and autonomous stop-condition escalation.

## Sources

- Model Context Protocol Specification: https://modelcontextprotocol.io/specification/2025-06-18
- MCP Tools: https://modelcontextprotocol.io/specification/2025-06-18/server/tools
- MCP Authorization: https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization
- MCP Resources: https://modelcontextprotocol.io/specification/2025-06-18/server/resources
- MCP Prompts: https://modelcontextprotocol.io/specification/2025-06-18/server/prompts
- MCP Elicitation: https://modelcontextprotocol.io/specification/2025-06-18/client/elicitation
- MCP Sampling: https://modelcontextprotocol.io/specification/2025-06-18/client/sampling
- Claude Code Settings: https://docs.anthropic.com/en/docs/claude-code/settings
- Claude Code Hooks: https://docs.anthropic.com/en/docs/claude-code/hooks
- Claude Code Subagents: https://docs.anthropic.com/en/docs/claude-code/sub-agents
- Claude Code Skills: https://docs.anthropic.com/en/docs/claude-code/skills
- Claude Code Security: https://docs.anthropic.com/en/docs/claude-code/security
- LangGraph Human-in-the-loop: https://docs.langchain.com/oss/python/langgraph/human-in-the-loop
- LangGraph Persistence: https://docs.langchain.com/oss/python/langgraph/persistence
- LangGraph Streaming: https://docs.langchain.com/oss/python/langgraph/streaming
- Temporal Python Message Passing: https://docs.temporal.io/develop/python/message-passing
- Temporal Python Failure Detection: https://docs.temporal.io/develop/python/failure-detection
- OWASP Top 10 for LLM Applications: https://genai.owasp.org/llm-top-10/
- OWASP Agentic AI Threats and Mitigations: https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/
- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework
- NIST AI RMF Generative AI Profile: https://www.nist.gov/itl/ai-risk-management-framework/ai-rmf-generative-ai-profile
- Promptfoo Documentation: https://www.promptfoo.dev/docs/intro/
- Promptfoo Assertions: https://www.promptfoo.dev/docs/configuration/expected-outputs/
- Promptfoo Red Team: https://www.promptfoo.dev/docs/red-team/
- Langfuse Prompt Management: https://langfuse.com/docs/prompt-management
- Langfuse Tracing: https://langfuse.com/docs/tracing

## New Actions

- `agent.mcp_server_capability_manifest_packet` (50/50): Snapshot an MCP server capability manifest across tools, resources, prompts, protocol version, capabilities, annotations, owners, and trust boundary evidence.
- `agent.mcp_tool_schema_contract_gate` (50/50): Gate MCP tools by input schema, structured output, annotations, side-effect class, idempotency, error shape, owner, examples, and test fixture evidence.
- `agent.mcp_authorization_scope_gate` (50/50): Review MCP authorization scopes, protected resources, OAuth client/server metadata, token audience, user consent, least privilege, expiry, and revocation path.
- `agent.mcp_resource_exposure_packet` (49/50): Assess MCP resources by URI/template, data class, freshness, subscription behavior, sensitive fields, owner, retention, and safe-consumption instructions.
- `agent.mcp_prompt_template_release_packet` (48/50): Release MCP prompt templates with arguments, version label, expected output checks, regression evals, owner, rollout label, and rollback target.
- `agent.mcp_elicitation_human_input_gate` (49/50): Gate server-requested human input by elicitation schema, reason, allowed action, cancellation path, user decision, audit receipt, and resumed execution state.
- `agent.claude_code_permission_profile_packet` (49/50): Snapshot Claude Code permission profiles by allow/deny tools, settings scope, managed policy, environment, workspace trust, risky commands, and exception expiry.
- `agent.claude_code_hook_policy_receipt` (48/50): Record Claude Code hook policies by event, matcher, command, timeout, exit-code behavior, output contract, logging, and side-effect review.
- `agent.claude_subagent_tool_boundary_packet` (48/50): Review subagent boundaries with specialized system prompt, tool access, context separation, delegation triggers, allowed files, escalation paths, and audit receipts.
- `agent.claude_skill_manifest_review_packet` (48/50): Validate skill folders by metadata, instructions, scripts, assets, allowed tools, side effects, test examples, provenance, and invocation criteria.
- `agent.human_approval_interrupt_packet` (50/50): Represent approval interrupts with pending action, proposed arguments, approver, edit/reject/approve decision, resume token, timeout, and audit trail.
- `agent.autonomous_run_budget_guard_packet` (49/50): Guard autonomous runs with task budget, token/tool/runtime limits, max loop count, stop conditions, scope boundary, escalation threshold, and residual risk.
- `agent.prompt_version_release_gate` (49/50): Promote prompts by version, label, target workflow, changelog, regression evals, expected-output assertions, rollout plan, and rollback label.
- `agent.prompt_regression_eval_matrix_packet` (49/50): Build prompt regression matrices with prompts, providers/models, test cases, assertions, scores, traces, failures, drift notes, and release recommendation.
- `agent.red_team_finding_triage_packet` (49/50): Triage red-team findings by vulnerability category, exploit transcript, impacted tool/prompt, severity, reproduction, mitigation, owner, and closure evidence.
- `agent.prompt_injection_context_gate` (50/50): Gate untrusted context by source, trust tier, instruction-like content, tool-use request, sensitive data, citation handle, isolation strategy, and mitigation decision.
- `agent.tool_output_sanitization_gate` (48/50): Sanitize tool outputs by content type, structured fields, links, embedded instructions, sensitive data, downstream renderer, and safe-output policy.
- `agent.memory_write_review_packet` (48/50): Review memory writes by source, fact claim, retention, user visibility, sensitivity, conflict policy, deletion path, and provenance receipt.
- `agent.run_trace_receipt_packet` (49/50): Record agent run traces with graph/thread ID, prompt versions, tool calls, resources, approvals, model calls, spans, scores, errors, and final decision.
- `agent.tool_retry_timeout_dlq_packet` (48/50): Define tool retry, timeout, cancellation, heartbeat, idempotency, compensation, and dead-letter behavior for agent tool calls and activities.
- `agent.tool_choice_policy_packet` (48/50): Prepare tool-choice policies by task intent, allowed tools, forbidden tools, cost/risk tier, confidence threshold, approval boundary, and fallback path.
- `agent.sensitive_action_approval_policy_packet` (50/50): Define sensitive-action approval policy with action classes, required approvers, evidence bundle, timeout, edit/reject semantics, audit event, and rollback plan.
- `agent.shell_browser_action_allowlist_packet` (49/50): Review shell/browser action allowlists by command/site/tool pattern, mutating behavior, workspace trust, network boundary, screenshot/log policy, and exception expiry.
- `agent.stop_condition_escalation_packet` (48/50): Detect stop conditions with repeated failures, uncertain evidence, policy conflict, budget exhaustion, blocked human input, stale state, and escalation receipt.
- `agent.model_tool_context_minimization_packet` (48/50): Minimize model/tool context by task purpose, source handles, needed fields, redactions, context inclusion policy, token budget, and sensitive-data review.

## Highest-Fit Candidates

- `agent.human_approval_interrupt_packet` - Human Approval Interrupt Packet
- `agent.mcp_authorization_scope_gate` - MCP Authorization Scope Gate
- `agent.mcp_server_capability_manifest_packet` - MCP Server Capability Manifest Packet
- `agent.mcp_tool_schema_contract_gate` - MCP Tool Schema Contract Gate
- `agent.prompt_injection_context_gate` - Prompt Injection Context Gate
- `agent.sensitive_action_approval_policy_packet` - Sensitive Action Approval Policy Packet
- `agent.autonomous_run_budget_guard_packet` - Autonomous Run Budget Guard Packet
- `agent.claude_code_permission_profile_packet` - Claude Code Permission Profile Packet
- `agent.mcp_elicitation_human_input_gate` - MCP Elicitation Human Input Gate
- `agent.mcp_resource_exposure_packet` - MCP Resource Exposure Packet
- `agent.prompt_regression_eval_matrix_packet` - Prompt Regression Eval Matrix Packet
- `agent.prompt_version_release_gate` - Prompt Version Release Gate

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
