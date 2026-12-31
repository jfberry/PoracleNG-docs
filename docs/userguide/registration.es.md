# Registro { #registration }

Antes de poder recibir alertas, tienes que registrarte en el bot PoracleNG.

## Discord { #discord }

### Paso 1: regístrate { #step-1-register }

Ve al canal de registro (el que haya configurado tu administrador) y escribe:

```
!poracle
```

El bot responderá para confirmar tu registro.

### Paso 2: abre un mensaje directo { #step-2-start-a-dm }

Haz clic en el nombre del bot para abrir un mensaje directo. Ahí, en los mensajes directos con el bot, configurarás tus preferencias de seguimiento.

### Paso 3: configura dónde estás { #step-3-set-your-location }

En el mensaje directo con el bot, configura un área o una ubicación:

```
!area add downtown
```

O establece una ubicación concreta:

```
!location 40.7128,-74.0060
```

¡Ya puedes empezar a rastrear! Consulta [Áreas y ubicación](areas.md) para más detalles.

Los usuarios nuevos empiezan en el [perfil](profiles.md) 1.

## Telegram { #telegram }

### Paso 1: regístrate en el grupo { #step-1-register-in-the-group }

Únete al grupo de registro (el que haya configurado tu administrador) y escribe:

```
/poracle
```

### Paso 2: inicia el bot { #step-2-start-the-bot }

Haz clic en el nombre del bot y pulsa **Iniciar** (o envía `/start`). Es necesario para que el bot pueda enviarte mensajes directos.

!!! important
    Tienes que pulsar «Iniciar» en un chat privado con el bot. Hasta que no lo hagas, el bot no podrá escribirte.

### Paso 3: configura dónde estás { #step-3-set-your-location_1 }

En tu chat privado con el bot:

```
/area add downtown
```

O establece una ubicación concreta:

```
/location 40.7128,-74.0060
```

## Registro automático { #auto-registration }

Si tu administrador ha configurado el registro automático:

- **Discord**: los usuarios con determinados roles quedan registrados automáticamente al recibir el rol
- **Telegram**: si `register_on_start = true`, basta con enviar `/start` al bot para quedar registrado

## Comprobar tu estado { #checking-your-status }

Comprueba que tu registro está hecho y consulta tu configuración actual:

=== "Discord"

    ```
    !tracked
    ```

=== "Telegram"

    ```
    /tracked
    ```

## Darse de baja { #unregistering }

Para eliminar tu registro y todos tus datos de seguimiento:

=== "Discord"

    ```
    !unregister
    ```

=== "Telegram"

    ```
    /unregister
    ```

!!! warning
    Al darte de baja se borran todas tus suscripciones de seguimiento y todos tus perfiles. Esta acción no se puede deshacer.
