# Invasions- & Ereignis-Tracking { #invasion-incident-tracking }

Tracke Invasionen von Team GO Rocket und andere Ereignisse an PokéStops (Kecleon, goldene PokéStops, Showcases).

!!! note
    `!incident` (Discord) / `/incident` (Telegram) und `!invasion` / `/invasion` sind derselbe Befehl — beide tracken Rüpel, Vorstände und PokéStop-Ereignisse.

!!! tip "Filtersyntax"
    Filter haben die Form `key:value` — `d:500`, `area:downtown`, `template:2`. Die alte Form `d500` wird noch akzeptiert. Siehe [Pokémon-Tracking — Filtersyntax](pokemon.md#filter-syntax).

## Grundlegende Verwendung { #basic-usage }

=== "Discord"

    ```
    !incident <type> [options...]
    ```

=== "Telegram"

    ```
    /incident <type> [options...]
    ```

## Nach Rüpel-Typ tracken { #track-by-grunt-type }

=== "Discord"

    ```
    !incident dragon                    # Rüpel mit Drachen-Pokémon
    !incident water                     # Rüpel mit Wasser-Pokémon
    !incident fire                      # Rüpel mit Feuer-Pokémon
    !incident everything                # Alle Invasionstypen
    !incident d:500                     # Kein Typ angegeben = alles (im Umkreis von 500 m)
    ```

=== "Telegram"

    ```
    /incident dragon
    /incident everything
    ```

## Vorstände tracken { #track-leaders }

=== "Discord"

    ```
    !incident giovanni
    !incident cliff
    !incident sierra
    !incident arlo
    ```

=== "Telegram"

    ```
    /incident giovanni
    /incident cliff sierra arlo
    ```

Mit `boss` trackst du alle Anführer auf einmal (Giovanni, Arlo, Cliff und Sierra, einschließlich der Event-Varianten):

```
!incident boss
```

Andere Rüpelnamen aus den Spieldaten (zum Beispiel `mixed` oder die Event-Rüpel `npc_*` / `player_team_leader`) kannst du mit Unterstrichen eingeben; sie werden mit und ohne erkannt.

## Ereignisse tracken { #track-events }

PokéStop-Ereignisse ohne Rüpel — goldene PokéStops, Kecleon, Showcases. Benachrichtigungen zu goldenen PokéStops und Kecleon verwenden die Vorlage `incident`; Showcases haben eine eigene Vorlage `showcase` (Rangliste und vorgestelltes Pokémon):

=== "Discord"

    ```
    !incident kecleon                   # Auftritte von Kecleon
    !incident gold-stop                 # Goldene PokéStops
    !incident showcase                  # Pokémon-Showcases
    ```

=== "Telegram"

    ```
    /incident kecleon
    /incident gold-stop
    /incident showcase
    ```

!!! note "Updates der Showcase-Rangliste"
    Ein Showcase löst beim Start aus und danach jedes Mal, wenn sich der erste Platz ändert. Ist für die Regel das Bearbeiten aktiviert, ändern diese Updates eine einzige Nachricht direkt, statt neue zu senden. `!incident` akzeptiert das Schlüsselwort `edit` nicht; ab 5.4 kann der Admin das direkte Bearbeiten mit `default_edit = ["incident"]` in `[tracking]` für alle Ereignis-Regeln einschalten. Mit `disable_showcase` lassen sich Showcase-Benachrichtigungen ganz abschalten.

## Nach Geschlecht tracken { #track-by-gender }

=== "Discord"

    ```
    !incident dragon female             # Weibliche Drachen-Rüpel
    !incident water male                # Männliche Wasser-Rüpel
    ```

=== "Telegram"

    ```
    /incident dragon female
    ```

## Nach Entfernung / Gebieten tracken { #track-with-distance-areas }

=== "Discord"

    ```
    !incident giovanni d:500            # Giovanni im Umkreis von 500 m
    !incident everything d:1000         # Alle Invasionen im Umkreis von 1 km
    !incident kecleon area:downtown     # Kecleon, auf ein Gebiet beschränkt
    ```

=== "Telegram"

    ```
    /incident giovanni d:500
    /incident kecleon area:downtown
    ```

## Alle Optionen für Invasionen / Ereignisse { #all-invasion-incident-options }

| Option | Beschreibung | Beispiel |
|--------|-------------|---------|
| `<grunt_type>` | Rüpel-Typ (Drache, Wasser, Feuer usw.) | `dragon` |
| `<leader_name>` | Name des Vorstands | `giovanni` |
| `boss` | Alle Anführer (Giovanni, Arlo, Cliff, Sierra) | `boss` |
| `<event>` | Name des Ereignisses (`kecleon`, `gold-stop`, `showcase`) | `kecleon` |
| `male` | Nur männliche Rüpel | `male` |
| `female` | Nur weibliche Rüpel | `female` |
| `d:<n>` | Entfernung in Metern | `d:500` |
| `location:<name>` | Entfernung von einem benannten Standort (erfordert `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Auf bestimmte Gebiete beschränken | `area:downtown` |
| `template:<n>` | Benachrichtigungsvorlage | `template:2` |
| `clean` | Abgelaufene Benachrichtigungen automatisch löschen | `clean` |
| `everything` | Alle Invasionstypen (auch der Standard, wenn kein Typ angegeben ist) | `everything` |
| `remove` | Tracking entfernen | `remove` |

Alte Schreibweisen ohne Doppelpunkt (`d500`) funktionieren weiterhin. `edit` wird bei `!incident` / `!invasion` nicht akzeptiert.

## Tracking entfernen { #removing-tracks }

=== "Discord"

    ```
    !incident remove dragon             # Drachen-Rüpel nicht mehr tracken
    !incident remove dragon female      # Nur die Regel für weibliche Drachen-Rüpel
    !incident remove everything female  # Alle Regeln, die nur für weibliche Rüpel gelten
    !incident remove everything         # Das gesamte Invasions-Tracking entfernen
    !incident remove id:12              # Eine Regel über ihre ID (siehe !tracked)
    !untrack incident id:12             # Dasselbe wie !incident remove id:12
    ```

=== "Telegram"

    ```
    /incident remove dragon
    /incident remove everything
    ```

Ein alleinstehendes `!incident remove` (oder `!invasion remove`) wird abgelehnt: Nenne einen Typ, eine ID oder `everything`. Ein Geschlecht grenzt das Entfernen auf Regeln mit diesem Geschlecht ein, braucht aber einen Typ oder `everything` neben sich. Siehe [So funktioniert das Entfernen](commands.md#how-removing-works).

Jedes Wort, das kein bekannter Typ, Vorstand oder Ereignis ist, wird abgelehnt, beim Hinzufügen genauso wie beim Entfernen: `!incident remove dragn` antwortet „Unbekannt: dragn“ und entfernt nichts, und `!incident dragon watr` antwortet „Unbekannt: watr“ und speichert nichts.

!!! note "5.4+"
    In älteren Versionen wurde ein Tippfehler nach `remove` als „alles“ behandelt und **löschte alle Ereignis-Regeln**, ein Tippfehler neben einem gültigen Typ wurde stillschweigend verworfen, ein Geschlecht beim Entfernen wurde ignoriert und ein alleinstehendes `!incident remove` entfernte alles.
