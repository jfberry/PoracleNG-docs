# Zusammenfassungen { #alert-summaries }

Mit Zusammenfassungen erhältst du **gruppierte Nachrichten nach Zeitplan** statt einer Benachrichtigung pro Ereignis. Kennzeichnest du eine Tracking-Regel mit dem Schlüsselwort `summary`, landen passende Ereignisse in deinem persönlichen Puffer; mit dem Befehl `!summary` steuerst du, wann dieser Puffer zugestellt und wie er gruppiert wird.

!!! note "Derzeit nur für Quests"
    Im Moment können nur `!quest`-Regeln für die Zustellung als Zusammenfassung markiert werden. Der Befehl `!summary` erwartet einen Benachrichtigungstyp — `quest` ist derzeit der einzige gültige Wert. Künftige Versionen könnten Zusammenfassungen auch für andere Benachrichtigungstypen anbieten; die Syntax auf dieser Seite ist so gewählt, dass sie dann weiterhin funktioniert.

## Eine Regel umstellen { #opting-a-rule-in }

Füge `summary` einer beliebigen `!quest`-Regel hinzu, wenn du sie anlegst:

=== "Discord"

    ```
    !quest pikachu summary              # Quests mit Pikachu-Begegnung, gepuffert
    !quest rare candy summary           # Sonderbonbon-Quests, gepuffert
    !quest energy summary               # Alle Quests mit Mega-Energie, gepuffert
    ```

=== "Telegram"

    ```
    /quest pikachu summary
    /quest rare candy summary
    ```

