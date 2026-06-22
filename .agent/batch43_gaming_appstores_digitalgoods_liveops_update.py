#!/usr/bin/env python3
"""Append Batch 43 gaming, app stores, digital goods, virtual worlds, and live-ops actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T23:33:00Z"
BATCH = 43
SLICE = "gaming, interactive entertainment, app stores, digital goods, virtual worlds, and live operations workflows"
NEXT_SLICE = "public sector, civic services, permitting, elections, emergency management, and grants administration workflows"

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
    ("apple.app_store_connect_api", "App Store Connect API", "https://developer.apple.com/documentation/appstoreconnectapi", "Apple Developer", "Official App Store Connect API context for app metadata, builds, TestFlight, app store versions, in-app purchases, subscriptions, customer reviews, and analytics resources."),
    ("google.play_developer_api", "Google Play Developer API", "https://developers.google.com/android-publisher", "Google for Developers", "Official Google Play Developer API context for publishing edits, APKs/tracks, listings, in-app products, subscriptions, purchase status, reviews, voided purchases, and permissions."),
    ("google.play_billing", "Google Play Billing", "https://developer.android.com/google/play/billing", "Android Developers", "Official Google Play Billing context for in-app products, subscriptions, purchase tokens, entitlement, acknowledgement, consumption, and purchase lifecycle."),
    ("google.play_games_services", "Google Play Games Services", "https://developers.google.com/games/services", "Google for Developers", "Official Play Games Services context for achievements, leaderboards, saved games, events, player identity, and game services management."),
    ("steam.webapi_overview", "Steamworks Web API Overview", "https://partner.steamgames.com/doc/webapi_overview", "Steamworks", "Official Steamworks Web API context for partner APIs, authentication, error handling, OAuth, store presence, builds, achievements, leaderboards, multiplayer, and reporting."),
    ("steam.microtransactions", "Steam Microtransactions", "https://partner.steamgames.com/doc/features/microtransactions", "Steamworks", "Official Steamworks microtransactions context for in-game purchase flows, orders, recurring billing, checkout, reporting, and transaction handling."),
    ("steam.inventory", "Steam Inventory Service", "https://partner.steamgames.com/doc/features/inventory", "Steamworks", "Official Steam Inventory context for item definitions, schemas, item properties, stores, tags, tools, inventory web functions, and player inventory."),
    ("steam.steampipe_uploading", "SteamPipe Uploading To Steam", "https://partner.steamgames.com/doc/sdk/uploading", "Steamworks", "Official SteamPipe context for building, uploading, depots, app builds, branches, content servers, and release workflow."),
    ("playfab.docs", "PlayFab Documentation", "https://learn.microsoft.com/en-us/gaming/playfab/", "Microsoft Learn", "Official PlayFab context for game backend services, player data, multiplayer, analytics, automation, economy, engagement, and LiveOps workflows."),
    ("playfab.economy", "PlayFab Economy v2", "https://learn.microsoft.com/en-us/gaming/playfab/economy-monetization/", "Microsoft Learn", "Official PlayFab Economy v2 context for catalogs, virtual currencies, inventory, marketplace integrations, receipt validation, targeted offers, segment actions, UGC, and moderation."),
    ("unity.services", "Unity Services Overview", "https://docs.unity.com/en-us/services", "Unity Documentation", "Official Unity services context for LiveOps, multiplayer, analytics, authentication, Cloud Code, Cloud Save, Economy, Game Overrides, leaderboards, Remote Config, triggers, and Matchmaker."),
    ("unity.cloud_code", "Unity Cloud Code", "https://docs.unity.com/en-us/cloud-code", "Unity Documentation", "Official Unity Cloud Code context for server-side game logic, serverless functions, automatic scaling, server authority, Remote Config, Cloud Save, Economy, and Leaderboards integration."),
    ("epic.online_services", "Epic Online Services Documentation", "https://dev.epicgames.com/docs/epic-online-services", "Epic Developer Community", "Official Epic Online Services context for cross-platform game services, accounts, achievements, leaderboards, lobbies, sessions, matchmaking, anti-cheat, and ecommerce patterns."),
    ("roblox.open_cloud", "Roblox Open Cloud", "https://create.roblox.com/docs/cloud", "Roblox Creator Documentation", "Official Roblox Open Cloud context for creator APIs, cloud resources, data stores, assets, messaging, moderation-adjacent operations, and experience automation."),
    ("discord.developer_platform", "Discord Developer Platform", "https://discord.com/developers/docs/intro", "Discord", "Official Discord developer context for bots, apps, OAuth2, permissions, interactions, commands, webhooks, activities, rich presence, community servers, and monetization."),
    ("twitch.api", "Twitch API", "https://dev.twitch.tv/docs/api/", "Twitch Developers", "Official Twitch API context for OAuth, polls, predictions, raids, clips, stream markers, videos, broadcasts, moderation, EventSub, analytics, and rate limits."),
    ("khronos.gltf20", "glTF 2.0 Specification", "https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html", "Khronos Group", "Official glTF specification context for scenes, nodes, meshes, skins, animations, cameras, buffers, buffer views, accessors, textures, materials, images, extensions, and asset metadata."),
    ("khronos.openxr11", "OpenXR 1.1 Specification", "https://registry.khronos.org/OpenXR/specs/1.1/html/xrspec.html", "Khronos Group", "Official OpenXR specification context for runtimes, systems, form factors, spaces, actions, swapchains, sessions, events, extensions, input, and XR interoperability."),
    ("w3c.webxr", "WebXR Device API", "https://www.w3.org/TR/webxr/", "W3C", "Official WebXR context for immersive sessions, reference spaces, input sources, views, frame loops, permissions, security, and privacy considerations."),
    ("iarc.globalratings", "International Age Rating Coalition", "https://www.globalratings.com/", "IARC", "Official IARC context for global age-rating questionnaire, participating rating authorities, digital storefront ratings, and age-rating workflows."),
    ("esrb.ratings_guide", "ESRB Ratings Guide", "https://www.esrb.org/ratings-guide/", "ESRB", "Official ESRB context for rating categories, content descriptors, interactive elements, rating summaries, and consumer-facing game content classification."),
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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_game_liveops_store_digital_goods_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_app_store_digital_goods_liveops_or_player_impacting_mutation_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "game_or_store_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + title_app_player_or_asset_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_game_store_liveops_or_digital_goods_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["publish_store_release_without_approval", "grant_or_revoke_player_entitlement_without_review", "change_liveops_config_without_guardrail"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "title_app_player_or_asset_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub", "OpenReconciliationHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "appstore.app_store_connect_release_train_gate", "name": "App Store Connect Release Train Gate", "cat": "human_approval_review", "score": 50, "sources": ["apple.app_store_connect_api", "iarc.globalratings", "esrb.ratings_guide"], "one": "Gate App Store release-train changes by app version, build, TestFlight state, metadata, age rating, compliance flags, phased release, and reviewer decision.", "problem": "Agents must not ship mobile releases without store, rating, metadata, and release-scope receipts.", "receipts": ["app_ref", "version_ref", "build_ref", "rating_status", "decision"], "forbidden": ["submit_release_without_owner_approval", "change_rating_or_compliance_metadata_without_review", "skip_phased_release_or_rollback_context"]},
    {"id": "appstore.google_play_edit_commit_gate", "name": "Google Play Edit Commit Gate", "cat": "human_approval_review", "score": 50, "sources": ["google.play_developer_api", "iarc.globalratings", "esrb.ratings_guide"], "one": "Gate Google Play edits by transactional edit ID, APK/bundle, track, staged rollout, listing changes, ratings, in-app products, and commit decision.", "problem": "Agents need edit-bundle receipts before committing Play Store changes.", "receipts": ["package_name", "edit_ref", "track_ref", "rollout_status", "decision"], "forbidden": ["commit_play_edit_without_review", "skip_transactional_edit_receipt", "modify_listing_or_track_without_diff"]},
    {"id": "appstore.store_listing_localization_packet", "name": "Store Listing Localization Packet", "cat": "data_validation", "score": 48, "sources": ["apple.app_store_connect_api", "google.play_developer_api", "steam.webapi_overview"], "one": "Validate localized store listings with title, description, screenshots, trailers, age-rating text, supported languages, assets, and per-market review receipts.", "problem": "Agents need store listing evidence before changing customer-facing app or game metadata.", "receipts": ["store_ref", "locale_count", "asset_count", "diff_hash", "decision"], "forbidden": ["publish_localized_listing_without_asset_and_text_review", "reuse_market_claims_across_locales_without_scope", "drop_rating_or_platform_requirement_context"]},
    {"id": "appstore.review_reply_moderation_gate", "name": "Review Reply Moderation Gate", "cat": "human_approval_review", "score": 48, "sources": ["google.play_developer_api", "apple.app_store_connect_api", "steam.webapi_overview"], "one": "Gate public review replies by review ID, store, locale, sentiment, support context, policy, PII redaction, tone check, and reviewer approval.", "problem": "Agents need customer-review response receipts before replying publicly on stores.", "receipts": ["review_ref", "store_ref", "locale", "redaction_status", "decision"], "forbidden": ["reply_to_review_without_human_or_policy_review", "include_private_support_context", "promise_refund_or_feature_without_authority"]},
    {"id": "appstore.voided_purchase_refund_reconcile", "name": "Voided Purchase Refund Reconcile", "cat": "context_verification", "score": 49, "sources": ["google.play_developer_api", "google.play_billing", "steam.microtransactions", "playfab.economy"], "one": "Reconcile voided purchases, refunds, chargebacks, purchase tokens, order IDs, entitlement state, inventory grants, and fraud/reversal receipts.", "problem": "Agents need purchase reversal evidence before revoking digital goods or issuing support decisions.", "receipts": ["purchase_ref", "player_ref", "order_status", "entitlement_status", "decision"], "forbidden": ["revoke_entitlement_without_reversal_receipt", "ignore_consumption_or_acknowledgement_state", "log_sensitive_payment_details"]},
    {"id": "monetization.steam_microtransaction_order_gate", "name": "Steam Microtransaction Order Gate", "cat": "human_approval_review", "score": 50, "sources": ["steam.microtransactions", "steam.webapi_overview"], "one": "Gate Steam in-game purchase orders by user, app, item, currency, price, order status, fraud signals, confirmation, fulfillment, and reversal policy.", "problem": "Agents must not fulfill or modify Steam purchases without order lifecycle receipts.", "receipts": ["steam_user_ref", "order_ref", "item_count", "payment_status", "decision"], "forbidden": ["fulfill_order_without_payment_confirmation", "change_price_or_currency_without_review", "ignore_refund_chargeback_or_fraud_marker"]},
    {"id": "monetization.playfab_economy_catalog_publish_gate", "name": "PlayFab Economy Catalog Publish Gate", "cat": "human_approval_review", "score": 50, "sources": ["playfab.economy", "playfab.docs"], "one": "Gate catalog, virtual currency, bundle, marketplace, targeted offer, and item property publication with diff, price, segment, inventory, and reviewer receipts.", "problem": "Agents need economy-content controls before changing player-facing digital goods.", "receipts": ["catalog_ref", "item_or_bundle_ref", "price_diff_hash", "segment_scope", "decision"], "forbidden": ["publish_catalog_or_offer_without_price_and_segment_review", "alter_virtual_currency_without_economy_owner_approval", "skip_fraud_or_receipt_validation_context"]},
    {"id": "monetization.unity_iap_product_config_validate", "name": "Unity IAP Product Config Validate", "cat": "data_validation", "score": 48, "sources": ["unity.services", "google.play_billing", "apple.app_store_connect_api"], "one": "Validate cross-store IAP product configuration with SKU, product type, entitlement, consumable state, subscription period, store mapping, and test status.", "problem": "Agents need multi-store product receipts before release or monetization testing.", "receipts": ["product_ref", "store_count", "sku_mapping_status", "entitlement_type", "decision"], "forbidden": ["ship_iap_without_store_mapping_validation", "mix_consumable_and_non_consumable_entitlements", "hide_subscription_or_intro_price_context"]},
    {"id": "monetization.digital_goods_entitlement_reconcile", "name": "Digital Goods Entitlement Reconcile", "cat": "context_verification", "score": 50, "sources": ["google.play_billing", "steam.inventory", "playfab.economy", "apple.app_store_connect_api"], "one": "Reconcile digital goods entitlements across store purchase, backend catalog, player inventory, subscription status, receipts, grants, revocations, and audit history.", "problem": "Agents need entitlement truth before support, fulfillment, inventory repair, or refund workflows.", "receipts": ["player_ref", "entitlement_ref", "store_receipt_status", "inventory_status", "decision"], "forbidden": ["grant_or_revoke_without_store_and_backend_receipts", "trust_client_reported_entitlement", "ignore_subscription_or_refund_status"]},
    {"id": "liveops.unity_remote_config_rollout_gate", "name": "Unity Remote Config Rollout Gate", "cat": "human_approval_review", "score": 49, "sources": ["unity.services", "unity.cloud_code"], "one": "Gate Remote Config/Game Overrides changes by key diff, player segment, rollout percent, environment, experiment marker, guardrail, and rollback receipt.", "problem": "Agents must not change live gameplay parameters without safe rollout controls.", "receipts": ["environment_ref", "config_diff_hash", "segment_scope", "rollout_percent", "decision"], "forbidden": ["change_live_config_without_segment_and_rollback", "increase_rollout_without_guardrail", "hide_experiment_or_environment_context"]},
    {"id": "liveops.unity_cloud_code_release_receipt", "name": "Unity Cloud Code Release Receipt", "cat": "workflow_orchestration", "score": 49, "sources": ["unity.cloud_code", "unity.services"], "one": "Track Cloud Code module/script releases with function refs, dependencies, environment, server-authority scope, logs, service integrations, and rollback receipts.", "problem": "Agents need server-side game logic deployment receipts before LiveOps execution.", "receipts": ["cloud_code_ref", "environment_ref", "dependency_hash", "integration_count", "decision"], "forbidden": ["deploy_cloud_code_without_review_or_rollback", "log_player_secrets_or_tokens", "bypass_server_authority_controls"]},
    {"id": "liveops.playfab_segment_offer_event_gate", "name": "PlayFab Segment Offer Event Gate", "cat": "human_approval_review", "score": 49, "sources": ["playfab.economy", "playfab.docs"], "one": "Gate targeted offers and segment actions by player segment, catalog item, price, timing, eligibility, experiment, fraud controls, and reviewer decision.", "problem": "Agents need segment offer evidence before running monetization or engagement events.", "receipts": ["segment_ref", "offer_ref", "eligibility_hash", "schedule_window", "decision"], "forbidden": ["target_players_without_segment_review", "publish_offer_without_price_and_schedule_receipt", "ignore_regional_or_age_constraints"]},
    {"id": "liveops.game_event_schedule_publish_gate", "name": "Game Event Schedule Publish Gate", "cat": "workflow_orchestration", "score": 48, "sources": ["steam.webapi_overview", "unity.services", "twitch.api", "discord.developer_platform"], "one": "Gate game event schedules across store, backend, community, livestream, and social surfaces with timing, locale, assets, rewards, and rollback receipts.", "problem": "Agents need coordinated event launch evidence before changing player-facing calendars.", "receipts": ["event_ref", "surface_count", "schedule_window", "asset_status", "decision"], "forbidden": ["publish_event_without_surface_and_timezone_review", "promise_rewards_without_inventory_receipts", "ignore_locale_or_platform_constraints"]},
    {"id": "liveops.player_inventory_grant_review_gate", "name": "Player Inventory Grant Review Gate", "cat": "human_approval_review", "score": 50, "sources": ["steam.inventory", "playfab.economy", "unity.services"], "one": "Gate player inventory grants, revocations, repairs, migrations, bundles, virtual currency changes, and compensation by source evidence and reviewer decision.", "problem": "Agents must not mutate player inventory without audit-ready receipts.", "receipts": ["player_ref", "inventory_item_ref", "grant_reason", "source_evidence", "decision"], "forbidden": ["grant_items_without_reason_and_approval", "repair_inventory_from_client_claim_alone", "skip_currency_or_bundle_audit"]},
    {"id": "liveops.leaderboard_season_reset_gate", "name": "Leaderboard Season Reset Gate", "cat": "human_approval_review", "score": 49, "sources": ["google.play_games_services", "steam.webapi_overview", "unity.services"], "one": "Gate leaderboard season resets by board, season, score snapshot, rewards, anti-cheat review, archival status, and player communication receipts.", "problem": "Agents need leaderboard reset evidence before affecting competitive player state.", "receipts": ["leaderboard_ref", "season_ref", "score_snapshot_hash", "reward_status", "decision"], "forbidden": ["reset_leaderboard_without_snapshot_and_player_notice", "grant_rewards_without_final_score_receipt", "ignore_cheat_or_abuse_review"]},
    {"id": "multiplayer.matchmaking_queue_health_packet", "name": "Matchmaking Queue Health Packet", "cat": "context_freshness", "score": 49, "sources": ["unity.services", "playfab.docs", "epic.online_services", "steam.webapi_overview"], "one": "Prepare matchmaking queue health packets with queue size, wait time, region, skill buckets, rule expansions, session failures, backfill, and freshness receipts.", "problem": "Agents need matchmaking evidence before changing rules, regions, or fleet capacity.", "receipts": ["queue_ref", "region_scope", "wait_time_summary", "rule_expansion_status", "decision"], "forbidden": ["change_matchmaking_rules_from_stale_or_sparse_data", "hide_region_or_skill_bucket_impact", "ignore_abuse_or_smurfing_context"]},
    {"id": "multiplayer.game_server_allocation_receipt", "name": "Game Server Allocation Receipt", "cat": "workflow_orchestration", "score": 49, "sources": ["unity.services", "playfab.docs", "epic.online_services", "steam.webapi_overview"], "one": "Track game server allocations with build, fleet, region, session, players, ports, health, allocation ID, deallocation, and incident receipts.", "problem": "Agents need allocation receipts before diagnosing multiplayer failures or scaling fleets.", "receipts": ["allocation_ref", "build_ref", "region_ref", "player_count", "health_status"], "forbidden": ["scale_or_restart_fleet_without_capacity_and_session_evidence", "log_session_tokens_or_player_pii", "drop_deallocation_or_crash_context"]},
    {"id": "community.discord_app_permission_review_gate", "name": "Discord App Permission Review Gate", "cat": "security_compliance", "score": 49, "sources": ["discord.developer_platform"], "one": "Gate Discord bot/app permission changes by OAuth2 scopes, guild/channel scope, commands, interactions, webhook access, role impact, and owner review.", "problem": "Agents need permission evidence before changing community automation integrations.", "receipts": ["app_ref", "guild_or_channel_scope", "permission_diff", "command_count", "decision"], "forbidden": ["expand_bot_permissions_without_owner_review", "grant_webhook_or_moderation_scope_without_policy", "ignore_role_or_channel_boundary"]},
    {"id": "community.twitch_stream_moderation_event_packet", "name": "Twitch Stream Moderation Event Packet", "cat": "human_approval_review", "score": 48, "sources": ["twitch.api"], "one": "Prepare Twitch moderation packets for polls, predictions, clips, stream markers, broadcasts, chat moderation, EventSub events, and creator review.", "problem": "Agents need stream/community evidence before changing live broadcast or moderation state.", "receipts": ["broadcaster_ref", "event_ref", "moderation_action", "scope_status", "decision"], "forbidden": ["moderate_or_change_broadcast_without_creator_scope", "ignore_eventsub_or_oauth_scope", "publish_clip_or_marker_without_policy_review"]},
    {"id": "community.ugc_moderation_publish_gate", "name": "UGC Moderation Publish Gate", "cat": "human_approval_review", "score": 50, "sources": ["playfab.economy", "roblox.open_cloud", "steam.inventory"], "one": "Gate user-generated content ingestion, metadata, moderation, publication, takedown, creator attribution, asset linkage, and appeal status.", "problem": "Agents must not publish or remove UGC without moderation and provenance evidence.", "receipts": ["ugc_ref", "creator_ref", "moderation_status", "asset_refs", "decision"], "forbidden": ["publish_ugc_without_moderation_review", "remove_creator_content_without_policy_and_appeal_context", "drop_attribution_or_license_metadata"]},
    {"id": "platform.steam_inventory_schema_diff_gate", "name": "Steam Inventory Schema Diff Gate", "cat": "data_validation", "score": 49, "sources": ["steam.inventory", "steam.webapi_overview"], "one": "Gate Steam inventory schema changes with item definitions, tags, dynamic properties, tools, store visibility, drop rules, and migration diff receipts.", "problem": "Agents need schema-diff evidence before changing item economies.", "receipts": ["appid", "schema_diff_hash", "item_count", "migration_status", "decision"], "forbidden": ["publish_inventory_schema_without_diff_review", "change_item_drop_or_store_rules_without_economy_approval", "hide_migration_or_backward_compatibility_context"]},
    {"id": "platform.steam_build_depot_release_gate", "name": "Steam Build Depot Release Gate", "cat": "human_approval_review", "score": 49, "sources": ["steam.steampipe_uploading", "steam.webapi_overview"], "one": "Gate Steam build/depot releases by app, depot, branch, build ID, manifest, content diff, platform, release notes, rollback, and tester signoff.", "problem": "Agents must not push game binaries or depots without release evidence.", "receipts": ["appid", "depot_ref", "build_ref", "branch_ref", "decision"], "forbidden": ["release_depot_without_manifest_and_branch_review", "overwrite_live_branch_without_rollback", "drop_platform_or_tester_signoff_context"]},
    {"id": "virtual_world.gltf_asset_validation_packet", "name": "glTF Asset Validation Packet", "cat": "data_validation", "score": 48, "sources": ["khronos.gltf20", "roblox.open_cloud"], "one": "Validate 3D assets with glTF version, buffers, accessors, meshes, materials, textures, animations, extensions, copyright, size, and platform import receipts.", "problem": "Agents need asset-format evidence before importing or publishing virtual-world assets.", "receipts": ["asset_ref", "gltf_version", "buffer_count", "material_count", "validation_status"], "forbidden": ["publish_asset_without_format_and_rights_validation", "ignore_buffer_or_texture_size_limits", "strip_copyright_or_generator_metadata"], "secrets": False},
    {"id": "xr.openxr_runtime_capability_packet", "name": "OpenXR Runtime Capability Packet", "cat": "context_verification", "score": 48, "sources": ["khronos.openxr11", "w3c.webxr"], "one": "Prepare XR runtime capability packets with form factor, reference spaces, input profiles, view configuration, extensions, session support, and privacy markers.", "problem": "Agents need XR capability receipts before enabling immersive features or platform claims.", "receipts": ["runtime_ref", "form_factor", "extension_count", "session_support", "decision"], "forbidden": ["enable_xr_feature_without_runtime_and_device_capability", "ignore_tracking_privacy_or_permission_context", "claim_cross_platform_support_without_extension_evidence"], "secrets": False},
    {"id": "compliance.age_rating_submission_packet", "name": "Age Rating Submission Packet", "cat": "legal_ops", "score": 50, "sources": ["iarc.globalratings", "esrb.ratings_guide", "apple.app_store_connect_api", "google.play_developer_api", "steam.webapi_overview"], "one": "Prepare age-rating submission packets with questionnaire answers, rating authority, content descriptors, interactive elements, storefront metadata, and owner approval.", "problem": "Agents need rating evidence before release, listing changes, or regional distribution.", "receipts": ["title_ref", "store_refs", "rating_authority", "descriptor_count", "decision"], "forbidden": ["submit_or_change_age_rating_without_owner_review", "hide_interactive_elements_or_monetization", "reuse_rating_answers_across_changed_content"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "mobile, PC, console, or marketplace release submitted or committed directly from model output without owner approval, build/store diff, age-rating evidence, metadata review, staged rollout, and rollback plan", "url": URLS["google.play_developer_api"], "reason": "Store submissions and release commits affect customers, compliance, ratings, revenue, and platform relationships.", "risk": "destructive", "safe_alternative": "Use app-store release gates, transactional edit receipts, listing localization packets, and age-rating submission packets."},
    {"item": "digital goods, virtual currency, player inventory, refund, entitlement, or catalog state changed without store receipt, backend catalog, player evidence, fraud/reversal check, and reviewer decision", "url": URLS["playfab.economy"], "reason": "Economy and inventory mutations directly affect player assets, money, fraud exposure, and trust.", "risk": "destructive", "safe_alternative": "Use entitlement reconciliation, catalog publish gates, inventory grant review gates, and purchase/refund reconciliation."},
    {"item": "LiveOps, Remote Config, Cloud Code, targeted offer, leaderboard reset, matchmaking, or server allocation changed without segment scope, guardrails, telemetry, rollback, and owner review", "url": URLS["unity.services"], "reason": "Live operations changes can affect active gameplay, fairness, purchases, availability, and competitive state.", "risk": "unsafe", "safe_alternative": "Use rollout gates, Cloud Code release receipts, queue health packets, season reset gates, and server allocation receipts."},
    {"item": "UGC, community automation, Discord/Twitch moderation, bot permissions, or creator content published or removed without policy, attribution, permission scope, and appeal/review path", "url": URLS["discord.developer_platform"], "reason": "Community and UGC actions affect creators, players, moderation fairness, privacy, and platform policy.", "risk": "privacy", "safe_alternative": "Use UGC moderation publish gates, app permission review gates, and stream moderation event packets."},
    {"item": "XR, glTF, avatar, virtual-world, or immersive asset compatibility claimed without runtime, permission, format, rights, accessibility, safety, and device capability evidence", "url": URLS["khronos.openxr11"], "reason": "Immersive and 3D asset claims are sensitive to runtime/device support, privacy, rights, performance, and safety.", "risk": "unsafe", "safe_alternative": "Use glTF validation packets, OpenXR/WebXR capability packets, and platform import review."},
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
    marker = "## Batch 43 - Gaming, interactive entertainment, app stores, digital goods, virtual worlds, and live operations workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for app-store publishing, in-app purchases, game services, Steamworks commerce/inventory/builds, PlayFab economy/UGC, Unity LiveOps/Cloud Code, Epic/Roblox services, Discord/Twitch community integrations, glTF, OpenXR, WebXR, and age-rating workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["app store release gate workflow", "digital goods entitlement reconciliation workflow", "LiveOps rollout gate workflow", "UGC moderation publish workflow", "XR asset capability validation workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["store review reply gate endpoint", "purchase refund reconcile endpoint", "leaderboard season reset endpoint", "gltf asset validation endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["game server allocation worker", "matchmaking queue health worker", "store listing localization worker", "player inventory repair worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["store release evidence summarizer", "LiveOps risk rationale drafter", "game economy diff explainer", "age rating submission review drafter"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["app store release MCP tool", "digital goods entitlement MCP tool", "LiveOps config gate MCP tool", "XR asset validation MCP tool"])
    write_json(ROOT / "catalog" / "gaming-appstores-digitalgoods-liveops-patterns.json", {"schema": "common-capability-actions.gaming_appstores_digitalgoods_liveops_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "gaming-appstores-digitalgoods-liveops-worker-actions.md").write_text(f"""# Gaming, App Stores, Digital Goods, Virtual Worlds, And LiveOps Worker Actions

