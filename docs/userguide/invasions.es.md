# Seguimiento de invasiones e incidentes { #invasion-incident-tracking }

Rastrea las invasiones del Team GO Rocket y otros incidentes en Poképaradas (Kecleon, Poképaradas doradas, concursos o «Showcases»).

!!! note
    `!incident` (Discord) / `/incident` (Telegram) e `!invasion` / `/invasion` son el mismo comando: ambos rastrean reclutas, líderes y eventos de Poképaradas.

!!! tip "Sintaxis de los filtros"
    Los filtros tienen el formato `key:value`: `d:500`, `area:downtown`, `template:2`. El formato antiguo `d500` se sigue aceptando. Consulta [Seguimiento de Pokémon: sintaxis de los filtros](pokemon.md#filter-syntax).

## Uso básico { #basic-usage }

=== "Discord"

    ```
    !incident <type> [options...]
    ```

=== "Telegram"

    ```
    /incident <type> [options...]
    ```

## Rastrear por tipo de recluta { #track-by-grunt-type }

=== "Discord"

    ```
    !incident dragon                    # Reclutas de tipo dragón
    !incident water                     # Reclutas de tipo agua
    !incident fire                      # Reclutas de tipo fuego
    !incident everything                # Todos los tipos de invasión
    !incident d:500                     # Sin tipo = todo (a menos de 500 m)
    ```

=== "Telegram"

    ```
    /incident dragon
    /incident everything
    ```

## Rastrear líderes { #track-leaders }

=== "Discord"

    ```
    !incident giovanni
    !incident cliff
    !incident sierra
    !incident arlo
    ```

=== "Telegram"

    ```
    /incident giovanni
    /incident cliff sierra arlo
    ```

Usa `boss` para rastrear a todos los líderes a la vez (Giovanni, Arlo, Cliff y Sierra, incluidas las variantes de eventos):

```
!incident boss
```

Otros nombres de reclutas de los datos del juego (por ejemplo, `mixed` o los reclutas de eventos `npc_*` / `player_team_leader`) se pueden escribir con guiones bajos; se reconocen con o sin ellos.

## Rastrear eventos { #track-events }

Eventos de Poképaradas que no son reclutas: Poképaradas doradas, Kecleon y concursos. Las alertas de Poképaradas doradas y de Kecleon usan la plantilla `incident`; los concursos usan la suya propia, `showcase` (clasificación y Pokémon destacado):

=== "Discord"

    ```
    !incident kecleon                   # Apariciones de Kecleon
    !incident gold-stop                 # Poképaradas doradas
    !incident showcase                  # Concursos de Pokémon
    ```

=== "Telegram"

    ```
    /incident kecleon
    /incident gold-stop
    /incident showcase
    ```

!!! note "Actualizaciones de la clasificación de los concursos"
    La alerta de un concurso se envía cuando empieza y de nuevo cada vez que cambia el primer puesto. Si la regla tiene activada la edición, esas actualizaciones editan un único mensaje en lugar de enviar otros nuevos. `!incident` no acepta la palabra clave `edit`; en 5.4+ el administrador puede activar la edición del mensaje original para todas las reglas de incidentes con `default_edit = ["incident"]` en `[tracking]`. Las alertas de concursos se pueden desactivar por completo con `disable_showcase`.

## Rastrear por género { #track-by-gender }

=== "Discord"

    ```
    !incident dragon female             # Reclutas femeninas de tipo dragón
    !incident water male                # Reclutas masculinos de tipo agua
    ```

=== "Telegram"

    ```
    /incident dragon female
    ```

## Rastrear por distancia / áreas { #track-with-distance-areas }

=== "Discord"

    ```
    !incident giovanni d:500            # Giovanni a menos de 500 m
    !incident everything d:1000         # Todas las invasiones a menos de 1 km
    !incident kecleon area:downtown     # Kecleon limitado a un área
    ```

=== "Telegram"

    ```
    /incident giovanni d:500
    /incident kecleon area:downtown
    ```

## Todas las opciones de invasiones / incidentes { #all-invasion-incident-options }

| Opción | Descripción | Ejemplo |
|--------|-------------|---------|
| `<grunt_type>` | Tipo de recluta (dragón, agua, fuego, etc.) | `dragon` |
| `<leader_name>` | Nombre del líder | `giovanni` |
| `boss` | Todos los líderes (Giovanni, Arlo, Cliff, Sierra) | `boss` |
| `<event>` | Nombre del evento (`kecleon`, `gold-stop`, `showcase`) | `kecleon` |
| `male` | Solo reclutas masculinos | `male` |
| `female` | Solo reclutas femeninas | `female` |
| `d:<n>` | Distancia en metros | `d:500` |
| `location:<name>` | Distancia desde una ubicación guardada (requiere `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limita la regla a áreas concretas | `area:downtown` |
| `template:<n>` | Plantilla de la alerta | `template:2` |
| `clean` | Borra automáticamente las alertas caducadas | `clean` |
| `everything` | Todos los tipos de invasión (también es lo predeterminado si no se indica ningún tipo) | `everything` |
| `remove` | Elimina el seguimiento | `remove` |

Los formatos antiguos sin dos puntos (`d500`) siguen funcionando. `edit` no se acepta en `!incident` / `!invasion`.

## Eliminar seguimientos { #removing-tracks }

=== "Discord"

    ```
    !incident remove dragon             # Deja de rastrear reclutas de tipo dragón
    !incident remove dragon female      # Solo la regla de reclutas femeninas de tipo dragón
    !incident remove everything female  # Todas las reglas solo para reclutas femeninas
    !incident remove everything         # Elimina todo el seguimiento de invasiones
    !incident remove id:12              # Una regla por su ID (consulta !tracked)
    !untrack incident id:12             # Igual que !incident remove id:12
    ```

=== "Telegram"

    ```
    /incident remove dragon
    /incident remove everything
    ```

Un `!incident remove` (o `!invasion remove`) a secas se rechaza: indica un tipo, un ID o `everything`. Un género limita la eliminación a las reglas con ese género, pero necesita ir acompañado de un tipo o de `everything`. Consulta [Cómo funciona la eliminación](commands.md#how-removing-works).

Cualquier palabra que no sea un tipo, un líder o un evento conocido se rechaza, tanto al añadir como al eliminar: `!incident remove dragn` responde "No reconocido: dragn" y no elimina nada, e `!incident dragon watr` responde "No reconocido: watr" y no guarda nada.

!!! note "5.4+"
    En versiones anteriores, una errata después de `remove` se interpretaba como «todo» y **borraba todas las reglas de incidentes**; una errata junto a un tipo válido se descartaba sin avisar; el género se ignoraba al eliminar, y un `!incident remove` a secas lo eliminaba todo.
