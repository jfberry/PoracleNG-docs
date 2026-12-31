# Nest-Tracking { #nest-tracking }

Tracke, wenn sich die Pokémon der Nester in deinen Gebieten ändern.

!!! tip "Filtersyntax"
    Filter haben die Form `key:value` — `d:2000`, `area:downtown`, `template:2`. Die alte Form `d2000` wird noch akzeptiert. Siehe [Pokémon-Tracking — Filtersyntax](pokemon.md#filter-syntax).

## Grundlegende Verwendung { #basic-usage }

=== "Discord"

    ```
    !nest <pokemon> [options...]
    ```

=== "Telegram"

    ```
    /nest <pokemon> [options...]
    ```

## Beispiele { #examples }

=== "Discord"

    ```
    !nest pikachu                       # Pikachu-Nester tracken
    !nest gible                         # Kaumalat-Nester tracken
    !nest everything                    # Alle Nest-Änderungen tracken
    !nest pikachu d:2000                # Pikachu-Nester im Umkreis von 2 km
    !nest gible area:downtown           # Kaumalat-Nester, auf ein Gebiet beschränkt
    !nest pikachu minspawn:10           # Nur Nester mit durchschnittlich 10+ Spawns pro Stunde
    !nest everything minspawn:20        # Jedes Nest mit durchschnittlich 20+ Spawns pro Stunde
    !nest vulpix form:alola             # Nur Nester mit Alola-Vulpix
    ```

=== "Telegram"

    ```
    /nest pikachu
    /nest everything
    /nest pikachu d:2000
    ```

## Alle Nest-Optionen { #all-nest-options }

| Option | Beschreibung | Beispiel |
|--------|-------------|---------|
| `<pokemon>` | Name oder ID des Pokémon | `pikachu`, `25` |
| `minspawn:<n>` | Durchschnittliche Mindestanzahl an Spawns pro Stunde im Nest | `minspawn:10` |
| `form:<name>` | Formfilter (nur bei genannten Pokémon) | `form:alola` |
| `gen:<n>` | Grenzt `everything`/genannte Pokémon auf eine Generation ein | `gen:4` |
| `<type>` | Grenzt `everything`/genannte Pokémon auf einen Typ ein | `dragon` |
| `d:<n>` | Entfernung in Metern | `d:2000` |
| `location:<name>` | Entfernung von einem benannten Standort (erfordert `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Auf bestimmte Gebiete beschränken | `area:downtown` |
| `template:<n>` | Benachrichtigungsvorlage | `template:2` |
| `clean` | Abgelaufene Benachrichtigungen automatisch löschen | `clean` |
| `everything` | Alle Nest-Pokémon | `everything` |
| `remove` | Tracking entfernen | `remove` |

Alte Schreibweisen ohne Doppelpunkt (`d2000`, `minspawn10`) funktionieren weiterhin.

!!! note "Typ und Generation"
    Typnamen und `gen:` **grenzen `everything` oder eine Liste von Pokémon ein, die du genannt hast** (praktisch zusammen mit dem angehängten `+` für Entwicklungen, z. B. `!nest bulbasaur+ charmander+ fire`). Für sich allein (`!nest dragon`) lautet die Antwort „Fehler: Kein gültiges Pokémon angegeben.“ Mit `everything` (`!nest everything gen:1`, `!nest everything fire`) funktionieren sie wie bei `!track`: Für jede passende Art wird eine eigene Regel gespeichert statt einer einzigen Sammelregel (5.4+; ältere Versionen ignorierten den Filter und trackten jedes Nest).

## Tracking entfernen { #removing-tracks }

=== "Discord"

    ```
    !nest remove pikachu                # Alle Regeln für Pikachu-Nester (jede Form)
    !nest remove id:12                  # Eine Regel über ihre ID (siehe !tracked)
    !nest remove everything             # Das gesamte Nest-Tracking entfernen
    !nest remove everything gen:1       # Nur Regeln für Arten der 1. Generation
    ```

=== "Telegram"

    ```
    /nest remove pikachu
    /nest remove everything
    ```

`form:` wird beim Entfernen nicht akzeptiert — entfernt wird immer die ganze Art. Die Regel für eine einzelne Form entfernst du über ihre ID. Ein alleinstehendes `!nest remove` wird abgelehnt. Siehe [So funktioniert das Entfernen](commands.md#how-removing-works).
