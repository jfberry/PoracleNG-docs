# Suivi des arènes et des forts { #gym-fort-tracking }

Suivez les changements d'équipe des arènes et les modifications des forts (PokéStop / arène / station).

!!! tip "Syntaxe des filtres"
    Les filtres s'écrivent sous la forme `key:value` : `d:500`, `area:downtown`, `template:2`. Les équipes s'écrivent avec **le mot seul** (`instinct`, `valor`, `red`…) : il n'y a pas de préfixe `team:`. Voir [Suivi des Pokémon : syntaxe des filtres](pokemon.md#filter-syntax).

## Suivi des arènes { #gym-tracking }

Suivez les arènes qui changent d'équipe :

=== "Discord"

    ```
    !gym [team] [options...]
    ```

=== "Telegram"

    ```
    /gym [team] [options...]
    ```

### Suivre selon l'équipe { #track-by-team }

=== "Discord"

    ```
    !gym instinct                       # Arènes prises par l'équipe Intuition
    !gym valor                          # Arènes prises par l'équipe Bravoure
    !gym blue                           # Arènes prises par l'équipe Sagesse
    !gym harmony                        # Arènes devenues neutres (grises)
    !gym d:500                          # Tout changement à moins de 500 m (sans équipe = toutes)
    !gym everything                     # Une règle par équipe (les quatre)
    ```

=== "Telegram"

    ```
    /gym instinct
    /gym everything
    ```

Noms des équipes : `instinct`/`yellow` (Intuition), `valor`/`red` (Bravoure), `mystic`/`blue` (Sagesse), `harmony`/`gray` (arène neutre). Il s'agit de la **nouvelle** équipe de l'arène, après le changement.

### Changements de places et combats { #slot-and-battle-changes }

Par défaut, une règle d'arène ne se déclenche que lorsque l'arène change d'équipe. Ajoutez ces mots-clés (avec le tiret bas) pour être aussi alerté quand l'équipe reste la même :

=== "Discord"

    ```
    !gym valor slot_changes             # Alerte aussi quand des places de défenseur se libèrent ou se remplissent
    !gym everything battle_changes      # Alerte aussi quand une arène est attaquée
    !gym mystic slot_changes battle_changes
    ```

=== "Telegram"

    ```
    /gym valor slot_changes
    /gym everything battle_changes
    ```

!!! note
    `battle_changes` nécessite que l'admin ait défini `enable_gym_battle = true` dans la section de configuration `[tracking]` ; sinon, le bot répond « Battle changes tracking is not enabled ».

### Suivre selon la distance ou la zone { #track-with-distance-areas }

=== "Discord"

    ```
    !gym instinct d:500                 # Arènes Intuition à moins de 500 m
    !gym valor area:downtown            # Prises par Bravoure, limitées à une zone
    ```

=== "Telegram"

    ```
    /gym instinct d:500
    ```

### Suivre une arène précise { #track-a-specific-gym }

`gym:` rattache la règle à une seule arène, par son ID ou son nom. Les noms en plusieurs mots doivent rester d'un seul bloc : utilisez des tirets bas ou placez toute l'option entre guillemets doubles :

=== "Discord"

    ```
    !gym valor gym:central_park_fountain
    !gym everything "gym:Central Park Fountain" slot_changes
    ```

=== "Telegram"

    ```
    /gym valor gym:central_park_fountain
    ```

Si le nom correspond à plusieurs arènes, le bot les énumère (10 au maximum) avec leur ID. Les admins peuvent restreindre cette option avec la clé `specificgym` dans `command_security` ; sans cette clé, tout le monde peut l'utiliser.

!!! note
    Il n'y a pas d'option `ex` dans `!gym` : l'éligibilité EX est un filtre de raid ou d'œuf (`!raid level:5 ex`).

## Toutes les options pour les arènes { #all-gym-options }

