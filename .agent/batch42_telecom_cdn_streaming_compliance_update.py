#!/usr/bin/env python3
"""Append Batch 42 telecommunications, CDN, streaming, edge, and compliance actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T23:23:00Z"
BATCH = 42
SLICE = "telecommunications, media delivery, edge networks, CDN, streaming operations, and communications compliance workflows"
NEXT_SLICE = "gaming, interactive entertainment, app stores, digital goods, virtual worlds, and live operations workflows"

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

SOURCES = [
    ("aws.cloudfront_create_invalidation", "Amazon CloudFront CreateInvalidation API", "https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_CreateInvalidation.html", "Amazon Web Services", "Official CloudFront API context for creating invalidation batches, CallerReference idempotency, paths, status, and error handling."),
    ("cloudflare.cache_purge_api", "Cloudflare Cache Purge API", "https://developers.cloudflare.com/api/resources/cache/methods/purge/", "Cloudflare", "Official Cloudflare API context for purging cached content by files, prefixes, tags, hosts, and purge-everything requests."),
    ("fastly.api_reference", "Fastly API Reference", "https://www.fastly.com/documentation/reference/api/", "Fastly", "Official Fastly API reference context for services, versions, domains, backends, dictionaries, purging, stats, logging, and edge configuration."),
    ("google.cloud_cdn_docs", "Google Cloud CDN Documentation", "https://cloud.google.com/cdn/docs", "Google Cloud", "Official Cloud CDN documentation context for caching, cache keys, signed requests, negative caching, invalidations, logging, and origin routing."),
    ("azure.cdn_overview", "Azure Content Delivery Network Overview", "https://learn.microsoft.com/en-us/azure/cdn/cdn-overview", "Microsoft Learn", "Official Azure CDN context for CDN endpoints, edge servers, caching, delivery, compression, custom domains, and HTTPS."),
    ("ietf.rfc9111_http_caching", "RFC 9111 HTTP Caching", "https://www.rfc-editor.org/rfc/rfc9111", "RFC Editor", "Official HTTP caching standard context for cache semantics, freshness, validation, invalidation, directives, variants, and warnings."),
    ("ietf.rfc9110_http_semantics", "RFC 9110 HTTP Semantics", "https://www.rfc-editor.org/rfc/rfc9110", "RFC Editor", "Official HTTP semantics context for requests, responses, methods, status codes, fields, representation metadata, and content negotiation."),
    ("ietf.rfc9000_quic", "RFC 9000 QUIC", "https://www.rfc-editor.org/rfc/rfc9000", "RFC Editor", "Official QUIC transport standard context for encrypted multiplexed transport over UDP, streams, connection IDs, loss recovery hooks, and security considerations."),
    ("ietf.rfc9114_http3", "RFC 9114 HTTP/3", "https://www.rfc-editor.org/rfc/rfc9114", "RFC Editor", "Official HTTP/3 standard context for HTTP semantics over QUIC, streams, frames, settings, priorities, and connection management."),
    ("ietf.rfc8216_hls", "RFC 8216 HTTP Live Streaming", "https://datatracker.ietf.org/doc/html/rfc8216", "IETF Datatracker", "Official HLS RFC context for playlists, media segments, master playlists, encryption, discontinuities, dateranges, variants, and client/server responsibilities."),
    ("apple.hls", "Apple HTTP Live Streaming", "https://developer.apple.com/streaming/", "Apple Developer", "Official Apple HLS context for live/on-demand streaming, low-latency HLS, authoring, media streaming validator tools, timed metadata, CMAF, and interstitials."),
    ("w3c.media_source_extensions", "W3C Media Source Extensions", "https://www.w3.org/TR/media-source-2/", "W3C", "Official Media Source Extensions context for SourceBuffer, coded frames, buffered ranges, workers, adaptive streaming, time shifting, and media pipeline behavior."),
    ("w3c.webrtc", "W3C WebRTC", "https://www.w3.org/TR/webrtc/", "W3C", "Official WebRTC context for peer connections, media streams, ICE, RTP, data channels, identity, and security considerations."),
    ("w3c.webrtc_stats", "W3C WebRTC Stats", "https://www.w3.org/TR/webrtc-stats/", "W3C", "Official WebRTC statistics context for RTCStats objects, RTP streams, ICE candidates, transports, media sources, quality, and network metrics."),
    ("opentelemetry.http_semconv", "OpenTelemetry HTTP Semantic Conventions", "https://opentelemetry.io/docs/specs/semconv/http/", "OpenTelemetry", "Official OpenTelemetry HTTP semantic-convention context for HTTP request and response attributes, status codes, network metadata, metrics, and spans."),
    ("twilio.messaging_api", "Twilio Messages Resource", "https://www.twilio.com/docs/messaging/api/message-resource", "Twilio", "Official Twilio Messaging API context for inbound/outbound messages, status values, status callbacks, message properties, media, feedback, create/fetch/list/update/delete operations."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio messaging compliance context for sender registration, consent, A2P 10DLC, toll-free verification, compliance toolkit, opt-ins, opt-outs, and messaging governance."),
    ("fcc.call_authentication", "FCC Call Authentication", "https://www.fcc.gov/call-authentication", "Federal Communications Commission", "Official FCC context for STIR/SHAKEN caller ID authentication, call authentication rules, providers, robocall reduction, and implementation obligations."),
    ("fcc.robocall_mitigation_database", "FCC Robocall Mitigation Database", "https://www.fcc.gov/robocall-mitigation-database", "Federal Communications Commission", "Official FCC context for robocall mitigation database filing, provider certifications, intermediate providers, and enforcement expectations."),
    ("fcc.broadband_data_collection", "FCC Broadband Data Collection", "https://www.fcc.gov/BroadbandData", "Federal Communications Commission", "Official Broadband Data Collection context for broadband availability submissions, location fabric, fixed/mobile data, challenges, maps, and provider reporting."),
    ("gsma.open_gateway", "GSMA Open Gateway", "https://www.gsma.com/solutions-and-impact/technologies/networks/gsma-open-gateway/", "GSMA", "Official GSMA Open Gateway context for standardized network APIs, operator federation, identity, quality-on-demand, device status, fraud prevention, and developer access patterns."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for index in range(max(0, 50 - total)):
        values[-1 - index] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def src(*ids: str) -> list[str]:
    return [URLS[source_id] for source_id in ids]


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
    ]


def make_action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    return {
        "action_id": action_id,
        "display_name": str(spec["name"]),
        "category": str(spec["cat"]),
        "one_liner": str(spec["one"]),
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "durable_workflow"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["MCP tool", "HTTP API", "CLI", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_telecom_cdn_streaming_compliance_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_cache_edge_streaming_message_or_communications_compliance_mutation_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "scope_and_time_window_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + distribution_service_stream_or_sender_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_telecom_cdn_streaming_or_compliance_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["purge_or_change_edge_config_without_approval", "send_or_register_messaging_without_consent_and_compliance_review", "submit_communications_filing_without_owner_review"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "service_or_asset_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub", "OpenReconciliationHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "cdn.cache_purge_approval_gate", "name": "CDN Cache Purge Approval Gate", "cat": "human_approval_review", "score": 50, "sources": ["cloudflare.cache_purge_api", "aws.cloudfront_create_invalidation", "fastly.api_reference", "ietf.rfc9111_http_caching"], "one": "Gate CDN purge and invalidation requests by distribution, zone, service, path, tag, host, prefix, caller reference, blast radius, and reviewer decision.", "problem": "Agents must not invalidate production caches without scope and rollback evidence.", "receipts": ["cdn_provider", "distribution_or_zone_ref", "purge_scope", "caller_reference", "decision"], "forbidden": ["purge_everything_without_owner_approval", "reuse_idempotency_key_for_different_paths", "hide_cache_blast_radius"]},
    {"id": "cdn.cloudfront_invalidation_receipt", "name": "CloudFront Invalidation Receipt", "cat": "workflow_orchestration", "score": 49, "sources": ["aws.cloudfront_create_invalidation", "ietf.rfc9111_http_caching"], "one": "Track CloudFront invalidation batches with caller reference, path quantity, item list, status, create time, errors, and completion receipts.", "problem": "Agents need deterministic invalidation lifecycle receipts instead of fire-and-forget cache clears.", "receipts": ["distribution_ref", "caller_reference", "path_count", "status", "decision"], "forbidden": ["mark_invalidation_complete_without_status_receipt", "submit_mismatched_quantity_and_items", "ignore_too_many_invalidations_error"]},
    {"id": "cdn.cache_key_variant_audit_packet", "name": "CDN Cache Key Variant Audit Packet", "cat": "context_verification", "score": 48, "sources": ["google.cloud_cdn_docs", "ietf.rfc9111_http_caching", "ietf.rfc9110_http_semantics"], "one": "Audit cache keys, Vary dimensions, query strings, cookies, headers, compression, signed-request state, and variant explosion risks.", "problem": "Agents need cache-key evidence before changing edge behavior or investigating cache misses.", "receipts": ["service_ref", "cache_key_fields", "variant_count", "risk_status", "decision"], "forbidden": ["change_cache_key_without_variant_audit", "cache_private_responses_without_policy", "drop_vary_or_authorization_context"]},
    {"id": "cdn.origin_failover_health_packet", "name": "CDN Origin Failover Health Packet", "cat": "context_freshness", "score": 49, "sources": ["fastly.api_reference", "google.cloud_cdn_docs", "azure.cdn_overview"], "one": "Prepare origin failover packets with backend/origin health, shielding, timeout, retry, status-code routing, region, and stale-serve policy receipts.", "problem": "Agents need origin health evidence before changing failover routes or raising delivery incidents.", "receipts": ["origin_ref", "health_status", "retry_policy_ref", "region_scope", "decision"], "forbidden": ["route_traffic_to_unverified_origin", "ignore_stale_content_policy", "hide_timeout_or_error_budget_context"]},
    {"id": "cdn.edge_config_deploy_diff_gate", "name": "Edge Config Deploy Diff Gate", "cat": "human_approval_review", "score": 50, "sources": ["fastly.api_reference", "cloudflare.cache_purge_api", "google.cloud_cdn_docs"], "one": "Gate edge configuration deployments by service version, diff, domains, backends, cache rules, logging endpoints, WAF/routing changes, and rollback receipt.", "problem": "Agents must not mutate edge delivery behavior without versioned diffs and approval.", "receipts": ["service_ref", "version_ref", "diff_hash", "rollback_ref", "decision"], "forbidden": ["activate_edge_version_without_diff_and_rollback", "change_domain_backend_or_waf_without_review", "drop_logging_or_audit_hook"]},
    {"id": "cdn.multi_cdn_route_policy_packet", "name": "Multi CDN Route Policy Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["fastly.api_reference", "aws.cloudfront_create_invalidation", "google.cloud_cdn_docs", "opentelemetry.http_semconv"], "one": "Prepare multi-CDN routing policy packets with provider, region, latency, error rate, cache status, health, cost marker, and failover decision receipts.", "problem": "Agents need cross-provider evidence before shifting media or web traffic between CDNs.", "receipts": ["route_policy_ref", "provider_count", "region_scope", "health_summary", "decision"], "forbidden": ["shift_traffic_without_health_and_blast_radius", "ignore_cache_warmup_or_cost_marker", "hide_provider_specific_limits"]},
    {"id": "cdn.log_delivery_integrity_packet", "name": "CDN Log Delivery Integrity Packet", "cat": "data_ingestion", "score": 48, "sources": ["fastly.api_reference", "cloudflare.cache_purge_api", "opentelemetry.http_semconv"], "one": "Validate CDN log delivery with endpoint, dataset, time window, sample count, dropped records, schema fields, status codes, and integrity receipts.", "problem": "Agents need delivery telemetry receipts before diagnosing incidents or feeding analytics.", "receipts": ["log_endpoint_ref", "time_window", "record_count", "schema_status", "integrity_hash"], "forbidden": ["claim_complete_delivery_from_partial_logs", "drop_client_ip_or_privacy_policy_marker", "mix_log_schemas_without_version"]},
    {"id": "cdn.signed_url_token_policy_review", "name": "Signed URL Token Policy Review", "cat": "security_compliance", "score": 49, "sources": ["google.cloud_cdn_docs", "aws.cloudfront_create_invalidation", "ietf.rfc9110_http_semantics"], "one": "Review signed URL/cookie/token policies by key, expiration, path scope, query handling, cacheability, replay risk, and content entitlement receipt.", "problem": "Agents need entitlement and token-scope evidence before changing protected media delivery.", "receipts": ["asset_or_path_scope", "key_ref", "expiration_policy", "entitlement_status", "decision"], "forbidden": ["extend_signed_url_scope_without_entitlement_review", "log_sensitive_token_values", "cache_private_entitled_content_incorrectly"]},
    {"id": "cdn.http_cache_header_policy_validate", "name": "HTTP Cache Header Policy Validate", "cat": "data_validation", "score": 49, "sources": ["ietf.rfc9111_http_caching", "ietf.rfc9110_http_semantics", "opentelemetry.http_semconv"], "one": "Validate Cache-Control, Age, ETag, Last-Modified, Vary, Authorization, status-code, freshness, stale, and revalidation behavior with source receipts.", "problem": "Agents need standard cache-policy validation before changing performance or privacy behavior.", "receipts": ["url_or_route_ref", "cache_control_status", "validator_status", "private_response_status", "decision"], "forbidden": ["cache_sensitive_authorized_responses_without_policy", "drop_validator_or_vary_context", "override_stale_policy_without_review"], "secrets": False},
    {"id": "edge.tls_http3_quic_rollout_gate", "name": "TLS HTTP3 QUIC Rollout Gate", "cat": "human_approval_review", "score": 49, "sources": ["ietf.rfc9000_quic", "ietf.rfc9114_http3", "azure.cdn_overview", "google.cloud_cdn_docs"], "one": "Gate HTTP/3 and QUIC rollout by edge service, TLS policy, UDP reachability, fallback, client support, error rates, and staged deployment receipts.", "problem": "Agents need transport rollout gates before enabling protocol changes at the edge.", "receipts": ["edge_service_ref", "protocol_policy", "fallback_status", "canary_scope", "decision"], "forbidden": ["enable_protocol_rollout_without_fallback", "ignore_udp_blocking_or_client_support", "skip_canary_or_error_budget"]},
    {"id": "edge.firewall_rule_change_gate", "name": "Edge Firewall Rule Change Gate", "cat": "security_compliance", "score": 50, "sources": ["cloudflare.cache_purge_api", "fastly.api_reference", "opentelemetry.http_semconv"], "one": "Gate edge firewall/WAF rule changes by rule diff, match scope, action, bypass list, sampled traffic, false-positive risk, and rollback receipt.", "problem": "Agents must not change edge security policy without traffic evidence and approval.", "receipts": ["rule_ref", "diff_hash", "sample_window", "false_positive_risk", "decision"], "forbidden": ["deploy_block_rule_without_sample_and_rollback", "bypass_security_controls_without_owner_review", "hide_customer_or_route_scope"]},
    {"id": "streaming.hls_manifest_validate", "name": "HLS Manifest Validate", "cat": "data_validation", "score": 49, "sources": ["ietf.rfc8216_hls", "apple.hls"], "one": "Validate HLS playlists for variants, media segments, target duration, media sequence, discontinuities, keys, dateranges, renditions, and validator receipts.", "problem": "Agents need playlist validation receipts before publishing or diagnosing HLS streams.", "receipts": ["playlist_ref", "variant_count", "segment_count", "validation_status", "decision"], "forbidden": ["publish_manifest_without_variant_and_segment_validation", "ignore_discontinuity_key_or_daterange_errors", "hide_validator_warnings"], "secrets": False},
    {"id": "streaming.low_latency_hls_preflight", "name": "Low Latency HLS Preflight", "cat": "data_validation", "score": 48, "sources": ["apple.hls", "ietf.rfc8216_hls", "ietf.rfc9111_http_caching"], "one": "Preflight low-latency HLS with partial segments, preload hints, rendition alignment, CDN cache behavior, blocking reload, target latency, and fallback receipts.", "problem": "Agents need LL-HLS readiness evidence before low-latency live launches.", "receipts": ["stream_ref", "partial_segment_status", "latency_target", "cdn_cache_status", "decision"], "forbidden": ["launch_llhls_without_cdn_and_player_preflight", "ignore_fallback_or_cache_behavior", "hide_rendition_alignment_issue"]},
    {"id": "streaming.segment_timeline_drift_packet", "name": "Segment Timeline Drift Packet", "cat": "context_verification", "score": 48, "sources": ["ietf.rfc8216_hls", "w3c.media_source_extensions", "apple.hls"], "one": "Detect media segment timeline drift, discontinuities, program-date-time gaps, buffer range mismatch, rendition alignment, and player append errors.", "problem": "Agents need timeline evidence before diagnosing live playback stalls or stream drift.", "receipts": ["stream_ref", "timeline_window", "drift_summary", "buffer_status", "decision"], "forbidden": ["blame_player_without_manifest_and_buffer_evidence", "ignore_program_date_time_or_discontinuity", "mix_renditions_without_alignment_receipt"], "secrets": False},
    {"id": "streaming.media_source_buffer_health_packet", "name": "Media Source Buffer Health Packet", "cat": "context_verification", "score": 47, "sources": ["w3c.media_source_extensions", "w3c.webrtc_stats"], "one": "Prepare media source buffer health packets with SourceBuffer ranges, coded frame groups, append errors, eviction, track state, and playback quality markers.", "problem": "Agents need browser playback evidence before suggesting stream, codec, or player changes.", "receipts": ["player_session_ref", "source_buffer_state", "append_error_count", "buffered_ranges", "decision"], "forbidden": ["change_stream_ladder_from_single_player_signal", "ignore_browser_or_codec_context", "drop_buffer_eviction_or_append_error"]},
    {"id": "streaming.player_qoe_http_telemetry_packet", "name": "Player QoE HTTP Telemetry Packet", "cat": "observability_eval_harness", "score": 49, "sources": ["opentelemetry.http_semconv", "w3c.media_source_extensions", "ietf.rfc9111_http_caching"], "one": "Normalize playback QoE and HTTP telemetry with startup time, rebuffering, bitrate, segment fetch status, cache status, CDN, protocol, and route receipts.", "problem": "Agents need normalized QoE evidence across player, CDN, and origin before incident summaries.", "receipts": ["session_ref", "startup_time", "rebuffer_count", "http_status_summary", "decision"], "forbidden": ["claim_cdn_or_origin_root_cause_without_http_and_player_evidence", "mix_sessions_without_schema_version", "hide_sampling_or_privacy_marker"]},
    {"id": "streaming.ad_marker_interstitial_review_packet", "name": "Ad Marker Interstitial Review Packet", "cat": "human_approval_review", "score": 48, "sources": ["apple.hls", "ietf.rfc8216_hls"], "one": "Review HLS timed metadata, daterange, interstitial, splice-like marker, ad boundary, blackout, rights, and playback behavior receipts.", "problem": "Agents need ad/rights marker evidence before changing streaming monetization or blackout behavior.", "receipts": ["stream_ref", "marker_count", "rights_scope", "playback_status", "decision"], "forbidden": ["insert_or_remove_ad_marker_without_rights_review", "ignore_blackout_or_regional_restriction", "hide_marker_timing_drift"]},
    {"id": "webrtc.stats_ingest_packet", "name": "WebRTC Stats Ingest Packet", "cat": "data_ingestion", "score": 49, "sources": ["w3c.webrtc_stats", "w3c.webrtc"], "one": "Ingest WebRTC stats for RTP, ICE, transports, media sources, tracks, data channels, jitter, packet loss, RTT, bitrate, codec, and candidate pairs.", "problem": "Agents need structured real-time communications telemetry before diagnosing call quality.", "receipts": ["session_ref", "stats_schema_version", "sample_count", "candidate_pair_status", "normalization_hash"], "forbidden": ["collect_webrtc_stats_without_privacy_scope", "mix_stats_versions_without_marker", "drop_candidate_or_transport_context"]},
    {"id": "webrtc.rtc_session_quality_alert", "name": "RTC Session Quality Alert", "cat": "notification_alerting", "score": 48, "sources": ["w3c.webrtc_stats", "opentelemetry.http_semconv"], "one": "Generate RTC quality alerts from jitter, packet loss, RTT, freeze count, bitrate, frame drops, ICE state, region, device, and threshold receipts.", "problem": "Agents need explainable call-quality alerts instead of model-only summaries.", "receipts": ["session_ref", "threshold_ref", "metric_summary", "region_or_device_scope", "decision"], "forbidden": ["alert_without_threshold_and_sample_window", "infer_user_fault_without_network_and_device_context", "drop_privacy_or_pii_marker"]},
    {"id": "messaging.sms_consent_optout_compliance_gate", "name": "SMS Consent Opt Out Compliance Gate", "cat": "privacy_data_governance", "score": 50, "sources": ["twilio.messaging_compliance", "twilio.messaging_api"], "one": "Gate SMS/MMS/RCS sends by consent, opt-in source, opt-out state, sender, channel, jurisdiction, message class, template, and audit receipt.", "problem": "Agents must not send communications without consent and compliance evidence.", "receipts": ["recipient_scope_hash", "sender_ref", "consent_status", "opt_out_status", "decision"], "forbidden": ["send_message_without_consent_or_allowed_basis", "ignore_stop_opt_out_state", "reuse_consent_across_sender_or_use_case"]},
    {"id": "messaging.delivery_receipt_reconcile", "name": "Messaging Delivery Receipt Reconcile", "cat": "context_verification", "score": 48, "sources": ["twilio.messaging_api", "opentelemetry.http_semconv"], "one": "Reconcile message status callbacks, outbound status, segments, errors, media, feedback, timestamps, carrier outcomes, and redaction policy receipts.", "problem": "Agents need delivery evidence before retrying, escalating, or reporting communications performance.", "receipts": ["message_ref", "status_history", "error_code", "segment_count", "decision"], "forbidden": ["retry_failed_message_without_consent_and_backoff", "log_message_body_when_redaction_required", "claim_delivery_without_callback_or_fetch_receipt"]},
    {"id": "messaging.a2p_brand_campaign_review_gate", "name": "A2P Brand Campaign Review Gate", "cat": "human_approval_review", "score": 49, "sources": ["twilio.messaging_compliance", "twilio.messaging_api"], "one": "Gate A2P 10DLC brand/campaign and toll-free verification changes by business info, use case, sample messages, opt-in/out, sender mapping, and reviewer decision.", "problem": "Agents need compliance review before registering or changing messaging sender programs.", "receipts": ["brand_ref", "campaign_ref", "use_case", "sample_message_hash", "decision"], "forbidden": ["submit_registration_without_business_owner_review", "misclassify_use_case_or_sender", "hide_sample_message_or_opt_in_flow"]},
    {"id": "telecom.stir_shaken_call_auth_evidence_packet", "name": "STIR SHAKEN Call Authentication Evidence Packet", "cat": "security_compliance", "score": 49, "sources": ["fcc.call_authentication", "fcc.robocall_mitigation_database"], "one": "Prepare call-authentication evidence packets with provider, attestation, certificate/trust-chain status, robocall mitigation filing, traceback, and exception markers.", "problem": "Agents need call-auth evidence before provider compliance summaries or routing decisions.", "receipts": ["provider_ref", "attestation_status", "certificate_status", "filing_status", "decision"], "forbidden": ["claim_call_auth_compliance_without_provider_filing_and_attestation", "block_or_route_calls_without_review", "hide_exception_or_intermediate_provider_context"]},
    {"id": "telecom.robocall_mitigation_filing_packet", "name": "Robocall Mitigation Filing Packet", "cat": "legal_ops", "score": 49, "sources": ["fcc.robocall_mitigation_database", "fcc.call_authentication"], "one": "Prepare robocall mitigation filing packets with provider identity, certification, implementation statement, mitigation program, attestation scope, and owner review.", "problem": "Agents need filing evidence packets before communications compliance submissions.", "receipts": ["provider_ref", "filing_ref", "certification_status", "statement_hash", "decision"], "forbidden": ["submit_or_change_filing_without_officer_or_owner_review", "claim_mitigation_program_without_statement", "ignore_provider_type_or_scope"]},
    {"id": "telecom.broadband_availability_submission_packet", "name": "Broadband Availability Submission Packet", "cat": "data_validation", "score": 48, "sources": ["fcc.broadband_data_collection", "gsma.open_gateway"], "one": "Prepare broadband availability packets with provider, technology, location fabric/geography, fixed/mobile service, speed, latency, coverage, evidence, and challenge status.", "problem": "Agents need coverage evidence before broadband reporting, challenges, or market analysis.", "receipts": ["provider_ref", "geography_ref", "technology", "availability_status", "decision"], "forbidden": ["submit_broadband_availability_without_provider_review", "claim_coverage_without_location_and_technology_evidence", "ignore_challenge_or_version_status"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]
REMOVED_BATCH42_DRAFT_ACTION_IDS = {"edge.geo_latency_routing_snapshot"}

QUARANTINE = [
    {"item": "CDN cache purge, purge-everything, invalidation, route change, or edge configuration deployment executed directly from model output without owner approval, scoped paths/tags, idempotency key, blast-radius estimate, and rollback receipt", "url": URLS["aws.cloudfront_create_invalidation"], "reason": "Edge and cache mutations can immediately affect availability, cost, stale content, privacy, and customer-visible behavior.", "risk": "destructive", "safe_alternative": "Use CDN purge approval gates, edge config deploy diff gates, scoped caller references, and rollback receipts."},
    {"item": "HTTP cache, signed URL, token, private-content, or entitlement behavior changed without HTTP semantics, cacheability, authorization, expiration, and replay-risk evidence", "url": URLS["ietf.rfc9111_http_caching"], "reason": "Incorrect cache and entitlement policy can expose private content or break delivery.", "risk": "privacy", "safe_alternative": "Use cache-header policy validation and signed URL/token review packets."},
    {"item": "Streaming manifest, low-latency stream, ad marker, interstitial, blackout, or timed metadata changed without manifest validation, rights review, player compatibility, and CDN behavior checks", "url": URLS["ietf.rfc8216_hls"], "reason": "Streaming changes can break playback, rights enforcement, regional restrictions, monetization, and live events.", "risk": "destructive", "safe_alternative": "Use HLS validation, LL-HLS preflight, timeline drift packets, and ad marker review gates."},
    {"item": "SMS/MMS/RCS/WhatsApp outbound messaging, campaign registration, sender verification, or retries performed without consent, opt-out state, use-case approval, redaction policy, and compliance evidence", "url": URLS["twilio.messaging_compliance"], "reason": "Messaging automation can create spam, privacy, regulatory, and carrier compliance violations.", "risk": "privacy", "safe_alternative": "Use consent/opt-out compliance gates, delivery receipt reconciliation, and A2P campaign review gates."},
    {"item": "Call authentication, robocall mitigation, broadband availability, or communications compliance filing submitted or claimed complete without provider authority, source evidence, filing status, and human review", "url": URLS["fcc.robocall_mitigation_database"], "reason": "Communications filings and compliance claims create regulatory and operational exposure.", "risk": "destructive", "safe_alternative": "Use STIR/SHAKEN evidence packets, robocall mitigation filing packets, and broadband submission review packets."},
]


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(action, sort_keys=True) for action in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for action in actions:
            writer.writerow({
                "action_id": action["action_id"],
                "display_name": action["display_name"],
                "category": action["category"],
                "teleon_fit_score": action["teleon_fit_score"],
                "primary_runtime": (action.get("runtime_classes") or [""])[0],
                "source_count": len(action.get("source_urls") or []),
            })


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {source["source_id"] for source in data["sources"]}
    added = 0
    for source in source_entries():
        if source["source_id"] not in existing:
            data["sources"].append(source)
            existing.add(source["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 42 - Telecommunications, media delivery, edge networks, CDN, streaming operations, and communications compliance workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for CDN cache purge/invalidation, edge configuration, HTTP caching, QUIC/HTTP/3, HLS/low-latency streaming, browser media buffering, WebRTC stats, HTTP telemetry, messaging compliance, STIR/SHAKEN, robocall mitigation, broadband reporting, and network API workflows.\n\n{rows}\n")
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


def remove_patterns(path: Path, key: str, values: set[str]) -> None:
    data = read_json(path, None)
    if not isinstance(data, dict) or key not in data:
        return
    data[key] = [value for value in data.get(key, []) if value not in values]
    write_json(path, data)


def update_pattern_files() -> None:
    patterns = [str(action["display_name"]) for action in ACTIONS]
    remove_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "patterns", {"Geo Latency Routing Snapshot"})
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["CDN purge approval workflow", "edge config deploy diff workflow", "HLS manifest validation workflow", "WebRTC quality alert workflow", "messaging consent compliance workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["CloudFront invalidation receipt endpoint", "HTTP cache policy validation endpoint", "WebRTC stats ingest endpoint", "messaging delivery receipt reconciliation endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["CDN log delivery integrity worker", "multi-CDN route policy worker", "HLS timeline drift worker", "broadband availability validation worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["CDN incident evidence summarizer", "streaming QoE root-cause drafter", "messaging compliance rationale drafter", "broadband filing evidence explainer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["CDN purge gate MCP tool", "streaming manifest validator MCP tool", "WebRTC stats MCP tool", "communications compliance MCP tool"])
    write_json(ROOT / "catalog" / "telecom-cdn-streaming-compliance-patterns.json", {"schema": "common-capability-actions.telecom_cdn_streaming_compliance_patterns.v1", "patterns": patterns, "updated_at": NOW})


def top_actions(actions: list[dict[str, object]], count: int, predicate=lambda item: True) -> list[dict[str, object]]:
    return sorted([item for item in actions if predicate(item)], key=lambda item: (-int(item["teleon_fit_score"]), str(item["action_id"])))[:count]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text("# Top 50 Capability Actions\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({action['teleon_fit_score']}/50)" for index, action in enumerate(top_actions(actions, 50), 1)) + "\n")
    (reports / "top-20-agent-tools.md").write_text("# Top 20 Agent Tools\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['one_liner']}" for index, action in enumerate(top_actions(actions, 20, lambda item: "MCP tool" in item.get("agent_interfaces", []) or "HTTP API" in item.get("agent_interfaces", [])), 1)) + "\n")
    (reports / "top-20-quick-demos.md").write_text("# Top 20 Quick Demos\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({', '.join(action.get('runtime_classes', [])[:3])})" for index, action in enumerate(top_actions(actions, 20, lambda item: "local_function" in item.get("runtime_classes", []) or "local_job" in item.get("runtime_classes", []) or "browser_worker" in item.get("runtime_classes", [])), 1)) + "\n")


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "telecom-cdn-streaming-compliance-worker-actions.md").write_text(f"""# Telecommunications, CDN, Streaming, Edge, And Communications Compliance Worker Actions

