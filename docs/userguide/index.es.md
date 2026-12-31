# Guía de usuario { #user-guide }

Te damos la bienvenida a la guía de usuario de PoracleNG. En esta sección se explica cómo configurar y usar el seguimiento como usuario final.

## Primeros pasos { #getting-started }

1. **[Regístrate](registration.md)**: date de alta en el bot desde Discord o Telegram
2. **[Configura tus áreas y tu ubicación](areas.md)**: añade áreas, establece una ubicación predeterminada y, si quieres, guarda ubicaciones con nombre para usarlas en reglas concretas
3. **Empieza a rastrear**: suscríbete a las alertas de lo que te interese:
   - [Pokémon](pokemon.md): apariciones salvajes, filtros de IV, nivel, rareza
   - [Incursiones y huevos](raids.md): jefes de incursión y huevos por nivel
   - [PVP](pvp.md): seguimiento de puestos en las ligas Super, Ultra y Pequeña (Little League)
   - [Misiones](quests.md): recompensas de las tareas de investigación de campo (con entrega opcional en resumen)
   - [Invasiones](invasions.md): reclutas y líderes del Team GO Rocket, Kecleon, Poképaradas doradas
   - [Cebos](lures.md): módulos cebo en Poképaradas
   - [Nidos](nests.md): Pokémon que anidan
   - [Gimnasios y forts](gyms.md): cambios de equipo, de huecos y de combate en gimnasios; actualizaciones de forts (Poképarada/gimnasio/estación)
   - [Combates Max](maxbattle.md): combates Dinamax / Gigamax
4. **Afina la configuración**: [silencia](mute.md) las alertas molestas, crea [perfiles](profiles.md) para cambiar de una configuración de seguimiento a otra o usa [`!info`](info.md) para consultar datos de Pokémon y del juego
5. **(Discord)** Si tu administrador los ha activado, tienes los mismos comandos disponibles como [comandos de barra](slash.md) con autocompletado

## Sintaxis de los comandos { #command-syntax }

=== "Discord"

    Los comandos usan el prefijo `!` (el administrador puede cambiarlo):
    ```
    !track pikachu iv90
    !area add downtown
    !tracked
    ```

=== "Telegram"

    Los comandos usan el prefijo `/`:
    ```
    /track pikachu iv90
    /area add downtown
    /tracked
    ```

    En los grupos, Telegram añade el nombre del bot cuando eliges un comando de su menú (`/tracked@YourPoracleBot`). El bot entiende ese formato en las versiones posteriores a la 5.4.0.

En toda la guía se muestran tanto la sintaxis de Discord (`!`) como la de Telegram (`/`).

<!-- translation-only -->
!!! tip "¿Y en español?"
    Los comandos de esta guía están en inglés porque esas palabras funcionan en todos los servidores. Muchas opciones también existen en español: consulta [Palabras clave en español](commands.md#translated-keywords).
<!-- /translation-only -->

## Referencia rápida { #quick-reference }

Consulta la [Referencia de comandos](commands.md) para ver una tabla completa con todos los comandos y opciones.

## Perfiles { #profiles }

Usa los [perfiles](profiles.md) para guardar distintas configuraciones de seguimiento y cambiar de una a otra (por ejemplo, casa y oficina).

## Consejos { #tips }

- Tienes que configurar al menos un área o una ubicación para empezar a recibir alertas
- Usa `!tracked` para ver todas tus suscripciones de seguimiento actuales y los silencios activos
- Usa `!stop` para pausar todas las alertas indefinidamente y `!start` para reanudarlas; si solo quieres silencio durante un tiempo, usa [`!mute`](mute.md)
- Todos los comandos de seguimiento admiten la palabra clave `remove` para borrar una suscripción. Indica qué quieres eliminar o usa `remove everything`; un `remove` a secas se rechaza
- Las opciones de filtro tienen el formato `key:value`: `iv:90-100`, `cp:2000-3000`, `d:500`. Es preferible usar rangos (`low-high`) en lugar de parejas `miniv:`/`maxiv:`; un mínimo con dos puntos (`iv:99`) sirve perfectamente si solo quieres fijar un límite inferior
- Las palabras clave con espacios se escriben con guiones bajos o entre comillas: `no_rsvp`, `mega_legendary`, `area:city_centre`, `gym:"Hilltop Gym"`
- Añade `help` después de cualquier comando (por ejemplo, `!raid help`) para ver cómo se usa
- Los comandos no distinguen entre mayúsculas y minúsculas
