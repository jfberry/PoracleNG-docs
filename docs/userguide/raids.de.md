# Raids & Eier { #raids-eggs }

Tracke Raid-Bosse und Raid-Eier nach Level, Pokémon, Team und mehr.

!!! tip "Filtersyntax"
    Filter haben die Form `key:value` — z. B. `level:5`, `d:1000`, `move:psystrike`. Die alten Formen `level5` / `d1000` werden noch akzeptiert. Teams sind **einfache Wörter** (`valor`, `red`) — es gibt kein Präfix `team:`. Alle Einzelheiten unter [Pokémon-Tracking — Filtersyntax](pokemon.md#filter-syntax).

!!! note "Mehrteilige Schlüsselwörter"
    Der Bot trennt Befehle an Leerzeichen. Schlüsselwörter, die ein Leerzeichen enthalten, musst du deshalb mit Unterstrichen schreiben (oder in doppelte Anführungszeichen setzen): `mega_legendary`, `shadow_legendary`, `ultra_beast`, `rsvp_only`, `no_rsvp`. `mega legendary` mit Leerzeichen wird als zwei einzelne Wörter gelesen.

## Raid-Tracking { #raid-tracking }

Bestimmte Raid-Bosse tracken:

=== "Discord"

    ```
    !raid mewtwo                        # Mewtu-Raids tracken
    !raid articuno zapdos moltres       # Mehrere Bosse, einer davon genügt
    !raid level:5                       # Alle Level-5-Raids
    ```

=== "Telegram"

    ```
    /raid mewtwo
    /raid articuno zapdos moltres
    /raid level:5
    ```

### Nach Level tracken { #track-by-level }

=== "Discord"

    ```
    !raid level:1                       # Raids der Stufe 1
    !raid level:3                       # Raids der Stufe 3
    !raid level:1-5                     # Stufe 1 bis 5 (eine Regel pro Level)
    !raid legendary                     # Level 5
    !raid mega                          # Level 6 (Mega-Raids)
    !raid mega_legendary                # Level 7
    !raid ultra_beast                   # Level 8
    !raid elite                         # Level 9
    !raid primal                        # Level 10
    !raid shadow                        # Alle Crypto-Level (11-15)
    !raid shadow_legendary              # Nur Level 15
    !raid everything                    # Alle Raid-Level
    ```

=== "Telegram"

    ```
    /raid level:5
    /raid shadow
    /raid everything
    ```

Pro Befehl wird nur **ein** Levelfilter gelesen — bei `!raid legendary mega` oder `!raid level:1 level:3` wird das zweite Wort abgelehnt. Verwende einen Bereich (`level:1-5`), einzelne Befehle oder das Trennzeichen `|`, um mehrere in einer Nachricht hinzuzufügen:

```
!raid legendary | mega | shadow_legendary
```

| Level | Schlüsselwort |
|-------|--------------|
| 1–4 | `level:1` … `level:4` |
| 5 | `legendary` |
| 6 | `mega` |
| 7 | `mega_legendary` |
| 8 | `ultra_beast` |
| 9 | `elite` |
| 10 | `primal` |
| 11–14 | `level:11` … `level:14` (Crypto, 1–4 Sterne) |
| 15 | `shadow_legendary` |
| 11–15 | `shadow` (alle Crypto-Level) |

!!! warning "Kein Tracking nach Typ oder Generation bei Raids"
    Raid-Regeln gelten entweder *für einen Boss* oder *für ein Level*. Pokémon-Typen (`dragon`, `fire`) und `gen:` sind keine Raid-Filter: Ab 5.4 wird `!raid dragon` oder `!raid everything gen:1` mit „Unbekannt: …“ abgelehnt und nichts wird gespeichert. (Ältere Versionen ignorierten sie bei einer Levelregel stillschweigend, sodass `!raid everything dragon` jeden Raid trackte.) Nenne stattdessen die Bosse, die du willst.

### Nach Form oder Kostüm tracken { #track-by-form-or-costume }

`form:` grenzt einen genannten Boss auf eine Form ein; `costume:` grenzt nach Kostüm ein (Name oder ID, `costume:0` = kein Kostüm):

=== "Discord"

    ```
    !raid giratina form:origin          # Nur Giratina in der Urform
    !raid pikachu costume:0             # Nur Pikachu ohne Kostüm
    !raid level:1 costume:5             # Level-1-Raids mit Kostüm-ID 5
    ```

=== "Telegram"

    ```
    /raid giratina form:origin
    /raid pikachu costume:0
    ```

Ein unbekannter Form- oder Kostümname wird mit einem Fehler abgelehnt, statt stillschweigend jede Form zu tracken. Mit `!info <pokemon> forms` / `!info <pokemon> costumes` siehst du die gültigen Namen.

### Nach Team tracken { #track-by-team }

Filtere nach Raids an Arenen, die ein bestimmtes Team hält. Teams sind einfache Wörter:

=== "Discord"

    ```
    !raid mewtwo instinct               # Mewtu an gelben Arenen
    !raid level:5 valor                 # Level 5 an roten Arenen
    !raid level:5 blue                  # Level 5 an blauen Arenen (Weisheit)
    !raid level:5 harmony               # Level 5 an unbesetzten (grauen) Arenen
    ```

=== "Telegram"

    ```
    /raid mewtwo instinct
    /raid level:5 valor
    ```

Teamnamen: `instinct`/`yellow` (Intuition), `valor`/`red` (Wagemut), `mystic`/`blue` (Weisheit), `harmony`/`gray` (unbesetzt).

### EX-fähige Raids tracken { #track-ex-eligible-raids }

=== "Discord"

    ```
    !raid level:5 ex                    # Level-5-Raids nur an EX-fähigen Arenen
    ```

=== "Telegram"

    ```
    /raid level:5 ex
    ```

### Eine bestimmte Arena tracken { #track-a-specific-gym }

`gym:` bindet die Regel an eine einzelne Arena, per Arena-ID oder Name. Mehrteilige Namen müssen zusammenbleiben — verwende Unterstriche oder setze die ganze Option in doppelte Anführungszeichen:

=== "Discord"

    ```
    !raid level:5 gym:central_park_fountain
    !raid level:5 "gym:Central Park Fountain"
    ```

=== "Telegram"

    ```
    /raid level:5 gym:central_park_fountain
    ```

Passt der Name auf mehrere Arenen, listet der Bot sie (bis zu 10) mit ihren IDs auf, damit du den Befehl mit der genauen ID wiederholen kannst. Für die Arenasuche muss die Scanner-Datenbank eingerichtet sein.

### Nach Attacke tracken { #track-by-move }

=== "Discord"

    ```
    !raid mewtwo move:psystrike         # Mewtu mit Psychostoß
    !raid mewtwo move:ice_beam          # Unterstriche (oder "ice beam") bei mehrteiligen Attacken
    ```

=== "Telegram"

    ```
    /raid mewtwo move:psystrike
    ```

Eine Attacke, die der Bot nicht kennt, wird mit „Unknown move: …“ abgelehnt (5.4+). Ältere Versionen behandelten sie als „beliebige Attacke“ und trackten den Boss trotzdem. Mit `!info moves` kannst du die Namen der Attacken nachsehen.

### Nach Entfernung / Gebieten tracken { #track-with-distance-areas }

=== "Discord"

    ```
    !raid level:5 d:1000                # Level 5 bis 1 km von deinem Standardstandort
    !raid level:5 d:1500 location:Work  # 1,5 km um deinen benannten Standort "Work"
    !raid level:5 area:financial        # Level 5, auf ein Gebiet beschränkt
    ```

=== "Telegram"

    ```
    /raid level:5 d:1000
    /raid level:5 area:financial
    ```

Die Regeln für `location:` und `area:` stehen unter [Gebiete & Standorte](areas.md#per-rule-overrides).

### Updates zu Zusagen (RSVP) { #rsvp-updates }

=== "Discord"

    ```
    !raid level:5 rsvp                  # Erste Benachrichtigung plus Update bei jeder Änderung der Zusagen
    !raid level:5 rsvp_only             # Nur benachrichtigen, solange es Zusagen für den Raid gibt
    !raid level:5 no_rsvp               # Nur die erste Benachrichtigung (Standard)
    ```

=== "Telegram"

    ```
    /raid level:5 rsvp
    /raid level:5 rsvp_only
    ```

## Ei-Tracking { #egg-tracking }

Tracke Raid-Eier, bevor sie schlüpfen:

=== "Discord"

    ```
    !egg level:5                        # Level-5-Eier
    !egg level:1-3                      # Eier mit Level 1, 2 und 3
    !egg level:1 | level:3              # Eier mit Level 1 und Level 3
    !egg shadow                         # Alle Crypto-Ei-Level
    !egg everything                     # Alle Ei-Level
    ```

=== "Telegram"

    ```
    /egg level:5
    /egg everything
    ```

### Optionen für Eier { #egg-options }

Eier unterstützen dieselben Optionen für Levelnamen, Team, Arena, Entfernung, Gebiet, EX, RSVP, `clean`/`edit` und Vorlage wie Raids (aber weder Pokémon noch `form:`, `costume:` oder `move:`):

=== "Discord"

    ```
    !egg level:5 ex                     # Level-5-Eier an EX-Arenen
    !egg level:5 instinct d:500         # Level-5-Eier an gelben Arenen im Umkreis von 500 m
    ```

=== "Telegram"

    ```
    /egg level:5 ex
    ```

## Alle Optionen für Raids und Eier { #all-raidegg-options }

| Option | Beschreibung | Beispiel |
|--------|-------------|---------|
| `<pokemon>` | Raid-Boss (nur Raids); angehängtes `+` schließt Entwicklungen ein | `mewtwo` |
| `level:<n>` / `level:<n>-<m>` | Raid-Level oder Levelbereich | `level:5` |
| `legendary` / `mega` / `mega_legendary` / `ultra_beast` / `elite` / `primal` / `shadow` / `shadow_legendary` | Levelnamen (siehe Tabelle oben) | `legendary` |
| `form:<name>` | Form des Bosses (nur Raids) | `form:origin` |
| `costume:<name\|id>` | Kostüm des Bosses; `costume:0` = kein Kostüm (nur Raids) | `costume:0` |
| `move:<name>` | Bestimmte Attacke (nur Raids) | `move:psystrike` |
| `instinct` / `valor` / `mystic` / `harmony` (oder `yellow` / `red` / `blue` / `gray`) | Filter nach Team der Arena | `valor` |
| `ex` | Nur EX-fähige Arenen | `ex` |
| `gym:<id\|name>` | Bestimmte Arena (Unterstriche oder Anführungszeichen bei mehrteiligen Namen) | `gym:hilltop_gym` |
| `d:<n>` | Entfernung in Metern | `d:1000` |
| `location:<name>` | Entfernung von einem benannten Standort (erfordert `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Auf bestimmte Gebiete beschränken | `area:downtown` |
| `rsvp` | Erste Benachrichtigung plus Updates bei geänderten Zusagen | `rsvp` |
| `rsvp_only` | Nur benachrichtigen, solange es Zusagen gibt | `rsvp_only` |
| `no_rsvp` | Nur die erste Benachrichtigung (Standard) | `no_rsvp` |
| `template:<n>` | Benachrichtigungsvorlage | `template:2` |
| `clean` | Automatisch löschen, wenn der Raid endet | `clean` |
| `edit` | Eine einzige Nachricht, die bei Änderungen am Raid direkt bearbeitet wird | `edit` |
| `everything` | Alle Level | `everything` |
| `remove` | Tracking entfernen | `remove` |

Alte Schreibweisen ohne Doppelpunkt (`level5`, `d1000`) funktionieren weiterhin.

## Tracking entfernen { #removing-tracks }

=== "Discord"

    ```
    !raid remove mewtwo                 # Mewtu-Raids nicht mehr tracken (alle Formen)
    !raid remove pikachu costume:0      # Nur die Regel für Pikachu ohne Kostüm
    !raid remove level:5                # Level-5-Raids nicht mehr tracken
    !raid remove everything             # Das gesamte Raid-Tracking entfernen
    !raid remove id:12                  # Eine Raid-Regel über ihre ID entfernen (siehe !tracked)
    !egg remove level:5                 # Level-5-Eier nicht mehr tracken
    !egg remove everything              # Das gesamte Ei-Tracking entfernen
    !untrack raid id:12                 # Dasselbe wie !raid remove id:12
    ```

=== "Telegram"

    ```
    /raid remove mewtwo
    /raid remove everything
    /egg remove everything
    ```

`form:` wird beim Entfernen **nicht** akzeptiert — entfernt wird immer die ganze Art. Deshalb wird `!raid remove giratina form:origin` abgelehnt, statt alle Giratina-Regeln zu löschen. Um die Regel für eine einzelne Form zu entfernen, verwende ihre ID aus `!tracked` (`!raid remove id:12`).

Auch Team, Attacke oder andere Filter werden beim Entfernen nicht akzeptiert: `!raid remove level:5 mystic` wird abgelehnt, damit es nicht versehentlich die Level-5-Regeln aller Teams löscht. `costume:` funktioniert neben einem genannten Pokémon, einem Level oder `everything`. Ein alleinstehendes `!raid remove` oder `!egg remove` wird abgelehnt. Siehe [So funktioniert das Entfernen](commands.md#how-removing-works).

!!! note
    Das einfache `!untrack id:12` entfernt eine **Pokémon**-Regel. Für Raid- und Ei-Regeln verwende `!raid remove id:12` / `!egg remove id:12` oder `!untrack raid id:12` / `!untrack egg id:12`.
