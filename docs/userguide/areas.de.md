# Gebiete & Standorte { #areas-locations }

Jede Benachrichtigung braucht mindestens eines von beidem: ein abonniertes **Gebiet** (eine per Geofence abgegrenzte Zone, die dein Admin eingerichtet hat) oder einen **Standort** (eine Koordinate, von der aus die Entfernung gemessen wird). Die meisten Tracking-Regeln nutzen das eine oder das andere; fortgeschrittene Nutzer können das mit `area:` oder `location:` für jede Regel einzeln anpassen.

## Gebiete { #areas }

Gebiete sind vordefinierte geografische Zonen, die dein Admin eingerichtet hat. Indem du ein Gebiet abonnierst, sagst du Poracle: „Ich möchte Benachrichtigungen aus dieser Gegend“.

### Verfügbare Gebiete auflisten { #list-available-areas }

=== "Discord"

    ```
    !area list
    ```

=== "Telegram"

    ```
    /area list
    ```

Listet alle vom Admin eingerichteten Gebiete auf, die du verwenden darfst.

### Gebiet hinzufügen { #add-an-area }

=== "Discord"

    ```
    !area add downtown                  # Ein einzelnes Gebiet hinzufügen
    !area add downtown uptown midtown   # Mehrere hinzufügen
    ```

=== "Telegram"

    ```
    /area add downtown
    /area add downtown uptown midtown
    ```

### Gebiet entfernen { #remove-an-area }

=== "Discord"

    ```
    !area remove downtown               # Eines entfernen
    !area remove downtown uptown        # Mehrere entfernen
    ```

=== "Telegram"

    ```
    /area remove downtown
    /area remove downtown uptown
    ```

!!! note
    Es gibt kein `!area clear` — `clear` würde als Gebietsname verstanden. Um alle Gebiete zu entfernen, führe sie alle nach `!area remove` auf.

Gebietsnamen mit Leerzeichen kannst du mit Unterstrichen (`!area add city_centre`) oder in Anführungszeichen (`!area add "city centre"`) schreiben. Auch `!area <names>` ohne Unterbefehl fügt Gebiete hinzu; `!area downtown uptown` ist also dasselbe wie `!area add downtown uptown`.

Dein Admin kann begrenzen, wie viele Gebiete du auswählen darfst (5.4+). Würdest du das Limit beim Hinzufügen überschreiten, wird keines der neuen Gebiete hinzugefügt; entferne dann zuerst welche mit `!area remove`. Dasselbe Limit gilt für die Anzahl der Namen in `area:` bei einer Tracking-Regel.

### Eigene Gebiete anzeigen { #view-your-areas }

=== "Discord"

    ```
    !area                               # Zeigt deine aktuellen Gebiete (und die Verwendung)
    !tracked area                       # Nur deine aktuellen Gebiete
    !tracked                            # Gebiete + alle Tracking-Regeln + aktive Stummschaltungen
    ```

=== "Telegram"

    ```
    /area
    /tracked area
    /tracked
    ```

### Gebiete auf einer Karte anzeigen { #show-areas-on-a-map }

Wenn der Betreiber einen Anbieter für statische Karten eingerichtet hat, kann Poracle deine Gebiete zeichnen:

=== "Discord"

    ```
    !area show                          # Eine Karte pro ausgewähltem Gebiet
    !area show downtown uptown          # Karte bestimmter Gebiete
    !area show d500                     # Ein 500-m-Kreis um deinen Standort
    !area overview                      # Alle deine Gebiete farbig auf einer Karte
    !area overview downtown uptown      # Übersicht bestimmter Gebiete
    ```

=== "Telegram"

    ```
    /area show
    /area show downtown uptown
    /area show d500
    /area overview
    /area overview downtown uptown
    ```

## Standort { #location }

Dein **Standardstandort** ist ein einzelner Punkt aus Breiten- und Längengrad. Er gilt für alle Tracking-Regeln mit Entfernungsfilter (`d:500` = höchstens 500 Meter von deinem Standardstandort entfernt).

### Standardstandort festlegen { #set-your-default-location }

