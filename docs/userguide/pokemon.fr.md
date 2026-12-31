# Suivi des Pokémon { #pokemon-tracking }

Suivez les Pokémon qui apparaissent dans la nature grâce à des filtres personnalisables : IV, niveau, PC, rang PVP, rareté et plus encore.

## Syntaxe des filtres { #filter-syntax }

Tous les filtres s'écrivent sous la forme `key:value`, par exemple `iv:90`, `cp:2000-3000`, `d:500`. Les **plages** s'écrivent `low-high` (par exemple `iv:90-100`, `level:25-35`) : c'est la façon recommandée de fixer à la fois un minimum et un maximum.

Un simple minimum avec deux-points (`iv:99` pour « au moins 99 % d'IV ») est tout à fait valable et courant ; la plage sert simplement quand vous voulez aussi une limite haute. Préférez toujours `iv:90-100` à `miniv:90 maxiv:100` : la plage est plus lisible et plus facile à modifier.

!!! note "Les anciennes formes fonctionnent toujours"
    L'ancienne syntaxe (`iv90`, `cp2000`, `d500`, `maxiv50`) est toujours acceptée, mais la documentation et les exemples utilisent partout les deux-points et les plages. Si vous écrivez des scripts, préférez désormais la forme avec deux-points.

## Utilisation de base { #basic-usage }

=== "Discord"

    ```
    !track <pokemon_name> [options...]
    ```

=== "Telegram"

    ```
    /track <pokemon_name> [options...]
    ```

## Exemples { #examples }

### Suivre un Pokémon précis { #track-a-specific-pokemon }

=== "Discord"

    ```
    !track pikachu
    !track 25
    ```

=== "Telegram"

    ```
    /track pikachu
    /track 25
    ```

Vous pouvez utiliser le nom du Pokémon ou son numéro de Pokédex.

### Suivre avec un filtre d'IV { #track-with-iv-filter }

=== "Discord"

    ```
    !track pikachu iv:90          # 90 % d'IV ou plus
    !track pikachu iv:90-100      # IV entre 90 % et 100 %
    !track gible iv:0             # 0 % d'IV (nundo)
    ```

=== "Telegram"

    ```
    /track pikachu iv:90
    /track pikachu iv:90-100
    /track gible iv:0
    ```

### Suivre selon le niveau et les PC { #track-by-level-and-cp }

=== "Discord"

    ```
    !track pikachu level:35              # Niveau 35 et plus
    !track pikachu level:30-35           # Niveau 30 à 35
    !track pikachu cp:2000               # 2000 PC et plus
    !track pikachu cp:2000-3000          # Entre 2000 et 3000 PC
    ```

=== "Telegram"

    ```
    /track pikachu level:35
    /track pikachu level:30-35
    /track pikachu cp:2000
    ```

### Suivre selon les stats individuelles { #track-by-individual-stats }

=== "Discord"

    ```
    !track pikachu atk:15                       # Attaque 15
    !track pikachu atk:15 def:15 sta:15         # IV parfaits (stats précisées)
    !track pikachu atk:0 def:0 sta:0            # Nundo (toutes les stats à 0)
    !track pikachu atk:13-15 def:13-15 sta:13-15 # Plages presque parfaites
    ```

=== "Telegram"

    ```
    /track pikachu atk:15
    /track pikachu atk:15 def:15 sta:15
    ```

### Suivre selon la distance { #track-by-distance }

=== "Discord"

    ```
    !track pikachu iv:100 d:500          # À moins de 500 m de votre position par défaut
    !track pikachu iv:90 d:2000          # À moins de 2 km
    !track pikachu iv:100 d:500 location:Work  # À moins de 500 m de votre position enregistrée "Work"
    ```

=== "Telegram"

    ```
    /track pikachu iv:100 d:500
    /track pikachu iv:90 d:2000
    ```

!!! note
    Le suivi par distance nécessite une position définie avec `!location`. Voir [Zones et positions](areas.md) pour les positions par défaut et enregistrées, ainsi que les exceptions par règle.

### Suivre dans certaines zones { #track-in-specific-areas }

=== "Discord"

    ```
    !track pikachu iv:100 area:downtown          # Limité à une zone
    !track pikachu iv:100 area:downtown,uptown   # Ou à plusieurs
    ```

=== "Telegram"

    ```
    /track pikachu iv:100 area:downtown,uptown
    ```

`area:` et `d:` s'excluent mutuellement : voir [Exceptions par règle](areas.md#per-rule-overrides).

### Tout suivre { #track-everything }

=== "Discord"

    ```
    !track everything iv:100             # Tous les Pokémon à 100 % d'IV
    !track everything iv:0               # Tous les nundos
    !track everything level:35           # Tous les Pokémon de niveau 35 et plus
    ```

=== "Telegram"

    ```
    /track everything iv:100
    /track everything iv:0
    /track everything level:35
    ```

!!! warning
    `!track everything` sans filtre est interdit aux utilisateurs qui ne sont pas admins, pour éviter les avalanches d'alertes.

    Le bot vérifie qu'un filtre restreint réellement la sélection : IV, PC, niveau, ATQ/DÉF/PV, ligue PVP, type, génération, sexe, distance, temps restant ou `costume:` comptent tous. En revanche, ceux-ci ne suffisent **pas** à eux seuls :

    - `form:`, `template:`, `clean` / `edit`
    - `size:m` / `rarity:common` (ou une plage qui les inclut encore) : ces catégories couvrent la plupart des apparitions. Un filtre de taille ou de rareté qui *exclut* la catégorie commune (par exemple `size:xxl`, `rarity:3-5`) compte bien.

### Suivre selon le type { #track-by-type }

Les noms de type restreignent `everything` ou une liste de Pokémon nommés ; ils ne permettent **pas** à eux seuls de sélectionner des Pokémon. `!track dragon iv:90` (sans Pokémon ni `everything`) ne correspond à rien et renvoie une erreur.

=== "Discord"

    ```
    !track everything dragon iv:90             # Tous les Pokémon Dragon à 90 % d'IV ou plus
    !track everything water fire iv:100        # Tous les Pokémon Eau et Feu à 100 % d'IV
    !track dratini+ charmander+ dragon iv:90   # Uniquement les types Dragon de ces lignées
    ```

=== "Telegram"

    ```
    /track everything dragon iv:90
    /track everything water fire iv:100
    ```

Utiliser un type (ou `gen:`) avec `everything` enregistre une règle par espèce correspondante plutôt qu'une seule règle globale.

### Suivre selon la génération { #track-by-generation }

Comme les types, `gen:` restreint `everything` (ou une liste de Pokémon nommés) ; il ne sélectionne rien à lui seul.

=== "Discord"

    ```
    !track everything gen:1 iv:100       # Tous les Pokémon de la gen 1 à 100 % d'IV
    !track everything gen:4 iv:90        # Tous ceux de la gen 4 à 90 % ou plus
    ```

=== "Telegram"

    ```
    /track everything gen:1 iv:100
    ```

### Suivre selon la forme { #track-by-form }

=== "Discord"

    ```
    !track pikachu form:libre            # Forme précise
    !track castform form:sunny
    !track vulpix form:alolan
    ```

=== "Telegram"

    ```
    /track pikachu form:libre
    ```

`form:` fonctionne aussi avec `everything` : `!track everything form:alola iv:90` crée une règle pour chaque espèce ayant une forme d'Alola. Les noms de forme en plusieurs mots peuvent s'écrire avec des espaces ou des tirets bas. Utilisez `!info <pokemon>` (ou `!info <pokemon> forms` pour la liste complète) pour voir les noms de forme ; les formes vues récemment apparaissent en premier. Un nom de forme inconnu est rejeté au lieu d'être ignoré en silence.

### Suivre selon le costume { #track-by-costume }

=== "Discord"

    ```
    !track pikachu costume:holiday_2016  # Uniquement ce costume
    !track pikachu costume:5             # Costume par ID
    !track pikachu costume:0             # Uniquement les Pokémon SANS costume
    !track everything costume:5 iv:90    # Toute espèce portant le costume 5
    ```

=== "Telegram"

    ```
    /track pikachu costume:holiday_2016
    /track pikachu costume:0
    ```

Sans `costume:`, une règle accepte n'importe quel costume (ou aucun). `costume:0` signifie « sans costume ». Utilisez `!info costumes` pour la liste complète des ID et des noms, ou `!info <pokemon> costumes` pour les costumes vus récemment sur cette espèce. Un nom de costume inconnu est rejeté.

### Suivre selon la rareté { #track-by-rarity }

=== "Discord"

    ```
    !track everything rarity:4           # Pokémon très rares
    !track everything rarity:5           # Pokémon ultra-rares
    !track everything rarity:3-5         # De rare à ultra-rare
    ```

=== "Telegram"

    ```
    /track everything rarity:4
    ```

Niveaux de rareté : 1 `common`, 2 `uncommon`, 3 `rare`, 4 `very-rare`, 5 `ultra-rare`, 6 `unseen`. La rareté est calculée à partir de ce que le scanner de votre serveur a vu récemment ; utilisez `!info rarity` pour voir quelles espèces se trouvent dans chaque niveau.

!!! note "Valeur seule = correspondance exacte"
    Une valeur seule de rareté ou de taille est une correspondance **exacte** : `rarity:4` signifie uniquement Très rare, et *non* « Très rare ou plus rare ». Utilisez une plage (`rarity:4-5`) ou `maxrarity:` pour couvrir plusieurs niveaux.

Les noms fonctionnent aussi bien que les nombres : `rarity:rare`, `rarity:very-rare`, `rarity:uncommon-rare`, `rarity:common-very-rare`, `rarity:ultra-rare-unseen`, `maxrarity:very-rare`. `very_rare` / `ultra_rare` (avec un tiret bas) fonctionnent également.

Le niveau 6 (`unseen`) regroupe les espèces que le scanner n'a pas vues du tout pendant la période de calcul de la rareté. Il n'entre en jeu qu'une fois que le serveur a collecté assez d'observations pour établir les niveaux ; d'ici là, aucune espèce n'a de niveau et les règles avec un filtre de rareté ne se déclenchent pas. Comme une espèce jamais observée appartient désormais au niveau 6, une plage allant jusqu'à 6 (`rarity:5-6`, `rarity:rare-unseen`) se déclenche aussi dès la première apparition d'une espèce, et ces alertes affichent la rareté « Non Vu ». `!info rarity` ne liste que les espèces déjà vues.

!!! note "5.4+"
    Avant la 5.4, `rarity:very-rare` et `rarity:ultra-rare` n'étaient pas reconnus (le trait d'union était lu comme un séparateur de plage) : seuls `maxrarity:` ou la seconde moitié d'une plage les acceptaient. Le niveau 6 n'était jamais attribué, donc `rarity:6` ne correspondait à rien.

