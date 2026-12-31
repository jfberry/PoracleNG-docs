# Suivi des quêtes { #quest-tracking }

Suivez les études de terrain selon leurs récompenses : rencontres de Pokémon, objets, Poussières d'étoile, PokéPièces, Méga-Énergie et bonbons.

!!! tip "Syntaxe des filtres"
    Les filtres s'écrivent sous la forme `key:value` : `d:500`, `area:downtown`, `template:2`, `stardust:1000`, `energy:charizard`. Les anciennes formes `d500` / `stardust500` sont toujours acceptées. Les noms d'objet en plusieurs mots s'écrivent avec des espaces ou des tirets bas : `rare candy`, `golden_razz_berry`. Voir [Suivi des Pokémon : syntaxe des filtres](pokemon.md#filter-syntax).

## Rencontres de Pokémon { #pokemon-encounter-rewards }

=== "Discord"

    ```
    !quest spinda                       # Quêtes donnant Spinda
    !quest pikachu                      # Quêtes donnant Pikachu
    !quest everything                   # Toutes les récompenses de quête
    !quest pikachu charmander d:500     # L'un ou l'autre en récompense, à moins de 500 m
    !quest vulpix form:alola            # Rencontres de Goupix d'Alola uniquement
    !quest all_pokemon                  # Toutes les rencontres de Pokémon
    ```

=== "Telegram"

    ```
    /quest spinda
    /quest everything
    ```

### Quêtes pouvant donner un chromatique { #shiny-eligible-quests }

=== "Discord"

    ```
    !quest shiny spinda                 # Quêtes Spinda (chromatique possible)
    ```

=== "Telegram"

    ```
    /quest shiny spinda
    ```

`all_pokemon` (et `all_items`, plus bas) doit s'écrire avec le tiret bas. Avec `everything`, ce sont des options globales : si l'admin définit `everything_flag_permissions = "deny"`, seuls les admins peuvent les utiliser.

## Poussières d'étoile { #stardust-rewards }

=== "Discord"

    ```
    !quest stardust                     # Toute récompense en Poussières d'étoile
    !quest stardust:500                 # Poussières d'étoile >= 500
    !quest stardust:1000                # Poussières d'étoile >= 1000
    ```

=== "Telegram"

    ```
    /quest stardust
    /quest stardust:500
    ```

## PokéPièces { #pokecoin-rewards }

=== "Discord"

    ```
    !quest pokecoins                    # Toute récompense en PokéPièces
    !quest pokecoins:10                 # PokéPièces >= 10
    ```

=== "Telegram"

    ```
    /quest pokecoins
    /quest pokecoins:10
    ```

## Méga-Énergie { #mega-energy-rewards }

=== "Discord"

    ```
    !quest energy                       # Toutes les récompenses en Méga-Énergie
    !quest energy:charizard             # Méga-Énergie de Dracaufeu uniquement
    !quest energy:blastoise             # Méga-Énergie de Tortank
    !quest energy:charizard amount:50   # Méga-Énergie de Dracaufeu, 50 ou plus
    ```

=== "Telegram"

    ```
    /quest energy
    /quest energy:charizard
    ```

## Bonbons { #candy-rewards }

=== "Discord"

    ```
    !quest candy                        # Toutes les récompenses en bonbons
    !quest candy:pikachu                # Bonbons Pikachu uniquement
    !quest candy:lapras                 # Bonbons Lokhlass
    !quest candy amount:3               # Toute récompense de 3 bonbons ou plus
    ```

=== "Telegram"

    ```
    /quest candy
    /quest candy:pikachu
    ```

## Objets { #item-rewards }

Suivez des objets précis en récompense. Les noms en plusieurs mots fonctionnent avec des espaces ou des tirets bas :

=== "Discord"

    ```
    !quest rare_candy                   # Récompenses en Super Bonbons
    !quest silver pinap berry           # Baie Nanana argentée
    !quest golden_razz_berry            # Baie Framby dorée
    !quest rare_candy amount:3          # 3 Super Bonbons ou plus
    !quest all_items                    # Tous les objets en récompense
    ```

