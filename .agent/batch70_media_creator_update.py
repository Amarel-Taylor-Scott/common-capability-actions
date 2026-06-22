#!/usr/bin/env python3
"""Append Batch 70 media, creator economy, publishing, rights, analytics, and moderation actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T03:56:44Z"
BATCH = 70
SLICE = "media, entertainment, creator economy, publishing operations, rights management, audience analytics, and community moderation workflows"
NEXT_SLICE = "real estate, property management, construction operations, facilities maintenance, tenant services, and asset lifecycle workflows"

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

ALLOWED_CATEGORIES = {
    "data_ingestion", "document_conversion", "document_decomposition", "structured_extraction", "web_extraction",
    "browser_automation", "api_connector", "data_validation", "context_verification", "context_freshness",
    "search_retrieval", "rag_ingestion", "embeddings_indexing", "compression_context_budgeting", "code_intelligence",
    "devops_sre", "security_compliance", "finance_accounting", "hr_payroll", "customer_support",
    "sales_marketing_ops", "logistics_trade_customs", "healthcare_admin", "legal_ops", "agent_memory_state",
    "agent_sandbox_environment", "benchmark_eval_harness", "workflow_orchestration", "notification_alerting",
    "human_approval_review",
}

SOURCES = [
    ("youtube.data_videos", "YouTube Data API Videos", "https://developers.google.com/youtube/v3/docs/videos", "Google for Developers", "Official YouTube Data API context for video metadata, status, privacy, recording details, and uploads."),
    ("youtube.data_commentthreads", "YouTube Data API CommentThreads", "https://developers.google.com/youtube/v3/docs/commentThreads", "Google for Developers", "Official YouTube Data API context for comment threads, moderation-adjacent comments, and replies."),
    ("youtube.analytics_reporting", "YouTube Analytics API", "https://developers.google.com/youtube/analytics", "Google for Developers", "Official YouTube Analytics context for channel and content performance reports."),
    ("google.analytics_data", "Google Analytics Data API", "https://developers.google.com/analytics/devguides/reporting/data/v1", "Google for Developers", "Official Google Analytics Data API context for report requests, dimensions, metrics, and property analytics."),
    ("tiktok.content_posting", "TikTok Content Posting API", "https://developers.tiktok.com/doc/content-posting-api-get-started/", "TikTok for Developers", "Official TikTok context for content posting, creator authentication, and platform publishing flow."),
    ("twitch.api_reference", "Twitch API Reference", "https://dev.twitch.tv/docs/api/reference/", "Twitch Developers", "Official Twitch API context for channels, moderation, videos, clips, subscriptions, streams, ads, and events."),
    ("patreon.api", "Patreon API Documentation", "https://docs.patreon.com/", "Patreon", "Official Patreon context for members, campaigns, benefits, posts, and creator membership data."),
    ("stripe.connect", "Stripe Connect Documentation", "https://docs.stripe.com/connect", "Stripe", "Official Stripe Connect context for connected accounts, transfers, payouts, onboarding, and platform payments."),
    ("rssboard.rss2", "RSS 2.0 Specification", "https://www.rssboard.org/rss-specification", "RSS Advisory Board", "Official RSS Advisory Board context for RSS feed structure, channels, items, GUIDs, enclosures, and publication dates."),
    ("w3c.websub", "WebSub Recommendation", "https://www.w3.org/TR/websub/", "W3C", "Official W3C context for feed subscription, hub notification, and publisher/subscriber updates."),
    ("schema.mediaobject", "Schema.org MediaObject", "https://schema.org/MediaObject", "Schema.org", "Official Schema.org context for media metadata including encoding, captions, thumbnails, duration, embed URLs, and licensing."),
    ("c2pa.spec", "C2PA Technical Specification", "https://spec.c2pa.org/specifications/specifications/2.1/specs/C2PA_Specification.html", "C2PA", "Official C2PA context for content provenance manifests, assertions, ingredients, signatures, and validation."),
    ("iptc.photo_metadata", "IPTC Photo Metadata Standard", "https://iptc.org/standards/photo-metadata/", "IPTC", "Official IPTC context for photo metadata, creator, copyright, credit, licensing, and description fields."),
    ("isrc.standard", "ISRC Standard", "https://isrc.ifpi.org/isrc-standard", "IFPI", "Official ISRC context for identifying sound recordings and music video recordings."),
    ("ddex.ern", "DDEX Electronic Release Notification", "https://kb.ddex.net/implementing-each-standard/best-practices-for-all-ddex-standards/electronic-release-notification-message-suite-standard-ern", "DDEX", "Official DDEX knowledge-base context for ERN release metadata exchange."),
    ("copyright.dmca_512", "U.S. Copyright Office DMCA Section 512", "https://www.copyright.gov/512/", "U.S. Copyright Office", "Official copyright context for service provider safe harbors, takedown and counter-notice process, and related studies/resources."),
    ("copyright.dmca_directory", "U.S. Copyright Office DMCA Designated Agent Directory", "https://www.copyright.gov/dmca-directory/", "U.S. Copyright Office", "Official context for DMCA designated agent records."),
    ("discord.auto_moderation", "Discord Auto Moderation Resource", "https://discord.com/developers/docs/resources/auto-moderation", "Discord Developer Documentation", "Official Discord context for auto moderation rules, triggers, actions, events, and exemptions."),
    ("reddit.api", "Reddit API Documentation", "https://www.reddit.com/dev/api/", "Reddit", "Official Reddit API context for listings, moderation actions, reports, subreddit queues, and user/content operations."),
    ("mastodon.reports", "Mastodon Reports API", "https://docs.joinmastodon.org/methods/reports/", "Mastodon", "Official Mastodon API context for filing and reviewing reports in federated communities."),
    ("w3c.activitypub", "ActivityPub Recommendation", "https://www.w3.org/TR/activitypub/", "W3C", "Official W3C context for federated social objects, actors, inbox/outbox, activities, and delivery."),
    ("ticketmaster.discovery_api", "Ticketmaster Discovery API", "https://developer.ticketmaster.com/products-and-docs/apis/discovery-api/v2/", "Ticketmaster", "Official Ticketmaster Discovery API context for events, attractions, venues, classifications, dates, and ticketing links."),
    ("meta.graph_api", "Meta Graph API", "https://developers.facebook.com/docs/graph-api/", "Meta for Developers", "Official Meta Graph API context for social objects, pages, media, insights-adjacent platform access, and permissions."),
    ("instagram.insights", "Instagram Insights API", "https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login/insights", "Meta for Developers", "Official Instagram context for insight metrics and creator/business account reporting."),
    ("iab.podcast_measurement", "IAB Podcast Measurement Guidelines", "https://iabtechlab.com/standards/podcast-measurement-guidelines/", "IAB Tech Lab", "Official IAB Tech Lab context for podcast measurement, downloads, filtering, and reporting guidance."),
    ("ftc.endorsements", "FTC Endorsements, Influencers, and Reviews", "https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews", "FTC", "Official FTC business guidance context for influencer endorsements, sponsorship disclosures, testimonials, and reviews."),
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
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_media_creator_rights_analytics_moderation_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_platform_publish_rights_payment_or_moderation_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "content_creator_asset_or_community_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + creator_content_asset_rights_or_community_ref + normalized_record_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_media_refresh_with_same_idempotency_key_and_source_hash")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_media_creator_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "publish_monetize_remove_or_distribute_content_without_rights_policy_and_review_receipts",
                "change_creator_payment_membership_or_entitlement_without_authoritative_source_and_approval",
                "moderate_or_export_community_data_without_policy_privacy_and_appeal_receipts",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "content_or_creator_ref", "scope_ref", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "creator.account_payout_compliance_packet", "name": "Creator Account Payout Compliance Packet", "cat": "finance_accounting", "score": 50, "sources": ["stripe.connect", "patreon.api"], "one": "Gate creator payouts with connected account, onboarding state, tax/identity status references, balance, transfer/payout method, hold reason, and approval.", "problem": "Agents need payout receipts before moving creator funds or telling creators payment status.", "receipts": ["creator_ref", "connected_account_ref", "payout_ref", "compliance_status", "decision"], "forbidden": ["initiate_or_claim_payout_without_account_and_compliance_receipts", "store_raw_payment_or_tax_data", "hide_hold_refund_or_dispute"]},
    {"id": "creator.membership_entitlement_sync_packet", "name": "Creator Membership Entitlement Sync Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["patreon.api", "stripe.connect"], "one": "Sync creator membership entitlements with tier, benefit, payment state, access window, revocation, platform source, and support note.", "problem": "Agents need entitlement receipts before granting member-only access or removing benefits.", "receipts": ["member_ref", "tier_ref", "benefit_ref", "access_window", "decision"], "forbidden": ["grant_or_revoke_benefit_without_membership_and_payment_receipt", "expose_member_private_data", "ignore_grace_period_or_refund"]},
    {"id": "creator.sponsor_disclosure_review_packet", "name": "Sponsor Disclosure Review Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.endorsements", "youtube.data_videos", "tiktok.content_posting"], "one": "Review sponsored content with sponsor, material connection, disclosure placement, platform copy, affiliate links, approval, and publication channel.", "problem": "Agents need sponsorship receipts before scheduling or publishing creator endorsements.", "receipts": ["content_ref", "sponsor_ref", "disclosure_status", "platform_ref", "decision"], "forbidden": ["publish_sponsored_content_without_clear_disclosure_review", "hide_affiliate_or_material_connection", "alter_disclosure_after_approval"]},
    {"id": "creator.platform_policy_preflight_packet", "name": "Creator Platform Policy Preflight Packet", "cat": "security_compliance", "score": 48, "sources": ["youtube.data_videos", "tiktok.content_posting", "twitch.api_reference"], "one": "Check creator uploads against platform status, privacy, category, age/audience policy, tags, live/channel constraints, and reviewer decision.", "problem": "Agents need policy receipts before cross-posting content to creator platforms.", "receipts": ["content_ref", "platform_ref", "policy_result", "privacy_status", "decision"], "forbidden": ["publish_to_platform_without_policy_and_audience_review", "mislabel_privacy_age_or_category", "skip_platform_specific_constraints"]},
    {"id": "publishing.rss_feed_release_packet", "name": "RSS Feed Release Packet", "cat": "data_validation", "score": 49, "sources": ["rssboard.rss2", "w3c.websub", "schema.mediaobject"], "one": "Validate feed releases with channel metadata, item GUIDs, publication dates, enclosures, media metadata, hub notification, and freshness receipt.", "problem": "Agents need feed receipts before syndicating articles, podcasts, or media updates.", "receipts": ["feed_ref", "item_count", "guid_status", "hub_status", "decision"], "forbidden": ["publish_feed_without_guid_enclosure_and_date_validation", "notify_hub_for_unreviewed_item", "reuse_guid_for_distinct_content"]},
    {"id": "publishing.editorial_correction_retraction_packet", "name": "Editorial Correction Retraction Packet", "cat": "human_approval_review", "score": 50, "sources": ["schema.mediaobject", "rssboard.rss2", "c2pa.spec"], "one": "Prepare correction/retraction receipts with original item, corrected content, reason, editor approval, feed/update propagation, and provenance update.", "problem": "Agents need correction receipts before modifying published editorial records.", "receipts": ["content_ref", "correction_ref", "editor_ref", "propagation_status", "decision"], "forbidden": ["alter_or_retract_published_content_without_editorial_approval", "hide_correction_reason_or_timestamp", "break_feed_or_provenance_history"]},
    {"id": "publishing.paywall_entitlement_access_packet", "name": "Paywall Entitlement Access Packet", "cat": "security_compliance", "score": 49, "sources": ["patreon.api", "stripe.connect"], "one": "Gate paywalled content access with subscriber/member state, entitlement, product, payment/refund caveats, expiration, and support escalation.", "problem": "Agents need entitlement receipts before granting or denying paid content access.", "receipts": ["user_ref", "content_ref", "entitlement_ref", "access_status", "decision"], "forbidden": ["grant_or_deny_paywall_access_without_membership_payment_receipt", "expose_member_status", "ignore_refund_or_cancellation"]},
    {"id": "publishing.syndication_partner_feed_packet", "name": "Syndication Partner Feed Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["rssboard.rss2", "w3c.websub", "w3c.activitypub"], "one": "Prepare partner syndication feeds with allowed items, embargo, canonical URLs, licensing notes, transport/hub status, and partner acknowledgement.", "problem": "Agents need syndication receipts before distributing content to partners or federated channels.", "receipts": ["partner_ref", "feed_ref", "item_count", "license_status", "decision"], "forbidden": ["syndicate_content_without_partner_scope_and_license_receipt", "break_embargo_or_canonical_policy", "hide_failed_delivery_ack"]},
    {"id": "publishing.content_provenance_disclosure_packet", "name": "Content Provenance Disclosure Packet", "cat": "security_compliance", "score": 49, "sources": ["c2pa.spec", "schema.mediaobject", "iptc.photo_metadata"], "one": "Attach provenance disclosure with asset ingredients, editing assertions, creator/credit fields, manifest status, platform support, and reviewer decision.", "problem": "Agents need provenance receipts before publishing edited media or AI-assisted content disclosures.", "receipts": ["asset_ref", "manifest_ref", "ingredient_count", "credit_status", "decision"], "forbidden": ["claim_provenance_without_manifest_or_metadata_receipt", "strip_creator_or_credit_fields_without_review", "hide_ai_or_editing_disclosure_when_required"]},
    {"id": "rights.c2pa_manifest_validation_packet", "name": "C2PA Manifest Validation Packet", "cat": "context_verification", "score": 49, "sources": ["c2pa.spec", "iptc.photo_metadata"], "one": "Validate C2PA manifests with signatures, assertions, ingredients, claim generator, thumbnail/hash checks, trust result, and caveats.", "problem": "Agents need C2PA receipts before trusting, transforming, or redistributing provenance-bearing assets.", "receipts": ["asset_ref", "manifest_ref", "signature_status", "ingredient_count", "decision"], "forbidden": ["trust_asset_provenance_without_manifest_validation", "drop_invalid_signature_caveat", "redistribute_asset_after_failed_validation_without_review"]},
    {"id": "rights.photo_metadata_credit_packet", "name": "Photo Metadata Credit Packet", "cat": "data_validation", "score": 48, "sources": ["iptc.photo_metadata", "schema.mediaobject"], "one": "Extract photo credit and licensing metadata with creator, copyright notice, licensor, usage terms, location, caption, and required attribution.", "problem": "Agents need metadata receipts before reusing photos in articles, thumbnails, campaigns, or reports.", "receipts": ["asset_ref", "creator_ref", "license_ref", "credit_status", "decision"], "forbidden": ["publish_photo_without_credit_and_license_receipt", "strip_or_overwrite_rights_metadata", "reuse_restricted_image_outside_scope"]},
    {"id": "rights.music_isrc_registration_packet", "name": "Music ISRC Registration Packet", "cat": "data_validation", "score": 48, "sources": ["isrc.standard", "ddex.ern"], "one": "Prepare ISRC registration evidence with recording, artist, title, version, duration, registrant, release linkage, and duplicate check.", "problem": "Agents need ISRC receipts before release delivery, royalty tracking, or catalog ingestion.", "receipts": ["recording_ref", "isrc_ref", "artist_ref", "duplicate_status", "decision"], "forbidden": ["assign_or_claim_isrc_without_recording_and_registrant_receipt", "reuse_isrc_for_distinct_recording", "hide_version_or_duplicate_conflict"]},
    {"id": "rights.ddex_release_delivery_packet", "name": "DDEX Release Delivery Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["ddex.ern", "isrc.standard"], "one": "Validate DDEX release delivery with release, sound recordings, contributors, identifiers, territories, usage terms, resources, and recipient acknowledgement.", "problem": "Agents need release-delivery receipts before sending music/media metadata to DSPs or partners.", "receipts": ["release_ref", "recording_count", "territory_count", "delivery_status", "decision"], "forbidden": ["deliver_release_without_identifier_rights_and_territory_receipts", "hide_rejected_or_partial_delivery", "ship_wrong_contributor_or_usage_terms"]},
    {"id": "rights.dmca_takedown_counter_notice_packet", "name": "DMCA Takedown Counter-Notice Packet", "cat": "legal_ops", "score": 50, "sources": ["copyright.dmca_512", "copyright.dmca_directory"], "one": "Assemble DMCA takedown or counter-notice packets with claimant, work, URL, statement, designated agent, timestamps, response path, and reviewer approval.", "problem": "Agents need DMCA receipts before removing, restoring, or responding to disputed content.", "receipts": ["notice_ref", "work_ref", "url_count", "agent_ref", "decision"], "forbidden": ["remove_or_restore_content_without_notice_counter_notice_and_review", "expose_private_claimant_data", "miss_response_deadline_or_agent_requirement"]},
    {"id": "rights.content_claim_dispute_packet", "name": "Content Claim Dispute Packet", "cat": "human_approval_review", "score": 49, "sources": ["copyright.dmca_512", "youtube.data_videos"], "one": "Prepare content-claim dispute evidence with asset, claimant, policy, usage rationale, license, monetization impact, deadlines, and reviewer decision.", "problem": "Agents need claim-dispute receipts before disputing, accepting, or escalating rights claims.", "receipts": ["claim_ref", "asset_ref", "license_ref", "deadline", "decision"], "forbidden": ["dispute_or_accept_claim_without_license_and_policy_review", "hide_monetization_or_deadline_impact", "fabricate_fair_use_or_permission"]},
    {"id": "audience.youtube_channel_analytics_packet", "name": "YouTube Channel Analytics Packet", "cat": "data_ingestion", "score": 49, "sources": ["youtube.analytics_reporting", "youtube.data_videos"], "one": "Ingest channel/video analytics with dimensions, metrics, date range, content IDs, privacy thresholds, comparison period, and report caveats.", "problem": "Agents need analytics receipts before optimizing content calendars or sponsorship reports.", "receipts": ["channel_ref", "date_range", "metric_count", "privacy_threshold_status", "decision"], "forbidden": ["report_channel_performance_without_metric_dimension_and_date_receipts", "hide_sampling_or_privacy_threshold", "mix_channels_or_timezones"]},
    {"id": "audience.web_content_performance_packet", "name": "Web Content Performance Packet", "cat": "data_ingestion", "score": 48, "sources": ["google.analytics_data", "schema.mediaobject"], "one": "Summarize web content performance with property, page/content ID, dimensions, metrics, events/conversions, date range, filters, and caveats.", "problem": "Agents need web analytics receipts before SEO, editorial, or campaign recommendations.", "receipts": ["property_ref", "content_ref", "date_range", "metric_count", "decision"], "forbidden": ["claim_content_performance_without_property_date_and_filter_receipts", "hide_thresholding_or_sampling_caveat", "mix_distinct_content_ids"]},
    {"id": "audience.creator_revenue_snapshot_packet", "name": "Creator Revenue Snapshot Packet", "cat": "finance_accounting", "score": 48, "sources": ["patreon.api", "stripe.connect", "twitch.api_reference"], "one": "Snapshot creator revenue across memberships, payouts, platform earnings, refunds, disputes, fees, and period boundaries with reconciliation status.", "problem": "Agents need revenue receipts before forecasting, sponsor reporting, or creator finance summaries.", "receipts": ["creator_ref", "period_ref", "revenue_source_count", "reconciliation_status", "decision"], "forbidden": ["publish_revenue_snapshot_without_source_and_reconciliation_receipts", "hide_refund_fee_or_dispute", "mix_gross_net_or_period_boundaries"]},
    {"id": "audience.social_insights_snapshot_packet", "name": "Social Insights Snapshot Packet", "cat": "data_ingestion", "score": 48, "sources": ["meta.graph_api", "instagram.insights", "tiktok.content_posting"], "one": "Collect social insights with platform/account, media/post IDs, metrics, time window, permission scope, API caveats, and aggregation receipt.", "problem": "Agents need social-insights receipts before cross-platform audience summaries.", "receipts": ["account_ref", "platform_ref", "date_range", "metric_count", "decision"], "forbidden": ["compare_social_metrics_without_scope_date_and_platform_caveats", "store_unapproved_audience_data", "hide_permission_or_threshold_gap"]},
    {"id": "audience.podcast_feed_download_packet", "name": "Podcast Feed Download Packet", "cat": "data_validation", "score": 48, "sources": ["rssboard.rss2", "iab.podcast_measurement"], "one": "Validate podcast performance packets with feed item GUID, enclosure, user-agent/IP filtering policy, download counts, period, and measurement caveats.", "problem": "Agents need podcast measurement receipts before sponsor or audience reporting.", "receipts": ["feed_ref", "episode_ref", "download_count", "measurement_policy", "decision"], "forbidden": ["report_downloads_without_feed_guid_and_measurement_policy", "hide_filtering_or_bot_caveat", "mix_unique_and_total_downloads"]},
    {"id": "community.reddit_modqueue_triage_packet", "name": "Reddit Modqueue Triage Packet", "cat": "human_approval_review", "score": 49, "sources": ["reddit.api"], "one": "Triage modqueue items with subreddit, post/comment, report reasons, user context, rule reference, action candidate, appeal notes, and moderator decision.", "problem": "Agents need modqueue receipts before removing, approving, locking, or escalating Reddit community content.", "receipts": ["subreddit_ref", "thing_ref", "report_count", "rule_ref", "decision"], "forbidden": ["remove_or_approve_without_rule_and_moderator_receipt", "expose_reporter_identity", "ignore_appeal_or_context"]},
    {"id": "community.discord_automod_rule_packet", "name": "Discord AutoMod Rule Packet", "cat": "security_compliance", "score": 49, "sources": ["discord.auto_moderation"], "one": "Review Discord auto moderation rules with trigger type, actions, exemptions, channels, roles, alerting, event receipts, and rollback plan.", "problem": "Agents need AutoMod receipts before changing community enforcement rules.", "receipts": ["guild_ref", "rule_ref", "trigger_type", "action_count", "decision"], "forbidden": ["change_automod_rule_without_scope_exemption_and_rollback_receipts", "overblock_without_review", "hide_alert_channel_or_action"]},
    {"id": "community.twitch_automod_unban_packet", "name": "Twitch AutoMod Unban Packet", "cat": "human_approval_review", "score": 48, "sources": ["twitch.api_reference"], "one": "Prepare Twitch moderation packets with channel, user, AutoMod/message context, ban/timeout status, unban request, moderator note, and decision.", "problem": "Agents need Twitch moderation receipts before acting on bans, timeouts, or unban requests.", "receipts": ["channel_ref", "user_ref", "moderation_event_ref", "request_status", "decision"], "forbidden": ["ban_unban_or_timeout_without_moderator_policy_receipt", "leak_private_moderation_context", "ignore_prior_actions_or_appeal"]},
    {"id": "community.federated_report_appeal_packet", "name": "Federated Report Appeal Packet", "cat": "human_approval_review", "score": 48, "sources": ["mastodon.reports", "w3c.activitypub"], "one": "Handle federated moderation appeals with local/remote actor, object, report, forwarding scope, moderation action, appeal evidence, and reviewer decision.", "problem": "Agents need federation-aware receipts before reversing or escalating moderation actions across instances.", "receipts": ["report_ref", "actor_ref", "object_ref", "remote_instance", "decision"], "forbidden": ["reverse_or_forward_report_without_scope_and_review", "leak_reporter_or_private_context", "misapply_local_policy_to_remote_instance"]},
    {"id": "entertainment.ticketed_event_listing_packet", "name": "Ticketed Event Listing Packet", "cat": "data_validation", "score": 48, "sources": ["ticketmaster.discovery_api", "schema.mediaobject"], "one": "Validate event listings with venue, attraction, dates, timezone, ticket URL, classifications, sale windows, media assets, accessibility notes, and update receipt.", "problem": "Agents need event-listing receipts before publishing calendars, promos, or entertainment recommendations.", "receipts": ["event_ref", "venue_ref", "date_status", "ticket_url_status", "decision"], "forbidden": ["publish_event_without_date_venue_ticket_and_source_receipts", "hide_cancelled_postponed_or_timezone_context", "reuse_unlicensed_event_media"]},
]

QUARANTINE = [
    {"item": "creator payout, membership, entitlement, benefit, sponsorship, or platform publish action performed without account/payment status, policy, disclosure, and approval receipts", "url": URLS["stripe.connect"], "reason": "Creator workflows can move money, grant paid access, or create advertising and endorsement risk.", "risk": "unsafe", "safe_alternative": "Use creator payout, membership entitlement, sponsor disclosure, platform policy, and benefit-delivery packets."},
    {"item": "RSS, WebSub, syndication, correction, paywall, or provenance publication completed without GUID, canonical, embargo, rights, provenance, partner, and editorial review receipts", "url": URLS["rssboard.rss2"], "reason": "Publishing automation can permanently distribute incorrect or rights-restricted content.", "risk": "unsafe", "safe_alternative": "Use RSS release, editorial correction, paywall entitlement, syndication, and provenance disclosure packets."},
    {"item": "media, music, photo, C2PA, DDEX, ISRC, DMCA, or content-claim action trusted or executed without rights holder, metadata, license, manifest, identifier, deadline, and reviewer evidence", "url": URLS["c2pa.spec"], "reason": "Rights and provenance mistakes can create copyright, attribution, monetization, and trust failures.", "risk": "unsafe", "safe_alternative": "Use C2PA manifest, photo metadata, ISRC, DDEX, DMCA, and content-claim packets."},
    {"item": "audience, revenue, social, YouTube, podcast, or web analytics reported without account scope, metric/dimension/date definitions, thresholds, source caveats, and reconciliation receipts", "url": URLS["youtube.analytics_reporting"], "reason": "Analytics claims can mislead sponsors, creators, editors, or advertisers if measurement caveats are hidden.", "risk": "privacy", "safe_alternative": "Use YouTube analytics, web content performance, creator revenue, social insights, and podcast measurement packets."},
    {"item": "Reddit, Discord, Twitch, Mastodon, or federated community moderation action taken without policy, report, context, permission scope, appeal path, and moderator review receipts", "url": URLS["discord.auto_moderation"], "reason": "Community moderation changes affect user rights, safety, privacy, and platform trust.", "risk": "privacy", "safe_alternative": "Use Reddit modqueue, Discord AutoMod, Twitch moderation, and federated appeal packets."},
]


def validate_specs() -> None:
    invalid = sorted({str(spec["cat"]) for spec in SPECS if str(spec["cat"]) not in ALLOWED_CATEGORIES})
    if invalid:
        raise SystemExit(f"invalid categories: {invalid}")


def actions_from_specs() -> list[dict[str, object]]:
    validate_specs()
    return [make_action(spec) for spec in SPECS]


ACTIONS = actions_from_specs()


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
    marker = "## Batch 70 - Media, entertainment, creator economy, publishing operations, rights management, audience analytics, and community moderation workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for creator payouts/memberships, platform publishing, RSS/WebSub syndication, provenance, media rights, analytics, community moderation, and event listings.\n\n{rows}\n")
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
    patterns = [str(action["display_name"]) for action in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["creator payout membership workflow", "RSS WebSub publishing workflow", "media rights claim workflow", "audience analytics aggregation workflow", "community moderation appeal workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["creator entitlement sync endpoint", "RSS feed validation endpoint", "C2PA manifest validation endpoint", "YouTube analytics snapshot endpoint", "Discord AutoMod review endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["DDEX release delivery worker", "podcast measurement worker", "social insights aggregation worker", "modqueue triage worker", "DMCA deadline monitor worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["sponsor disclosure reviewer", "editorial correction rationale writer", "rights claim evidence summarizer", "analytics caveat explainer", "moderation appeal reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["creator payout MCP tool", "RSS publishing MCP tool", "media rights MCP tool", "audience analytics MCP tool", "community moderation MCP tool"])
    write_json(ROOT / "catalog" / "media-creator-publishing-rights-analytics-moderation-patterns.json", {"schema": "common-capability-actions.media_creator_publishing_rights_analytics_moderation_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "media-creator-publishing-rights-analytics-moderation-worker-actions.md").write_text(f"""# Media, Entertainment, Creator Economy, Publishing, Rights, Audience Analytics, And Community Moderation Worker Actions

