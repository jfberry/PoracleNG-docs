# Commandes slash Discord { #discord-slash-commands }

PoracleNG peut proposer ses commandes utilisateur sous forme de **commandes slash** Discord (`/track`, `/quest`, `/area`, …), en parallèle des commandes texte à préfixe (`!track`, `!quest`, `!area`, …). Les commandes slash sont **facultatives** : c'est l'opérateur qui les active, serveur par serveur.

Si les commandes slash sont activées sur votre serveur, tapez `/` dans n'importe quel salon où le bot est présent et l'interface de Discord vous proposera les commandes et leurs options.

## Sont-elles activées ? { #is-it-enabled }

Tapez `/` dans votre conversation privée avec Poracle (ou dans un salon où le bot est autorisé). Si des commandes Poracle apparaissent dans les suggestions de Discord, c'est activé. Sinon, demandez à votre admin d'ajouter ceci à `config.toml` :

```toml
[discord.slash_commands]
enabled = true
```

Dans tous les cas, les commandes texte avec `!` continuent de fonctionner : les commandes slash sont une interface parallèle, pas un remplacement.

## Différences entre slash et texte { #how-slash-differs-from-text }

| | Texte (`!track`) | Slash (`/track`) |
|---|---|---|
| Où l'utiliser | Salon ou message privé, visible dans les deux cas | Salon ou message privé ; les réponses sont **éphémères** (vous seul les voyez, même dans un salon) |
| Prise en main | Retenir la syntaxe / utiliser `!help` | L'interface de Discord affiche les options et leur description |
| Saisie semi-automatique | Aucune | Pokémon, formes, costumes, zones, modèles, profils et rubriques d'aide sont tous suggérés |
| Actions d'admin pour autrui | `user:` / `name:` pour gérer d'autres utilisateurs | Non prises en charge : une commande slash s'applique toujours à vous-même |
| Syntaxe des filtres | `iv:90-100 d:500 great:1-10` | Une option par filtre (par exemple `iv: 90-100`, `distance: 500`, `great_rank: 10`) |

Les commandes slash et texte passent par le **même système**. Une règle créée avec `/track` apparaît dans `!tracked`, se supprime avec `!untrack` et utilise les mêmes modèles et les mêmes zones que tout ce que vous configurez avec `!track`.

## Commandes disponibles { #available-commands }

Voici la liste complète des commandes slash proposées par PoracleNG :

| Groupe | Commandes |
|---|---|
| Compte / statut | `/version`, `/tracked`, `/help`, `/info`, `/language`, `/start`, `/stop` |
| Suivi | `/track`, `/raid`, `/egg`, `/quest`, `/invasion`, `/incident`, `/lure`, `/nest`, `/maxbattle`, `/gym`, `/fort`, `/untrack` |
| Zones / positions / profils | `/area`, `/location`, `/profile` |
| Programmations | `/summary` |

Tapez `/` puis le début du nom de la commande ; Discord vous montre les options disponibles au fur et à mesure.

### Sous-commandes { #sub-commands }

Quelques commandes regroupent leurs actions sous une même commande slash :

- **`/area`** : `add`, `remove`, `show`, `list`, `overview`
- **`/location`** : `add` (`name`, `place`), `list`, `show`, `remove`, `set-default` (`place`), `remove-default`
- **`/profile`** : `list`, `change`, `create`, `delete`, `settime` (`times`), `cleartime`, `copyto`
- **`/info`** : `pokemon`, `rarity`, `shiny`, `weather` (les autres recherches `!info`, comme `templates`, `moves`, `items`, `costumes`, n'existent qu'en texte)
- **`/summary quest`** : `show`, `settime`, `cleartime`, `now`
- **`/untrack`** : une sous-commande par type : `pokemon`, `raid`, `egg`, `quest`, `invasion`, `lure`, `nest`, `gym`, `fort`, `maxbattle`. Choisissez une règle dans la liste déroulante `tracking`, ou **Remove ALL** (tout supprimer) en haut de la liste. (Les incidents se suppriment en texte avec `!incident remove …`.)

