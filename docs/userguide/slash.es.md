# Comandos de barra de Discord { #discord-slash-commands }

PoracleNG puede ofrecer sus comandos de usuario como **comandos de barra** de Discord (`/track`, `/quest`, `/area`, …), en paralelo a los comandos de texto con prefijo de siempre (`!track`, `!quest`, `!area`, …). Son **opcionales**: el administrador los activa en cada servidor.

Si tu servidor tiene activados los comandos de barra, escribe `/` en cualquier canal donde esté el bot y Discord te sugerirá los comandos y sus opciones.

## ¿Están activados? { #is-it-enabled }

Escribe `/` en el mensaje directo con Poracle (o en cualquier canal donde el bot tenga permiso). Si ves comandos de Poracle en la lista de autocompletado de Discord, están activados. Si no, pide a tu administrador que añada esto a `config.toml`:

```toml
[discord.slash_commands]
enabled = true
```

Los comandos de texto con `!` siguen funcionando en cualquier caso: los comandos de barra son una interfaz paralela, no un reemplazo.

## Diferencias entre los comandos de barra y los de texto { #how-slash-differs-from-text }

| | Texto (`!track`) | Barra (`/track`) |
|---|---|---|
| Dónde puedes usarlos | Canal o MD, visibles en ambos | Canal o MD; las respuestas son **efímeras** (solo las ves tú, incluso en un canal) |
| Facilidad para descubrirlos | Memorizas la sintaxis / usas `!help` | Discord muestra las opciones y sus descripciones |
| Autocompletado | Ninguno | Se autocompletan nombres de Pokémon, formas, disfraces, áreas, plantillas, perfiles y temas de ayuda |
| Actuar por otros (administradores) | `user:` / `name:` para gestionar a otros usuarios | No disponible: los comandos de barra siempre se aplican a ti |
| Sintaxis de los filtros | `iv:90-100 d:500 great:1-10` | Una opción por filtro (por ejemplo, `iv: 90-100`, `distance: 500`, `great_rank: 10`) |

Los comandos de barra y los de texto usan **el mismo sistema por debajo**. Una regla creada con `/track` aparece en `!tracked`, se puede eliminar con `!untrack` y usa las mismas plantillas y áreas que cualquier cosa que configures con `!track`.

## Comandos disponibles { #available-commands }

La lista completa de comandos de barra de PoracleNG:

| Grupo | Comandos |
|---|---|
| Cuenta / estado | `/version`, `/tracked`, `/help`, `/info`, `/language`, `/start`, `/stop` |
| Seguimiento | `/track`, `/raid`, `/egg`, `/quest`, `/invasion`, `/incident`, `/lure`, `/nest`, `/maxbattle`, `/gym`, `/fort`, `/untrack` |
| Áreas / ubicaciones / perfiles | `/area`, `/location`, `/profile` |
| Horarios | `/summary` |

Escribe `/` y empieza a teclear el nombre del comando; Discord te irá mostrando las opciones disponibles.

### Subcomandos { #sub-commands }

Algunos comandos agrupan sus acciones bajo un mismo comando de barra:

- **`/area`**: `add`, `remove`, `show`, `list`, `overview`
- **`/location`**: `add` (`name`, `place`), `list`, `show`, `remove`, `set-default` (`place`), `remove-default`
- **`/profile`**: `list`, `change`, `create`, `delete`, `settime` (`times`), `cleartime`, `copyto`
- **`/info`**: `pokemon`, `rarity`, `shiny`, `weather` (otras consultas de `!info`, como `templates`, `moves`, `items` y `costumes`, solo están disponibles en texto)
- **`/summary quest`**: `show`, `settime`, `cleartime`, `now`
- **`/untrack`**: un subcomando por tipo: `pokemon`, `raid`, `egg`, `quest`, `invasion`, `lure`, `nest`, `gym`, `fort`, `maxbattle`. Elige una regla en el desplegable `tracking` o selecciona **Remove ALL** (eliminar todo) al principio de la lista. (Los incidentes se eliminan con `!incident remove …` en texto).

