# Arena- & Orte-Tracking { #gym-fort-tracking }

Tracke Teamwechsel in Arenen und Änderungen an Orten (PokéStop / Arena / Kraftquelle).

!!! tip "Filtersyntax"
    Filter haben die Form `key:value` — `d:500`, `area:downtown`, `template:2`. Teams sind **einfache Wörter** (`instinct`, `valor`, `red`…) — es gibt kein Präfix `team:`. Siehe [Pokémon-Tracking — Filtersyntax](pokemon.md#filter-syntax).

## Arena-Tracking { #gym-tracking }

Tracke Arenen, die das Team wechseln:

=== "Discord"

    ```
    !gym [team] [options...]
    ```

=== "Telegram"

    ```
    /gym [team] [options...]
    ```

### Nach Team tracken { #track-by-team }

=== "Discord"

    ```
    !gym instinct                       # Von Intuition eroberte Arenen
    !gym valor                          # Von Wagemut eroberte Arenen
    !gym blue                           # Von Weisheit eroberte Arenen
    !gym harmony                        # Arenen, die unbesetzt (grau) werden
    !gym d:500                          # Jeder Teamwechsel im Umkreis von 500 m (kein Team = jedes Team)
    !gym everything                     # Eine Regel pro Team (alle vier Teams)
    ```

=== "Telegram"

    ```
    /gym instinct
    /gym everything
    ```

Teamnamen: `instinct`/`yellow` (Intuition), `valor`/`red` (Wagemut), `mystic`/`blue` (Weisheit), `harmony`/`gray` (unbesetzt). Gemeint ist immer das **neue** Team der Arena nach dem Wechsel.

### Änderungen bei Plätzen und Kämpfen { #slot-and-battle-changes }

Standardmäßig löst eine Arena-Regel nur aus, wenn die Arena das Team wechselt. Mit diesen Schlüsselwörtern (mit Unterstrich) wirst du auch benachrichtigt, wenn das Team gleich bleibt:

=== "Discord"

    ```
    !gym valor slot_changes             # Auch melden, wenn Verteidigerplätze frei oder besetzt werden
    !gym everything battle_changes      # Auch melden, wenn eine Arena angegriffen wird
    !gym mystic slot_changes battle_changes
    ```

=== "Telegram"

    ```
    /gym valor slot_changes
    /gym everything battle_changes
    ```

!!! note
    Für `battle_changes` muss der Admin `enable_gym_battle = true` im Konfigurationsabschnitt `[tracking]` setzen; andernfalls antwortet der Bot „Teamänderungs Tracking ist nicht aktiviert“.

### Nach Entfernung / Gebieten tracken { #track-with-distance-areas }

=== "Discord"

    ```
    !gym instinct d:500                 # Intuition-Arenen im Umkreis von 500 m
    !gym valor area:downtown            # Eroberungen durch Wagemut, auf ein Gebiet beschränkt
    ```

=== "Telegram"

    ```
    /gym instinct d:500
    ```

### Eine bestimmte Arena tracken { #track-a-specific-gym }

`gym:` bindet die Regel an eine einzelne Arena, per Arena-ID oder Name. Mehrteilige Namen müssen zusammenbleiben — verwende Unterstriche oder setze die ganze Option in doppelte Anführungszeichen:

=== "Discord"

    ```
    !gym valor gym:central_park_fountain
    !gym everything "gym:Central Park Fountain" slot_changes
    ```

=== "Telegram"

    ```
    /gym valor gym:central_park_fountain
    ```

Passt der Name auf mehrere Arenen, listet der Bot sie (bis zu 10) mit ihren IDs auf. Admins können diese Option mit dem Schlüssel `specificgym` in `command_security` einschränken; ohne diesen Schlüssel kann sie jeder verwenden.

!!! note
    Bei `!gym` gibt es keine Option `ex` — die EX-Eignung ist ein Filter für Raids und Eier (`!raid level:5 ex`).

## Alle Arena-Optionen { #all-gym-options }

| Option | Beschreibung | Beispiel |
|--------|-------------|---------|
| `instinct` / `valor` / `mystic` / `harmony` (oder `yellow` / `red` / `blue` / `gray`) | Teamfilter (neues Team); weglassen für jedes Team | `valor` |
| `everything` | Je eine Regel für alle vier Teams | `everything` |
| `slot_changes` | Auch bei Änderungen der Verteidigerplätze benachrichtigen | `slot_changes` |
| `battle_changes` | Auch benachrichtigen, wenn in der Arena gekämpft wird (benötigt `enable_gym_battle`) | `battle_changes` |
| `gym:<id\|name>` | Bestimmte Arena (Unterstriche oder Anführungszeichen bei mehrteiligen Namen) | `gym:hilltop_gym` |
| `d:<n>` | Entfernung in Metern | `d:500` |
| `location:<name>` | Entfernung von einem benannten Standort (erfordert `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Auf bestimmte Gebiete beschränken | `area:downtown` |
| `template:<n>` | Benachrichtigungsvorlage | `template:2` |
| `clean` | Abgelaufene Benachrichtigungen automatisch löschen | `clean` |
| `remove` | Tracking entfernen | `remove` |

Alte Schreibweisen ohne Doppelpunkt (`d500`) funktionieren weiterhin.

## Arena-Tracking entfernen { #removing-gym-tracks }

=== "Discord"

    ```
    !gym remove instinct                # Regeln für Intuition entfernen
    !gym remove id:12                   # Eine Regel über ihre ID (siehe !tracked)
    !gym remove everything              # Das gesamte Arena-Tracking entfernen
    ```

=== "Telegram"

    ```
    /gym remove instinct
    /gym remove everything
    ```

Ein alleinstehendes `!gym remove` wird abgelehnt: Nenne ein Team, eine ID oder `everything`. Siehe [So funktioniert das Entfernen](commands.md#how-removing-works).

## Orte-Tracking { #fort-tracking }

Tracke Änderungen an PokéStops, Arenen und Kraftquellen — neue Orte, entfernte und verschobene Orte sowie geänderte Namen, Beschreibungen und Fotos:

=== "Discord"

    ```
    !fort [fort type] [change types...] [options...]
    ```

=== "Telegram"

    ```
    /fort [fort type] [change types...] [options...]
    ```

!!! note
    Das Orte-Tracking ist aktiv, sofern der Admin es nicht mit `disable_fort_update = true` im Konfigurationsabschnitt `[general]` abschaltet.

### Art des Ortes { #fort-type }

Wähle höchstens eine Art; lass sie weg (oder verwende `everything`), um alle Arten von Orten zu tracken:

| Schlüsselwort | Trackt |
|---------|--------|
| `pokestop` | PokéStops |
| `gym` | Arenen |
| `station` | Kraftquellen |
| `everything` | Alles oben Genannte (Standard) |

### Arten von Änderungen { #change-types }

Du kannst beliebig viele angeben; ohne Angabe wirst du über jede Art von Änderung benachrichtigt:

| Schlüsselwort | Benachrichtigt, wenn |
|---------|-------------|
| `new` | ein Ort hinzugefügt wird |
| `removal` | ein Ort entfernt wird |
| `location` | ein Ort verschoben wird |
| `name` | sich der Name ändert |
| `description` | sich die Beschreibung ändert |
| `photo` | sich das Foto ändert |

Mit `include_empty` erhältst du auch Benachrichtigungen zu Orten ohne Namen oder Beschreibung (diese werden standardmäßig übersprungen).

=== "Discord"

    ```
    !fort pokestop new                  # Neue PokéStops
    !fort gym name photo                # Geänderte Namen oder Fotos von Arenen
    !fort everything removal d:1000     # Jeder entfernte Ort im Umkreis von 1 km
    !fort new include_empty area:downtown
    ```

=== "Telegram"

    ```
    /fort pokestop new
    /fort everything removal d:1000
    ```

## Alle Orte-Optionen { #all-fort-options }

| Option | Beschreibung | Beispiel |
|--------|-------------|---------|
| `pokestop` / `gym` / `station` / `everything` | Art des Ortes | `pokestop` |
| `new` / `removal` / `location` / `name` / `description` / `photo` | Arten von Änderungen | `new` |
| `include_empty` | Orte ohne Namen/Beschreibung einschließen | `include_empty` |
| `d:<n>` | Entfernung in Metern | `d:1000` |
| `location:<name>` | Entfernung von einem benannten Standort (erfordert `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Auf bestimmte Gebiete beschränken | `area:downtown` |
| `template:<n>` | Benachrichtigungsvorlage | `template:2` |
| `remove` | Tracking entfernen | `remove` |

`!fort` akzeptiert weder `clean` noch `edit`.

## Orte-Tracking entfernen { #removing-fort-tracks }

=== "Discord"

    ```
    !fort remove pokestop               # Deine PokéStop-Regeln entfernen
    !fort remove id:12                  # Eine Regel über ihre ID (siehe !tracked)
    !fort remove everything             # Das gesamte Orte-Tracking entfernen
    ```

=== "Telegram"

    ```
    /fort remove pokestop
    /fort remove everything
    ```

Ein alleinstehendes `!fort remove` wird abgelehnt: Nenne eine Art von Ort (oder mehrere), eine ID oder `everything`. Siehe [So funktioniert das Entfernen](commands.md#how-removing-works).
