# Zones et positions { #areas-locations }

Chaque alerte a besoin d'au moins un de ces deux éléments : un abonnement à une **zone** (une région délimitée par votre admin) ou une **position** (un point à partir duquel la distance est mesurée). La plupart des règles de suivi utilisent l'un ou l'autre ; les utilisateurs avancés peuvent faire une exception règle par règle avec `area:` ou `location:`.

## Zones { #areas }

Les zones sont des secteurs géographiques prédéfinis par votre admin. S'abonner à une zone, c'est dire à Poracle « je veux des alertes dans ce secteur ».

### Lister les zones disponibles { #list-available-areas }

=== "Discord"

    ```
    !area list
    ```

=== "Telegram"

    ```
    /area list
    ```

Affiche toutes les zones configurées par l'admin que vous avez le droit d'utiliser.

### Ajouter une zone { #add-an-area }

=== "Discord"

    ```
    !area add downtown                  # Ajouter une seule zone
    !area add downtown uptown midtown   # En ajouter plusieurs
    ```

=== "Telegram"

    ```
    /area add downtown
    /area add downtown uptown midtown
    ```

### Supprimer une zone { #remove-an-area }

=== "Discord"

    ```
    !area remove downtown               # En supprimer une
    !area remove downtown uptown        # En supprimer plusieurs
    ```

=== "Telegram"

    ```
    /area remove downtown
    /area remove downtown uptown
    ```

!!! note
    `!area clear` n'existe pas : `clear` serait pris pour un nom de zone. Pour abandonner toutes vos zones, énumérez-les après `!area remove`.

Les noms de zone contenant des espaces s'écrivent avec des tirets bas (`!area add city_centre`) ou des guillemets (`!area add "city centre"`). `!area <names>` sans sous-commande ajoute aussi des zones : `!area downtown uptown` revient donc au même que `!area add downtown uptown`.

Votre admin peut limiter le nombre de zones que vous pouvez choisir (5.4+). Si un ajout vous fait dépasser la limite, aucune des nouvelles zones n'est ajoutée ; supprimez-en d'abord avec `!area remove`. La même limite s'applique au nombre de noms dans `area:` sur une règle de suivi.

### Voir vos zones { #view-your-areas }

=== "Discord"

    ```
    !area                               # Vos zones actuelles (et le mode d'emploi)
    !tracked area                       # Uniquement vos zones actuelles
    !tracked                            # Zones + toutes les règles de suivi + sourdines actives
    ```

=== "Telegram"

    ```
    /area
    /tracked area
    /tracked
    ```

### Afficher les zones sur une carte { #show-areas-on-a-map }

Si l'opérateur a configuré un fournisseur de cartes statiques, Poracle peut dessiner vos zones :

=== "Discord"

    ```
    !area show                          # Une carte par zone sélectionnée
    !area show downtown uptown          # Carte de zones précises
    !area show d500                     # Un cercle de 500 m autour de votre position
    !area overview                      # Toutes vos zones sur une seule carte, une couleur par zone
    !area overview downtown uptown      # Vue d'ensemble de zones précises
    ```

=== "Telegram"

    ```
    /area show
    /area show downtown uptown
    /area show d500
    /area overview
    /area overview downtown uptown
    ```

## Position { #location }

Votre **position par défaut** est un point unique (latitude/longitude) utilisé par toutes les règles de suivi ayant un filtre de distance (`d:500` = à moins de 500 mètres de votre position par défaut).

### Définir votre position par défaut { #set-your-default-location }

=== "Discord"

    ```
    !location 40.7128,-74.0060          # Par coordonnées
    !location 40.7128, -74.0060         # Les espaces autour de la virgule sont acceptés (copier-coller depuis Google Maps)
    !location 10 Downing Street, London # Par adresse (l'opérateur doit avoir configuré un géocodeur)
    ```

=== "Telegram"

    ```
    /location 40.7128,-74.0060
    /location 40.7128, -74.0060
    /location 10 Downing Street, London
    ```

Sur Telegram, vous pouvez aussi envoyer votre position depuis l'application mobile pour en faire votre position par défaut.

### Vérifier / effacer { #check-clear }

=== "Discord"

    ```
    !location                           # Afficher votre position par défaut actuelle
    !location remove default            # Effacer la position par défaut
    ```

=== "Telegram"

    ```
    /location
    /location remove default
    ```

## Positions enregistrées (nommées) { #named-saved-locations }

En plus de votre position par défaut, vous pouvez enregistrer des **positions nommées** et y faire référence règle par règle. C'est pratique si vous voulez que certaines alertes soient calculées depuis chez vous, d'autres depuis le travail et d'autres depuis une location de vacances, sans changer de profil.

### Enregistrer une position { #save-a-named-location }

=== "Discord"

    ```
    !location add Home 51.5074,-0.1278          # Par coordonnées
    !location add Home Canterbury               # Par adresse (nécessite un géocodeur)
    !location add "Holiday Home" santa monica   # Les noms en plusieurs mots demandent des guillemets
    ```

=== "Telegram"

    ```
    /location add Home 51.5074,-0.1278
    /location add Home Canterbury
    /location add "Holiday Home" santa monica
    ```

### Lister, afficher, supprimer { #list-show-remove }

=== "Discord"

    ```
    !location list                              # Position par défaut + toutes les positions enregistrées
    !location show Home                         # Coordonnées + adresse d'une position enregistrée
    !location show default                      # ...ou de la position par défaut
    !location remove Home                       # Supprimer (refusé si une règle de suivi l'utilise)
    ```

