# Networking, Service Mesh, API Gateway, DNS, Firewall, And Connectivity Worker Actions

Batch completed: `2026-06-09T20:21:01Z`

This slice catalogs Kubernetes Service/Ingress/Gateway/NetworkPolicy/DNS
evidence, Cilium policy linting, DNS record changes, ExternalDNS dry-runs, DNS
health failover, firewall/security group/NACL review, egress allowlist checks,
host/TLS route audits, load-balancer target health, connectivity probe
matrices, Istio route/resilience/egress/mTLS checks, mesh traffic split gates,
API gateway route/auth/rate-limit review, custom domain/TLS mapping, WAF
attachment checks, Envoy xDS drift snapshots, and DNS/TLS/HTTP trace packs.

## Sources

- Service: https://kubernetes.io/docs/concepts/services-networking/service/
- Ingress: https://kubernetes.io/docs/concepts/services-networking/ingress/
- Network Policies: https://kubernetes.io/docs/concepts/services-networking/network-policies/
- DNS for Services and Pods: https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/
- Gateway API: https://gateway-api.sigs.k8s.io/
- Istio Traffic Management: https://istio.io/latest/docs/concepts/traffic-management/
- Traffic Split: https://linkerd.io/2.18/features/traffic-split/
- Overview of Network Policy: https://docs.cilium.io/en/stable/security/policy/
- What is Amazon API Gateway?: https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html
- What is Amazon Route 53?: https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/Welcome.html
- Control traffic to your AWS resources using security groups: https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html
- Control subnet traffic with network access control lists: https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html
- Health checks for Application Load Balancer target groups: https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-health-checks.html
- What is AWS WAF?: https://docs.aws.amazon.com/waf/latest/developerguide/what-is-aws-waf.html
- VPC firewall rules: https://docs.cloud.google.com/firewall/docs/firewalls
- Azure network security groups overview: https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- Manage DNS records: https://developers.cloudflare.com/dns/manage-dns-records/how-to/create-dns-records/
- Kong Gateway: https://developer.konghq.com/gateway/
- Ingress-NGINX Controller: https://kubernetes.github.io/ingress-nginx/
- ExternalDNS: https://github.com/kubernetes-sigs/external-dns#readme
- CoreDNS manual: https://coredns.io/manual/toc/
- xDS configuration API overview: https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/operations/dynamic_configuration

## New Actions

- `network.k8s_service_endpoint_manifest` (50/50): Snapshot Kubernetes Services, selectors, ports, EndpointSlices, target readiness, traffic policy, owners, and manifest hashes.
- `network.k8s_ingress_rule_review` (50/50): Review Ingress hosts, paths, TLS secrets, backend services, annotations, controller class, owner, and policy exceptions before exposure.
- `network.gateway_api_route_binding_snapshot` (49/50): Snapshot GatewayClass, Gateway listeners, attached routes, hostnames, backendRefs, ReferenceGrants, conditions, and owners.
- `network.networkpolicy_coverage_check` (50/50): Check namespace and workload network isolation coverage, ingress/egress rules, selectors, default-deny gaps, and exception evidence.
- `network.cilium_policy_lint` (47/50): Lint Cilium network policy selectors, L3/L4/L7 rules, DNS rules, identities, namespace scope, and test fixtures before enforcement.
- `network.dns_record_change_plan` (50/50): Prepare DNS record changes with zone, name, type, value, TTL, current value, owner, health dependency, and rollback evidence.
- `network.external_dns_sync_dry_run` (49/50): Dry-run ExternalDNS desired records from Kubernetes resources with owner IDs, domain filters, provider scope, conflicts, and change plan.
- `network.dns_health_failover_receipt` (48/50): Record DNS health checks, endpoint status, routing policy, failover target, TTL, alarm state, and failover decision evidence.
- `network.firewall_rule_drift_review` (50/50): Compare firewall/security rule sets against baseline with priority, direction, source, destination, protocol, ports, logging, and owner evidence.
- `network.security_group_least_privilege_review` (49/50): Review security group ingress/egress rules, attached resources, CIDRs, ports, protocols, usage evidence, and least-privilege recommendations.
- `network.nacl_ordering_conflict_check` (47/50): Check ordered stateless subnet ACL rules for shadowing, conflicts, ephemeral port coverage, broad allows, deny gaps, and owner evidence.
- `network.egress_allowlist_policy_check` (50/50): Check workload egress destinations, DNS/FQDN objects, service entries, network policies, firewall rules, owners, and exceptions.
- `network.ingress_tls_host_route_audit` (49/50): Audit host/TLS route bindings across Ingress, Gateway, API gateway, load balancer, certificate, and DNS records.
- `network.load_balancer_health_target_snapshot` (48/50): Snapshot load balancer listeners, target groups, health checks, backend readiness, routing rules, WAF attachments, and owners.
- `network.connectivity_probe_matrix` (50/50): Probe or record source-to-destination DNS, TCP, TLS, HTTP, proxy, mesh, firewall, and route status into a matrix receipt.
- `mesh.istio_virtualservice_route_review` (49/50): Review Istio VirtualService hosts, gateways, matches, route weights, retries, timeouts, fault injection, and unreachable rules.
- `mesh.istio_destinationrule_resilience_check` (48/50): Check DestinationRule load balancing, subsets, outlier detection, circuit breaking, TLS mode, and workload label coverage.
- `mesh.istio_serviceentry_egress_review` (49/50): Review Istio ServiceEntry hosts, ports, protocols, resolution, TLS origination, owners, egress gateway use, and allowlist evidence.
- `mesh.mtls_policy_consistency_check` (50/50): Check mesh mTLS modes, peer/auth policies, workload identities, namespace scope, gateway TLS, and plaintext exceptions.
- `mesh.traffic_split_canary_gate` (50/50): Gate traffic split changes with baseline/canary weights, SLO, error rate, latency, route ownership, rollback, and mesh policy evidence.
- `gateway.api_gateway_route_auth_rate_limit_review` (50/50): Review API gateway routes, methods, upstreams, auth, authorization, rate limits, CORS, logging, WAF, and owner evidence.
- `gateway.custom_domain_tls_mapping_snapshot` (48/50): Snapshot API gateway custom domains, base paths, routes, certificates, DNS records, stages, and ownership evidence.
- `gateway.waf_attachment_policy_check` (49/50): Check WAF/web ACL attachment, rule groups, managed rules, exclusions, logging, sampled requests, owner, and API/load-balancer scope.
- `gateway.envoy_xds_config_drift_snapshot` (47/50): Snapshot Envoy listeners, routes, clusters, endpoints, runtime layers, versions, control-plane source, and rejected config evidence.
- `connectivity.dns_tls_http_trace_pack` (49/50): Capture approved DNS lookup, route, TCP, TLS, HTTP status, redirects, headers policy, and timing evidence for endpoint diagnosis.

