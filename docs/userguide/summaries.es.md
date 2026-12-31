# Resúmenes de alertas { #alert-summaries }

Los resúmenes de alertas te permiten recibir mensajes **agrupados y programados** en lugar de una alerta por evento. Marca una regla de seguimiento con la palabra clave `summary` y los eventos que coincidan irán a tu cola personal; el comando `!summary` controla cuándo se envía esa cola y cómo se agrupa.

!!! note "Por ahora, solo misiones"
    De momento, solo se pueden marcar para entrega en resumen las reglas de `!quest`. El comando `!summary` recibe un tipo de alerta, y `quest` es el único valor válido por ahora. Es posible que futuras versiones amplíen la entrega en resumen a otros tipos de alerta; la sintaxis de esta página está pensada para seguir funcionando cuando se añadan.

## Activar el resumen en una regla { #opting-a-rule-in }

Añade `summary` a cualquier regla de `!quest` al crearla:

=== "Discord"

    ```
    !quest pikachu summary              # Misiones con encuentro de Pikachu, en cola
    !quest rare candy summary           # Misiones de Caramelo Raro, en cola
    !quest energy summary               # Todas las misiones de megaenergía, en cola
    ```

=== "Telegram"

    ```
    /quest pikachu summary
    /quest rare candy summary
    ```

`!tracked` muestra `summary` junto a cada regla que lo tiene activado. Consulta [Seguimiento de misiones](quests.md#buffered-summary-delivery) para saber más sobre el aspecto de los mensajes de misiones agrupados.

Para dejar de usar la entrega en resumen en una regla, vuelve a crearla sin `summary`, o elimínala y añádela de nuevo.

## Establecer un horario de entrega { #setting-a-delivery-schedule }

`!summary <alert-type> settime <times>` establece cuándo se envían los eventos en cola. Las horas son horas de reloj normales; a cada una de ellas se vacía la cola, se agrupa por recompensa y se envía. Si indicas horas nuevas, se sustituye todo el horario anterior (no se combinan).

=== "Discord"

    ```
    !summary quest settime mon07:30 weekday07:30 weekend10:00
    !summary quest settime every08:00            # Una vez al día, a las 08:00, todos los días
    !summary quest settime mon9 wed18 fri20      # Dos puntos y minutos opcionales → mon09:00, wed18:00, fri20:00
    ```

=== "Telegram"

    ```
    /summary quest settime mon07:30 weekday07:30 weekend10:00
    /summary quest settime every08:00
    ```

Las horas se pueden separar con espacios o comas (`mon07:30,weekend10:00`). Si alguna no es válida, no se guarda nada y la respuesta indica cuál ha fallado.

### Formato de las horas { #time-spec-grammar }

```
[day[:]]HH[:MM]                  single time       e.g. mon07:30, weekday:7, 8:30
[day[:]]HH[:MM]-HH[:MM][/step]   range + step      e.g. weekday:9-17/2, every08:00-20:00/4
```

- El prefijo de día es opcional: si no lo pones, la hora se aplica todos los días.
- Un rango se activa a la hora de inicio y después cada `step` horas (1 de forma predeterminada, 23 como máximo) hasta la hora de fin, incluida. `weekday:9-17/2` envía la cola a las 09:00, 11:00, 13:00, 15:00 y 17:00 de lunes a viernes.
- Los rangos no pueden pasar de medianoche (la hora de fin tiene que ser posterior a la de inicio).

=== "Discord"

    ```
    !summary quest settime weekday:9-17/2 weekend10:00
    ```

=== "Telegram"

    ```
    /summary quest settime weekday:9-17/2 weekend10:00
    ```

### Prefijos de día { #day-prefixes }

| Prefijo | Días |
|---|---|
| `mon` `tue` `wed` `thu` `fri` `sat` `sun` | Un solo día |
| `weekday` | De lunes a viernes |
| `weekend` | Sábado y domingo |
| `every` (o `everyday`) | Los siete días |

Indica tantas horas como quieras en un mismo comando; entre todas forman el horario de la semana completa.

### Zona horaria { #timezone }

Las horas se evalúan en la zona horaria de tu **ubicación** (`!location`). Si no has establecido ninguna, se usa el `default_timezone` del administrador y, en su defecto, la hora local del servidor. `!summary quest` muestra qué zona horaria se aplica y qué hora es allí.

## Consultar tu horario { #checking-your-schedule }

`!summary <alert-type>` sin más argumentos muestra tu horario actual y cuántos eventos hay en cola en ese momento.

=== "Discord"

    ```
    !summary quest
    ```

=== "Telegram"

    ```
    /summary quest
    ```

Con los comandos de barra de Discord, es `/summary quest show`.

## Borrar el horario { #clearing-the-schedule }

=== "Discord"

    ```
    !summary quest cleartime
    ```

=== "Telegram"

    ```
    /summary quest cleartime
    ```

Elimina todas las horas de entrega. Las nuevas coincidencias se siguen guardando en cola, pero no se envían automáticamente. Puedes enviarlas a mano con `!summary quest now`.

## Enviar la cola ahora { #flushing-the-buffer-now }

`!summary <alert-type> now` envía inmediatamente todo lo que haya en cola para ese tipo de alerta, sin tener en cuenta el horario. El horario en sí no cambia.

=== "Discord"

    ```
    !summary quest now
    ```

=== "Telegram"

    ```
    /summary quest now
    ```

Es útil cuando quieres ver qué hay en cola sin esperar a la próxima hora programada.

## Cómo funciona la agrupación { #how-grouping-works }

Cuando se envía la cola, las entradas se agrupan por recompensa: todas las Poképaradas que ofrecen la misma recompensa forman un solo mensaje, con un mapa con varios marcadores. Por ejemplo, si diez Poképaradas distintas dan Caramelos Raros a lo largo de la mañana, recibirás un único mensaje «Caramelo Raro ×10» a las 07:30 en lugar de diez alertas separadas.

Si un grupo de recompensa es demasiado grande para un solo embed de Discord, se divide en mensajes consecutivos: cada parte lleva su propio mapa, solo con las Poképaradas de esa parte, y el encabezado indica, por ejemplo, `(1/3)`.

## Qué pasa si el bot se reinicia { #restart-safety }

La cola se guarda en disco cuando el bot se apaga y se vuelve a cargar al arrancar, así que no perderás los eventos en cola en un reinicio normal. Las entradas caducadas (por ejemplo, misiones que ya han desaparecido) se descartan de la cola automáticamente.

## Consejos { #tips }

- Combina `summary` con los filtros normales: `!quest rare candy summary d2000` guarda en cola las misiones de Caramelo Raro a menos de 2 km de ti.
- Va muy bien recibir un resumen al empezar a jugar: `!summary quest settime weekday17:30 weekend09:00` cubre de una vez las tardes de lunes a viernes después del trabajo y las mañanas del fin de semana.
- Usa `!summary quest now` una vez después de `settime` para confirmar qué enviará tu horario.

## Comandos relacionados { #related-commands }

- [`!quest`](quests.md): seguimiento de misiones, incluida la palabra clave `summary`.
- [`!profile settime`](profiles.md#auto-switching): el cambio automático de perfil usa el mismo formato de horas.