Par exemple, pour enregistrer une position nommée, lancez `/location add` et remplissez les champs `name` et `place` dans le panneau d'options.

### Options de suivi { #tracking-options }

| Commande | Options |
|---|---|
| `/track` | `pokemon` (obligatoire, ou `everything`), `iv` (par exemple `100`, `90-100`), `distance`, `great_rank`, `ultra_rank`, `little_rank`, `clean`, `edit` (5.4+), `template`, `form`, `costume`, `size`, `location`, `areas` |
| `/raid` | `boss`, `level`, `team`, `distance`, `clean`, `edit`, `template`, `form`, `costume`, `location`, `areas` |
| `/egg` | `level` (obligatoire), `team`, `distance`, `clean`, `edit`, `template`, `location`, `areas` |
| `/quest` | `pokemon`, `item`, `stardust`, `pokecoins`, `candy`, `mega_energy`, `min_amount`, `distance`, `clean`, `summary`, `template`, `location`, `areas` |
| `/invasion` | `grunt_type` (obligatoire), `gender`, `distance`, `clean`, `template`, `location`, `areas` |
| `/incident` | `type` (obligatoire), `distance`, `clean`, `template`, `location`, `areas` |
| `/lure` | `lure_type` (obligatoire), `distance`, `clean`, `edit`, `template`, `location`, `areas` |
| `/nest` | `pokemon` (obligatoire), `min_spawn_avg`, `distance`, `clean`, `template`, `location`, `areas` |
| `/maxbattle` | `level`, `pokemon`, `gmax`, `distance`, `clean`, `template`, `location`, `areas` |
| `/gym` | `team`, `slot_changes`, `battle_changes`, `distance`, `clean`, `template`, `location`, `areas` |
| `/fort` | `fort_type` (obligatoire : Pokestop, Gym, Station ou Everything), `include_empty`, `distance`, `template`, `location`, `areas` |

!!! note "5.4+"
    Avant la 5.4, `/fort` ne proposait que Pokestop et Gym, et affichait aussi une option `clean` qui faisait échouer la commande si on l'utilisait (les règles de fort n'ont pas de `clean`). L'option `clean` a disparu.

Tout ce qui n'est pas listé (plages de stats individuelles, PC, niveau, `move:`, `gen:`, `mega` en PVP, rareté, `ex`, `rsvp`, …) n'existe qu'en texte.

## Saisie semi-automatique { #autocomplete }

Plusieurs options proposent des suggestions en direct :

