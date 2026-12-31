# Pokémon-Tracking { #pokemon-tracking }

Tracke wilde Pokémon-Spawns mit anpassbaren Filtern für IV, Level, WP, PvP-Rang, Seltenheit und mehr.

## Filtersyntax { #filter-syntax }

Alle Filter haben die Form `key:value` — z. B. `iv:90`, `cp:2000-3000`, `d:500`. **Bereiche** werden als `low-high` geschrieben (z. B. `iv:90-100`, `level:25-35`) und sind der beste Weg, um einen Mindest- und einen Höchstwert zugleich festzulegen.

Ein einfacher Mindestwert mit Doppelpunkt (`iv:99` für „mindestens 99 % IV“) ist völlig in Ordnung und üblich — einen Bereich brauchst du erst, wenn du auch eine Obergrenze willst. Nimm immer lieber `iv:90-100` als `miniv:90 maxiv:100`; der Bereich ist besser lesbar und leichter zu bearbeiten.

!!! note "Alte Schreibweisen funktionieren weiterhin"
    Die ältere Syntax (`iv90`, `cp2000`, `d500`, `maxiv50`) wird noch akzeptiert, aber Dokumentation und Beispiele verwenden durchgehend die Schreibweise mit Doppelpunkt und Bereichen. Wenn du Skripte schreibst, nimm künftig am besten die Form mit Doppelpunkt.

## Grundlegende Verwendung { #basic-usage }

=== "Discord"

    ```
    !track <pokemon_name> [options...]
    ```

=== "Telegram"

    ```
    /track <pokemon_name> [options...]
    ```

## Beispiele { #examples }

### Ein bestimmtes Pokémon tracken { #track-a-specific-pokemon }

=== "Discord"

    ```
    !track pikachu
    !track 25
    ```

=== "Telegram"

    ```
    /track pikachu
    /track 25
    ```

Du kannst entweder den Namen des Pokémon oder seine Pokédex-Nummer verwenden.

### Mit IV-Filter tracken { #track-with-iv-filter }

=== "Discord"

    ```
    !track pikachu iv:90          # IV 90 % oder höher
    !track pikachu iv:90-100      # IV zwischen 90 % und 100 %
    !track gible iv:0             # IV 0 % (Nundo)
    ```

=== "Telegram"

    ```
    /track pikachu iv:90
    /track pikachu iv:90-100
    /track gible iv:0
    ```

### Nach Level und WP tracken { #track-by-level-and-cp }

=== "Discord"

    ```
    !track pikachu level:35              # Ab Level 35
    !track pikachu level:30-35           # Level 30 bis 35
    !track pikachu cp:2000               # Ab 2000 WP
    !track pikachu cp:2000-3000          # WP zwischen 2000 und 3000
    ```

=== "Telegram"

    ```
    /track pikachu level:35
    /track pikachu level:30-35
    /track pikachu cp:2000
    ```

### Nach einzelnen Werten tracken { #track-by-individual-stats }

=== "Discord"

    ```
    !track pikachu atk:15                       # Angriff 15
    !track pikachu atk:15 def:15 sta:15         # Perfekte IV (einzelne Werte)
    !track pikachu atk:0 def:0 sta:0            # Nundo (alle Werte 0)
    !track pikachu atk:13-15 def:13-15 sta:13-15 # Nahezu perfekte Bereiche
    ```

=== "Telegram"

    ```
    /track pikachu atk:15
    /track pikachu atk:15 def:15 sta:15
    ```

### Nach Entfernung tracken { #track-by-distance }

=== "Discord"

    ```
    !track pikachu iv:100 d:500          # Bis 500 m von deinem Standardstandort
    !track pikachu iv:90 d:2000          # Bis 2 km entfernt
    !track pikachu iv:100 d:500 location:Work  # 500 m um deinen benannten Standort "Work"
    ```

=== "Telegram"

    ```
    /track pikachu iv:100 d:500
    /track pikachu iv:90 d:2000
    ```

