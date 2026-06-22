# Healthcare Admin Use Cases

- `function.http_webhook_ingest`: intake events from scheduling, claims, or
  ticketing systems.
- `k8s.browser_render_worker`: bounded public-page or portal-state capture
  where permitted.
- `k8s.human_approval_router`: human review before patient-impacting external
  actions.

No private health data should be collected by this side repo.
