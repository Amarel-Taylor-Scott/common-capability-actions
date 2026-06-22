# Platform Engineering, Internal Developer Platforms, Golden Paths, Service Catalogs, Scorecards, And Developer Experience Worker Actions

Batch completed: `2026-06-10T01:19:27Z`

This slice adds platform-product intake, golden-path template cataloging,
scaffolder dry-run gates, service catalog quality, ownership reconciliation,
API surface mapping, TechDocs freshness, portal permission policies,
Kubernetes visibility packets, template action authorization, scorecard rules,
DevEx feedback, DORA metrics, delivery metric receipts, devcontainer metadata,
OpenAPI/AsyncAPI lint gates, self-service fulfillment, adoption tracking,
service maturity scorecards, repository ruleset compliance, and CODEOWNERS
review actions.

## Sources

- CNCF Platforms White Paper: https://tag-app-delivery.cncf.io/whitepapers/platforms/
- CNCF Platform Engineering Maturity Model: https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/
- Backstage Software Catalog: https://backstage.io/docs/features/software-catalog/
- Backstage Catalog Descriptor Format: https://backstage.io/docs/features/software-catalog/descriptor-format/
- Backstage Well-known Annotations: https://backstage.io/docs/features/software-catalog/well-known-annotations/
- Backstage Software Templates: https://backstage.io/docs/features/software-templates/
- Backstage TechDocs: https://backstage.io/docs/features/techdocs/
- Backstage Permission Framework: https://backstage.io/docs/permissions/overview/
- Backstage Kubernetes Plugin: https://backstage.io/docs/features/kubernetes/
- GitHub CODEOWNERS: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
- GitHub Rulesets: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
- GitHub Deployment Environments: https://docs.github.com/en/actions/deployment/targeting-different-environments/using-environments-for-deployment
- DORA Four Keys Project: https://github.com/dora-team/fourkeys
- Development Containers Specification: https://containers.dev/implementors/spec/
- OpenAPI Specification: https://spec.openapis.org/oas/latest.html
- AsyncAPI Specification: https://www.asyncapi.com/docs/reference/specification/latest
- OpenSSF Scorecard: https://github.com/ossf/scorecard
- Kubernetes Horizontal Pod Autoscaling: https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/
- Kubernetes Resource Management: https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
- OpenTelemetry Documentation: https://opentelemetry.io/docs/
- OpenSLO Specification: https://github.com/OpenSLO/OpenSLO
- SLSA Specification: https://slsa.dev/spec/v1.0/
- NIST Secure Software Development Framework: https://csrc.nist.gov/pubs/sp/800/218/final
- NIST SP 800-61 Rev. 2 Computer Security Incident Handling Guide: https://csrc.nist.gov/pubs/sp/800/61/r2/final
- OpenCost Documentation: https://opencost.io/docs/
- FinOps Framework: https://www.finops.org/framework/

## New Actions

