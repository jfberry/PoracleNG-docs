# Guide de l'utilisateur { #user-guide }

Bienvenue dans le guide de l'utilisateur de PoracleNG. Cette section explique comment configurer et utiliser le suivi en tant que joueur.

## Premiers pas { #getting-started }

1. **[Inscrivez-vous](registration.md)** : inscrivez-vous auprès du bot sur Discord ou Telegram
2. **[Choisissez vos zones et votre position](areas.md)** : ajoutez des zones, définissez une position par défaut et, si vous le souhaitez, enregistrez des positions nommées à utiliser dans certaines règles
3. **Commencez le suivi** : abonnez-vous aux alertes qui vous intéressent :
   - [Pokémon](pokemon.md) : apparitions sauvages, filtres d'IV, niveau, rareté
   - [Raids et œufs](raids.md) : boss de raid et œufs par niveau
   - [PVP](pvp.md) : suivi des rangs en Ligue Super, Ligue Hyper et Petite Coupe (Little League)
   - [Quêtes](quests.md) : récompenses des études de terrain (avec envoi en résumé facultatif)
   - [Invasions](invasions.md) : sbires et leaders de la Team GO Rocket, Kecleon, PokéStops dorés
   - [Leurres](lures.md) : Modules Leurre posés sur les PokéStops
   - [Nids](nests.md) : Pokémon des nids
   - [Arènes et forts](gyms.md) : changements d'équipe, de places et combats dans les arènes ; modifications des forts (PokéStop, arène, station)
   - [Combats Max](maxbattle.md) : combats Dynamax / Gigamax
4. **Affinez** : [mettez en sourdine](mute.md) les alertes trop bavardes, créez des [profils](profiles.md) pour passer d'une configuration de suivi à une autre, ou utilisez [`!info`](info.md) pour consulter les données des Pokémon et du jeu
5. **(Discord)** : si votre opérateur les a activées, les mêmes commandes existent sous forme de [commandes slash](slash.md) avec saisie semi-automatique

## Syntaxe des commandes { #command-syntax }

=== "Discord"

    Les commandes utilisent le préfixe `!` (modifiable par l'admin) :
    ```
    !track pikachu iv90
    !area add downtown
    !tracked
    ```

=== "Telegram"

    Les commandes utilisent le préfixe `/` :
    ```
    /track pikachu iv90
    /area add downtown
    /tracked
    ```

    Dans les groupes, Telegram ajoute le nom du bot quand vous choisissez une commande dans son menu (`/tracked@YourPoracleBot`). Le bot comprend cette forme dans les versions postérieures à la 5.4.0.

Tout au long de ce guide, la syntaxe est donnée à la fois pour Discord (`!`) et pour Telegram (`/`).

<!-- translation-only -->
!!! tip "Et en français ?"
    Les commandes de ce guide sont en anglais parce que ces mots fonctionnent sur tous les serveurs. Beaucoup existent aussi en français : voir [Mots-clés en français](commands.md#translated-keywords).
<!-- /translation-only -->

## Aide-mémoire { #quick-reference }

Consultez la [référence des commandes](commands.md) pour un tableau complet de toutes les commandes et options.

## Profils { #profiles }

Utilisez les [profils](profiles.md) pour enregistrer plusieurs configurations de suivi et passer de l'une à l'autre (par exemple maison et bureau).

## Conseils { #tips }

- Vous devez définir au moins une zone ou une position avant de recevoir des alertes
- Utilisez `!tracked` pour voir tous vos suivis en cours et vos sourdines actives
- Utilisez `!stop` pour suspendre toutes les alertes sans limite de durée et `!start` pour les reprendre ; pour un silence limité dans le temps, préférez [`!mute`](mute.md)
- Toutes les commandes de suivi acceptent le mot-clé `remove` pour supprimer un suivi. Précisez ce qu'il faut supprimer, ou utilisez `remove everything` : un `remove` tout seul est refusé
- Les filtres s'écrivent sous la forme `key:value` : `iv:90-100`, `cp:2000-3000`, `d:500`. Préférez les plages (`low-high`) aux paires `miniv:`/`maxiv:` ; un simple minimum avec deux-points (`iv:99`) convient très bien si vous ne voulez qu'une limite basse
- Les mots-clés contenant des espaces s'écrivent avec des tirets bas ou des guillemets : `no_rsvp`, `mega_legendary`, `area:city_centre`, `gym:"Hilltop Gym"`
- Ajoutez `help` après n'importe quelle commande (par exemple `!raid help`) pour voir comment l'utiliser
- Les commandes ne tiennent pas compte des majuscules et minuscules
