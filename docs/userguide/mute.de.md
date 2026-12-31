# Benachrichtigungen stummschalten { #muting-alerts }

`!mute` schaltet Benachrichtigungen für eine bestimmte Arena, ein Pokémon, ein Gebiet, einen PokéStop, eine Kraftquelle oder alle auf einmal stumm — für einen begrenzten Zeitraum. Anders als `!stop` (das alles pausiert) und anders als das Entfernen einer Tracking-Regel ist eine Stummschaltung **vorübergehend** und **gezielt**.

!!! note "Stummschaltungen überstehen keinen Neustart"
    `!mute` ist immer verfügbar — der Betreiber muss nichts einschalten. Stummschaltungen werden nur im Arbeitsspeicher gehalten und gehen verloren, wenn Poracle neu startet; führe den Befehl in dem Fall einfach noch einmal aus.

## Grundlegende Verwendung { #basic-usage }

=== "Discord"

    ```
    !mute pokemon pikachu                       # Pikachu-Benachrichtigungen 1 Stunde lang stummschalten (Standard)
    !mute pokemon pikachu duration:30m          # ...30 Minuten lang
    !mute pokemon pikachu duration:2h           # ...2 Stunden lang
    !mute gym "Hilltop Gym"                     # Eine Arena 1 Stunde lang stummschalten
    !mute area downtown duration:3h             # Alles in diesem Gebiet 3 Stunden lang stummschalten
    !mute everything duration:1h                # ALLE Benachrichtigungen 1 Stunde lang stummschalten
    ```

=== "Telegram"

    ```
    /mute pokemon pikachu
    /mute pokemon pikachu duration:30m
    /mute gym "Hilltop Gym"
    /mute area downtown duration:3h
    /mute everything duration:1h
    ```

Wenn du `duration:` weglässt, gilt die Stummschaltung 1 Stunde lang.

## Bereiche { #scopes }

Das erste Argument legt fest, was stummgeschaltet wird.

| Bereich | Argument | Beispiel |
|---|---|---|
| `everything` | keines | `!mute everything duration:2h` |
| `id:<N>` | die ID einer Tracking-Regel (aus `!tracked`) | `!mute id:42` |
| `gym` | Name oder ID der Arena | `!mute gym "Hilltop Gym"` |
| `pokemon` | Name oder Pokédex-ID des Pokémon | `!mute pokemon pikachu` |
| `area` | ein Gebiet, das du auswählen darfst (wie in `!area list`) | `!mute area downtown` |
| `pokestop` | Hex-ID des PokéStops | `!mute pokestop abc123def456` |
| `station` | ID der Kraftquelle für Dyna-Kämpfe | `!mute station 789...` |

Für den häufigsten Fall gibt es eine Kurzform — ist das erste Argument kein bekanntes Wort für einen Bereich, geht `!mute` davon aus, dass du `pokemon` meinst:

```
!mute pikachu              # dasselbe wie: !mute pokemon pikachu
!mute pikachu duration:2h  # dasselbe wie: !mute pokemon pikachu duration:2h
```

### Eine einzelne Tracking-Regel stummschalten { #muting-one-tracking-rule }

`!mute id:<N>` schaltet nur die Benachrichtigungen einer einzelnen Tracking-Regel stumm; deine anderen Regeln für dasselbe Pokémon, dieselbe Arena oder dasselbe Gebiet bleiben davon unberührt. Die IDs der Regeln zeigt dir `!tracked`.

IDs werden für jeden Benachrichtigungstyp getrennt vergeben, `id:42` kann also sowohl eine Raid-Regel als auch eine Quest-Regel sein. Passt ein einfaches `!mute id:42` auf mehr als eine deiner Regeln, wird es abgelehnt und die Typen werden aufgelistet; verwende dann `!raid mute id:42` oder `!mute raid id:42`. `!unmute` funktioniert genauso (5.4+).

Ab 5.4 behält eine Regel beim Bearbeiten ihre ID. Führst du einen Tracking-Befehl mit neuen Filtern erneut aus (`!track pikachu iv:90` und danach `!track pikachu iv:90 d:500`), wird die bestehende Regel direkt aktualisiert. Eine Stummschaltung der Regel, ein gemerktes `id:N` und die Buttons zum Stummschalten und Abbestellen an bereits gesendeten Benachrichtigungen beziehen sich also weiterhin auf sie. In älteren Versionen bekam eine bearbeitete Regel eine neue ID, und eine zuvor gesetzte Stummschaltung der Regel wirkte nicht mehr.

=== "Discord"

    ```
    !mute id:42                                 # Regel 42 für 1 Stunde stummschalten
    !mute id:42 duration:3h
    !mute raid id:17                            # Angeben, zu welchem Regeltyp die ID gehört
    ```

=== "Telegram"

    ```
    /mute id:42
    /mute raid id:17
    ```

## Syntax für die Dauer { #duration-syntax }

Die Dauer muss als `duration:<value>` angegeben werden. Ein bloßes `2h` wird nicht verstanden.

| Form | Bedeutung |
|---|---|
| `90s` | Sekunden |
| `30m` | Minuten |
| `2h` | Stunden |
| `1h30m` | kombinierte Einheiten (jede Dauer im Go-Format) |
| `7d` | nur ganze Tage — `d` lässt sich nicht mit anderen Einheiten kombinieren (`1d12h` wird abgelehnt; verwende `36h`) |

Eine Einheit ist Pflicht: `duration:30` wird abgelehnt. Lässt du `duration:` ganz weg, dauert die Stummschaltung 1 Stunde.

## Kurzbefehle pro Typ { #per-type-aliases }