- `platform.platform_product_intake_packet` (50/50): Capture platform product intake with user persona, capability request, value stream, adoption hypothesis, support model, funding, roadmap, and success metric evidence.
- `platform.golden_path_template_catalog_packet` (50/50): Register golden path templates with scenario, owner, skeleton repo, required inputs, generated components, docs, security controls, observability, cost, and adoption evidence.
- `platform.golden_path_scaffolder_dryrun_gate` (49/50): Gate scaffolder templates by dry-run output, parameters, steps, action IDs, generated files, catalog registration, repository rules, tests, and reviewer decision.
- `platform.service_catalog_entity_quality_packet` (49/50): Validate catalog entities by apiVersion, kind, metadata, owner, system, lifecycle, type, links, annotations, relations, docs, alerts, runtime, and status fields.
- `platform.catalog_ownership_orphan_reconcile` (49/50): Reconcile service ownership across catalog owner, CODEOWNERS, repository admins, on-call/team metadata, system relations, and orphan or stale ownership state.
- `platform.catalog_api_surface_packet` (48/50): Map catalog API entities with OpenAPI/AsyncAPI definitions, owner, lifecycle, system, consumers, producer, docs, contract version, and breaking-change evidence.
- `platform.techdocs_freshness_coverage_packet` (48/50): Assess docs coverage and freshness by entity, owner, docs source, build status, last modified date, missing runbook/API/onboarding pages, and reviewer decision.
- `platform.developer_portal_permission_policy_packet` (48/50): Review portal permission policies by plugin, resource, action, condition, user/group identity, template/action authorization, audit event, and decision.
- `platform.kubernetes_plugin_visibility_packet` (48/50): Prepare developer-facing Kubernetes visibility packets with entity mapping, cluster locator, workloads, pods, errors, HPA/resources, owner, environment, and access policy.
- `platform.template_action_authorization_gate` (49/50): Gate scaffolder actions by action ID, parameters, target repo/org, secrets use, permissions, side effects, dry-run output, audit events, and approver.
- `platform.platform_scorecard_rule_packet` (49/50): Define platform scorecard rules with target entity, rule source, evidence query, threshold, owner, exception workflow, remediation guidance, and review cadence.
- `platform.developer_experience_survey_packet` (47/50): Prepare DevEx feedback packets with survey/interview source, persona, friction category, cognitive load signal, capability request, sentiment, adoption blocker, and roadmap decision.
- `platform.dora_metrics_team_packet` (48/50): Prepare DORA metric packets with deployment frequency, lead time, change failure rate, restore time, data-source mapping, team/service scope, caveats, and anti-misuse notes.
- `platform.deployment_frequency_receipt` (47/50): Record deployment frequency by service, environment, deployment event, source commit, successful/failed status, window, data source, and release policy context.
- `platform.change_failure_rate_packet` (48/50): Compute change failure rate with deployment events, incident/rollback/hotfix linkage, failure definition, service scope, time window, denominator, and caveats.
- `platform.lead_time_for_changes_packet` (47/50): Measure lead time for changes from commit/merge to deployment with repository, branch/ruleset, environment, deployment event, time window, and excluded cases.
- `platform.mttr_recovery_metric_packet` (48/50): Prepare restore-time packets with incident start/end definition, detection time, recovery time, service scope, severity, rollback/hotfix event, and metric caveats.
- `platform.devcontainer_environment_packet` (48/50): Validate developer environment metadata with image, features, lifecycle scripts, customizations, forwarded ports, user, mounts, secrets boundary, and template binding.
- `platform.api_standards_openapi_lint_gate` (48/50): Gate HTTP API contracts by OpenAPI version, paths, operations, schemas, security, servers, tags, ownership, lifecycle, breaking change, and lint policy.
- `platform.event_api_asyncapi_lint_gate` (48/50): Gate event API contracts by AsyncAPI version, channels, operations, messages, schemas, bindings, servers, ownership, lifecycle, and compatibility policy.
- `platform.self_service_request_fulfillment_packet` (49/50): Track self-service requests from intake to fulfillment with requester, capability, template/action, approvals, generated resources, environment gates, SLA, and satisfaction signal.
- `platform.platform_capability_adoption_packet` (48/50): Measure platform capability adoption by entity, team, template, runtime, docs, usage events, cost/allocation context, feedback, active users, and abandonment signals.
- `platform.service_maturity_scorecard_packet` (49/50): Score service maturity across ownership, docs, SLOs, observability, deployment safety, provenance, runtime health, cost visibility, and exception/remediation state.
- `platform.repository_ruleset_compliance_packet` (49/50): Validate repository rulesets by branch/tag rule, required checks, pull request reviews, signed commits, workflows, bypass actors, enforcement status, and exception expiry.
- `platform.codeowners_ownership_review_packet` (48/50): Review CODEOWNERS coverage by path, team/user owner, branch protection linkage, stale owners, catalog owner mismatch, critical file coverage, and remediation decision.

## Highest-Fit Candidates

- `platform.golden_path_template_catalog_packet` - Golden Path Template Catalog Packet
- `platform.platform_product_intake_packet` - Platform Product Intake Packet
- `platform.catalog_ownership_orphan_reconcile` - Catalog Ownership Orphan Reconcile
- `platform.golden_path_scaffolder_dryrun_gate` - Golden Path Scaffolder Dry Run Gate
- `platform.platform_scorecard_rule_packet` - Platform Scorecard Rule Packet
- `platform.repository_ruleset_compliance_packet` - Repository Ruleset Compliance Packet
- `platform.self_service_request_fulfillment_packet` - Self Service Request Fulfillment Packet
- `platform.service_catalog_entity_quality_packet` - Service Catalog Entity Quality Packet
- `platform.service_maturity_scorecard_packet` - Service Maturity Scorecard Packet
- `platform.template_action_authorization_gate` - Template Action Authorization Gate
- `platform.api_standards_openapi_lint_gate` - API Standards OpenAPI Lint Gate
- `platform.catalog_api_surface_packet` - Catalog API Surface Packet

## Teleon Takeaways

- Platform engineering should be modeled as platform-product governance:
  intake, roadmaps, adoption, feedback, support, and user-value receipts.
- Golden paths are safe only when templates, permissions, dry-runs, generated
  resources, docs, ownership, controls, and runtime/cost evidence are recorded.
- Service catalogs become operational truth only when ownership, lifecycle,
  APIs, docs, runtime, SLOs, provenance, and cost metadata stay current.
- Developer metrics need caveats, source receipts, qualitative feedback, and
  anti-misuse boundaries before they influence platform priorities.

## Honest Gaps

- No package was installed and no Backstage, GitHub, DORA/Four Keys,
  devcontainer runtime, OpenAPI/AsyncAPI validator, Kubernetes, OpenTelemetry,
  OpenSLO, SLSA, NIST, OpenCost, FinOps, portal, repository, CI/CD system,
  cluster, cloud resource, paid API, secret, browser, container, or production
  platform system was executed or called by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local platform-engineering, service-catalog,
  golden-path, DevEx, or scorecard integration is configured or healthy.