Batch completed: `{NOW}`

This slice adds creator payouts, memberships, sponsor disclosure, platform
policy preflight, benefit delivery, RSS/WebSub publishing, editorial
corrections, paywall entitlements, syndication, provenance disclosure, C2PA,
photo metadata, ISRC, DDEX, DMCA, content-claim disputes, YouTube/web/social
analytics, creator revenue, podcast measurement, Reddit/Discord/Twitch
moderation, federated appeals, and ticketed event listing workflows.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Creator operations combine payments, member entitlements, sponsorship
  disclosures, platform policy, benefits, and support evidence.
- Publishing workflows need GUIDs, canonical URLs, WebSub delivery, paywall
  entitlements, correction history, syndication scopes, and provenance receipts.
- Media rights workflows need C2PA, IPTC, ISRC, DDEX, DMCA, claim deadlines,
  license scope, territories, attribution, and reviewer receipts.
- Analytics and moderation workflows need account scope, metric definitions,
  privacy thresholds, policy rules, appeal paths, and platform-specific caveats.

## Honest Gaps

- No package was installed and no YouTube, Google Analytics, TikTok, Twitch,
  Patreon, Stripe, Discord, Reddit, Mastodon, Ticketmaster, Meta, Instagram,
  cloud resource, paid API, secret, browser, container, or production media
  platform was executed or called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any local media integration is
  configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "media-creator-publishing-rights-analytics-moderation.md"
    marker = "## Batch 70 Expansion"
    text = path.read_text() if path.exists() else "# Media / Creator / Publishing / Rights / Analytics / Moderation Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Creator operations: payout compliance, memberships, benefit delivery,
  sponsorship disclosure, platform policy, and member support.
