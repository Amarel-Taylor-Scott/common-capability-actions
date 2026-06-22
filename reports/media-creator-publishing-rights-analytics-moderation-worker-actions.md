# Media, Entertainment, Creator Economy, Publishing, Rights, Audience Analytics, And Community Moderation Worker Actions

Batch completed: `2026-06-10T03:56:44Z`

This slice adds creator payouts, memberships, sponsor disclosure, platform
policy preflight, benefit delivery, RSS/WebSub publishing, editorial
corrections, paywall entitlements, syndication, provenance disclosure, C2PA,
photo metadata, ISRC, DDEX, DMCA, content-claim disputes, YouTube/web/social
analytics, creator revenue, podcast measurement, Reddit/Discord/Twitch
moderation, federated appeals, and ticketed event listing workflows.

## Sources

- YouTube Data API Videos: https://developers.google.com/youtube/v3/docs/videos
- YouTube Data API CommentThreads: https://developers.google.com/youtube/v3/docs/commentThreads
- YouTube Analytics API: https://developers.google.com/youtube/analytics
- Google Analytics Data API: https://developers.google.com/analytics/devguides/reporting/data/v1
- TikTok Content Posting API: https://developers.tiktok.com/doc/content-posting-api-get-started/
- Twitch API Reference: https://dev.twitch.tv/docs/api/reference/
- Patreon API Documentation: https://docs.patreon.com/
- Stripe Connect Documentation: https://docs.stripe.com/connect
- RSS 2.0 Specification: https://www.rssboard.org/rss-specification
- WebSub Recommendation: https://www.w3.org/TR/websub/
- Schema.org MediaObject: https://schema.org/MediaObject
- C2PA Technical Specification: https://spec.c2pa.org/specifications/specifications/2.1/specs/C2PA_Specification.html
- IPTC Photo Metadata Standard: https://iptc.org/standards/photo-metadata/
- ISRC Standard: https://isrc.ifpi.org/isrc-standard
- DDEX Electronic Release Notification: https://kb.ddex.net/implementing-each-standard/best-practices-for-all-ddex-standards/electronic-release-notification-message-suite-standard-ern
- U.S. Copyright Office DMCA Section 512: https://www.copyright.gov/512/
- U.S. Copyright Office DMCA Designated Agent Directory: https://www.copyright.gov/dmca-directory/
- Discord Auto Moderation Resource: https://discord.com/developers/docs/resources/auto-moderation
- Reddit API Documentation: https://www.reddit.com/dev/api/
- Mastodon Reports API: https://docs.joinmastodon.org/methods/reports/
- ActivityPub Recommendation: https://www.w3.org/TR/activitypub/
- Ticketmaster Discovery API: https://developer.ticketmaster.com/products-and-docs/apis/discovery-api/v2/
- Meta Graph API: https://developers.facebook.com/docs/graph-api/
- Instagram Insights API: https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login/insights
- IAB Podcast Measurement Guidelines: https://iabtechlab.com/standards/podcast-measurement-guidelines/
- FTC Endorsements, Influencers, and Reviews: https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews

## New Actions

