# Référence des commandes { #command-reference }

Aide-mémoire de toutes les commandes utilisateur de PoracleNG. Discord utilise le préfixe `!`, Telegram utilise `/`. La plupart des commandes existent aussi sous forme de commandes slash Discord : voir [Commandes slash](slash.md).

## Syntaxe des filtres : la forme avec deux-points { #filter-syntax-colon-form }

Les filtres s'écrivent sous la forme `key:value` : `iv:90`, `iv:90-100`, `cp:2000-3000`, `level:25-35`, `d:500`. Préférez les plages (`low-high`) aux paires `miniv:`/`maxiv:`. Un simple minimum avec deux-points (`iv:99`) convient très bien si vous n'avez besoin que d'une limite basse. Les anciennes formes sans deux-points (`iv90`, `d500`, etc.) sont toujours acceptées.

Les mots-clés et les noms contenant des espaces s'écrivent avec des tirets bas ou des guillemets : `no_rsvp`, `mega_legendary`, `slot_changes`, `area:city_centre`, `gym:"Hilltop Gym"`. (Les noms d'objets, de Pokémon, d'attaques, de formes et de costumes en plusieurs mots sont aussi reconnus avec de simples espaces.)

N'importe quelle commande suivie de `help` (par exemple `!track help`) affiche son mode d'emploi. Vous pouvez envoyer plusieurs commandes à la fois, une par ligne. Au sein d'une même commande, `|` répète la commande avec d'autres arguments : `!track pikachu iv:100 | eevee iv:90` exécute `!track` deux fois.

## Inscription et statut { #registration-status }

| Commande | Description |
|---------|-------------|
| `!poracle` | S'inscrire auprès du bot |
| `!unregister` | Supprimer votre inscription et toutes vos données |
| `!start` | Reprendre les alertes (après `!stop`) |
| `!stop` | Suspendre toutes les alertes sans limite de durée |
| `!tracked` | Afficher tous vos suivis et vos sourdines actives. Les longues listes arrivent dans un fichier joint `tracked.txt` plutôt qu'en une série de messages |
| `!tracked area` | Afficher uniquement vos zones actuelles |
| `!script` | Exporter les suivis de votre profil actuel sous forme de commandes prêtes à être relancées (envoyées dans un fichier si la liste est longue) |
| `!version` | Afficher la version de PoracleNG, le commit et la date de compilation |
| `!help` | Afficher le sommaire de l'aide (les rubriques réservées aux admins sont masquées pour les autres) |
| `!help <command>` | Afficher l'aide d'une commande précise |
| `<command> help` | Afficher le mode d'emploi d'une commande, par exemple `!raid help` |

## Zones et positions { #areas-locations }

Voir [Zones et positions](areas.md) pour toutes les possibilités.

