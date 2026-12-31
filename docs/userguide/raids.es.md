# Incursiones y huevos { #raids-eggs }

Rastrea jefes de incursión y huevos de incursión por nivel, Pokémon, equipo y mucho más.

!!! tip "Sintaxis de los filtros"
    Los filtros tienen el formato `key:value`; por ejemplo, `level:5`, `d:1000`, `move:psystrike`. Los formatos antiguos `level5` / `d1000` se siguen aceptando. Los equipos son **palabras sueltas** (`valor`, `red`): no existe el prefijo `team:`. Consulta [Seguimiento de Pokémon: sintaxis de los filtros](pokemon.md#filter-syntax) para ver todas las convenciones.

!!! note "Palabras clave de varias palabras"
    El bot separa los comandos por espacios, así que las palabras clave que contienen un espacio se deben escribir con guiones bajos (o entre comillas dobles): `mega_legendary`, `shadow_legendary`, `ultra_beast`, `rsvp_only`, `no_rsvp`. Si escribes `mega legendary` con un espacio, se interpreta como dos palabras distintas.

## Seguimiento de incursiones { #raid-tracking }

Rastrea jefes de incursión concretos:

=== "Discord"

    ```
    !raid mewtwo                        # Rastrea incursiones de Mewtwo
    !raid articuno zapdos moltres       # Varios jefes, basta con que coincida uno
    !raid level:5                       # Todas las incursiones de nivel 5
    ```

=== "Telegram"

    ```
    /raid mewtwo
    /raid articuno zapdos moltres
    /raid level:5
    ```

### Rastrear por nivel { #track-by-level }

=== "Discord"

    ```
    !raid level:1                       # Incursiones de nivel 1
    !raid level:3                       # Incursiones de nivel 3
    !raid level:1-5                     # Niveles del 1 al 5 (una regla por nivel)
    !raid legendary                     # Nivel 5
    !raid mega                          # Nivel 6 (megaincursiones)
    !raid mega_legendary                # Nivel 7
    !raid ultra_beast                   # Nivel 8
    !raid elite                         # Nivel 9
    !raid primal                        # Nivel 10
    !raid shadow                        # Todos los niveles oscuros (11-15)
    !raid shadow_legendary              # Solo nivel 15
    !raid everything                    # Todos los niveles de incursión
    ```

=== "Telegram"

    ```
    /raid level:5
    /raid shadow
    /raid everything
    ```

Solo se lee **un** filtro de nivel por comando: `!raid legendary mega` o `!raid level:1 level:3` rechazan la segunda palabra. Usa un rango (`level:1-5`), comandos separados o el separador `|` para añadir varios en un solo mensaje:

```
!raid legendary | mega | shadow_legendary
```

| Nivel | Palabra clave |
|-------|--------------|
| 1–4 | `level:1` … `level:4` |
| 5 | `legendary` |
| 6 | `mega` |
| 7 | `mega_legendary` |
| 8 | `ultra_beast` |
| 9 | `elite` |
| 10 | `primal` |
| 11–14 | `level:11` … `level:14` (oscuras de 1–4 estrellas) |
| 15 | `shadow_legendary` |
| 11–15 | `shadow` (todos los niveles oscuros) |

!!! warning "En las incursiones no se puede rastrear por tipo ni por generación"
    Las reglas de incursión son *por jefe* o *por nivel*. Los nombres de tipos de Pokémon (`dragon`, `fire`) y `gen:` no son filtros de incursión: en 5.4+, `!raid dragon` o `!raid everything gen:1` se rechazan con "No reconocido: …" y no se guarda nada. (Las versiones anteriores los ignoraban sin avisar en las reglas por nivel, así que `!raid everything dragon` rastreaba todas las incursiones). Indica en su lugar los jefes que quieras.

### Rastrear por forma o disfraz { #track-by-form-or-costume }

`form:` limita un jefe concreto a una sola forma; `costume:` acota por disfraz (nombre o ID, `costume:0` = sin disfraz):

=== "Discord"

    ```
    !raid giratina form:origin          # Solo Giratina en Forma Origen
    !raid pikachu costume:0             # Solo Pikachu sin disfraz
    !raid level:1 costume:5             # Incursiones de nivel 1 con el disfraz de ID 5
    ```

=== "Telegram"

    ```
    /raid giratina form:origin
    /raid pikachu costume:0
    ```

Si el nombre de la forma o del disfraz es desconocido, se rechaza con un error en lugar de rastrear todas las formas sin avisar. Usa `!info <pokemon> forms` / `!info <pokemon> costumes` para ver los nombres válidos.

### Rastrear por equipo { #track-by-team }

Filtra las incursiones en gimnasios controlados por un equipo concreto. Los equipos son palabras sueltas:

=== "Discord"

    ```
    !raid mewtwo instinct               # Mewtwo en gimnasios amarillos
    !raid level:5 valor                 # Nivel 5 en gimnasios rojos
    !raid level:5 blue                  # Nivel 5 en gimnasios azules (Sabiduría)
    !raid level:5 harmony               # Nivel 5 en gimnasios sin equipo (grises)
    ```

=== "Telegram"

    ```
    /raid mewtwo instinct
    /raid level:5 valor
    ```

Nombres de los equipos: `instinct`/`yellow` (Instinto), `valor`/`red` (Valor), `mystic`/`blue` (Sabiduría), `harmony`/`gray` (sin equipo).

### Rastrear incursiones en gimnasios EX { #track-ex-eligible-raids }

=== "Discord"

    ```
    !raid level:5 ex                    # Incursiones de nivel 5 solo en gimnasios aptos para EX
    ```

=== "Telegram"

    ```
    /raid level:5 ex
    ```

### Rastrear un gimnasio concreto { #track-a-specific-gym }

`gym:` vincula la regla a un solo gimnasio, por su ID o por su nombre. Los nombres de varias palabras tienen que ir unidos: usa guiones bajos o pon toda la opción entre comillas dobles:

=== "Discord"

    ```
    !raid level:5 gym:central_park_fountain
    !raid level:5 "gym:Central Park Fountain"
    ```

=== "Telegram"

    ```
    /raid level:5 gym:central_park_fountain
    ```

Si el nombre coincide con varios gimnasios, el bot los lista (hasta 10) con sus ID para que puedas repetir el comando con el ID exacto. Para buscar gimnasios, la base de datos del escáner tiene que estar configurada.

### Rastrear por movimiento { #track-by-move }

=== "Discord"

    ```
    !raid mewtwo move:psystrike         # Mewtwo con Onda Mental
    !raid mewtwo move:ice_beam          # Guiones bajos (o "ice beam") si el movimiento tiene varias palabras
    ```

=== "Telegram"

    ```
    /raid mewtwo move:psystrike
    ```

Si el bot no reconoce el nombre del movimiento, lo rechaza con "Unknown move: …" (5.4+). Las versiones anteriores lo interpretaban como «cualquier movimiento» y rastreaban al jefe de todos modos. Usa `!info moves` para comprobar los nombres de los movimientos.

### Rastrear por distancia / áreas { #track-with-distance-areas }

=== "Discord"

    ```
    !raid level:5 d:1000                # Nivel 5 a menos de 1 km de tu ubicación predeterminada
    !raid level:5 d:1500 location:Work  # A 1,5 km de tu ubicación guardada "Work"
    !raid level:5 area:financial        # Nivel 5 limitado a un área
    ```

=== "Telegram"

    ```
    /raid level:5 d:1000
    /raid level:5 area:financial
    ```

Consulta [Áreas y ubicaciones](areas.md#per-rule-overrides) para ver las normas de `location:` y `area:`.

### Actualizaciones de asistencia (RSVP) { #rsvp-updates }

=== "Discord"

    ```
    !raid level:5 rsvp                  # Primera alerta y una actualización cada vez que cambia la asistencia
    !raid level:5 rsvp_only             # Solo avisa mientras la incursión tenga asistencias previstas
    !raid level:5 no_rsvp               # Solo la primera alerta (lo predeterminado)
    ```

=== "Telegram"

    ```
    /raid level:5 rsvp
    /raid level:5 rsvp_only
    ```

## Seguimiento de huevos { #egg-tracking }

Rastrea huevos de incursión antes de que eclosionen:

=== "Discord"

    ```
    !egg level:5                        # Huevos de nivel 5
    !egg level:1-3                      # Huevos de nivel 1, 2 y 3
    !egg level:1 | level:3              # Huevos de nivel 1 y de nivel 3
    !egg shadow                         # Todos los niveles de huevos oscuros
    !egg everything                     # Todos los niveles de huevo
    ```

=== "Telegram"

    ```
    /egg level:5
    /egg everything
    ```

### Opciones de huevos { #egg-options }

Los huevos admiten las mismas opciones que las incursiones en cuanto a nombres de nivel, equipo, gimnasio, distancia, área, EX, asistencia (RSVP), `clean`/`edit` y plantilla (pero no Pokémon, `form:`, `costume:` ni `move:`):

=== "Discord"

    ```
    !egg level:5 ex                     # Huevos de nivel 5 en gimnasios EX
    !egg level:5 instinct d:500         # Huevos de nivel 5 en gimnasios amarillos a menos de 500 m
    ```

=== "Telegram"

    ```
    /egg level:5 ex
    ```

## Todas las opciones de incursiones y huevos { #all-raidegg-options }

| Opción | Descripción | Ejemplo |
|--------|-------------|---------|
| `<pokemon>` | Jefe de incursión (solo incursiones); el sufijo `+` añade las evoluciones | `mewtwo` |
| `level:<n>` / `level:<n>-<m>` | Nivel de incursión o rango de niveles | `level:5` |
| `legendary` / `mega` / `mega_legendary` / `ultra_beast` / `elite` / `primal` / `shadow` / `shadow_legendary` | Nombres de nivel (consulta la tabla anterior) | `legendary` |
| `form:<name>` | Forma del jefe (solo incursiones) | `form:origin` |
| `costume:<name\|id>` | Disfraz del jefe; `costume:0` = sin disfraz (solo incursiones) | `costume:0` |
| `move:<name>` | Movimiento concreto (solo incursiones) | `move:psystrike` |
| `instinct` / `valor` / `mystic` / `harmony` (o `yellow` / `red` / `blue` / `gray`) | Filtro por equipo del gimnasio | `valor` |
| `ex` | Solo gimnasios aptos para EX | `ex` |
| `gym:<id\|name>` | Gimnasio concreto (guiones bajos o comillas para nombres de varias palabras) | `gym:hilltop_gym` |
| `d:<n>` | Distancia en metros | `d:1000` |
| `location:<name>` | Distancia desde una ubicación guardada (requiere `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limita la regla a áreas concretas | `area:downtown` |
| `rsvp` | Primera alerta y actualizaciones cuando cambia la asistencia | `rsvp` |
| `rsvp_only` | Solo avisa mientras haya asistencias confirmadas | `rsvp_only` |
| `no_rsvp` | Solo la primera alerta (predeterminado) | `no_rsvp` |
| `template:<n>` | Plantilla de la alerta | `template:2` |
| `clean` | Borra automáticamente la alerta cuando termina la incursión | `clean` |
| `edit` | Un único mensaje que se edita a medida que la incursión se actualiza | `edit` |
| `everything` | Todos los niveles | `everything` |
| `remove` | Elimina el seguimiento | `remove` |

Los formatos antiguos sin dos puntos (`level5`, `d1000`) siguen funcionando.

## Eliminar seguimientos { #removing-tracks }

=== "Discord"

    ```
    !raid remove mewtwo                 # Deja de rastrear incursiones de Mewtwo (todas las formas)
    !raid remove pikachu costume:0      # Solo la regla de Pikachu sin disfraz
    !raid remove level:5                # Deja de rastrear incursiones de nivel 5
    !raid remove everything             # Elimina todo el seguimiento de incursiones
    !raid remove id:12                  # Elimina una regla de incursión por su ID (consulta !tracked)
    !egg remove level:5                 # Deja de rastrear huevos de nivel 5
    !egg remove everything              # Elimina todo el seguimiento de huevos
    !untrack raid id:12                 # Igual que !raid remove id:12
    ```

=== "Telegram"

    ```
    /raid remove mewtwo
    /raid remove everything
    /egg remove everything
    ```

`form:` **no** se acepta al eliminar: la eliminación afecta a toda la especie, así que `!raid remove giratina form:origin` se rechaza en lugar de borrar todas las reglas de Giratina. Para eliminar la regla de una sola forma, usa su ID, que aparece en `!tracked` (`!raid remove id:12`).

Tampoco se acepta al eliminar un equipo, un movimiento ni ningún otro filtro: `!raid remove level:5 mystic` se rechaza para que no borre por accidente las reglas de nivel 5 de todos los equipos. `costume:` funciona junto a un Pokémon indicado, un nivel o `everything`. Un `!raid remove` o `!egg remove` a secas se rechaza. Consulta [Cómo funciona la eliminación](commands.md#how-removing-works).

!!! note
    Un `!untrack id:12` normal elimina una regla **de Pokémon**. Para las reglas de incursiones y huevos usa `!raid remove id:12` / `!egg remove id:12`, o bien `!untrack raid id:12` / `!untrack egg id:12`.
