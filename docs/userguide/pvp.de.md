# PvP-Tracking { #pvp-tracking }

Tracke Pokémon anhand ihrer Ränge in den PvP-Ligen (Player vs. Player, Spieler gegen Spieler). PoracleNG berechnet PvP-Ränge für die Superliga, die Hyperliga und den Little Cup.

!!! tip "Filtersyntax"
    PvP-Filter haben die Form `key:value`: `great:5`, `ultra:1-10`, `greatcp:1400`. Ein einzelner Wert mit Doppelpunkt (`great:5`) bedeutet „Rang 5 oder besser“; Bereiche (`great:1-5`) sind besser, wenn du klare Grenzen setzen willst. Alle Einzelheiten unter [Pokémon-Tracking — Filtersyntax](pokemon.md#filter-syntax).

## So funktionieren PvP-Ränge { #how-pvp-ranks-work }

PvP-Ränge werden aus dem Statusprodukt eines Pokémon (ATK × DEF × STA) an der WP-Grenze der Liga berechnet. Rang 1 ist die bestmögliche IV-Verteilung für diese Liga. **Niedrigere Rangzahlen sind besser.**

## Grundlegendes PvP-Tracking { #basic-pvp-tracking }

Tracke Pokémon nach ihrem PvP-Rang in einer bestimmten Liga:

=== "Discord"

    ```
    !track pikachu great:5              # Superliga Rang 1-5
    !track pikachu ultra:10             # Hyperliga Rang 1-10
    !track pikachu little:5             # Little Cup Rang 1-5
    ```

=== "Telegram"

    ```
    /track pikachu great:5
    /track pikachu ultra:10
    /track pikachu little:5
    ```

### Einen Rangbereich tracken { #track-a-range-of-ranks }

=== "Discord"

    ```
    !track pikachu great:1-5            # Superliga Rang 1 bis 5
    !track pikachu ultra:1-3            # Hyperliga Top 3
    ```

=== "Telegram"

    ```
    /track pikachu great:1-5
    ```

### Grenze für den besten Rang { #best-rank-bound }

`great:5` bedeutet Rang 1–5. Um nur den *besten* gewünschten Rang festzulegen (zum Beispiel, um die allerbesten Ränge zu überspringen, die du schon hast), verwende `greathigh:` / `ultrahigh:` / `littlehigh:`:

=== "Discord"

    ```
    !track pikachu greathigh:3 great:20  # Superliga Rang 3 bis 20
    ```

=== "Telegram"

    ```
    /track pikachu greathigh:3 great:20
    ```

### Mit Mindest-WP tracken { #track-with-minimum-cp }

So stellst du sicher, dass das Pokémon in dieser Liga eine Mindestzahl an WP erreicht:

=== "Discord"

    ```
    !track pikachu great:5 greatcp:1400  # Superliga Rang 5 oder besser, WP >= 1400
    !track pikachu ultra:10 ultracp:2350 # Hyperliga Rang 10 oder besser, WP >= 2350
    ```

=== "Telegram"

    ```
    /track pikachu great:5 greatcp:1400
    ```

### Alles nach PvP-Rang tracken { #track-everything-by-pvp-rank }

=== "Discord"

    ```
    !track everything great:1           # Alle Superliga-Pokémon mit Rang 1
    !track everything ultra:5           # Alle Hyperliga-Pokémon in den Top 5
    ```

=== "Telegram"

    ```
    /track everything great:1
    /track everything ultra:5
    ```

### Mehrere Ligen kombinieren { #combine-multiple-leagues }

Du kannst mehrere Ligen in einem Befehl kombinieren (es genügt, wenn eine davon zutrifft):

=== "Discord"

    ```
    !track pikachu great:1-10 ultra:1-10
    ```

=== "Telegram"

    ```
    /track pikachu great:1-10 ultra:1-10
    ```

### PvP mit Levelobergrenze { #pvp-with-level-cap }

Lege eine PvP-Levelobergrenze für die Berechnung fest:

=== "Discord"

    ```
    !track pikachu great:5 cap:50       # Superliga Rang 5 bei Levelobergrenze 50
    !track pikachu great:5 cap:51       # Bei Levelobergrenze 51 (bester Kumpel)
    ```

=== "Telegram"

    ```
    /track pikachu great:5 cap:50
    ```

!!! note
    Welche Levelobergrenzen verfügbar sind, hängt von der Konfiguration deines Admins ab (`[pvp] level_caps`). Mit `cap:0` passt jede eingerichtete Obergrenze. Eine nicht eingerichtete Obergrenze wird abgelehnt, zusammen mit einer Liste der gültigen Werte.

## Ränge von Mega-Entwicklungen { #mega-evolution-ranks }

PvP-Ränge können nicht nur für die Grundform eines Pokémon berechnet werden, sondern auch für seine Mega-Entwicklung. Füge einer PvP-Regel `mega` hinzu, um nach dem Rang der Mega-Entwicklung zu filtern:

=== "Discord"

    ```
    !track charmander+ great:10 mega     # Rang als beliebige Mega-Entwicklung (Mega X oder Mega Y)
    !track charizard ultra:5 mega:x      # Nur Rang als Mega-Glurak X
    !track charizard ultra:5 mega:y      # Nur Rang als Mega-Glurak Y
    ```

=== "Telegram"

    ```
    /track charmander+ great:10 mega
    /track charizard ultra:5 mega:x
    ```

| Regel | Trifft zu auf |
|------|---------|
| ohne `mega` | Nur Ränge der Grundform — außer dein Admin hat `[pvp] include_mega_evolution` eingeschaltet, dann passen auch Mega-Ränge |
| `mega` | Nur Ränge von Mega-/temporären Entwicklungen (jede Variante) |
| `mega:x` / `mega:y` | Nur diese bestimmte Mega-Variante |

Die `mega`-Schlüsselwörter haben immer Vorrang vor der Servervorgabe `include_mega_evolution`.

!!! note
    `mega` wirkt nur zusammen mit einem Ligafilter (`great:`, `ultra:`, `little:` …); bei einer Regel ohne PvP wird es ignoriert. Verlangst du `mega:x` / `mega:y` bei einer Art, die keine solche Mega-Form hat, wird die Regel trotzdem gespeichert, aber die Antwort warnt dich, dass sie nie zutreffen kann.

## Servergrenzen { #server-limits }

Die `[pvp]`-Einstellungen deines Admins begrenzen, was du tracken kannst:

- **Schlechtester Rang** — der von dir angegebene Rang ist auf `filter_max_rank` gedeckelt (10 in der Beispielkonfiguration). Mit dieser Einstellung wird `great:100` als `great:10` gespeichert.
- **Mindest-WP** — Ligaregeln erhalten Mindest-WP von wenigstens `filter_great_min_cp` / `filter_ultra_min_cp` / `filter_little_min_cp` (1400 / 2350 / 450 in der Beispielkonfiguration), auch wenn du bei `greatcp:` usw. einen niedrigeren Wert angibst.
- **Berechtigung** — dein Admin kann das PvP-Tracking auf bestimmte Nutzer oder Rollen beschränken.

## PvP mit anderen Filtern kombinieren { #combining-pvp-with-other-filters }

PvP-Tracking lässt sich mit anderen Optionen des Pokémon-Trackings kombinieren:

=== "Discord"

    ```
    !track pikachu great:5 d:500        # Superliga Rang 5, im Umkreis von 500 m
    !track pikachu great:5 clean        # Mit automatischem Löschen
    !track pikachu great:5 template:2   # Mit bestimmter Vorlage
    ```

=== "Telegram"

    ```
    /track pikachu great:5 d:500
    ```

## PvP-Optionen { #pvp-options }

| Option | Beschreibung | Beispiel |
|--------|-------------|---------|
| `great:<n>` oder `great:<low>-<high>` | Rang in der Superliga (1500 WP) | `great:5`, `great:1-5` |
| `ultra:<n>` oder `ultra:<low>-<high>` | Rang in der Hyperliga (2500 WP) | `ultra:10`, `ultra:1-10` |
| `little:<n>` oder `little:<low>-<high>` | Rang im Little Cup (500 WP) | `little:5`, `little:1-5` |
| `greathigh:<n>`, `ultrahigh:<n>`, `littlehigh:<n>` | Bester Rang, der noch passt | `greathigh:3` |
| `greatcp:<n>` | Mindest-WP für einen Treffer in der Superliga | `greatcp:1400` |
| `ultracp:<n>` | Mindest-WP für einen Treffer in der Hyperliga | `ultracp:2350` |
| `littlecp:<n>` | Mindest-WP für einen Treffer im Little Cup | `littlecp:450` |
| `cap:<n>` | PvP-Levelobergrenze | `cap:50`, `cap:51` |
| `mega` | Ränge von Mega-Entwicklungen berücksichtigen (jede Variante) | `mega` |
| `mega:x`, `mega:y` | Ränge einer bestimmten Mega-Variante berücksichtigen | `mega:x` |

Alte Schreibweisen ohne Doppelpunkt (`great5`, `greatcp1400`, `cap50`) funktionieren weiterhin.

## So sehen die Benachrichtigungen aus { #how-alerts-look }

Wenn ein Pokémon zu deinem PvP-Tracking passt, enthält die Benachrichtigung:

- den PvP-Rang in der passenden Liga
- die WP an der Grenze der Liga
- das Statusprodukt in Prozent
- falls sich das Pokémon in etwas mit gutem PvP-Rang entwickeln kann, auch diese Information (sofern dein Admin das direkte Tracking von Entwicklungen aktiviert hat)
