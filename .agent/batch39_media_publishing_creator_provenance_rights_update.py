#!/usr/bin/env python3
"""Append Batch 39 media, publishing, provenance, rights, and moderation actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T07:42:00Z"
BATCH = 39
SLICE = "media, publishing, creator ops, content provenance, rights, moderation, and editorial workflows"
NEXT_SLICE = "energy, utilities, climate, grid operations, sustainability, and environmental compliance workflows"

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
    ("wordpress.posts_api", "WordPress REST API Posts", "https://developer.wordpress.org/rest-api/reference/posts/", "WordPress", "Official post endpoint context for status, slug, title, content, authors, dates, comments, create, retrieve, update, and delete operations."),
    ("wordpress.media_api", "WordPress REST API Media", "https://developer.wordpress.org/rest-api/reference/media/", "WordPress", "Official media endpoint context for media item schemas, alt text, captions, descriptions, media type, MIME type, source URL, and media CRUD operations."),
    ("ghost.admin_api", "Ghost Admin API", "https://docs.ghost.org/admin-api/", "Ghost", "Official Ghost Admin API context for content management, posts, pages, tags, tiers, members, newsletters, images, and integrations."),
    ("contentful.cma", "Contentful Content Management API", "https://www.contentful.com/developers/docs/references/content-management-api/", "Contentful", "Official Contentful CMA context for spaces, environments, content types, entries, assets, locales, publishing, versioning, and webhooks."),
    ("sanity.content_lake_http", "Sanity Content Lake HTTP API", "https://www.sanity.io/docs/http-reference", "Sanity", "Official Content Lake HTTP API context for datasets, queries, mutations, transactions, listen, history, and media-library operations."),
    ("youtube.videos_api", "YouTube Data API Videos", "https://developers.google.com/youtube/v3/docs/videos", "Google for Developers", "Official YouTube videos resource and methods context for snippet, contentDetails, status, statistics, fileDetails, player, recordingDetails, and liveStreamingDetails."),
    ("youtube.comments_moderation", "YouTube Data API Comments Moderation", "https://developers.google.com/youtube/v3/docs/comments/setModerationStatus", "Google for Developers", "Official YouTube comment moderation context for setting moderation status, publishing held comments, and rejecting comments."),
    ("vimeo.api_reference", "Vimeo API Reference", "https://developer.vimeo.com/api/reference", "Vimeo", "Official Vimeo API reference context for video, caption, thumbnail, metadata, upload, folder, channel, album, and privacy operations."),
    ("c2pa.specification", "C2PA Content Credentials Technical Specification", "https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification.html", "C2PA", "Official C2PA specification context for manifests, claims, assertions, signatures, validation, hashes, trust model, ingredients, and asset provenance."),
    ("iptc.photo_metadata", "IPTC Photo Metadata Standard", "https://iptc.org/standards/photo-metadata/iptc-standard/", "IPTC", "Official IPTC photo metadata context for creator, credit, copyright, usage rights, description, keywords, location, and image metadata fields."),
    ("iptc.newsml_g2", "IPTC NewsML-G2", "https://iptc.org/standards/newsml-g2/", "IPTC", "Official NewsML-G2 context for exchanging text, images, video, audio, packages, item metadata, content metadata, rights, and news workflows."),
    ("schema.creative_work", "schema.org CreativeWork", "https://schema.org/CreativeWork", "Schema.org", "Schema.org CreativeWork context for authors, dates, citations, copyright, license, corrections, status, accessibility, and associated media."),
    ("schema.media_object", "schema.org MediaObject", "https://schema.org/MediaObject", "Schema.org", "Schema.org MediaObject context for media content URL, embed URL, encoding format, duration, sha256, regions, upload date, and license-related metadata."),
    ("schema.article", "schema.org Article", "https://schema.org/Article", "Schema.org", "Schema.org Article context for article/news article metadata, authorship, publishing dates, images, headlines, and publisher metadata."),
    ("creative_commons.licenses", "Creative Commons Licenses", "https://creativecommons.org/cc-licenses/", "Creative Commons", "Official Creative Commons license context for open license types, sharing conditions, attribution, noncommercial, sharealike, no derivatives, and public-domain tools."),
    ("creative_commons.rel", "Creative Commons Rights Expression Language", "https://creativecommons.org/ns", "Creative Commons", "Official CC REL context for expressing copyright and license metadata in RDF and linked-data forms."),
    ("w3c.activitypub", "W3C ActivityPub", "https://www.w3.org/TR/activitypub/", "W3C", "W3C Recommendation context for federated social publishing, inboxes, outboxes, actors, objects, create/update/delete, delivery, media upload, and security considerations."),
    ("mastodon.reports_api", "Mastodon Reports API", "https://docs.joinmastodon.org/methods/reports/", "Mastodon", "Official Mastodon reports API context for reporting accounts/statuses, report categories, comments, forwarding, and moderation workflows."),
    ("google.vision_safesearch", "Google Cloud Vision SafeSearch", "https://docs.cloud.google.com/vision/docs/detecting-safe-search", "Google Cloud", "Official SafeSearch context for detecting adult, spoof, medical, violence, and racy image likelihood categories."),
    ("w3c.web_annotation", "W3C Web Annotation Data Model", "https://www.w3.org/TR/annotation-model/", "W3C", "W3C Recommendation context for annotations, bodies, targets, motivation, selectors, states, provenance, and web publication review workflows."),
    ("google.article_structured_data", "Google Article Structured Data", "https://developers.google.com/search/docs/appearance/structured-data/article", "Google Search Central", "Official Google article structured data guidance for news, blog, and sports article rich result metadata."),
    ("google.video_structured_data", "Google Video Structured Data", "https://developers.google.com/search/docs/appearance/structured-data/video", "Google Search Central", "Official Google video structured data guidance for VideoObject, clips, broadcast events, thumbnails, duration, and upload metadata."),
    ("google.image_license_metadata", "Google Image License Metadata", "https://developers.google.com/search/docs/appearance/structured-data/image-license-metadata", "Google Search Central", "Official Google image license metadata guidance for licensable image metadata and acquisition pages."),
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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_media_publishing_provenance_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_publish_rights_moderation_or_external_platform_mutation_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "asset_or_content_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + content_or_asset_ref + source_hash + policy_version + action_scope_hash")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_publish_rights_moderation_or_asset_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["publish_or_delete_content_without_approval", "claim_rights_or_provenance_without_source_receipt", "moderate_or_report_user_without_policy_review"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "content_or_asset_ref", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub", "OpenReconciliationHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "publishing.cms_post_publish_approval_gate", "name": "CMS Post Publish Approval Gate", "cat": "human_approval_review", "score": 50, "sources": ["wordpress.posts_api", "ghost.admin_api", "contentful.cma", "sanity.content_lake_http"], "one": "Gate CMS post publication by status, slug, title, author, schedule, preview URL, revision, canonical URL, and editorial approval receipt.", "problem": "Agents must separate draft preparation from official publication across CMS platforms.", "receipts": ["cms_ref", "content_ref", "status_before", "status_after", "decision"], "forbidden": ["publish_without_editorial_approval", "change_author_slug_or_schedule_without_receipt", "skip_preview_or_revision_hash"]},
    {"id": "publishing.cms_media_asset_intake_receipt", "name": "CMS Media Asset Intake Receipt", "cat": "data_ingestion", "score": 49, "sources": ["wordpress.media_api", "contentful.cma", "sanity.content_lake_http", "iptc.photo_metadata"], "one": "Intake CMS media assets with MIME type, source URL, alt text, caption, credit, copyright, derivative sizes, and source hash receipts.", "problem": "Agents need asset provenance and accessibility fields before placing images or video in published content.", "receipts": ["asset_ref", "mime_type", "source_hash", "alt_text_status", "rights_status"], "forbidden": ["use_asset_without_source_or_rights_receipt", "drop_alt_text_or_credit", "overwrite_media_metadata_without_review"]},
    {"id": "publishing.editorial_status_transition_gate", "name": "Editorial Status Transition Gate", "cat": "workflow_orchestration", "score": 49, "sources": ["wordpress.posts_api", "ghost.admin_api", "contentful.cma", "schema.creative_work"], "one": "Control draft, pending, future, private, published, archived, corrected, and obsolete content state transitions with review and status receipts.", "problem": "Agents need explicit workflow state receipts before moving content across editorial lifecycle boundaries.", "receipts": ["content_ref", "from_status", "to_status", "reviewer_ref", "decision"], "forbidden": ["skip_required_review_state", "publish_archived_or_obsolete_content_without_review", "hide_correction_or_retraction_status"]},
    {"id": "publishing.content_model_schema_migration_packet", "name": "Content Model Schema Migration Packet", "cat": "data_validation", "score": 48, "sources": ["contentful.cma", "sanity.content_lake_http", "schema.creative_work"], "one": "Prepare content type, field, validation, locale, reference, asset, entry, and dataset schema migration packets with rollback receipts.", "problem": "Agents need schema-diff evidence before mutating structured CMS models.", "receipts": ["space_or_dataset_ref", "content_type_ref", "field_diff_count", "rollback_ref", "decision"], "forbidden": ["mutate_content_model_without_versioned_diff", "drop_locale_or_reference_field_without_review", "migrate_without_rollback_plan"]},
    {"id": "publishing.slug_canonical_url_redirect_guard", "name": "Slug Canonical URL Redirect Guard", "cat": "context_verification", "score": 48, "sources": ["wordpress.posts_api", "contentful.cma", "sanity.content_lake_http", "schema.article"], "one": "Guard slug, permalink, canonical URL, generated slug, redirect, article URL, and old-path changes with collision and SEO receipts.", "problem": "Agents need URL-change receipts to avoid broken links, duplicate canonical pages, and accidental traffic loss.", "receipts": ["content_ref", "old_url", "new_url", "collision_status", "decision"], "forbidden": ["change_slug_without_redirect_or_canonical_check", "reuse_live_slug_without_collision_review", "drop_old_url_mapping"]},
    {"id": "publishing.structured_data_article_validate", "name": "Structured Data Article Validate", "cat": "data_validation", "score": 48, "sources": ["schema.article", "schema.creative_work", "google.article_structured_data"], "one": "Validate article structured data for headline, image, author, publisher, dates, article body, corrections, accessibility, and rich-result readiness.", "problem": "Agents need machine-readable article metadata receipts before publishing or SEO handoff.", "receipts": ["article_ref", "schema_type", "required_field_status", "warning_count", "decision"], "forbidden": ["claim_structured_data_valid_without_required_fields", "fabricate_author_or_publisher_metadata", "hide_correction_or_date_mismatch"]},
    {"id": "publishing.newswire_newsml_package_normalize", "name": "Newswire NewsML Package Normalize", "cat": "document_decomposition", "score": 48, "sources": ["iptc.newsml_g2", "schema.article", "schema.media_object"], "one": "Normalize NewsML-G2 packages into item metadata, content metadata, rights, text, image, video, audio, package links, and publication receipts.", "problem": "Agents need standardized news package receipts before syndication, archiving, or downstream enrichment.", "receipts": ["package_ref", "item_count", "media_count", "rights_status", "normalization_hash"], "forbidden": ["syndicate_news_package_without_rights_or_item_metadata", "drop_embargo_or_correction_marker", "merge_unrelated_package_items"]},
    {"id": "publishing.embargo_scheduled_release_guard", "name": "Embargo Scheduled Release Guard", "cat": "workflow_orchestration", "score": 49, "sources": ["wordpress.posts_api", "ghost.admin_api", "contentful.cma"], "one": "Guard embargoed and scheduled releases by time zone, future status, preview, distribution list, lock state, and release approval receipt.", "problem": "Agents need time-aware publishing controls before releasing embargoed or scheduled content.", "receipts": ["content_ref", "scheduled_at", "timezone", "embargo_ref", "decision"], "forbidden": ["release_embargoed_content_early", "ignore_timezone_or_future_status", "notify_distribution_before_release_approval"]},
    {"id": "media.video_metadata_upload_packet", "name": "Video Metadata Upload Packet", "cat": "data_ingestion", "score": 49, "sources": ["youtube.videos_api", "vimeo.api_reference", "schema.media_object", "google.video_structured_data"], "one": "Prepare video upload metadata with title, description, tags, privacy, recording details, duration, thumbnails, embed URL, license, and publication status.", "problem": "Agents need video metadata receipts before upload, update, syndication, or campaign publishing.", "receipts": ["video_ref", "metadata_hash", "privacy_status", "license_status", "decision"], "forbidden": ["publish_video_without_privacy_or_license_receipt", "change_title_description_or_tags_without_review", "upload_without_duration_or_thumbnail_context"]},
    {"id": "media.video_caption_track_publish_gate", "name": "Video Caption Track Publish Gate", "cat": "human_approval_review", "score": 49, "sources": ["youtube.videos_api", "vimeo.api_reference", "schema.media_object"], "one": "Gate video caption and transcript publication by language, timing, format, accessibility, reviewer, version, and video association receipts.", "problem": "Agents need caption quality and accessibility review before captions become public.", "receipts": ["video_ref", "caption_ref", "language", "timing_status", "decision"], "forbidden": ["publish_captions_without_review", "overwrite_human_captions_without_diff", "mislabel_language_or_accessibility_status"]},
    {"id": "media.thumbnail_safe_search_review_packet", "name": "Thumbnail SafeSearch Review Packet", "cat": "security_compliance", "score": 48, "sources": ["google.vision_safesearch", "youtube.videos_api", "google.video_structured_data"], "one": "Review thumbnails with explicit-content likelihoods, metadata, video context, title, audience, policy thresholds, and human moderation receipt.", "problem": "Agents need preflight thumbnail safety receipts before publishing thumbnails or social previews.", "receipts": ["thumbnail_ref", "safe_search_summary", "policy_threshold_ref", "reviewer_ref", "decision"], "forbidden": ["publish_flagged_thumbnail_without_review", "treat_likelihood_as_final_truth", "hide_audience_or_policy_context"]},
    {"id": "media.asset_derivative_render_job_receipt", "name": "Asset Derivative Render Job Receipt", "cat": "workflow_orchestration", "score": 47, "sources": ["wordpress.media_api", "schema.media_object", "c2pa.specification"], "one": "Track image/video/audio derivative render jobs with source hash, derivative sizes, encoding format, duration, sha256, provenance, and retry receipts.", "problem": "Agents need deterministic render-job receipts for media resizing, transcodes, thumbnails, previews, and CDN delivery.", "receipts": ["source_asset_ref", "derivative_count", "encoding_format", "hash_manifest", "job_status"], "forbidden": ["serve_derivative_without_source_hash", "drop_provenance_or_license_metadata", "mark_render_complete_without_output_manifest"], "runtimes": ["queue_worker", "k8s_job", "cloud_function", "local_job"]},
    {"id": "creator.youtube_comment_moderation_queue", "name": "YouTube Comment Moderation Queue", "cat": "human_approval_review", "score": 49, "sources": ["youtube.comments_moderation", "youtube.videos_api"], "one": "Queue YouTube comment moderation decisions with comment ID, channel/video context, held/rejected/published status, reason, policy, and reviewer receipt.", "problem": "Agents must not publish, reject, or hide comments without moderation policy and audit evidence.", "receipts": ["comment_ref", "video_ref", "moderation_status", "policy_ref", "decision"], "forbidden": ["moderate_comment_without_policy_or_review", "bulk_reject_without_reason", "expose_private_channel_context"]},
    {"id": "creator.video_channel_content_calendar_sync", "name": "Video Channel Content Calendar Sync", "cat": "workflow_orchestration", "score": 47, "sources": ["youtube.videos_api", "vimeo.api_reference", "schema.media_object"], "one": "Sync channel video calendar items with status, publish times, privacy, asset refs, captions, thumbnails, campaign tags, and conflict receipts.", "problem": "Agents need calendar-level channel receipts before scheduling or rescheduling creator content.", "receipts": ["channel_ref", "video_count", "schedule_window", "conflict_count", "decision"], "forbidden": ["reschedule_without_owner_approval", "drop_privacy_or_caption_status", "publish_two_assets_into_same_slot_without_conflict_receipt"]},
    {"id": "creator.cross_platform_publish_packet", "name": "Cross Platform Publish Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["w3c.activitypub", "youtube.videos_api", "vimeo.api_reference", "schema.creative_work"], "one": "Prepare cross-platform publish packets for web, fediverse, video platforms, CMS, metadata, media attachments, audience, and per-platform policy receipts.", "problem": "Agents need one normalized publish plan instead of mutating each platform from free-form instructions.", "receipts": ["campaign_ref", "platform_count", "asset_count", "audience_scope", "decision"], "forbidden": ["post_to_external_platform_without_scope", "ignore_platform_specific_policy_or_privacy", "reuse_media_without_rights_receipt"]},
    {"id": "creator.community_report_triage_packet", "name": "Community Report Triage Packet", "cat": "human_approval_review", "score": 49, "sources": ["mastodon.reports_api", "w3c.activitypub", "w3c.web_annotation"], "one": "Triage community reports by account, statuses, category, comment, forward flag, linked annotations, moderation queue, and reviewer decision.", "problem": "Agents need report receipts before moderation action on social or community content.", "receipts": ["report_ref", "account_ref", "status_count", "category", "decision"], "forbidden": ["penalize_user_without_report_and_policy_review", "forward_report_without_scope", "expose_reporter_identity_unnecessarily"]},
    {"id": "provenance.c2pa_manifest_verify_receipt", "name": "C2PA Manifest Verify Receipt", "cat": "context_verification", "score": 50, "sources": ["c2pa.specification", "schema.media_object"], "one": "Verify C2PA manifests, claims, assertions, signatures, ingredients, hashes, timestamps, validation state, and trust-list context for media assets.", "problem": "Agents need tamper-evidence receipts before trusting media provenance or content credentials.", "receipts": ["asset_ref", "manifest_ref", "validation_state", "claim_hash", "decision"], "forbidden": ["claim_media_authenticity_without_manifest_validation", "hide_invalid_signature_or_hash_mismatch", "treat_absent_manifest_as_proof_of_fraud"], "secrets": False},
    {"id": "provenance.iptc_photo_metadata_validate", "name": "IPTC Photo Metadata Validate", "cat": "data_validation", "score": 49, "sources": ["iptc.photo_metadata", "schema.media_object", "google.image_license_metadata"], "one": "Validate IPTC photo metadata for creator, credit, copyright, usage terms, caption, keywords, location, source, and licensable image fields.", "problem": "Agents need photo metadata receipts before publication, syndication, licensing, or attribution.", "receipts": ["image_ref", "iptc_field_status", "rights_status", "credit_status", "decision"], "forbidden": ["publish_photo_without_credit_or_usage_review", "fabricate_creator_or_license_metadata", "strip_rights_or_location_context"]},
    {"id": "provenance.media_asset_hash_deduplicate", "name": "Media Asset Hash Deduplicate", "cat": "context_verification", "score": 48, "sources": ["schema.media_object", "c2pa.specification", "wordpress.media_api"], "one": "Deduplicate media assets with sha256, source URL, derivative hash, C2PA ingredient, MIME, dimensions, duration, and CMS asset references.", "problem": "Agents need media identity receipts before reuse, provenance comparison, or storage cleanup.", "receipts": ["asset_ref", "sha256", "duplicate_count", "ingredient_refs", "decision"], "forbidden": ["delete_or_merge_asset_without_hash_and_usage_review", "treat_derivative_as_original_without_provenance", "drop_embedded_rights_metadata"], "secrets": False},
    {"id": "rights.creative_commons_license_verify", "name": "Creative Commons License Verify", "cat": "context_verification", "score": 49, "sources": ["creative_commons.licenses", "creative_commons.rel", "schema.creative_work"], "one": "Verify Creative Commons license type, attribution, noncommercial, sharealike, no-derivatives, public-domain status, RDF markers, and source URL receipts.", "problem": "Agents need license evidence before reusing or transforming open content.", "receipts": ["work_ref", "license_url", "license_terms", "attribution_status", "decision"], "forbidden": ["reuse_content_without_license_source", "ignore_nc_sa_or_nd_terms", "fabricate_public_domain_status"], "secrets": False},
    {"id": "rights.image_license_metadata_extract", "name": "Image License Metadata Extract", "cat": "structured_extraction", "score": 48, "sources": ["google.image_license_metadata", "iptc.photo_metadata", "schema.media_object", "schema.creative_work"], "one": "Extract image license metadata, credit, copyright, acquire-license page, creator, usage terms, content URL, and hash receipts from web/CMS/image records.", "problem": "Agents need structured image-rights packets before using images in generated or published work.", "receipts": ["image_ref", "license_page", "acquire_license_page", "credit_text", "decision"], "forbidden": ["use_image_without_rights_metadata_or_review", "ignore_acquire_license_page", "strip_credit_or_copyright_notice"], "secrets": False},
    {"id": "rights.usage_rights_claim_review_gate", "name": "Usage Rights Claim Review Gate", "cat": "legal_ops", "score": 49, "sources": ["iptc.photo_metadata", "creative_commons.licenses", "schema.creative_work", "c2pa.specification"], "one": "Gate usage-rights claims by rights holder, license, attribution, territorial limits, derivatives, provenance, source evidence, and reviewer decision.", "problem": "Agents need legal review gates before asserting that content can be used, transformed, licensed, or redistributed.", "receipts": ["asset_ref", "rights_holder_ref", "license_ref", "scope_limits", "decision"], "forbidden": ["assert_usage_rights_without_source_evidence", "approve_derivative_use_against_license_terms", "ignore_territory_or_expiration_limits"]},
    {"id": "moderation.media_safe_search_preflight", "name": "Media SafeSearch Preflight", "cat": "security_compliance", "score": 48, "sources": ["google.vision_safesearch", "schema.media_object"], "one": "Run media safety preflight packets with explicit-content likelihood categories, asset metadata, audience policy, reviewer threshold, and publish decision.", "problem": "Agents need explainable safety evidence before attaching or publishing user-provided visual media.", "receipts": ["asset_ref", "likelihood_summary", "audience_policy_ref", "threshold_ref", "decision"], "forbidden": ["auto_publish_flagged_media_without_review", "use_safesearch_as_sole_final_judgment", "ignore_context_or_appeal_path"]},
    {"id": "moderation.federated_abuse_report_packet", "name": "Federated Abuse Report Packet", "cat": "security_compliance", "score": 48, "sources": ["mastodon.reports_api", "w3c.activitypub"], "one": "Prepare federated abuse report packets with actor, object/status refs, category, comment, forwarding scope, remote instance, and moderation receipt.", "problem": "Agents need federation-aware evidence before sending or acting on community abuse reports.", "receipts": ["actor_ref", "object_ref", "remote_instance", "category", "decision"], "forbidden": ["forward_abuse_report_without_scope", "block_or_suspend_without_review", "leak_reporter_or_private_context"]},
    {"id": "editorial.annotation_fact_check_review_packet", "name": "Editorial Annotation Fact Check Review Packet", "cat": "context_verification", "score": 49, "sources": ["w3c.web_annotation", "schema.creative_work", "schema.article"], "one": "Create fact-check review packets with web annotations, targets, selectors, bodies, motivations, citations, correction status, and editor receipts.", "problem": "Agents need targetable evidence packets for editorial review instead of loose comments over articles and media.", "receipts": ["annotation_ref", "target_ref", "selector_ref", "citation_count", "decision"], "forbidden": ["publish_correction_or_fact_claim_without_targeted_evidence", "drop_selector_or_source_context", "treat_annotation_as_final_truth_without_editor_review"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "CMS, newsletter, video, fediverse, or social content published, unpublished, deleted, or rescheduled directly from model output without owner/editor approval, preview, revision hash, and platform-specific policy receipt", "url": URLS["wordpress.posts_api"], "reason": "Publication changes can create legal, reputational, SEO, revenue, and community impacts.", "risk": "destructive", "safe_alternative": "Use publish approval gates, preview receipts, status-transition gates, and platform-scoped human review."},
    {"item": "Media assets reused, transformed, syndicated, or redistributed without source hash, license, attribution, rights-holder, usage-scope, and provenance evidence", "url": URLS["iptc.photo_metadata"], "reason": "Media rights and attribution mistakes can create copyright, licensing, and trust failures.", "risk": "license_unclear", "safe_alternative": "Use IPTC, Creative Commons, C2PA, schema.org, and image-license metadata verification packets."},
    {"item": "C2PA or content-credentials output treated as a final truth or fraud detector without validation-state, trust-list context, missing-manifest handling, and human interpretation", "url": URLS["c2pa.specification"], "reason": "Provenance systems provide tamper-evidence and trust signals, not absolute content-truth judgments.", "risk": "unsafe", "safe_alternative": "Use C2PA manifest verification receipts with explicit validation states and review thresholds."},
    {"item": "Community comments, reports, accounts, or federated actors moderated automatically without policy, report evidence, reviewer decision, appeal/rollback path, and privacy minimization", "url": URLS["mastodon.reports_api"], "reason": "Moderation actions affect users, communities, federation relationships, and platform safety.", "risk": "privacy", "safe_alternative": "Use moderation queues, report triage packets, federation-aware abuse packets, and human review gates."},
    {"item": "SafeSearch, thumbnail, or media-safety classifier likelihoods used as the sole final publishing decision without content context, audience policy, threshold version, and review path", "url": URLS["google.vision_safesearch"], "reason": "Classifier outputs are contextual signals and can be wrong or insufficient for editorial decisions.", "risk": "unsafe", "safe_alternative": "Use media safety preflight receipts with thresholds, reviewer decisions, and appeal/escalation markers."},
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
    marker = "## Batch 39 - Media, publishing, creator ops, content provenance, rights, moderation, and editorial workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for CMS publishing, media assets, video metadata, captions, creator operations, C2PA/IPTC provenance, Creative Commons rights, structured data, ActivityPub, moderation reports, SafeSearch, and editorial annotation workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["editorial publish approval workflow", "video metadata and caption workflow", "media provenance verification workflow", "rights and license review workflow", "community moderation triage workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["CMS publish gate endpoint", "media metadata validation endpoint", "image license metadata extraction endpoint", "SafeSearch preflight endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["asset derivative render worker", "C2PA manifest verification worker", "NewsML package normalization worker", "media hash deduplication worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["editorial review packet summarizer", "rights claim evidence explainer", "content provenance validation explainer", "moderation triage rationale drafter"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["CMS publish gate MCP tool", "C2PA verifier MCP tool", "rights metadata extractor MCP tool", "moderation triage MCP tool"])
    write_json(ROOT / "catalog" / "media-publishing-creator-provenance-rights-patterns.json", {"schema": "common-capability-actions.media_publishing_creator_provenance_rights_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "media-publishing-creator-provenance-rights-worker-actions.md").write_text(f"""# Media, Publishing, Creator Ops, Provenance, Rights, And Moderation Worker Actions