Batch completed: `{NOW}`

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

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "gaming-appstores-digitalgoods-liveops.md"
    marker = "## Batch 43 Expansion"
    text = path.read_text() if path.exists() else "# Gaming / App Stores / Digital Goods / LiveOps Use Cases\n"
    if marker not in text:
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- App stores and compliance: App Store Connect release train gates, Google Play
  edit commit gates, store listing localization, review reply moderation,
  voided purchase reconciliation, and age-rating submission packets.
- Monetization and digital goods: Steam microtransactions, PlayFab economy
  catalog publish gates, Unity IAP validation, digital entitlement
  reconciliation, inventory grant review, and Steam inventory schema gates.
- LiveOps and multiplayer: Unity Remote Config rollout gates, Cloud Code
  releases, PlayFab targeted offers, game event schedules, leaderboard resets,
  matchmaking health packets, and server allocation receipts.
- Community, UGC, and immersive assets: Discord permission review, Twitch
  moderation packets, UGC moderation gates, Steam depot release gates, glTF
  validation, and OpenXR/WebXR runtime capability packets.

Representative Batch 43 action IDs:

- `appstore.app_store_connect_release_train_gate`
- `appstore.google_play_edit_commit_gate`
- `appstore.store_listing_localization_packet`
- `appstore.review_reply_moderation_gate`
- `appstore.voided_purchase_refund_reconcile`
- `monetization.steam_microtransaction_order_gate`
- `monetization.playfab_economy_catalog_publish_gate`
- `monetization.unity_iap_product_config_validate`
- `monetization.digital_goods_entitlement_reconcile`
- `liveops.unity_remote_config_rollout_gate`
- `liveops.unity_cloud_code_release_receipt`
- `liveops.playfab_segment_offer_event_gate`
- `liveops.game_event_schedule_publish_gate`
- `liveops.player_inventory_grant_review_gate`
- `liveops.leaderboard_season_reset_gate`
- `multiplayer.matchmaking_queue_health_packet`
- `multiplayer.game_server_allocation_receipt`
- `community.discord_app_permission_review_gate`
- `community.twitch_stream_moderation_event_packet`
- `community.ugc_moderation_publish_gate`
- `platform.steam_inventory_schema_diff_gate`
- `platform.steam_build_depot_release_gate`
- `virtual_world.gltf_asset_validation_packet`
- `xr.openxr_runtime_capability_packet`
- `compliance.age_rating_submission_packet`