| Option | Description | Exemple |
|--------|-------------|---------|
| `instinct` / `valor` / `mystic` / `harmony` (ou `yellow` / `red` / `blue` / `gray`) | Filtre d'équipe (nouvelle équipe) ; ne rien mettre pour toutes les équipes | `valor` |
| `everything` | Une règle pour chacune des quatre équipes | `everything` |
| `slot_changes` | Alerte aussi lors des changements de places de défenseur | `slot_changes` |
| `battle_changes` | Alerte aussi quand l'arène est en combat (nécessite `enable_gym_battle`) | `battle_changes` |
| `gym:<id\|name>` | Arène précise (tirets bas ou guillemets pour les noms en plusieurs mots) | `gym:hilltop_gym` |
| `d:<n>` | Distance en mètres | `d:500` |
| `location:<name>` | Distance depuis une position enregistrée (nécessite `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limite à certaines zones | `area:downtown` |
| `template:<n>` | Modèle d'alerte | `template:2` |
| `clean` | Supprime automatiquement les alertes expirées | `clean` |
| `remove` | Supprime le suivi | `remove` |

Les anciennes formes sans deux-points (`d500`) fonctionnent toujours.

## Supprimer des règles d'arène { #removing-gym-tracks }

=== "Discord"

    ```
    !gym remove instinct                # Supprimer les règles Intuition
    !gym remove id:12                   # Une seule règle, par ID (voir !tracked)
    !gym remove everything              # Supprimer tout le suivi des arènes
    ```

=== "Telegram"

    ```
    /gym remove instinct
    /gym remove everything
    ```

Un `!gym remove` tout seul est refusé : indiquez une équipe, un ID ou `everything`. Voir [Comment fonctionne la suppression](commands.md#how-removing-works).

## Suivi des forts { #fort-tracking }

Suivez les modifications des PokéStops, des arènes et des stations : ajouts, retraits, déplacements et changements de nom, de description ou de photo :

=== "Discord"

    ```
    !fort [fort type] [change types...] [options...]
    ```

=== "Telegram"

    ```
    /fort [fort type] [change types...] [options...]
    ```

!!! note
    Le suivi des forts est actif, sauf si l'admin le désactive avec `disable_fort_update = true` dans la section de configuration `[general]`.

### Type de fort { #fort-type }

Choisissez-en un au maximum ; ne mettez rien (ou utilisez `everything`) pour tous les types de forts :

| Mot-clé | Suit |
|---------|--------|
| `pokestop` | PokéStops |
| `gym` | Arènes |
| `station` | Sources d'Énergie (Power Spots) / stations |
| `everything` | Tout ce qui précède (par défaut) |

### Types de changement { #change-types }

Ajoutez-en autant que vous voulez ; sans aucun, tous les changements déclenchent une alerte :

| Mot-clé | Alerte quand |
|---------|-------------|
| `new` | Un fort est ajouté |
| `removal` | Un fort est retiré |
| `location` | Un fort est déplacé |
| `name` | Le nom change |
| `description` | La description change |
| `photo` | La photo change |

Ajoutez `include_empty` pour recevoir aussi les alertes des forts sans nom ni description (ignorés par défaut).

=== "Discord"

    ```
    !fort pokestop new                  # Nouveaux PokéStops
    !fort gym name photo                # Changements de nom ou de photo d'arènes
    !fort everything removal d:1000     # Tout fort retiré à moins de 1 km
    !fort new include_empty area:downtown
    ```

=== "Telegram"

    ```
    /fort pokestop new
    /fort everything removal d:1000
    ```

## Toutes les options pour les forts { #all-fort-options }

| Option | Description | Exemple |
|--------|-------------|---------|
| `pokestop` / `gym` / `station` / `everything` | Type de fort | `pokestop` |
| `new` / `removal` / `location` / `name` / `description` / `photo` | Types de changement | `new` |
| `include_empty` | Inclut les forts sans nom ni description | `include_empty` |
| `d:<n>` | Distance en mètres | `d:1000` |
| `location:<name>` | Distance depuis une position enregistrée (nécessite `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limite à certaines zones | `area:downtown` |
| `template:<n>` | Modèle d'alerte | `template:2` |
| `remove` | Supprime le suivi | `remove` |

`!fort` n'accepte ni `clean` ni `edit`.

## Supprimer des règles de fort { #removing-fort-tracks }

=== "Discord"

    ```
    !fort remove pokestop               # Supprimer vos règles de fort visant les PokéStops
    !fort remove id:12                  # Une seule règle, par ID (voir !tracked)
    !fort remove everything             # Supprimer tout le suivi des forts
    ```

=== "Telegram"

    ```
    /fort remove pokestop
    /fort remove everything
    ```

Un `!fort remove` tout seul est refusé : indiquez un type de fort (ou plusieurs), un ID ou `everything`. Voir [Comment fonctionne la suppression](commands.md#how-removing-works).