## Highest-Fit Candidates

- `gateway.api_gateway_route_auth_rate_limit_review` - API Gateway Route Auth Rate Limit Review
- `mesh.mtls_policy_consistency_check` - mTLS Policy Consistency Check
- `mesh.traffic_split_canary_gate` - Mesh Traffic Split Canary Gate
- `network.connectivity_probe_matrix` - Connectivity Probe Matrix
- `network.dns_record_change_plan` - DNS Record Change Plan
- `network.egress_allowlist_policy_check` - Egress Allowlist Policy Check
- `network.firewall_rule_drift_review` - Firewall Rule Drift Review
- `network.k8s_ingress_rule_review` - K8s Ingress Rule Review
- `network.k8s_service_endpoint_manifest` - K8s Service Endpoint Manifest
- `network.networkpolicy_coverage_check` - NetworkPolicy Coverage Check
- `connectivity.dns_tls_http_trace_pack` - DNS TLS HTTP Trace Pack
- `gateway.waf_attachment_policy_check` - WAF Attachment Policy Check

## Teleon Takeaways

- Network changes should be evidence-first because route, DNS, TLS, firewall,
  mesh, and gateway layers interact in ways prompts cannot safely infer.
- Public endpoint exposure needs host ownership, TLS, backend health, auth,
  WAF, route, owner, and rollback receipts.
- DNS and ExternalDNS changes should be dry-run and owner-scoped before any
  hosted-zone mutation.
- Firewalls, security groups, NACLs, NetworkPolicies, and Cilium policies need
  baseline diffs, selector/ordering analysis, least-privilege review, and
  owner approval for broadening or destructive changes.
- Mesh traffic shifts and egress policies should be gated by route analysis,
  SLOs, mTLS identity, TLS mode, rollback, and allowlist evidence.

## Honest Gaps

- No cloud provider, DNS provider, Kubernetes cluster, Gateway API controller,
  ingress controller, service mesh, API gateway, firewall, WAF, load balancer,
  proxy, paid API, browser, container, or runtime was called.
- No DNS record, route, ingress, gateway, firewall, security group, NACL,
  NetworkPolicy, mesh policy, API route, WAF attachment, load-balancer target,
  or endpoint was created, changed, probed, deleted, or exposed.
- Official public docs were used as source context for candidate capability
  design, not as proof that any specific network is reachable, secure, or
  correctly configured.
