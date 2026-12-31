# Profile { #profiles }

Mit Profilen kannst du verschiedene Zusammenstellungen von Tracking-Abos speichern und zwischen ihnen wechseln. Du könntest zum Beispiel ein Profil für zu Hause und eines für die Arbeit haben, mit unterschiedlichen Gebieten und Tracking-Regeln.

## So funktionieren Profile { #how-profiles-work }

- Jedes Profil hat eigene Gebiete, einen eigenen Standort und eigene Tracking-Abos
- Du kannst mehrere benannte Profile anlegen
- Beim Profilwechsel ändert sich, welche Tracking-Regeln aktiv sind
- Profil 1 ist das Standardprofil — alle Nutzer starten damit, und es kann nicht gelöscht werden

!!! note "5.4+: Profil 0 gibt es nicht mehr"
    Ältere Versionen legten manche Nutzer (über `!poracle`, den Rollenabgleich, `!channel add`, `!webhook add`) auf einem versteckten „Profil 0“ an. Ab 5.4 starten neue Nutzer immer mit Profil 1, und beim Upgrade werden bestehende Nutzer samt ihren Regeln von Profil 0 auf Profil 1 verschoben.

## Profile verwalten { #managing-profiles }

### Profile auflisten { #list-your-profiles }

=== "Discord"

    ```
    !profile                            # Profile auflisten (und die Verwendung)
    !profile list
    ```

=== "Telegram"

    ```
    /profile
    /profile list
    ```

Das aktive Profil ist mit `*` markiert. Zu jedem Profil werden Gebiete, Standort und der Zeitplan für den automatischen Wechsel angezeigt, gefolgt von der Zeitzone, in der der Zeitplan ausgewertet wird.

### Profil anlegen { #create-a-profile }

=== "Discord"

    ```
    !profile add work                   # Ein Profil namens "work" anlegen
    !profile add holiday home           # Namen dürfen Leerzeichen enthalten
    ```

=== "Telegram"

    ```
    /profile add work
    ```

Das neue Profil erhält die niedrigste freie Nummer. Beim Anlegen wird **nicht** zum neuen Profil gewechselt.

### Profil wechseln { #switch-profile }

=== "Discord"

    ```
    !profile 2                          # Per Nummer wechseln
    !profile work                       # Per Name wechseln
    !profile switch work                # Dasselbe, ausdrücklich
    ```

=== "Telegram"

    ```
    /profile 2
    /profile work
    ```

Wechselst du zu einem Profil, das nicht existiert, lautet die Antwort „Profil nicht gefunden“ — lege es zuerst mit `!profile add` an.

### Tracking in andere Profile kopieren { #copy-tracking-to-other-profiles }

Kopiere alle Tracking-Regeln deines **aktuellen** Profils in andere Profile, per Name oder Nummer:

=== "Discord"

    ```
    !profile copyto work                # Tracking des aktuellen Profils nach "work" kopieren
    !profile copyto 3                   # ...in Profil 3
    !profile copyto work weekend        # ...in mehrere Profile
    !profile copyto all                 # ...in alle anderen Profile
    ```

=== "Telegram"

    ```
    /profile copyto work
    /profile copyto 3
    /profile copyto all
    ```

!!! warning
    `copyto` **ersetzt** das Tracking in den Zielprofilen — deren bestehende Regeln werden zuerst gelöscht. Ziele werden über den Profilnamen (Groß-/Kleinschreibung egal) oder die Nummer gefunden; haben mehrere Profile denselben Namen, wird in alle kopiert. Unbekannte Ziele und dein aktuelles Profil werden dir in der Antwort gemeldet.

!!! note "5.4+"
    Vor 5.4 erkannte `copyto` nur Namen. Deshalb schlugen `!profile copyto 3` und jede Auswahl aus der Autovervollständigung von Discord bei `/profile copyto` (die die Profilnummer sendet) fehl.

### Profil löschen { #delete-a-profile }

=== "Discord"

    ```
    !profile remove 3                   # Per Nummer
    !profile delete work                # Per Name (delete = remove)
    ```