Batch completed: `{NOW}`

This slice adds CMS publishing, media asset intake, editorial workflow, content
model migration, canonical URL guarding, article/video/image structured data,
NewsML package normalization, scheduled release guards, video metadata,
captions, thumbnail review, creator content calendars, cross-platform
publishing, community report triage, C2PA, IPTC, Creative Commons, image
license extraction, usage-rights review, SafeSearch, ActivityPub moderation,
and editorial annotation capability candidates.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Publishing and creator workflows need hard separation between draft planning
  and external mutations such as publish, delete, reschedule, moderate, report,
  or syndicate.
- Media provenance and rights tasks are strong CapabilityTask candidates
  because they have stable source handles, hash receipts, schemas, license
  terms, and human review gates.
- C2PA, IPTC, schema.org, Creative Commons, NewsML-G2, and Web Annotation form
  a reusable evidence spine for media and editorial workflows.
- SafeSearch and moderation APIs should be treated as signals and queues, not
  autonomous final judgment engines.

## Honest Gaps

- No package was installed and no WordPress, Ghost, Contentful, Sanity,
  YouTube, Vimeo, Google Cloud Vision, Mastodon, ActivityPub server, CMS,
  video account, moderation account, cloud resource, paid API, secret,
  browser, container, media asset, copyright claim, or publishing account was
  executed or called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local media, publishing, rights, moderation, or
  provenance integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "media-publishing-creator-provenance-rights.md"
    marker = "## Batch 39 Expansion"
    text = path.read_text() if path.exists() else "# Media / Publishing / Creator / Provenance / Rights Use Cases\n"
    if marker not in text:
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Publishing operations: CMS publish gates, status transition gates, content
  model migration packets, slug/canonical guards, structured data validation,
  NewsML package normalization, and embargo/scheduled release guards.
