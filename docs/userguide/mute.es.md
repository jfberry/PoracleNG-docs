# Silenciar alertas { #muting-alerts }

`!mute` silencia las alertas de un gimnasio, un Pokémon, un área, una Poképarada o una estación concretos, o todas las alertas a la vez, durante un tiempo limitado. A diferencia de `!stop` (que lo pausa todo) y de eliminar una regla de seguimiento, un silencio es **temporal** y tiene un **ámbito** concreto.

!!! note "Los silencios no sobreviven a un reinicio"
    `!mute` siempre está disponible: el administrador no tiene que activar nada. Los silencios se guardan solo en memoria, así que se pierden si Poracle se reinicia; si pasa, vuelve a ejecutar el comando.

## Uso básico { #basic-usage }

=== "Discord"

    ```
    !mute pokemon pikachu                       # Silencia las alertas de Pikachu 1 hora (predeterminado)
    !mute pokemon pikachu duration:30m          # ...durante 30 minutos
    !mute pokemon pikachu duration:2h           # ...durante 2 horas
    !mute gym "Hilltop Gym"                     # Silencia un gimnasio durante 1 hora
    !mute area downtown duration:3h             # Silencia todo en esta área durante 3 horas
    !mute everything duration:1h                # Silencia TODAS las alertas durante 1 hora
    ```

=== "Telegram"

    ```
    /mute pokemon pikachu
    /mute pokemon pikachu duration:30m
    /mute gym "Hilltop Gym"
    /mute area downtown duration:3h
    /mute everything duration:1h
    ```

Si omites `duration:`, el silencio dura 1 hora.

## Ámbitos { #scopes }

El primer argumento indica qué quieres silenciar.

| Ámbito | Argumento | Ejemplo |
|---|---|---|
| `everything` | ninguno | `!mute everything duration:2h` |
| `id:<N>` | el ID de una regla de seguimiento (de `!tracked`) | `!mute id:42` |
| `gym` | nombre o ID del gimnasio | `!mute gym "Hilltop Gym"` |
| `pokemon` | nombre o número de Pokédex del Pokémon | `!mute pokemon pikachu` |
| `area` | un área que puedas elegir (las de `!area list`) | `!mute area downtown` |
| `pokestop` | ID hexadecimal de la Poképarada | `!mute pokestop abc123def456` |
| `station` | ID de la estación de combates Max | `!mute station 789...` |

Hay una forma abreviada para el caso más habitual: si el primer argumento no es una palabra de ámbito conocida, `!mute` da por hecho que te refieres a `pokemon`:

```
!mute pikachu              # igual que: !mute pokemon pikachu
!mute pikachu duration:2h  # igual que: !mute pokemon pikachu duration:2h
```

### Silenciar una sola regla de seguimiento { #muting-one-tracking-rule }

`!mute id:<N>` silencia las alertas que genera una única regla de seguimiento, sin tocar tus otras reglas para el mismo Pokémon, gimnasio o área. Los ID de las reglas aparecen en `!tracked`.

Los ID se numeran por separado para cada tipo de alerta, así que `id:42` puede ser a la vez una regla de incursión y una de misiones. Si un `!mute id:42` normal coincide con más de una de tus reglas, se rechaza y se indican los tipos; usa entonces `!raid mute id:42` o `!mute raid id:42`. `!unmute` funciona igual (5.4+).

En 5.4+, al editar una regla se conserva su ID. Si vuelves a ejecutar un comando de seguimiento con filtros nuevos (`!track pikachu iv:90` y después `!track pikachu iv:90 d:500`), se actualiza la regla existente, así que el silencio de esa regla, un `id:N` que recuerdes y los botones para silenciar o cancelar la suscripción de las alertas ya enviadas siguen apuntando a ella. En versiones anteriores, la regla editada recibía un ID nuevo y el silencio que tuviera de antes dejaba de funcionar.

=== "Discord"

    ```
    !mute id:42                                 # Silencia la regla 42 durante 1 hora
    !mute id:42 duration:3h
    !mute raid id:17                            # Indica a qué tipo de regla pertenece el ID
    ```

=== "Telegram"

    ```
    /mute id:42
    /mute raid id:17
    ```

## Formato de la duración { #duration-syntax }

La duración se tiene que indicar como `duration:<value>`. Un `2h` a secas no se entiende.

| Formato | Significado |
|---|---|
| `90s` | segundos |
| `30m` | minutos |
| `2h` | horas |
| `1h30m` | unidades combinadas (cualquier duración al estilo de Go) |
| `7d` | solo días enteros: `d` no se puede combinar con otras unidades (`1d12h` se rechaza; usa `36h`) |

La unidad es obligatoria: `duration:30` se rechaza. Si omites `duration:` por completo, el silencio dura 1 hora.

## Alias por tipo { #per-type-aliases }

