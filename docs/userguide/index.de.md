# Benutzerhandbuch { #user-guide }

Willkommen im Benutzerhandbuch von PoracleNG. Hier erfährst du, wie du als Spieler das Tracking einrichtest und nutzt.

## Erste Schritte { #getting-started }

1. **[Registrieren](registration.md)** — melde dich auf Discord oder Telegram beim Bot an
2. **[Gebiete und Standort festlegen](areas.md)** — füge Gebiete hinzu, setze einen Standardstandort und speichere bei Bedarf benannte Standorte, die du für einzelne Regeln verwenden kannst
3. **Mit dem Tracking loslegen** — abonniere Benachrichtigungen für alles, was dich interessiert:
   - [Pokémon](pokemon.md) — wilde Spawns, Filter für IV, Level und Seltenheit
   - [Raids & Eier](raids.md) — Raid-Bosse und Raid-Eier nach Stufe
   - [PvP](pvp.md) — Ränge für Superliga, Hyperliga und Little Cup
   - [Quests](quests.md) — Belohnungen aus Feldforschungen (auf Wunsch als Zusammenfassung)
   - [Invasionen](invasions.md) — Rüpel und Vorstände von Team GO Rocket, Kecleon, goldene PokéStops
   - [Lockmodule](lures.md) — Lockmodule an PokéStops
   - [Nester](nests.md) — Pokémon in Nestern
   - [Arenen & Orte](gyms.md) — Änderungen bei Team, Plätzen und Kämpfen in Arenen; Änderungen an Orten (PokéStop/Arena/Kraftquelle)
   - [Dyna-Kämpfe](maxbattle.md) — Dynamax- und Gigadynamax-Kämpfe
4. **Verfeinern** — [schalte](mute.md) störende Benachrichtigungen stumm, lege [Profile](profiles.md) an, um zwischen Tracking-Konfigurationen zu wechseln, oder schlage mit [`!info`](info.md) Pokémon und Spieldaten nach
5. **(Discord)** — falls dein Betreiber sie aktiviert hat, gibt es dieselben Befehle auch als [Slash-Befehle](slash.md) mit Autovervollständigung

## Befehlssyntax { #command-syntax }

=== "Discord"

    Befehle beginnen mit dem Präfix `!` (vom Admin änderbar):
    ```
    !track pikachu iv90
    !area add downtown
    !tracked
    ```

=== "Telegram"

    Befehle beginnen mit dem Präfix `/`:
    ```
    /track pikachu iv90
    /area add downtown
    /tracked
    ```

    In Gruppen hängt Telegram den Namen des Bots an, wenn du einen Befehl aus dem Menü auswählst (`/tracked@YourPoracleBot`). Versionen, die neuer als 5.4.0 sind, verstehen diese Schreibweise.

In diesem Handbuch wird immer sowohl die Discord-Syntax (`!`) als auch die Telegram-Syntax (`/`) gezeigt.

<!-- translation-only -->
!!! tip "Geht das auch auf Deutsch?"
    Die Befehle in diesem Handbuch sind englisch, weil diese Wörter auf jedem Server funktionieren. Viele gibt es auch auf Deutsch: siehe [Deutsche Schlüsselwörter](commands.md#translated-keywords).
<!-- /translation-only -->

## Kurzübersicht { #quick-reference }

Eine vollständige Tabelle aller Befehle und Optionen findest du in der [Befehlsreferenz](commands.md).

## Profile { #profiles }

Mit [Profilen](profiles.md) kannst du verschiedene Tracking-Konfigurationen speichern und zwischen ihnen wechseln (z. B. Zuhause und Büro).

## Tipps { #tips }

- Du musst mindestens ein Gebiet oder einen Standort festlegen, bevor du Benachrichtigungen erhältst
- Mit `!tracked` siehst du alle deine aktuellen Tracking-Abos und aktiven Stummschaltungen
- Mit `!stop` pausierst du alle Benachrichtigungen auf unbestimmte Zeit, mit `!start` geht es weiter; wenn du nur für eine begrenzte Zeit Ruhe willst, nimm stattdessen [`!mute`](mute.md)
- Jeder Tracking-Befehl unterstützt das Schlüsselwort `remove`, um ein Abo zu löschen. Gib an, was entfernt werden soll, oder verwende `remove everything` — ein alleinstehendes `remove` wird abgelehnt
- Filteroptionen haben die Form `key:value` — `iv:90-100`, `cp:2000-3000`, `d:500`. Bereiche (`low-high`) sind besser als Paare aus `miniv:`/`maxiv:`; ein einfacher Mindestwert mit Doppelpunkt (`iv:99`) ist völlig in Ordnung, wenn du nur eine Untergrenze brauchst
- Schlüsselwörter mit Leerzeichen schreibst du mit Unterstrichen oder Anführungszeichen — `no_rsvp`, `mega_legendary`, `area:city_centre`, `gym:"Hilltop Gym"`
- Hänge `help` an einen beliebigen Befehl an (z. B. `!raid help`), um seine Verwendung zu sehen
- Groß- und Kleinschreibung spielt bei Befehlen keine Rolle
