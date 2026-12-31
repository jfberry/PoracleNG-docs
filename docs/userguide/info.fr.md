# Infos et recherches { #info-lookups }

`!info` permet de consulter les Pokémon, les objets et l'état actuel du jeu. Aucun suivi n'est nécessaire : ce sont de simples consultations que vous pouvez lancer à tout moment pour préparer vos règles de suivi.

## Détails d'un Pokémon { #pokemon-details }

=== "Discord"

    ```
    !info pikachu                       # Par nom
    !info 25                            # ...ou par numéro de Pokédex
    !info vulpix form:alola             # Une forme précise
    !info pikachu forms                 # Liste complète des formes
    !info pikachu costumes              # Costumes de pikachu vus récemment
    ```

=== "Telegram"

    ```
    /info pikachu
    /info 25
    /info vulpix form:alola
    /info pikachu forms
    ```

Affiche les stats de base, la génération, les types (avec le boost météo, les forces et les faiblesses), la chaîne d'évolution et les PC à 100 % d'IV aux niveaux 15, 20, 25, 40, 50 et 51. Si votre serveur dispose des données, vous verrez aussi le taux de chromatiques observé et ces sections :

| Section | Contenu |
|---------|---------------|
| Formes vues récemment | Formes de cette espèce vues dans les apparitions récentes |
| Formes de raid vues récemment | Formes vues récemment comme boss de raid |
| Costumes vus récemment | Costumes vus récemment dans la nature |
| Costumes de raid vus récemment | Costumes vus récemment sur des boss de raid |
| Formes disponibles | Toutes les formes présentes dans les données du jeu (les 10 premières ; utilisez `!info <pokemon> forms` pour toutes les voir) |

Chaque entrée est affichée sous une forme prête à coller dans une commande de suivi, par exemple `vulpix form:alola` ou `pikachu costume:holiday_2016` : vous pouvez la copier telle quelle dans `!track` ou `!raid`.

Si votre langue n'est pas l'anglais, le préfixe de forme traduit fonctionne dans `!info <pokemon> form:…` aussi bien que `form:` (par exemple `forme:` en français) en 5.4+.

`!info <pokemon> forms` affiche en entier la liste des formes récentes et celle de toutes les formes ; `!info <pokemon> costumes` affiche tous les costumes vus récemment sur cette espèce (nature et raids confondus).

## Costumes { #costumes }

=== "Discord"

    ```
    !info costumes                      # Tous les costumes connus : id — nom
    ```

=== "Telegram"

    ```
    /info costumes
    ```

Utilisez l'ID ou le nom avec `costume:`, par exemple `!track pikachu costume:5`. Le costume `0` (sans costume) n'est pas listé mais peut s'utiliser sous la forme `costume:0`.

## Attaques { #moves }

=== "Discord"

    ```
    !info moves                         # Lister toutes les attaques et leur ID
    ```

=== "Telegram"

    ```
    /info moves
    ```

Pratique pour trouver la bonne valeur de `move:` pour un suivi, par exemple `!raid mewtwo move:psystrike`.

## Objets { #items }

=== "Discord"

    ```
    !info items                         # Lister tous les objets que le bot reconnaît
    ```

=== "Telegram"

    ```
    /info items
    ```

La liste affichée donne le **nom exact à utiliser** dans `!quest <item>` (en remplaçant les espaces par des tirets bas : `golden_razz_berry`, `silver_pinap_berry`).

## Météo actuelle { #current-weather }

=== "Discord"

    ```
    !info weather                       # Météo à votre position
    !info weather 51.50,-0.12           # Météo à des coordonnées précises
    ```

=== "Telegram"

    ```
    /info weather
    /info weather 51.50,-0.12
    ```

Affiche la météo actuelle du jeu dans la cellule météo S2 de votre `!location` (ou des coordonnées indiquées), les types qu'elle booste et, si elles sont disponibles, les prévisions pour l'heure suivante.

## Modèles disponibles { #available-templates }

=== "Discord"

    ```
    !info templates                     # Numéros des modèles DTS chargés sur ce serveur
    ```

=== "Telegram"

    ```
    /info templates
    ```

La liste vous indique les valeurs de `template:N` utilisables dans vos règles de suivi. Par exemple, si `!info templates` affiche `1, 2, dark`, alors `!track pikachu template:dark` est valide.

## Niveaux de rareté { #rarity-tiers }

=== "Discord"

    ```
    !info rarity                        # Répartition par niveau : de commun à ultra-rare
    ```

=== "Telegram"

    ```
    /info rarity
    ```

Indique quelles espèces se trouvent dans chaque niveau de rareté. À combiner avec les filtres `rarity:`, par exemple `!track everything rarity:4-5` pour suivre tout ce qui est Très rare ou Ultra-rare.

## Taux de chromatiques (shiny) { #shiny-rates }

=== "Discord"

    ```
    !info shiny                         # Taux de chromatiques observés par espèce
    ```

=== "Telegram"

    ```
    /info shiny
    ```

Ces taux reposent sur un échantillon propre au serveur : ils reflètent ce que le scanner de *votre* serveur a observé, et non les taux de base du jeu.

## Recherches pour les admins { #admin-lookups }

Les admins disposent aussi de :

| Commande | Description |
|---------|-------------|
| `!info dts` | Récapitulatif des modèles DTS chargés, par type et par plateforme |
| `!info translate <word>` | Déboguer une traduction : recherche d'un mot par clé, dans les deux sens |

`!info poracle` et `!info config` sont devenus `!poracle-admin status` et `!poracle-admin config` ; les anciennes formes se contentent d'afficher un renvoi vers la nouvelle commande.

## Pages associées { #related }

- [Suivi des Pokémon](pokemon.md) : `!track` utilise tout ce que `!info` affiche.
- [Quêtes](quests.md) : `!info items` est la liste de référence des noms à utiliser dans `!quest <item>`.
- [`!tracked`](commands.md#registration-status) : consultez vos règles de suivi actives.