Primary Batch 43 report:

```text
/home/username/code_projects/common-capability-actions/reports/gaming-appstores-digitalgoods-liveops-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: forty-three bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 43 added gaming, interactive entertainment, app stores, digital goods,
virtual worlds, and LiveOps workflow actions. High-fit additions include app
store release gates, Google Play edit commit gates, store listing localization,
review reply moderation, purchase/refund reconciliation, Steam
microtransaction gates, PlayFab economy catalog gates, Unity IAP validation,
digital entitlement reconciliation, Remote Config rollout gates, Cloud Code
release receipts, targeted offer gates, player inventory grants, leaderboard
resets, matchmaking queue health, game server allocation receipts, UGC
moderation, Steam build/depot release gates, glTF validation, OpenXR/WebXR
capability packets, and age-rating submissions.

Strategic finding:

Teleon should treat game operations as high-frequency player-impacting
governed workflows. Stable CapabilityTasks should preserve platform source,
store transactionality, build/version state, player entitlement truth,
inventory/economy diffs, segment scope, rollout guardrails, moderation
evidence, asset provenance, runtime capability, and age-rating compliance
before external or player-facing mutation.

No packages were installed. No Apple, Google Play, Steamworks, PlayFab, Unity,
Epic, Roblox, Discord, Twitch, Khronos, W3C, IARC, ESRB, app store, game
backend, player, purchase, inventory, release, build, community, virtual-world,
XR, cloud resource, paid API, secret, browser, container, or production game
system was used by this batch.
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
        "Apple App Store Connect, Google Play Developer API, Google Play Billing, and Play Games Services for app-store, release, purchase, review, and game-services workflows",
        "Steamworks Web API, Microtransactions, Inventory, and SteamPipe for PC store, commerce, item economy, build, depot, and release patterns",
        "PlayFab, Unity services, Unity Cloud Code, Epic Online Services, and Roblox Open Cloud for LiveOps, economy, multiplayer, server authority, UGC, and game backend patterns",
        "Discord, Twitch, glTF, OpenXR, WebXR, IARC, and ESRB for community, stream, virtual-world asset, XR capability, and ratings/compliance workflows",
    ]
    state["batch_43"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/gaming-appstores-digitalgoods-liveops-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_43"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 43 - Gaming, interactive entertainment, app stores, digital goods, virtual worlds, and live operations workflows"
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
- Added `catalog/gaming-appstores-digitalgoods-liveops-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/gaming-appstores-digitalgoods-liveops-worker-actions.md`.
- Added `use-cases/gaming-appstores-digitalgoods-liveops.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- App-store publishing requires transactional edit/build/listing/rating/rollout
  receipts and owner approval.