### Suivre selon la taille { #track-by-size }

=== "Discord"

    ```
    !track pikachu size:xxs              # XXS uniquement
    !track pikachu size:xxl              # XXL uniquement
    !track pikachu size:xl-xxl           # XL ou XXL
    !track everything size:5 iv:90       # Tout Pokémon XXL à 90 % d'IV ou plus
    ```

=== "Telegram"

    ```
    /track pikachu size:xxs
    /track pikachu size:xl-xxl
    ```

Tailles : 1 `xxs`, 2 `xs`, 3 `m`, 4 `xl`, 5 `xxl`. Comme pour la rareté, une valeur seule est une correspondance exacte.

!!! note "Filtres de poids supprimés"
    `weight:` / `maxweight:` ne sont plus acceptés : le poids fourni par le scanner n'est pas fiable (il est réinitialisé dès que l'apparence du Pokémon change). Les règles existantes qui avaient déjà un filtre de poids le conservent.

### Suivre les évolutions { #track-evolutions }

Ajoutez `+` au nom d'un Pokémon pour inclure toute sa lignée évolutive :

=== "Discord"

    ```
    !track eevee+ iv:100                 # Évoli et toutes ses évolutions
    !track bulbasaur+ iv:90              # Bulbizarre, Herbizarre, Florizarre
    ```