=== "Telegram"

    ```
    /profile remove 3
    ```

Profil 1 kann nicht gelöscht werden.

## Automatischer Wechsel { #auto-switching }

Profile können je nach Wochentag und Uhrzeit automatisch wechseln. Zu jedem geplanten Zeitpunkt wird das passende Profil aktiviert und bleibt aktiv, bis der nächste geplante Zeitpunkt erreicht ist.

### Zeiten festlegen { #setting-times }

`!profile settime` (Alias: `!profile hours`) legt den Zeitplan für dein **aktuelles** Profil fest:

=== "Discord"

    ```
    !profile settime mon09:00 tue18:30 weekday09:00 weekend10:00
    !profile settime every08:00          # Jeden Tag um 08:00 zu diesem Profil wechseln
    !profile settime mon09:00,fri17:30   # Durch Kommas getrennte Angaben funktionieren auch
    !profile cleartime                   # Den Zeitplan dieses Profils entfernen
    ```

=== "Telegram"

    ```
    /profile settime mon09:00 weekday09:00 weekend10:00
    /profile settime every08:00
    /profile cleartime
    ```

Die Zeiten geben an, **wann dieses Profil aktiv wird**. Du kannst beliebig viele angeben (durch Leerzeichen oder Kommas getrennt) — sie ersetzen einen bestehenden Zeitplan dieses Profils. Ist eine Angabe ungültig, wird nichts gespeichert, und die Antwort nennt die fehlerhafte Angabe.

### Aufbau der Zeitangaben { #time-spec-grammar }

```
[day[:]]HH[:MM]                  single time       e.g. mon09:00, mon:9, 8:30
[day[:]]HH[:MM]-HH[:MM][/step]   range + step      e.g. weekday:9-17/2, mon07:30-18:00
```

- Das Tagespräfix ist optional — ohne Präfix gilt die Zeit für jeden Tag.
- Ein Bereich löst zur Startzeit aus und danach alle `step` Stunden (Standard 1, höchstens 23) bis einschließlich der Endzeit. `weekday:9-17/2` löst montags bis freitags um 09:00, 11:00, 13:00, 15:00 und 17:00 Uhr aus.
- Bereiche dürfen nicht über Mitternacht hinausgehen (das Ende muss nach dem Start liegen).

### Tagespräfixe { #day-prefixes }

| Präfix | Tage |
|---|---|
| `mon` `tue` `wed` `thu` `fri` `sat` `sun` | Ein einzelner Tag |
| `weekday` | Mo – Fr |
| `weekend` | Sa – So |
| `every` (oder `everyday`) | Alle sieben Tage |

Englische Präfixe werden immer akzeptiert; übersetzte Präfixe für deine Sprache funktionieren ebenfalls.

### Zeitzone { #timezone }

Zeitpläne werden in der Zeitzone deines **Standorts** (`!location`) ausgewertet. Hast du keinen Standort festgelegt, gilt die `default_timezone` des Betreibers und ersatzweise die lokale Zeit des Servers. `!profile list` zeigt, welche Zeitzone gilt und wie spät es dort gerade ist.

!!! tip
    Dieselbe Syntax für Zeitangaben verwendet auch `!summary quest settime` für [geplante Zusammenfassungen](summaries.md#setting-a-delivery-schedule).

## Beispiel: Einrichtung für Zuhause und Arbeit { #example-home-and-work-setup }

=== "Discord"

    ```
    # Profil 1 ist dein Standard — nutze es für zu Hause
    !profile 1
    !location 40.7128,-74.0060
    !area add queens brooklyn
    !track pikachu iv90

    # Ein Arbeitsprofil anlegen und einrichten (Profil 2)
    !profile add work
    !profile work
    !location 40.7580,-73.9855
    !area add manhattan
    !track pikachu iv100 d500

    # Zwischen beiden wechseln
    !profile 1                          # Einstellungen für zu Hause
    !profile 2                          # Einstellungen für die Arbeit
    ```