!!! note
    Für das Tracking nach Entfernung muss mit `!location` ein Standort festgelegt sein. Mehr zu Standardstandort, benannten Standorten und Anpassungen pro Regel unter [Gebiete & Standorte](areas.md).

### In bestimmten Gebieten tracken { #track-in-specific-areas }

=== "Discord"

    ```
    !track pikachu iv:100 area:downtown          # Auf ein Gebiet beschränkt
    !track pikachu iv:100 area:downtown,uptown   # Oder auf mehrere
    ```

=== "Telegram"

    ```
    /track pikachu iv:100 area:downtown,uptown
    ```

`area:` und `d:` schließen sich gegenseitig aus — siehe [Anpassungen pro Regel](areas.md#per-rule-overrides).

### Alles tracken { #track-everything }

=== "Discord"

    ```
    !track everything iv:100             # Alle Pokémon mit 100 % IV
    !track everything iv:0               # Alle Nundos
    !track everything level:35           # Alle ab Level 35
    ```

=== "Telegram"

    ```
    /track everything iv:100
    /track everything iv:0
    /track everything level:35
    ```

!!! warning
    `!track everything` ohne Filter ist für Nicht-Admins nicht erlaubt, um eine Flut von Benachrichtigungen zu verhindern.

    Geprüft wird, ob ein Filter die Auswahl wirklich eingrenzt: IV, WP, Level, ATK/DEF/STA, PvP-Liga, Typ, Generation, Geschlecht, Entfernung, Zeit und `costume:` zählen alle. Diese zählen für sich allein **nicht**:

    - `form:`, `template:`, `clean` / `edit`
    - `size:m` / `rarity:common` (oder ein Bereich, der sie noch enthält) — diese Klassen umfassen die meisten Spawns. Ein Größen- oder Seltenheitsfilter, der die häufige Klasse *ausschließt* (z. B. `size:xxl`, `rarity:3-5`), zählt dagegen.

### Nach Typ tracken { #track-by-type }

Typnamen grenzen `everything` oder eine Liste genannter Pokémon ein — für sich allein wählen sie **keine** Pokémon aus. `!track dragon iv:90` (kein Pokémon, kein `everything`) findet nichts und antwortet mit einem Fehler.

=== "Discord"

    ```
    !track everything dragon iv:90             # Alle Drachen-Pokémon ab 90 % IV
    !track everything water fire iv:100        # Alle Wasser- und Feuer-Pokémon mit 100 % IV
    !track dratini+ charmander+ dragon iv:90   # Nur die Drachen-Pokémon aus diesen Entwicklungsreihen
    ```

=== "Telegram"

    ```
    /track everything dragon iv:90
    /track everything water fire iv:100
    ```

Verwendest du einen Typ (oder `gen:`) mit `everything`, wird für jede passende Art eine eigene Regel gespeichert statt einer einzigen Sammelregel.

### Nach Generation tracken { #track-by-generation }

Wie die Typen grenzt `gen:` nur `everything` (oder eine Liste genannter Pokémon) ein; für sich allein wählt es nichts aus.

=== "Discord"

    ```
    !track everything gen:1 iv:100       # Alle Pokémon der 1. Generation mit 100 % IV
    !track everything gen:4 iv:90        # Alle der 4. Generation ab 90 %
    ```

=== "Telegram"

    ```
    /track everything gen:1 iv:100
    ```

### Nach Form tracken { #track-by-form }

=== "Discord"

    ```
    !track pikachu form:libre            # Bestimmte Form
    !track castform form:sunny
    !track vulpix form:alolan
    ```

=== "Telegram"

    ```
    /track pikachu form:libre
    ```

`form:` funktioniert auch mit `everything` — `!track everything form:alola iv:90` legt für jede Art mit Alola-Form eine Regel an. Mehrteilige Formnamen kannst du mit Leerzeichen oder Unterstrichen schreiben. Mit `!info <pokemon>` (oder `!info <pokemon> forms` für die vollständige Liste) siehst du die Formnamen — kürzlich gesichtete Formen stehen oben. Ein unbekannter Formname wird abgelehnt und nicht stillschweigend ignoriert.

### Nach Kostüm tracken { #track-by-costume }

=== "Discord"

    ```
    !track pikachu costume:holiday_2016  # Nur dieses Kostüm
    !track pikachu costume:5             # Kostüm über die ID
    !track pikachu costume:0             # Nur Pokémon OHNE Kostüm
    !track everything costume:5 iv:90    # Jede Art mit Kostüm 5
    ```

=== "Telegram"

    ```
    /track pikachu costume:holiday_2016
    /track pikachu costume:0
    ```

Ohne `costume:` passt eine Regel auf jedes Kostüm (und auch auf keines). `costume:0` bedeutet „kein Kostüm“. Mit `!info costumes` erhältst du die vollständige Liste aus IDs und Namen, mit `!info <pokemon> costumes` die Kostüme, die kürzlich bei dieser Art gesichtet wurden. Ein unbekannter Kostümname wird abgelehnt.

### Nach Seltenheit tracken { #track-by-rarity }

=== "Discord"

    ```
    !track everything rarity:4           # Sehr seltene Pokémon
    !track everything rarity:5           # Ultraseltene Pokémon
    !track everything rarity:3-5         # Selten bis ultraselten
    ```

=== "Telegram"

    ```
    /track everything rarity:4
    ```

Seltenheitsstufen: 1 `common`, 2 `uncommon`, 3 `rare`, 4 `very-rare`, 5 `ultra-rare`, 6 `unseen`. Die Seltenheit wird daraus berechnet, was der Scanner deines Servers zuletzt gesehen hat; mit `!info rarity` siehst du, welche Arten zu welcher Stufe gehören.

!!! note "Einzelner Wert = exakte Übereinstimmung"
    Ein einzelner Seltenheits- oder Größenwert muss **exakt** zutreffen: `rarity:4` bedeutet nur „sehr selten“, *nicht* „sehr selten oder seltener“. Mit einem Bereich (`rarity:4-5`) oder `maxrarity:` deckst du mehrere Stufen ab.

Namen funktionieren genauso wie Zahlen — `rarity:rare`, `rarity:very-rare`, `rarity:uncommon-rare`, `rarity:common-very-rare`, `rarity:ultra-rare-unseen`, `maxrarity:very-rare`. Auch `very_rare` / `ultra_rare` (mit Unterstrich) funktionieren.

Stufe 6 (`unseen`) umfasst Arten, die der Scanner im Auswertungszeitraum überhaupt nicht gesehen hat. Sie gilt erst, wenn der Server genug Sichtungen gesammelt hat, um die Stufen zu berechnen; bis dahin hat keine Art eine Stufe und Regeln mit Seltenheitsfilter greifen nicht. Weil eine Art ohne Sichtungen jetzt zu Stufe 6 gehört, löst ein Bereich, der bis 6 reicht (`rarity:5-6`, `rarity:rare-unseen`), auch in dem Moment aus, in dem eine Art zum ersten Mal auftaucht. Diese Benachrichtigungen zeigen als Seltenheit „ungesehen“ an. `!info rarity` listet nur Arten auf, die schon gesichtet wurden.

!!! note "5.4+"
    Vor 5.4 wurden `rarity:very-rare` und `rarity:ultra-rare` nicht erkannt (der Bindestrich wurde als Bereichstrenner gelesen), sodass diese Namen nur bei `maxrarity:` oder als zweite Hälfte eines Bereichs funktionierten. Stufe 6 wurde nie vergeben, deshalb fand `rarity:6` nichts.

### Nach Größe tracken { #track-by-size }

=== "Discord"

    ```
    !track pikachu size:xxs              # Nur XXS
    !track pikachu size:xxl              # Nur XXL
    !track pikachu size:xl-xxl           # XL oder XXL
    !track everything size:5 iv:90       # Alles in XXL ab 90 % IV
    ```

=== "Telegram"

    ```
    /track pikachu size:xxs
    /track pikachu size:xl-xxl
    ```

Größen: 1 `xxs`, 2 `xs`, 3 `m`, 4 `xl`, 5 `xxl`. Wie bei der Seltenheit muss ein einzelner Wert exakt zutreffen.

!!! note "Gewichtsfilter entfernt"
    `weight:` / `maxweight:` werden nicht mehr akzeptiert — der Gewichtswert des Scanners ist unzuverlässig (er wird immer dann zurückgesetzt, wenn sich die Darstellung des Pokémon ändert). Bestehende Regeln, die bereits einen Gewichtsfilter hatten, behalten ihn.

### Entwicklungen tracken { #track-evolutions }

Hänge `+` an den Namen eines Pokémon an, um seine gesamte Entwicklungsreihe einzuschließen:

=== "Discord"

    ```
    !track eevee+ iv:100                 # Evoli und alle seine Entwicklungen
    !track bulbasaur+ iv:90              # Bisasam, Bisaknosp, Bisaflor
    ```

=== "Telegram"

    ```
    /track eevee+ iv:100
    ```

### Mit Geschlechtsfilter tracken { #track-with-gender-filter }

=== "Discord"

    ```
    !track pikachu female iv:100         # Nur weiblich
    !track pikachu male iv:90            # Nur männlich
    ```

=== "Telegram"

    ```
    /track pikachu female iv:100
    ```

### PvP-Ränge tracken { #track-pvp-ranks }

Alles zum Thema PvP findest du unter [PvP-Tracking](pvp.md).

=== "Discord"

    ```
    !track pikachu great:1-5             # Superliga Rang 1-5
    !track pikachu ultra:1-10            # Hyperliga Rang 1-10
    !track pikachu little:1-5            # Little Cup Rang 1-5
    ```

=== "Telegram"

    ```
    /track pikachu great:1-5
    ```

### Jemanden mit der Benachrichtigung anpingen { #ping-someone-with-the-alert }

Wenn du auf Discord in einem `!track`-Befehl einen Nutzer oder eine Rolle mit @ erwähnst, wird die Erwähnung mit der Regel gespeichert. Löst die Regel aus, wird die Erwähnung in die Benachrichtigung übernommen, sodass tatsächlich gepingt wird — praktisch in gemeinsam genutzten Kanälen.

```
!track dratini iv:100 @Rare-Hunters
```

### Shiny { #shiny }

`!track` hat keinen Shiny-Filter. Ab 5.4 wird `!track pikachu shiny` mit „Unbekannt: shiny“ abgelehnt; ältere Versionen akzeptierten `shiny`, ignorierten es aber und trackten jedes Pikachu. (`!quest` akzeptiert `shiny` dagegen, siehe [Quest-Tracking](quests.md#shiny-eligible-quests).)

### Clean und Edit { #clean-and-edit }

`clean` löscht die Benachrichtigung, sobald das Pokémon verschwindet. `edit` legt fest, was passiert, wenn der Scanner ein Update zu einem Pokémon schickt, über das du schon benachrichtigt wurdest (zum Beispiel, wenn nach einer ersten Sichtung ohne IV die IV nachgereicht werden oder sich der Wetterboost ändert):

| Regel hat `edit` | Was du bei einem Update bekommst |
|-----------------|---------------------------|
| Nein | Eine neue Benachrichtigung als **Antwort im Thread** auf die ursprüngliche |
| Ja | Die ursprüngliche Benachrichtigung wird **direkt bearbeitet** |

Ändert sich das Pokémon so, dass es **nicht mehr zu deiner Regel passt** (zum Beispiel weil sich ein Ditto enttarnt, Form oder Geschlecht wechseln oder ein Wetterwechsel den Boost beendet), erhältst du eine Folgemeldung vom Typ `monsterChanged` — ebenfalls als Antwort im Thread oder, mit `edit`, als direkte Bearbeitung. So weißt du, dass die ursprüngliche Benachrichtigung nicht mehr stimmt. Dein Admin kann die Änderungsverfolgung abschalten (`pokemon_change_tracking`); dann kommen Updates als gewöhnliche neue Benachrichtigungen an.

=== "Discord"

    ```
    !track dratini iv:90 edit
    !track dratini iv:90 clean edit
    ```

=== "Telegram"

    ```
    /track dratini iv:90 edit
    ```

!!! note "5.4+"
    In 5.2.x wird `edit` bei `!track` zwar akzeptiert, Pokémon-Benachrichtigungen werden aber nicht bearbeitet. Ab 5.4 werden sie nur bearbeitet, solange die ursprüngliche Benachrichtigung noch frisch ist (standardmäßig 5 Minuten, `pokemon_edit_window_mins`) — ältere Benachrichtigungen bekommen stattdessen eine Antwort im Thread, damit das Update in einem vollen Kanal nicht weiter oben untergeht. Admins können das Bearbeiten für einen Benachrichtigungstyp auch zum Standard machen (`[tracking] default_edit`); `!tracked` zeigt diese Regeln dann auch ohne das Schlüsselwort `edit` als bearbeitbar an.

## Alle Optionen { #all-options }

| Option | Beschreibung | Beispiel |
|--------|-------------|---------|
| `iv:<n>` | Mindest-IV in Prozent | `iv:90` |
| `iv:<low>-<high>` | IV-Bereich (besser als Mindest-/Höchstwert einzeln) | `iv:90-100` |
| `cp:<n>` | Mindest-WP | `cp:2000` |
| `cp:<low>-<high>` | WP-Bereich | `cp:2000-3000` |
| `level:<n>` | Mindestlevel des Pokémon | `level:35` |
| `level:<low>-<high>` | Levelbereich des Pokémon | `level:30-35` |
| `miniv:<n>`, `maxiv:<n>` | Einseitige IV-Grenze | `maxiv:0` |
| `mincp:<n>`, `maxcp:<n>` | Einseitige WP-Grenze | `maxcp:1500` |
| `maxlevel:<n>` | Höchstlevel | `maxlevel:30` |
| `atk:<n>`, `def:<n>`, `sta:<n>` | Mindestwert einer einzelnen IV (0-15) | `atk:15` |
| `atk:<low>-<high>` usw. | Bereich einer einzelnen IV | `atk:13-15` |
| `maxatk:<n>`, `maxdef:<n>`, `maxsta:<n>` | Höchstwert einer einzelnen IV | `maxatk:0` |
| `d:<n>` | Entfernung von deinem Standort in Metern | `d:500` |
| `location:<name>` | Entfernung von einem benannten Standort (erfordert `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Auf bestimmte Gebiete beschränken | `area:downtown` |
| `t:<n>` | Verbleibende Mindestzeit (Sekunden) | `t:300` |
| `form:<name>` | Name einer bestimmten Form | `form:alolan` |
| `costume:<name\|id>` | Bestimmtes Kostüm (`0` = kein Kostüm) | `costume:0` |
| `<type>` | Grenzt `everything`/genannte Pokémon nach Typ ein | `dragon` |
| `gen:<n>` | Grenzt `everything`/genannte Pokémon nach Generation ein | `gen:1` |
| `rarity:<n>` oder `rarity:<low>-<high>` | Seltenheitsstufe (1-6); einzelner Wert = exakt | `rarity:3-5` |
| `maxrarity:<n\|name>` | Höchste Seltenheitsstufe | `maxrarity:ultra-rare` |
| `size:<n>` oder `size:<low>-<high>` | Größe (1-5 oder `xxs`..`xxl`); einzelner Wert = exakt | `size:xxl` |
| `maxsize:<n\|name>` | Maximale Größe | `maxsize:xs` |
| `great:<n>`, `ultra:<n>`, `little:<n>` | PvP-Rang in der Liga (einzelner Wert oder Bereich) | `great:1-10` |
| `greathigh:<n>`, `ultrahigh:<n>`, `littlehigh:<n>` | Bester (niedrigster) PvP-Rang, der noch passt | `greathigh:3` |
| `greatcp:<n>`, `ultracp:<n>`, `littlecp:<n>` | Mindest-WP für die Liga | `greatcp:1400` |
| `cap:<n>` | PvP-Levelobergrenze | `cap:50` |
| `mega`, `mega:x`, `mega:y` | PvP-Rang als Mega-Entwicklung (zusammen mit einem Ligafilter) | `mega:x` |
| `male` / `female` / `genderless` | Geschlechtsfilter | `male` |
| `template:<n>` | Benachrichtigungsvorlage (siehe `!info templates`) | `template:2` |
| `clean` | Abgelaufene Benachrichtigungen automatisch löschen | `clean` |
| `edit` | Bei Updates die ursprüngliche Benachrichtigung bearbeiten statt zu antworten (5.4+) | `edit` |
| `@mention` | Discord: diesen Nutzer/diese Rolle mit der Benachrichtigung anpingen | `@Hunters` |
| `everything` | Alle Pokémon | `everything` |
| `individually` | Als einzelne Einträge tracken | `individually` |

Alte Schreibweisen ohne Doppelpunkt (`iv90`, `cp2000`, `d500`, `maxiv50`) werden weiterhin akzeptiert, empfohlen sind aber die Formen mit Doppelpunkt und Bereichen.

PvP-Ränge werden durch die Konfiguration deines Admins begrenzt: Der schlechteste Rang, den du angeben kannst, ist auf `[pvp] filter_max_rank` gedeckelt, und die Mindest-WP für die Liga werden mindestens auf `filter_great_min_cp` / `filter_ultra_min_cp` / `filter_little_min_cp` angehoben. Siehe [PvP-Tracking](pvp.md).

## Tracking entfernen { #removing-tracks }

=== "Discord"

    ```
    !untrack pikachu                     # Alle Pikachu-Regeln entfernen (alle Formen/Ligen)
    !untrack pikachu costume:5           # Nur Pikachu-Regeln für Kostüm 5
    !untrack gen:1                       # Alle Regeln für Arten der 1. Generation
    !untrack dragon                      # Alle Regeln für Drachen-Arten
    !untrack everything                  # Das gesamte Pokémon-Tracking entfernen
    !untrack id:45                       # Eine bestimmte Regel über ihre UID entfernen (siehe !tracked)
    !track remove pikachu                # Dasselbe wie !untrack pikachu
    ```

=== "Telegram"

    ```
    /untrack pikachu
    /untrack everything
    /untrack id:45
    ```

`form:` wird beim Entfernen nicht akzeptiert — `!untrack <pokemon>` entfernt alle Formen; eine einzelne Regel entfernst du mit `id:`. Ab 5.4 behält eine Regel ihre ID, wenn du sie bearbeitest (also `!track` für dasselbe Pokémon mit anderen Filtern erneut ausführst). Eine früher notierte ID, eine [Stummschaltung der Regel](mute.md#muting-one-tracking-rule) und die Buttons an Benachrichtigungen funktionieren nach der Bearbeitung also weiter. `!untrack gen:N` und `!untrack <type>` entfernen nur Regeln für einzelne Arten; eine Sammelregel mit `everything` bleibt unberührt. `costume:` braucht ein Pokémon, eine Generation, einen Typ oder `everything` neben sich. Siehe [So funktioniert das Entfernen](commands.md#how-removing-works).

### Andere Benachrichtigungstypen entfernen { #removing-other-alert-types }

Ist das erste Wort nach `!untrack` ein anderer Benachrichtigungstyp, wird der Befehl als Löschbefehl an den Befehl dieses Typs weitergegeben:

```
!untrack raid id:12                  # Dasselbe wie !raid remove id:12
!untrack quest everything            # Dasselbe wie !quest remove everything
```

Erkannte Typen: `raid`, `egg`, `quest`, `invasion`, `incident`, `lure`, `nest`, `gym`, `fort`, `maxbattle`.

## Eigenes Tracking anzeigen { #viewing-your-tracks }

=== "Discord"

    ```
    !tracked
    ```

=== "Telegram"

    ```
    /tracked
    ```