- Publishing operations: RSS/WebSub releases, editorial correction/retraction,
  paywall access, partner syndication, content provenance, and event listings.
- Rights management: C2PA manifests, IPTC photo metadata, ISRC, DDEX release
  delivery, DMCA takedowns/counter-notices, and content-claim disputes.
- Audience and moderation: YouTube/web/social analytics, creator revenue,
  podcast measurement, Reddit modqueue, Discord AutoMod, Twitch moderation,
  and federated report appeals.

Representative Batch 70 action IDs:

{action_ids}

Primary Batch 70 report:

```text
/home/username/code_projects/common-capability-actions/reports/media-creator-publishing-rights-analytics-moderation-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: seventy bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 70 added media, entertainment, creator economy, publishing operations,
rights management, audience analytics, and community moderation workflow
actions. High-fit additions include creator payout compliance, membership
entitlement sync, sponsor disclosure, platform policy preflight, benefit
delivery, RSS feed releases, editorial corrections/retractions, paywall
entitlements, syndication, provenance disclosures, C2PA manifest validation,
photo metadata credits, music ISRC registration, DDEX release delivery, DMCA
takedown/counter-notice packets, content-claim disputes, YouTube analytics,
web content performance, creator revenue, social insights, podcast
measurement, Reddit modqueue triage, Discord AutoMod review, Twitch moderation
appeals, federated appeals, and ticketed event listings.

Strategic finding:

Teleon should treat media automation as rights-, policy-, and platform-caveat
workflow. Agents need payment/member/account source records, sponsorship
disclosures, platform-specific policy receipts, feed and syndication evidence,
provenance manifests, rights metadata, analytics metric definitions,
measurement caveats, moderation policy, and appeal receipts before publishing,
monetizing, removing, syndicating, or reporting content.

No packages were installed. No media, creator, analytics, moderation, payment,
cloud, paid API, secret, browser, container, or production system was used by
this batch.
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
        "action_count": len(actions),
        "capability_action_count": len(actions),
        "source_count": source_count,
        "quarantine_count": quarantine_count,
        "quarantine_items": quarantine_count,
        "next_slice": NEXT_SLICE,
    })
    focus = [
        "YouTube, Google Analytics, TikTok, Twitch, Patreon, Stripe, RSS, WebSub, Schema.org, C2PA, IPTC, ISRC, DDEX, U.S. Copyright Office, Discord, Reddit, Mastodon, ActivityPub, Ticketmaster, Meta, Instagram, IAB, and FTC official sources",
        "Media workflows covering creator payouts, member entitlements, benefits, sponsorships, publishing, syndication, paywalls, provenance, rights, analytics, podcast measurement, moderation, and event listings",
        "Governance constraints covering creator payments, disclosure, platform policy, rights metadata, DMCA process, analytics caveats, privacy thresholds, community policy, and appeal paths",
    ]
    state["batch_70"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/media-creator-publishing-rights-analytics-moderation-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_70"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 70 - Media, entertainment, creator economy, publishing operations, rights management, audience analytics, and community moderation workflows"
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
- Added `catalog/media-creator-publishing-rights-analytics-moderation-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/media-creator-publishing-rights-analytics-moderation-worker-actions.md`.
- Added `use-cases/media-creator-publishing-rights-analytics-moderation.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Creator economy automation needs payout, entitlement, sponsorship,
  platform-policy, benefit, refund, and support receipts.