=== "Telegram"

    ```
    /location list
    /location show Home
    /location remove Home
    ```

Poracle refuse de supprimer une position enregistrée tant qu'une règle de suivi l'utilise ; le message d'erreur énumère les règles concernées pour que vous puissiez d'abord les modifier.

## Exceptions par règle { #per-rule-overrides }

Les mots-clés `location:` et `area:` permettent à une règle de suivi donnée de remplacer vos réglages par défaut.

Toutes les commandes de suivi (`!track`, `!raid`, `!egg`, `!quest`, `!incident`, `!lure`, `!nest`, `!gym`, `!fort`, `!maxbattle`) peuvent ainsi remplacer, règle par règle, le filtre de zone ou de position par défaut.

### `location:<name>` { #locationname }

Utilise une position enregistrée comme point central pour calculer la distance de cette règle. Nécessite `d:` dans la même règle.

=== "Discord"

    ```
    !track pikachu d:500 location:Home          # À moins de 500 m de "Home" au lieu de votre position par défaut
    !raid level:5 d:1000 location:Work          # Raids de niveau 5 à moins de 1 km de "Work"
    ```

=== "Telegram"

    ```
    /track pikachu d:500 location:Home
    /raid level:5 d:1000 location:Work
    ```

### `area:<name>[,<name>...]` { #areanamename }

Limite cette règle à une ou plusieurs zones précises, à la place de celles que vous avez ajoutées avec `!area add`. Vous devez avoir le droit de sélectionner ces zones (la même liste que `!area list`). Répéter une zone (`area:london area:paris,london`) est sans conséquence : chaque zone n'est enregistrée qu'une fois.

=== "Discord"

    ```
    !track pikachu area:london,paris            # Cette règle ne s'applique qu'à London ou Paris
    !quest rare_candy area:city_centre          # Quêtes à Super Bonbon, uniquement dans la zone city centre
    ```

=== "Telegram"

    ```
    /track pikachu area:london,paris
    /quest rare_candy area:city_centre
    ```

### Combinaisons interdites { #mutual-exclusion-rules }

Ces paramètres obéissent à des règles de combinaison strictes :

| Combinaison | Acceptée ? |
|---|---|
| `d:` seul (utilise votre position par défaut) | oui |
| `d:` + `location:<name>` (distance depuis une position enregistrée) | oui |
| `area:<name>` seul (limite à ces zones) | oui |
| `d:` + `area:` | **rejetée** : les filtres de distance et de zone s'excluent mutuellement |
| `area:` + `location:` | **rejetée** : c'est l'un ou l'autre |
| `location:` seul (sans `d:`) | **rejetée** : `location:` nécessite `d:` |

Si l'opérateur a défini une `default_distance`, elle s'applique aux règles qui n'ont pas de `d:`, mais jamais aux règles avec `area:` : les règles `area:` ne sont donc pas rejetées à cause de l'incompatibilité distance/zone ci-dessus.

### Voir les exceptions dans `!tracked` { #seeing-the-overrides-on-tracked }

`!tracked` affiche `@ <label>` et `in <areas>` à côté de chaque règle qui utilise une exception :

```
!track pikachu d:500 location:Home
    → on !tracked:  pikachu  d:500 @ Home

!track pikachu area:london,paris
    → on !tracked:  pikachu  in london,paris
```

## Comment zones, position et distance interagissent { #how-areas-location-and-distance-interact }

Sans exception, le bot choisit l'un de ces trois modes pour chaque règle :

| Règle | Mode |
|---|---|
| Contient `d:<n>` | Distance depuis votre **position par défaut** |
| Ne contient ni `d:` ni `area:` | S'applique dans toutes les zones ajoutées avec `!area add` |
| Contient `area:<name>` | S'applique uniquement dans cette zone (ignore vos zones par défaut) |
| Contient `d:<n> location:<name>` | Distance depuis la **position enregistrée** au lieu de celle par défaut |

Vous pouvez mélanger les modes d'une règle à l'autre : un groupe de règles basées sur la distance depuis chez vous, un autre limité à une zone précise, le tout sur le même profil.

### Exemple : configuration combinée { #example-combined-setup }

=== "Discord"

    ```
    !area add downtown                          # Zone par défaut des règles basées sur les zones
    !location 40.7128,-74.0060                  # Position par défaut des règles de distance
    !location add Work 40.7580,-73.9855         # Enregistrer une deuxième position

    !track pikachu iv:90                         # Pikachu à 90 % d'IV ou plus dans downtown
    !track pikachu iv:100 d:500                  # Pikachu parfait à moins de 500 m de la position par défaut
    !track gible iv:100 d:1000 location:Work     # Griknot parfait à moins de 1 km de Work
    !raid level:5 area:financial_district        # Raids de niveau 5 limités à une zone
    ```

=== "Telegram"

    ```
    /area add downtown
    /location 40.7128,-74.0060
    /location add Work 40.7580,-73.9855

    /track pikachu iv:90
    /track pikachu iv:100 d:500
    /track gible iv:100 d:1000 location:Work
    /raid level:5 area:financial_district
    ```

## API REST { #rest-api }

Les positions enregistrées et les exceptions par règle sont aussi accessibles en HTTP : consultez le document [`API.md`](https://github.com/jfberry/PoracleNG/blob/main/API.md) du dépôt PoracleNG pour la liste complète des points d'accès (`GET /api/humans/{id}/locations`, `POST /api/humans/{id}/locations/add`, `POST /api/humans/{id}/locations/{label}/delete`).
