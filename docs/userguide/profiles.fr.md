# Profils { #profiles }

Les profils vous permettent d'enregistrer plusieurs ensembles de suivis et de passer de l'un à l'autre. Vous pouvez par exemple avoir un profil « maison » et un profil « travail », avec des zones et des règles de suivi différentes.

## Comment fonctionnent les profils { #how-profiles-work }

- Chaque profil a ses propres zones, sa propre position et ses propres suivis
- Vous pouvez créer plusieurs profils nommés
- Changer de profil change les règles de suivi actives
- Le profil 1 est le profil par défaut : tous les utilisateurs commencent dessus et il ne peut pas être supprimé

!!! note "5.4+ : le profil 0 n'existe plus"
    Les anciennes versions créaient certains utilisateurs (via `!poracle`, la synchronisation des rôles, `!channel add` ou `!webhook add`) sur un « profil 0 » caché. À partir de la 5.4, les nouveaux utilisateurs commencent toujours sur le profil 1, et la mise à niveau déplace les utilisateurs existants et leurs règles du profil 0 vers le profil 1.

## Gérer vos profils { #managing-profiles }

### Lister vos profils { #list-your-profiles }

=== "Discord"

    ```
    !profile                            # Lister les profils (et le mode d'emploi)
    !profile list
    ```

=== "Telegram"

    ```
    /profile
    /profile list
    ```

Le profil actif est signalé par `*`. Les zones, la position et la programmation du changement automatique de chaque profil sont affichées, suivies du fuseau horaire utilisé pour la programmation.

### Créer un profil { #create-a-profile }

=== "Discord"

    ```
    !profile add work                   # Créer un profil appelé "work"
    !profile add holiday home           # Les noms peuvent contenir des espaces
    ```

=== "Telegram"

    ```
    /profile add work
    ```

Le nouveau profil reçoit le plus petit numéro libre. Créer un profil ne vous fait **pas** basculer dessus.

### Changer de profil { #switch-profile }

=== "Discord"

    ```
    !profile 2                          # Par numéro
    !profile work                       # Par nom
    !profile switch work                # La même chose, en version explicite
    ```

=== "Telegram"

    ```
    /profile 2
    /profile work
    ```

Si vous demandez un profil qui n'existe pas, le bot répond « Profil non trouvé » ; créez-le d'abord avec `!profile add`.

### Copier des suivis vers d'autres profils { #copy-tracking-to-other-profiles }

Copiez toutes les règles de suivi de votre profil **actuel** vers d'autres profils, par nom ou par numéro :

=== "Discord"

    ```
    !profile copyto work                # Copier les suivis du profil actuel vers "work"
    !profile copyto 3                   # ...vers le profil 3
    !profile copyto work weekend        # ...vers plusieurs profils
    !profile copyto all                 # ...vers tous les autres profils
    ```

=== "Telegram"

    ```
    /profile copyto work
    /profile copyto 3
    /profile copyto all
    ```

!!! warning
    `copyto` **remplace** les suivis des profils cibles : leurs règles existantes sont d'abord supprimées. Les cibles sont reconnues par nom de profil (sans tenir compte des majuscules) ou par numéro ; si plusieurs profils portent le même nom, la copie est faite vers chacun d'eux. Les cibles inconnues, ainsi que votre profil actuel, sont signalées dans la réponse.

!!! note "5.4+"
    Avant la 5.4, `copyto` ne reconnaissait que les noms : `!profile copyto 3` et tous les choix de la saisie semi-automatique de `/profile copyto` sur Discord (qui envoie le numéro du profil) échouaient donc.

### Supprimer un profil { #delete-a-profile }

=== "Discord"

    ```
    !profile remove 3                   # Par numéro
    !profile delete work                # Par nom (delete = remove)
    ```

=== "Telegram"

    ```
    /profile remove 3
    ```

Le profil 1 ne peut pas être supprimé.

## Changement automatique { #auto-switching }

Les profils peuvent changer automatiquement selon le jour de la semaine et l'heure. Le bot active le profil correspondant à chaque heure programmée et le laisse actif jusqu'à la prochaine heure programmée.

### Définir les horaires { #setting-times }

`!profile settime` (alias `!profile hours`) définit la programmation de votre profil **actuel** :

=== "Discord"

    ```
    !profile settime mon09:00 tue18:30 weekday09:00 weekend10:00
    !profile settime every08:00          # Passer à ce profil à 08:00 tous les jours
    !profile settime mon09:00,fri17:30   # Des horaires séparés par des virgules fonctionnent aussi
    !profile cleartime                   # Supprimer la programmation de ce profil
    ```

=== "Telegram"

    ```
    /profile settime mon09:00 weekday09:00 weekend10:00
    /profile settime every08:00
    /profile cleartime
    ```

Les horaires indiquent **quand ce profil devient actif**. Indiquez-en autant que vous voulez (séparés par des espaces ou des virgules) ; ils remplacent toute programmation existante de ce profil. Si l'un des horaires est invalide, rien n'est enregistré et la réponse précise lequel pose problème.

### Syntaxe des horaires { #time-spec-grammar }

```
[day[:]]HH[:MM]                  single time       e.g. mon09:00, mon:9, 8:30
[day[:]]HH[:MM]-HH[:MM][/step]   range + step      e.g. weekday:9-17/2, mon07:30-18:00
```

- Le préfixe de jour est facultatif : sans lui, l'horaire s'applique tous les jours.
- Une plage se déclenche à l'heure de début, puis toutes les `step` heures (1 par défaut, 23 au maximum) jusqu'à l'heure de fin incluse. `weekday:9-17/2` se déclenche à 09:00, 11:00, 13:00, 15:00 et 17:00 du lundi au vendredi.
- Une plage ne peut pas passer minuit (la fin doit être après le début).

### Préfixes de jour { #day-prefixes }

| Préfixe | Jours |
|---|---|
| `mon` `tue` `wed` `thu` `fri` `sat` `sun` | Un seul jour |
| `weekday` | Du lundi au vendredi |
| `weekend` | Samedi et dimanche |
| `every` (ou `everyday`) | Les sept jours de la semaine |

Les préfixes anglais sont toujours acceptés ; les préfixes traduits dans votre langue fonctionnent aussi.

### Fuseau horaire { #timezone }

Les programmations suivent le fuseau horaire de votre **position** (`!location`). Si vous n'avez pas défini de position, c'est le `default_timezone` de l'opérateur qui est utilisé ou, à défaut, l'heure locale du serveur. `!profile list` indique le fuseau horaire appliqué et l'heure qu'il y est.

!!! tip
    La même syntaxe d'horaires est utilisée par `!summary quest settime` pour les [résumés d'alertes programmés](summaries.md#setting-a-delivery-schedule).

## Exemple : maison et travail { #example-home-and-work-setup }

=== "Discord"

    ```
    # Le profil 1 est votre profil par défaut : utilisez-le pour la maison
    !profile 1
    !location 40.7128,-74.0060
    !area add queens brooklyn
    !track pikachu iv90

    # Créer et configurer un profil pour le travail (profil 2)
    !profile add work
    !profile work
    !location 40.7580,-73.9855
    !area add manhattan
    !track pikachu iv100 d500

    # Passer de l'un à l'autre
    !profile 1                          # Utiliser les réglages maison
    !profile 2                          # Utiliser les réglages travail
    ```
