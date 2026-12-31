# Quest-Tracking { #quest-tracking }

Tracke Feldforschungen nach ihren Belohnungen — Pokémon-Begegnungen, Items, Sternenstaub, PokéMünzen, Mega-Energie und Bonbons.

!!! tip "Filtersyntax"
    Filter haben die Form `key:value` — `d:500`, `area:downtown`, `template:2`, `stardust:1000`, `energy:charizard`. Die alten Formen `d500` / `stardust500` werden noch akzeptiert. Mehrteilige Itemnamen kannst du mit Leerzeichen oder Unterstrichen schreiben: `rare candy`, `golden_razz_berry`. Siehe [Pokémon-Tracking — Filtersyntax](pokemon.md#filter-syntax).

## Pokémon-Begegnungen als Belohnung { #pokemon-encounter-rewards }

=== "Discord"

    ```
    !quest spinda                       # Quests mit Pandir als Belohnung
    !quest pikachu                      # Quests mit Pikachu als Belohnung
    !quest everything                   # Alle Quest-Belohnungen
    !quest pikachu charmander d:500     # Eines der beiden Pokémon als Belohnung, im Umkreis von 500 m
    !quest vulpix form:alola            # Nur Begegnungen mit Alola-Vulpix
    !quest all_pokemon                  # Jede Pokémon-Begegnung als Belohnung
    ```

=== "Telegram"

    ```
    /quest spinda
    /quest everything
    ```

### Quests mit Shiny-Chance { #shiny-eligible-quests }

=== "Discord"

    ```
    !quest shiny spinda                 # Pandir-Quests (Shiny möglich)
    ```

=== "Telegram"

    ```
    /quest shiny spinda
    ```

`all_pokemon` (und `all_items`, siehe unten) muss mit Unterstrich geschrieben werden. Zusammen mit `everything` sind das Sammeloptionen: Setzt der Admin `everything_flag_permissions = "deny"`, können nur Admins sie verwenden.

## Sternenstaub als Belohnung { #stardust-rewards }

=== "Discord"

    ```
    !quest stardust                     # Jede Belohnung mit Sternenstaub
    !quest stardust:500                 # Sternenstaub-Belohnung >= 500
    !quest stardust:1000                # Sternenstaub-Belohnung >= 1000
    ```

=== "Telegram"

    ```
    /quest stardust
    /quest stardust:500
    ```

## PokéMünzen als Belohnung { #pokecoin-rewards }

=== "Discord"

    ```
    !quest pokecoins                    # Jede Belohnung mit PokéMünzen
    !quest pokecoins:10                 # PokéMünzen-Belohnung >= 10
    ```

=== "Telegram"

    ```
    /quest pokecoins
    /quest pokecoins:10
    ```

## Mega-Energie als Belohnung { #mega-energy-rewards }

=== "Discord"

    ```
    !quest energy                       # Alle Belohnungen mit Mega-Energie
    !quest energy:charizard             # Nur Mega-Energie für Glurak
    !quest energy:blastoise             # Mega-Energie für Turtok
    !quest energy:charizard amount:50   # Mega-Energie für Glurak, mindestens 50
    ```

=== "Telegram"

    ```
    /quest energy
    /quest energy:charizard
    ```

## Bonbons als Belohnung { #candy-rewards }

=== "Discord"

    ```
    !quest candy                        # Alle Belohnungen mit Bonbons
    !quest candy:pikachu                # Nur Pikachu-Bonbons
    !quest candy:lapras                 # Lapras-Bonbons
    !quest candy amount:3               # Jede Bonbon-Belohnung ab 3 Stück
    ```

=== "Telegram"

    ```
    /quest candy
    /quest candy:pikachu
    ```

## Items als Belohnung { #item-rewards }

Tracke bestimmte Items als Belohnung. Mehrteilige Namen funktionieren mit Leerzeichen oder Unterstrichen:

=== "Discord"

    ```
    !quest rare_candy                   # Sonderbonbons als Belohnung
    !quest silver pinap berry           # Silberne Sananabeere
    !quest golden_razz_berry            # Goldene Himmihbeere
    !quest rare_candy amount:3          # Mindestens 3 Sonderbonbons
    !quest all_items                    # Jede Item-Belohnung
    ```

=== "Telegram"

    ```
    /quest rare_candy
    /quest silver_pinap_berry
    ```

Mit `!info items` siehst du alle Itemnamen, die der Bot kennt.

Jede Belohnung, die du in einem Befehl nennst, wird zu einer eigenen Regel. Du kannst also verschiedene Arten mischen:

```
!quest stardust pikachu pokecoins       # Drei Regeln: Sternenstaub, Pikachu-Begegnungen, PokéMünzen
!quest energy:charizard spinda          # Mega-Energie für Glurak + Pandir-Begegnungen
!quest energy candy pikachu             # Pikachu-Mega-Energie + Pikachu-Bonbons (keine Regel für Pikachu-Begegnungen)
```

Ein bloßes `energy` oder `candy` bezieht sich auf die Pokémon, die im selben Befehl genannt werden; für diese Pokémon entstehen dann keine zusätzlichen Begegnungsregeln. Verwende `energy:<pokemon>` / `candy:<pokemon>`, wenn du beides willst. `everything` deckt bereits jede Art von Belohnung ab, deshalb wird alles ignoriert, was du daneben nennst.

Du kannst mehrere Items in einem Befehl nennen, und jedes wird zu einer eigenen Regel. Ein Wort, das keine bekannte Belohnung ist, wird gemeldet und nichts wird gespeichert:

```
!quest fast_tm charged_tm rare_candy
```

`amount:<n>` legt eine Mindestmenge für Belohnungen aus Items, Bonbons und Mega-Energie fest (und wirkt bei den Schlüsselwörtern für Sternenstaub und PokéMünzen wie `stardust:<n>` / `pokecoins:<n>`). Es gilt für jede Belohnung im Befehl, die eine Menge hat, und wird bei Pokémon-Begegnungen ignoriert. Abgelehnt wird es nur, wenn ausschließlich Pokémon-Begegnungen als Belohnung genannt sind (`!quest pikachu amount:5`).

!!! note "5.4+"
    Vor 5.4 wurde pro Befehl nur ein Item erkannt, und ein Befehl mit mehreren Arten von Belohnungen behielt nur die erste (Sternenstaub, dann PokéMünzen, Energie, Bonbons, Pokémon, Item) und verwarf den Rest ohne Hinweis: `!quest stardust pikachu` trackte nur Sternenstaub.

## Entfernung und Gebiete { #distance-and-areas }

=== "Discord"

    ```
    !quest pikachu d:500                # Pikachu als Belohnung im Umkreis von 500 m
    !quest rare_candy area:city_centre  # Sonderbonbon-Quests in einem Gebiet
    !quest pikachu d:500 location:Work  # Bis 500 m um den benannten Standort "Work"
    ```

=== "Telegram"

    ```
    /quest pikachu d:500
    /quest rare_candy area:city_centre
    ```

Die vollständigen Regeln für `area:` / `location:` stehen unter [Gebiete & Standorte](areas.md#per-rule-overrides).

## Alle Quest-Optionen { #all-quest-options }

| Option | Beschreibung | Beispiel |
|--------|-------------|---------|
| `<pokemon>` | Quest mit einer Pokémon-Begegnung als Belohnung | `spinda` |
| `form:<name>` | Form bei Pokémon-Begegnungen | `form:alola` |
| `all_pokemon` | Jede Pokémon-Begegnung als Belohnung | `all_pokemon` |
| `stardust` / `stardust:<n>` | Sternenstaub als Belohnung (beliebig oder Mindestmenge) | `stardust:500` |
| `pokecoins` / `pokecoins:<n>` | PokéMünzen als Belohnung (beliebig oder Mindestmenge) | `pokecoins:10` |
| `energy` / `energy:<pokemon>` | Mega-Energie (alle oder für ein bestimmtes Pokémon) | `energy:charizard` |
| `candy` / `candy:<pokemon>` | Bonbons (alle oder für ein bestimmtes Pokémon) | `candy:lapras` |
| `<item_name>` | Bestimmtes Item als Belohnung | `rare_candy` |
| `all_items` | Jedes Item als Belohnung | `all_items` |
| `amount:<n>` | Mindestmenge (Items, Bonbons, Mega-Energie) | `amount:3` |
| `shiny` | Begegnungen mit Shiny-Chance | `shiny` |
| `d:<n>` | Entfernung in Metern | `d:500` |
| `location:<name>` | Entfernung von einem benannten Standort (erfordert `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Auf bestimmte Gebiete beschränken | `area:downtown` |
| `template:<n>` | Benachrichtigungsvorlage | `template:2` |
| `clean` | Abgelaufene Benachrichtigungen automatisch löschen | `clean` |
| `summary` | Treffer puffern und nach Zeitplan gruppiert zustellen | `summary` |
| `everything` | Alle Quest-Belohnungen (Pokémon, Sternenstaub, PokéMünzen, Energie, Bonbons, Items) | `everything` |
| `remove` | Tracking entfernen | `remove` |

`edit` wird bei `!quest` nicht akzeptiert.

Alte Schreibweisen ohne Doppelpunkt (`stardust500`, `pokecoins10`, `energycharizard`, `candypikachu`, `d500`) funktionieren weiterhin.

## Gepufferte Zustellung als Zusammenfassung { #buffered-summary-delivery }

Statt für jede passende Quest eine eigene Nachricht zu bekommen, kannst du eine Regel auf **Zustellung als Zusammenfassung** umstellen: Passende Quests werden im Arbeitsspeicher gesammelt und nach einem von dir festgelegten Zeitplan als gruppierte Nachrichten verschickt (z. B. werktags jeden Morgen um 07:30 Uhr eine Zusammenfassung, gruppiert nach Belohnung).

Füge `summary` einer beliebigen `!quest`-Regel hinzu:

=== "Discord"

    ```
    !quest pikachu summary              # Pikachu-Quests, als Zusammenfassung
    !quest rare_candy summary           # Sonderbonbon-Quests, als Zusammenfassung
    !quest stardust:1000 summary        # Sternenstaub >= 1000, als Zusammenfassung
    ```

=== "Telegram"

    ```
    /quest pikachu summary
    /quest rare_candy summary
    ```

`!tracked` zeigt `summary` neben jeder Regel, die das nutzt.

Eine gruppierte Nachricht führt alle PokéStops mit derselben Belohnung in einem Embed auf, zusammen mit einer statischen Karte, auf der alle markiert sind. Große Gruppen werden automatisch auf mehrere Nachrichten verteilt, damit sie innerhalb der Embed-Limits von Discord bleiben.

Mit dem [Befehl `!summary`](summaries.md) legst du fest, wann diese gruppierten Nachrichten verschickt werden — und kannst den Puffer bei Bedarf sofort zustellen lassen. Ohne Zeitplan sammeln sich passende Quests an, werden aber erst verschickt, wenn du `!summary quest now` ausführst oder eine Zustellzeit festlegst.

!!! note
    Die Zustellung als Zusammenfassung gibt es derzeit nur beim **Quest**-Tracking. Andere Benachrichtigungstypen (Raids, Invasionen usw.) könnten in künftigen Versionen dazukommen.

## Tracking entfernen { #removing-tracks }

=== "Discord"

    ```
    !quest remove spinda                # Pandir-Quests nicht mehr tracken
    !quest remove stardust              # Sternenstaub-Quests nicht mehr tracken
    !quest remove all_items             # Alle Regeln mit Item-Belohnung
    !quest remove all_pokemon           # Alle Regeln mit Pokémon-Belohnung
    !quest remove pokecoins             # PokéMünzen-Quests nicht mehr tracken
    !quest remove pikachu summary       # Nur die Pikachu-Regel mit Zusammenfassung
    !quest remove everything            # Das gesamte Quest-Tracking entfernen
    !quest remove id:12                 # Eine Regel über ihre ID (siehe !tracked)
    !untrack quest id:12                # Dasselbe wie !quest remove id:12
    ```

=== "Telegram"

    ```
    /quest remove spinda
    /quest remove everything
    /quest remove id:12
    ```

Wie beim Hinzufügen kannst du mehrere Belohnungen auf einmal nennen: `!quest remove stardust pikachu` entfernt beide Regeln (5.4+). `summary` grenzt das Entfernen auf Regeln mit Zusammenfassung ein, braucht aber eine Belohnung oder `everything` neben sich.

Ein alleinstehendes `!quest remove` wird abgelehnt: Nenne eine Belohnung, eine ID oder `everything`. Siehe [So funktioniert das Entfernen](commands.md#how-removing-works). `form:` wird beim Entfernen nicht akzeptiert (entfernt wird immer die ganze Art) — die Regel für eine einzelne Form entfernst du über ihre ID. Das einfache `!untrack id:12` entfernt eine *Pokémon*-Regel, keine Quest-Regel.
