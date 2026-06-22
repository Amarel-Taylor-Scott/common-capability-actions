# Media, Publishing, Creator Ops, Provenance, Rights, And Moderation Worker Actions

Batch completed: `2026-06-10T07:42:00Z`

This slice adds CMS publishing, media asset intake, editorial workflow, content
model migration, canonical URL guarding, article/video/image structured data,
NewsML package normalization, scheduled release guards, video metadata,
captions, thumbnail review, creator content calendars, cross-platform
publishing, community report triage, C2PA, IPTC, Creative Commons, image
license extraction, usage-rights review, SafeSearch, ActivityPub moderation,
and editorial annotation capability candidates.

## Sources

- WordPress REST API Posts: https://developer.wordpress.org/rest-api/reference/posts/
- WordPress REST API Media: https://developer.wordpress.org/rest-api/reference/media/
- Ghost Admin API: https://docs.ghost.org/admin-api/
- Contentful Content Management API: https://www.contentful.com/developers/docs/references/content-management-api/
- Sanity Content Lake HTTP API: https://www.sanity.io/docs/http-reference
- YouTube Data API Videos: https://developers.google.com/youtube/v3/docs/videos
- YouTube Data API Comments Moderation: https://developers.google.com/youtube/v3/docs/comments/setModerationStatus
- Vimeo API Reference: https://developer.vimeo.com/api/reference
- C2PA Content Credentials Technical Specification: https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification.html
- IPTC Photo Metadata Standard: https://iptc.org/standards/photo-metadata/iptc-standard/
- IPTC NewsML-G2: https://iptc.org/standards/newsml-g2/
- schema.org CreativeWork: https://schema.org/CreativeWork
- schema.org MediaObject: https://schema.org/MediaObject
- schema.org Article: https://schema.org/Article
- Creative Commons Licenses: https://creativecommons.org/cc-licenses/
- Creative Commons Rights Expression Language: https://creativecommons.org/ns
- W3C ActivityPub: https://www.w3.org/TR/activitypub/
- Mastodon Reports API: https://docs.joinmastodon.org/methods/reports/
- Google Cloud Vision SafeSearch: https://docs.cloud.google.com/vision/docs/detecting-safe-search
- W3C Web Annotation Data Model: https://www.w3.org/TR/annotation-model/
- Google Article Structured Data: https://developers.google.com/search/docs/appearance/structured-data/article
- Google Video Structured Data: https://developers.google.com/search/docs/appearance/structured-data/video
- Google Image License Metadata: https://developers.google.com/search/docs/appearance/structured-data/image-license-metadata

## New Actions

