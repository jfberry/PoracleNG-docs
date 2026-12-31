# `[reconciliation.telegram]`

Behaviour of the Telegram reconciliation pass. Runs only if `telegram.check_role` is enabled.

## Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `update_user_names` | bool | `false` | Follow Telegram username changes and update Poracle's record. |
| `remove_invalid_users` | bool | `true` | Automatically remove users who lose access. |
| `prune_user_areas` | bool | `false` | **5.4+.** When a user's community membership changes under [area security](area_security.md), delete the areas they may no longer select from their selection and from every profile. See the warning below. |

!!! danger "`prune_user_areas` can't be undone"
    If a community's `allowed_areas` is incomplete, pruning empties its members' area lists, and fixing the config afterwards doesn't bring them back. Check `allowed_areas` first.

    Pruning only happens when a user's membership changes. Turning the option on doesn't tidy up existing users. Fences marked [`exemptFromAreaSecurity`](../configuration/geofence.md#fence-properties) are never pruned, and neither are fences missing from a partial geofence load.

See also: [`[reconciliation.discord]`](reconciliation-discord.md), [`[telegram]`](telegram.md).
