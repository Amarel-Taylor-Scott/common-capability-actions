#!/usr/bin/env python3
"""Append Batch 19 networking, service mesh, gateway, DNS, and firewall actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T20:21:01Z"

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
    ("kubernetes.service", "Service", "https://kubernetes.io/docs/concepts/services-networking/service/", "Kubernetes", "Official Kubernetes Service documentation for Service types, selectors, endpoints, discovery, ports, and traffic routing."),
    ("kubernetes.ingress", "Ingress", "https://kubernetes.io/docs/concepts/services-networking/ingress/", "Kubernetes", "Official Kubernetes Ingress documentation for HTTP routing, hosts, paths, TLS, and ingress controllers."),
    ("kubernetes.network_policies", "Network Policies", "https://kubernetes.io/docs/concepts/services-networking/network-policies/", "Kubernetes", "Official Kubernetes NetworkPolicy documentation for pod ingress/egress isolation and selectors."),
    ("kubernetes.dns_services_pods", "DNS for Services and Pods", "https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/", "Kubernetes", "Official Kubernetes DNS documentation for Service and Pod DNS names."),
    ("gateway_api.docs", "Gateway API", "https://gateway-api.sigs.k8s.io/", "Kubernetes SIG Network", "Official Gateway API documentation for GatewayClass, Gateway, HTTPRoute, TCPRoute, listeners, and route binding."),
    ("istio.traffic_management", "Istio Traffic Management", "https://istio.io/latest/docs/concepts/traffic-management/", "Istio", "Official Istio traffic management concepts for virtual services, destination rules, gateways, service entries, retries, timeouts, circuit breakers, and traffic shifting."),
    ("linkerd.traffic_split", "Traffic Split", "https://linkerd.io/2.18/features/traffic-split/", "Linkerd", "Official Linkerd traffic split documentation for canary and blue/green traffic routing."),
    ("cilium.network_policy", "Overview of Network Policy", "https://docs.cilium.io/en/stable/security/policy/", "Cilium", "Official Cilium network policy documentation for identity-aware L3/L4/L7 policy."),
    ("aws.apigateway_overview", "What is Amazon API Gateway?", "https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html", "AWS", "Official Amazon API Gateway documentation for REST, HTTP, WebSocket APIs, traffic management, auth, monitoring, canaries, custom domains, and WAF integration."),
    ("aws.route53_overview", "What is Amazon Route 53?", "https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/Welcome.html", "AWS", "Official Route 53 documentation for DNS routing, health checks, resolver, DNS firewall, traffic flow, and profiles."),
    ("aws.security_groups", "Control traffic to your AWS resources using security groups", "https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html", "AWS", "Official AWS VPC security group documentation for inbound/outbound rules, protocols, ports, and sources/destinations."),
    ("aws.network_acls", "Control subnet traffic with network access control lists", "https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html", "AWS", "Official AWS VPC network ACL documentation for ordered subnet-level stateless allow/deny rules."),
    ("aws.elb_target_health", "Health checks for Application Load Balancer target groups", "https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-health-checks.html", "AWS", "Official AWS ALB target group health-check documentation."),
    ("aws.waf_overview", "What is AWS WAF?", "https://docs.aws.amazon.com/waf/latest/developerguide/what-is-aws-waf.html", "AWS", "Official AWS WAF documentation for web ACLs, rules, rule groups, managed rules, and protections."),
    ("google.firewalls", "VPC firewall rules", "https://docs.cloud.google.com/firewall/docs/firewalls", "Google Cloud", "Official Google Cloud firewall documentation for VPC firewall rules, policy evaluation, logging, least privilege, address groups, FQDN objects, and hierarchy."),
    ("azure.network_security_groups", "Azure network security groups overview", "https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview", "Microsoft", "Official Azure NSG documentation for security rules, priorities, sources, destinations, ports, protocols, and flow evaluation."),
    ("cloudflare.dns_records", "Manage DNS records", "https://developers.cloudflare.com/dns/manage-dns-records/how-to/create-dns-records/", "Cloudflare", "Official Cloudflare DNS documentation for creating, editing, and managing DNS records."),
    ("kong.gateway", "Kong Gateway", "https://developer.konghq.com/gateway/", "Kong", "Official Kong Gateway documentation for API gateway services, routes, plugins, and traffic control."),
    ("ingress_nginx.docs", "Ingress-NGINX Controller", "https://kubernetes.github.io/ingress-nginx/", "Kubernetes ingress-nginx", "Official ingress-nginx controller documentation for Kubernetes Ingress, configuration, TLS, canary deployments, annotations, and retirement context."),
    ("external_dns.readme", "ExternalDNS", "https://github.com/kubernetes-sigs/external-dns#readme", "Kubernetes SIGs", "ExternalDNS project README for synchronizing Kubernetes Services and Ingresses with external DNS providers."),
    ("coredns.manual", "CoreDNS manual", "https://coredns.io/manual/toc/", "CoreDNS", "Official CoreDNS manual for DNS server plugins and service discovery."),
    ("envoy.xds", "xDS configuration API overview", "https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/operations/dynamic_configuration", "Envoy", "Official Envoy xDS dynamic configuration overview for listeners, routes, clusters, endpoints, and runtime config."),
]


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


URLS = {sid: url for sid, _, url, _, _ in SOURCES}
K8S_NET = [URLS["kubernetes.service"], URLS["kubernetes.ingress"], URLS["kubernetes.network_policies"], URLS["kubernetes.dns_services_pods"], URLS["gateway_api.docs"]]
DNS = [URLS["aws.route53_overview"], URLS["cloudflare.dns_records"], URLS["external_dns.readme"], URLS["coredns.manual"], URLS["kubernetes.dns_services_pods"]]
MESH = [URLS["istio.traffic_management"], URLS["linkerd.traffic_split"], URLS["cilium.network_policy"], URLS["envoy.xds"]]
GATEWAY = [URLS["aws.apigateway_overview"], URLS["kong.gateway"], URLS["gateway_api.docs"], URLS["aws.waf_overview"]]
FIREWALL = [URLS["aws.security_groups"], URLS["aws.network_acls"], URLS["google.firewalls"], URLS["azure.network_security_groups"], URLS["kubernetes.network_policies"]]
INGRESS = [URLS["kubernetes.ingress"], URLS["ingress_nginx.docs"], URLS["gateway_api.docs"], URLS["aws.elb_target_health"]]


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
    retry: str = "retry_read_only_evidence_collection_with_same_request_id",
    dlq: str = "dead_letter_missing_source_owner_policy_or_manifest",
    implementations: list[str] | None = None,
    notes: str = "",
) -> dict[str, object]:
    return {
        "action_id": action_id,
        "display_name": display_name,
        "category": category,
        "one_liner": one_liner,
        "common_current_implementations": implementations or ["cloud_function", "queue_worker", "k8s_job"],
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


ACTIONS = [
    action(
        "network.k8s_service_endpoint_manifest",
        "K8s Service Endpoint Manifest",
        "context_freshness",
        "Snapshot Kubernetes Services, selectors, ports, EndpointSlices, target readiness, traffic policy, owners, and manifest hashes.",
        "Agents need service-to-endpoint evidence before debugging routing, changing traffic, or publishing endpoints.",
        ["cron_worker", "k8s_job", "local_function", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["service_recorded", "selector_recorded", "endpoint_count_recorded", "port_mapping_recorded", "manifest_hash_present"],
        ["expose_service_without_owner", "ignore_unready_endpoints", "publish_private_endpoint_details"],
        ["cluster", "namespace", "service", "endpoint_count", "ready_count", "port_count", "manifest_hash"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        50,
        K8S_NET,
        "collect_service_selector_ports_endpointslices_and_readiness_state",
        "route_missing_owner_or_zero_ready_endpoints_to_network_review",
        "cluster + namespace + service + snapshot_window",
    ),
    action(
        "network.k8s_ingress_rule_review",
        "K8s Ingress Rule Review",
        "security_compliance",
        "Review Ingress hosts, paths, TLS secrets, backend services, annotations, controller class, owner, and policy exceptions before exposure.",
        "Agents need ingress evidence before exposing public HTTP routes or changing TLS/host mappings.",
        ["k8s_job", "local_function", "cloud_function", "human_review"],
        ["CLI", "MCP tool", "HTTP API", "dashboard action"],
        ["host_recorded", "path_rules_recorded", "tls_secret_recorded", "backend_service_recorded", "controller_recorded"],
        ["expose_unapproved_host", "use_unowned_tls_secret", "ignore_annotation_risk"],
        ["cluster", "namespace", "ingress", "host_count", "path_count", "tls_status", "decision"],
        ["OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub"],
        50,
        INGRESS,
        "parse_ingress_rules_tls_backend_and_controller_annotations_against_policy",
        "route_public_or_annotation_risky_ingress_to_human_review",
        "cluster + namespace + ingress + manifest_hash + policy_version",
    ),
    action(
        "network.gateway_api_route_binding_snapshot",
        "Gateway API Route Binding Snapshot",
        "context_freshness",
        "Snapshot GatewayClass, Gateway listeners, attached routes, hostnames, backendRefs, ReferenceGrants, conditions, and owners.",
        "Agents need Gateway API binding truth before changing traffic or debugging route attachment.",
        ["cron_worker", "k8s_job", "local_function", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["gateway_recorded", "listener_recorded", "route_count_recorded", "backend_ref_recorded", "conditions_recorded"],
        ["attach_cross_namespace_route_without_grant", "ignore_rejected_route_condition", "publish_private_listener"],
        ["cluster", "gateway", "listener_count", "route_count", "backend_count", "rejected_count", "manifest_hash"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        49,
        [URLS["gateway_api.docs"], URLS["kubernetes.service"], URLS["kubernetes.ingress"]],
        "collect_gateway_listeners_routes_backends_conditions_and_reference_grants",
        "route_rejected_or_cross_namespace_bindings_to_network_review",
        "cluster + namespace + gateway + snapshot_window",
    ),
    action(
        "network.networkpolicy_coverage_check",
        "NetworkPolicy Coverage Check",
        "security_compliance",
        "Check namespace and workload network isolation coverage, ingress/egress rules, selectors, default-deny gaps, and exception evidence.",
        "Agents need policy coverage receipts before claiming pod-level isolation.",
        ["k8s_job", "cron_worker", "local_function", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["namespace_recorded", "workload_count_recorded", "policy_count_recorded", "default_deny_status_recorded", "gap_count_recorded"],
        ["claim_isolation_without_policy", "ignore_egress_gap", "delete_policy_without_review"],
        ["cluster", "namespace", "workload_count", "policy_count", "default_deny_status", "gap_count", "manifest_hash"],
        ["OpenHardeningHub", "OpenVerificationHub", "OpenReceiptHub", "OpenStateHub"],
        50,
        [URLS["kubernetes.network_policies"], URLS["cilium.network_policy"]],
        "join_workloads_namespaces_selectors_and_networkpolicy_rules_into_coverage_manifest",
        "route_unisolated_or_unowned_sensitive_namespaces_to_security_review",
        "cluster + namespace + policy_version + snapshot_window",
    ),
    action(
        "network.cilium_policy_lint",
        "Cilium Policy Lint",
        "data_validation",
        "Lint Cilium network policy selectors, L3/L4/L7 rules, DNS rules, identities, namespace scope, and test fixtures before enforcement.",
        "Agents need Cilium-specific linting before applying identity-aware network controls.",
        ["local_job", "k8s_job", "cloud_function", "human_review"],
        ["CLI", "MCP tool", "HTTP API", "dashboard action"],
        ["policy_hash_present", "selector_validated", "l7_rules_recorded", "dns_rules_recorded", "fixture_status_recorded"],
        ["enforce_unvalidated_policy", "block_kube_system_without_review", "ignore_selector_mismatch"],
        ["policy_hash", "namespace", "selector_count", "l7_rule_count", "fixture_count", "violation_count", "decision"],
        ["OpenHarnessHub", "OpenVerificationHub", "OpenReceiptHub", "OpenHardeningHub"],
        47,
        [URLS["cilium.network_policy"], URLS["kubernetes.network_policies"]],
        "validate_cilium_policy_selectors_l7_dns_and_fixture_manifest",
        "route_high_blast_radius_or_invalid_policy_to_network_review",
        "cluster + namespace + policy_hash + engine_version",
    ),
    action(
        "network.dns_record_change_plan",
        "DNS Record Change Plan",
        "human_approval_review",
        "Prepare DNS record changes with zone, name, type, value, TTL, current value, owner, health dependency, and rollback evidence.",
        "Agents need DNS change plans before altering production resolution.",
        ["queue_worker", "cloud_function", "local_function", "human_review"],
        ["dashboard action", "MCP tool", "HTTP API", "CLI"],
        ["zone_recorded", "current_record_recorded", "proposed_record_recorded", "ttl_recorded", "rollback_plan_present"],
        ["change_unapproved_zone", "omit_current_value", "skip_rollback_plan"],
        ["zone_hash", "record_name_hash", "record_type", "ttl", "current_hash", "proposed_hash", "decision"],
        ["OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub"],
        50,
        DNS,
        "compare_current_and_proposed_dns_records_with_owner_and_health_context",
        "route_public_or_low_ttl_dns_changes_to_human_review",
        "zone_hash + record_name_hash + proposed_hash + change_window",
    ),
    action(
        "network.external_dns_sync_dry_run",
        "ExternalDNS Sync Dry Run",
        "workflow_orchestration",
        "Dry-run ExternalDNS desired records from Kubernetes resources with owner IDs, domain filters, provider scope, conflicts, and change plan.",
        "Agents need DNS sync evidence before allowing controllers to mutate hosted zones.",
        ["k8s_job", "local_job", "cloud_function", "human_review"],
        ["CLI", "MCP tool", "HTTP API", "dashboard action"],
        ["source_resources_recorded", "domain_filter_recorded", "owner_id_recorded", "planned_changes_recorded", "conflict_count_recorded"],
        ["sync_without_txt_owner_id", "modify_unfiltered_zone", "apply_without_dry_run"],
        ["cluster", "provider", "domain_filter", "owner_id_hash", "planned_change_count", "conflict_count", "decision"],
        ["OpenHarnessHub", "OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub"],
        49,
        [URLS["external_dns.readme"], URLS["aws.route53_overview"], URLS["cloudflare.dns_records"], URLS["kubernetes.ingress"]],
        "compute_externaldns_desired_records_and_provider_diff_without_apply",
        "hold_sync_when_owner_id_domain_filter_or_conflicts_are_missing",
        "cluster + provider + domain_filter + dry_run_window",
    ),
    action(
        "network.dns_health_failover_receipt",
        "DNS Health Failover Receipt",
        "devops_sre",
        "Record DNS health checks, endpoint status, routing policy, failover target, TTL, alarm state, and failover decision evidence.",
        "Agents need DNS-health receipts before failing traffic over or declaring a region unhealthy.",
        ["cloud_function", "cron_worker", "durable_workflow", "human_review"],
        ["schedule", "event trigger", "MCP tool", "dashboard action"],
        ["health_check_recorded", "routing_policy_recorded", "endpoint_status_recorded", "ttl_recorded", "decision_recorded"],
        ["failover_without_health_evidence", "ignore_ttl_propagation", "switch_to_unverified_target"],
        ["record_hash", "routing_policy", "endpoint_status", "failover_target_hash", "ttl", "alarm_state", "decision"],
        ["OpenReceiptHub", "OpenHardeningHub", "OpenReviewHub", "OpenVerificationHub"],
        48,
        [URLS["aws.route53_overview"], URLS["cloudflare.dns_records"]],
        "join_dns_health_checks_routing_policy_and_endpoint_status_into_decision",
        "route_manual_failover_when_health_or_target_evidence_is_missing",
        "record_hash + failover_target_hash + health_window",
    ),
    action(
        "network.firewall_rule_drift_review",
        "Firewall Rule Drift Review",
        "security_compliance",
        "Compare firewall/security rule sets against baseline with priority, direction, source, destination, protocol, ports, logging, and owner evidence.",
        "Agents need drift packets before widening or remediating network access.",
        ["cloud_function", "k8s_job", "queue_worker", "human_review"],
        ["event trigger", "MCP tool", "HTTP API", "dashboard action"],
        ["baseline_hash_present", "current_hash_present", "rule_diff_recorded", "owner_recorded", "decision_recorded"],
        ["auto_open_firewall_without_review", "ignore_logging_disabled", "hide_broad_cidr_change"],
        ["provider", "scope_hash", "baseline_hash", "current_hash", "broadening_count", "logging_gap_count", "decision"],
        ["OpenReconciliationHub", "OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub"],
        50,
        FIREWALL,
        "diff_current_firewall_rules_against_baseline_and_policy",
        "route_broadening_logging_gap_or_unknown_owner_to_security_review",
        "provider + firewall_scope_hash + baseline_hash + current_hash",
    ),
    action(
        "network.security_group_least_privilege_review",
        "Security Group Least Privilege Review",
        "security_compliance",
        "Review security group ingress/egress rules, attached resources, CIDRs, ports, protocols, usage evidence, and least-privilege recommendations.",
        "Agents need proposal-first security-group reviews before opening or closing cloud connectivity.",
        ["cloud_function", "k8s_job", "queue_worker", "human_review"],
        ["dashboard action", "MCP tool", "HTTP API", "event trigger"],
        ["security_group_recorded", "attached_resource_count_recorded", "rule_count_recorded", "broad_cidr_count_recorded", "decision_recorded"],
        ["remove_live_rule_without_traffic_evidence", "open_0_0_0_0_without_approval", "ignore_attached_resources"],
        ["security_group_hash", "resource_count", "rule_count", "broad_cidr_count", "unused_rule_count", "recommendation_hash", "decision"],
        ["OpenOptimizationHub", "OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub"],
        49,
        [URLS["aws.security_groups"], URLS["google.firewalls"], URLS["azure.network_security_groups"]],
        "join_security_group_rules_attached_resources_usage_and_policy_context",
        "route_public_or_destructive_rule_changes_to_human_review",
        "provider + security_group_hash + review_window",
    ),
    action(
        "network.nacl_ordering_conflict_check",
        "NACL Ordering Conflict Check",
        "security_compliance",
        "Check ordered stateless subnet ACL rules for shadowing, conflicts, ephemeral port coverage, broad allows, deny gaps, and owner evidence.",
        "Agents need ordered-rule analysis before changing subnet-level stateless controls.",
        ["cloud_function", "local_function", "queue_worker", "human_review"],
        ["MCP tool", "HTTP API", "CLI", "dashboard action"],
        ["acl_recorded", "ordered_rules_recorded", "shadowed_rule_count_recorded", "conflict_count_recorded", "decision_recorded"],
        ["reorder_acl_without_review", "ignore_ephemeral_ports", "hide_shadowed_rules"],
        ["acl_hash", "subnet_count", "rule_count", "shadowed_count", "conflict_count", "ephemeral_gap_count", "decision"],
        ["OpenVerificationHub", "OpenReviewHub", "OpenReceiptHub", "OpenHardeningHub"],
        47,
        [URLS["aws.network_acls"], URLS["azure.network_security_groups"], URLS["google.firewalls"]],
        "analyze_ordered_network_acl_rules_for_shadowing_conflicts_and_ephemeral_gaps",
        "route_ordering_or_broad_allow_changes_to_network_review",
        "provider + acl_hash + subnet_scope_hash",
    ),
    action(
        "network.egress_allowlist_policy_check",
        "Egress Allowlist Policy Check",
        "security_compliance",
        "Check workload egress destinations, DNS/FQDN objects, service entries, network policies, firewall rules, owners, and exceptions.",
        "Agents need egress allowlist evidence before permitting outbound traffic or external API access.",
        ["k8s_job", "cloud_function", "local_function", "human_review"],
        ["MCP tool", "HTTP API", "CLI", "dashboard action"],
        ["workload_recorded", "destination_recorded", "policy_source_recorded", "exception_status_recorded", "decision_recorded"],
        ["allow_unbounded_egress", "ignore_dns_wildcards", "bypass_proxy_or_gateway_policy"],
        ["workload_hash", "destination_hash", "policy_source", "exception_status", "wildcard_count", "owner_route", "decision"],
        ["OpenHardeningHub", "OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub"],
        50,
        [URLS["istio.traffic_management"], URLS["kubernetes.network_policies"], URLS["google.firewalls"], URLS["aws.route53_overview"]],
        "compare_requested_egress_destination_to_network_mesh_dns_and_firewall_policy",
        "deny_or_review_unknown_wildcard_or_unowned_egress",
        "workload_hash + destination_hash + egress_policy_version",
    ),
    action(
        "network.ingress_tls_host_route_audit",
        "Ingress TLS Host Route Audit",
        "security_compliance",
        "Audit host/TLS route bindings across Ingress, Gateway, API gateway, load balancer, certificate, and DNS records.",
        "Agents need host-to-route-to-certificate evidence before changing public endpoints.",
        ["k8s_job", "cron_worker", "cloud_function", "local_job"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["host_recorded", "route_recorded", "certificate_status_recorded", "dns_record_recorded", "mismatch_count_recorded"],
        ["publish_host_without_tls_check", "ignore_dns_route_mismatch", "skip_certificate_owner"],
        ["host_hash", "route_count", "certificate_status", "dns_status", "mismatch_count", "owner_gap_count", "manifest_hash"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenHardeningHub", "OpenContextHub"],
        49,
        INGRESS + DNS + GATEWAY,
        "join_host_routes_tls_certificate_and_dns_records_into_audit_manifest",
        "route_mismatched_tls_dns_or_route_bindings_to_network_review",
        "host_hash + route_scope + snapshot_window",
    ),
    action(
        "network.load_balancer_health_target_snapshot",
        "Load Balancer Health Target Snapshot",
        "context_freshness",
        "Snapshot load balancer listeners, target groups, health checks, backend readiness, routing rules, WAF attachments, and owners.",
        "Agents need load-balancer health evidence before traffic shifts, failovers, or exposure changes.",
        ["cron_worker", "cloud_function", "k8s_job", "local_function"],
        ["schedule", "MCP tool", "HTTP API", "CLI"],
        ["listener_recorded", "target_group_recorded", "health_check_recorded", "healthy_count_recorded", "manifest_hash_present"],
        ["shift_traffic_to_unhealthy_targets", "ignore_waf_detachment", "publish_private_target_details"],
        ["load_balancer_hash", "listener_count", "target_group_count", "healthy_count", "unhealthy_count", "waf_status", "manifest_hash"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"],
        48,
        [URLS["aws.elb_target_health"], URLS["aws.waf_overview"], URLS["kubernetes.service"]],
        "collect_load_balancer_listeners_targets_health_checks_routes_and_waf_status",
        "route_zero_healthy_or_unowned_targets_to_network_review",
        "provider + load_balancer_hash + snapshot_window",
    ),
    action(
        "network.connectivity_probe_matrix",
        "Connectivity Probe Matrix",
        "benchmark_eval_harness",
        "Probe or record source-to-destination DNS, TCP, TLS, HTTP, proxy, mesh, firewall, and route status into a matrix receipt.",
        "Agents need reproducible connectivity evidence before diagnosing or changing network policies.",
        ["local_job", "k8s_job", "cloud_function", "queue_worker"],
        ["CLI", "MCP tool", "HTTP API", "schedule"],
        ["source_recorded", "destination_recorded", "probe_types_recorded", "result_matrix_present", "timestamp_recorded"],
        ["probe_private_targets_without_approval", "ignore_tls_or_dns_failure", "claim_connectivity_from_single_source"],
        ["source_hash", "destination_hash", "probe_count", "dns_status", "tcp_status", "tls_status", "http_status"],
        ["OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        50,
        K8S_NET + MESH + FIREWALL,
        "execute_or_ingest_approved_connectivity_probes_and_hash_result_matrix",
        "route_private_or_failing_probe_sets_to_network_review",
        "source_hash + destination_hash + probe_profile + window",
    ),
    action(
        "mesh.istio_virtualservice_route_review",
        "Istio VirtualService Route Review",
        "workflow_orchestration",
        "Review Istio VirtualService hosts, gateways, matches, route weights, retries, timeouts, fault injection, and unreachable rules.",
        "Agents need mesh route evidence before changing service-to-service traffic.",
        ["k8s_job", "local_function", "cloud_function", "human_review"],
        ["CLI", "MCP tool", "HTTP API", "dashboard action"],
        ["host_recorded", "gateway_recorded", "route_weight_recorded", "timeout_retry_recorded", "analysis_status_recorded"],
        ["shift_mesh_traffic_without_analysis", "ignore_unreachable_route", "inject_fault_without_approval"],
        ["cluster", "namespace", "virtual_service", "host_count", "route_count", "analysis_issue_count", "decision"],
        ["OpenReviewHub", "OpenVerificationHub", "OpenReceiptHub", "OpenOptimizationHub"],
        49,
        [URLS["istio.traffic_management"], URLS["envoy.xds"]],
        "parse_virtualservice_routes_and_run_static_analysis_against_mesh_policy",
        "route_fault_injection_or_traffic_shift_changes_to_review",
        "cluster + namespace + virtualservice + manifest_hash",
    ),
    action(
        "mesh.istio_destinationrule_resilience_check",
        "Istio DestinationRule Resilience Check",
        "devops_sre",
        "Check DestinationRule load balancing, subsets, outlier detection, circuit breaking, TLS mode, and workload label coverage.",
        "Agents need resilience evidence before modifying mesh client behavior.",
        ["k8s_job", "local_function", "cloud_function", "cron_worker"],
        ["CLI", "MCP tool", "HTTP API", "schedule"],
        ["destination_recorded", "subset_count_recorded", "load_balancer_recorded", "outlier_detection_recorded", "tls_mode_recorded"],
        ["disable_tls_without_review", "remove_circuit_breaker_without_slo_check", "route_to_missing_subset"],
        ["cluster", "namespace", "destination_rule", "subset_count", "tls_mode", "outlier_detection_status", "decision"],
        ["OpenVerificationHub", "OpenHardeningHub", "OpenReceiptHub", "OpenOptimizationHub"],
        48,
        [URLS["istio.traffic_management"], URLS["envoy.xds"]],
        "evaluate_destinationrule_subsets_tls_resilience_and_label_coverage",
        "route_missing_subset_or_tls_downgrade_to_mesh_review",
        "cluster + namespace + destinationrule + manifest_hash",
    ),
    action(
        "mesh.istio_serviceentry_egress_review",
        "Istio ServiceEntry Egress Review",
        "security_compliance",
        "Review Istio ServiceEntry hosts, ports, protocols, resolution, TLS origination, owners, egress gateway use, and allowlist evidence.",
        "Agents need egress ServiceEntry receipts before allowing external services through the mesh.",
        ["k8s_job", "cloud_function", "local_function", "human_review"],
        ["CLI", "MCP tool", "HTTP API", "dashboard action"],
        ["host_recorded", "port_protocol_recorded", "resolution_recorded", "tls_status_recorded", "owner_recorded"],
        ["allow_wildcard_external_host_without_review", "bypass_egress_gateway_policy", "ignore_tls_origination"],
        ["cluster", "namespace", "service_entry", "host_count", "wildcard_count", "egress_gateway_status", "decision"],
        ["OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub"],
        49,
        [URLS["istio.traffic_management"], URLS["kubernetes.network_policies"]],
        "compare_serviceentry_external_hosts_ports_and_tls_to_egress_policy",
        "deny_or_review_wildcard_or_unowned_mesh_egress",
        "cluster + namespace + serviceentry + egress_policy_version",
    ),
    action(
        "mesh.mtls_policy_consistency_check",
        "mTLS Policy Consistency Check",
        "security_compliance",
        "Check mesh mTLS modes, peer/auth policies, workload identities, namespace scope, gateway TLS, and plaintext exceptions.",
        "Agents need mTLS consistency evidence before approving service-to-service authorization.",
        ["k8s_job", "cron_worker", "local_function", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["namespace_recorded", "workload_count_recorded", "mtls_mode_recorded", "plaintext_exception_count_recorded", "decision_recorded"],
        ["claim_mtls_enabled_without_policy", "ignore_plaintext_exception", "downgrade_tls_without_review"],
        ["mesh", "namespace", "workload_count", "strict_count", "permissive_count", "plaintext_exception_count", "decision"],
        ["OpenHardeningHub", "OpenVerificationHub", "OpenReceiptHub", "OpenStateHub"],
        50,
        [URLS["istio.traffic_management"], URLS["kubernetes.service"], URLS["envoy.xds"]],
        "join_mesh_security_policy_workload_identity_and_tls_state",
        "route_plaintext_or_unknown_identity_paths_to_security_review",
        "mesh + namespace + policy_version + snapshot_window",
    ),
    action(
        "mesh.traffic_split_canary_gate",
        "Mesh Traffic Split Canary Gate",
        "benchmark_eval_harness",
        "Gate traffic split changes with baseline/canary weights, SLO, error rate, latency, route ownership, rollback, and mesh policy evidence.",
        "Agents need canary traffic gates before shifting mesh traffic.",
        ["durable_workflow", "k8s_job", "cloud_function", "human_review"],
        ["event trigger", "MCP tool", "HTTP API", "dashboard action"],
        ["baseline_recorded", "canary_recorded", "weight_change_recorded", "slo_status_checked", "rollback_plan_present"],
        ["shift_traffic_without_slo_check", "ignore_rollback_plan", "set_unbounded_canary_weight"],
        ["service", "baseline_weight", "canary_weight", "slo_status", "error_rate_delta", "rollback_status", "decision"],
        ["OpenHarnessHub", "OpenReviewHub", "OpenReceiptHub", "OpenOptimizationHub"],
        50,
        [URLS["linkerd.traffic_split"], URLS["istio.traffic_management"], URLS["gateway_api.docs"]],
        "evaluate_traffic_split_change_against_slo_health_and_rollback_policy",
        "hold_split_change_when_health_or_owner_evidence_is_missing",
        "service + traffic_split_hash + policy_version + window",
    ),
    action(
        "gateway.api_gateway_route_auth_rate_limit_review",
        "API Gateway Route Auth Rate Limit Review",
        "api_connector",
        "Review API gateway routes, methods, upstreams, auth, authorization, rate limits, CORS, logging, WAF, and owner evidence.",
        "Agents need route policy evidence before exposing or changing APIs.",
        ["cloud_function", "queue_worker", "local_function", "human_review"],
        ["MCP tool", "HTTP API", "CLI", "dashboard action"],
        ["route_recorded", "method_recorded", "auth_policy_recorded", "rate_limit_recorded", "logging_status_recorded"],
        ["publish_unauthenticated_sensitive_route", "remove_rate_limit_without_review", "disable_api_logging"],
        ["gateway", "route_hash", "method_count", "auth_status", "rate_limit_status", "waf_status", "decision"],
        ["OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub", "OpenEndpointHub"],
        50,
        GATEWAY,
        "parse_gateway_routes_methods_upstreams_auth_limits_and_waf_policy",
        "route_public_or_auth_gap_api_changes_to_security_review",
        "gateway + route_hash + policy_version",
    ),
    action(
        "gateway.custom_domain_tls_mapping_snapshot",
        "Gateway Custom Domain TLS Mapping Snapshot",
        "context_freshness",
        "Snapshot API gateway custom domains, base paths, routes, certificates, DNS records, stages, and ownership evidence.",
        "Agents need domain-to-API evidence before changing API hostnames or certificates.",
        ["cron_worker", "cloud_function", "local_job", "k8s_job"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["domain_recorded", "route_mapping_recorded", "certificate_recorded", "dns_record_recorded", "stage_recorded"],
        ["map_unapproved_domain", "ignore_certificate_mismatch", "publish_sensitive_stage_names"],
        ["gateway", "domain_hash", "route_mapping_count", "certificate_status", "dns_status", "stage_count", "manifest_hash"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"],
        48,
        [URLS["aws.apigateway_overview"], URLS["kong.gateway"], URLS["cloudflare.dns_records"], URLS["aws.route53_overview"]],
        "join_custom_domain_mapping_certificate_dns_and_stage_metadata",
        "route_mismatched_dns_certificate_or_unowned_domain_to_review",
        "gateway + domain_hash + snapshot_window",
    ),
    action(
        "gateway.waf_attachment_policy_check",
        "WAF Attachment Policy Check",
        "security_compliance",
        "Check WAF/web ACL attachment, rule groups, managed rules, exclusions, logging, sampled requests, owner, and API/load-balancer scope.",
        "Agents need WAF evidence before exposing or changing public API and ingress surfaces.",
        ["cloud_function", "queue_worker", "local_function", "human_review"],
        ["MCP tool", "HTTP API", "dashboard action", "event trigger"],
        ["frontend_recorded", "waf_attachment_recorded", "rule_count_recorded", "logging_status_recorded", "decision_recorded"],
        ["detach_waf_without_review", "ignore_disabled_logging", "add_allow_rule_without_scope"],
        ["frontend_hash", "waf_id_hash", "rule_count", "managed_rule_count", "exception_count", "logging_status", "decision"],
        ["OpenHardeningHub", "OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub"],
        49,
        [URLS["aws.waf_overview"], URLS["aws.apigateway_overview"], URLS["ingress_nginx.docs"]],
        "compare_frontend_waf_attachment_rules_logging_and_exceptions_to_policy",
        "route_detach_allowlist_or_logging_gap_to_security_review",
        "frontend_hash + waf_id_hash + policy_version",
    ),
    action(
        "gateway.envoy_xds_config_drift_snapshot",
        "Envoy xDS Config Drift Snapshot",
        "context_freshness",
        "Snapshot Envoy listeners, routes, clusters, endpoints, runtime layers, versions, control-plane source, and rejected config evidence.",
        "Agents need xDS config evidence before debugging proxy routing or pushing traffic changes.",
        ["k8s_job", "cron_worker", "local_job", "cloud_function"],
        ["schedule", "CLI", "MCP tool", "HTTP API"],
        ["listener_count_recorded", "route_count_recorded", "cluster_count_recorded", "endpoint_count_recorded", "rejected_config_recorded"],
        ["push_unvalidated_xds", "ignore_rejected_config", "publish_private_endpoint_details"],
        ["proxy_id_hash", "listener_count", "route_count", "cluster_count", "endpoint_count", "rejected_count", "manifest_hash"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"],
        47,
        [URLS["envoy.xds"], URLS["istio.traffic_management"], URLS["gateway_api.docs"]],
        "collect_xds_resources_versions_and_rejected_config_state_into_manifest",
        "route_config_drift_or_rejected_resources_to_mesh_review",
        "proxy_id_hash + control_plane_hash + snapshot_window",
    ),
    action(
        "connectivity.dns_tls_http_trace_pack",
        "DNS TLS HTTP Trace Pack",
        "benchmark_eval_harness",
        "Capture approved DNS lookup, route, TCP, TLS, HTTP status, redirects, headers policy, and timing evidence for endpoint diagnosis.",
        "Agents need layered endpoint traces before blaming DNS, TLS, gateways, mesh, firewalls, or apps.",
        ["local_job", "cloud_function", "k8s_job", "queue_worker"],
        ["CLI", "MCP tool", "HTTP API", "dashboard action"],
        ["target_recorded", "dns_result_recorded", "tcp_status_recorded", "tls_status_recorded", "http_status_recorded"],
        ["trace_private_endpoint_without_approval", "store_sensitive_headers", "claim_cause_without_layered_evidence"],
        ["target_hash", "dns_status", "tcp_status", "tls_status", "http_status", "redirect_count", "timing_hash"],
        ["OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub", "OpenEndpointHub"],
        49,
        DNS + GATEWAY + MESH,
        "execute_or_ingest_layered_dns_tcp_tls_http_trace_with_redacted_headers",
        "route_private_or_sensitive_endpoint_traces_to_review",
        "target_hash + trace_profile + timestamp",
    ),
]


QUARANTINE = [
    {
        "item": "ingress, gateway, API gateway, or load-balancer change that exposes a public host without host ownership, TLS, backend health, route, auth, WAF, and rollback evidence",
        "url": "https://kubernetes.io/docs/concepts/services-networking/ingress/",
        "reason": "Public endpoint changes can expose private services or break production routing without route, TLS, backend, and security evidence.",
        "risk": "unsafe",
        "safe_alternative": "Use ingress rule review, Gateway API route snapshots, host/TLS audits, API gateway route reviews, and WAF attachment checks.",
    },
    {
        "item": "DNS automation that mutates records or syncs zones without current-value diff, owner ID, domain filter, TTL, health dependency, dry-run, and rollback evidence",
        "url": "https://github.com/kubernetes-sigs/external-dns#readme",
        "reason": "DNS changes propagate widely and can route users to wrong, unhealthy, or unauthorized endpoints.",
        "risk": "destructive",
        "safe_alternative": "Use DNS record change plans, ExternalDNS dry-runs, and DNS health failover receipts.",
    },
    {
        "item": "firewall, security group, NACL, NetworkPolicy, or Cilium policy change that broadens access or blocks traffic without baseline diff, usage, owner, ordering, and exception evidence",
        "url": "https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html",
        "reason": "Network policy changes can create outages or unauthorized access when CIDRs, priorities, selectors, and usage are not reviewed.",
        "risk": "destructive",
        "safe_alternative": "Use firewall drift review, security group least-privilege review, NACL conflict checks, NetworkPolicy coverage checks, and Cilium linting.",
    },
    {
        "item": "service mesh traffic shift, egress allowlist, ServiceEntry, DestinationRule, or mTLS policy change without SLO, route analysis, identity, TLS, owner, and rollback evidence",
        "url": "https://istio.io/latest/docs/concepts/traffic-management/",
        "reason": "Mesh policy changes can silently change service-to-service authorization, egress, retries, circuit breakers, and canary routing.",
        "risk": "unsafe",
        "safe_alternative": "Use Istio route reviews, DestinationRule resilience checks, ServiceEntry egress reviews, mTLS consistency checks, and traffic split gates.",
    },
    {
        "item": "connectivity diagnosis that probes private endpoints or publishes sensitive headers, internal IPs, routes, or endpoint details without approval and redaction",
        "url": "https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/",
        "reason": "Network traces and endpoint manifests can leak private topology and credentials when captured without scope and redaction.",
        "risk": "privacy",
        "safe_alternative": "Use approved connectivity probe matrices and DNS/TLS/HTTP trace packs with redacted headers and source-handle receipts.",
    },
]


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def load_actions() -> list[dict[str, object]]:
    path = ROOT / "catalog" / "capability-actions.jsonl"
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text(
        "\n".join(json.dumps(a, sort_keys=True) for a in actions) + "\n"
    )
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"],
        )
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
    marker = "## Batch 19 - Networking, service mesh, gateways, DNS, and connectivity sources"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(
            text.rstrip()
            + f"\n\n{marker}\n\n"
            + "Official and primary sources used for Kubernetes networking, service mesh, Gateway API, API gateways, DNS automation, ingress/egress controls, firewall policy, load-balancer health, WAF attachment, and connectivity diagnostics.\n\n"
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
        "K8s service endpoint manifest",
        "K8s ingress rule review",
        "Gateway API route binding snapshot",
        "NetworkPolicy coverage check",
        "Cilium policy lint",
        "DNS record change plan",
        "ExternalDNS sync dry run",
        "DNS health failover receipt",
        "firewall rule drift review",
        "security group least privilege review",
        "NACL ordering conflict check",
        "egress allowlist policy check",
        "ingress TLS host route audit",
        "load balancer health target snapshot",
        "connectivity probe matrix",
        "Istio VirtualService route review",
        "Istio DestinationRule resilience check",
        "Istio ServiceEntry egress review",
        "mTLS policy consistency check",
        "mesh traffic split canary gate",
        "API gateway route auth rate limit review",
        "gateway custom domain TLS mapping snapshot",
        "WAF attachment policy check",
        "Envoy xDS config drift snapshot",
        "DNS TLS HTTP trace pack",
    ]
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(
        ROOT / "catalog" / "workflow-patterns.json",
        "common-capability-actions.workflow_patterns.v1",
        "patterns",
        [
            "public endpoint exposure review workflow",
            "DNS record change approval workflow",
            "firewall/security group drift review workflow",
            "service mesh traffic shift gate workflow",
            "connectivity diagnosis evidence workflow",
            "egress allowlist review workflow",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "cloud-function-patterns.json",
        "common-capability-actions.cloud_function_patterns.v1",
        "patterns",
        [
            "DNS record change plan endpoint",
            "API gateway route policy endpoint",
            "firewall drift review endpoint",
            "load balancer health snapshot endpoint",
            "WAF attachment policy endpoint",
        ],
    )
    append_patterns(
        ROOT / "catalog" / "k8s-worker-patterns.json",
        "common-capability-actions.k8s_worker_patterns.v1",
        "patterns",
        [
            "K8s service endpoint snapshot job",
            "NetworkPolicy coverage job",
            "Gateway API route binding job",
            "Istio VirtualService route review job",
            "connectivity probe matrix job",
        ],
    )
    write_json(
        ROOT / "catalog" / "networking-connectivity-patterns.json",
        {
            "schema": "common-capability-actions.networking_connectivity_patterns.v1",
            "patterns": patterns,
            "updated_at": NOW,
        },
    )


def top_actions(actions: list[dict[str, object]], n: int, predicate=lambda a: True) -> list[dict[str, object]]:
    return sorted([a for a in actions if predicate(a)], key=lambda a: (-int(a["teleon_fit_score"]), str(a["action_id"])))[:n]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text(
        "# Top 50 Capability Actions\n\n"
        + "\n".join(
            f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']}/50)"
            for i, a in enumerate(top_actions(actions, 50), 1)
        )
        + "\n"
    )
    (reports / "top-20-agent-tools.md").write_text(
        "# Top 20 Agent Tools\n\n"
        + "\n".join(
            f"{i}. `{a['action_id']}` - {a['one_liner']}"
            for i, a in enumerate(top_actions(actions, 20, lambda a: "MCP tool" in a.get("agent_interfaces", []) or "HTTP API" in a.get("agent_interfaces", [])), 1)
        )
        + "\n"
    )
    (reports / "top-20-quick-demos.md").write_text(
        "# Top 20 Quick Demos\n\n"
        + "\n".join(
            f"{i}. `{a['action_id']}` - {a['display_name']} ({', '.join(a.get('runtime_classes', [])[:3])})"
            for i, a in enumerate(top_actions(actions, 20, lambda a: "local_function" in a.get("runtime_classes", []) or "local_job" in a.get("runtime_classes", []) or "browser_worker" in a.get("runtime_classes", [])), 1)
        )
        + "\n"
    )


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{a['action_id']}` ({a['teleon_fit_score']}/50): {a['one_liner']}" for a in ACTIONS)
    top_lines = "\n".join(f"- `{a['action_id']}` - {a['display_name']}" for a in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "networking-connectivity-worker-actions.md").write_text(
        f"""# Networking, Service Mesh, API Gateway, DNS, Firewall, And Connectivity Worker Actions

