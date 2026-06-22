# Gaming / App Stores / Digital Goods / LiveOps Use Cases

## Batch 43 Expansion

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