Los comandos de seguimiento (`!track`, `!raid`, `!egg`, `!quest`, `!invasion` / `!incident`, `!lure`, `!nest`, `!gym`, `!fort`, `!maxbattle`) aceptan `mute` / `unmute` como primer argumento. Lo que venga después se trata exactamente igual que en `!mute` / `!unmute`, así que funcionan todos los ámbitos:

=== "Discord"

    ```
    !raid mute id:17 duration:2h                # igual que: !mute id:17 duration:2h
    !track mute id:45                           # igual que: !mute id:45
    !raid mute gym "Hilltop Gym"                # igual que: !mute gym "Hilltop Gym"
    !invasion mute pokestop abc123def456        # igual que: !mute pokestop abc123def456
    !maxbattle mute station 789...              # igual que: !mute station 789...
    !raid mute everything duration:1h           # igual que: !mute everything duration:1h
    !track mute pikachu                         # igual que: !mute pokemon pikachu
    !raid mute mewtwo                           # igual que: !mute pokemon mewtwo
    !gym mute "Hilltop Gym"                     # igual que: !mute gym "Hilltop Gym"
    !raid unmute gym "Hilltop Gym"              # igual que: !unmute gym "Hilltop Gym"
    ```

=== "Telegram"

    ```
    /raid mute id:17 duration:2h
    /track mute id:45
    /raid mute gym "Hilltop Gym"
    /track mute pikachu
    /gym mute "Hilltop Gym"
    ```

La palabra del tipo no acota el silencio: `!raid mute gym "Hilltop Gym"` silencia todas las alertas de ese gimnasio, no solo las de incursiones. Sin palabra de ámbito, `!gym mute <name>` silencia un gimnasio, mientras que `!fort mute`, `!track mute` y los demás tipos silencian un Pokémon (la misma forma abreviada que `!mute <pokemon>`).

!!! note "5.4+"
    Antes de la 5.4 solo funcionaban `!<type> mute id:<N>`, `!track mute <pokemon>` y `!gym mute <gym>`. Los demás ámbitos después de la palabra del tipo (`!raid mute gym …`, `!invasion mute pokestop …`) se interpretaban como el nombre de un Pokémon, y `!track mute id:N` no silenciaba la regla.

## Botones para silenciar { #mute-buttons }

Algunas alertas pueden incluir también un botón **"Mute this gym (1h)"** (silenciar este gimnasio 1 h) o similar; al hacer clic, se ejecuta por ti el comando `!mute` correspondiente. El administrador tiene que activar los botones; consulta [Plantillas de alertas (DTS)](../configuration/dtsadvanced.md#interactive-buttons).

Los administradores también pueden añadir un botón **Unsubscribe** (cancelar la suscripción), que borra de forma permanente las reglas de seguimiento que generaron esa alerta en lugar de silenciarlas (5.4+ para alertas de Pokémon y de forts).

## Quitar un silencio antes de tiempo { #removing-a-mute-early }

=== "Discord"

    ```
    !unmute pokemon pikachu                     # Quita el silencio de Pikachu
    !unmute gym "Hilltop Gym"                   # Quita el silencio de un gimnasio
    !unmute area downtown                       # Quita el silencio de un área
    !unmute id:42                               # Quita el silencio de una regla
    !unmute everything                          # Quita todos tus silencios activos
    !unmute all                                 # Igual que 'everything'
    ```

=== "Telegram"

    ```
    /unmute pokemon pikachu
    /unmute everything
    ```

Los nombres de área no distinguen entre mayúsculas y minúsculas, así que `!unmute area downtown` termina un silencio creado con `!mute area Downtown` (5.4+; en versiones anteriores había que escribir el nombre exactamente como se muestra, con sus mayúsculas y minúsculas).

Los silencios caducados se limpian solos: solo necesitas `!unmute` para terminar uno antes de tiempo.

## Ver los silencios activos { #viewing-active-mutes }

`!tracked` lista tus silencios activos junto con tus reglas de seguimiento, con el tiempo que le queda a cada uno.

=== "Discord"

    ```
    !tracked
    ```

=== "Telegram"

    ```
    /tracked
    ```

## En qué se diferencia de las alternativas { #how-mute-differs-from-the-alternatives }

| Cuando quieras... | Usa |
|---|---|
| Silenciar una especie o un gimnasio unas horas | `!mute` |
| Pausarlo todo indefinidamente | `!stop` |
| Dejar de recibir una especie para siempre | `!untrack <pokemon>` |
| Dejar de recibir alertas de una zona que ya no te interesa | `!area remove <area>` |

## Comandos relacionados { #related-commands }

- [`!stop` / `!start`](commands.md#registration-status): pausa indefinida de todas las alertas.
- [`!tracked`](commands.md#registration-status): revisa las reglas de seguimiento y los silencios activos.
- [Plantillas de alertas (DTS): botones interactivos](../configuration/dtsadvanced.md#interactive-buttons): los administradores pueden añadir a las alertas botones para silenciar con un clic.
