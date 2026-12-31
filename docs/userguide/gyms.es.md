# Seguimiento de gimnasios y forts { #gym-fort-tracking }

Rastrea los cambios de equipo en los gimnasios y las actualizaciones de los forts (Poképarada / gimnasio / estación).

!!! tip "Sintaxis de los filtros"
    Los filtros tienen el formato `key:value`: `d:500`, `area:downtown`, `template:2`. Los equipos son **palabras sueltas** (`instinct`, `valor`, `red`…): no existe el prefijo `team:`. Consulta [Seguimiento de Pokémon: sintaxis de los filtros](pokemon.md#filter-syntax).

## Seguimiento de gimnasios { #gym-tracking }

Rastrea los gimnasios que cambian de equipo:

=== "Discord"

    ```
    !gym [team] [options...]
    ```

=== "Telegram"

    ```
    /gym [team] [options...]
    ```

### Rastrear por equipo { #track-by-team }

=== "Discord"

    ```
    !gym instinct                       # Gimnasios conquistados por Instinto
    !gym valor                          # Gimnasios conquistados por Valor
    !gym blue                           # Gimnasios conquistados por Sabiduría
    !gym harmony                        # Gimnasios que se quedan sin equipo (grises)
    !gym d:500                          # Cualquier cambio de equipo a menos de 500 m (sin equipo = cualquiera)
    !gym everything                     # Una regla por equipo (los cuatro equipos)
    ```

=== "Telegram"

    ```
    /gym instinct
    /gym everything
    ```

Nombres de los equipos: `instinct`/`yellow` (Instinto), `valor`/`red` (Valor), `mystic`/`blue` (Sabiduría), `harmony`/`gray` (sin equipo). El equipo es el **nuevo** equipo del gimnasio tras el cambio.

### Cambios de huecos y combates { #slot-and-battle-changes }

De forma predeterminada, una regla de gimnasio solo se activa cuando el gimnasio cambia de equipo. Añade estas palabras clave (con el guion bajo) para recibir también alertas cuando el equipo sigue siendo el mismo:

=== "Discord"

    ```
    !gym valor slot_changes             # Avisa también cuando se liberan o se ocupan huecos de defensores
    !gym everything battle_changes      # Avisa también cuando atacan un gimnasio
    !gym mystic slot_changes battle_changes
    ```

=== "Telegram"

    ```
    /gym valor slot_changes
    /gym everything battle_changes
    ```

!!! note
    `battle_changes` requiere que el administrador configure `enable_gym_battle = true` en la sección `[tracking]` de la configuración; si no, el bot responde "El seguimiento de cambios de batalla no está habilitado".

### Rastrear por distancia / áreas { #track-with-distance-areas }

=== "Discord"

    ```
    !gym instinct d:500                 # Gimnasios de Instinto a menos de 500 m
    !gym valor area:downtown            # Conquistas de Valor limitadas a un área
    ```

=== "Telegram"

    ```
    /gym instinct d:500
    ```

### Rastrear un gimnasio concreto { #track-a-specific-gym }

`gym:` vincula la regla a un solo gimnasio, por su ID o por su nombre. Los nombres de varias palabras tienen que ir unidos: usa guiones bajos o pon toda la opción entre comillas dobles:

=== "Discord"

    ```
    !gym valor gym:central_park_fountain
    !gym everything "gym:Central Park Fountain" slot_changes
    ```

=== "Telegram"

    ```
    /gym valor gym:central_park_fountain
    ```

Si el nombre coincide con varios gimnasios, el bot los lista (hasta 10) con sus ID. Los administradores pueden restringir esta opción con la clave `specificgym` en `command_security`; sin esa clave, cualquiera puede usarla.

!!! note
    `!gym` no tiene opción `ex`: ser apto para EX es un filtro de incursiones/huevos (`!raid level:5 ex`).

## Todas las opciones de gimnasios { #all-gym-options }

| Opción | Descripción | Ejemplo |
|--------|-------------|---------|
| `instinct` / `valor` / `mystic` / `harmony` (o `yellow` / `red` / `blue` / `gray`) | Filtro por equipo (el nuevo); omítelo para cualquier equipo | `valor` |
| `everything` | Una regla para cada uno de los cuatro equipos | `everything` |
| `slot_changes` | Avisa también de cambios en los huecos de defensores | `slot_changes` |
| `battle_changes` | Avisa también cuando hay un combate en el gimnasio (necesita `enable_gym_battle`) | `battle_changes` |
| `gym:<id\|name>` | Gimnasio concreto (guiones bajos o comillas para nombres de varias palabras) | `gym:hilltop_gym` |
| `d:<n>` | Distancia en metros | `d:500` |
| `location:<name>` | Distancia desde una ubicación guardada (requiere `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limita la regla a áreas concretas | `area:downtown` |
| `template:<n>` | Plantilla de la alerta | `template:2` |
| `clean` | Borra automáticamente las alertas caducadas | `clean` |
| `remove` | Elimina el seguimiento | `remove` |

Los formatos antiguos sin dos puntos (`d500`) siguen funcionando.

## Eliminar seguimientos de gimnasios { #removing-gym-tracks }

=== "Discord"

    ```
    !gym remove instinct                # Elimina las reglas de Instinto
    !gym remove id:12                   # Una regla por su ID (consulta !tracked)
    !gym remove everything              # Elimina todo el seguimiento de gimnasios
    ```

=== "Telegram"

    ```
    /gym remove instinct
    /gym remove everything
    ```

Un `!gym remove` a secas se rechaza: indica un equipo, un ID o `everything`. Consulta [Cómo funciona la eliminación](commands.md#how-removing-works).

## Seguimiento de forts { #fort-tracking }

Rastrea las modificaciones de Poképaradas, gimnasios y estaciones: forts nuevos, eliminados o desplazados, y cambios de nombre, descripción o foto:

=== "Discord"

    ```
    !fort [fort type] [change types...] [options...]
    ```

=== "Telegram"

    ```
    /fort [fort type] [change types...] [options...]
    ```

!!! note
    El seguimiento de forts está activado, salvo que el administrador lo desactive con `disable_fort_update = true` en la sección `[general]` de la configuración.

### Tipo de fort { #fort-type }

Elige uno como máximo; omítelo (o usa `everything`) para todos los tipos de fort:

| Palabra clave | Rastrea |
|---------|--------|
| `pokestop` | Poképaradas |
| `gym` | Gimnasios |
| `station` | Nodos Energéticos (Power Spots) / estaciones |
| `everything` | Todos los anteriores (predeterminado) |

### Tipos de cambio { #change-types }

Añade tantos como quieras; si no pones ninguno, recibirás alertas de cualquier cambio:

| Palabra clave | Avisa cuando |
|---------|-------------|
| `new` | Se añade un fort |
| `removal` | Se elimina un fort |
| `location` | Un fort cambia de sitio |
| `name` | Cambia el nombre |
| `description` | Cambia la descripción |
| `photo` | Cambia la foto |

Añade `include_empty` para recibir también alertas de forts sin nombre o sin descripción (de forma predeterminada se omiten).

=== "Discord"

    ```
    !fort pokestop new                  # Poképaradas nuevas
    !fort gym name photo                # Cambios de nombre o foto en gimnasios
    !fort everything removal d:1000     # Cualquier fort eliminado a menos de 1 km
    !fort new include_empty area:downtown
    ```

=== "Telegram"

    ```
    /fort pokestop new
    /fort everything removal d:1000
    ```

## Todas las opciones de forts { #all-fort-options }

| Opción | Descripción | Ejemplo |
|--------|-------------|---------|
| `pokestop` / `gym` / `station` / `everything` | Tipo de fort | `pokestop` |
| `new` / `removal` / `location` / `name` / `description` / `photo` | Tipos de cambio | `new` |
| `include_empty` | Incluye los forts sin nombre/descripción | `include_empty` |
| `d:<n>` | Distancia en metros | `d:1000` |
| `location:<name>` | Distancia desde una ubicación guardada (requiere `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limita la regla a áreas concretas | `area:downtown` |
| `template:<n>` | Plantilla de la alerta | `template:2` |
| `remove` | Elimina el seguimiento | `remove` |

`!fort` no acepta `clean` ni `edit`.

## Eliminar seguimientos de forts { #removing-fort-tracks }

=== "Discord"

    ```
    !fort remove pokestop               # Elimina tus reglas de fort de Poképaradas
    !fort remove id:12                  # Una regla por su ID (consulta !tracked)
    !fort remove everything             # Elimina todo el seguimiento de forts
    ```

=== "Telegram"

    ```
    /fort remove pokestop
    /fort remove everything
    ```

Un `!fort remove` a secas se rechaza: indica un tipo de fort (o varios), un ID o `everything`. Consulta [Cómo funciona la eliminación](commands.md#how-removing-works).
