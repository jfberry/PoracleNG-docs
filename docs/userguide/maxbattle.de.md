# Dyna-Kampf-Tracking { #max-battle-tracking }

Tracke Dyna-Kämpfe (Dynamax / Gigadynamax).

!!! tip "Filtersyntax"
    Filter haben die Form `key:value` — `level:5`, `d:500`, `area:downtown`. Die alten Formen `level5` / `d500` funktionieren weiterhin. Siehe [Pokémon-Tracking — Filtersyntax](pokemon.md#filter-syntax).

## Grundlegende Verwendung { #basic-usage }

Nach Level tracken:

=== "Discord"

    ```
    !maxbattle level:5
    !maxbattle level:1-3
    ```

=== "Telegram"

    ```
    /maxbattle level:5
    ```

| Level | Kampf |
|-------|--------|
| 1–4 | Dyna-Kampf mit 1–4 Sternen |
| 5 | Legendärer Dyna-Kampf |
| 7 | Gigadynamax-Kampf |
| 8 | Legendärer Gigadynamax-Kampf |

Dyna-Kämpfe aller Level tracken:

```
!maxbattle everything
```

`everything` legt eine einzige Regel für „alle Level“ an (gespeichert als Level 90; `!tracked` zeigt sie als alle Level an).

Ein bestimmtes Pokémon tracken:

```
!maxbattle charizard
!maxbattle snorlax
```

Pokémon-Regeln greifen bei diesem Pokémon auf jedem Kampflevel.

## Gigadynamax-Filter { #gigantamax-filter }

Mit `gmax` erhältst du nur Benachrichtigungen für Gigadynamax-Varianten:

```
!maxbattle level:5 gmax
!maxbattle charizard gmax
```

## Filteroptionen { #filtering-options }

### Nach Entfernung / Gebieten { #by-distance-areas }

```
!maxbattle level:5 d:500
!maxbattle everything d:1000
!maxbattle level:5 d:1000 location:Work
!maxbattle level:5 area:downtown
```

### Nach Form { #by-form }

```
!maxbattle toxtricity form:low_key
```

Ein unbekannter Formname wird mit einem Fehler abgelehnt. Mit `!info <pokemon> forms` siehst du die gültigen Namen.

### Nach Attacke { #by-move }

```
!maxbattle everything move:flamethrower
!maxbattle charizard move:blast_burn
```

Eine Attacke, die der Bot nicht kennt, wird mit „Unknown move: …“ abgelehnt (5.4+); ältere Versionen behandelten sie als „beliebige Attacke“.

### Typ und Generation { #type-and-generation }

Typnamen und `gen:` **grenzen nur eine Liste von Pokémon ein, die du genannt hast** — sie sind keine eigenständigen Filter:

```
!maxbattle charmander+ squirtle+ fire    # Nur die Feuer-Pokémon (Glumanda-Reihe)
!maxbattle bulbasaur+ machop+ gen:1      # Beide Reihen gehören zur 1. Generation, also bleiben beide
```

Ohne genanntes Pokémon haben sie nichts zum Eingrenzen. Deshalb werden `!maxbattle fire`, `!maxbattle everything gen:1` und `!maxbattle level:5 fire` ab 5.4 mit „Generation and type filters only narrow named pokemon for max battles…“ abgelehnt und nichts wird gespeichert. (Ältere Versionen ignorierten den Filter neben `everything` oder `level:` und trackten jeden Dyna-Kampf.)

## Alle Dyna-Kampf-Optionen { #all-max-battle-options }

| Option | Beschreibung | Beispiel |
|--------|-------------|---------|
| `<pokemon>` | Bestimmtes Pokémon (jedes Level); angehängtes `+` schließt Entwicklungen ein | `charizard` |
| `level:<n>` / `level:<n>-<m>` | Level oder Levelbereich des Dyna-Kampfs | `level:5` |
| `everything` | Alle Level (eine Regel mit Level 90) | `everything` |
| `gmax` | Nur Gigadynamax-Varianten | `gmax` |
| `form:<name>` | Formfilter (nur bei genannten Pokémon) | `form:low_key` |
| `move:<name>` | Nach Attacke filtern | `move:flamethrower` |
| `gen:<n>` | Genannte Pokémon auf eine Generation eingrenzen | `gen:1` |
| `<type>` | Genannte Pokémon auf einen Typ eingrenzen | `fire` |
| `d:<n>` | Entfernung in Metern | `d:500` |
| `location:<name>` | Entfernung von einem benannten Standort (erfordert `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Auf bestimmte Gebiete beschränken | `area:downtown` |
| `template:<n>` | Benachrichtigungsvorlage | `template:2` |
| `clean` | Automatisch löschen, wenn der Dyna-Kampf abläuft | `clean` |
| `remove` | Tracking entfernen | `remove` |

Alte Schreibweisen ohne Doppelpunkt (`level5`, `d500`, `gen1`) funktionieren weiterhin. `edit` wird bei `!maxbattle` nicht akzeptiert.

## Tracking entfernen { #removing-tracking }

Entferne das Tracking für ein Pokémon, ein Level, eine einzelne Regel oder alles:

```
!maxbattle remove charizard          # Alle Glurak-Regeln (jede Form)
!maxbattle remove level:5            # Deine Regel für Level 5
!maxbattle remove level:1-3          # Levelregeln für Level 1 bis 3
!maxbattle remove id:12              # Eine Regel über ihre ID (siehe !tracked)
!maxbattle remove everything         # Das gesamte Dyna-Kampf-Tracking
!untrack maxbattle id:12             # Dasselbe wie !maxbattle remove id:12
```

`remove level:` entfernt nur Levelregeln; Pokémon-Regeln entfernst du, indem du das Pokémon nennst. `form:` wird beim Entfernen nicht akzeptiert (entfernt wird immer die ganze Art); die Regel für eine einzelne Form entfernst du über ihre ID. `gen:` und ein Typ grenzen die genannten Pokémon oder `everything` ein. Ein alleinstehendes `!maxbattle remove` wird abgelehnt. Siehe [So funktioniert das Entfernen](commands.md#how-removing-works).

!!! note "5.4+"
    In älteren Versionen antwortete `!maxbattle remove level:5` mit 👌, entfernte aber nichts; Levelregeln ließen sich nur über die ID oder mit `everything` entfernen.

## Beispiele { #examples }

```
!maxbattle level:5                     # Alle Dyna-Kämpfe mit Level 5
!maxbattle everything d:500            # Alle Level im Umkreis von 500 m
!maxbattle charizard gmax              # Nur Gigadynamax-Glurak
!maxbattle level:7 d:1000 clean        # Gigadynamax-Kämpfe im Umkreis von 1 km, automatisch löschen
```
