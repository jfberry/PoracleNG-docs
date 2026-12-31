# Suivi des Combats Max { #max-battle-tracking }

Suivez les Combats Max (Dynamax / Gigamax).

!!! tip "Syntaxe des filtres"
    Les filtres s'écrivent sous la forme `key:value` : `level:5`, `d:500`, `area:downtown`. Les anciennes formes `level5` / `d500` fonctionnent toujours. Voir [Suivi des Pokémon : syntaxe des filtres](pokemon.md#filter-syntax).

## Utilisation de base { #basic-usage }

Suivre selon le niveau :

=== "Discord"

    ```
    !maxbattle level:5
    !maxbattle level:1-3
    ```

=== "Telegram"

    ```
    /maxbattle level:5
    ```

| Niveau | Combat |
|-------|--------|
| 1–4 | Combat Max de 1 à 4 étoiles |
| 5 | Combat Max légendaire |
| 7 | Combat Gigamax |
| 8 | Combat Gigamax légendaire |

Suivre tous les niveaux de Combats Max :

```
!maxbattle everything
```

`everything` crée une seule règle « tous les niveaux » (enregistrée au niveau 90 ; `!tracked` l'affiche comme couvrant tous les niveaux).

Suivre un Pokémon précis :

```
!maxbattle charizard
!maxbattle snorlax
```

Les règles de Pokémon s'appliquent à ce Pokémon quel que soit le niveau du combat.

## Filtre Gigamax { #gigantamax-filter }

Pour ne recevoir que les alertes des variantes Gigamax, ajoutez `gmax` :

```
!maxbattle level:5 gmax
!maxbattle charizard gmax
```

## Options de filtrage { #filtering-options }

### Selon la distance ou la zone { #by-distance-areas }

```
!maxbattle level:5 d:500
!maxbattle everything d:1000
!maxbattle level:5 d:1000 location:Work
!maxbattle level:5 area:downtown
```

### Selon la forme { #by-form }

```
!maxbattle toxtricity form:low_key
```

Un nom de forme inconnu est rejeté avec une erreur. Utilisez `!info <pokemon> forms` pour voir les noms valides.

### Selon l'attaque { #by-move }

```
!maxbattle everything move:flamethrower
!maxbattle charizard move:blast_burn
```

Un nom d'attaque que le bot ne reconnaît pas est rejeté avec « Unknown move: … » (5.4+) ; les anciennes versions l'interprétaient comme « n'importe quelle attaque ».

### Type et génération { #type-and-generation }

Les noms de type et `gen:` ne font que **restreindre une liste de Pokémon que vous avez nommés** ; ce ne sont pas des filtres autonomes :

```
!maxbattle charmander+ squirtle+ fire    # Uniquement les membres de type Feu (lignée de Salamèche)
!maxbattle bulbasaur+ machop+ gen:1      # Les deux familles sont de la gen 1, elles sont donc gardées
```

Sans Pokémon nommé, ils n'ont rien à restreindre : en 5.4+, `!maxbattle fire`, `!maxbattle everything gen:1` et `!maxbattle level:5 fire` sont donc rejetés avec « Generation and type filters only narrow named pokemon for max battles… » et rien n'est enregistré. (Les anciennes versions ignoraient le filtre à côté de `everything` ou `level:` et suivaient tous les Combats Max.)

## Toutes les options pour les Combats Max { #all-max-battle-options }

| Option | Description | Exemple |
|--------|-------------|---------|
| `<pokemon>` | Pokémon précis (tous niveaux) ; le suffixe `+` ajoute les évolutions | `charizard` |
| `level:<n>` / `level:<n>-<m>` | Niveau de Combat Max ou plage de niveaux | `level:5` |
| `everything` | Tous les niveaux (une seule règle de niveau 90) | `everything` |
| `gmax` | Variante Gigamax uniquement | `gmax` |
| `form:<name>` | Filtre de forme (Pokémon nommés uniquement) | `form:low_key` |
| `move:<name>` | Filtre selon l'attaque | `move:flamethrower` |
| `gen:<n>` | Restreint les Pokémon nommés à une génération | `gen:1` |
| `<type>` | Restreint les Pokémon nommés à un type | `fire` |
| `d:<n>` | Distance en mètres | `d:500` |
| `location:<name>` | Distance depuis une position enregistrée (nécessite `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limite à certaines zones | `area:downtown` |
| `template:<n>` | Modèle d'alerte | `template:2` |
| `clean` | Suppression automatique à la fin du Combat Max | `clean` |
| `remove` | Supprime le suivi | `remove` |

Les anciennes formes sans deux-points (`level5`, `d500`, `gen1`) fonctionnent toujours. `edit` n'est pas accepté dans `!maxbattle`.

## Supprimer un suivi { #removing-tracking }

Supprimez le suivi d'un Pokémon, d'un niveau, d'une seule règle, ou tout le suivi :

```
!maxbattle remove charizard          # Toutes les règles Dracaufeu (toutes formes)
!maxbattle remove level:5            # Votre règle de niveau 5
!maxbattle remove level:1-3          # Les règles de niveau, du niveau 1 au niveau 3
!maxbattle remove id:12              # Une seule règle, par ID (voir !tracked)
!maxbattle remove everything         # Tout le suivi des Combats Max
!untrack maxbattle id:12             # Équivaut à !maxbattle remove id:12
```

`remove level:` ne supprime que les règles par niveau ; les règles de Pokémon se suppriment en nommant le Pokémon. `form:` n'est pas accepté lors d'une suppression (elle porte sur toute l'espèce) ; supprimez la règle d'une seule forme par son ID. `gen:` et un type restreignent les Pokémon que vous nommez, ou `everything`. Un `!maxbattle remove` tout seul est refusé. Voir [Comment fonctionne la suppression](commands.md#how-removing-works).

!!! note "5.4+"
    Dans les anciennes versions, `!maxbattle remove level:5` répondait 👌 mais ne supprimait rien ; les règles de niveau ne pouvaient être supprimées que par ID ou avec `everything`.

## Exemples { #examples }

```
!maxbattle level:5                     # Tous les Combats Max de niveau 5
!maxbattle everything d:500            # Tous les niveaux à moins de 500 m
!maxbattle charizard gmax              # Dracaufeu Gigamax uniquement
!maxbattle level:7 d:1000 clean        # Combats Gigamax à moins de 1 km, suppression automatique
```
