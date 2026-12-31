# Suivi des invasions et des incidents { #invasion-incident-tracking }

Suivez les invasions de la Team GO Rocket et les autres incidents aux PokéStops (Kecleon, PokéStops dorés, concours PokéStop ou « Showcases »).

!!! note
    `!incident` (Discord) / `/incident` (Telegram) et `!invasion` / `/invasion` sont une seule et même commande : les deux suivent les sbires, les leaders et les événements aux PokéStops.

!!! tip "Syntaxe des filtres"
    Les filtres s'écrivent sous la forme `key:value` : `d:500`, `area:downtown`, `template:2`. L'ancienne forme `d500` est toujours acceptée. Voir [Suivi des Pokémon : syntaxe des filtres](pokemon.md#filter-syntax).

## Utilisation de base { #basic-usage }

=== "Discord"

    ```
    !incident <type> [options...]
    ```

=== "Telegram"

    ```
    /incident <type> [options...]
    ```

## Suivre selon le type de sbire { #track-by-grunt-type }

=== "Discord"

    ```
    !incident dragon                    # Sbires de type Dragon
    !incident water                     # Sbires de type Eau
    !incident fire                      # Sbires de type Feu
    !incident everything                # Tous les types d'invasion
    !incident d:500                     # Sans type = everything (à moins de 500 m)
    ```

=== "Telegram"

    ```
    /incident dragon
    /incident everything
    ```

## Suivre les leaders { #track-leaders }

=== "Discord"

    ```
    !incident giovanni
    !incident cliff
    !incident sierra
    !incident arlo
    ```

=== "Telegram"

    ```
    /incident giovanni
    /incident cliff sierra arlo
    ```

Utilisez `boss` pour suivre tous les leaders d'un coup (Giovanni, Arlo, Cliff et Sierra, y compris leurs variantes d'événement) :

```
!incident boss
```

Les autres noms de sbires issus des données du jeu (par exemple `mixed`, ou les sbires d'événement `npc_*` / `player_team_leader`) peuvent s'écrire avec des tirets bas ; ils sont reconnus avec ou sans.

## Suivre les événements { #track-events }

Il s'agit des événements aux PokéStops sans sbire : PokéStops dorés, Kecleon, concours PokéStop. Les alertes de PokéStop doré et de Kecleon utilisent le modèle `incident` ; les concours ont leur propre modèle `showcase` (classement et Pokémon à l'honneur) :

=== "Discord"

    ```
    !incident kecleon                   # Apparitions de Kecleon
    !incident gold-stop                 # PokéStops dorés
    !incident showcase                  # Concours PokéStop
    ```

=== "Telegram"

    ```
    /incident kecleon
    /incident gold-stop
    /incident showcase
    ```

!!! note "Mises à jour du classement des concours"
    Un concours déclenche une alerte à son lancement, puis à chaque changement de tête du classement. Si la règle a l'option de modification, ces mises à jour modifient un seul message sur place au lieu d'en envoyer de nouveaux. `!incident` n'accepte pas le mot-clé `edit` ; en 5.4+, l'admin peut activer la modification sur place pour toutes les règles d'incident avec `default_edit = ["incident"]` dans `[tracking]`. Les alertes de concours peuvent être entièrement désactivées avec `disable_showcase`.

## Suivre selon le sexe { #track-by-gender }

=== "Discord"

    ```
    !incident dragon female             # Sbires Dragon femmes
    !incident water male                # Sbires Eau hommes
    ```

=== "Telegram"

    ```
    /incident dragon female
    ```

## Suivre selon la distance ou la zone { #track-with-distance-areas }

=== "Discord"

    ```
    !incident giovanni d:500            # Giovanni à moins de 500 m
    !incident everything d:1000         # Toutes les invasions à moins de 1 km
    !incident kecleon area:downtown     # Kecleon, limité à une zone
    ```

=== "Telegram"

    ```
    /incident giovanni d:500
    /incident kecleon area:downtown
    ```

## Toutes les options pour les invasions et les incidents { #all-invasion-incident-options }

| Option | Description | Exemple |
|--------|-------------|---------|
| `<grunt_type>` | Type de sbire (dragon, eau, feu, etc.) | `dragon` |
| `<leader_name>` | Nom du leader | `giovanni` |
| `boss` | Tous les leaders (Giovanni, Arlo, Cliff, Sierra) | `boss` |
| `<event>` | Nom de l'événement (`kecleon`, `gold-stop`, `showcase`) | `kecleon` |
| `male` | Sbires hommes uniquement | `male` |
| `female` | Sbires femmes uniquement | `female` |
| `d:<n>` | Distance en mètres | `d:500` |
| `location:<name>` | Distance depuis une position enregistrée (nécessite `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limite à certaines zones | `area:downtown` |
| `template:<n>` | Modèle d'alerte | `template:2` |
| `clean` | Supprime automatiquement les alertes expirées | `clean` |
| `everything` | Tous les types d'invasion (aussi la valeur par défaut si aucun type n'est indiqué) | `everything` |
| `remove` | Supprime le suivi | `remove` |

Les anciennes formes sans deux-points (`d500`) fonctionnent toujours. `edit` n'est pas accepté dans `!incident` / `!invasion`.

## Supprimer des règles { #removing-tracks }

=== "Discord"

    ```
    !incident remove dragon             # Ne plus suivre les sbires Dragon
    !incident remove dragon female      # Uniquement la règle Dragon femme
    !incident remove everything female  # Toutes les règles limitées aux femmes
    !incident remove everything         # Supprimer tout le suivi des invasions
    !incident remove id:12              # Une seule règle, par ID (voir !tracked)
    !untrack incident id:12             # Équivaut à !incident remove id:12
    ```

=== "Telegram"

    ```
    /incident remove dragon
    /incident remove everything
    ```

Un `!incident remove` (ou `!invasion remove`) tout seul est refusé : indiquez un type, un ID ou `everything`. Un sexe limite la suppression aux règles visant ce sexe, mais doit être accompagné d'un type ou de `everything`. Voir [Comment fonctionne la suppression](commands.md#how-removing-works).

Tout mot qui n'est pas un type, un leader ou un événement connu est rejeté, à l'ajout comme à la suppression : `!incident remove dragn` répond « Unrecognized: dragn » et ne supprime rien, et `!incident dragon watr` répond « Unrecognized: watr » et n'enregistre rien.

!!! note "5.4+"
    Dans les anciennes versions, une faute de frappe après `remove` était interprétée comme « everything » et **supprimait toutes les règles d'incident**, une faute de frappe à côté d'un type valide était abandonnée en silence, un sexe indiqué lors d'une suppression était ignoré, et un `!incident remove` tout seul supprimait tout.
