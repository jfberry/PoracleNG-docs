# Geofences

Geofences define geographic areas that users can subscribe to for alerts. PoracleNG supports three geofence formats and can load from multiple sources.

## Configuration

```toml
[geofence]
paths = ["geofences/geofence.json"]     # Array of file paths to load
default_name = "city"                    # Prefix for fences with no name (city1, city2, ...)
```

Multiple files can be specified — all fences from all files are merged:

```toml
[geofence]
paths = ["geofences/areas.json", "geofences/parks.json", "geofences/custom.geojson"]
```

## Poracle JSON Format

The traditional Poracle format, a JSON array of fences:

```json
[
  {
    "name": "downtown",
    "color": "#FF0000",
    "path": [
      [40.7128, -74.0060],
      [40.7138, -74.0050],
      [40.7148, -74.0070],
      [40.7128, -74.0060]
    ]
  },
  {
    "name": "uptown",
    "color": "#00FF00",
    "path": [
      [40.7828, -73.9560],
      [40.7838, -73.9550],
      [40.7848, -73.9570],
      [40.7828, -73.9560]
    ]
  }
]
```

Each entry has a `name`, optional `color`, and a `path` array of `[latitude, longitude]` coordinates forming a closed polygon.

## GeoJSON Format

Standard GeoJSON FeatureCollection with Polygon or MultiPolygon geometries:

```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "properties": {
        "name": "downtown"
      },
      "geometry": {
        "type": "Polygon",
        "coordinates": [[
          [-74.0060, 40.7128],
          [-74.0050, 40.7138],
          [-74.0070, 40.7148],
          [-74.0060, 40.7128]
        ]]
      }
    }
  ]
}
```

!!! note
    GeoJSON uses `[longitude, latitude]` order, which is the opposite of Poracle format's `[latitude, longitude]`.

The fence name is taken from `properties.name` in each feature.

## Fence Properties

These are read from each fence object in the Poracle format, and from each feature's `properties` in GeoJSON:

| Property | Default | Meaning |
|---|---|---|
| `name` | `default_name` plus a number | Area name used in commands |
| `group` | empty | Heading the area is listed under |
| `description` | empty | Text shown to clients that list areas |
| `color` | empty | Colour used when the area is drawn on a map |
| `userSelectable` | `true` | `false` hides the fence from users, who can't add it with `!area add`. Admins still can. |
| `displayInMatches` | `true` | `false` leaves the fence out of the `{{areas}}` list in alerts |
| `exemptFromAreaSecurity` | `false` | **5.4+.** The fence is outside the community system: [area security](areasecurity.md#exempt-fences) doesn't stop users selecting it, and reconciliation never prunes it |

```json
{
  "name": "city-park-event",
  "group": "Events",
  "userSelectable": true,
  "exemptFromAreaSecurity": true,
  "path": [[40.7128, -74.0060], [40.7138, -74.0050], [40.7148, -74.0070], [40.7128, -74.0060]]
}
```

## Koji Integration

[Koji](https://github.com/TurtIeSocks/Koji) is a geofence management tool. PoracleNG can download geofences directly from a Koji instance:

```toml
[geofence.koji]
bearer_token = "your-koji-api-token"
cache_dir = ".cache/geofences"
```

When a Koji token is configured, PoracleNG downloads geofences from Koji at startup and on every geofence reload, and caches them locally. If Koji is unreachable, the last cached copy is used.

To use Koji fences, add the full `http://` or `https://` URL of a Koji feature collection to the geofence paths:

```toml
[geofence]
paths = ["https://koji.example.com/api/v1/geofence/feature-collection/project-name", "geofences/local-extra.json"]
```

You can mix Koji sources with local files.

## Creating Geofences

There are several tools available for creating geofences:

- **[Koji](https://github.com/TurtIeSocks/Koji)** — a full geofence management tool that integrates directly with PoracleNG (see [Koji Integration](#koji-integration) above)
- **[Poracle Geofence Editor](https://wolscyrajdownicy.waw.pl/geo/)** — a web-based editor that outputs Poracle JSON format directly
- **[geojson.io](https://geojson.io/)** — a general-purpose GeoJSON editor. After drawing your geofence, you will need to manually add a `"name"` property to each feature in the JSON for PoracleNG to recognise it

## Area Names in Commands

Users reference geofence names in commands like `!area add downtown`. The name matching is case-insensitive.

Admins and users can see available areas with `!area list`.