Batch completed: `{NOW}`

This slice catalogs Kubernetes Service/Ingress/Gateway/NetworkPolicy/DNS
evidence, Cilium policy linting, DNS record changes, ExternalDNS dry-runs, DNS
health failover, firewall/security group/NACL review, egress allowlist checks,
host/TLS route audits, load-balancer target health, connectivity probe
matrices, Istio route/resilience/egress/mTLS checks, mesh traffic split gates,
API gateway route/auth/rate-limit review, custom domain/TLS mapping, WAF
attachment checks, Envoy xDS drift snapshots, and DNS/TLS/HTTP trace packs.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
"""
    )


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend(
            [
                f"## {item['item']}",
                "",
                f"- URL: {item.get('url', '')}",
                f"- Risk: {item.get('risk', '')}",
                f"- Reason: {item.get('reason', '')}",
                f"- Safe alternative: {item.get('safe_alternative', '')}",
                "",
            ]
        )
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(
        f"""# Executive Summary

Current status: nineteen bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 19 added networking, service mesh, API gateway, DNS, ingress, egress,
firewall, and connectivity actions. The highest-fit additions include DNS
record change plans, API gateway route/auth/rate-limit reviews, connectivity
probe matrices, egress allowlist checks, firewall rule drift reviews, mesh
traffic split gates, K8s ingress rule reviews, K8s service endpoint manifests,
NetworkPolicy coverage checks, and security group least-privilege reviews.