=== "Telegram"

    ```
    /quest rare_candy
    /quest silver_pinap_berry
    ```

Utilisez `!info items` pour voir tous les noms d'objet que le bot reconnaît.

Chaque récompense nommée dans une commande devient une règle distincte ; vous pouvez donc mélanger les genres :

```
!quest stardust pikachu pokecoins       # Trois règles : poussières, rencontres de Pikachu, PokéPièces
!quest energy:charizard spinda          # Méga-Énergie de Dracaufeu + rencontres de Spinda
!quest energy candy pikachu             # Méga-Énergie de Pikachu + bonbons Pikachu (pas de règle de rencontre)
```

`energy` ou `candy` sans précision s'applique au Pokémon nommé dans la même commande ; ce Pokémon ne crée donc pas en plus une règle de rencontre. Utilisez `energy:<pokemon>` / `candy:<pokemon>` si vous voulez les deux. `everything` couvre déjà tous les types de récompense : tout ce que vous nommez à côté est ignoré.

Vous pouvez nommer plusieurs objets dans une commande, et chacun devient une règle distincte. Un mot qui n'est pas une récompense connue est signalé et rien n'est enregistré :

```
!quest fast_tm charged_tm rare_candy
```

`amount:<n>` fixe une quantité minimum pour les objets, les bonbons et la Méga-Énergie (et agit comme `stardust:<n>` / `pokecoins:<n>` avec ces mots-clés). Il s'applique à toutes les récompenses de la commande qui ont une quantité et est ignoré pour les rencontres de Pokémon. Il n'est rejeté que si la commande ne contient que des rencontres de Pokémon (`!quest pikachu amount:5`).