=== "Discord"

    ```
    !location 40.7128,-74.0060          # Über Koordinaten
    !location 40.7128, -74.0060         # Leerzeichen beim Komma sind okay (Kopieren aus Google Maps)
    !location 10 Downing Street, London # Über eine Adresse (der Betreiber muss einen Geocoder eingerichtet haben)
    ```

=== "Telegram"

    ```
    /location 40.7128,-74.0060
    /location 40.7128, -74.0060
    /location 10 Downing Street, London
    ```

Telegram-Nutzer können in der mobilen App auch eine Standortmarkierung senden, um ihren Standardstandort festzulegen.

### Prüfen / Löschen { #check-clear }

=== "Discord"

    ```
    !location                           # Zeigt deinen aktuellen Standardstandort
    !location remove default            # Löscht den Standardstandort
    ```

=== "Telegram"

    ```
    /location
    /location remove default
    ```

## Benannte (gespeicherte) Standorte { #named-saved-locations }

Zusätzlich zu deinem Standardstandort kannst du **benannte Standorte** speichern und in einzelnen Regeln verwenden. Das ist praktisch, wenn manche Benachrichtigungen von zu Hause, andere von der Arbeit und wieder andere von der Ferienwohnung aus gemessen werden sollen — ganz ohne Profilwechsel.

### Benannten Standort speichern { #save-a-named-location }

=== "Discord"

    ```
    !location add Home 51.5074,-0.1278          # Über Koordinaten
    !location add Home Canterbury               # Über eine Adresse (benötigt Geocoder)
    !location add "Holiday Home" santa monica   # Namen aus mehreren Wörtern brauchen Anführungszeichen
    ```

=== "Telegram"

    ```
    /location add Home 51.5074,-0.1278
    /location add Home Canterbury
    /location add "Holiday Home" santa monica
    ```

### Auflisten, Anzeigen, Entfernen { #list-show-remove }

=== "Discord"

    ```
    !location list                              # Standardstandort + alle gespeicherten Standorte
    !location show Home                         # Koordinaten + Adresse eines benannten Standorts
    !location show default                      # ...oder des Standardstandorts
    !location remove Home                       # Löschen (wird abgelehnt, wenn eine Tracking-Regel ihn verwendet)
    ```

=== "Telegram"

    ```
    /location list
    /location show Home
    /location remove Home
    ```

Poracle löscht einen benannten Standort nicht, solange ihn eine Tracking-Regel verwendet — die Fehlermeldung listet die betreffenden Regeln auf, damit du sie zuerst bearbeiten kannst.

## Anpassungen pro Regel { #per-rule-overrides }

Mit den Schlüsselwörtern `location:` und `area:` kann jede einzelne Tracking-Regel von deinen Standardeinstellungen abweichen.

Bei jedem Tracking-Befehl (`!track`, `!raid`, `!egg`, `!quest`, `!incident`, `!lure`, `!nest`, `!gym`, `!fort`, `!maxbattle`) kannst du den voreingestellten Gebiets- oder Standortfilter für die jeweilige Regel überschreiben.

### `location:<name>` { #locationname }

Verwendet einen benannten Standort als Mittelpunkt für die Entfernungsprüfung dieser Regel. Dafür muss in derselben Regel `d:` angegeben sein.

=== "Discord"

    ```
    !track pikachu d:500 location:Home          # Bis 500 m um "Home" statt um deinen Standardstandort
    !raid level:5 d:1000 location:Work          # Level-5-Raids im Umkreis von 1 km um "Work"
    ```

=== "Telegram"

    ```
    /track pikachu d:500 location:Home
    /raid level:5 d:1000 location:Work
    ```

### `area:<name>[,<name>...]` { #areanamename }

Beschränkt diese Regel auf ein oder mehrere bestimmte Gebiete und ersetzt dabei deine mit `!area add` gewählten Standardgebiete. Es müssen Gebiete sein, die du auswählen darfst (dieselbe Liste wie bei `!area list`). Ein Gebiet mehrfach zu nennen (`area:london area:paris,london`) schadet nicht — jedes Gebiet wird nur einmal gespeichert.