Die Tracking-Befehle (`!track`, `!raid`, `!egg`, `!quest`, `!invasion` / `!incident`, `!lure`, `!nest`, `!gym`, `!fort`, `!maxbattle`) akzeptieren `mute` / `unmute` als erstes Argument. Alles danach wird genau wie bei `!mute` / `!unmute` behandelt, es funktioniert also jeder Bereich:

=== "Discord"

    ```
    !raid mute id:17 duration:2h                # dasselbe wie: !mute id:17 duration:2h
    !track mute id:45                           # dasselbe wie: !mute id:45
    !raid mute gym "Hilltop Gym"                # dasselbe wie: !mute gym "Hilltop Gym"
    !invasion mute pokestop abc123def456        # dasselbe wie: !mute pokestop abc123def456
    !maxbattle mute station 789...              # dasselbe wie: !mute station 789...
    !raid mute everything duration:1h           # dasselbe wie: !mute everything duration:1h
    !track mute pikachu                         # dasselbe wie: !mute pokemon pikachu
    !raid mute mewtwo                           # dasselbe wie: !mute pokemon mewtwo
    !gym mute "Hilltop Gym"                     # dasselbe wie: !mute gym "Hilltop Gym"
    !raid unmute gym "Hilltop Gym"              # dasselbe wie: !unmute gym "Hilltop Gym"
    ```

=== "Telegram"

    ```
    /raid mute id:17 duration:2h
    /track mute id:45
    /raid mute gym "Hilltop Gym"
    /track mute pikachu
    /gym mute "Hilltop Gym"
    ```

Das Wort für den Typ grenzt die Stummschaltung nicht ein: `!raid mute gym "Hilltop Gym"` schaltet alle Benachrichtigungen dieser Arena stumm, nicht nur Raids. Ohne Wort für den Bereich schaltet `!gym mute <name>` eine Arena stumm, während `!fort mute`, `!track mute` und die anderen Typen ein Pokémon stummschalten (dieselbe Kurzform wie `!mute <pokemon>`).

!!! note "5.4+"
    Vor 5.4 funktionierten nur `!<type> mute id:<N>`, `!track mute <pokemon>` und `!gym mute <gym>`. Andere Bereiche nach dem Typ (`!raid mute gym …`, `!invasion mute pokestop …`) wurden als Pokémon-Name gelesen, und `!track mute id:N` schaltete die Regel nicht stumm.

## Buttons zum Stummschalten { #mute-buttons }

Manche Benachrichtigungen haben auch einen Button **„Mute this gym (1h)“** (oder ähnlich) — ein Klick darauf bewirkt dasselbe, als würdest du den passenden `!mute`-Befehl ausführen. Buttons müssen vom Betreiber aktiviert werden; siehe [Benachrichtigungsvorlagen (DTS)](../configuration/dtsadvanced.md#interactive-buttons).

Betreiber können außerdem einen Button **Unsubscribe** (Abbestellen) hinzufügen. Er löscht die Tracking-Regel(n), die diese Benachrichtigung ausgelöst haben, dauerhaft, statt sie stummzuschalten (5.4+ bei Benachrichtigungen zu Pokémon und Orten).

## Stummschaltung vorzeitig aufheben { #removing-a-mute-early }

=== "Discord"

    ```
    !unmute pokemon pikachu                     # Die Stummschaltung für Pikachu aufheben
    !unmute gym "Hilltop Gym"                   # Die Stummschaltung einer Arena aufheben
    !unmute area downtown                       # Die Stummschaltung eines Gebiets aufheben
    !unmute id:42                               # Die Stummschaltung einer Regel aufheben
    !unmute everything                          # Alle deine aktiven Stummschaltungen aufheben
    !unmute all                                 # Dasselbe wie 'everything'
    ```

=== "Telegram"

    ```
    /unmute pokemon pikachu
    /unmute everything
    ```

Bei Gebietsnamen spielt Groß- und Kleinschreibung keine Rolle; `!unmute area downtown` beendet also eine mit `!mute area Downtown` gesetzte Stummschaltung (5.4+; ältere Versionen brauchten den Namen in exakt der angezeigten Schreibweise).

Abgelaufene Stummschaltungen verschwinden von selbst — `!unmute` brauchst du nur, um eine vorzeitig zu beenden.

## Aktive Stummschaltungen anzeigen { #viewing-active-mutes }

`!tracked` listet neben deinen Tracking-Regeln auch deine aktiven Stummschaltungen mit der jeweils verbleibenden Zeit auf.

=== "Discord"

    ```
    !tracked
    ```

=== "Telegram"

    ```
    /tracked
    ```

## Wie sich Stummschalten von den Alternativen unterscheidet { #how-mute-differs-from-the-alternatives }

| Wenn du ... willst | Verwende |
|---|---|
| eine Art oder Arena für ein paar Stunden stummschalten | `!mute` |
| alles auf unbestimmte Zeit pausieren | `!stop` |
| zu einer Art dauerhaft nichts mehr erhalten | `!untrack <pokemon>` |
| keine Benachrichtigungen mehr aus einer Gegend, die dich nicht mehr interessiert | `!area remove <area>` |

## Verwandte Befehle { #related-commands }

- [`!stop` / `!start`](commands.md#registration-status) — pausiert alle Benachrichtigungen auf unbestimmte Zeit.
- [`!tracked`](commands.md#registration-status) — Tracking-Regeln und aktive Stummschaltungen ansehen.
- [Benachrichtigungsvorlagen (DTS) — Interaktive Buttons](../configuration/dtsadvanced.md#interactive-buttons) — Betreiber können Benachrichtigungen mit Buttons versehen, die mit einem Klick stummschalten.
