# Mettre des alertes en sourdine { #muting-alerts }

`!mute` fait taire les alertes d'une arène, d'un Pokémon, d'une zone, d'un PokéStop ou d'une station en particulier, ou toutes les alertes d'un coup, pendant une durée limitée. Contrairement à `!stop` (qui suspend tout) et à la suppression d'une règle de suivi, une sourdine est **temporaire** et **ciblée**.

!!! note "Les sourdines ne survivent pas à un redémarrage"
    `!mute` est toujours disponible : l'opérateur n'a rien à activer. Les sourdines sont gardées uniquement en mémoire et sont donc perdues si Poracle redémarre ; dans ce cas, relancez simplement la commande.

## Utilisation de base { #basic-usage }

=== "Discord"

    ```
    !mute pokemon pikachu                       # Faire taire les alertes Pikachu pendant 1 heure (par défaut)
    !mute pokemon pikachu duration:30m          # ...pendant 30 minutes
    !mute pokemon pikachu duration:2h           # ...pendant 2 heures
    !mute gym "Hilltop Gym"                     # Faire taire une arène pendant 1 heure
    !mute area downtown duration:3h             # Tout faire taire dans cette zone pendant 3 heures
    !mute everything duration:1h                # Faire taire TOUTES les alertes pendant 1 heure
    ```

=== "Telegram"

    ```
    /mute pokemon pikachu
    /mute pokemon pikachu duration:30m
    /mute gym "Hilltop Gym"
    /mute area downtown duration:3h
    /mute everything duration:1h
    ```

Si vous n'indiquez pas `duration:`, la sourdine dure 1 heure.

## Portées { #scopes }

Le premier argument détermine ce qu'il faut faire taire.

| Portée | Argument | Exemple |
|---|---|---|
| `everything` | aucun | `!mute everything duration:2h` |
| `id:<N>` | l'ID d'une règle de suivi (affiché par `!tracked`) | `!mute id:42` |
| `gym` | nom ou ID de l'arène | `!mute gym "Hilltop Gym"` |
| `pokemon` | nom ou numéro de Pokédex du Pokémon | `!mute pokemon pikachu` |
| `area` | une zone que vous avez le droit de sélectionner (comme dans `!area list`) | `!mute area downtown` |
| `pokestop` | ID hexadécimal du PokéStop | `!mute pokestop abc123def456` |
| `station` | ID de la station de Combats Max | `!mute station 789...` |

Il existe un raccourci pour le cas le plus courant : si le premier argument n'est pas un mot de portée connu, `!mute` considère que vous vouliez dire `pokemon` :

```
!mute pikachu              # équivaut à : !mute pokemon pikachu
!mute pikachu duration:2h  # équivaut à : !mute pokemon pikachu duration:2h
```

### Mettre une seule règle de suivi en sourdine { #muting-one-tracking-rule }

`!mute id:<N>` fait taire les alertes produites par une seule règle de suivi, sans toucher à vos autres règles pour le même Pokémon, la même arène ou la même zone. Les ID des règles sont affichés par `!tracked`.

Chaque type d'alerte a sa propre numérotation : `id:42` peut donc désigner à la fois une règle de raid et une règle de quête. Si un simple `!mute id:42` correspond à plusieurs de vos règles, il est refusé et le bot énumère les types ; utilisez alors `!raid mute id:42` ou `!mute raid id:42`. `!unmute` fonctionne de la même façon (5.4+).

En 5.4+, une règle garde son ID quand on la modifie. Relancer une commande de suivi avec de nouveaux filtres (`!track pikachu iv:90` puis `!track pikachu iv:90 d:500`) met à jour la règle existante : une règle en sourdine, un `id:N` que vous avez retenu et les boutons de sourdine et de désabonnement des alertes déjà envoyées continuent donc de la désigner. Dans les anciennes versions, une règle modifiée recevait un nouvel ID et une sourdine posée avant la modification cessait de fonctionner.

=== "Discord"

    ```
    !mute id:42                                 # Faire taire la règle 42 pendant 1 heure
    !mute id:42 duration:3h
    !mute raid id:17                            # Préciser à quel type de règle appartient l'ID
    ```

=== "Telegram"

    ```
    /mute id:42
    /mute raid id:17
    ```

## Syntaxe des durées { #duration-syntax }

La durée doit s'écrire `duration:<value>`. Un simple `2h` n'est pas compris.

| Forme | Signification |
|---|---|
| `90s` | secondes |
| `30m` | minutes |
| `2h` | heures |
| `1h30m` | unités combinées (toute durée au format Go) |
| `7d` | jours entiers uniquement : `d` ne peut pas être combiné à d'autres unités (`1d12h` est rejeté ; utilisez `36h`) |

L'unité est obligatoire : `duration:30` est rejeté. Si vous n'indiquez pas du tout `duration:`, la sourdine dure 1 heure.

## Alias par type { #per-type-aliases }