- Digital goods and player economies require store receipts, catalog state,
  entitlement truth, inventory diffs, fraud/reversal markers, and support
  evidence.
- LiveOps changes need staged rollout, segment scope, guardrails, telemetry,
  rollback, and player-impact review.
- UGC, community apps, streams, virtual-world assets, XR features, and age
  ratings need moderation, permission, provenance, rights, and compliance
  receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Apple, Google Play, Steamworks, PlayFab, Unity, Epic, Roblox, Discord,
  Twitch, Khronos, W3C, IARC, ESRB, app store, game backend, player, purchase,
  inventory, release, build, community, virtual-world, XR, cloud resource, paid
  API, secret, browser, container, or production game system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 43" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 43

Completed gaming, interactive entertainment, app stores, digital goods,
virtual worlds, and live operations workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/gaming-appstores-digitalgoods-liveops-worker-actions.md
```

New high-fit gaming and LiveOps candidates:

- `appstore.app_store_connect_release_train_gate`
- `appstore.google_play_edit_commit_gate`
- `monetization.steam_microtransaction_order_gate`
- `monetization.playfab_economy_catalog_publish_gate`
- `monetization.digital_goods_entitlement_reconcile`
- `liveops.unity_remote_config_rollout_gate`
- `liveops.player_inventory_grant_review_gate`
- `multiplayer.matchmaking_queue_health_packet`
- `community.ugc_moderation_publish_gate`
- `compliance.age_rating_submission_packet`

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
