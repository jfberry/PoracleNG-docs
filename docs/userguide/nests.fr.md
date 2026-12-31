# Suivi des nids { #nest-tracking }

Suivez les changements de Pokémon des nids dans vos zones.

!!! tip "Syntaxe des filtres"
    Les filtres s'écrivent sous la forme `key:value` : `d:2000`, `area:downtown`, `template:2`. L'ancienne forme `d2000` est toujours acceptée. Voir [Suivi des Pokémon : syntaxe des filtres](pokemon.md#filter-syntax).

## Utilisation de base { #basic-usage }

=== "Discord"

    ```
    !nest <pokemon> [options...]
    ```

=== "Telegram"

    ```
    /nest <pokemon> [options...]
    ```

## Exemples { #examples }

=== "Discord"

    ```
    !nest pikachu                       # Suivre les nids de Pikachu
    !nest gible                         # Suivre les nids de Griknot
    !nest everything                    # Suivre tous les changements de nid
    !nest pikachu d:2000                # Nids de Pikachu à moins de 2 km
    !nest gible area:downtown           # Nids de Griknot limités à une zone
    !nest pikachu minspawn:10           # Uniquement les nids à 10 apparitions/heure ou plus en moyenne
    !nest everything minspawn:20        # Tout nid à 20 apparitions/heure ou plus en moyenne
    !nest vulpix form:alola             # Uniquement les nids de Goupix d'Alola
    ```

=== "Telegram"

    ```
    /nest pikachu
    /nest everything
    /nest pikachu d:2000
    ```

## Toutes les options pour les nids { #all-nest-options }

| Option | Description | Exemple |
|--------|-------------|---------|
| `<pokemon>` | Nom ou ID du Pokémon | `pikachu`, `25` |
| `minspawn:<n>` | Moyenne minimum d'apparitions par heure dans le nid | `minspawn:10` |
| `form:<name>` | Filtre de forme (Pokémon nommés uniquement) | `form:alola` |
| `gen:<n>` | Restreint `everything` ou les Pokémon nommés à une génération | `gen:4` |
| `<type>` | Restreint `everything` ou les Pokémon nommés à un type | `dragon` |
| `d:<n>` | Distance en mètres | `d:2000` |
| `location:<name>` | Distance depuis une position enregistrée (nécessite `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limite à certaines zones | `area:downtown` |
| `template:<n>` | Modèle d'alerte | `template:2` |
| `clean` | Supprime automatiquement les alertes expirées | `clean` |
| `everything` | Tous les Pokémon des nids | `everything` |
| `remove` | Supprime le suivi | `remove` |

Les anciennes formes sans deux-points (`d2000`, `minspawn10`) fonctionnent toujours.

!!! note "Type et génération"
    Les noms de type et `gen:` **restreignent `everything` ou une liste de Pokémon que vous avez nommés** (pratique avec le suffixe d'évolution `+`, par exemple `!nest bulbasaur+ charmander+ fire`). Utilisés seuls (`!nest dragon`), ils renvoient « Pokémon non trouvé ». Avec `everything` (`!nest everything gen:1`, `!nest everything fire`), ils fonctionnent comme dans `!track` : une règle est enregistrée pour chaque espèce correspondante plutôt qu'une seule règle globale (5.4+ ; les anciennes versions ignoraient le filtre et suivaient tous les nids).

## Supprimer des règles { #removing-tracks }

=== "Discord"

    ```
    !nest remove pikachu                # Toutes les règles de nid Pikachu (toutes formes)
    !nest remove id:12                  # Une seule règle, par ID (voir !tracked)
    !nest remove everything             # Supprimer tout le suivi des nids
    !nest remove everything gen:1       # Uniquement les règles des espèces de la gen 1
    ```

=== "Telegram"

    ```
    /nest remove pikachu
    /nest remove everything
    ```

`form:` n'est pas accepté lors d'une suppression, qui porte sur toute l'espèce. Supprimez la règle d'une seule forme par son ID. Un `!nest remove` tout seul est refusé. Voir [Comment fonctionne la suppression](commands.md#how-removing-works).
