# `[reconciliation.discord]`

Behaviour of the Discord reconciliation pass — what happens when role checks run, or when role changes are observed live on Discord.

Reconciliation is automatic only if `discord.check_role` (or `telegram.check_role`) is enabled. It also runs in response to role-change events.

## Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `update_user_names` | bool | `false` | Follow Discord username changes and update Poracle's record. |
| `remove_invalid_users` | bool | `true` | De-register users who have lost the required role(s) at role-check time. |
| `prune_user_areas` | bool | `false` | **5.4+.** When a user's community membership changes under [area security](area_security.md), delete the areas they may no longer select from their selection and from every profile. See the warning below. |
| `register_new_users` | bool | `false` | Auto-register users who gain the required role at role-check time. |
| `update_channel_names` | bool | `true` | Keep stored channel names in sync with Discord. |
| `update_channel_notes` | bool | `false` | Update channel notes with the guild name / category. |
| `unregister_missing_channels` | bool | `false` | Remove channels that have been deleted from Discord. |

!!! danger "`prune_user_areas` can't be undone"
    If a community's `allowed_areas` is incomplete, pruning empties its members' area lists, and fixing the config afterwards doesn't bring them back. Check `allowed_areas` first.

    Pruning only happens when a user's membership changes. Turning the option on doesn't tidy up existing users. Fences marked [`exemptFromAreaSecurity`](../configuration/geofence.md#fence-properties) are never pruned, and neither are fences missing from a partial geofence load.

!!! info "Deleted channels are disabled straight away (`develop`)"
    When a registered channel or thread is deleted, the bot now disables its Poracle registration at once and posts an admin notice, whatever `unregister_missing_channels` is set to. The registration and its rules stay in the database.

See also: [`[reconciliation.telegram]`](reconciliation-telegram.md), [`[discord]`](discord.md).
