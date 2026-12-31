# Suivi PVP { #pvp-tracking }

Suivez les Pokémon selon leur classement dans les ligues PVP (joueur contre joueur). PoracleNG calcule les rangs PVP pour la Ligue Super, la Ligue Hyper et la Petite Coupe (Little League).

!!! tip "Syntaxe des filtres"
    Les filtres PVP s'écrivent sous la forme `key:value` : `great:5`, `ultra:1-10`, `greatcp:1400`. Une valeur seule avec deux-points (`great:5`) signifie « rang 5 ou mieux » ; préférez les plages (`great:1-5`) si vous voulez des limites explicites. Voir [Suivi des Pokémon : syntaxe des filtres](pokemon.md#filter-syntax) pour toutes les conventions.

## Comment fonctionnent les rangs PVP { #how-pvp-ranks-work }

Les rangs PVP sont calculés à partir du produit des stats du Pokémon (ATQ × DÉF × PV) à la limite de PC de la ligue. Le rang 1 est la meilleure répartition d'IV possible pour cette ligue. **Plus le rang est petit, mieux c'est.**

## Suivi PVP de base { #basic-pvp-tracking }

Suivez des Pokémon selon leur rang PVP dans une ligue précise :

=== "Discord"

    ```
    !track pikachu great:5              # Ligue Super, rangs 1 à 5
    !track pikachu ultra:10             # Ligue Hyper, rangs 1 à 10
    !track pikachu little:5             # Petite Coupe, rangs 1 à 5
    ```

=== "Telegram"

    ```
    /track pikachu great:5
    /track pikachu ultra:10
    /track pikachu little:5
    ```

### Suivre une plage de rangs { #track-a-range-of-ranks }

=== "Discord"

    ```
    !track pikachu great:1-5            # Ligue Super, rangs 1 à 5
    !track pikachu ultra:1-3            # Ligue Hyper, top 3
    ```

=== "Telegram"

    ```
    /track pikachu great:1-5
    ```

### Limiter le meilleur rang { #best-rank-bound }

`great:5` correspond aux rangs 1 à 5. Pour fixer seulement le *meilleur* rang qui vous intéresse (par exemple pour ignorer les tout premiers rangs que vous avez déjà), utilisez `greathigh:` / `ultrahigh:` / `littlehigh:` :

=== "Discord"

    ```
    !track pikachu greathigh:3 great:20  # Ligue Super, rangs 3 à 20
    ```

=== "Telegram"

    ```
    /track pikachu greathigh:3 great:20
    ```

### Suivre avec des PC minimum { #track-with-minimum-cp }

Exigez que le Pokémon ait un minimum de PC pour cette ligue :

=== "Discord"

    ```
    !track pikachu great:5 greatcp:1400  # Ligue Super, rang 5 ou mieux, PC >= 1400
    !track pikachu ultra:10 ultracp:2350 # Ligue Hyper, rang 10 ou mieux, PC >= 2350
    ```

=== "Telegram"

    ```
    /track pikachu great:5 greatcp:1400
    ```

### Tout suivre selon le rang PVP { #track-everything-by-pvp-rank }

=== "Discord"

    ```
    !track everything great:1           # Tous les Pokémon de rang 1 en Ligue Super
    !track everything ultra:5           # Tous les Pokémon du top 5 en Ligue Hyper
    ```

=== "Telegram"

    ```
    /track everything great:1
    /track everything ultra:5
    ```

### Combiner plusieurs ligues { #combine-multiple-leagues }

Vous pouvez combiner plusieurs ligues dans une même commande (il suffit que l'une d'elles corresponde) :

=== "Discord"

    ```
    !track pikachu great:1-10 ultra:1-10
    ```

=== "Telegram"

    ```
    /track pikachu great:1-10 ultra:1-10
    ```

### PVP avec niveau maximum { #pvp-with-level-cap }

Précisez le niveau maximum à utiliser pour les calculs PVP :

=== "Discord"

    ```
    !track pikachu great:5 cap:50       # Ligue Super, rang 5 au niveau maximum 50
    !track pikachu great:5 cap:51       # Au niveau maximum 51 (meilleur copain)
    ```

=== "Telegram"

    ```
    /track pikachu great:5 cap:50
    ```

!!! note
    Les niveaux maximum disponibles dépendent de la configuration de votre admin (`[pvp] level_caps`). Utilisez `cap:0` pour accepter n'importe quel niveau maximum configuré. Si vous demandez un niveau maximum non configuré, la commande est rejetée avec la liste des valeurs valides.

## Rangs des Méga-Évolutions { #mega-evolution-ranks }