Batch completed: `{NOW}`

This slice adds CDN cache purge gates, CloudFront invalidation receipts, cache
key audits, origin failover packets, edge config diff gates, multi-CDN routing
packets, log delivery integrity checks, signed URL policy review, HTTP cache
policy validation, HTTP/3/QUIC rollout gates, edge firewall change gates, HLS
manifest validation, LL-HLS preflight, segment timeline drift detection, Media
Source buffer health, player QoE telemetry,
interstitial/ad marker review, WebRTC stats ingestion, RTC quality alerts,
SMS consent/opt-out gates, delivery receipt reconciliation, A2P brand/campaign
review, STIR/SHAKEN evidence packets, robocall mitigation filing packets, and
broadband availability submission packets.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- CDN and edge changes need scoped paths, versions, diffs, cache keys, blast
  radius, rollback, logging, and owner approval before mutation.
- Streaming operations need manifest, segment, buffer, CDN, rights, ad marker,
  and QoE evidence before changing live or on-demand delivery.
- WebRTC and player telemetry should be normalized into receipts before
  incident summaries or root-cause claims.
- Messaging and communications compliance require consent, opt-out, sender,
  use case, filing, provider authority, and human-review gates.

## Honest Gaps

- No package was installed and no AWS, Cloudflare, Fastly, Google Cloud, Azure,
  Apple, Twilio, FCC, GSMA, CDN, edge network, streaming service, messaging
  account, telephone number, communications provider, cloud resource, paid API,
  secret, browser, container, or production delivery system was executed or
  called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local CDN, streaming, telecom, messaging,
  compliance, or edge-network integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "telecom-cdn-streaming-compliance.md"
    marker = "## Batch 42 Expansion"
    text = path.read_text() if path.exists() else "# Telecom / CDN / Streaming / Communications Compliance Use Cases\n"
    if marker not in text:
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- CDN and edge operations: cache purge approval, invalidation receipts, cache
  key audits, origin failover, edge config diffs, multi-CDN routing, log
  integrity, signed URL review, HTTP cache validation, HTTP/3/QUIC rollout,
  firewall change gates, and geo latency routing snapshots.
