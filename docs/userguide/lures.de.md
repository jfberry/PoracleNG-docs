# Lockmodul-Tracking { #lure-tracking }

Tracke Lockmodule, die an PokéStops platziert werden.

!!! tip "Filtersyntax"
    Filter haben die Form `key:value` — `d:500`, `area:downtown`, `template:2`. Die alte Form `d500` wird noch akzeptiert. Siehe [Pokémon-Tracking — Filtersyntax](pokemon.md#filter-syntax).

## Grundlegende Verwendung { #basic-usage }

=== "Discord"

    ```
    !lure <type> [options...]
    ```

=== "Telegram"

    ```
    /lure <type> [options...]
    ```

## Arten von Lockmodulen { #lure-types }

| Typ | Name |
|------|------|
| `normal` | Normales (Standard-)Lockmodul |
| `glacial` | Gletscher-Lockmodul |
| `mossy` | Moos-Lockmodul |
| `magnetic` | Magnet-Lockmodul |
| `rainy` | Regen-Lockmodul |
| `sparkly` | Gold-Lockmodul |
| `everything` | Alle Lockmodultypen |

Wenn du mehrere Typen nennst, entsteht **eine Regel pro Typ**; jede erscheint einzeln in `!tracked` (und lässt sich einzeln entfernen). `everything` ist eine einzige Regel für „beliebiges Lockmodul“.

## Beispiele { #examples }

=== "Discord"

    ```
    !lure glacial                       # Gletscher-Lockmodule tracken
    !lure mossy magnetic                # Moos und Magnet tracken (zwei Regeln)
    !lure normal glacial edit           # Normal + Gletscher, Updates werden direkt bearbeitet
    !lure everything                    # Alle Lockmodultypen tracken
    !lure glacial d:500                 # Gletscher-Lockmodule im Umkreis von 500 m
    !lure mossy area:downtown           # Moos-Lockmodule, auf ein Gebiet beschränkt
    ```

=== "Telegram"

    ```
    /lure glacial
    /lure everything
    /lure glacial d:500
    ```

## Alle Lockmodul-Optionen { #all-lure-options }

| Option | Beschreibung | Beispiel |
|--------|-------------|---------|
| `<lure_type>` | Name des Lockmodultyps | `glacial` |
| `d:<n>` | Entfernung in Metern | `d:500` |
| `location:<name>` | Entfernung von einem benannten Standort (erfordert `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Auf bestimmte Gebiete beschränken | `area:downtown` |
| `template:<n>` | Benachrichtigungsvorlage | `template:2` |
| `clean` | Abgelaufene Benachrichtigungen automatisch löschen | `clean` |
| `edit` | Weitere Benachrichtigungen zum selben Lockmodul bearbeiten die ursprüngliche Nachricht, statt eine neue zu senden | `edit` |
| `everything` | Alle Lockmodultypen | `everything` |
| `remove` | Tracking entfernen | `remove` |

Alte Schreibweisen ohne Doppelpunkt (`d500`) funktionieren weiterhin.

## Tracking entfernen { #removing-tracks }

=== "Discord"

    ```
    !lure remove glacial                # Gletscher-Lockmodule nicht mehr tracken
    !lure remove mossy magnetic         # Beide Regeln entfernen
    !lure remove everything             # Das gesamte Lockmodul-Tracking entfernen
    !lure remove id:12                  # Eine Regel über ihre ID (siehe !tracked)
    !untrack lure id:12                 # Dasselbe wie !lure remove id:12
    ```

=== "Telegram"

    ```
    /lure remove glacial
    /lure remove everything
    /lure remove id:12
    ```

!!! note "5.4+"
    Eine Lockmodul-Regel über ihre ID zu entfernen (`!lure remove id:N`, `!untrack lure id:N` oder durch Auswahl einer Regel im Discord-Menü `/untrack lure`) funktioniert erst ab 5.4. Ältere Versionen antworteten „Kein Lockmodultyp gefunden“; entferne die Regel dort stattdessen über den Lockmodultyp.

Ein alleinstehendes `!lure remove` wird abgelehnt: Nenne einen Lockmodultyp, eine ID oder `everything`. Siehe [So funktioniert das Entfernen](commands.md#how-removing-works).