Por ejemplo, para guardar una ubicación con nombre, ejecutas `/location add` y rellenas los campos `name` y `place` en el panel de opciones.

### Opciones de seguimiento { #tracking-options }

| Comando | Opciones |
|---|---|
| `/track` | `pokemon` (obligatorio, o `everything`), `iv` (por ejemplo, `100`, `90-100`), `distance`, `great_rank`, `ultra_rank`, `little_rank`, `clean`, `edit` (5.4+), `template`, `form`, `costume`, `size`, `location`, `areas` |
| `/raid` | `boss`, `level`, `team`, `distance`, `clean`, `edit`, `template`, `form`, `costume`, `location`, `areas` |
| `/egg` | `level` (obligatorio), `team`, `distance`, `clean`, `edit`, `template`, `location`, `areas` |
| `/quest` | `pokemon`, `item`, `stardust`, `pokecoins`, `candy`, `mega_energy`, `min_amount`, `distance`, `clean`, `summary`, `template`, `location`, `areas` |
| `/invasion` | `grunt_type` (obligatorio), `gender`, `distance`, `clean`, `template`, `location`, `areas` |
| `/incident` | `type` (obligatorio), `distance`, `clean`, `template`, `location`, `areas` |
| `/lure` | `lure_type` (obligatorio), `distance`, `clean`, `edit`, `template`, `location`, `areas` |
| `/nest` | `pokemon` (obligatorio), `min_spawn_avg`, `distance`, `clean`, `template`, `location`, `areas` |
| `/maxbattle` | `level`, `pokemon`, `gmax`, `distance`, `clean`, `template`, `location`, `areas` |
| `/gym` | `team`, `slot_changes`, `battle_changes`, `distance`, `clean`, `template`, `location`, `areas` |
| `/fort` | `fort_type` (obligatorio: Pokestop, Gym, Station o Everything), `include_empty`, `distance`, `template`, `location`, `areas` |

!!! note "5.4+"
    Antes de la 5.4, `/fort` solo ofrecía Pokestop y Gym, y además mostraba una opción `clean` que hacía fallar el comando si se activaba (las reglas de fort no tienen `clean`). La opción `clean` ya no existe.

Todo lo que no aparece aquí (rangos de estadísticas individuales, PC, nivel, `move:`, `gen:`, `mega` de PVP, rareza, `ex`, `rsvp`, …) solo está disponible en texto.

## Autocompletado { #autocomplete }

Varias opciones ofrecen sugerencias de autocompletado en tiempo real:

| Opción | Sugerencias |
|---|---|
| **Nombre de Pokémon** (en `/track`, `/quest`, `/raid`, `/nest`, `/maxbattle`) | Busca entre los nombres en tu idioma, en inglés y por número de Pokédex |
| **Área** (en `/area add`, `/area remove` y la opción `areas` de los comandos de seguimiento) | Las áreas que tu cuenta puede usar. Puedes elegir varias: cada una se añade a una lista separada por comas |
| **Plantilla** (en `/track template:…` y otros) | Las plantillas cargadas actualmente en este servidor (las mismas que en `!info templates`) |
| **Perfil** (en `/profile change`, `/profile delete`, `/profile copyto`) | Tus perfiles, que se muestran como `name [#number]`; al elegir uno se envía el número de perfil |
| **Horas** (en `/profile settime`, `/summary quest settime`) (5.4+) | Horas ya preparadas, como `weekday07:30`, `weekend07:00-18:00` o `08:00-20:00/2`, cada una con una breve descripción. Escribe un prefijo de día (`mon`, `w`…) para acotarlas, o una cifra para completar una hora; lo que hayas escrito siempre se ofrece en primer lugar para que puedas conservar un valor propio |
| **Forma / disfraz** (en `/track`, `/raid`) | Formas/disfraces del Pokémon elegido, con los vistos recientemente en primer lugar |
| **Tema de ayuda** (en `/help`) | Los temas de ayuda disponibles (los de administrador no aparecen para los demás) |
| **Regla de seguimiento** (en `/untrack …`) | Tus reglas existentes de ese tipo, además de "Remove ALL" |
| **Jefe de incursión / recompensa de misión** (en `/raid`, `/quest`) | Lo que el escáner ha visto de verdad en las últimas horas, obtenido en directo de los webhooks recibidos |