Les commandes de suivi (`!track`, `!raid`, `!egg`, `!quest`, `!invasion` / `!incident`, `!lure`, `!nest`, `!gym`, `!fort`, `!maxbattle`) acceptent `mute` / `unmute` comme premier argument. Ce qui suit est traité exactement comme avec `!mute` / `!unmute`, donc toutes les portées fonctionnent :

=== "Discord"

    ```
    !raid mute id:17 duration:2h                # équivaut à : !mute id:17 duration:2h
    !track mute id:45                           # équivaut à : !mute id:45
    !raid mute gym "Hilltop Gym"                # équivaut à : !mute gym "Hilltop Gym"
    !invasion mute pokestop abc123def456        # équivaut à : !mute pokestop abc123def456
    !maxbattle mute station 789...              # équivaut à : !mute station 789...
    !raid mute everything duration:1h           # équivaut à : !mute everything duration:1h
    !track mute pikachu                         # équivaut à : !mute pokemon pikachu
    !raid mute mewtwo                           # équivaut à : !mute pokemon mewtwo
    !gym mute "Hilltop Gym"                     # équivaut à : !mute gym "Hilltop Gym"
    !raid unmute gym "Hilltop Gym"              # équivaut à : !unmute gym "Hilltop Gym"
    ```

=== "Telegram"

    ```
    /raid mute id:17 duration:2h
    /track mute id:45
    /raid mute gym "Hilltop Gym"
    /track mute pikachu
    /gym mute "Hilltop Gym"
    ```

Le mot indiquant le type ne restreint pas la sourdine : `!raid mute gym "Hilltop Gym"` fait taire toutes les alertes de cette arène, pas seulement les raids. Sans mot de portée, `!gym mute <name>` met en sourdine une arène, tandis que `!fort mute`, `!track mute` et les autres types mettent en sourdine un Pokémon (le même raccourci que `!mute <pokemon>`).

!!! note "5.4+"
    Avant la 5.4, seuls `!<type> mute id:<N>`, `!track mute <pokemon>` et `!gym mute <gym>` fonctionnaient. Les autres portées placées après le type (`!raid mute gym …`, `!invasion mute pokestop …`) étaient lues comme un nom de Pokémon, et `!track mute id:N` ne mettait pas la règle en sourdine.

## Boutons de sourdine { #mute-buttons }

Certaines alertes peuvent aussi comporter un bouton **« Mute this gym (1h) »** (mettre cette arène en sourdine) ou similaire ; cliquer dessus a le même effet que lancer vous-même la commande `!mute` correspondante. Les boutons doivent être activés par l'opérateur : voir [Modèles d'alerte (DTS)](../configuration/dtsadvanced.md#interactive-buttons).

Les opérateurs peuvent aussi ajouter un bouton **Unsubscribe** (se désabonner), qui supprime définitivement la ou les règles de suivi à l'origine de l'alerte au lieu de les mettre en sourdine (5.4+ pour les alertes de Pokémon et de forts).

## Lever une sourdine avant son terme { #removing-a-mute-early }

=== "Discord"

    ```
    !unmute pokemon pikachu                     # Lever la sourdine de pikachu
    !unmute gym "Hilltop Gym"                   # Lever la sourdine d'une arène
    !unmute area downtown                       # Lever la sourdine d'une zone
    !unmute id:42                               # Lever la sourdine d'une règle
    !unmute everything                          # Lever toutes vos sourdines actives
    !unmute all                                 # Équivaut à 'everything'
    ```

=== "Telegram"

    ```
    /unmute pokemon pikachu
    /unmute everything
    ```

Les noms de zone sont reconnus sans tenir compte des majuscules : `!unmute area downtown` met donc fin à une sourdine posée avec `!mute area Downtown` (5.4+ ; les anciennes versions exigeaient le nom exact, avec les mêmes majuscules).

Les sourdines expirées disparaissent d'elles-mêmes ; `!unmute` ne sert qu'à en lever une avant son terme.

## Voir les sourdines actives { #viewing-active-mutes }

`!tracked` affiche vos sourdines actives avec vos règles de suivi, en indiquant le temps restant pour chacune.

=== "Discord"

    ```
    !tracked
    ```

=== "Telegram"

    ```
    /tracked
    ```

## Sourdine ou autre commande ? { #how-mute-differs-from-the-alternatives }

| Quand vous voulez... | Utilisez |
|---|---|
| Faire taire une espèce ou une arène pendant quelques heures | `!mute` |
| Tout suspendre sans limite de durée | `!stop` |
| Ne plus jamais recevoir une espèce | `!untrack <pokemon>` |
| Ne plus recevoir d'alertes d'un secteur qui ne vous intéresse plus | `!area remove <area>` |

## Commandes associées { #related-commands }

- [`!stop` / `!start`](commands.md#registration-status) : suspendre toutes les alertes sans limite de durée.
- [`!tracked`](commands.md#registration-status) : consulter les règles de suivi et les sourdines actives.
- [Modèles d'alerte (DTS) : boutons interactifs](../configuration/dtsadvanced.md#interactive-buttons) : les opérateurs peuvent ajouter aux alertes des boutons de sourdine en un clic.
