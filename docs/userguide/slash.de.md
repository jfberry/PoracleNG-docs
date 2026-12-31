# Discord-Slash-Befehle { #discord-slash-commands }

PoracleNG kann seine Nutzerbefehle auch als **Slash-Befehle** in Discord bereitstellen (`/track`, `/quest`, `/area`, …), parallel zu den bestehenden Textbefehlen mit Präfix (`!track`, `!quest`, `!area`, …). Slash-Befehle sind **optional** — der Betreiber schaltet sie pro Server ein.

Sind Slash-Befehle auf deinem Server aktiviert, gib in einem beliebigen Kanal, in dem der Bot ist, `/` ein. Discord schlägt dir dann die Befehle und ihre Optionen vor.

## Sind sie aktiviert? { #is-it-enabled }

Gib in der Direktnachricht mit Poracle (oder in einem Kanal, in dem der Bot erlaubt ist) `/` ein. Tauchen in der Autovervollständigung von Discord Poracle-Befehle auf, sind sie aktiviert. Falls nicht, bitte deinen Admin, Folgendes in `config.toml` einzufügen:

```toml
[discord.slash_commands]
enabled = true
```

Die bestehenden `!`-Textbefehle funktionieren in jedem Fall weiter — Slash-Befehle sind eine zusätzliche Oberfläche, kein Ersatz.

## Unterschiede zu Textbefehlen { #how-slash-differs-from-text }

| | Text (`!track`) | Slash (`/track`) |
|---|---|---|
| Wo du sie verwenden kannst | Kanal oder Direktnachricht, beides sichtbar | Kanal oder Direktnachricht — Antworten sind **nur für dich sichtbar** (auch in einem Kanal) |
| Auffindbarkeit | Syntax merken / `!help` verwenden | Discord zeigt Optionen + Beschreibungen an |
| Autovervollständigung | Keine | Für Pokémon-Namen, Formen, Kostüme, Gebiete, Vorlagen, Profile und Hilfethemen |
| Admin-Angaben für andere | `user:` / `name:`, um andere Nutzer zu verwalten | Nicht unterstützt — Slash-Befehle gelten immer für dich selbst |
| Filtersyntax | `iv:90-100 d:500 great:1-10` | Eine Option pro Filter (z. B. `iv: 90-100`, `distance: 500`, `great_rank: 10`) |

Slash- und Textbefehle nutzen **dasselbe Backend**. Eine mit `/track` angelegte Regel erscheint in `!tracked`, lässt sich mit `!untrack` entfernen und verwendet dieselben Vorlagen und Gebiete wie alles, was du mit `!track` einrichtest.

## Verfügbare Befehle { #available-commands }

<!-- translation-only -->
!!! note "Deutsche Namen in Discord"
    Wenn dein Discord auf Deutsch eingestellt ist, zeigt es viele Slash-Befehle und Optionen mit deutschen Namen an, zum Beispiel `/lockmodul` statt `/lure`. Dieses Handbuch verwendet die englischen Namen.
<!-- /translation-only -->

Die vollständige Liste der Slash-Befehle von PoracleNG:

| Gruppe | Befehle |
|---|---|
| Konto / Status | `/version`, `/tracked`, `/help`, `/info`, `/language`, `/start`, `/stop` |
| Tracking | `/track`, `/raid`, `/egg`, `/quest`, `/invasion`, `/incident`, `/lure`, `/nest`, `/maxbattle`, `/gym`, `/fort`, `/untrack` |
| Gebiete / Standorte / Profile | `/area`, `/location`, `/profile` |
| Zeitpläne | `/summary` |

Gib `/` ein und beginne, den Befehlsnamen zu tippen; Discord zeigt dir dabei die verfügbaren Optionen an.

### Unterbefehle { #sub-commands }

Einige Befehle fassen ihre Unteraktionen unter einem Slash-Befehl zusammen:

- **`/area`** — `add`, `remove`, `show`, `list`, `overview`
- **`/location`** — `add` (`name`, `place`), `list`, `show`, `remove`, `set-default` (`place`), `remove-default`
- **`/profile`** — `list`, `change`, `create`, `delete`, `settime` (`times`), `cleartime`, `copyto`
- **`/info`** — `pokemon`, `rarity`, `shiny`, `weather` (andere `!info`-Abfragen wie `templates`, `moves`, `items`, `costumes` gibt es nur als Textbefehl)
- **`/summary quest`** — `show`, `settime`, `cleartime`, `now`
- **`/untrack`** — ein Unterbefehl pro Typ: `pokemon`, `raid`, `egg`, `quest`, `invasion`, `lure`, `nest`, `gym`, `fort`, `maxbattle`. Wähle eine Regel aus dem Dropdown `tracking` oder ganz oben in der Liste **ALLE Regeln dieses Typs entfernen**. (Ereignisse entfernst du per Text mit `!incident remove …`.)

