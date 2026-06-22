# Gaming, App Stores, Digital Goods, Virtual Worlds, And LiveOps Worker Actions

Batch completed: `2026-06-09T23:33:00Z`

This slice adds app-store release gates, Google Play transactional edit gates,
store listing localization, review reply moderation, voided purchase/refund
reconciliation, Steam microtransaction gates, PlayFab economy catalog gates,
Unity IAP validation, digital-goods entitlement reconciliation, Unity Remote
Config rollout gates, Cloud Code release receipts, targeted offer gates, game
event scheduling, player inventory grants, leaderboard season resets,
matchmaking queue health, game server allocation receipts, Discord permission
review, Twitch moderation packets, UGC moderation, Steam inventory schema
diffs, Steam depot release gates, glTF asset validation, OpenXR/WebXR runtime
capability packets, and age-rating submission packets.

## Sources

- App Store Connect API: https://developer.apple.com/documentation/appstoreconnectapi
- Google Play Developer API: https://developers.google.com/android-publisher
- Google Play Billing: https://developer.android.com/google/play/billing
- Google Play Games Services: https://developers.google.com/games/services
- Steamworks Web API Overview: https://partner.steamgames.com/doc/webapi_overview
- Steam Microtransactions: https://partner.steamgames.com/doc/features/microtransactions
- Steam Inventory Service: https://partner.steamgames.com/doc/features/inventory
- SteamPipe Uploading To Steam: https://partner.steamgames.com/doc/sdk/uploading
- PlayFab Documentation: https://learn.microsoft.com/en-us/gaming/playfab/
- PlayFab Economy v2: https://learn.microsoft.com/en-us/gaming/playfab/economy-monetization/
- Unity Services Overview: https://docs.unity.com/en-us/services
- Unity Cloud Code: https://docs.unity.com/en-us/cloud-code
- Epic Online Services Documentation: https://dev.epicgames.com/docs/epic-online-services
- Roblox Open Cloud: https://create.roblox.com/docs/cloud
- Discord Developer Platform: https://discord.com/developers/docs/intro
- Twitch API: https://dev.twitch.tv/docs/api/
- glTF 2.0 Specification: https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html
- OpenXR 1.1 Specification: https://registry.khronos.org/OpenXR/specs/1.1/html/xrspec.html
- WebXR Device API: https://www.w3.org/TR/webxr/
- International Age Rating Coalition: https://www.globalratings.com/
- ESRB Ratings Guide: https://www.esrb.org/ratings-guide/

## New Actions

