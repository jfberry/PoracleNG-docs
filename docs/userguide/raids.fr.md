# Raids et œufs { #raids-eggs }

Suivez les boss et les œufs de raid selon leur niveau, le Pokémon, l'équipe et plus encore.

!!! tip "Syntaxe des filtres"
    Les filtres s'écrivent sous la forme `key:value`, par exemple `level:5`, `d:1000`, `move:psystrike`. Les anciennes formes `level5` / `d1000` sont toujours acceptées. Les équipes s'écrivent avec **le mot seul** (`valor`, `red`) : il n'y a pas de préfixe `team:`. Voir [Suivi des Pokémon : syntaxe des filtres](pokemon.md#filter-syntax) pour toutes les conventions.

!!! note "Mots-clés en plusieurs mots"
    Le bot découpe les commandes au niveau des espaces ; les mots-clés contenant un espace doivent donc s'écrire avec des tirets bas (ou entre guillemets doubles) : `mega_legendary`, `shadow_legendary`, `ultra_beast`, `rsvp_only`, `no_rsvp`. Si vous tapez `mega legendary` avec un espace, le bot y lit deux mots distincts.

## Suivi des raids { #raid-tracking }

Suivez des boss de raid précis :

=== "Discord"

    ```
    !raid mewtwo                        # Suivre les raids de Mewtwo
    !raid articuno zapdos moltres       # Plusieurs boss, l'un ou l'autre
    !raid level:5                       # Tous les raids de niveau 5
    ```

=== "Telegram"

    ```
    /raid mewtwo
    /raid articuno zapdos moltres
    /raid level:5
    ```

### Suivre selon le niveau { #track-by-level }

=== "Discord"

    ```
    !raid level:1                       # Raids de niveau 1
    !raid level:3                       # Raids de niveau 3
    !raid level:1-5                     # Niveaux 1 à 5 (une règle par niveau)
    !raid legendary                     # Niveau 5
    !raid mega                          # Niveau 6 (Méga-Raids)
    !raid mega_legendary                # Niveau 7
    !raid ultra_beast                   # Niveau 8
    !raid elite                         # Niveau 9
    !raid primal                        # Niveau 10
    !raid shadow                        # Tous les niveaux obscurs (11-15)
    !raid shadow_legendary              # Niveau 15 uniquement
    !raid everything                    # Tous les niveaux de raid
    ```

=== "Telegram"

    ```
    /raid level:5
    /raid shadow
    /raid everything
    ```

**Un seul** filtre de niveau est lu par commande : `!raid legendary mega` ou `!raid level:1 level:3` rejette le second mot. Utilisez une plage (`level:1-5`), des commandes séparées ou le séparateur `|` pour en ajouter plusieurs en un seul message :

```
!raid legendary | mega | shadow_legendary
```

| Niveau | Mot-clé |
|-------|--------------|
| 1–4 | `level:1` … `level:4` |
| 5 | `legendary` |
| 6 | `mega` |
| 7 | `mega_legendary` |
| 8 | `ultra_beast` |
| 9 | `elite` |
| 10 | `primal` |
| 11–14 | `level:11` … `level:14` (raids obscurs 1 à 4 étoiles) |
| 15 | `shadow_legendary` |
| 11–15 | `shadow` (tous les niveaux obscurs) |

!!! warning "Pas de suivi par type ni par génération pour les raids"
    Les règles de raid portent soit *sur un boss*, soit *sur un niveau*. Les noms de type de Pokémon (`dragon`, `fire`) et `gen:` ne sont pas des filtres de raid : en 5.4+, `!raid dragon` ou `!raid everything gen:1` est rejeté avec « Unrecognized: … » et rien n'est enregistré. (Les anciennes versions les ignoraient en silence dans une règle de niveau, si bien que `!raid everything dragon` suivait tous les raids.) Nommez plutôt les boss qui vous intéressent.

### Suivre selon la forme ou le costume { #track-by-form-or-costume }

`form:` limite un boss nommé à une seule forme ; `costume:` filtre selon le costume (nom ou ID, `costume:0` = sans costume) :

=== "Discord"

    ```
    !raid giratina form:origin          # Giratina Forme Originelle uniquement
    !raid pikachu costume:0             # Pikachu sans costume uniquement
    !raid level:1 costume:5             # Raids de niveau 1 avec le costume d'ID 5
    ```

=== "Telegram"

    ```
    /raid giratina form:origin
    /raid pikachu costume:0
    ```