Um zum Beispiel einen benannten Standort zu speichern, führst du `/location add` aus und füllst im Optionsfeld die Felder `name` und `place` aus.

### Tracking-Optionen { #tracking-options }

| Befehl | Optionen |
|---|---|
| `/track` | `pokemon` (erforderlich, oder `everything`), `iv` (z. B. `100`, `90-100`), `distance`, `great_rank`, `ultra_rank`, `little_rank`, `clean`, `edit` (5.4+), `template`, `form`, `costume`, `size`, `location`, `areas` |
| `/raid` | `boss`, `level`, `team`, `distance`, `clean`, `edit`, `template`, `form`, `costume`, `location`, `areas` |
| `/egg` | `level` (erforderlich), `team`, `distance`, `clean`, `edit`, `template`, `location`, `areas` |
| `/quest` | `pokemon`, `item`, `stardust`, `pokecoins`, `candy`, `mega_energy`, `min_amount`, `distance`, `clean`, `summary`, `template`, `location`, `areas` |
| `/invasion` | `grunt_type` (erforderlich), `gender`, `distance`, `clean`, `template`, `location`, `areas` |
| `/incident` | `type` (erforderlich), `distance`, `clean`, `template`, `location`, `areas` |
| `/lure` | `lure_type` (erforderlich), `distance`, `clean`, `edit`, `template`, `location`, `areas` |
| `/nest` | `pokemon` (erforderlich), `min_spawn_avg`, `distance`, `clean`, `template`, `location`, `areas` |
| `/maxbattle` | `level`, `pokemon`, `gmax`, `distance`, `clean`, `template`, `location`, `areas` |
| `/gym` | `team`, `slot_changes`, `battle_changes`, `distance`, `clean`, `template`, `location`, `areas` |
| `/fort` | `fort_type` (erforderlich: PokéStop, Arena, Station oder Everything), `include_empty`, `distance`, `template`, `location`, `areas` |

!!! note "5.4+"
    Vor 5.4 bot `/fort` nur PokéStop und Arena an und zeigte außerdem eine Option `clean`, mit der der Befehl fehlschlug (Orte-Regeln haben kein `clean`). Die Option `clean` gibt es nicht mehr.

Alles, was hier nicht aufgeführt ist (Bereiche für einzelne Werte, WP, Level, `move:`, `gen:`, PvP-`mega`, Seltenheit, `ex`, `rsvp`, …), gibt es nur als Textbefehl.

## Autovervollständigung { #autocomplete }

Mehrere Optionen bieten beim Tippen Vorschläge an:

| Option | Vorschläge |
|---|---|
| **Pokémon-Name** (bei `/track`, `/quest`, `/raid`, `/nest`, `/maxbattle`) | Sucht in den Namen deiner Sprache, den englischen Namen und den Pokédex-IDs |
| **Gebiet** (bei `/area add`, `/area remove` und der Option `areas` der Tracking-Befehle) | Gebiete, die dein Konto verwenden darf. Du kannst mehrere auswählen — jede Auswahl wird an eine durch Kommas getrennte Liste angehängt |
| **Vorlage** (bei `/track template:…` und anderen) | Vorlagen, die derzeit auf diesem Server geladen sind (wie bei `!info templates`) |
| **Profil** (bei `/profile change`, `/profile delete`, `/profile copyto`) | Deine bestehenden Profile, angezeigt als `name [#number]`; bei der Auswahl wird die Profilnummer gesendet |
| **Zeiten** (bei `/profile settime`, `/summary quest settime`) (5.4+) | Fertige Zeitangaben wie `weekday07:30`, `weekend07:00-18:00` oder `08:00-20:00/2`, jeweils mit kurzer Beschreibung. Tippe ein Tagespräfix (`mon`, `w`…), um sie einzugrenzen, oder eine Ziffer, um eine Uhrzeit zu vervollständigen; deine eigene Eingabe steht immer an erster Stelle, sodass du auch eine eigene Angabe behalten kannst |
| **Form / Kostüm** (bei `/track`, `/raid`) | Formen/Kostüme des gewählten Pokémon, kürzlich gesichtete zuerst |
| **Hilfethema** (bei `/help`) | Verfügbare Hilfethemen (Admin-Themen sind für Nicht-Admins ausgeblendet) |
| **Tracking-Regel** (bei `/untrack …`) | Deine bestehenden Regeln dieses Typs sowie „ALLE Regeln dieses Typs entfernen“ |
| **Raid-Boss / Quest-Belohnung** (bei `/raid`, `/quest`) | Was der Scanner in den letzten Stunden tatsächlich gesehen hat — live aus den Webhook-Daten |