| Commande | Description |
|---------|-------------|
| `!area list` | Lister les zones disponibles |
| `!area` | Afficher vos zones actuelles |
| `!area add <name> [<name>...]` | Ajouter une ou plusieurs zones (`!area <name>...` les ajoute aussi) |
| `!area remove <name> [<name>...]` | Supprimer une ou plusieurs zones |
| `!area show [<name>...\|d<metres>]` | Carte de vos zones (ou de celles que vous nommez, ou d'un cercle de distance) |
| `!area overview [<name>...]` | Toutes vos zones sur une seule carte |
| `!location` | Afficher votre position par défaut |
| `!location <lat>,<lon>` | Définir la position par défaut avec des coordonnées (`51.28, 1.08` avec un espace fonctionne aussi) |
| `!location <place>` | Définir la position par défaut avec une adresse (nécessite un géocodeur) |
| `!location remove default` | Effacer votre position par défaut |
| `!location list` | Lister la position par défaut et toutes les positions enregistrées (nommées) |
| `!location add <name> <coords-or-place>` | Enregistrer une position nommée |
| `!location show <name>` | Afficher une position enregistrée |
| `!location remove <name>` | Supprimer une position enregistrée (refusé si une règle l'utilise) |

## Suivi des Pokémon { #pokemon-tracking }

Voir [Suivi des Pokémon](pokemon.md).

| Commande | Description |
|---------|-------------|
| `!track <pokemon> [options]` | Suivre un Pokémon |
| `!track everything [options]` | Suivre tous les Pokémon (avec filtres) |
| `!untrack <pokemon>` | Ne plus suivre un Pokémon |
| `!untrack id:<N>` | Supprimer une règle **Pokémon** précise par son UID |
| `!untrack gen:<n>` / `!untrack <type>` | Supprimer les règles Pokémon d'une génération ou d'un type de Pokémon |
| `!untrack <pokemon> costume:<name>` | Supprimer uniquement les règles de ce costume |
| `!untrack everything` | Supprimer tout le suivi des Pokémon |
| `!untrack <raid\|egg\|quest\|invasion\|lure\|nest\|gym\|fort\|maxbattle> ...` | Équivaut à `!<type> remove ...`, par exemple `!untrack raid id:12` |

### Filtres pour les Pokémon { #pokemon-filter-options }

| Option | Description | Exemple |
|--------|-------------|---------|
| `iv:<n>` / `iv:<low>-<high>` | % d'IV (minimum ou plage) | `iv:90`, `iv:90-100` |
| `cp:<n>` / `cp:<low>-<high>` | PC (minimum ou plage) | `cp:2000-3000` |
| `level:<n>` / `level:<low>-<high>` | Niveau du Pokémon | `level:30-35` |
| `atk:<n>`, `def:<n>`, `sta:<n>` | IV individuels (0-15, minimum ou plage) | `atk:13-15` |
| `d:<n>` | Distance en mètres | `d:500` |
| `location:<name>` | Distance depuis une position enregistrée (nécessite `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limite à certaines zones | `area:downtown` |
| `t:<n>` | Temps restant minimum (en secondes) | `t:300` |
| `form:<name>` | Nom de la forme | `form:alolan` |
| `costume:<name\|id>` | Costume (`costume:0` = sans costume) | `costume:0` |
| `gen:<n>` | Génération (restreint `everything` ou les Pokémon nommés) | `everything gen:1` |
| `rarity:<n>` / `rarity:<low>-<high>` | Niveau de rareté (1-6 ou `common`, `uncommon`, `rare`, `very-rare`, `ultra-rare`, `unseen`) ; une valeur seule correspond exactement à ce niveau | `rarity:3-5`, `rarity:very-rare` |
| `size:<n>` / `size:<low>-<high>` | Taille (1-5 ou `xxs`/`xs`/`m`/`xl`/`xxl`) ; une valeur seule correspond exactement à cette taille | `size:xxl` |
| `great:<n>`, `ultra:<n>`, `little:<n>` | Rang PVP dans la ligue | `great:1-10` |
| `mega`, `mega:x`, `mega:y` | Rang en tant que Méga-Évolution (avec un filtre de ligue) | `great:5 mega` |
| `greatcp:<n>`, `ultracp:<n>`, `littlecp:<n>` | PC minimum pour la ligue | `greatcp:1400` |
| `cap:<n>` | Niveau maximum pour le PVP | `cap:50` |
| `male`, `female`, `genderless` | Filtre de sexe | `male` |
| `template:<n>` | Numéro du modèle | `template:2` |
| `clean` | Suppression automatique des alertes expirées | `clean` |
| `edit` | Modifie l'alerte sur place quand le Pokémon change (5.4+) | `edit` |
| `everything` | Tous les Pokémon | `everything` |
| `<type>` | Type de Pokémon : restreint seulement `everything` ou les Pokémon nommés | `everything dragon` |
| `individually` | Crée une règle distincte par Pokémon | `individually` |

## Suivi des raids et des œufs { #raid-egg-tracking }

Voir [Raids et œufs](raids.md).

| Commande | Description |
|---------|-------------|
| `!raid <pokemon\|level:n> [options]` | Suivre des raids |
| `!raid remove <target>` | Supprimer un suivi de raids |
| `!egg level:<n> [options]` | Suivre des œufs |
| `!egg remove <level>` | Supprimer un suivi d'œufs |

Options courantes : `level:<n>`, noms de niveaux (`legendary`, `mega`, `mega_legendary`, `elite`, `primal`, `shadow`, `shadow_legendary`, …), `ex`, `d:<n>`, équipe (`instinct`/`valor`/`mystic`/`harmony` ou `yellow`/`red`/`blue`/`gray` : le mot seul, sans préfixe `team:`), `gym:<name>`, `move:<name>`, `form:<name>`, `costume:<name>`, `area:<name>`, `location:<name>`, `template:<n>`, `clean`, `edit`, `rsvp`, `rsvp_only`, `no_rsvp`, `everything`, `remove`. Les types de Pokémon et `gen:` ne sont pas des filtres de raid : ils sont rejetés comme non reconnus (5.4+). Un `move:` inconnu est rejeté (5.4+).

## Suivi des Combats Max { #max-battle-tracking }

Voir [Suivi des Combats Max](maxbattle.md).

| Commande | Description |
|---------|-------------|
| `!maxbattle level:<n> [options]` | Suivre les Combats Max par niveau (1–5, 7, 8) |
| `!maxbattle <pokemon> [options]` | Suivre les Combats Max d'un Pokémon précis |
| `!maxbattle everything [options]` | Suivre tous les niveaux de Combats Max |
| `!maxbattle remove <target>` | Supprimer un suivi de Combats Max |

Options courantes : `level:<n>`, `gmax`, `d:<n>`, `move:<name>`, `form:<name>`, `area:<name>`, `location:<name>`, `template:<n>`, `clean`. `gen:<n>` et les types de Pokémon ne font que restreindre une liste de Pokémon nommés ; sans Pokémon nommé, ils sont rejetés (5.4+). Un `move:` inconnu est rejeté (5.4+).

## Autres suivis { #other-tracking }

| Commande | Description |
|---------|-------------|
| `!quest <reward> [options]` | Suivre des récompenses de quête (voir [Quêtes](quests.md)) |
| `!incident <type> [options]` | Suivre les invasions, Kecleon, les PokéStops dorés et les concours PokéStop (voir [Invasions](invasions.md)) |
| `!lure <type> [options]` | Suivre des leurres (voir [Leurres](lures.md)) |
| `!nest <pokemon> [options]` | Suivre des nids (voir [Nids](nests.md)) |
| `!gym <team> [options]` | Suivre les changements d'arène (voir [Arènes](gyms.md)) |
| `!fort [options]` | Suivre les modifications de forts (PokéStops et arènes ajoutés, retirés ou renommés : voir [Arènes](gyms.md)) |

Chaque suivi accepte les filtres communs : `d:<n>`, `location:<name>`, `area:<name>`, `template:<n>`, `everything`, `remove`. `clean` est accepté par tous les suivis sauf `!fort`. `edit` n'est accepté que par `!track`, `!raid`, `!egg` et `!lure`.

## Profils { #profiles }

Voir [Profils](profiles.md).

| Commande | Description |
|---------|-------------|
| `!profile list` | Lister vos profils |
| `!profile add <name>` | Créer un profil |
| `!profile <n\|name>` (ou `switch <n\|name>`) | Changer de profil (il doit déjà exister) |
| `!profile remove <n\|name>` (ou `delete`) | Supprimer un profil (sauf le profil 1) |
| `!profile copyto <name\|n...\|all>` | Remplacer les suivis d'autres profils par une copie de ceux du profil actuel (par numéro comme par nom en 5.4+) |
| `!profile settime <times>` (ou `hours`) | Programmer le changement automatique (par exemple `weekday09:00 weekend10:00`, `weekday:9-17/2`) |
| `!profile cleartime` | Supprimer la programmation du profil actuel |

## Sourdine { #mute }

Voir [Mettre des alertes en sourdine](mute.md).

| Commande | Description |
|---------|-------------|
| `!mute <scope> <value> [duration:<d>]` | Mettre en sourdine une arène, un Pokémon, une zone, un PokéStop ou une station |
| `!mute id:<N> [duration:<d>]` | Mettre en sourdine une seule règle de suivi |
| `!mute everything [duration:<d>]` | Mettre en sourdine TOUTES les alertes |
| `!mute <pokemon> [duration:<d>]` | Raccourci : la portée Pokémon est sous-entendue |
| `!unmute <scope> <value>` | Mettre fin à une sourdine avant son terme |
| `!unmute everything` (ou `all`) | Lever toutes les sourdines actives |

Sans précision, la durée est de 1h ; une durée s'écrit par exemple `30m`, `1h30m` ou `2d`. Les sourdines sont perdues au redémarrage. Toutes les commandes de suivi acceptent aussi `mute` / `unmute` suivi de n'importe laquelle des formes ci-dessus (`!raid mute gym "Hilltop Gym"`, `!track mute id:45`) ; avant la 5.4, seuls `!<type> mute id:<N>`, `!track mute <pokemon>` et `!gym mute <gym>` fonctionnaient : voir [Mettre des alertes en sourdine](mute.md#per-type-aliases).

## Résumés d'alertes { #alert-summaries }

Mettez en attente les événements correspondants et recevez-les groupés, à heures fixes. Voir [Résumés d'alertes](summaries.md).

| Commande | Description |
|---------|-------------|
| `!quest <reward> summary` | Faire passer une règle de quête en envoi en résumé |
| `!summary quest` | Afficher la programmation actuelle et le nombre d'événements en attente |
| `!summary quest settime <times>` | Programmer l'envoi (par exemple `weekday07:30 weekend10:00`, `every08:00`) |
| `!summary quest cleartime` | Supprimer la programmation (les événements restent mis en attente) |
| `!summary quest now` | Envoyer immédiatement tout ce qui est en attente |

## Infos et recherches { #info-lookups }

Voir [Infos et recherches](info.md).

| Commande | Description |
|---------|-------------|
| `!info <pokemon>` | Détails d'un Pokémon (types, stats, évolutions, PC à 100 %) |
| `!info <pokemon> forms` / `costumes` | Formes ou costumes d'un Pokémon |
| `!info costumes` | Tous les costumes connus, avec leur ID |
| `!info moves` | Lister les attaques et leurs ID |
| `!info items` | Lister les objets que le bot reconnaît (noms de référence pour `!quest`) |
| `!info weather [<lat>,<lon>]` | Météo du jeu à votre position (ou aux coordonnées indiquées) et types boostés |
| `!info templates` | Numéros des modèles DTS chargés sur ce serveur |
| `!info rarity` | Répartition des Pokémon par niveau de rareté |
| `!info shiny` | Taux de chromatiques (shiny) observés par espèce |

## Commandes slash { #slash-commands }

Si votre opérateur les a activées, toutes les commandes ci-dessus (sauf celles réservées aux admins) existent aussi sur Discord sous la forme `/track`, `/quest`, etc., avec saisie semi-automatique et panneaux d'options. Voir [Commandes slash](slash.md).

## Langue { #language }

| Commande | Description |
|---------|-------------|
| `!language <code>` | Changer de langue (par exemple `en`, `de`, `fr`) |

## Langage naturel { #natural-language }

| Commande | Description |
|---------|-------------|
| `!ask <question>` | Décrivez en anglais courant ce que vous voulez suivre ; le bot propose la commande de suivi équivalente |

`!ask` n'est disponible que si l'opérateur l'a activé dans `config.toml` :

```toml
[ai]
enabled = true
```

Exemple :

```
!ask track any shiny pokemon within 2km of me
```

Le bot répond en proposant une commande `!track` que vous pouvez copier, modifier et envoyer ; il ne l'exécute pas à votre place. Les opérateurs peuvent aussi activer `suggest_on_dm` dans `[ai]` pour que les messages privés non reconnus soient automatiquement traités comme des demandes `!ask`.

## Options communes { #common-options }

Ces options sont disponibles dans la plupart des commandes de suivi :

| Option | Description |
|--------|-------------|
| `d:<n>` | Distance en mètres depuis votre position |
| `location:<name>` | Distance depuis une position enregistrée (nommée) (nécessite `d:`) |
| `area:<name>[,<name>]` | Limite la règle à certaines zones |
| `template:<n>` | Numéro du modèle d'alerte (voir `!info templates`) |
| `clean` | Supprime automatiquement les alertes expirées (sauf `!fort`) |
| `edit` | Modifie l'alerte sur place lors des mises à jour (`!track`, `!raid`, `!egg`, `!lure` uniquement) |
| `remove` | Supprime le suivi (au lieu de l'ajouter) ; voir [Comment fonctionne la suppression](#how-removing-works) |
| `everything` | Tous les éléments de ce type |

`d:` et `area:` s'excluent mutuellement. `location:` nécessite `d:`. Voir [Zones et positions](areas.md#per-rule-overrides) pour les règles complètes.

### Comment fonctionne la suppression { #how-removing-works }

À partir de la 5.4, toutes les commandes de suivi suppriment les règles de la même façon :

- **Dites ce qu'il faut supprimer.** `!raid remove level:5`, `!quest remove stardust`. Un `!raid remove` tout seul est refusé. Pour supprimer toutes les règles d'un type, utilisez `!raid remove everything`.
- **Un mot inconnu arrête toute la commande.** La faute de frappe est signalée et rien n'est supprimé.
- **`id:<N>` s'utilise seul.** `!raid remove id:12` supprime cette règle-là, et elle seule. Toute autre option ajoutée à côté est refusée.
- **Les options qui ne s'appliquent pas sont refusées**, avec le message « Not used when removing: … », pour que vous ne supprimiez pas plus que prévu.
- **Certaines options restreignent une suppression** : `costume:` (`!untrack`, `!raid`), un sexe (`!incident`), `gen:` et les types de Pokémon (`!untrack`, `!nest`, `!maxbattle`) et `summary` (`!quest`). Par exemple `!incident remove everything female`.

!!! note "5.4+"
    Les anciennes versions interprétaient un `!quest remove`, `!gym remove`, `!fort remove` ou `!invasion remove` tout seul comme « tout supprimer ».

!!! note "Mots commençant par `name` ou `user`"
    Les admins peuvent lancer une commande pour quelqu'un d'autre avec `user<ID>` / `user:<ID>` ou `name<webhook>` / `name:<webhook>`. Tout argument commençant par `name` est encore interprété ainsi : une commande contenant un tel mot, par exemple une zone appelée `Namesake`, échoue donc avec une erreur « webhook … not found », sauf si un webhook porte ce nom. En 5.4+, `user` n'est pris en compte que s'il est suivi d'un ID numérique (`user:123456`), si bien que des mots comme `Userton` ne posent pas de problème. Les anciennes versions interprétaient aussi de cette façon tout mot commençant par `user`.

## Test { #testing }

`!poracle-test` (Telegram `/poracle-test`) est une commande **réservée aux admins** qui envoie des exemples d'alertes : voir [Commandes d'administration](../operation/admincommands.md).

## Spécifique à Discord { #discord-specific }

| Commande | Description |
|---------|-------------|
| `!role list` | Lister les rôles disponibles |
| `!role add <name>` | Ajouter un rôle |
| `!role remove <name>` | Retirer un rôle |
| `!role membership` | Afficher vos rôles |

<!-- translation-only -->
## Mots-clés en français { #translated-keywords }

Les mots anglais utilisés dans ce guide fonctionnent toujours. Si le français fait partie des langues activées sur le serveur Poracle, le bot comprend aussi les mots ci-dessous. Pour les options, votre propre langue doit en plus être le français : envoyez `!language fr`. Vous pouvez mélanger les deux langues.

Par exemple, ces deux lignes sont équivalentes :

```
!raid remove level:5
!raid enlever niveau:5
```

### Commandes { #translated-commands }

| Anglais | Français |
|---|---|
| `!track` | `!suivre` |
| `!untrack` | `!ignorer` |
| `!egg` | `!oeuf` |
| `!quest` | `!quête` |
| `!gym` | `!arène` |
| `!lure` | `!leurre` |
| `!nest` | `!nid` |
| `!area` | `!zone` |
| `!location` | `!position` |
| `!profile` | `!profil` |
| `!language` | `!langue` |
| `!tracked` | `!suivi` |
| `!help` | `!aide` |
| `!unregister` | `!quitter` |

### Options { #translated-options }

| Anglais | Français |
|---|---|
| `remove` | `enlever` |
| `everything` | `tous` |
| `list` | `liste` |
| `add` | `ajouter` |
| `show` | `afficher` |
| `cp:` | `pc:` |
| `level:` | `niveau:` |
| `rarity:` | `rareté:` |
| `size:` | `taille:` |
| `form:` | `forme:` |
| `template:` | `modèle:` |
| `move:` | `attaque:` |
| `great:` | `super:` |
| `ultra:` | `hyper:` |
| `greatcp:` | `superpc:` |
| `ultracp:` | `hyperpc:` |
| `stardust` | `poussière` |
| `energy` | `énergie` |
| `candy` | `bonbon` |
| `male` | `mâle` |
| `female` | `femelle` |
| `genderless` | `asexué` |
| `valor` | `bravoure` |
| `mystic` | `sagesse` |
| `harmony` | `harmonie` |
| `red` | `rouge` |
| `blue` | `bleu` |
| `yellow` | `jaune` |
| `gray` | `gris` |
| `no_rsvp` | `sans_rsvp` |
| `rsvp_only` | `rsvp_seulement` |
| `slot_changes` | `changement_de_places` |
| `battle_changes` | `combat_en_cours` |
| `include_empty` | `inclure_vide` |
| `new` | `nouveau` |
| `removal` | `suppression` |
| `location` | `position` |
| `mossy` | `moussu` |
| `magnetic` | `magnétique` |
| `rainy` | `pluvieux` |

Les mots qui ne figurent pas ici n'existent qu'en anglais. Les noms de Pokémon en français sont eux aussi acceptés. Un mot-clé composé s'écrit avec des tirets bas.
<!-- /translation-only -->