- `publishing.cms_post_publish_approval_gate` (50/50): Gate CMS post publication by status, slug, title, author, schedule, preview URL, revision, canonical URL, and editorial approval receipt.
- `publishing.cms_media_asset_intake_receipt` (49/50): Intake CMS media assets with MIME type, source URL, alt text, caption, credit, copyright, derivative sizes, and source hash receipts.
- `publishing.editorial_status_transition_gate` (49/50): Control draft, pending, future, private, published, archived, corrected, and obsolete content state transitions with review and status receipts.
- `publishing.content_model_schema_migration_packet` (48/50): Prepare content type, field, validation, locale, reference, asset, entry, and dataset schema migration packets with rollback receipts.
- `publishing.slug_canonical_url_redirect_guard` (48/50): Guard slug, permalink, canonical URL, generated slug, redirect, article URL, and old-path changes with collision and SEO receipts.
- `publishing.structured_data_article_validate` (48/50): Validate article structured data for headline, image, author, publisher, dates, article body, corrections, accessibility, and rich-result readiness.
- `publishing.newswire_newsml_package_normalize` (48/50): Normalize NewsML-G2 packages into item metadata, content metadata, rights, text, image, video, audio, package links, and publication receipts.
- `publishing.embargo_scheduled_release_guard` (49/50): Guard embargoed and scheduled releases by time zone, future status, preview, distribution list, lock state, and release approval receipt.
- `media.video_metadata_upload_packet` (49/50): Prepare video upload metadata with title, description, tags, privacy, recording details, duration, thumbnails, embed URL, license, and publication status.
- `media.video_caption_track_publish_gate` (49/50): Gate video caption and transcript publication by language, timing, format, accessibility, reviewer, version, and video association receipts.
- `media.thumbnail_safe_search_review_packet` (48/50): Review thumbnails with explicit-content likelihoods, metadata, video context, title, audience, policy thresholds, and human moderation receipt.
- `media.asset_derivative_render_job_receipt` (47/50): Track image/video/audio derivative render jobs with source hash, derivative sizes, encoding format, duration, sha256, provenance, and retry receipts.
- `creator.youtube_comment_moderation_queue` (49/50): Queue YouTube comment moderation decisions with comment ID, channel/video context, held/rejected/published status, reason, policy, and reviewer receipt.
- `creator.video_channel_content_calendar_sync` (47/50): Sync channel video calendar items with status, publish times, privacy, asset refs, captions, thumbnails, campaign tags, and conflict receipts.
- `creator.cross_platform_publish_packet` (49/50): Prepare cross-platform publish packets for web, fediverse, video platforms, CMS, metadata, media attachments, audience, and per-platform policy receipts.
- `creator.community_report_triage_packet` (49/50): Triage community reports by account, statuses, category, comment, forward flag, linked annotations, moderation queue, and reviewer decision.
- `provenance.c2pa_manifest_verify_receipt` (50/50): Verify C2PA manifests, claims, assertions, signatures, ingredients, hashes, timestamps, validation state, and trust-list context for media assets.
- `provenance.iptc_photo_metadata_validate` (49/50): Validate IPTC photo metadata for creator, credit, copyright, usage terms, caption, keywords, location, source, and licensable image fields.
- `provenance.media_asset_hash_deduplicate` (48/50): Deduplicate media assets with sha256, source URL, derivative hash, C2PA ingredient, MIME, dimensions, duration, and CMS asset references.
- `rights.creative_commons_license_verify` (49/50): Verify Creative Commons license type, attribution, noncommercial, sharealike, no-derivatives, public-domain status, RDF markers, and source URL receipts.
- `rights.image_license_metadata_extract` (48/50): Extract image license metadata, credit, copyright, acquire-license page, creator, usage terms, content URL, and hash receipts from web/CMS/image records.
- `rights.usage_rights_claim_review_gate` (49/50): Gate usage-rights claims by rights holder, license, attribution, territorial limits, derivatives, provenance, source evidence, and reviewer decision.
- `moderation.media_safe_search_preflight` (48/50): Run media safety preflight packets with explicit-content likelihood categories, asset metadata, audience policy, reviewer threshold, and publish decision.
- `moderation.federated_abuse_report_packet` (48/50): Prepare federated abuse report packets with actor, object/status refs, category, comment, forwarding scope, remote instance, and moderation receipt.
- `editorial.annotation_fact_check_review_packet` (49/50): Create fact-check review packets with web annotations, targets, selectors, bodies, motivations, citations, correction status, and editor receipts.

## Highest-Fit Candidates

- `provenance.c2pa_manifest_verify_receipt` - C2PA Manifest Verify Receipt
- `publishing.cms_post_publish_approval_gate` - CMS Post Publish Approval Gate
- `creator.community_report_triage_packet` - Community Report Triage Packet
- `creator.cross_platform_publish_packet` - Cross Platform Publish Packet
- `creator.youtube_comment_moderation_queue` - YouTube Comment Moderation Queue
- `editorial.annotation_fact_check_review_packet` - Editorial Annotation Fact Check Review Packet
- `media.video_caption_track_publish_gate` - Video Caption Track Publish Gate
- `media.video_metadata_upload_packet` - Video Metadata Upload Packet
- `provenance.iptc_photo_metadata_validate` - IPTC Photo Metadata Validate
- `publishing.cms_media_asset_intake_receipt` - CMS Media Asset Intake Receipt
- `publishing.editorial_status_transition_gate` - Editorial Status Transition Gate
- `publishing.embargo_scheduled_release_guard` - Embargo Scheduled Release Guard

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