- Media and creator operations: media asset intake, video metadata packets,
  caption publication gates, thumbnail review, derivative render receipts,
  channel content calendar sync, and cross-platform publish packets.
- Provenance, rights, and moderation: C2PA verification, IPTC validation,
  asset hash deduplication, Creative Commons license verification, image
  license metadata extraction, usage-rights review, media safety preflight,
  federated abuse report packets, community report triage, and editorial
  annotation/fact-check review.

Primary Batch 39 report:

```text
/home/username/code_projects/common-capability-actions/reports/media-publishing-creator-provenance-rights-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: thirty-nine bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 39 added media, publishing, creator operations, content provenance,
rights, moderation, and editorial workflow actions. High-fit additions include
CMS publish approval gates, media asset intake receipts, editorial status
transition gates, structured data validation, NewsML normalization, video
metadata packets, caption publish gates, thumbnail safety review, YouTube
comment moderation queues, C2PA manifest verification, IPTC validation,
Creative Commons license verification, image license metadata extraction,
usage-rights review, federated abuse report packets, and annotation/fact-check
review packets.

Strategic finding:

Teleon should treat media and publishing systems as governed evidence planes
where stable CapabilityTasks wrap volatile CMS, video, social, rights,
metadata, provenance, and moderation APIs. The stable contract is not "publish
this" but "prove source, rights, provenance, accessibility, safety, policy,
review, and rollback state before external mutation."

No packages were installed. No WordPress, Ghost, Contentful, Sanity, YouTube,
Vimeo, Google Cloud Vision, Mastodon, ActivityPub server, CMS, video account,
moderation account, cloud resource, paid API, secret, browser, container,
media asset, copyright claim, or publishing account was used by this batch.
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
        "WordPress, Ghost, Contentful, and Sanity for CMS publishing, content models, media assets, and editorial state transitions",
        "YouTube, Vimeo, schema.org, and Google structured data for video metadata, captions, thumbnails, and rich media publication receipts",
        "C2PA, IPTC, Creative Commons, and Google image license metadata for provenance, rights, attribution, and media identity verification",
        "ActivityPub, Mastodon reports, Google Vision SafeSearch, and Web Annotation for moderation, safety preflight, federated reports, and editorial review packets",
    ]
    state["batch_39"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/media-publishing-creator-provenance-rights-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_39"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 39 - Media, publishing, creator ops, content provenance, rights, moderation, and editorial workflows"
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
- Added `catalog/media-publishing-creator-provenance-rights-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/media-publishing-creator-provenance-rights-worker-actions.md`.
- Added `use-cases/media-publishing-creator-provenance-rights.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- CMS publishing, content status, slug/canonical, embargo, and scheduled
  release operations need explicit approval, preview, revision, and rollback
  receipts.