Un nom de forme ou de costume inconnu est rejeté avec une erreur, au lieu de suivre toutes les formes sans rien dire. Utilisez `!info <pokemon> forms` / `!info <pokemon> costumes` pour voir les noms valides.

### Suivre selon l'équipe { #track-by-team }

Limitez-vous aux raids des arènes contrôlées par une équipe donnée. Les équipes s'écrivent avec le mot seul :

=== "Discord"

    ```
    !raid mewtwo instinct               # Mewtwo dans les arènes jaunes
    !raid level:5 valor                 # Niveau 5 dans les arènes rouges
    !raid level:5 blue                  # Niveau 5 dans les arènes bleues (Sagesse)
    !raid level:5 harmony               # Niveau 5 dans les arènes neutres (grises)
    ```

=== "Telegram"

    ```
    /raid mewtwo instinct
    /raid level:5 valor
    ```

Noms des équipes : `instinct`/`yellow` (Intuition), `valor`/`red` (Bravoure), `mystic`/`blue` (Sagesse), `harmony`/`gray` (arène neutre).

### Suivre les raids éligibles EX { #track-ex-eligible-raids }

=== "Discord"

    ```
    !raid level:5 ex                    # Raids de niveau 5 dans les arènes éligibles EX uniquement
    ```

=== "Telegram"

    ```
    /raid level:5 ex
    ```

### Suivre une arène précise { #track-a-specific-gym }

`gym:` rattache la règle à une seule arène, par son ID ou son nom. Les noms en plusieurs mots doivent rester d'un seul bloc : utilisez des tirets bas ou placez toute l'option entre guillemets doubles :

=== "Discord"

    ```
    !raid level:5 gym:central_park_fountain
    !raid level:5 "gym:Central Park Fountain"
    ```

=== "Telegram"

    ```
    /raid level:5 gym:central_park_fountain
    ```

Si le nom correspond à plusieurs arènes, le bot les énumère (10 au maximum) avec leur ID pour que vous puissiez relancer la commande avec le bon ID. La recherche d'arène nécessite que la base de données du scanner soit configurée.

### Suivre selon l'attaque { #track-by-move }

=== "Discord"

    ```
    !raid mewtwo move:psystrike         # Mewtwo avec Frappe Psy
    !raid mewtwo move:ice_beam          # Tirets bas (ou "ice beam") pour les attaques en plusieurs mots
    ```

=== "Telegram"

    ```
    /raid mewtwo move:psystrike
    ```

Un nom d'attaque que le bot ne reconnaît pas est rejeté avec « Unknown move: … » (5.4+). Les anciennes versions l'interprétaient comme « n'importe quelle attaque » et suivaient le boss malgré tout. Utilisez `!info moves` pour vérifier les noms d'attaque.

### Suivre selon la distance ou la zone { #track-with-distance-areas }

=== "Discord"

    ```
    !raid level:5 d:1000                # Niveau 5 à moins de 1 km de votre position par défaut
    !raid level:5 d:1500 location:Work  # À moins de 1,5 km de votre position enregistrée "Work"
    !raid level:5 area:financial        # Niveau 5 limité à une zone
    ```

=== "Telegram"

    ```
    /raid level:5 d:1000
    /raid level:5 area:financial
    ```

