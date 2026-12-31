# Résumés d'alertes { #alert-summaries }

Les résumés d'alertes vous permettent de recevoir des messages **groupés, à heures fixes**, au lieu d'une alerte par événement. Ajoutez le mot-clé `summary` à une règle de suivi et les événements correspondants sont placés dans votre file d'attente personnelle ; la commande `!summary` détermine quand cette file est envoyée et comment elle est groupée.

!!! note "Pour l'instant, uniquement les quêtes"
    Aujourd'hui, seules les règles `!quest` peuvent passer en envoi en résumé. La commande `!summary` prend un type d'alerte en argument, et `quest` est la seule valeur valide pour le moment. De futures versions pourraient étendre l'envoi en résumé à d'autres types d'alertes ; la syntaxe décrite sur cette page est conçue pour continuer à fonctionner à mesure que d'autres types seront ajoutés.

## Faire passer une règle en résumé { #opting-a-rule-in }

Ajoutez `summary` à n'importe quelle règle `!quest` lors de sa création :

=== "Discord"

    ```
    !quest pikachu summary              # Quêtes de rencontre Pikachu, mises en attente
    !quest rare candy summary           # Quêtes à Super Bonbon, mises en attente
    !quest energy summary               # Toutes les quêtes à Méga-Énergie, mises en attente
    ```

=== "Telegram"

    ```
    /quest pikachu summary
    /quest rare candy summary
    ```

`!tracked` affiche `summary` à côté de chaque règle concernée. Voir [Suivi des quêtes](quests.md#buffered-summary-delivery) pour en savoir plus sur l'aspect des messages groupés.

Pour ne plus utiliser l'envoi en résumé pour une règle, recréez-la sans `summary`, ou supprimez-la puis ajoutez-la de nouveau.

## Programmer les envois { #setting-a-delivery-schedule }

`!summary <alert-type> settime <times>` définit quand les événements en attente sont envoyés. Il s'agit d'heures d'horloge : à chacune d'elles, la file d'attente est vidée, groupée par récompense et envoyée. Indiquer de nouveaux horaires remplace toute la programmation précédente (ils ne s'y ajoutent pas).

=== "Discord"

    ```
    !summary quest settime mon07:30 weekday07:30 weekend10:00
    !summary quest settime every08:00            # Une fois par jour, à 08:00, tous les jours
    !summary quest settime mon9 wed18 fri20      # Deux-points et minutes facultatifs → mon09:00, wed18:00, fri20:00
    ```

=== "Telegram"

    ```
    /summary quest settime mon07:30 weekday07:30 weekend10:00
    /summary quest settime every08:00
    ```

Les horaires peuvent être séparés par des espaces ou des virgules (`mon07:30,weekend10:00`). Si l'un d'eux est invalide, rien n'est enregistré et la réponse précise lequel pose problème.

### Syntaxe des horaires { #time-spec-grammar }

```
[day[:]]HH[:MM]                  single time       e.g. mon07:30, weekday:7, 8:30
[day[:]]HH[:MM]-HH[:MM][/step]   range + step      e.g. weekday:9-17/2, every08:00-20:00/4
```

- Le préfixe de jour est facultatif : sans lui, l'horaire s'applique tous les jours.
- Une plage se déclenche à l'heure de début, puis toutes les `step` heures (1 par défaut, 23 au maximum) jusqu'à l'heure de fin incluse. `weekday:9-17/2` envoie les résumés à 09:00, 11:00, 13:00, 15:00 et 17:00 du lundi au vendredi.
- Une plage ne peut pas passer minuit (la fin doit être après le début).

=== "Discord"

    ```
    !summary quest settime weekday:9-17/2 weekend10:00
    ```

=== "Telegram"

    ```
    /summary quest settime weekday:9-17/2 weekend10:00
    ```

### Préfixes de jour { #day-prefixes }

| Préfixe | Jours |
|---|---|
| `mon` `tue` `wed` `thu` `fri` `sat` `sun` | Un seul jour |
| `weekday` | Du lundi au vendredi |
| `weekend` | Samedi et dimanche |
| `every` (ou `everyday`) | Les sept jours de la semaine |

Indiquez autant d'horaires que vous voulez dans une même commande ; ensemble, ils décrivent la programmation de toute la semaine.

### Fuseau horaire { #timezone }

Les horaires suivent le fuseau horaire de votre **position** (`!location`). Si vous n'avez pas défini de position, c'est le `default_timezone` de l'opérateur qui est utilisé ou, à défaut, l'heure locale du serveur. `!summary quest` indique le fuseau horaire appliqué et l'heure qu'il y est.

## Vérifier votre programmation { #checking-your-schedule }

`!summary <alert-type>` sans autre argument affiche votre programmation actuelle et le nombre d'événements en attente à cet instant.

=== "Discord"

    ```
    !summary quest
    ```

=== "Telegram"

    ```
    /summary quest
    ```

Avec les commandes slash Discord, c'est `/summary quest show`.

## Effacer la programmation { #clearing-the-schedule }

=== "Discord"

    ```
    !summary quest cleartime
    ```

=== "Telegram"

    ```
    /summary quest cleartime
    ```

Supprime toutes les heures d'envoi. Les nouveaux événements correspondants sont toujours mis en attente, mais ne sont plus envoyés automatiquement. Vous pouvez toujours les envoyer manuellement avec `!summary quest now`.

## Envoyer tout de suite ce qui est en attente { #flushing-the-buffer-now }

`!summary <alert-type> now` envoie immédiatement tout ce qui est en attente pour ce type d'alerte, sans tenir compte de la programmation. La programmation elle-même ne change pas.

=== "Discord"

    ```
    !summary quest now
    ```

=== "Telegram"

    ```
    /summary quest now
    ```

Pratique pour voir ce qui est en attente sans patienter jusqu'à la prochaine heure programmée.

## Comment fonctionne le regroupement { #how-grouping-works }

Au moment de l'envoi, les événements sont groupés par récompense : tous les PokéStops offrant la même récompense sont réunis dans un seul message, avec une carte à plusieurs repères. Par exemple, dix PokéStops différents distribuant des Super Bonbons au cours de la matinée arriveront à 07:30 dans un seul message « Rare Candy ×10 » plutôt que sous la forme de dix alertes distinctes.

Si un groupe est trop grand pour tenir dans un seul embed Discord, il est réparti sur plusieurs messages consécutifs ; chaque partie a sa propre carte, avec uniquement ses PokéStops, et l'en-tête indique par exemple `(1/3)`.

## En cas de redémarrage { #restart-safety }

La file d'attente est sauvegardée sur le disque quand le bot s'arrête et rechargée au démarrage : vous ne perdez donc pas les événements en attente lors d'un redémarrage normal. Les éléments expirés (par exemple les quêtes qui ont déjà disparu) sont automatiquement retirés de la file.

## Conseils { #tips }

- Combinez `summary` avec les filtres habituels : `!quest rare candy summary d2000` met en attente les quêtes à Super Bonbon à moins de 2 km de vous.
- Un récapitulatif au début de votre session de jeu est très pratique : `!summary quest settime weekday17:30 weekend09:00` vous donne d'un coup les fins d'après-midi du lundi au vendredi, après le travail, et les matins du week-end.
- Lancez une fois `!summary quest now` après `settime` pour vérifier ce que votre programmation enverra.

## Commandes associées { #related-commands }

- [`!quest`](quests.md) : suivi des quêtes, y compris le mot-clé `summary`.
- [`!profile settime`](profiles.md#auto-switching) : le changement automatique de profil utilise la même syntaxe d'horaires.
