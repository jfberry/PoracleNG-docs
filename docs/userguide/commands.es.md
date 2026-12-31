# Referencia de comandos { #command-reference }

Referencia rápida de todos los comandos de usuario de PoracleNG. Discord usa el prefijo `!` y Telegram usa `/`. La mayoría de los comandos también están disponibles como comandos de barra de Discord: consulta [Comandos de barra](slash.md).

## Sintaxis de los filtros: formato con dos puntos { #filter-syntax-colon-form }

Las opciones de filtro tienen el formato `key:value`: `iv:90`, `iv:90-100`, `cp:2000-3000`, `level:25-35`, `d:500`. Es preferible usar rangos (`low-high`) en lugar de parejas `miniv:`/`maxiv:`. Un mínimo con dos puntos (`iv:99`) sirve perfectamente si solo necesitas un límite inferior. Los formatos antiguos sin dos puntos (`iv90`, `d500`, etc.) se siguen aceptando.

Las palabras clave y los nombres que contienen espacios se escriben con guiones bajos o entre comillas: `no_rsvp`, `mega_legendary`, `slot_changes`, `area:city_centre`, `gym:"Hilltop Gym"`. (Los nombres de objetos, Pokémon, movimientos, formas y disfraces de varias palabras también se reconocen con espacios normales).

Cualquier comando seguido de `help` (por ejemplo, `!track help`) muestra cómo se usa. Puedes enviar varios comandos a la vez, uno por línea. Dentro de un mismo comando, `|` repite el comando con otros argumentos: `!track pikachu iv:100 | eevee iv:90` ejecuta `!track` dos veces.

## Registro y estado { #registration-status }

| Comando | Descripción |
|---------|-------------|
| `!poracle` | Regístrate en el bot |
| `!unregister` | Elimina tu registro y todos tus datos |
| `!start` | Reanuda las alertas (después de `!stop`) |
| `!stop` | Pausa todas las alertas indefinidamente |
| `!tracked` | Muestra todas tus suscripciones de seguimiento y los silencios activos. Las listas largas llegan como archivo adjunto `tracked.txt` en lugar de en muchos mensajes |
| `!tracked area` | Muestra solo tus áreas actuales |
| `!script` | Exporta el seguimiento de tu perfil actual como una lista de comandos que puedes volver a ejecutar (se envía como archivo si es larga) |
| `!version` | Muestra la versión de PoracleNG, el commit y la fecha de compilación |
| `!help` | Muestra el índice de ayuda (los temas solo para administradores no aparecen para los demás) |
| `!help <command>` | Muestra la ayuda de un comando concreto |
| `<command> help` | Muestra la línea de uso de un comando, por ejemplo, `!raid help` |

## Áreas y ubicaciones { #areas-locations }

Consulta [Áreas y ubicaciones](areas.md) para ver todas las posibilidades.

| Comando | Descripción |
|---------|-------------|
| `!area list` | Lista las áreas disponibles |
| `!area` | Muestra tus áreas actuales |
| `!area add <name> [<name>...]` | Añade una o más áreas (`!area <name>...` también las añade) |
| `!area remove <name> [<name>...]` | Elimina una o más áreas |
| `!area show [<name>...\|d<metres>]` | Mapa de tus áreas (o de las que indiques, o de un círculo de distancia) |
| `!area overview [<name>...]` | Todas tus áreas en un solo mapa |
| `!location` | Muestra tu ubicación predeterminada |
| `!location <lat>,<lon>` | Establece la predeterminada por coordenadas (`51.28, 1.08` con un espacio también funciona) |
| `!location <place>` | Establece la predeterminada por dirección (requiere geocodificador) |
| `!location remove default` | Borra tu ubicación predeterminada |
| `!location list` | Lista la predeterminada y todas las ubicaciones guardadas (con nombre) |
| `!location add <name> <coords-or-place>` | Guarda una ubicación con nombre |
| `!location show <name>` | Muestra una ubicación guardada |
| `!location remove <name>` | Borra una ubicación guardada (se rechaza si alguna regla la usa) |

## Seguimiento de Pokémon { #pokemon-tracking }

Consulta [Seguimiento de Pokémon](pokemon.md).