- Media rights and provenance should preserve hashes, source URLs, IPTC, C2PA,
  schema.org, Creative Commons, license, credit, and derivative relationships.
- Video metadata, captions, thumbnails, and creator calendars need reviewable
  platform-specific packets before publication or rescheduling.
- Moderation and SafeSearch outputs should feed queues and decision packets,
  not direct autonomous account, report, comment, or publishing actions.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No WordPress, Ghost, Contentful, Sanity, YouTube, Vimeo, Google Cloud Vision,
  Mastodon, ActivityPub server, CMS, video account, moderation account, cloud
  resource, paid API, secret, browser, container, media asset, copyright claim,
  or publishing account was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 39" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 39

Completed media, publishing, creator ops, content provenance, rights,
moderation, and editorial workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/media-publishing-creator-provenance-rights-worker-actions.md
```

New high-fit media and publishing candidates:

- `publishing.cms_post_publish_approval_gate`
- `publishing.cms_media_asset_intake_receipt`
- `publishing.editorial_status_transition_gate`
- `publishing.embargo_scheduled_release_guard`
- `media.video_metadata_upload_packet`
- `media.video_caption_track_publish_gate`
- `creator.youtube_comment_moderation_queue`
- `provenance.c2pa_manifest_verify_receipt`
- `rights.creative_commons_license_verify`
- `editorial.annotation_fact_check_review_packet`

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