Tippe einfach in das Optionsfeld — Discord grenzt die Liste dabei ein. Das Dropdown zeigt höchstens 25 Vorschläge; ist das Gesuchte nicht dabei, gib weitere Zeichen ein.

## Ausführliche Beispiele { #worked-examples }

### Ein Pikachu mit hohen IV in der Nähe tracken { #track-a-high-iv-pikachu-nearby }

Text:

```
!track pikachu iv:90-100 d:500
```

Slash: `/track`, dann ausfüllen:

- `pokemon: pikachu`
- `iv: 90-100`
- `distance: 500`

Drücke die Eingabetaste. Die Bestätigung von Poracle ist nur für dich sichtbar.

### Einen benannten Standort speichern { #save-a-named-location }

Text:

```
!location add Home 10 Downing Street, London
```

Slash: `/location add`, dann ausfüllen:

- `name: Home`
- `place: 10 Downing Street, London`

### Einen Zeitplan für Quest-Zusammenfassungen festlegen { #set-a-quest-summary-schedule }

Text:

```
!summary quest settime weekday07:30 weekend10:00
```

Slash: `/summary quest settime`, dann:

- `times: weekday07:30,weekend10:00`

Die Option `times` nimmt eine oder mehrere Angaben entgegen, getrennt durch Kommas (oder Leerzeichen), mit demselben [Aufbau der Zeitangaben](profiles.md#time-spec-grammar) wie beim Textbefehl. Die Autovervollständigung (5.4+) schlägt immer nur eine Angabe auf einmal vor und ist daher vor allem bei einer einzelnen Angabe nützlich; mehrere tippst du am besten selbst ein.

## Einschränkungen { #limitations }

- **Kein `user:` / `name:`.** Slash-Befehle gelten immer für dich persönlich — Admins können damit nicht im Namen anderer handeln. Wer das als Admin braucht, nutzt weiterhin die Textform.
- **Antworten sind nur für dich sichtbar.** Ob im Kanal oder in einer Direktnachricht, die Antwort siehst nur du. Aufrufe von Slash-Befehlen werden im DM-Log-Kanal des Betreibers aufgezeichnet, falls einer eingerichtet ist.
- **Dieselben Beschränkungen wie bei Text.** `disabled_commands` und `command_security` gelten für Slash-Befehle genauso wie für `!`-Befehle, und du musst registriert sein (außer für `/version`).
- **Discord erlaubt höchstens 25 Optionen pro Befehl.** Seltener genutzte Textfilter (Attacken, Bereiche für einzelne Werte, WP/Level, PvP-Mega, …) gibt es nicht als Slash-Option — verwende dafür die Textform.
- **Der Betreiber kann die Auswahl einschränken.** Admins können mit `enable = [...]` in `[discord.slash_commands]` nur einen Teil der Befehle freigeben. Wird ein bestimmter Befehl nicht angezeigt, liegt es daran.

## Reine Textbefehle { #text-only-commands }

Diese Befehle gibt es weiterhin nur als Text — entweder sind es Admin-Aktionen oder sie passen nicht zum Slash-Modell:

`!poracle`, `!poracle-test`, `!poracle-admin`, `!poracle-clean`, `!poracle-id`, `!poracle-emoji`, `!broadcast`, `!apply`, `!enable`, `!disable`, `!unregister`, `!channel`, `!webhook`, `!autocreate`, `!community`, `!role`, `!ask`, `!script`, `!userlist`, `!backup`, `!restore`, `!mute`, `!unmute`.

## Siehe auch { #related }

- [Befehlsreferenz](commands.md) — alle Textbefehle (Slash-Befehle nutzen intern dieselben Filter).
- [Registrierung](registration.md) — nach der Registrierung funktionieren Slash-Befehle genauso wie Textbefehle.
