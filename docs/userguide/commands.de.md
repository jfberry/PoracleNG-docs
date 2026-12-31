# Befehlsreferenz { #command-reference }

Kurzübersicht über alle Nutzerbefehle von PoracleNG. Discord verwendet das Präfix `!`, Telegram `/`. Die meisten Befehle gibt es auch als Discord-Slash-Befehle — siehe [Slash-Befehle](slash.md).

## Filtersyntax — Schreibweise mit Doppelpunkt { #filter-syntax-colon-form }

Filteroptionen haben die Form `key:value`: `iv:90`, `iv:90-100`, `cp:2000-3000`, `level:25-35`, `d:500`. Bereiche (`low-high`) sind besser als Paare aus `miniv:`/`maxiv:`. Ein einfacher Mindestwert mit Doppelpunkt (`iv:99`) ist in Ordnung, wenn du nur eine Untergrenze brauchst. Alte Schreibweisen ohne Doppelpunkt (`iv90`, `d500` usw.) werden weiterhin akzeptiert.

Schlüsselwörter und Namen mit Leerzeichen schreibst du mit Unterstrichen oder Anführungszeichen: `no_rsvp`, `mega_legendary`, `slot_changes`, `area:city_centre`, `gym:"Hilltop Gym"`. (Mehrteilige Namen von Items, Pokémon, Attacken, Formen und Kostümen werden auch mit normalen Leerzeichen erkannt.)

Jeder Befehl mit angehängtem `help` (z. B. `!track help`) zeigt seine Verwendung. Du kannst mehrere Befehle auf einmal senden, einen pro Zeile. Innerhalb eines Befehls wiederholt `|` denselben Befehl mit anderen Argumenten: `!track pikachu iv:100 | eevee iv:90` führt `!track` zweimal aus.

## Registrierung & Status { #registration-status }

| Befehl | Beschreibung |
|---------|-------------|
| `!poracle` | Beim Bot registrieren |
| `!unregister` | Deine Registrierung und alle Daten entfernen |
| `!start` | Benachrichtigungen fortsetzen (nach `!stop`) |
| `!stop` | Alle Benachrichtigungen auf unbestimmte Zeit pausieren |
| `!tracked` | Alle deine Tracking-Abos und aktiven Stummschaltungen anzeigen. Lange Listen kommen als Dateianhang `tracked.txt` statt in vielen einzelnen Nachrichten |
| `!tracked area` | Nur deine aktuellen Gebiete anzeigen |
| `!script` | Das Tracking deines aktuellen Profils als Liste erneut ausführbarer Befehle exportieren (bei großer Länge als Datei) |
| `!version` | PoracleNG-Version, Build-Commit und Build-Datum anzeigen |
| `!help` | Hilfeübersicht anzeigen (Admin-Themen sind für Nicht-Admins ausgeblendet) |
| `!help <command>` | Hilfe zu einem bestimmten Befehl anzeigen |
| `<command> help` | Verwendung eines Befehls anzeigen, z. B. `!raid help` |

## Gebiete & Standorte { #areas-locations }

Alle Einzelheiten findest du unter [Gebiete & Standorte](areas.md).

| Befehl | Beschreibung |
|---------|-------------|
| `!area list` | Verfügbare Gebiete auflisten |
| `!area` | Deine aktuellen Gebiete anzeigen |
| `!area add <name> [<name>...]` | Ein oder mehrere Gebiete hinzufügen (`!area <name>...` fügt ebenfalls hinzu) |
| `!area remove <name> [<name>...]` | Ein oder mehrere Gebiete entfernen |
| `!area show [<name>...\|d<metres>]` | Karte deiner Gebiete (oder der genannten Gebiete / eines Entfernungskreises) |
| `!area overview [<name>...]` | Alle deine Gebiete auf einer Karte |
| `!location` | Deinen Standardstandort anzeigen |
| `!location <lat>,<lon>` | Standardstandort über Koordinaten festlegen (`51.28, 1.08` mit Leerzeichen funktioniert auch) |
| `!location <place>` | Standardstandort über eine Adresse festlegen (benötigt Geocoder) |
| `!location remove default` | Deinen Standardstandort löschen |
| `!location list` | Standardstandort + alle gespeicherten (benannten) Standorte auflisten |
| `!location add <name> <coords-or-place>` | Einen benannten Standort speichern |
| `!location show <name>` | Einen benannten Standort anzeigen |
| `!location remove <name>` | Einen benannten Standort löschen (wird abgelehnt, wenn eine Regel ihn verwendet) |