=== "Telegram"

    ```
    /track eevee+ iv:100
    ```

### Suivre avec un filtre de sexe { #track-with-gender-filter }

=== "Discord"

    ```
    !track pikachu female iv:100         # Femelles uniquement
    !track pikachu male iv:90            # Mâles uniquement
    ```

=== "Telegram"

    ```
    /track pikachu female iv:100
    ```

### Suivre les rangs PVP { #track-pvp-ranks }

Voir [Suivi PVP](pvp.md) pour toutes les possibilités PVP.

=== "Discord"

    ```
    !track pikachu great:1-5             # Ligue Super, rangs 1 à 5
    !track pikachu ultra:1-10            # Ligue Hyper, rangs 1 à 10
    !track pikachu little:1-5            # Petite Coupe, rangs 1 à 5
    ```

=== "Telegram"

    ```
    /track pikachu great:1-5
    ```

### Mentionner quelqu'un dans l'alerte { #ping-someone-with-the-alert }

Sur Discord, si vous @mentionnez un utilisateur ou un rôle dans une commande `!track`, la mention est enregistrée avec la règle. Quand la règle se déclenche, la mention est ajoutée à l'alerte et la personne ou le rôle est réellement notifié : pratique dans les salons partagés.

```
!track dratini iv:100 @Rare-Hunters
```