- `appstore.app_store_connect_release_train_gate` (50/50): Gate App Store release-train changes by app version, build, TestFlight state, metadata, age rating, compliance flags, phased release, and reviewer decision.
- `appstore.google_play_edit_commit_gate` (50/50): Gate Google Play edits by transactional edit ID, APK/bundle, track, staged rollout, listing changes, ratings, in-app products, and commit decision.
- `appstore.store_listing_localization_packet` (48/50): Validate localized store listings with title, description, screenshots, trailers, age-rating text, supported languages, assets, and per-market review receipts.
- `appstore.review_reply_moderation_gate` (48/50): Gate public review replies by review ID, store, locale, sentiment, support context, policy, PII redaction, tone check, and reviewer approval.
- `appstore.voided_purchase_refund_reconcile` (49/50): Reconcile voided purchases, refunds, chargebacks, purchase tokens, order IDs, entitlement state, inventory grants, and fraud/reversal receipts.
- `monetization.steam_microtransaction_order_gate` (50/50): Gate Steam in-game purchase orders by user, app, item, currency, price, order status, fraud signals, confirmation, fulfillment, and reversal policy.
- `monetization.playfab_economy_catalog_publish_gate` (50/50): Gate catalog, virtual currency, bundle, marketplace, targeted offer, and item property publication with diff, price, segment, inventory, and reviewer receipts.
- `monetization.unity_iap_product_config_validate` (48/50): Validate cross-store IAP product configuration with SKU, product type, entitlement, consumable state, subscription period, store mapping, and test status.
- `monetization.digital_goods_entitlement_reconcile` (50/50): Reconcile digital goods entitlements across store purchase, backend catalog, player inventory, subscription status, receipts, grants, revocations, and audit history.
- `liveops.unity_remote_config_rollout_gate` (49/50): Gate Remote Config/Game Overrides changes by key diff, player segment, rollout percent, environment, experiment marker, guardrail, and rollback receipt.
- `liveops.unity_cloud_code_release_receipt` (49/50): Track Cloud Code module/script releases with function refs, dependencies, environment, server-authority scope, logs, service integrations, and rollback receipts.
- `liveops.playfab_segment_offer_event_gate` (49/50): Gate targeted offers and segment actions by player segment, catalog item, price, timing, eligibility, experiment, fraud controls, and reviewer decision.
- `liveops.game_event_schedule_publish_gate` (48/50): Gate game event schedules across store, backend, community, livestream, and social surfaces with timing, locale, assets, rewards, and rollback receipts.
- `liveops.player_inventory_grant_review_gate` (50/50): Gate player inventory grants, revocations, repairs, migrations, bundles, virtual currency changes, and compensation by source evidence and reviewer decision.
- `liveops.leaderboard_season_reset_gate` (49/50): Gate leaderboard season resets by board, season, score snapshot, rewards, anti-cheat review, archival status, and player communication receipts.
- `multiplayer.matchmaking_queue_health_packet` (49/50): Prepare matchmaking queue health packets with queue size, wait time, region, skill buckets, rule expansions, session failures, backfill, and freshness receipts.
- `multiplayer.game_server_allocation_receipt` (49/50): Track game server allocations with build, fleet, region, session, players, ports, health, allocation ID, deallocation, and incident receipts.
- `community.discord_app_permission_review_gate` (49/50): Gate Discord bot/app permission changes by OAuth2 scopes, guild/channel scope, commands, interactions, webhook access, role impact, and owner review.
- `community.twitch_stream_moderation_event_packet` (48/50): Prepare Twitch moderation packets for polls, predictions, clips, stream markers, broadcasts, chat moderation, EventSub events, and creator review.
- `community.ugc_moderation_publish_gate` (50/50): Gate user-generated content ingestion, metadata, moderation, publication, takedown, creator attribution, asset linkage, and appeal status.
- `platform.steam_inventory_schema_diff_gate` (49/50): Gate Steam inventory schema changes with item definitions, tags, dynamic properties, tools, store visibility, drop rules, and migration diff receipts.
- `platform.steam_build_depot_release_gate` (49/50): Gate Steam build/depot releases by app, depot, branch, build ID, manifest, content diff, platform, release notes, rollback, and tester signoff.
- `virtual_world.gltf_asset_validation_packet` (48/50): Validate 3D assets with glTF version, buffers, accessors, meshes, materials, textures, animations, extensions, copyright, size, and platform import receipts.
- `xr.openxr_runtime_capability_packet` (48/50): Prepare XR runtime capability packets with form factor, reference spaces, input profiles, view configuration, extensions, session support, and privacy markers.
- `compliance.age_rating_submission_packet` (50/50): Prepare age-rating submission packets with questionnaire answers, rating authority, content descriptors, interactive elements, storefront metadata, and owner approval.

## Highest-Fit Candidates

- `appstore.app_store_connect_release_train_gate` - App Store Connect Release Train Gate
- `appstore.google_play_edit_commit_gate` - Google Play Edit Commit Gate
- `community.ugc_moderation_publish_gate` - UGC Moderation Publish Gate
- `compliance.age_rating_submission_packet` - Age Rating Submission Packet
- `liveops.player_inventory_grant_review_gate` - Player Inventory Grant Review Gate
- `monetization.digital_goods_entitlement_reconcile` - Digital Goods Entitlement Reconcile
- `monetization.playfab_economy_catalog_publish_gate` - PlayFab Economy Catalog Publish Gate
- `monetization.steam_microtransaction_order_gate` - Steam Microtransaction Order Gate
- `appstore.voided_purchase_refund_reconcile` - Voided Purchase Refund Reconcile
- `community.discord_app_permission_review_gate` - Discord App Permission Review Gate
- `liveops.leaderboard_season_reset_gate` - Leaderboard Season Reset Gate
- `liveops.playfab_segment_offer_event_gate` - PlayFab Segment Offer Event Gate

## Teleon Takeaways

- App-store and platform publishing should be modeled as transactional,
  approval-gated changes with build, listing, rating, rollout, and rollback
  receipts.
- Digital goods and game economies need store receipt, backend catalog,
  inventory, fraud/reversal, entitlement, and support evidence before mutation.
- LiveOps and multiplayer changes need staged rollouts, segment scope, queue
  health, server allocation, telemetry, and player-impact review.
- UGC, Discord/Twitch communities, virtual-world assets, XR capability, and age
  ratings require provenance, permission, moderation, rights, safety, and
  compliance receipts.

## Honest Gaps

- No package was installed and no Apple, Google Play, Steamworks, PlayFab,
  Unity, Epic, Roblox, Discord, Twitch, Khronos, W3C, IARC, ESRB, app store,
  game backend, player, purchase, inventory, release, build, community,
  virtual-world, XR, cloud resource, paid API, secret, browser, container, or
  production game system was executed or called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local gaming, app-store, LiveOps, digital
  goods, community, XR, or virtual-world integration is configured or healthy.