=== "Discord"

    ```
    !track pikachu area:london,paris            # Diese Regel greift nur in London oder Paris
    !quest rare_candy area:city_centre          # Sonderbonbon-Quests, nur im Gebiet Stadtzentrum
    ```

=== "Telegram"

    ```
    /track pikachu area:london,paris
    /quest rare_candy area:city_centre
    ```

### Was sich gegenseitig ausschließt { #mutual-exclusion-rules }

Für das Zusammenspiel der Anpassungsparameter gelten strenge Regeln:

| Kombination | Erlaubt? |
|---|---|
| `d:` allein (nutzt deinen Standardstandort) | ja |
| `d:` + `location:<name>` (Entfernung vom benannten Standort) | ja |
| `area:<name>` allein (auf diese Gebiete beschränkt) | ja |
| `d:` + `area:` | **abgelehnt** — Entfernungs- und Gebietsfilter schließen sich gegenseitig aus |
| `area:` + `location:` | **abgelehnt** — nur eines von beiden |
| `location:` allein (ohne `d:`) | **abgelehnt** — `location:` erfordert `d:` |

Hat der Betreiber eine `default_distance` festgelegt, gilt sie für Regeln ohne `d:` — aber nie für Regeln mit `area:`. Regeln mit `area:` werden also nicht wegen des oben genannten Konflikts zwischen Entfernung und Gebiet abgelehnt.

### Anpassungen in `!tracked` sehen { #seeing-the-overrides-on-tracked }

`!tracked` zeigt `@ <label>` und `in <areas>` neben jeder Regel, die solche Anpassungen verwendet:

```
!track pikachu d:500 location:Home
    → on !tracked:  pikachu  d:500 @ Home

!track pikachu area:london,paris
    → on !tracked:  pikachu  in london,paris
```

## So spielen Gebiete, Standort und Entfernung zusammen { #how-areas-location-and-distance-interact }

Ohne Anpassungen wählt der Bot für jede Regel einen von drei Modi:

| Regel | Modus |
|---|---|
| Hat `d:<n>` | Entfernung von deinem **Standardstandort** |
| Hat weder `d:` noch `area:` | Greift in jedem Gebiet, das du mit `!area add` hinzugefügt hast |
| Hat `area:<name>` | Greift nur in diesem Gebiet (deine Standardgebiete werden ignoriert) |
| Hat `d:<n> location:<name>` | Entfernung vom **benannten Standort** statt vom Standardstandort |

Du kannst die Modi über mehrere Regeln hinweg mischen: zum Beispiel einige Regeln mit Entfernung von zu Hause und andere, die auf ein bestimmtes Gebiet beschränkt sind — alles im selben Profil.

### Beispiel: Kombinierte Einrichtung { #example-combined-setup }

=== "Discord"

    ```
    !area add downtown                          # Standardgebiet für gebietsbasierte Regeln
    !location 40.7128,-74.0060                  # Standardstandort für Entfernungsregeln
    !location add Work 40.7580,-73.9855         # Einen zweiten Standort speichern

    !track pikachu iv:90                         # Pikachu mit mind. 90 % IV in Downtown
    !track pikachu iv:100 d:500                  # Perfektes Pikachu bis 500 m vom Standardstandort
    !track gible iv:100 d:1000 location:Work     # Perfektes Kaumalat im Umkreis von 1 km um Work
    !raid level:5 area:financial_district        # Level-5-Raids, auf ein Gebiet beschränkt
    ```

=== "Telegram"

    ```
    /area add downtown
    /location 40.7128,-74.0060
    /location add Work 40.7580,-73.9855

    /track pikachu iv:90
    /track pikachu iv:100 d:500
    /track gible iv:100 d:1000 location:Work
    /raid level:5 area:financial_district
    ```

## REST-API { #rest-api }

Benannte Standorte und Anpassungen pro Regel sind auch über HTTP verfügbar — alle Endpunkte findest du im Dokument [`API.md`](https://github.com/jfberry/PoracleNG/blob/main/API.md) im PoracleNG-Repository (`GET /api/humans/{id}/locations`, `POST /api/humans/{id}/locations/add`, `POST /api/humans/{id}/locations/{label}/delete`).