| Comando | Descripción |
|---------|-------------|
| `!track <pokemon> [options]` | Rastrea un Pokémon |
| `!track everything [options]` | Rastrea todos los Pokémon (con filtros) |
| `!untrack <pokemon>` | Deja de rastrear un Pokémon |
| `!untrack id:<N>` | Elimina una regla **de Pokémon** concreta por su UID |
| `!untrack gen:<n>` / `!untrack <type>` | Elimina las reglas de Pokémon de una generación / un tipo de Pokémon |
| `!untrack <pokemon> costume:<name>` | Elimina solo las reglas de ese disfraz |
| `!untrack everything` | Elimina todo el seguimiento de Pokémon |
| `!untrack <raid\|egg\|quest\|invasion\|lure\|nest\|gym\|fort\|maxbattle> ...` | Igual que `!<type> remove ...`, por ejemplo, `!untrack raid id:12` |

### Opciones de filtro de Pokémon { #pokemon-filter-options }

| Opción | Descripción | Ejemplo |
|--------|-------------|---------|
| `iv:<n>` / `iv:<low>-<high>` | % de IV (mínimo o rango) | `iv:90`, `iv:90-100` |
| `cp:<n>` / `cp:<low>-<high>` | PC (mínimo o rango) | `cp:2000-3000` |
| `level:<n>` / `level:<low>-<high>` | Nivel del Pokémon | `level:30-35` |
| `atk:<n>`, `def:<n>`, `sta:<n>` | IV individuales (0-15, mínimo o rango) | `atk:13-15` |
| `d:<n>` | Distancia en metros | `d:500` |
| `location:<name>` | Distancia desde una ubicación guardada (requiere `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limita la regla a áreas concretas | `area:downtown` |
| `t:<n>` | Tiempo restante mínimo (s) | `t:300` |
| `form:<name>` | Nombre de la forma | `form:alolan` |
| `costume:<name\|id>` | Disfraz (`costume:0` = sin disfraz) | `costume:0` |
| `gen:<n>` | Generación (acota `everything` o los Pokémon que indiques) | `everything gen:1` |
| `rarity:<n>` / `rarity:<low>-<high>` | Categoría de rareza (1-6 o `common`, `uncommon`, `rare`, `very-rare`, `ultra-rare`, `unseen`); un único valor busca la coincidencia exacta | `rarity:3-5`, `rarity:very-rare` |
| `size:<n>` / `size:<low>-<high>` | Tamaño (1-5 o `xxs`/`xs`/`m`/`xl`/`xxl`); un único valor busca la coincidencia exacta | `size:xxl` |
| `great:<n>`, `ultra:<n>`, `little:<n>` | Puesto en la liga PVP | `great:1-10` |
| `mega`, `mega:x`, `mega:y` | Puesto como megaevolución (con un filtro de liga) | `great:5 mega` |
| `greatcp:<n>`, `ultracp:<n>`, `littlecp:<n>` | PC mínimos en la liga | `greatcp:1400` |
| `cap:<n>` | Tope de nivel PVP | `cap:50` |
| `male`, `female`, `genderless` | Filtro de género | `male` |
| `template:<n>` | Número de plantilla | `template:2` |
| `clean` | Borra automáticamente lo caducado | `clean` |
| `edit` | Edita la alerta original cuando el Pokémon cambia (5.4+) | `edit` |
| `everything` | Todos los Pokémon | `everything` |
| `<type>` | Tipo de Pokémon: solo acota `everything` o los Pokémon que indiques | `everything dragon` |
| `individually` | Guarda el seguimiento en filas individuales | `individually` |

## Seguimiento de incursiones y huevos { #raid-egg-tracking }

Consulta [Incursiones y huevos](raids.md).

| Comando | Descripción |
|---------|-------------|
| `!raid <pokemon\|level:n> [options]` | Rastrea incursiones |
| `!raid remove <target>` | Elimina el seguimiento de incursiones |
| `!egg level:<n> [options]` | Rastrea huevos |
| `!egg remove <level>` | Elimina el seguimiento de huevos |

Opciones habituales: `level:<n>`, nombres de nivel (`legendary`, `mega`, `mega_legendary`, `elite`, `primal`, `shadow`, `shadow_legendary`, …), `ex`, `d:<n>`, equipo (`instinct`/`valor`/`mystic`/`harmony` o `yellow`/`red`/`blue`/`gray`: palabras sueltas, sin el prefijo `team:`), `gym:<name>`, `move:<name>`, `form:<name>`, `costume:<name>`, `area:<name>`, `location:<name>`, `template:<n>`, `clean`, `edit`, `rsvp`, `rsvp_only`, `no_rsvp`, `everything`, `remove`. Los tipos de Pokémon y `gen:` no son filtros de incursión y se rechazan como no reconocidos (5.4+). Un `move:` desconocido se rechaza (5.4+).

## Seguimiento de combates Max { #max-battle-tracking }

Consulta [Seguimiento de combates Max](maxbattle.md).

| Comando | Descripción |
|---------|-------------|
| `!maxbattle level:<n> [options]` | Rastrea combates Max por nivel (1–5, 7, 8) |
| `!maxbattle <pokemon> [options]` | Rastrea los combates Max de un Pokémon concreto |
| `!maxbattle everything [options]` | Rastrea los combates Max de todos los niveles |
| `!maxbattle remove <target>` | Elimina el seguimiento de combates Max |

Opciones habituales: `level:<n>`, `gmax`, `d:<n>`, `move:<name>`, `form:<name>`, `area:<name>`, `location:<name>`, `template:<n>`, `clean`. `gen:<n>` y los tipos de Pokémon solo acotan una lista de Pokémon que hayas indicado; sin ella, se rechazan (5.4+). Un `move:` desconocido se rechaza (5.4+).

## Otros seguimientos { #other-tracking }

| Comando | Descripción |
|---------|-------------|
| `!quest <reward> [options]` | Rastrea recompensas de misiones (consulta [Misiones](quests.md)) |
| `!incident <type> [options]` | Rastrea invasiones / Kecleon / Poképaradas doradas / concursos (consulta [Invasiones](invasions.md)) |
| `!lure <type> [options]` | Rastrea cebos (consulta [Cebos](lures.md)) |
| `!nest <pokemon> [options]` | Rastrea nidos (consulta [Nidos](nests.md)) |
| `!gym <team> [options]` | Rastrea cambios en gimnasios (consulta [Gimnasios](gyms.md)) |
| `!fort [options]` | Rastrea actualizaciones de forts (Poképaradas y gimnasios nuevos / eliminados / renombrados; consulta [Gimnasios](gyms.md)) |

Todos los seguimientos admiten los filtros comunes: `d:<n>`, `location:<name>`, `area:<name>`, `template:<n>`, `everything`, `remove`. `clean` se acepta en todos excepto en `!fort`. `edit` solo se acepta en `!track`, `!raid`, `!egg` y `!lure`.

## Perfiles { #profiles }

Consulta [Perfiles](profiles.md).

| Comando | Descripción |
|---------|-------------|
| `!profile list` | Lista tus perfiles |
| `!profile add <name>` | Crea un perfil nuevo |
| `!profile <n\|name>` (o `switch <n\|name>`) | Cambia de perfil (tiene que existir) |
| `!profile remove <n\|name>` (o `delete`) | Borra un perfil (excepto el perfil 1) |
| `!profile copyto <name\|n...\|all>` | Sustituye el seguimiento de otros perfiles por una copia del actual (por número además de por nombre en 5.4+) |
| `!profile settime <times>` (o `hours`) | Programa el cambio automático (por ejemplo, `weekday09:00 weekend10:00`, `weekday:9-17/2`) |
| `!profile cleartime` | Elimina la programación del perfil actual |

## Silenciar { #mute }

Consulta [Silenciar alertas](mute.md).

| Comando | Descripción |
|---------|-------------|
| `!mute <scope> <value> [duration:<d>]` | Silencia un gimnasio / Pokémon / área / Poképarada / estación |
| `!mute id:<N> [duration:<d>]` | Silencia una regla de seguimiento |
| `!mute everything [duration:<d>]` | Silencia TODAS las alertas |
| `!mute <pokemon> [duration:<d>]` | Forma abreviada: se da por hecho el ámbito de Pokémon |
| `!unmute <scope> <value>` | Termina un silencio antes de tiempo |
| `!unmute everything` (o `all`) | Quita todos los silencios activos |

Si no indicas la duración, es de 1 h; las duraciones se escriben así: `30m`, `1h30m` o `2d`. Los silencios se pierden al reiniciar el bot. Todos los comandos de seguimiento aceptan también `mute` / `unmute` seguido de cualquiera de los formatos anteriores (`!raid mute gym "Hilltop Gym"`, `!track mute id:45`); antes de la 5.4 solo funcionaban `!<type> mute id:<N>`, `!track mute <pokemon>` y `!gym mute <gym>`. Consulta [Silenciar alertas](mute.md#per-type-aliases).

## Resúmenes de alertas { #alert-summaries }

Guarda en cola los eventos que coinciden y recíbelos agrupados según un horario. Consulta [Resúmenes de alertas](summaries.md).

| Comando | Descripción |
|---------|-------------|
| `!quest <reward> summary` | Activa la entrega en resumen para una regla de misiones |
| `!summary quest` | Muestra el horario actual y cuántos eventos hay en cola |
| `!summary quest settime <times>` | Establece el horario de entrega (por ejemplo, `weekday07:30 weekend10:00`, `every08:00`) |
| `!summary quest cleartime` | Elimina el horario (los eventos se siguen guardando en cola) |
| `!summary quest now` | Envía inmediatamente todo lo que haya en cola |

## Información y consultas { #info-lookups }

Consulta [Información y consultas](info.md).

| Comando | Descripción |
|---------|-------------|
| `!info <pokemon>` | Datos de un Pokémon (tipos, estadísticas, evoluciones, PC al 100 %) |
| `!info <pokemon> forms` / `costumes` | Formas o disfraces de un Pokémon |
| `!info costumes` | Todos los disfraces conocidos, con su ID |
| `!info moves` | Lista los movimientos y sus ID |
| `!info items` | Lista los objetos que reconoce el bot (los nombres exactos para `!quest`) |
| `!info weather [<lat>,<lon>]` | Clima del juego en tu ubicación (o en las coordenadas indicadas) y tipos potenciados |
| `!info templates` | Números de plantilla DTS cargados en este servidor |
| `!info rarity` | Desglose de los Pokémon por categoría de rareza |
| `!info shiny` | Tasas de shiny observadas por especie |

## Comandos de barra { #slash-commands }

Si tu administrador los ha activado, todos los comandos anteriores (salvo los que son solo para administradores) también están disponibles en Discord como `/track`, `/quest`, etc., con autocompletado y paneles de opciones. Consulta [Comandos de barra](slash.md).

## Idioma { #language }

| Comando | Descripción |
|---------|-------------|
| `!language <code>` | Cambia de idioma (por ejemplo, `en`, `de`, `fr`) |

## Lenguaje natural { #natural-language }

| Comando | Descripción |
|---------|-------------|
| `!ask <question>` | Describe en inglés corriente lo que quieres rastrear; el bot te sugiere el comando de seguimiento equivalente |

`!ask` solo está disponible si el administrador lo ha activado en `config.toml`:

```toml
[ai]
enabled = true
```

Ejemplo:

```
!ask track any shiny pokemon within 2km of me
```

El bot responde con una sugerencia de comando `!track` que puedes copiar, editar y enviar; no lo ejecuta por ti. Los administradores también pueden activar `suggest_on_dm` en `[ai]` para que los mensajes directos no reconocidos se interpreten discretamente como consultas de `!ask`.

## Opciones comunes { #common-options }

Estas opciones están disponibles en la mayoría de los comandos de seguimiento:

| Opción | Descripción |
|--------|-------------|
| `d:<n>` | Distancia desde tu ubicación en metros |
| `location:<name>` | Distancia desde una ubicación guardada (con nombre) (requiere `d:`) |
| `area:<name>[,<name>]` | Limita la regla a áreas concretas |
| `template:<n>` | Número de plantilla de la alerta (consulta `!info templates`) |
| `clean` | Borra automáticamente las alertas caducadas (excepto en `!fort`) |
| `edit` | Edita la alerta original cuando hay actualizaciones (solo `!track`, `!raid`, `!egg`, `!lure`) |
| `remove` | Elimina el seguimiento (en lugar de añadirlo); consulta [Cómo funciona la eliminación](#how-removing-works) |
| `everything` | Todo lo que haya de ese tipo |

`d:` y `area:` son incompatibles entre sí. `location:` requiere `d:`. Consulta [Áreas y ubicaciones](areas.md#per-rule-overrides) para ver todas las normas.

### Cómo funciona la eliminación { #how-removing-works }

Desde la 5.4, todos los comandos de seguimiento eliminan reglas de la misma forma:

- **Di qué quieres eliminar.** `!raid remove level:5`, `!quest remove stardust`. Un `!raid remove` a secas se rechaza. Para borrar todas las reglas de un tipo, usa `!raid remove everything`.
- **Las palabras desconocidas detienen el comando entero.** El bot te avisa de la errata y no se elimina nada.
- **`id:<N>` va solo.** `!raid remove id:12` elimina únicamente esa regla. Si añades cualquier otra opción, se rechaza.
- **Las opciones que no corresponden se rechazan** con el mensaje "Not used when removing: …", para que no elimines más de lo que querías.
- **Algunas opciones acotan la eliminación**: `costume:` (`!untrack`, `!raid`), un género (`!incident`), `gen:` y los tipos de Pokémon (`!untrack`, `!nest`, `!maxbattle`) y `summary` (`!quest`). Por ejemplo, `!incident remove everything female`.

!!! note "5.4+"
    Las versiones anteriores interpretaban un `!quest remove`, `!gym remove`, `!fort remove` o `!invasion remove` a secas como «eliminar todo».

!!! note "Palabras que empiezan por `name` o `user`"
    Los administradores pueden ejecutar un comando en nombre de otra persona con `user<ID>` / `user:<ID>` o `name<webhook>` / `name:<webhook>`. Cualquier argumento que empiece por `name` se sigue interpretando así, de modo que un comando que contenga, por ejemplo, un área llamada `Namesake` falla con un error "webhook … not found", salvo que exista un webhook con ese nombre. En 5.4+, `user` solo cuenta si le sigue un ID numérico (`user:123456`), así que palabras como `Userton` no se ven afectadas. Las versiones anteriores también trataban así cualquier palabra que empezara por `user`.

## Pruebas { #testing }

`!poracle-test` (en Telegram, `/poracle-test`) es un comando **solo para administradores** que envía alertas de ejemplo; consulta [Comandos de administrador](../operation/admincommands.md).

## Solo en Discord { #discord-specific }

| Comando | Descripción |
|---------|-------------|
| `!role list` | Lista los roles disponibles |
| `!role add <name>` | Añade un rol |
| `!role remove <name>` | Elimina un rol |
| `!role membership` | Muestra tus roles |

<!-- translation-only -->
## Palabras clave en español { #translated-keywords }

Las palabras en inglés de esta guía funcionan siempre. Si el español está activado en el servidor de Poracle, el bot también entiende las palabras siguientes. Para las opciones, además, tu propio idioma debe ser el español: envía `!language es`. Puedes mezclar los dos idiomas.

Por ejemplo, estas dos líneas significan lo mismo:

```
!raid remove level:5
!raid eliminar nivel:5
```

### Comandos { #translated-commands }

| Inglés | Español |
|---|---|
| `!location` | `!ubicación` |
| `!language` | `!idioma` |
| `!help` | `!ayuda` |

### Opciones { #translated-options }

| Inglés | Español |
|---|---|
| `remove` | `eliminar` |
| `everything` | `todo` |
| `clean` | `limpiar` |
| `list` | `lista` |
| `add` | `agregar` |
| `show` | `mostrar` |
| `cp:` | `pc:` |
| `level:` | `nivel:` |
| `rarity:` | `rareza:` |
| `size:` | `tamaño:` |
| `form:` | `forma:` |
| `template:` | `plantilla:` |
| `move:` | `movimiento:` |
| `greatcp:` | `greatpc:` |
| `ultracp:` | `ultrapc:` |
| `stardust` | `polvo_estelar` |
| `energy` | `energía` |
| `candy` | `caramelo` |
| `male` | `macho` |
| `female` | `hembra` |
| `genderless` | `sin_género` |
| `red` | `rojo` |
| `blue` | `azul` |
| `yellow` | `amarillo` |
| `gray` | `gris` |
| `rsvp` | `asistencia` |
| `no_rsvp` | `sin_asistencia` |
| `rsvp_only` | `solo_asistencia` |
| `slot_changes` | `cambios_de_espacio` |
| `battle_changes` | `cambios_de_batalla` |
| `include_empty` | `incluir_vacíos` |
| `new` | `nuevo` |
| `removal` | `eliminación` |
| `location` | `ubicación` |
| `photo` | `foto` |
| `mossy` | `musgo` |
| `magnetic` | `magnético` |
| `rainy` | `lluvioso` |
| `sparkly` | `brillante` |

Lo que no aparece aquí solo existe en inglés. Los nombres de Pokémon en español también se reconocen. Las palabras clave compuestas se escriben con guiones bajos.
<!-- /translation-only -->