- `creator.account_payout_compliance_packet` (50/50): Gate creator payouts with connected account, onboarding state, tax/identity status references, balance, transfer/payout method, hold reason, and approval.
- `creator.membership_entitlement_sync_packet` (49/50): Sync creator membership entitlements with tier, benefit, payment state, access window, revocation, platform source, and support note.
- `creator.sponsor_disclosure_review_packet` (49/50): Review sponsored content with sponsor, material connection, disclosure placement, platform copy, affiliate links, approval, and publication channel.
- `creator.platform_policy_preflight_packet` (48/50): Check creator uploads against platform status, privacy, category, age/audience policy, tags, live/channel constraints, and reviewer decision.
- `publishing.rss_feed_release_packet` (49/50): Validate feed releases with channel metadata, item GUIDs, publication dates, enclosures, media metadata, hub notification, and freshness receipt.
- `publishing.editorial_correction_retraction_packet` (50/50): Prepare correction/retraction receipts with original item, corrected content, reason, editor approval, feed/update propagation, and provenance update.
- `publishing.paywall_entitlement_access_packet` (49/50): Gate paywalled content access with subscriber/member state, entitlement, product, payment/refund caveats, expiration, and support escalation.
- `publishing.syndication_partner_feed_packet` (48/50): Prepare partner syndication feeds with allowed items, embargo, canonical URLs, licensing notes, transport/hub status, and partner acknowledgement.
- `publishing.content_provenance_disclosure_packet` (49/50): Attach provenance disclosure with asset ingredients, editing assertions, creator/credit fields, manifest status, platform support, and reviewer decision.
- `rights.c2pa_manifest_validation_packet` (49/50): Validate C2PA manifests with signatures, assertions, ingredients, claim generator, thumbnail/hash checks, trust result, and caveats.
- `rights.photo_metadata_credit_packet` (48/50): Extract photo credit and licensing metadata with creator, copyright notice, licensor, usage terms, location, caption, and required attribution.
- `rights.music_isrc_registration_packet` (48/50): Prepare ISRC registration evidence with recording, artist, title, version, duration, registrant, release linkage, and duplicate check.
- `rights.ddex_release_delivery_packet` (49/50): Validate DDEX release delivery with release, sound recordings, contributors, identifiers, territories, usage terms, resources, and recipient acknowledgement.
- `rights.dmca_takedown_counter_notice_packet` (50/50): Assemble DMCA takedown or counter-notice packets with claimant, work, URL, statement, designated agent, timestamps, response path, and reviewer approval.
- `rights.content_claim_dispute_packet` (49/50): Prepare content-claim dispute evidence with asset, claimant, policy, usage rationale, license, monetization impact, deadlines, and reviewer decision.
- `audience.youtube_channel_analytics_packet` (49/50): Ingest channel/video analytics with dimensions, metrics, date range, content IDs, privacy thresholds, comparison period, and report caveats.
- `audience.web_content_performance_packet` (48/50): Summarize web content performance with property, page/content ID, dimensions, metrics, events/conversions, date range, filters, and caveats.
- `audience.creator_revenue_snapshot_packet` (48/50): Snapshot creator revenue across memberships, payouts, platform earnings, refunds, disputes, fees, and period boundaries with reconciliation status.
- `audience.social_insights_snapshot_packet` (48/50): Collect social insights with platform/account, media/post IDs, metrics, time window, permission scope, API caveats, and aggregation receipt.
- `audience.podcast_feed_download_packet` (48/50): Validate podcast performance packets with feed item GUID, enclosure, user-agent/IP filtering policy, download counts, period, and measurement caveats.
- `community.reddit_modqueue_triage_packet` (49/50): Triage modqueue items with subreddit, post/comment, report reasons, user context, rule reference, action candidate, appeal notes, and moderator decision.
- `community.discord_automod_rule_packet` (49/50): Review Discord auto moderation rules with trigger type, actions, exemptions, channels, roles, alerting, event receipts, and rollback plan.
- `community.twitch_automod_unban_packet` (48/50): Prepare Twitch moderation packets with channel, user, AutoMod/message context, ban/timeout status, unban request, moderator note, and decision.
- `community.federated_report_appeal_packet` (48/50): Handle federated moderation appeals with local/remote actor, object, report, forwarding scope, moderation action, appeal evidence, and reviewer decision.
- `entertainment.ticketed_event_listing_packet` (48/50): Validate event listings with venue, attraction, dates, timezone, ticket URL, classifications, sale windows, media assets, accessibility notes, and update receipt.

## Highest-Fit Candidates

- `creator.account_payout_compliance_packet` - Creator Account Payout Compliance Packet
- `publishing.editorial_correction_retraction_packet` - Editorial Correction Retraction Packet
- `rights.dmca_takedown_counter_notice_packet` - DMCA Takedown Counter-Notice Packet
- `audience.youtube_channel_analytics_packet` - YouTube Channel Analytics Packet
- `community.discord_automod_rule_packet` - Discord AutoMod Rule Packet
- `community.reddit_modqueue_triage_packet` - Reddit Modqueue Triage Packet
- `creator.membership_entitlement_sync_packet` - Creator Membership Entitlement Sync Packet
- `creator.sponsor_disclosure_review_packet` - Sponsor Disclosure Review Packet
- `publishing.content_provenance_disclosure_packet` - Content Provenance Disclosure Packet
- `publishing.paywall_entitlement_access_packet` - Paywall Entitlement Access Packet
- `publishing.rss_feed_release_packet` - RSS Feed Release Packet
- `rights.c2pa_manifest_validation_packet` - C2PA Manifest Validation Packet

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
