# LLM Skill Patterns

Batch 4 adds source-backed schema-bound agent, tool, and skill patterns from
PydanticAI, BAML, Instructor, LangGraph, Haystack, Semantic Kernel, Claude
Skills, Google ADK, and Atomic Agents.

New actions added: 20.

## Strongest New Candidates

| Action | Score | Why it matters |
| --- | ---: | --- |
| `llm.structured_output_validate` | 50 | Canonical boundary before downstream tools consume model output. |
| `agent.toolset_visibility_filter` | 50 | Keeps agent-visible tools scoped to task purpose and policy. |
| `skill.allowed_tools_policy_check` | 50 | Prevents skills from silently granting broad tool access. |
| `llm.validation_retry_receipt` | 49 | Makes retries, validation errors, and final status auditable. |
| `agent.tool_approval_gate` | 49 | Blocks risky side-effecting calls until approved. |
| `skill.manifest_lint` | 49 | Static check for skill packaging, triggers, and tool scopes. |
| `llm.schema_portability_check` | 48 | Catches provider/framework schema drift before runtime. |
| `llm.typed_extraction_adapter` | 48 | Reusable extraction contract for documents, emails, CRM, support, and finance. |
| `skill.progressive_disclosure_pack` | 48 | Converts long reusable procedures into context-efficient skill packages. |
| `agent.function_tool_signature_extract` | 48 | Turns deterministic functions into candidate tool contracts without executing them. |

## Pattern Families

- source verification
- incident evidence summarization
- schema drift explanation
- document extraction planning
- approval request drafting
- status receipt compression
- structured output validation
- validation retry receipts
- schema portability checking
- typed extraction adapters
- toolset visibility filtering
- dynamic toolset building
- tool approval gating
- skill manifest linting
- skill progressive disclosure
- dynamic context injection receipts
- graph state contract validation
- graph interrupt/checkpoint receipts
- component-to-tool schema wrapping
- pipeline-as-tool boundaries
- plugin import contracts
- function signature extraction

## Teleon Mapping

This slice reinforces the Teleon split between capability, implementation, and
runtime:

- Structured-output validation is a CapabilityAction, not a prompt style.
- Toolsets and skills need policy gates before they become available to an
  agent.
- Pipeline/component/function wrappers are candidate tool contracts until
  source, schema, side effects, and receipts are checked.
- Graph workflows need state contracts and checkpoint receipts before promotion.
- Skill packages should be progressive-disclosure context packs with explicit
  allowed/disallowed tools.

## Source Families

Primary sources used:

- PydanticAI docs for output validation and toolsets.
- BAML docs for schema functions, CLI tests, retry policies, and fallback
  planning.
- Instructor README for typed extraction and validation retries.
- LangGraph docs for stateful graph workflows, persistence, and
  human-in-the-loop execution.
- Haystack docs for ComponentTool, PipelineTool, and Toolset wrappers.
- Semantic Kernel docs for plugin/function imports.
- Claude Code skills docs for SKILL.md packaging, frontmatter, permissions, and
  progressive disclosure.
- Google ADK docs for custom function tools and agent tooling.
- Atomic Agents docs for explicit input/output schema tools and visible call
  graphs.

No framework code was installed or executed. These are source-backed candidate
contracts only.