- Streaming operations: HLS manifest validation, low-latency HLS preflight,
  segment timeline drift, Media Source buffer health, player QoE telemetry,
  ad marker/interstitial review, WebRTC stats ingestion, and RTC alerts.
- Communications compliance: SMS consent/opt-out gates, delivery receipt
  reconciliation, A2P brand/campaign review, STIR/SHAKEN evidence, robocall
  mitigation filing packets, and broadband availability submissions.

Primary Batch 42 report:

```text
/home/username/code_projects/common-capability-actions/reports/telecom-cdn-streaming-compliance-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: forty-two bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 42 added telecommunications, media delivery, edge networks, CDN,
streaming operations, and communications compliance workflow actions. High-fit
additions include CDN purge gates, CloudFront invalidation receipts, cache-key
audits, origin failover packets, edge config diff gates, multi-CDN routing,
HTTP cache validation, HTTP/3/QUIC rollout, edge firewall change gates, HLS and
LL-HLS validation, segment drift detection, player QoE telemetry, WebRTC stats
ingestion, SMS consent/opt-out gates, delivery receipt reconciliation, A2P
brand/campaign review, STIR/SHAKEN evidence, robocall mitigation filing, and
broadband availability submission packets.

Strategic finding:

Teleon should treat CDN, streaming, telecom, and messaging systems as
high-blast-radius runtime planes. Stable CapabilityTasks should preserve
source standards, edge/service scope, idempotency, consent, filing authority,
cache semantics, stream manifests, telemetry schemas, rollback, and human
approval before external mutation.

No packages were installed. No AWS, Cloudflare, Fastly, Google Cloud, Azure,
Apple, Twilio, FCC, GSMA, CDN, edge network, streaming service, messaging
account, telephone number, communications provider, cloud resource, paid API,
secret, browser, container, or production delivery system was used by this
batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({
        "current_slice": SLICE,
        "last_batch_completed_at": NOW,
        "last_updated": NOW,
        "current_batch": BATCH,
        "catalog_entries": len(actions),
        "capability_action_count": len(actions),
        "source_count": source_count,
        "quarantine_count": quarantine_count,
        "quarantine_items": quarantine_count,
        "next_slice": NEXT_SLICE,
    })
    focus = [
        "AWS CloudFront, Cloudflare, Fastly, Google Cloud CDN, Azure CDN, HTTP caching, HTTP semantics, QUIC, and HTTP/3 for edge delivery, cache, route, and protocol patterns",
        "RFC 8216 HLS, Apple HLS, W3C Media Source Extensions, WebRTC, WebRTC Stats, and OpenTelemetry HTTP semantic conventions for streaming and real-time media telemetry",
        "Twilio Messaging and compliance documentation for messaging resources, consent, opt-out, delivery status, A2P 10DLC, sender verification, and compliance gates",
        "FCC call authentication, robocall mitigation, broadband data collection, and GSMA Open Gateway for communications-provider compliance and network API patterns",
    ]
    state["batch_42"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/telecom-cdn-streaming-compliance-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_42"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 42 - Telecommunications, media delivery, edge networks, CDN, streaming operations, and communications compliance workflows"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(text.rstrip() + f"""

{marker}

Completed: `{NOW}`

Research slice: {SLICE}.

New actions added: {len(ACTIONS)}.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/telecom-cdn-streaming-compliance-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/telecom-cdn-streaming-compliance-worker-actions.md`.
- Added `use-cases/telecom-cdn-streaming-compliance.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- CDN purge, invalidation, edge deployment, route shift, and firewall changes
  need path/scope, idempotency, cache semantics, blast-radius, rollback, and
  approval receipts.
- Streaming manifests, low-latency delivery, ad markers, and player QoE need
  standards-aware validation before live or customer-facing delivery changes.
- WebRTC and player telemetry should be normalized with schema, sampling,
  privacy, device, region, and threshold context before incident claims.
- Messaging and communications compliance need consent, opt-out, sender, use
  case, provider authority, filing status, and human-review evidence.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No AWS, Cloudflare, Fastly, Google Cloud, Azure, Apple, Twilio, FCC, GSMA,
  CDN, edge network, streaming service, messaging account, telephone number,
  communications provider, cloud resource, paid API, secret, browser,
  container, or production delivery system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 42" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 42

Completed telecommunications, media delivery, edge networks, CDN, streaming
operations, and communications compliance workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/telecom-cdn-streaming-compliance-worker-actions.md
```