Strategic finding:

Networking capabilities should be source-handled and layered. Teleon should
turn DNS, TLS, ingress, gateway, mesh, service, firewall, and endpoint evidence
into receipts before agents expose public hosts, mutate routes, shift traffic,
open egress, or diagnose connectivity.

No packages were installed. No browsers, crawlers, containers, cloud resources,
secrets, paid APIs, DNS providers, Kubernetes clusters, service meshes, API
gateways, load balancers, firewalls, WAFs, or untrusted code were used by this
batch.
"""
    )


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state["current_slice"] = "networking, service mesh, API gateways, traffic policy, DNS, ingress, egress, firewall, and connectivity worker actions"
    state["last_batch_completed_at"] = NOW
    state["last_updated"] = NOW
    state["current_batch"] = 19
    state["catalog_entries"] = len(actions)
    state["capability_action_count"] = len(actions)
    state["source_count"] = source_count
    state["quarantine_count"] = quarantine_count
    state["next_slice"] = "storage, object lifecycle, database maintenance, cache operations, search indexes, replication, and stateful platform worker actions"
    state["batch_19"] = {
        "slice": "networking, service mesh, API gateways, traffic policy, DNS, ingress, egress, firewall, and connectivity worker actions",
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": "reports/networking-connectivity-worker-actions.md",
        "source_focus": [
            "Kubernetes Services, Ingress, NetworkPolicy, DNS, Gateway API, ingress-nginx, and ExternalDNS",
            "Istio, Linkerd traffic split, Cilium network policy, Envoy xDS, and CoreDNS",
            "AWS API Gateway, Route 53, security groups, NACLs, ELB target health, WAF, Google firewall rules, Azure NSGs, Cloudflare DNS, and Kong Gateway",
        ],
    }
    state["last_batch"] = {
        "batch": 19,
        "completed_at": NOW,
        "slice": state["batch_19"]["slice"],
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": state["batch_19"]["primary_report"],
        "source_focus": state["batch_19"]["source_focus"],
    }
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 19 - Networking, service mesh, gateways, DNS, firewall, and connectivity worker actions"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(
            text.rstrip()
            + f"""

