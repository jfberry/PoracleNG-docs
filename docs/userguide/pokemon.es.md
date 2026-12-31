# Seguimiento de Pokémon { #pokemon-tracking }

Rastrea apariciones de Pokémon salvajes con filtros personalizables de IV, nivel, PC, puesto PVP, rareza y mucho más.

## Sintaxis de los filtros { #filter-syntax }

Todos los filtros tienen el formato `key:value`; por ejemplo, `iv:90`, `cp:2000-3000`, `d:500`. Los **rangos** se escriben `low-high` (por ejemplo, `iv:90-100`, `level:25-35`) y son la forma recomendada de fijar a la vez un mínimo y un máximo.

Un mínimo con dos puntos (`iv:99` para decir «al menos 99 % de IV») es correcto y habitual; el rango es simplemente lo que usas cuando también quieres un límite superior. Usa siempre `iv:90-100` en lugar de `miniv:90 maxiv:100`: el rango se lee mejor y es más fácil de editar.

!!! note "Los formatos antiguos siguen funcionando"
    La sintaxis antigua (`iv90`, `cp2000`, `d500`, `maxiv50`) se sigue aceptando, pero en la documentación y los ejemplos se usa siempre el formato con dos puntos y rangos. Si creas scripts, es mejor que uses el formato con dos puntos de ahora en adelante.

## Uso básico { #basic-usage }

=== "Discord"

    ```
    !track <pokemon_name> [options...]
    ```

=== "Telegram"

    ```
    /track <pokemon_name> [options...]
    ```

## Ejemplos { #examples }

### Rastrear un Pokémon concreto { #track-a-specific-pokemon }

=== "Discord"

    ```
    !track pikachu
    !track 25
    ```

=== "Telegram"

    ```
    /track pikachu
    /track 25
    ```

Puedes usar el nombre del Pokémon o su número de Pokédex.

### Rastrear con filtro de IV { #track-with-iv-filter }

=== "Discord"

    ```
    !track pikachu iv:90          # IV del 90 % o más
    !track pikachu iv:90-100      # IV entre el 90 % y el 100 %
    !track gible iv:0             # IV del 0 % (nundo)
    ```

=== "Telegram"

    ```
    /track pikachu iv:90
    /track pikachu iv:90-100
    /track gible iv:0
    ```

### Rastrear por nivel y PC { #track-by-level-and-cp }

=== "Discord"

    ```
    !track pikachu level:35              # Nivel 35 o más
    !track pikachu level:30-35           # Del nivel 30 al 35
    !track pikachu cp:2000               # 2000 PC o más
    !track pikachu cp:2000-3000          # Entre 2000 y 3000 PC
    ```

=== "Telegram"

    ```
    /track pikachu level:35
    /track pikachu level:30-35
    /track pikachu cp:2000
    ```

### Rastrear por estadísticas individuales { #track-by-individual-stats }

=== "Discord"

    ```
    !track pikachu atk:15                       # Ataque 15
    !track pikachu atk:15 def:15 sta:15         # IV perfectos (estadísticas concretas)
    !track pikachu atk:0 def:0 sta:0            # Nundo (todas las estadísticas a 0)
    !track pikachu atk:13-15 def:13-15 sta:13-15 # Rangos casi perfectos
    ```

=== "Telegram"

    ```
    /track pikachu atk:15
    /track pikachu atk:15 def:15 sta:15
    ```

### Rastrear por distancia { #track-by-distance }

=== "Discord"

    ```
    !track pikachu iv:100 d:500          # A menos de 500 m de tu ubicación predeterminada
    !track pikachu iv:90 d:2000          # A menos de 2 km
    !track pikachu iv:100 d:500 location:Work  # A 500 m de tu ubicación guardada "Work"
    ```

=== "Telegram"

    ```
    /track pikachu iv:100 d:500
    /track pikachu iv:90 d:2000
    ```

!!! note
    Para rastrear por distancia tienes que haber establecido una ubicación con `!location`. Consulta [Áreas y ubicaciones](areas.md) para saber más sobre la ubicación predeterminada, las guardadas y los ajustes por regla.

### Rastrear en áreas concretas { #track-in-specific-areas }

=== "Discord"

    ```
    !track pikachu iv:100 area:downtown          # Limitado a un área
    !track pikachu iv:100 area:downtown,uptown   # O a varias
    ```