New high-fit telecom, CDN, and streaming candidates:

- `cdn.cache_purge_approval_gate`
- `cdn.edge_config_deploy_diff_gate`
- `cdn.multi_cdn_route_policy_packet`
- `cdn.http_cache_header_policy_validate`
- `edge.firewall_rule_change_gate`
- `streaming.hls_manifest_validate`
- `streaming.player_qoe_http_telemetry_packet`
- `webrtc.stats_ingest_packet`
- `messaging.sms_consent_optout_compliance_gate`
- `telecom.stir_shaken_call_auth_evidence_packet`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
    actions = [action for action in load_actions() if action.get("action_id") not in REMOVED_BATCH42_DRAFT_ACTION_IDS]
    canonical = {action["action_id"]: action for action in ACTIONS}
    updated_existing = 0
    for index, existing in enumerate(actions):
        candidate = canonical.get(existing["action_id"])
        if candidate is not None and existing != candidate:
            actions[index] = candidate
            updated_existing += 1

    existing_ids = {action["action_id"] for action in actions}
    new_actions = [action for action in ACTIONS if action["action_id"] not in existing_ids]
    actions.extend(new_actions)
    write_actions(actions)

    source_added = update_sources()
    quarantine_added = update_quarantine()
    update_pattern_files()
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()
    write_use_case_page()

    source_registry = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    quarantine = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    source_count = len(source_registry.get("sources", []))
    quarantine_count = len(quarantine.get("items", []))
    update_state(actions, quarantine_count, source_count)
    write_executive_summary(actions, quarantine_count, source_count)

    print(json.dumps({
        "batch": BATCH,
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": source_added,
        "new_quarantine": quarantine_added,
    }, indent=2))


if __name__ == "__main__":
    main()
