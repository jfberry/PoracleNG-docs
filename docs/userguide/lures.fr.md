# Suivi des leurres { #lure-tracking }

Suivez les Modules Leurre posés sur les PokéStops.

!!! tip "Syntaxe des filtres"
    Les filtres s'écrivent sous la forme `key:value` : `d:500`, `area:downtown`, `template:2`. L'ancienne forme `d500` est toujours acceptée. Voir [Suivi des Pokémon : syntaxe des filtres](pokemon.md#filter-syntax).

## Utilisation de base { #basic-usage }

=== "Discord"

    ```
    !lure <type> [options...]
    ```

=== "Telegram"

    ```
    /lure <type> [options...]
    ```

## Types de leurre { #lure-types }

| Type | Nom |
|------|------|
| `normal` | Module Leurre normal (standard) |
| `glacial` | Module Leurre glacial |
| `mossy` | Module Leurre moussu |
| `magnetic` | Module Leurre magnétique |
| `rainy` | Module Leurre pluvieux |
| `sparkly` | Leurre scintillant (Sparkly Lure) |
| `everything` | Tous les types de leurre |

Si vous nommez plusieurs types, le bot crée **une règle par type** : chacune apparaît séparément dans `!tracked` et peut être supprimée séparément. `everything` est une seule règle « n'importe quel leurre ».

## Exemples { #examples }

=== "Discord"

    ```
    !lure glacial                       # Suivre les leurres glaciaux
    !lure mossy magnetic                # Suivre les leurres moussus et magnétiques (deux règles)
    !lure normal glacial edit           # Normal + glacial, mises à jour modifiées sur place
    !lure everything                    # Suivre tous les types de leurre
    !lure glacial d:500                 # Leurres glaciaux à moins de 500 m
    !lure mossy area:downtown           # Leurres moussus limités à une zone
    ```

=== "Telegram"

    ```
    /lure glacial
    /lure everything
    /lure glacial d:500
    ```

## Toutes les options pour les leurres { #all-lure-options }

| Option | Description | Exemple |
|--------|-------------|---------|
| `<lure_type>` | Nom du type de leurre | `glacial` |
| `d:<n>` | Distance en mètres | `d:500` |
| `location:<name>` | Distance depuis une position enregistrée (nécessite `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limite à certaines zones | `area:downtown` |
| `template:<n>` | Modèle d'alerte | `template:2` |
| `clean` | Supprime automatiquement les alertes expirées | `clean` |
| `edit` | Si le même leurre déclenche plusieurs alertes, le message d'origine est modifié au lieu d'en envoyer un nouveau | `edit` |
| `everything` | Tous les types de leurre | `everything` |
| `remove` | Supprime le suivi | `remove` |

Les anciennes formes sans deux-points (`d500`) fonctionnent toujours.

## Supprimer des règles { #removing-tracks }

=== "Discord"

    ```
    !lure remove glacial                # Ne plus suivre les leurres glaciaux
    !lure remove mossy magnetic         # Supprimer les deux règles
    !lure remove everything             # Supprimer tout le suivi des leurres
    !lure remove id:12                  # Une seule règle, par ID (voir !tracked)
    !untrack lure id:12                 # Équivaut à !lure remove id:12
    ```

=== "Telegram"

    ```
    /lure remove glacial
    /lure remove everything
    /lure remove id:12
    ```

!!! note "5.4+"
    Supprimer une règle de leurre par ID (`!lure remove id:N`, `!untrack lure id:N`, ou en choisissant une règle dans le menu Discord `/untrack lure`) ne fonctionne qu'à partir de la 5.4. Les anciennes versions répondaient « No lure type specified » ; supprimez alors par type de leurre.

Un `!lure remove` tout seul est refusé : indiquez un type de leurre, un ID ou `everything`. Voir [Comment fonctionne la suppression](commands.md#how-removing-works).