Voir [Zones et positions](areas.md#per-rule-overrides) pour les règles concernant `location:` et `area:`.

### Mises à jour RSVP { #rsvp-updates }

=== "Discord"

    ```
    !raid level:5 rsvp                  # Première alerte, puis une mise à jour à chaque changement de RSVP
    !raid level:5 rsvp_only             # Alerte uniquement s'il y a des RSVP à venir pour le raid
    !raid level:5 no_rsvp               # Première alerte uniquement (par défaut)
    ```

=== "Telegram"

    ```
    /raid level:5 rsvp
    /raid level:5 rsvp_only
    ```

## Suivi des œufs { #egg-tracking }

Suivez les œufs de raid avant leur éclosion :

=== "Discord"

    ```
    !egg level:5                        # Œufs de niveau 5
    !egg level:1-3                      # Œufs de niveaux 1, 2 et 3
    !egg level:1 | level:3              # Œufs de niveaux 1 et 3
    !egg shadow                         # Tous les niveaux d'œufs obscurs
    !egg everything                     # Tous les niveaux d'œufs
    ```

=== "Telegram"

    ```
    /egg level:5
    /egg everything
    ```

### Options pour les œufs { #egg-options }

Les œufs acceptent les mêmes options que les raids pour les noms de niveau, l'équipe, l'arène, la distance, la zone, EX, RSVP, `clean`/`edit` et le modèle (mais ni Pokémon, ni `form:`, `costume:` ou `move:`) :

=== "Discord"

    ```
    !egg level:5 ex                     # Œufs de niveau 5 dans les arènes EX
    !egg level:5 instinct d:500         # Œufs de niveau 5 dans les arènes jaunes à moins de 500 m
    ```

=== "Telegram"

    ```
    /egg level:5 ex
    ```

## Toutes les options pour les raids et les œufs { #all-raidegg-options }

| Option | Description | Exemple |
|--------|-------------|---------|
| `<pokemon>` | Boss de raid (raids uniquement) ; le suffixe `+` ajoute les évolutions | `mewtwo` |
| `level:<n>` / `level:<n>-<m>` | Niveau de raid ou plage de niveaux | `level:5` |
| `legendary` / `mega` / `mega_legendary` / `ultra_beast` / `elite` / `primal` / `shadow` / `shadow_legendary` | Noms de niveau (voir le tableau ci-dessus) | `legendary` |
| `form:<name>` | Forme du boss (raids uniquement) | `form:origin` |
| `costume:<name\|id>` | Costume du boss ; `costume:0` = sans costume (raids uniquement) | `costume:0` |
| `move:<name>` | Attaque précise (raids uniquement) | `move:psystrike` |
| `instinct` / `valor` / `mystic` / `harmony` (ou `yellow` / `red` / `blue` / `gray`) | Filtre d'équipe de l'arène | `valor` |
| `ex` | Arènes éligibles EX uniquement | `ex` |
| `gym:<id\|name>` | Arène précise (tirets bas ou guillemets pour les noms en plusieurs mots) | `gym:hilltop_gym` |
| `d:<n>` | Distance en mètres | `d:1000` |
| `location:<name>` | Distance depuis une position enregistrée (nécessite `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limite à certaines zones | `area:downtown` |
| `rsvp` | Première alerte, puis mises à jour quand les RSVP changent | `rsvp` |
| `rsvp_only` | Alerte uniquement tant qu'il y a des RSVP | `rsvp_only` |
| `no_rsvp` | Première alerte uniquement (par défaut) | `no_rsvp` |
| `template:<n>` | Modèle d'alerte | `template:2` |
| `clean` | Suppression automatique à la fin du raid | `clean` |
| `edit` | Un seul message, modifié sur place au fil des mises à jour du raid | `edit` |
| `everything` | Tous les niveaux | `everything` |
| `remove` | Supprime le suivi | `remove` |

Les anciennes formes sans deux-points (`level5`, `d1000`) fonctionnent toujours.

## Supprimer des règles { #removing-tracks }

=== "Discord"

    ```
    !raid remove mewtwo                 # Ne plus suivre les raids de Mewtwo (toutes formes)
    !raid remove pikachu costume:0      # Uniquement la règle Pikachu sans costume
    !raid remove level:5                # Ne plus suivre les raids de niveau 5
    !raid remove everything             # Supprimer tout le suivi des raids
    !raid remove id:12                  # Supprimer une règle de raid par ID (voir !tracked)
    !egg remove level:5                 # Ne plus suivre les œufs de niveau 5
    !egg remove everything              # Supprimer tout le suivi des œufs
    !untrack raid id:12                 # Équivaut à !raid remove id:12
    ```

=== "Telegram"

    ```
    /raid remove mewtwo
    /raid remove everything
    /egg remove everything
    ```

`form:` n'est **pas** accepté lors d'une suppression, qui porte sur toute l'espèce : `!raid remove giratina form:origin` est donc rejeté au lieu de supprimer toutes les règles Giratina. Pour supprimer la règle d'une seule forme, utilisez son ID affiché par `!tracked` (`!raid remove id:12`).

Une équipe, une attaque ou un autre filtre n'est pas non plus accepté lors d'une suppression : `!raid remove level:5 mystic` est refusé, pour ne pas supprimer par accident les règles de niveau 5 de toutes les équipes. `costume:` fonctionne à côté d'un Pokémon nommé, d'un niveau ou de `everything`. Un `!raid remove` ou `!egg remove` tout seul est refusé. Voir [Comment fonctionne la suppression](commands.md#how-removing-works).

!!! note
    Un simple `!untrack id:12` supprime une règle **Pokémon**. Pour les règles de raid et d'œuf, utilisez `!raid remove id:12` / `!egg remove id:12`, ou `!untrack raid id:12` / `!untrack egg id:12`.
