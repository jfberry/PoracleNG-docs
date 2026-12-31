# Seguimiento de nidos { #nest-tracking }

Rastrea los cambios de Pokémon en los nidos de tus áreas.

!!! tip "Sintaxis de los filtros"
    Los filtros tienen el formato `key:value`: `d:2000`, `area:downtown`, `template:2`. El formato antiguo `d2000` se sigue aceptando. Consulta [Seguimiento de Pokémon: sintaxis de los filtros](pokemon.md#filter-syntax).

## Uso básico { #basic-usage }

=== "Discord"

    ```
    !nest <pokemon> [options...]
    ```

=== "Telegram"

    ```
    /nest <pokemon> [options...]
    ```

## Ejemplos { #examples }

=== "Discord"

    ```
    !nest pikachu                       # Rastrea nidos de Pikachu
    !nest gible                         # Rastrea nidos de Gible
    !nest everything                    # Rastrea todos los cambios de nidos
    !nest pikachu d:2000                # Nidos de Pikachu a menos de 2 km
    !nest gible area:downtown           # Nidos de Gible limitados a un área
    !nest pikachu minspawn:10           # Solo nidos con una media de 10 o más apariciones por hora
    !nest everything minspawn:20        # Cualquier nido con una media de 20 o más apariciones por hora
    !nest vulpix form:alola             # Solo nidos de Vulpix de Alola
    ```

=== "Telegram"

    ```
    /nest pikachu
    /nest everything
    /nest pikachu d:2000
    ```

## Todas las opciones de nidos { #all-nest-options }

| Opción | Descripción | Ejemplo |
|--------|-------------|---------|
| `<pokemon>` | Nombre o ID del Pokémon | `pikachu`, `25` |
| `minspawn:<n>` | Media mínima de apariciones por hora en el nido | `minspawn:10` |
| `form:<name>` | Filtro de forma (solo con Pokémon indicados) | `form:alola` |
| `gen:<n>` | Acota `everything` o los Pokémon indicados a una generación | `gen:4` |
| `<type>` | Acota `everything` o los Pokémon indicados a un tipo | `dragon` |
| `d:<n>` | Distancia en metros | `d:2000` |
| `location:<name>` | Distancia desde una ubicación guardada (requiere `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limita la regla a áreas concretas | `area:downtown` |
| `template:<n>` | Plantilla de la alerta | `template:2` |
| `clean` | Borra automáticamente las alertas caducadas | `clean` |
| `everything` | Todos los Pokémon de nidos | `everything` |
| `remove` | Elimina el seguimiento | `remove` |

Los formatos antiguos sin dos puntos (`d2000`, `minspawn10`) siguen funcionando.

!!! note "Tipo y generación"
    Los nombres de tipo y `gen:` **acotan `everything` o una lista de Pokémon que hayas indicado** (muy práctico con el sufijo de evolución `+`; por ejemplo, `!nest bulbasaur+ charmander+ fire`). Por sí solos (`!nest dragon`) responden "Ningún Pokémon especificado". Con `everything` (`!nest everything gen:1`, `!nest everything fire`) funcionan como en `!track`: se guarda una regla por cada especie que coincide, en lugar de una única regla general (5.4+; las versiones anteriores ignoraban el filtro y rastreaban todos los nidos).

## Eliminar seguimientos { #removing-tracks }

=== "Discord"

    ```
    !nest remove pikachu                # Todas las reglas de nidos de Pikachu (todas las formas)
    !nest remove id:12                  # Una regla por su ID (consulta !tracked)
    !nest remove everything             # Elimina todo el seguimiento de nidos
    !nest remove everything gen:1       # Solo las reglas de especies de 1.ª generación
    ```

=== "Telegram"

    ```
    /nest remove pikachu
    /nest remove everything
    ```

`form:` no se acepta al eliminar: la eliminación afecta a toda la especie. Elimina la regla de una sola forma por su ID. Un `!nest remove` a secas se rechaza. Consulta [Cómo funciona la eliminación](commands.md#how-removing-works).