{marker}

Completed: `{NOW}`

Research slice: networking, service mesh, API gateways, traffic policy, DNS,
ingress, egress, firewall, and connectivity worker actions.

New actions added: {len(ACTIONS)}.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/networking-connectivity-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/networking-connectivity-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Public route exposure needs layered evidence across DNS, TLS, ingress,
  gateway, WAF, backend health, route ownership, and rollback.
- DNS and ExternalDNS automation should be dry-run and owner-scoped before any
  provider mutation.
- Firewall, security group, NACL, NetworkPolicy, and Cilium policy changes need
  baseline diffs, least-privilege checks, selector analysis, and owner review.
- Mesh traffic and egress changes need route analysis, mTLS/TLS evidence, SLO
  context, allowlists, and rollback plans.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No cloud provider, DNS provider, Kubernetes cluster, Gateway API controller,
  ingress controller, service mesh, API gateway, firewall, WAF, load balancer,
  proxy, paid API, browser, container, or runtime was called.

Next research slice: storage, object lifecycle, database maintenance, cache
operations, search indexes, replication, and stateful platform worker actions.
"""
        )

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 19" not in status_text:
        status_path.write_text(
            status_text.rstrip()
            + f"""

## Batch 19

Completed networking, service mesh, API gateways, traffic policy, DNS, ingress,
egress, firewall, and connectivity worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/networking-connectivity-worker-actions.md
```

New high-fit networking/connectivity candidates:

- `network.dns_record_change_plan`
- `gateway.api_gateway_route_auth_rate_limit_review`
- `network.connectivity_probe_matrix`
- `network.egress_allowlist_policy_check`
- `network.firewall_rule_drift_review`
- `mesh.traffic_split_canary_gate`
- `network.k8s_ingress_rule_review`
- `network.k8s_service_endpoint_manifest`
- `network.networkpolicy_coverage_check`
- `network.security_group_least_privilege_review`

Next recommended slice:

```text
storage, object lifecycle, database maintenance, cache operations, search
indexes, replication, and stateful platform worker actions
```
"""
        )


def main() -> None:
    actions = load_actions()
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
                "batch": 19,
                "entries": len(actions),
                "sources": source_count,
                "quarantine": quarantine_count,
                "new_actions": len(new_actions),
                "new_sources": source_added,
                "new_quarantine": quarantine_added,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