## Pokémon-Tracking { #pokemon-tracking }

Siehe [Pokémon-Tracking](pokemon.md).

| Befehl | Beschreibung |
|---------|-------------|
| `!track <pokemon> [options]` | Ein Pokémon tracken |
| `!track everything [options]` | Alle Pokémon tracken (gefiltert) |
| `!untrack <pokemon>` | Ein Pokémon nicht mehr tracken |
| `!untrack id:<N>` | Eine bestimmte **Pokémon**-Regel über ihre UID entfernen |
| `!untrack gen:<n>` / `!untrack <type>` | Pokémon-Regeln einer Generation / eines Pokémon-Typs entfernen |
| `!untrack <pokemon> costume:<name>` | Nur die Regeln für dieses Kostüm entfernen |
| `!untrack everything` | Das gesamte Pokémon-Tracking entfernen |
| `!untrack <raid\|egg\|quest\|invasion\|lure\|nest\|gym\|fort\|maxbattle> ...` | Dasselbe wie `!<type> remove ...`, z. B. `!untrack raid id:12` |

### Filteroptionen für Pokémon { #pokemon-filter-options }

| Option | Beschreibung | Beispiel |
|--------|-------------|---------|
| `iv:<n>` / `iv:<low>-<high>` | IV in % (Mindestwert oder Bereich) | `iv:90`, `iv:90-100` |
| `cp:<n>` / `cp:<low>-<high>` | WP (Mindestwert oder Bereich) | `cp:2000-3000` |
| `level:<n>` / `level:<low>-<high>` | Pokémon-Level | `level:30-35` |
| `atk:<n>`, `def:<n>`, `sta:<n>` | Einzelne IV-Werte (0-15, Mindestwert oder Bereich) | `atk:13-15` |
| `d:<n>` | Entfernung in Metern | `d:500` |
| `location:<name>` | Entfernung von einem benannten Standort (erfordert `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Auf bestimmte Gebiete beschränken | `area:downtown` |
| `t:<n>` | Verbleibende Mindestzeit (Sek.) | `t:300` |
| `form:<name>` | Name der Form | `form:alolan` |
| `costume:<name\|id>` | Kostüm (`costume:0` = kein Kostüm) | `costume:0` |
| `gen:<n>` | Generation (grenzt `everything` oder genannte Pokémon ein) | `everything gen:1` |
| `rarity:<n>` / `rarity:<low>-<high>` | Seltenheitsstufe (1-6 oder `common`, `uncommon`, `rare`, `very-rare`, `ultra-rare`, `unseen`); ein einzelner Wert muss exakt zutreffen | `rarity:3-5`, `rarity:very-rare` |
| `size:<n>` / `size:<low>-<high>` | Größe (1-5 oder `xxs`/`xs`/`m`/`xl`/`xxl`); ein einzelner Wert muss exakt zutreffen | `size:xxl` |
| `great:<n>`, `ultra:<n>`, `little:<n>` | PvP-Rang in der Liga | `great:1-10` |
| `mega`, `mega:x`, `mega:y` | Rang als Mega-Entwicklung (zusammen mit einem Ligafilter) | `great:5 mega` |
| `greatcp:<n>`, `ultracp:<n>`, `littlecp:<n>` | Mindest-WP für die Liga | `greatcp:1400` |
| `cap:<n>` | PvP-Levelobergrenze | `cap:50` |
| `male`, `female`, `genderless` | Geschlechtsfilter | `male` |
| `template:<n>` | Nummer der Vorlage | `template:2` |
| `clean` | Nach Ablauf automatisch löschen | `clean` |
| `edit` | Benachrichtigung direkt bearbeiten, wenn sich das Pokémon ändert (5.4+) | `edit` |
| `everything` | Alle Pokémon | `everything` |
| `<type>` | Pokémon-Typ — grenzt nur `everything` oder genannte Pokémon ein | `everything dragon` |
| `individually` | Als einzelne Einträge tracken | `individually` |

## Raid- & Ei-Tracking { #raid-egg-tracking }

Siehe [Raids & Eier](raids.md).

| Befehl | Beschreibung |
|---------|-------------|
| `!raid <pokemon\|level:n> [options]` | Raids tracken |
| `!raid remove <target>` | Raid-Tracking entfernen |
| `!egg level:<n> [options]` | Eier tracken |
| `!egg remove <level>` | Ei-Tracking entfernen |

Gängige Optionen: `level:<n>`, Levelnamen (`legendary`, `mega`, `mega_legendary`, `elite`, `primal`, `shadow`, `shadow_legendary`, …), `ex`, `d:<n>`, Team (`instinct`/`valor`/`mystic`/`harmony` oder `yellow`/`red`/`blue`/`gray` — einfach das Wort, ohne Präfix `team:`), `gym:<name>`, `move:<name>`, `form:<name>`, `costume:<name>`, `area:<name>`, `location:<name>`, `template:<n>`, `clean`, `edit`, `rsvp`, `rsvp_only`, `no_rsvp`, `everything`, `remove`. Pokémon-Typen und `gen:` sind keine Raid-Filter und werden als unbekannt abgelehnt (5.4+). Ein unbekanntes `move:` wird abgelehnt (5.4+).

## Dyna-Kampf-Tracking { #max-battle-tracking }

Siehe [Dyna-Kampf-Tracking](maxbattle.md).

| Befehl | Beschreibung |
|---------|-------------|
| `!maxbattle level:<n> [options]` | Dyna-Kämpfe nach Level (1–5, 7, 8) tracken |
| `!maxbattle <pokemon> [options]` | Dyna-Kämpfe eines bestimmten Pokémon tracken |
| `!maxbattle everything [options]` | Dyna-Kämpfe aller Level tracken |
| `!maxbattle remove <target>` | Dyna-Kampf-Tracking entfernen |

Gängige Optionen: `level:<n>`, `gmax`, `d:<n>`, `move:<name>`, `form:<name>`, `area:<name>`, `location:<name>`, `template:<n>`, `clean`. `gen:<n>` und Pokémon-Typen grenzen nur eine Liste genannter Pokémon ein; ohne eine solche werden sie abgelehnt (5.4+). Ein unbekanntes `move:` wird abgelehnt (5.4+).

## Weiteres Tracking { #other-tracking }

| Befehl | Beschreibung |
|---------|-------------|
| `!quest <reward> [options]` | Quest-Belohnungen tracken (siehe [Quests](quests.md)) |
| `!incident <type> [options]` | Invasionen / Kecleon / goldene PokéStops / Showcases tracken (siehe [Invasionen](invasions.md)) |
| `!lure <type> [options]` | Lockmodule tracken (siehe [Lockmodule](lures.md)) |
| `!nest <pokemon> [options]` | Nester tracken (siehe [Nester](nests.md)) |
| `!gym <team> [options]` | Arena-Änderungen tracken (siehe [Arenen](gyms.md)) |
| `!fort [options]` | Änderungen an Orten tracken (neue / entfernte / umbenannte Stops und Arenen — siehe [Arenen](gyms.md)) |

Jeder dieser Befehle unterstützt die gemeinsamen Filter: `d:<n>`, `location:<name>`, `area:<name>`, `template:<n>`, `everything`, `remove`. `clean` wird von allen außer `!fort` akzeptiert. `edit` akzeptieren nur `!track`, `!raid`, `!egg` und `!lure`.

## Profile { #profiles }

Siehe [Profile](profiles.md).

| Befehl | Beschreibung |
|---------|-------------|
| `!profile list` | Deine Profile auflisten |
| `!profile add <name>` | Neues Profil anlegen |
| `!profile <n\|name>` (oder `switch <n\|name>`) | Profil wechseln (es muss bereits existieren) |
| `!profile remove <n\|name>` (oder `delete`) | Ein Profil löschen (nicht Profil 1) |
| `!profile copyto <name\|n...\|all>` | Das Tracking anderer Profile durch eine Kopie des aktuellen ersetzen (ab 5.4 per Nummer oder Name) |
| `!profile settime <times>` (oder `hours`) | Zeitplan für den automatischen Wechsel festlegen (z. B. `weekday09:00 weekend10:00`, `weekday:9-17/2`) |
| `!profile cleartime` | Zeitplan des aktuellen Profils entfernen |

## Stummschalten { #mute }

Siehe [Benachrichtigungen stummschalten](mute.md).

| Befehl | Beschreibung |
|---------|-------------|
| `!mute <scope> <value> [duration:<d>]` | Eine Arena / ein Pokémon / ein Gebiet / einen PokéStop / eine Kraftquelle stummschalten |
| `!mute id:<N> [duration:<d>]` | Eine einzelne Tracking-Regel stummschalten |
| `!mute everything [duration:<d>]` | ALLE Benachrichtigungen stummschalten |
| `!mute <pokemon> [duration:<d>]` | Kurzform — der Bereich Pokémon wird angenommen |
| `!unmute <scope> <value>` | Eine Stummschaltung vorzeitig beenden |
| `!unmute everything` (oder `all`) | Alle aktiven Stummschaltungen aufheben |

Ohne Angabe beträgt die Dauer 1 Stunde; eine Dauer sieht so aus: `30m`, `1h30m` oder `2d`. Bei einem Neustart gehen Stummschaltungen verloren. Jeder Tracking-Befehl akzeptiert außerdem `mute` / `unmute`, gefolgt von einer der obigen Formen (`!raid mute gym "Hilltop Gym"`, `!track mute id:45`); vor 5.4 funktionierten nur `!<type> mute id:<N>`, `!track mute <pokemon>` und `!gym mute <gym>` — siehe [Benachrichtigungen stummschalten](mute.md#per-type-aliases).

## Zusammenfassungen { #alert-summaries }

Sammelt passende Ereignisse und liefert sie gruppiert nach Zeitplan aus. Siehe [Zusammenfassungen](summaries.md).

| Befehl | Beschreibung |
|---------|-------------|
| `!quest <reward> summary` | Eine Quest-Regel auf Zustellung als Zusammenfassung umstellen |
| `!summary quest` | Aktuellen Zeitplan und Anzahl der gepufferten Einträge anzeigen |
| `!summary quest settime <times>` | Zeitplan für die Zustellung festlegen (z. B. `weekday07:30 weekend10:00`, `every08:00`) |
| `!summary quest cleartime` | Den Zeitplan entfernen (Ereignisse werden weiterhin gepuffert) |
| `!summary quest now` | Den Puffer sofort zustellen |

## Infos & Abfragen { #info-lookups }

Siehe [Infos & Abfragen](info.md).

| Befehl | Beschreibung |
|---------|-------------|
| `!info <pokemon>` | Details zu einem Pokémon (Typen, Werte, Entwicklungen, WP bei 100 %) |
| `!info <pokemon> forms` / `costumes` | Formen oder Kostüme eines Pokémon |
| `!info costumes` | Alle bekannten Kostüme mit ihrer ID |
| `!info moves` | Attacken + IDs auflisten |
| `!info items` | Items auflisten, die der Bot kennt (die maßgeblichen Bezeichnungen für `!quest`) |
| `!info weather [<lat>,<lon>]` | Wetter im Spiel an deinem Standort (oder den angegebenen Koordinaten) + verstärkte Typen |
| `!info templates` | Nummern der auf diesem Server geladenen DTS-Vorlagen |
| `!info rarity` | Übersicht der Pokémon nach Seltenheitsstufe |
| `!info shiny` | Beobachtete Shiny-Raten pro Art |

## Slash-Befehle { #slash-commands }

Falls dein Betreiber sie aktiviert hat, gibt es alle oben genannten Befehle (außer den reinen Admin-Befehlen) auch als Discord-Befehle `/track`, `/quest` usw. mit Autovervollständigung und Optionsfeldern. Siehe [Slash-Befehle](slash.md).

## Sprache { #language }

| Befehl | Beschreibung |
|---------|-------------|
| `!language <code>` | Sprache wechseln (z. B. `en`, `de`, `fr`) |

## Natürliche Sprache { #natural-language }

| Befehl | Beschreibung |
|---------|-------------|
| `!ask <question>` | Beschreibe in einfachem Englisch, was du tracken möchtest; der Bot schlägt den passenden Tracking-Befehl vor |

`!ask` ist nur verfügbar, wenn der Betreiber es in `config.toml` aktiviert hat:

```toml
[ai]
enabled = true
```

Beispiel:

```
!ask track any shiny pokemon within 2km of me
```

Der Bot antwortet mit einem Vorschlag für einen `!track`-Befehl, den du kopieren, anpassen und senden kannst — er führt den Befehl nicht für dich aus. Betreiber können in `[ai]` außerdem `suggest_on_dm` aktivieren, damit nicht erkannte Direktnachrichten im Hintergrund als `!ask`-Anfragen ausgewertet werden.

## Gemeinsame Optionen { #common-options }

Diese Optionen gibt es bei den meisten Tracking-Befehlen:

| Option | Beschreibung |
|--------|-------------|
| `d:<n>` | Entfernung von deinem Standort in Metern |
| `location:<name>` | Entfernung von einem benannten (gespeicherten) Standort (erfordert `d:`) |
| `area:<name>[,<name>]` | Die Regel auf bestimmte Gebiete beschränken |
| `template:<n>` | Nummer der Benachrichtigungsvorlage (siehe `!info templates`) |
| `clean` | Abgelaufene Benachrichtigungen automatisch löschen (nicht bei `!fort`) |
| `edit` | Benachrichtigung bei Änderungen direkt bearbeiten (nur `!track`, `!raid`, `!egg`, `!lure`) |
| `remove` | Tracking entfernen (statt hinzufügen); siehe [So funktioniert das Entfernen](#how-removing-works) |
| `everything` | Alles von diesem Typ |

`d:` und `area:` schließen sich gegenseitig aus. `location:` erfordert `d:`. Die vollständigen Regeln stehen unter [Gebiete & Standorte](areas.md#per-rule-overrides).

### So funktioniert das Entfernen { #how-removing-works }

Ab 5.4 entfernen alle Tracking-Befehle Regeln auf dieselbe Weise:

- **Gib an, was entfernt werden soll.** `!raid remove level:5`, `!quest remove stardust`. Ein alleinstehendes `!raid remove` wird abgelehnt. Um alle Regeln eines Typs zu löschen, verwende `!raid remove everything`.
- **Unbekannte Wörter stoppen den ganzen Befehl.** Ein Tippfehler wird gemeldet und nichts wird entfernt.
- **`id:<N>` steht allein.** `!raid remove id:12` entfernt genau diese eine Regel. Jede weitere Option daneben wird abgelehnt.
- **Optionen, die nicht passen, werden abgelehnt**, und zwar mit „Not used when removing: …“. So kannst du nicht mehr entfernen, als du wolltest.
- **Manche Optionen grenzen das Entfernen ein**: `costume:` (`!untrack`, `!raid`), ein Geschlecht (`!incident`), `gen:` und Pokémon-Typen (`!untrack`, `!nest`, `!maxbattle`) sowie `summary` (`!quest`). Ein Beispiel: `!incident remove everything female`.

!!! note "5.4+"
    Ältere Versionen behandelten ein alleinstehendes `!quest remove`, `!gym remove`, `!fort remove` oder `!invasion remove` als „alles entfernen“.

!!! note "Wörter, die mit `name` oder `user` beginnen"
    Admins können einen Befehl für jemand anderen ausführen: mit `user<ID>` / `user:<ID>` oder `name<webhook>` / `name:<webhook>`. Jedes Argument, das mit `name` beginnt, wird immer noch so gelesen. Ein Befehl mit einem solchen Wort, etwa einem Gebiet namens `Namesake`, schlägt daher mit der Fehlermeldung „webhook … not found“ fehl, sofern kein Webhook so heißt. Ab 5.4 zählt `user` nur noch, wenn eine numerische ID folgt (`user:123456`); Wörter wie `Userton` bleiben also unberührt. Ältere Versionen behandelten auch jedes Wort, das mit `user` beginnt, als eine solche Angabe.

## Testen { #testing }

`!poracle-test` (Telegram: `/poracle-test`) ist ein **reiner Admin-Befehl** zum Senden von Beispielbenachrichtigungen — siehe [Admin-Befehle](../operation/admincommands.md).

## Nur auf Discord { #discord-specific }

| Befehl | Beschreibung |
|---------|-------------|
| `!role list` | Verfügbare Rollen auflisten |
| `!role add <name>` | Eine Rolle hinzufügen |
| `!role remove <name>` | Eine Rolle entfernen |
| `!role membership` | Deine Rollen anzeigen |

<!-- translation-only -->
## Deutsche Schlüsselwörter { #translated-keywords }

Die englischen Wörter in diesem Handbuch funktionieren immer. Wenn Deutsch auf dem Poracle-Server aktiviert ist, versteht der Bot auch die folgenden Wörter. Für die Optionen muss außerdem deine eigene Sprache Deutsch sein: Sende dazu `!language de`. Du kannst beide Sprachen mischen.

Diese beiden Zeilen bedeuten zum Beispiel dasselbe:

```
!raid remove level:5
!raid entfernen level:5
```

### Befehle { #translated-commands }

| Englisch | Deutsch |
|---|---|
| `!track` | `!beobachte` |
| `!untrack` | `!unbeobachte` |
| `!egg` | `!ei` |
| `!quest` | `!feldforschung` |
| `!gym` | `!arena` |
| `!lure` | `!lockmodul` |
| `!incident` | `!ereignis` |
| `!maxbattle` | `!dynamax` |
| `!area` | `!gebiet` |
| `!location` | `!standort` |
| `!profile` | `!profil` |
| `!language` | `!sprache` |
| `!tracked` | `!status` |
| `!summary` | `!zusammenfassung` |
| `!help` | `!hilfe` |
| `!unregister` | `!abmelden` |

### Optionen { #translated-options }

| Englisch | Deutsch |
|---|---|
| `remove` | `entfernen` |
| `everything` | `alle` |
| `clean` | `bereinigen` |
| `list` | `auflisten` |
| `add` | `hinzufügen` |
| `show` | `zeigen` |
| `d:` | `e:` |
| `cp:` | `wp:` |
| `rarity:` | `seltenheit:` |
| `size:` | `größe:` |
| `template:` | `vorlage:` |
| `move:` | `attacke:` |
| `gym:` | `arena:` |
| `great:` | `super:` |
| `ultra:` | `hyper:` |
| `greatcp:` | `superwp:` |
| `ultracp:` | `hyperwp:` |
| `stardust` | `sternenstaub` |
| `energy` | `energie` |
| `candy` | `bonbons` |
| `male` | `männlich` |
| `female` | `weiblich` |
| `genderless` | `geschlechtslos` |
| `valor` | `wagemut` |
| `mystic` | `weisheit` |
| `instinct` | `intuition` |
| `harmony` | `unbesetzt` |
| `red` | `rot` |
| `blue` | `blau` |
| `yellow` | `gelb` |
| `gray` | `grau` |
| `no_rsvp` | `kein_rsvp` |
| `rsvp_only` | `nur_rsvp` |
| `slot_changes` | `platzänderung` |
| `battle_changes` | `wird_angegriffen` |
| `include_empty` | `inklusive_leer` |
| `new` | `neu` |
| `removal` | `entfernt` |
| `location` | `standort` |
| `photo` | `foto` |
| `description` | `beschreibung` |
| `glacial` | `gletscher` |
| `mossy` | `moos` |
| `magnetic` | `magnet` |
| `rainy` | `regen` |
| `sparkly` | `gold` |

Was hier nicht steht, gibt es nur auf Englisch. Auch deutsche Pokémon-Namen werden erkannt. Mehrteilige Schlüsselwörter schreibst du mit Unterstrichen.
<!-- /translation-only -->