!!! note "5.4+"
    Avant la 5.4, un seul objet était reconnu par commande, et une commande comportant plusieurs genres de récompense ne gardait que le premier (dans l'ordre : poussières, PokéPièces, énergie, bonbons, Pokémon, objet) et abandonnait les autres sans le dire : `!quest stardust pikachu` ne suivait que les poussières.

## Distance et zones { #distance-and-areas }

=== "Discord"

    ```
    !quest pikachu d:500                # Récompense Pikachu à moins de 500 m
    !quest rare_candy area:city_centre  # Quêtes à Super Bonbon dans une zone
    !quest pikachu d:500 location:Work  # À moins de 500 m de la position enregistrée "Work"
    ```

=== "Telegram"

    ```
    /quest pikachu d:500
    /quest rare_candy area:city_centre
    ```

Voir [Zones et positions](areas.md#per-rule-overrides) pour les règles complètes concernant `area:` / `location:`.

## Toutes les options pour les quêtes { #all-quest-options }

| Option | Description | Exemple |
|--------|-------------|---------|
| `<pokemon>` | Quête donnant une rencontre avec un Pokémon | `spinda` |
| `form:<name>` | Forme du Pokémon rencontré | `form:alola` |
| `all_pokemon` | Toutes les rencontres de Pokémon | `all_pokemon` |
| `stardust` / `stardust:<n>` | Poussières d'étoile (toute quantité, ou quantité minimum) | `stardust:500` |
| `pokecoins` / `pokecoins:<n>` | PokéPièces (toute quantité, ou quantité minimum) | `pokecoins:10` |
| `energy` / `energy:<pokemon>` | Méga-Énergie (toutes, ou celle d'un Pokémon précis) | `energy:charizard` |
| `candy` / `candy:<pokemon>` | Bonbons (tous, ou ceux d'un Pokémon précis) | `candy:lapras` |
| `<item_name>` | Objet précis en récompense | `rare_candy` |
| `all_items` | Tous les objets en récompense | `all_items` |
| `amount:<n>` | Quantité minimum (objets, bonbons, Méga-Énergie) | `amount:3` |
| `shiny` | Rencontres pouvant être chromatiques | `shiny` |
| `d:<n>` | Distance en mètres | `d:500` |
| `location:<name>` | Distance depuis une position enregistrée (nécessite `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limite à certaines zones | `area:downtown` |
| `template:<n>` | Modèle d'alerte | `template:2` |
| `clean` | Supprime automatiquement les alertes expirées | `clean` |
| `summary` | Met les quêtes en attente pour un envoi groupé à heures fixes | `summary` |
| `everything` | Toutes les récompenses de quête (Pokémon, poussières, PokéPièces, énergie, bonbons, objets) | `everything` |
| `remove` | Supprime le suivi | `remove` |

`edit` n'est pas accepté dans `!quest`.

Les anciennes formes sans deux-points (`stardust500`, `pokecoins10`, `energycharizard`, `candypikachu`, `d500`) fonctionnent toujours.

## Envoi différé en résumé { #buffered-summary-delivery }

Au lieu de recevoir un message par quête correspondante, vous pouvez faire passer une règle en **envoi en résumé** : les quêtes correspondantes sont gardées en mémoire puis envoyées en messages groupés, aux heures que vous avez choisies (par exemple un récapitulatif à 07:30 chaque matin de semaine, groupé par récompense).

Ajoutez `summary` à n'importe quelle règle `!quest` :

=== "Discord"

    ```
    !quest pikachu summary              # Quêtes Pikachu, envoi en résumé
    !quest rare_candy summary           # Quêtes à Super Bonbon, envoi en résumé
    !quest stardust:1000 summary        # Poussières d'étoile >= 1000, envoi en résumé
    ```

=== "Telegram"

    ```
    /quest pikachu summary
    /quest rare_candy summary
    ```

`!tracked` affiche `summary` à côté de chaque règle concernée.

Un message groupé réunit dans un même embed tous les PokéStops offrant la même récompense, avec une carte statique où chacun est indiqué par un repère. Les groupes trop grands sont automatiquement répartis sur plusieurs messages pour respecter les limites des embeds Discord.

La [commande `!summary`](summaries.md) vous permet de programmer l'heure d'envoi de ces messages groupés et d'envoyer à la demande tout ce qui est en attente. Sans programmation, les quêtes correspondantes s'accumulent mais ne sont jamais envoyées tant que vous n'avez pas lancé `!summary quest now` ou défini une heure d'envoi.

!!! note
    L'envoi en résumé n'est actuellement disponible que pour le suivi des **quêtes**. D'autres types d'alertes (raids, invasions, etc.) pourraient en bénéficier dans de futures versions.

## Supprimer des règles { #removing-tracks }

=== "Discord"

    ```
    !quest remove spinda                # Ne plus suivre les quêtes Spinda
    !quest remove stardust              # Ne plus suivre les quêtes à Poussières d'étoile
    !quest remove all_items             # Toutes les règles visant un objet
    !quest remove all_pokemon           # Toutes les règles visant un Pokémon
    !quest remove pokecoins             # Ne plus suivre les quêtes à PokéPièces
    !quest remove pikachu summary       # Uniquement la règle Pikachu en mode résumé
    !quest remove everything            # Supprimer tout le suivi des quêtes
    !quest remove id:12                 # Une seule règle, par ID (voir !tracked)
    !untrack quest id:12                # Équivaut à !quest remove id:12
    ```

=== "Telegram"

    ```
    /quest remove spinda
    /quest remove everything
    /quest remove id:12
    ```

Vous pouvez nommer plusieurs récompenses à la fois, comme lors de l'ajout : `!quest remove stardust pikachu` supprime les deux règles (5.4+). `summary` limite la suppression aux règles en mode résumé, mais doit être accompagné d'une récompense ou de `everything`.

Un `!quest remove` tout seul est refusé : indiquez une récompense, un ID ou `everything`. Voir [Comment fonctionne la suppression](commands.md#how-removing-works). `form:` n'est pas accepté lors d'une suppression (elle porte sur toute l'espèce) ; supprimez la règle d'une seule forme par son ID. Un simple `!untrack id:12` supprime une règle *Pokémon*, pas une règle de quête.