Empieza a escribir en el cuadro de la opción y Discord irá reduciendo la lista. El desplegable muestra un máximo de 25 sugerencias; si no aparece lo que buscas, escribe más caracteres.

## Ejemplos prácticos { #worked-examples }

### Rastrear un Pikachu cercano con IV altos { #track-a-high-iv-pikachu-nearby }

Texto:

```
!track pikachu iv:90-100 d:500
```

Barra: `/track` y rellena:

- `pokemon: pikachu`
- `iv: 90-100`
- `distance: 500`

Pulsa Intro. Poracle responde con un mensaje efímero: solo tú ves la confirmación.

### Guardar una ubicación con nombre { #save-a-named-location }

Texto:

```
!location add Home 10 Downing Street, London
```

Barra: `/location add` y rellena:

- `name: Home`
- `place: 10 Downing Street, London`

### Establecer el horario del resumen de misiones { #set-a-quest-summary-schedule }

Texto:

```
!summary quest settime weekday07:30 weekend10:00
```

Barra: `/summary quest settime` y después:

- `times: weekday07:30,weekend10:00`

La opción `times` admite una o más horas separadas por comas (o espacios), con el mismo [formato de horas](profiles.md#time-spec-grammar) que el comando de texto. Su autocompletado (5.4+) sugiere las horas de una en una, así que es más útil cuando solo quieres poner una; si quieres varias, escríbelas a mano.

## Limitaciones { #limitations }

- **No se puede actuar por otros con `user:` / `name:`.** Los comandos de barra siempre se aplican a ti; no hay forma de que un administrador los use en nombre de otra persona. Los administradores que lo necesiten deben seguir usando los comandos de texto.
- **Las respuestas son efímeras.** Tanto en un canal como en un MD, solo tú ves la respuesta. El uso de comandos de barra queda registrado en el canal de registro de MD del administrador, si hay uno configurado.
- **Las mismas restricciones que en texto.** `disabled_commands` y `command_security` se aplican a los comandos de barra exactamente igual que a los comandos con `!`, y tienes que estar registrado (excepto para `/version`).
- **Discord limita las opciones a 25 por comando.** Los filtros de texto menos habituales (movimientos, rangos de estadísticas individuales, PC/nivel, mega de PVP, …) no están disponibles como opciones de los comandos de barra; usa los comandos de texto.
- **El administrador puede limitar los comandos disponibles.** Puede elegir solo algunos con `enable = [...]` en `[discord.slash_commands]`. Si no te aparece un comando concreto, es por eso.

## Comandos solo de texto { #text-only-commands }

Estos comandos siguen siendo solo de texto, porque son operaciones de administración o no encajan en el modelo de los comandos de barra:

`!poracle`, `!poracle-test`, `!poracle-admin`, `!poracle-clean`, `!poracle-id`, `!poracle-emoji`, `!broadcast`, `!apply`, `!enable`, `!disable`, `!unregister`, `!channel`, `!webhook`, `!autocreate`, `!community`, `!role`, `!ask`, `!script`, `!userlist`, `!backup`, `!restore`, `!mute`, `!unmute`.

## Relacionado { #related }

- [Referencia de comandos](commands.md): todos los comandos de texto (los de barra usan los mismos filtros por debajo).
- [Registro](registration.md): tras registrarte, los comandos de barra funcionan igual que los de texto.