=== "Telegram"

    ```
    /track pikachu iv:100 area:downtown,uptown
    ```

`area:` y `d:` son incompatibles entre sí: consulta [Ajustes por regla](areas.md#per-rule-overrides).

### Rastrear todo { #track-everything }

=== "Discord"

    ```
    !track everything iv:100             # Todos los Pokémon con 100 % de IV
    !track everything iv:0               # Todos los nundos
    !track everything level:35           # Todos los de nivel 35 o más
    ```

=== "Telegram"

    ```
    /track everything iv:100
    /track everything iv:0
    /track everything level:35
    ```

!!! warning
    Para evitar avalanchas de alertas, los usuarios que no son administradores no pueden usar `!track everything` sin filtros.

    El bot comprueba que haya un filtro que de verdad reduzca el conjunto: IV, PC, nivel, ATK/DEF/STA, liga PVP, tipo, generación, género, distancia, tiempo o `costume:` son válidos. Estos **no** bastan por sí solos:

    - `form:`, `template:`, `clean` / `edit`
    - `size:m` / `rarity:common` (o un rango que los incluya), porque esas clases abarcan la mayoría de las apariciones. Un filtro de tamaño o rareza que *excluya* la clase común (por ejemplo, `size:xxl`, `rarity:3-5`) sí es válido.

### Rastrear por tipo { #track-by-type }

Los nombres de tipo acotan `everything` o una lista de Pokémon indicados; por sí solos **no** sirven para seleccionar Pokémon. `!track dragon iv:90` (sin Pokémon ni `everything`) no coincide con nada y responde con un error.

=== "Discord"

    ```
    !track everything dragon iv:90             # Todos los de tipo dragón con 90 % de IV o más
    !track everything water fire iv:100        # Todos los de tipo agua y fuego con 100 % de IV
    !track dratini+ charmander+ dragon iv:90   # Solo los de tipo dragón de estas líneas evolutivas
    ```

=== "Telegram"

    ```
    /track everything dragon iv:90
    /track everything water fire iv:100
    ```

Si usas un tipo (o `gen:`) con `everything`, se guarda una regla por cada especie que coincide, en lugar de una única regla general.

### Rastrear por generación { #track-by-generation }

Igual que los tipos, `gen:` acota `everything` (o una lista de Pokémon indicados); no sirve para seleccionar por sí solo.

=== "Discord"

    ```
    !track everything gen:1 iv:100       # Todos los de 1.ª generación con 100 % de IV
    !track everything gen:4 iv:90        # Todos los de 4.ª generación con 90 % o más
    ```

=== "Telegram"

    ```
    /track everything gen:1 iv:100
    ```

### Rastrear por forma { #track-by-form }

=== "Discord"

    ```
    !track pikachu form:libre            # Forma concreta
    !track castform form:sunny
    !track vulpix form:alolan
    ```

=== "Telegram"

    ```
    /track pikachu form:libre
    ```

`form:` también funciona con `everything`: `!track everything form:alola iv:90` crea una regla por cada especie que tiene forma de Alola. Los nombres de forma de varias palabras se pueden escribir con espacios o guiones bajos. Usa `!info <pokemon>` (o `!info <pokemon> forms` para la lista completa) para ver los nombres; las formas vistas recientemente aparecen primero. Si el nombre de la forma es desconocido, se rechaza en lugar de ignorarse sin avisar.

### Rastrear por disfraz { #track-by-costume }

=== "Discord"

    ```
    !track pikachu costume:holiday_2016  # Solo ese disfraz
    !track pikachu costume:5             # Disfraz por ID
    !track pikachu costume:0             # Solo Pokémon SIN disfraz
    !track everything costume:5 iv:90    # Cualquier especie con el disfraz 5
    ```

=== "Telegram"

    ```
    /track pikachu costume:holiday_2016
    /track pikachu costume:0
    ```

Sin `costume:`, una regla coincide con cualquier disfraz (o con ninguno). `costume:0` significa «sin disfraz». Usa `!info costumes` para ver la lista completa de ID y nombres, o `!info <pokemon> costumes` para ver los disfraces vistos recientemente en esa especie. Un nombre de disfraz desconocido se rechaza.

### Rastrear por rareza { #track-by-rarity }

=== "Discord"

    ```
    !track everything rarity:4           # Pokémon muy raros
    !track everything rarity:5           # Pokémon ultra raros
    !track everything rarity:3-5         # De raros a ultra raros
    ```

=== "Telegram"

    ```
    /track everything rarity:4
    ```

Niveles de rareza: 1 `common`, 2 `uncommon`, 3 `rare`, 4 `very-rare`, 5 `ultra-rare`, 6 `unseen`. La rareza se calcula a partir de lo que ha visto recientemente el escáner de tu servidor; usa `!info rarity` para ver qué especies hay en cada categoría.

!!! note "Un único valor = coincidencia exacta"
    Un único valor de rareza o tamaño busca la coincidencia **exacta**: `rarity:4` significa solo «muy raro», *no* «muy raro o más». Usa un rango (`rarity:4-5`) o `maxrarity:` para abarcar varias categorías.

Los nombres funcionan igual que los números: `rarity:rare`, `rarity:very-rare`, `rarity:uncommon-rare`, `rarity:common-very-rare`, `rarity:ultra-rare-unseen`, `maxrarity:very-rare`. También sirven `very_rare` / `ultra_rare` (con guion bajo).

La categoría 6 (`unseen`) incluye las especies que el escáner no ha visto en absoluto durante el periodo con el que se calcula la rareza. Solo se aplica cuando el servidor ha reunido suficientes avistamientos para calcular las categorías; hasta entonces ninguna especie tiene categoría y las reglas con filtro de rareza no coinciden con nada. Como ahora una especie sin avistamientos es de categoría 6, un rango que llegue a 6 (`rarity:5-6`, `rarity:rare-unseen`) también se activa en cuanto una especie aparece por primera vez, y esas alertas muestran la rareza como "No visto". `!info rarity` solo lista las especies que se han visto.

!!! note "5.4+"
    Antes de la 5.4, `rarity:very-rare` y `rarity:ultra-rare` no se reconocían (el guion se leía como separador de rango), así que solo los aceptaban `maxrarity:` o la segunda mitad de un rango. La categoría 6 no se asignaba nunca, por lo que `rarity:6` no coincidía con nada.

### Rastrear por tamaño { #track-by-size }

=== "Discord"

    ```
    !track pikachu size:xxs              # Solo XXS
    !track pikachu size:xxl              # Solo XXL
    !track pikachu size:xl-xxl           # XL o XXL
    !track everything size:5 iv:90       # Cualquier XXL con 90 % de IV o más
    ```

=== "Telegram"

    ```
    /track pikachu size:xxs
    /track pikachu size:xl-xxl
    ```

Tamaños: 1 `xxs`, 2 `xs`, 3 `m`, 4 `xl`, 5 `xxl`. Igual que con la rareza, un único valor busca la coincidencia exacta.

!!! note "Filtros de peso eliminados"
    `weight:` / `maxweight:` ya no se aceptan: el peso que da el escáner no es fiable (se restablece cada vez que cambia el aspecto del Pokémon). Las reglas que ya tenían un filtro de peso lo conservan.

### Rastrear evoluciones { #track-evolutions }

Añade `+` al nombre de un Pokémon para incluir toda su línea evolutiva:

=== "Discord"

    ```
    !track eevee+ iv:100                 # Eevee y todas sus evoluciones
    !track bulbasaur+ iv:90              # Bulbasaur, Ivysaur, Venusaur
    ```

=== "Telegram"

    ```
    /track eevee+ iv:100
    ```

### Rastrear con filtro de género { #track-with-gender-filter }

=== "Discord"

    ```
    !track pikachu female iv:100         # Solo hembras
    !track pikachu male iv:90            # Solo machos
    ```

=== "Telegram"

    ```
    /track pikachu female iv:100
    ```

### Rastrear puestos PVP { #track-pvp-ranks }

Consulta [Seguimiento PVP](pvp.md) para ver todas las opciones de PVP.

=== "Discord"

    ```
    !track pikachu great:1-5             # Puestos 1-5 en la Liga Super
    !track pikachu ultra:1-10            # Puestos 1-10 en la Liga Ultra
    !track pikachu little:1-5            # Puestos 1-5 en la Liga Pequeña
    ```

=== "Telegram"

    ```
    /track pikachu great:1-5
    ```

### Mencionar a alguien en la alerta { #ping-someone-with-the-alert }

En Discord, si haces una @mención a un usuario o rol en un comando `!track`, la mención se guarda con la regla. Cuando la regla se activa, la mención se añade a la alerta y la persona recibe la notificación, algo útil en canales compartidos.

```
!track dratini iv:100 @Rare-Hunters
```

### Shiny { #shiny }

`!track` no tiene filtro de shiny (variocolor). En 5.4+, `!track pikachu shiny` se rechaza con "No reconocido: shiny"; las versiones anteriores aceptaban `shiny`, pero lo ignoraban y rastreaban todos los Pikachu. (`!quest` sí acepta `shiny`; consulta [Seguimiento de misiones](quests.md#shiny-eligible-quests)).

### Clean y Edit { #clean-and-edit }

`clean` borra la alerta cuando el Pokémon desaparece. `edit` controla qué pasa cuando el escáner envía una actualización de un Pokémon del que ya has recibido una alerta (por ejemplo, si los IV llegan después de un primer avistamiento sin IV, o si cambia la potenciación por el clima):

| La regla tiene `edit` | Qué recibes cuando hay una actualización |
|-----------------|---------------------------|
| No | Una alerta nueva publicada como **respuesta** a la original |
| Sí | Se **edita la alerta original** |

Si el Pokémon cambia y **deja de coincidir** con tu regla (por ejemplo, resulta ser un Ditto, cambia de forma o de género, o un cambio de clima le quita la potenciación), recibes un aviso `monsterChanged`, también como respuesta, o como edición del mensaje original si usas `edit`, para que sepas que la alerta original ya no es correcta. Tu administrador puede desactivar el seguimiento de cambios (`pokemon_change_tracking`); en ese caso, las actualizaciones llegan como alertas nuevas normales.

=== "Discord"

    ```
    !track dratini iv:90 edit
    !track dratini iv:90 clean edit
    ```

=== "Telegram"

    ```
    /track dratini iv:90 edit
    ```

!!! note "5.4+"
    En 5.2.x, `!track` acepta `edit`, pero las alertas de Pokémon no se editan. Desde la 5.4, las alertas de Pokémon solo se editan mientras la original es reciente (5 minutos de forma predeterminada, `pokemon_edit_window_mins`); las más antiguas reciben una respuesta, para que la actualización no se pierda en un canal con mucho movimiento. Los administradores también pueden hacer que la edición sea lo predeterminado para un tipo de alerta (`[tracking] default_edit`); en ese caso, `!tracked` muestra que esas reglas editan aunque no lleven la palabra clave `edit`.

## Todas las opciones { #all-options }

| Opción | Descripción | Ejemplo |
|--------|-------------|---------|
| `iv:<n>` | Porcentaje mínimo de IV | `iv:90` |
| `iv:<low>-<high>` | Rango de IV (mejor que usar mínimo y máximo por separado) | `iv:90-100` |
| `cp:<n>` | PC mínimos | `cp:2000` |
| `cp:<low>-<high>` | Rango de PC | `cp:2000-3000` |
| `level:<n>` | Nivel mínimo del Pokémon | `level:35` |
| `level:<low>-<high>` | Rango de nivel del Pokémon | `level:30-35` |
| `miniv:<n>`, `maxiv:<n>` | Límite de IV por un solo lado | `maxiv:0` |
| `mincp:<n>`, `maxcp:<n>` | Límite de PC por un solo lado | `maxcp:1500` |
| `maxlevel:<n>` | Nivel máximo | `maxlevel:30` |
| `atk:<n>`, `def:<n>`, `sta:<n>` | IV individual mínimo (0-15) | `atk:15` |
| `atk:<low>-<high>`, etc. | Rango de IV individual | `atk:13-15` |
| `maxatk:<n>`, `maxdef:<n>`, `maxsta:<n>` | IV individual máximo | `maxatk:0` |
| `d:<n>` | Distancia en metros desde tu ubicación | `d:500` |
| `location:<name>` | Distancia desde una ubicación guardada (requiere `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limita la regla a áreas concretas | `area:downtown` |
| `t:<n>` | Tiempo restante mínimo (segundos) | `t:300` |
| `form:<name>` | Nombre de una forma concreta | `form:alolan` |
| `costume:<name\|id>` | Disfraz concreto (`0` = sin disfraz) | `costume:0` |
| `<type>` | Acota `everything` o los Pokémon indicados por tipo | `dragon` |
| `gen:<n>` | Acota `everything` o los Pokémon indicados por generación | `gen:1` |
| `rarity:<n>` o `rarity:<low>-<high>` | Categoría de rareza (1-6); un único valor = exacto | `rarity:3-5` |
| `maxrarity:<n\|name>` | Categoría de rareza máxima | `maxrarity:ultra-rare` |
| `size:<n>` o `size:<low>-<high>` | Tamaño (1-5 o `xxs`..`xxl`); un único valor = exacto | `size:xxl` |
| `maxsize:<n\|name>` | Tamaño máximo | `maxsize:xs` |
| `great:<n>`, `ultra:<n>`, `little:<n>` | Puesto en la liga PVP (un valor o un rango) | `great:1-10` |
| `greathigh:<n>`, `ultrahigh:<n>`, `littlehigh:<n>` | Mejor puesto PVP (el número más bajo) que aceptas | `greathigh:3` |
| `greatcp:<n>`, `ultracp:<n>`, `littlecp:<n>` | PC mínimos en la liga | `greatcp:1400` |
| `cap:<n>` | Tope de nivel PVP | `cap:50` |
| `mega`, `mega:x`, `mega:y` | Puesto PVP como megaevolución (con un filtro de liga) | `mega:x` |
| `male` / `female` / `genderless` | Filtro de género | `male` |
| `template:<n>` | Plantilla de la alerta (consulta `!info templates`) | `template:2` |
| `clean` | Borra automáticamente las alertas caducadas | `clean` |
| `edit` | Edita la alerta original cuando hay actualizaciones, en lugar de responder (5.4+) | `edit` |
| `@mention` | Discord: menciona a ese usuario o rol en la alerta | `@Hunters` |
| `everything` | Todos los Pokémon | `everything` |
| `individually` | Guarda el seguimiento en filas individuales | `individually` |

Los formatos antiguos sin dos puntos (`iv90`, `cp2000`, `d500`, `maxiv50`) se siguen aceptando, pero se recomiendan los formatos con dos puntos y rangos.

Los puestos PVP están limitados por la configuración de tu administrador: el peor puesto que puedes pedir no pasa de `[pvp] filter_max_rank`, y los PC mínimos de la liga se suben al menos hasta `filter_great_min_cp` / `filter_ultra_min_cp` / `filter_little_min_cp`. Consulta [Seguimiento PVP](pvp.md).

## Eliminar seguimientos { #removing-tracks }

=== "Discord"

    ```
    !untrack pikachu                     # Elimina todas las reglas de Pikachu (todas las formas/ligas)
    !untrack pikachu costume:5           # Solo las reglas de Pikachu con el disfraz 5
    !untrack gen:1                       # Todas las reglas de especies de 1.ª generación
    !untrack dragon                      # Todas las reglas de especies de tipo dragón
    !untrack everything                  # Elimina todo el seguimiento de Pokémon
    !untrack id:45                       # Elimina una regla concreta por su UID (consulta !tracked)
    !track remove pikachu                # Igual que !untrack pikachu
    ```

=== "Telegram"

    ```
    /untrack pikachu
    /untrack everything
    /untrack id:45
    ```

`form:` no se acepta al eliminar: `!untrack <pokemon>` elimina todas las formas; usa `id:` para eliminar una sola regla. En 5.4+, una regla conserva su ID cuando la editas (al volver a ejecutar `!track` para el mismo Pokémon con otros filtros), así que un ID que hayas apuntado antes, el [silencio de una regla](mute.md#muting-one-tracking-rule) y los botones de las alertas siguen funcionando después de editarla. `!untrack gen:N` y `!untrack <type>` solo eliminan reglas de especies individuales; no tocan una regla general `everything`. `costume:` necesita ir acompañado de un Pokémon, una generación, un tipo o `everything`. Consulta [Cómo funciona la eliminación](commands.md#how-removing-works).

### Eliminar otros tipos de alerta { #removing-other-alert-types }

Si la primera palabra después de `!untrack` es otro tipo de alerta, la orden se pasa al comando de ese tipo como una eliminación:

```
!untrack raid id:12                  # Igual que !raid remove id:12
!untrack quest everything            # Igual que !quest remove everything
```

Tipos reconocidos: `raid`, `egg`, `quest`, `invasion`, `incident`, `lure`, `nest`, `gym`, `fort`, `maxbattle`.

## Ver tus seguimientos { #viewing-your-tracks }

=== "Discord"

    ```
    !tracked
    ```

=== "Telegram"

    ```
    /tracked
    ```