- Publishing automation needs feed, canonical, embargo, correction,
  provenance, paywall, syndication, and partner delivery receipts.
- Rights automation needs C2PA, IPTC, ISRC, DDEX, DMCA, claim, license,
  territory, attribution, and deadline receipts.
- Analytics and moderation automation need metric/dimension definitions,
  privacy thresholds, measurement caveats, rule evidence, permission scope,
  appeal paths, and reviewer decisions.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No media platform, creator platform, payment provider, analytics provider,
  community platform, cloud resource, paid API, secret, browser, container, or
  production system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 70" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 70

Completed media, entertainment, creator economy, publishing operations, rights
management, audience analytics, and community moderation workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/media-creator-publishing-rights-analytics-moderation-worker-actions.md
```

New high-fit media candidates:

- `creator.account_payout_compliance_packet`
- `creator.sponsor_disclosure_review_packet`
- `publishing.editorial_correction_retraction_packet`
- `publishing.content_provenance_disclosure_packet`
- `rights.c2pa_manifest_validation_packet`
- `rights.ddex_release_delivery_packet`
- `rights.dmca_takedown_counter_notice_packet`
- `audience.youtube_channel_analytics_packet`
- `community.discord_automod_rule_packet`
- `entertainment.ticketed_event_listing_packet`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
    actions = load_actions()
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
    actions = sorted(actions, key=lambda item: item["action_id"])

    added_sources = update_sources()
    added_quarantine = update_quarantine()
    update_pattern_files()
    write_actions(actions)
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()
    write_use_case_page()

    source_count = len(read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})["sources"])
    quarantine_count = len(read_json(ROOT / "catalog" / "quarantine.json", {"items": []})["items"])
    write_executive_summary(actions, quarantine_count, source_count)
    update_state(actions, quarantine_count, source_count)

    print(json.dumps({
        "batch": BATCH,
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": added_sources,
        "new_quarantine": added_quarantine,
    }, indent=2))


if __name__ == "__main__":
    main()