Les rangs PVP peuvent être calculés pour la Méga-Évolution d'un Pokémon aussi bien que pour sa forme de base. Ajoutez `mega` à une règle PVP pour vous baser sur le rang de la Méga-Évolution :

=== "Discord"

    ```
    !track charmander+ great:10 mega     # Rang pour toute Méga-Évolution (Méga X ou Méga Y)
    !track charizard ultra:5 mega:x      # Rang pour Méga-Dracaufeu X uniquement
    !track charizard ultra:5 mega:y      # Rang pour Méga-Dracaufeu Y uniquement
    ```

=== "Telegram"

    ```
    /track charmander+ great:10 mega
    /track charizard ultra:5 mega:x
    ```

| Règle | Correspond à |
|------|---------|
| sans `mega` | Rangs de la forme de base uniquement, sauf si votre admin a activé `[pvp] include_mega_evolution`, auquel cas les rangs des Méga-Évolutions comptent aussi |
| `mega` | Rangs des Méga-Évolutions / évolutions temporaires uniquement (toutes variantes) |
| `mega:x` / `mega:y` | Uniquement cette variante de Méga-Évolution |

Les mots-clés `mega` l'emportent toujours sur le réglage par défaut `include_mega_evolution` du serveur.

!!! note
    `mega` n'a d'effet qu'avec un filtre de ligue (`great:`, `ultra:`, `little:` …) ; il est ignoré dans une règle sans PVP. Si vous demandez `mega:x` / `mega:y` pour une espèce qui n'a pas cette Méga-Évolution, la règle est quand même enregistrée, mais la réponse vous avertit qu'elle ne pourra jamais se déclencher.

## Limites du serveur { #server-limits }

Les réglages `[pvp]` de votre admin limitent ce que vous pouvez suivre :

- **Plus mauvais rang** : le rang demandé est plafonné à `filter_max_rank` (10 dans la configuration d'exemple). Avec ce réglage, `great:100` est enregistré comme `great:10`.
- **PC minimum** : les règles de ligue reçoivent des PC minimum au moins égaux à `filter_great_min_cp` / `filter_ultra_min_cp` / `filter_little_min_cp` (1400 / 2350 / 450 dans la configuration d'exemple), même si vous indiquez un `greatcp:` etc. plus bas.
- **Autorisation** : votre admin peut réserver le suivi PVP à certains utilisateurs ou rôles.

## Combiner le PVP avec d'autres filtres { #combining-pvp-with-other-filters }

Le suivi PVP peut se combiner avec les autres options de suivi des Pokémon :

=== "Discord"

    ```
    !track pikachu great:5 d:500        # Ligue Super, rang 5, à moins de 500 m
    !track pikachu great:5 clean        # Avec suppression automatique
    !track pikachu great:5 template:2   # Avec un modèle précis
    ```

=== "Telegram"

    ```
    /track pikachu great:5 d:500
    ```

## Options PVP { #pvp-options }

| Option | Description | Exemple |
|--------|-------------|---------|
| `great:<n>` ou `great:<low>-<high>` | Rang en Ligue Super (1500 PC) | `great:5`, `great:1-5` |
| `ultra:<n>` ou `ultra:<low>-<high>` | Rang en Ligue Hyper (2500 PC) | `ultra:10`, `ultra:1-10` |
| `little:<n>` ou `little:<low>-<high>` | Rang en Petite Coupe (500 PC) | `little:5`, `little:1-5` |
| `greathigh:<n>`, `ultrahigh:<n>`, `littlehigh:<n>` | Meilleur rang accepté | `greathigh:3` |
| `greatcp:<n>` | PC minimum pour la Ligue Super | `greatcp:1400` |
| `ultracp:<n>` | PC minimum pour la Ligue Hyper | `ultracp:2350` |
| `littlecp:<n>` | PC minimum pour la Petite Coupe | `littlecp:450` |
| `cap:<n>` | Niveau maximum pour le PVP | `cap:50`, `cap:51` |
| `mega` | Se base sur les rangs des Méga-Évolutions (toutes variantes) | `mega` |
| `mega:x`, `mega:y` | Se base sur les rangs d'une variante précise de Méga-Évolution | `mega:x` |

Les anciennes formes sans deux-points (`great5`, `greatcp1400`, `cap50`) fonctionnent toujours.

## À quoi ressemblent les alertes { #how-alerts-look }

Quand un Pokémon correspond à votre suivi PVP, l'alerte indique :

- Le rang PVP dans la ligue concernée
- Les PC à la limite de la ligue
- Le pourcentage du produit des stats
- Si le Pokémon peut évoluer en un Pokémon bien classé en PVP, cette information figure aussi dans l'alerte (si votre admin a activé le suivi direct des évolutions)