### Chromatiques (shiny) { #shiny }

`!track` n'a pas de filtre pour les chromatiques. En 5.4+, `!track pikachu shiny` est rejeté avec « Unrecognized: shiny » ; les anciennes versions acceptaient `shiny` mais l'ignoraient et suivaient tous les Pikachu. (`!quest`, lui, accepte `shiny` : voir [Suivi des quêtes](quests.md#shiny-eligible-quests).)

### Les options clean et edit { #clean-and-edit }

`clean` supprime l'alerte quand le Pokémon disparaît. `edit` détermine ce qui se passe quand le scanner envoie une mise à jour pour un Pokémon qui a déjà fait l'objet d'une alerte (par exemple des IV qui arrivent après une première observation sans IV, ou un changement de boost météo) :

| `edit` dans la règle | Ce que vous recevez lors d'une mise à jour |
|-----------------|---------------------------|
| Non | Une nouvelle alerte, publiée en **réponse** à l'originale |
| Oui | L'alerte d'origine est **modifiée sur place** |

Si le Pokémon change au point de **ne plus correspondre** à votre règle (par exemple un Métamorph qui se révèle, un changement de forme ou de sexe, ou un changement de météo qui fait perdre le boost), vous recevez un message de suivi `monsterChanged`, là encore sous forme de réponse, ou de modification sur place avec `edit`. Vous savez ainsi que l'alerte d'origine n'est plus exacte. Votre admin peut désactiver ce suivi des changements (`pokemon_change_tracking`), auquel cas les mises à jour arrivent comme de nouvelles alertes ordinaires.

=== "Discord"

    ```
    !track dratini iv:90 edit
    !track dratini iv:90 clean edit
    ```

=== "Telegram"

    ```
    /track dratini iv:90 edit
    ```

!!! note "5.4+"
    En 5.2.x, `edit` est accepté dans `!track`, mais les alertes Pokémon ne sont pas modifiées. À partir de la 5.4, la modification n'a lieu que si l'alerte d'origine est récente (5 minutes par défaut, `pokemon_edit_window_mins`) ; les alertes plus anciennes reçoivent une réponse à la place, afin que la mise à jour ne se perde pas loin dans l'historique d'un salon actif. Les admins peuvent aussi activer la modification par défaut pour un type d'alerte (`[tracking] default_edit`) ; `!tracked` indique alors que ces règles modifient l'alerte, même sans le mot-clé `edit`.

## Toutes les options { #all-options }

| Option | Description | Exemple |
|--------|-------------|---------|
| `iv:<n>` | Pourcentage d'IV minimum | `iv:90` |
| `iv:<low>-<high>` | Plage d'IV (préférable à min/max) | `iv:90-100` |
| `cp:<n>` | PC minimum | `cp:2000` |
| `cp:<low>-<high>` | Plage de PC | `cp:2000-3000` |
| `level:<n>` | Niveau minimum du Pokémon | `level:35` |
| `level:<low>-<high>` | Plage de niveaux du Pokémon | `level:30-35` |
| `miniv:<n>`, `maxiv:<n>` | Limite d'IV d'un seul côté | `maxiv:0` |
| `mincp:<n>`, `maxcp:<n>` | Limite de PC d'un seul côté | `maxcp:1500` |
| `maxlevel:<n>` | Niveau maximum | `maxlevel:30` |
| `atk:<n>`, `def:<n>`, `sta:<n>` | IV individuel minimum (0-15) | `atk:15` |
| `atk:<low>-<high>` etc. | Plage d'IV individuel | `atk:13-15` |
| `maxatk:<n>`, `maxdef:<n>`, `maxsta:<n>` | IV individuel maximum | `maxatk:0` |
| `d:<n>` | Distance en mètres depuis votre position | `d:500` |
| `location:<name>` | Distance depuis une position enregistrée (nécessite `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limite à certaines zones | `area:downtown` |
| `t:<n>` | Temps restant minimum (en secondes) | `t:300` |
| `form:<name>` | Nom d'une forme précise | `form:alolan` |
| `costume:<name\|id>` | Costume précis (`0` = sans costume) | `costume:0` |
| `<type>` | Restreint `everything` ou les Pokémon nommés selon le type | `dragon` |
| `gen:<n>` | Restreint `everything` ou les Pokémon nommés selon la génération | `gen:1` |
| `rarity:<n>` ou `rarity:<low>-<high>` | Niveau de rareté (1-6) ; valeur seule = exacte | `rarity:3-5` |
| `maxrarity:<n\|name>` | Niveau de rareté maximum | `maxrarity:ultra-rare` |
| `size:<n>` ou `size:<low>-<high>` | Taille (1-5 ou `xxs`..`xxl`) ; valeur seule = exacte | `size:xxl` |
| `maxsize:<n\|name>` | Taille maximum | `maxsize:xs` |
| `great:<n>`, `ultra:<n>`, `little:<n>` | Rang PVP dans la ligue (valeur seule ou plage) | `great:1-10` |
| `greathigh:<n>`, `ultrahigh:<n>`, `littlehigh:<n>` | Meilleur rang PVP accepté (le plus petit) | `greathigh:3` |
| `greatcp:<n>`, `ultracp:<n>`, `littlecp:<n>` | PC minimum pour la ligue | `greatcp:1400` |
| `cap:<n>` | Niveau maximum pour le PVP | `cap:50` |
| `mega`, `mega:x`, `mega:y` | Rang PVP en tant que Méga-Évolution (avec un filtre de ligue) | `mega:x` |
| `male` / `female` / `genderless` | Filtre de sexe | `male` |
| `template:<n>` | Modèle d'alerte (voir `!info templates`) | `template:2` |
| `clean` | Supprime automatiquement les alertes expirées | `clean` |
| `edit` | Modifie l'alerte d'origine lors des mises à jour au lieu d'y répondre (5.4+) | `edit` |
| `@mention` | Discord : mentionne cet utilisateur ou ce rôle dans l'alerte | `@Hunters` |
| `everything` | Tous les Pokémon | `everything` |
| `individually` | Crée une règle distincte par Pokémon | `individually` |

Les anciennes formes sans deux-points (`iv90`, `cp2000`, `d500`, `maxiv50`) sont toujours acceptées, mais les deux-points et les plages sont recommandés.

Les rangs PVP sont limités par la configuration de votre admin : le plus mauvais rang que vous pouvez demander est plafonné à `[pvp] filter_max_rank`, et les PC minimum de la ligue sont relevés au moins à `filter_great_min_cp` / `filter_ultra_min_cp` / `filter_little_min_cp`. Voir [Suivi PVP](pvp.md).

## Supprimer des règles { #removing-tracks }

=== "Discord"

    ```
    !untrack pikachu                     # Supprimer toutes les règles pikachu (toutes formes et ligues)
    !untrack pikachu costume:5           # Uniquement les règles pikachu pour le costume 5
    !untrack gen:1                       # Toutes les règles visant une espèce de la gen 1
    !untrack dragon                      # Toutes les règles visant une espèce de type Dragon
    !untrack everything                  # Supprimer tout le suivi des Pokémon
    !untrack id:45                       # Supprimer une règle précise par UID (voir !tracked)
    !track remove pikachu                # Équivaut à !untrack pikachu
    ```

=== "Telegram"

    ```
    /untrack pikachu
    /untrack everything
    /untrack id:45
    ```

`form:` n'est pas accepté lors d'une suppression : `!untrack <pokemon>` supprime toutes les formes ; utilisez `id:` pour supprimer une seule règle. En 5.4+, une règle garde son ID quand vous la modifiez (en relançant `!track` pour le même Pokémon avec d'autres filtres) : un ID noté auparavant, une [mise en sourdine de règle](mute.md#muting-one-tracking-rule) et les boutons des alertes continuent donc de fonctionner après la modification. `!untrack gen:N` et `!untrack <type>` suppriment uniquement les règles visant des espèces individuelles ; ils ne touchent pas à une règle globale `everything`. `costume:` doit être accompagné d'un Pokémon, d'une génération, d'un type ou de `everything`. Voir [Comment fonctionne la suppression](commands.md#how-removing-works).

### Supprimer d'autres types d'alertes { #removing-other-alert-types }

Si le premier mot après `!untrack` est un autre type d'alerte, la demande de suppression est transmise à la commande de ce type :

```
!untrack raid id:12                  # Équivaut à !raid remove id:12
!untrack quest everything            # Équivaut à !quest remove everything
```

Types reconnus : `raid`, `egg`, `quest`, `invasion`, `incident`, `lure`, `nest`, `gym`, `fort`, `maxbattle`.

## Voir vos suivis { #viewing-your-tracks }

=== "Discord"

    ```
    !tracked
    ```

=== "Telegram"

    ```
    /tracked
    ```
