# Registrierung { #registration }

Bevor du Benachrichtigungen erhalten kannst, musst du dich beim PoracleNG-Bot registrieren.

## Discord { #discord }

### Schritt 1: Registrieren { #step-1-register }

Geh in den Registrierungskanal (von deinem Admin eingerichtet) und gib ein:

```
!poracle
```

Der Bot antwortet und bestätigt deine Registrierung.

### Schritt 2: Direktnachricht öffnen { #step-2-start-a-dm }

Klicke auf den Namen des Bots, um eine Direktnachricht zu öffnen. Deine Tracking-Einstellungen nimmst du in Direktnachrichten mit dem Bot vor.

### Schritt 3: Standort festlegen { #step-3-set-your-location }

Lege in der Direktnachricht mit dem Bot ein Gebiet oder einen Standort fest:

```
!area add downtown
```

Oder setze einen bestimmten Standort:

```
!location 40.7128,-74.0060
```

Jetzt kannst du mit dem Tracking loslegen! Mehr dazu unter [Gebiete & Standort](areas.md).

Neue Nutzer starten mit [Profil](profiles.md) 1.

## Telegram { #telegram }

### Schritt 1: In der Gruppe registrieren { #step-1-register-in-the-group }

Tritt der Registrierungsgruppe bei (von deinem Admin eingerichtet) und gib ein:

```
/poracle
```

### Schritt 2: Bot starten { #step-2-start-the-bot }

Klicke auf den Namen des Bots und tippe auf **Start** (oder sende `/start`). Das ist nötig, damit der Bot dir Direktnachrichten schicken kann.

!!! important
    Du musst im privaten Chat mit dem Bot auf „Start“ klicken. Vorher kann der Bot dir keine Nachrichten schicken.

### Schritt 3: Standort festlegen { #step-3-set-your-location_1 }

In deinem privaten Chat mit dem Bot:

```
/area add downtown
```

Oder setze einen bestimmten Standort:

```
/location 40.7128,-74.0060
```

## Automatische Registrierung { #auto-registration }

Falls dein Admin die automatische Registrierung eingerichtet hat:

- **Discord**: Nutzer mit bestimmten Rollen werden automatisch registriert, sobald sie die Rolle erhalten
- **Telegram**: Wenn `register_on_start = true` gesetzt ist, wirst du automatisch registriert, sobald du `/start` an den Bot sendest

## Status prüfen { #checking-your-status }

So prüfst du, ob du registriert bist, und siehst deine aktuellen Einstellungen:

=== "Discord"

    ```
    !tracked
    ```

=== "Telegram"

    ```
    /tracked
    ```

## Abmelden { #unregistering }

So entfernst du deine Registrierung und alle Tracking-Daten:

=== "Discord"

    ```
    !unregister
    ```

=== "Telegram"

    ```
    /unregister
    ```

!!! warning
    Beim Abmelden werden alle deine Tracking-Abos und Profile gelöscht. Das lässt sich nicht rückgängig machen.
