# Infos & Abfragen { #info-lookups }

Mit `!info` schlägst du Pokémon, Items und den aktuellen Spielstatus nach. Dafür brauchst du kein Tracking — es sind reine Abfragen, die du jederzeit ausführen kannst, um deine Tracking-Regeln zu planen.

## Pokémon-Details { #pokemon-details }

=== "Discord"

    ```
    !info pikachu                       # Nach Name
    !info 25                            # ...oder nach Pokédex-ID
    !info vulpix form:alola             # Eine bestimmte Form
    !info pikachu forms                 # Vollständige Liste der Formen
    !info pikachu costumes              # Kürzlich bei Pikachu gesichtete Kostüme
    ```

=== "Telegram"

    ```
    /info pikachu
    /info 25
    /info vulpix form:alola
    /info pikachu forms
    ```

Liefert Basiswerte, Generation, Typen (mit Wetterboost, Stärken und Schwächen), Entwicklungsreihe und die WP bei 100 % IV auf Level 15, 20, 25, 40, 50 und 51. Wenn dein Server Daten dazu hat, siehst du außerdem die beobachtete Shiny-Rate und diese Abschnitte:

| Abschnitt | Inhalt |
|---------|---------------|
| Kürzlich gesichtete Formen | Formen dieser Art, die bei letzten Spawns gesichtet wurden |
| Kürzlich gesichtete Raid-Formen | Formen, die kürzlich als Raid-Boss gesichtet wurden |
| Kürzlich gesichtete Kostüme | Kostüme, die kürzlich bei Spawns gesichtet wurden |
| Kürzlich gesichtete Raid-Kostüme | Kostüme, die kürzlich bei Raid-Bossen gesichtet wurden |
| Verfügbare Formen | Alle Formen aus den Spieldaten (die ersten 10; alle mit `!info <pokemon> forms`) |

Jeder Eintrag wird so ausgegeben, dass du ihn direkt fürs Tracking übernehmen kannst — z. B. `vulpix form:alola` oder `pikachu costume:holiday_2016`. Kopiere ihn einfach in `!track` oder `!raid`.

Wenn deine Sprache nicht Englisch ist, funktioniert ab 5.4 in `!info <pokemon> form:…` neben `form:` auch das übersetzte Präfix für Formen (z. B. Französisch `forme:`).

`!info <pokemon> forms` zeigt die Listen der kürzlich gesichteten und aller Formen ungekürzt; `!info <pokemon> costumes` zeigt alle Kostüme, die kürzlich bei dieser Art gesichtet wurden (Spawns und Raids zusammen).

## Kostüme { #costumes }

=== "Discord"

    ```
    !info costumes                      # Alle bekannten Kostüme: ID — Name
    ```

=== "Telegram"

    ```
    /info costumes
    ```

Verwende die ID oder den Namen mit `costume:` — z. B. `!track pikachu costume:5`. Kostüm `0` (kein Kostüm) wird nicht aufgelistet, kann aber als `costume:0` verwendet werden.

## Attacken { #moves }

=== "Discord"

    ```
    !info moves                         # Alle Attacken + IDs auflisten
    ```

=== "Telegram"

    ```
    /info moves
    ```

Praktisch, um beim Tracking die richtige Bezeichnung für `move:` zu finden — z. B. `!raid mewtwo move:psystrike`.

## Items { #items }

=== "Discord"

    ```
    !info items                         # Alle Items auflisten, die der Bot kennt
    ```

=== "Telegram"

    ```
    /info items
    ```

Die Liste enthält **genau die Bezeichnungen**, die du in `!quest <item>` verwendest (Leerzeichen durch Unterstriche ersetzen: `golden_razz_berry`, `silver_pinap_berry`).

## Aktuelles Wetter { #current-weather }

=== "Discord"

    ```
    !info weather                       # Wetter an deinem Standort
    !info weather 51.50,-0.12           # Wetter an bestimmten Koordinaten
    ```

=== "Telegram"

    ```
    /info weather
    /info weather 51.50,-0.12
    ```

Zeigt das aktuelle Wetter im Spiel für die S2-Wetterzelle an deiner `!location` (oder an den angegebenen Koordinaten), die dadurch verstärkten Typen und, falls verfügbar, die Vorhersage für die nächste Stunde.

## Verfügbare Vorlagen { #available-templates }

=== "Discord"

    ```
    !info templates                     # Nummern der auf diesem Server geladenen DTS-Vorlagen
    ```

=== "Telegram"

    ```
    /info templates
    ```

Die Liste zeigt dir, welche Werte du bei `template:N` in deinen Tracking-Regeln verwenden kannst — zeigt `!info templates` z. B. `1, 2, dark` an, dann ist `!track pikachu template:dark` gültig.

## Seltenheitsstufen { #rarity-tiers }

=== "Discord"

    ```
    !info rarity                        # Aufschlüsselung nach Stufe: häufig → ultraselten
    ```

=== "Telegram"

    ```
    /info rarity
    ```

Listet auf, welche Arten zu welcher Seltenheitsstufe gehören. Kombiniere das mit `rarity:`-Filtern — z. B. `!track everything rarity:4-5`, um alles zu tracken, was sehr selten oder ultraselten ist.

## Shiny-Raten { #shiny-rates }

=== "Discord"

    ```
    !info shiny                         # Beobachtete Shiny-Raten pro Art
    ```

=== "Telegram"

    ```
    /info shiny
    ```

Die Werte beruhen auf Stichproben und gelten nur für diesen Server — sie zeigen, was der Scanner *deines* Servers beobachtet hat, nicht die Grundraten im Spiel.

## Abfragen für Admins { #admin-lookups }

Admins haben außerdem:

| Befehl | Beschreibung |
|---------|-------------|
| `!info dts` | Übersicht der geladenen DTS-Vorlagen nach Typ und Plattform |
| `!info translate <word>` | Eine Übersetzung prüfen — Schlüsselsuche für ein Wort in beide Richtungen |

`!info poracle` und `!info config` heißen jetzt `!poracle-admin status` und `!poracle-admin config`; die alten Formen geben nur noch einen Hinweis auf den neuen Befehl aus.

## Siehe auch { #related }

- [Pokémon-Tracking](pokemon.md) — `!track` nutzt alles, was `!info` ausgibt.
- [Quests](quests.md) — `!info items` ist die maßgebliche Liste der Bezeichnungen für `!quest <item>`.
- [`!tracked`](commands.md#registration-status) — zeigt deine aktiven Tracking-Regeln.