`!tracked` zeigt `summary` neben jeder umgestellten Regel an. Mehr dazu, wie gruppierte Quest-Nachrichten aussehen, findest du unter [Quest-Tracking](quests.md#buffered-summary-delivery).

Wenn du für eine Regel keine Zusammenfassung mehr möchtest, lege die Regel ohne `summary` neu an oder entferne sie und füge sie wieder hinzu.

## Zeitplan für die Zustellung festlegen { #setting-a-delivery-schedule }

`!summary <alert-type> settime <times>` legt fest, wann die gepufferten Ereignisse zugestellt werden. Gemeint sind Uhrzeiten; zu jeder Zeit wird der Puffer geleert, nach Belohnung gruppiert und verschickt. Neue Zeiten ersetzen den gesamten bisherigen Zeitplan (sie werden nicht ergänzt).

=== "Discord"

    ```
    !summary quest settime mon07:30 weekday07:30 weekend10:00
    !summary quest settime every08:00            # Einmal am Tag, 08:00, jeden Tag
    !summary quest settime mon9 wed18 fri20      # Doppelpunkt und Minuten optional → mon09:00, wed18:00, fri20:00
    ```

=== "Telegram"

    ```
    /summary quest settime mon07:30 weekday07:30 weekend10:00
    /summary quest settime every08:00
    ```

Du kannst die Angaben durch Leerzeichen oder Kommas trennen (`mon07:30,weekend10:00`). Ist eine Angabe ungültig, wird nichts gespeichert, und die Antwort nennt die fehlerhafte Angabe.

### Aufbau der Zeitangaben { #time-spec-grammar }

```
[day[:]]HH[:MM]                  single time       e.g. mon07:30, weekday:7, 8:30
[day[:]]HH[:MM]-HH[:MM][/step]   range + step      e.g. weekday:9-17/2, every08:00-20:00/4
```

- Das Tagespräfix ist optional — ohne Präfix gilt die Zeit für jeden Tag.
- Ein Bereich löst zur Startzeit aus und danach alle `step` Stunden (Standard 1, höchstens 23) bis einschließlich der Endzeit. `weekday:9-17/2` stellt den Puffer montags bis freitags um 09:00, 11:00, 13:00, 15:00 und 17:00 Uhr zu.
- Bereiche dürfen nicht über Mitternacht hinausgehen (das Ende muss nach dem Start liegen).

=== "Discord"

    ```
    !summary quest settime weekday:9-17/2 weekend10:00
    ```

=== "Telegram"

    ```
    /summary quest settime weekday:9-17/2 weekend10:00
    ```

### Tagespräfixe { #day-prefixes }

| Präfix | Tage |
|---|---|
| `mon` `tue` `wed` `thu` `fri` `sat` `sun` | Ein einzelner Tag |
| `weekday` | Mo – Fr |
| `weekend` | Sa – So |
| `every` (oder `everyday`) | Alle sieben Tage |

Du kannst in einem Befehl beliebig viele Zeiten angeben; zusammen beschreiben sie den Zeitplan für die ganze Woche.

### Zeitzone { #timezone }

Die Zeiten werden in der Zeitzone deines **Standorts** (`!location`) ausgewertet. Ist kein Standort festgelegt, gilt die `default_timezone` des Betreibers und ersatzweise die lokale Zeit des Servers. `!summary quest` zeigt, welche Zeitzone gilt und wie spät es dort gerade ist.

## Zeitplan prüfen { #checking-your-schedule }

`!summary <alert-type>` ohne weiteres Argument zeigt deinen aktuellen Zeitplan und wie viele Ereignisse gerade im Puffer liegen.

=== "Discord"

    ```
    !summary quest
    ```

=== "Telegram"

    ```
    /summary quest
    ```

Bei den Discord-Slash-Befehlen ist das `/summary quest show`.

## Zeitplan löschen { #clearing-the-schedule }

=== "Discord"

    ```
    !summary quest cleartime
    ```

=== "Telegram"

    ```
    /summary quest cleartime
    ```

Entfernt alle Zustellzeiten. Neue Treffer werden weiterhin gepuffert — sie werden nur nicht mehr automatisch verschickt. Mit `!summary quest now` kannst du sie jederzeit von Hand abrufen.

## Puffer sofort zustellen { #flushing-the-buffer-now }

`!summary <alert-type> now` verschickt sofort alles, was für diesen Benachrichtigungstyp gepuffert ist, unabhängig vom Zeitplan. Der Zeitplan selbst bleibt unverändert.

=== "Discord"

    ```
    !summary quest now
    ```

=== "Telegram"

    ```
    /summary quest now
    ```

Das ist praktisch, wenn du sehen willst, was ansteht, ohne auf den nächsten geplanten Zeitpunkt zu warten.

## So funktioniert die Gruppierung { #how-grouping-works }

Beim Zustellen werden die Einträge nach Belohnung gruppiert — alle PokéStops mit derselben Belohnung werden zu einer einzigen Nachricht mit einer Karte, auf der alle markiert sind. Verteilen zum Beispiel im Laufe des Vormittags zehn verschiedene PokéStops Sonderbonbons, kommt um 07:30 Uhr eine Nachricht „Sonderbonbon ×10“ statt zehn einzelner Benachrichtigungen an.

Ist eine Gruppe zu groß für ein einzelnes Discord-Embed, wird sie auf mehrere aufeinanderfolgende Nachrichten verteilt — jeder Teil bekommt eine eigene Karte, die nur seine PokéStops zeigt, und in der Kopfzeile steht z. B. `(1/3)`.

## Sicher bei Neustarts { #restart-safety }

Der Puffer wird beim Herunterfahren des Bots auf der Festplatte gesichert und beim Start wieder geladen, sodass du bei einem normalen Neustart keine wartenden Ereignisse verlierst. Abgelaufene Einträge (z. B. Quests, die es schon nicht mehr gibt) werden automatisch aus dem Puffer entfernt.

## Tipps { #tips }

- Kombiniere `summary` mit normalen Filtern: `!quest rare candy summary d2000` puffert Sonderbonbon-Quests im Umkreis von 2 km um dich.
- Eine Zusammenfassung zu Beginn deiner Spielrunde ist praktisch — `!summary quest settime weekday17:30 weekend09:00` deckt montags bis freitags den Feierabend und am Wochenende den Morgen auf einmal ab.
- Führe nach `settime` einmal `!summary quest now` aus, um zu prüfen, was dein Zeitplan verschicken wird.

## Verwandte Befehle { #related-commands }

- [`!quest`](quests.md) — Quest-Tracking, einschließlich des Schlüsselworts `summary`.
- [`!profile settime`](profiles.md#auto-switching) — der automatische Profilwechsel verwendet dieselbe Syntax für Zeitangaben.
