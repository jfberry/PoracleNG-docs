# Inscription { #registration }

Avant de pouvoir recevoir des alertes, vous devez vous inscrire auprès du bot PoracleNG.

## Discord { #discord }

### Étape 1 : s'inscrire { #step-1-register }

Allez dans le salon d'inscription (créé par votre admin) et tapez :

```
!poracle
```

Le bot vous répond pour confirmer votre inscription.

### Étape 2 : ouvrir un message privé { #step-2-start-a-dm }

Cliquez sur le nom du bot pour ouvrir une conversation privée. C'est en message privé avec le bot que vous configurerez vos suivis.

### Étape 3 : définir votre position { #step-3-set-your-location }

Dans votre conversation privée avec le bot, ajoutez une zone ou une position :

```
!area add downtown
```

Ou définissez une position précise :

```
!location 40.7128,-74.0060
```

Vous pouvez maintenant commencer à suivre ce qui vous intéresse ! Consultez [Zones et position](areas.md) pour plus de détails.

Les nouveaux utilisateurs commencent sur le [profil](profiles.md) 1.

## Telegram { #telegram }

### Étape 1 : s'inscrire dans le groupe { #step-1-register-in-the-group }

Rejoignez le groupe d'inscription (créé par votre admin) et tapez :

```
/poracle
```

### Étape 2 : démarrer le bot { #step-2-start-the-bot }

Cliquez sur le nom du bot et appuyez sur **Démarrer** (ou envoyez `/start`). C'est indispensable pour que le bot puisse vous envoyer des messages privés.

!!! important
    Vous devez cliquer sur « Démarrer » dans une conversation privée avec le bot. Tant que vous ne l'avez pas fait, le bot ne peut pas vous écrire.

### Étape 3 : définir votre position { #step-3-set-your-location_1 }

Dans votre conversation privée avec le bot :

```
/area add downtown
```

Ou définissez une position précise :

```
/location 40.7128,-74.0060
```

## Inscription automatique { #auto-registration }

Si votre admin a configuré l'inscription automatique :

- **Discord** : les utilisateurs ayant certains rôles sont inscrits automatiquement dès qu'ils reçoivent le rôle
- **Telegram** : si `register_on_start = true`, envoyer `/start` au bot vous inscrit automatiquement

## Vérifier votre statut { #checking-your-status }

Vérifiez que vous êtes bien inscrit et consultez vos réglages actuels :

=== "Discord"

    ```
    !tracked
    ```

=== "Telegram"

    ```
    /tracked
    ```

## Se désinscrire { #unregistering }

Pour supprimer votre inscription et toutes vos données de suivi :

=== "Discord"

    ```
    !unregister
    ```

=== "Telegram"

    ```
    /unregister
    ```

!!! warning
    La désinscription supprime tous vos suivis et tous vos profils. Cette action est irréversible.