| Option | Suggestions |
|---|---|
| **Nom de Pokémon** (dans `/track`, `/quest`, `/raid`, `/nest`, `/maxbattle`) | Recherche dans les noms de votre langue + l'anglais + le numéro de Pokédex |
| **Zone** (dans `/area add`, `/area remove` et l'option `areas` des commandes de suivi) | Les zones que votre compte a le droit d'utiliser. Vous pouvez en choisir plusieurs : chaque choix s'ajoute à une liste séparée par des virgules |
| **Modèle** (dans `/track template:…` et d'autres) | Les modèles actuellement chargés sur ce serveur (les mêmes que `!info templates`) |
| **Profil** (dans `/profile change`, `/profile delete`, `/profile copyto`) | Vos profils existants, affichés sous la forme `name [#number]` ; en choisir un envoie le numéro du profil |
| **Horaires** (dans `/profile settime`, `/summary quest settime`) (5.4+) | Des horaires tout prêts comme `weekday07:30`, `weekend07:00-18:00` ou `08:00-20:00/2`, chacun avec une courte description. Tapez un préfixe de jour (`mon`, `w`…) pour affiner la liste, ou un chiffre pour compléter une heure ; ce que vous avez tapé est toujours proposé en premier, ce qui vous permet de garder un horaire personnalisé |
| **Forme / costume** (dans `/track`, `/raid`) | Les formes ou costumes du Pokémon choisi, en commençant par ceux vus récemment |
| **Rubrique d'aide** (dans `/help`) | Les rubriques d'aide disponibles (celles des admins sont masquées pour les autres) |
| **Règle de suivi** (dans `/untrack …`) | Vos règles existantes de ce type, plus « Remove ALL » |
| **Boss de raid / récompense de quête** (dans `/raid`, `/quest`) | Ce que le scanner a réellement vu ces dernières heures, alimenté en direct par les webhooks reçus |

Commencez à taper dans le champ de l'option : Discord affine la liste au fur et à mesure. Le menu est limité à 25 suggestions ; si ce que vous cherchez n'apparaît pas, tapez davantage de caractères.

## Exemples détaillés { #worked-examples }

### Suivre un Pikachu à IV élevés à proximité { #track-a-high-iv-pikachu-nearby }

Texte :

```
!track pikachu iv:90-100 d:500
```

Slash : `/track`, puis remplissez :

- `pokemon: pikachu`
- `iv: 90-100`
- `distance: 500`

Appuyez sur Entrée. Poracle répond par un message éphémère : vous seul voyez la confirmation.

### Enregistrer une position nommée { #save-a-named-location }

Texte :

```
!location add Home 10 Downing Street, London
```

Slash : `/location add`, puis remplissez :

- `name: Home`
- `place: 10 Downing Street, London`

### Programmer un résumé de quêtes { #set-a-quest-summary-schedule }

Texte :

```
!summary quest settime weekday07:30 weekend10:00
```

Slash : `/summary quest settime`, puis :

- `times: weekday07:30,weekend10:00`

L'option `times` accepte un ou plusieurs horaires séparés par des virgules (ou des espaces), avec la même [syntaxe des horaires](profiles.md#time-spec-grammar) que la commande texte. Sa saisie semi-automatique (5.4+) propose un seul horaire à la fois : elle est donc surtout utile pour un horaire unique ; s'il y en a plusieurs, tapez-les en entier.

## Limites { #limitations }

- **Pas de `user:` / `name:`.** Une commande slash s'applique toujours à vous personnellement : un admin ne peut pas agir au nom de quelqu'un d'autre. Les admins qui en ont besoin continuent d'utiliser la forme texte.
- **Les réponses sont éphémères.** Dans un salon comme en message privé, la réponse n'est visible que par vous. L'utilisation des commandes slash est consignée dans le salon de journalisation des messages privés de l'opérateur, s'il en a configuré un.
- **Mêmes restrictions qu'en texte.** `disabled_commands` et `command_security` s'appliquent aux commandes slash exactement comme aux commandes `!`, et vous devez être inscrit (sauf pour `/version`).
- **Discord limite chaque commande à 25 options.** Les filtres texte moins courants (attaques, plages de stats individuelles, PC/niveau, Méga-Évolutions en PVP, …) n'existent pas sous forme d'options slash ; utilisez la forme texte dans ces cas-là.
- **L'opérateur peut limiter les commandes proposées.** Les admins peuvent n'en choisir qu'une partie avec `enable = [...]` dans `[discord.slash_commands]`. Si une commande précise n'apparaît pas, c'est pour cette raison.

## Commandes disponibles uniquement en texte { #text-only-commands }

Ces commandes n'existent qu'en texte, soit parce qu'elles relèvent de l'administration, soit parce qu'elles se prêtent mal au format slash :

`!poracle`, `!poracle-test`, `!poracle-admin`, `!poracle-clean`, `!poracle-id`, `!poracle-emoji`, `!broadcast`, `!apply`, `!enable`, `!disable`, `!unregister`, `!channel`, `!webhook`, `!autocreate`, `!community`, `!role`, `!ask`, `!script`, `!userlist`, `!backup`, `!restore`, `!mute`, `!unmute`.

## Pages associées { #related }

- [Référence des commandes](commands.md) : toutes les commandes texte (les commandes slash utilisent les mêmes filtres en coulisses).
- [Inscription](registration.md) : une fois inscrit, les commandes slash fonctionnent comme les commandes texte.
