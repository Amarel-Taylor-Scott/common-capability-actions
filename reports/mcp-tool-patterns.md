# MCP Tool Patterns

Batch 2 focused on MCP Registry, MCP protocol surfaces, and read-only
agent-facing worker wrappers.

## Source Surfaces

- MCP Registry metadata
- MCP Registry terms and caution around server suitability
- MCP server tools
- MCP server resources
- MCP server prompts
- MCP transports: stdio and Streamable HTTP
- MCP HTTP authorization
- MCP schema reference
- `modelcontextprotocol/servers`

## New CapabilityAction Patterns

- `mcp.registry_server_metadata_fetch`
- `mcp.registry_namespace_auth_check`
- `mcp.server_manifest_schema_validate`
- `mcp.tool_list_snapshot`
- `mcp.tool_schema_contract_validate`
- `mcp.tool_visibility_policy_check`
- `mcp.resource_list_snapshot`
- `mcp.resource_read_receipt`
- `mcp.prompt_template_audit`
- `mcp.transport_security_check`
- `mcp.oauth_scope_audience_check`
- `mcp.invocation_receipt_writer`
- `mcp.tool_output_redaction`
- `mcp.server_quarantine_review`
- `mcp.filesystem_readonly_adapter_card`
- `mcp.github_readonly_repo_inspect`
- `mcp.database_readonly_query_card`
- `mcp.browser_snapshot_tool_card`
- `mcp.search_source_fetch_card`
- `mcp.issue_tracker_readonly_card`
- `mcp.tool_conformance_smoke_test`

## Default Policy

Read-only first.

Registry discovery is not trust. A server must pass metadata validation,
manifest/schema validation, transport security checks, authorization checks,
tool visibility policy, and read-only conformance checks before an agent should
see it.

Any write, external message, infrastructure mutation, credential use, or
destructive operation must become a separate approval-gated CapabilityAction.
