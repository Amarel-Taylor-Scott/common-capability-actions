# Top 20 Agent Tools

1. `access.cedar_authorization_decision_receipt` - Record Cedar principal, action, resource, context, entity graph, policy set, determining policies, and allow/deny decision receipt.
2. `access.cedar_schema_policy_validation_gate` - Validate Cedar schema, entity types, actions, context shape, policy syntax, policy templates, and validation warnings before policy promotion.
3. `access.privileged_access_review_gate` - Gate privileged access by role, group, entitlement, business justification, owner, last used timestamp, separation of duties, time limit, revocation plan, and reviewer decision.
4. `accounting.ap_bill_capture_validation` - Validate accounts-payable bill fields, supplier, due date, currency, tax, line items, attachments, duplicate keys, and approval route.
5. `accounting.gl_journal_entry_approval_gate` - Gate journal entries by debit/credit balance, accounts, entity, period, supporting evidence, preparer, approver, reversal status, and materiality.
6. `accounting.purchase_order_three_way_match` - Match purchase order, receipt/goods evidence, and supplier invoice by item, quantity, price, tax, freight, tolerance, and exception status.
7. `acnepharmacy.isotretinoin_rems_readiness_packet` - Prepare isotretinoin REMS readiness packets with patient/source scope, pregnancy-prevention caveat, REMS status, and receipt.
8. `actuarial.ibnr_triangle_data_quality_packet` - Validate loss triangles with accident/report/payment periods, paid/incurred values, claim counts, development age, exclusions, outliers, and data-quality decision.
9. `actuarial.reserve_adequacy_review_packet` - Review reserve adequacy with valuation date, claims liabilities, risk adjustment, discounting, methods, sensitivities, management actions, and signoff.
10. `admissions.decision_release_packet` - Gate admissions decisions with application state, reviewer approvals, checklist completeness, program capacity, conditions, communication copy, and release authorization.
11. `agent.anthropic_computer_use_vm_boundary_review` - Review computer-use VM/container isolation, internet allowlist, sensitive-data exclusion, privilege scope, and desktop automation boundary.
12. `agent.anthropic_prompt_injection_confirmation_gate` - Gate screenshot/page-content prompt-injection signals, classifier results, meaningful-consequence actions, cookie/terms/financial confirmations, and human override receipts.
13. `agent.human_approval_interrupt_packet` - Represent approval interrupts with pending action, proposed arguments, approver, edit/reject/approve decision, resume token, timeout, and audit trail.
14. `agent.langgraph_checkpoint_thread_resume_review` - Review LangGraph checkpointer, thread ID, persisted state, resume point, time travel version, and checkpoint durability.
15. `agent.langgraph_interrupt_human_approval_review` - Review LangGraph interrupts, resume commands, interrupt IDs, approval payload, idempotent pre-interrupt side effects, and human decision receipt.
16. `agent.mcp_authorization_scope_gate` - Review MCP authorization scopes, protected resources, OAuth client/server metadata, token audience, user consent, least privilege, expiry, and revocation path.
17. `agent.mcp_resource_root_scope_review` - Review MCP resources, subscriptions, URI schemes, annotations, roots, authorization scope, and host-selected context inclusion.
18. `agent.mcp_server_capability_manifest_packet` - Snapshot an MCP server capability manifest across tools, resources, prompts, protocol version, capabilities, annotations, owners, and trust boundary evidence.
19. `agent.mcp_tool_catalog_permission_review` - Review MCP tools/list output, tool schemas, tool annotations, output schemas, error modes, user confirmation policy, access control, and audit logging.
20. `agent.mcp_tool_schema_contract_gate` - Gate MCP tools by input schema, structured output, annotations, side-effect class, idempotency, error shape, owner, examples, and test fixture evidence.
