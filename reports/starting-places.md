# Starting Places For CapabilityAction Research

Generated: `2026-06-09T15:20:00Z`

This report defines where the 5-day side-agent loop should start looking for
repeatable worker, cloud-function, Kubernetes, MCP, workflow, and LLM-skill
actions.

## Internal Starting Points

The suggested internal files `START-HERE-CLAUDE-CODE.md`, `products.js`,
`BACKEND-STACK.md`, `POSITIONING-AUDIT.md`, `HANDOFF.md`, and `CLAUDE-CODE.md`
were not found at the inspected workspace depth.

Use these current internal starting points instead:

- `docs/architecture/common-capability-actions-side-agent-prompt.md`
- `docs/architecture/teleon-task-decomposition.md`
- `common-capability-actions/GOAL.md`
- `common-capability-actions/catalog/capability-actions.jsonl`

## Highest-Yield External Starts

### 1. AWS Lambda And Serverless Processing

Start with AWS Lambda samples, SQS-triggered Lambda examples, scheduled
EventBridge Lambda examples, EventBridge docs, and AWS serverless processing
use cases.

Extract first:

- `source.webhook_event_verify`
- `worker.queue_claim_ack`
- `worker.retry_dlq`
- `context.source_freshness_check`
- `source.object_file_processor`
- `event.event_bus_router`

### 2. Google Cloud Functions And Cloud Run Jobs

Start with Google Cloud Functions samples, Cloud Run Jobs, and Cloud Run
runtime modes.

Extract first:

- HTTP functions
- storage/file processors
- parallel task jobs
- API polling jobs
- scheduled jobs

### 3. Azure Functions Triggers And Bindings

Start with Azure Functions triggers and bindings plus official sample
repositories.

Extract first:

- HTTP trigger
- timer trigger
- queue trigger
- blob trigger
- Service Bus trigger
- provider binding adapter

### 4. Kubernetes Jobs, CronJobs, And KEDA ScaledJobs

Start with Kubernetes Job/CronJob docs and KEDA ScaledJob docs.

Extract first:

- bounded batch job
- scheduled freshness check
- KEDA scaled queue worker
- retry/DLQ worker
- worker status poll

### 5. Knative Functions And Dapr Workflow

Start with Knative Functions for Kubernetes-native function ergonomics and Dapr
Workflow for durable workflow shapes.

Extract first:

- portable function adapter
- durable multi-step task
- approval pause/resume
- workflow receipts

### 6. DBOS And Trigger.dev

Start with DBOS queues/workflows and Trigger.dev background-job docs for modern
durable background jobs.

Extract first:

- background task enqueue
- queue concurrency control
- long-running AI task
- run status poll
- workflow receipt

### 7. MCP Registry

Start with the official MCP Registry and hosted registry.

Extract first:

- MCP server metadata fetch
- MCP server conformance check
- tool visibility policy check
- sandbox policy card
- tool invocation receipt

### 8. n8n Workflow Templates

Start with official n8n workflow and template docs before broader community
template crawls.

Extract first:

- lead enrichment
- CRM update
- support ticket summary
- invoice processing
- Slack alert routing
- RAG ingestion workflow

### 9. Schema-Bound Agent And Tool Ecosystems

Start with PydanticAI tools, BAML, Instructor, Semantic Kernel plugins,
LangGraph workflows/agents, Haystack ComponentTool, and Atomic Agents.

Extract first:

- structured extraction
- schema validation
- tool wrapper
- component-to-tool conversion
- agent workflow receipt
- eval writer

## Recommended Batch Order

1. AWS Lambda and AWS serverless processing patterns
2. Google Cloud Functions and Cloud Run Jobs
3. Azure Functions triggers and bindings
4. Kubernetes Jobs, CronJobs, and KEDA ScaledJobs
5. Knative Functions and Dapr Workflow
6. DBOS and Trigger.dev durable background jobs
7. MCP Registry and top MCP server metadata
8. n8n workflow templates
9. PydanticAI, BAML, Instructor, Semantic Kernel, LangGraph, Haystack, Atomic Agents
10. Document processing and RAG ingestion repos
11. Official free/limited LLM endpoint due diligence with aggressive quarantine

## Machine-Readable Map

See:

```text
sources/starting-places.json
```

## Operating Rule

Find repeatable work agents should call as stable capabilities instead of
re-solving with tokens.
