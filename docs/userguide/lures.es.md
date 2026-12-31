# Seguimiento de cebos { #lure-tracking }

Rastrea los módulos cebo colocados en Poképaradas.

!!! tip "Sintaxis de los filtros"
    Los filtros tienen el formato `key:value`: `d:500`, `area:downtown`, `template:2`. El formato antiguo `d500` se sigue aceptando. Consulta [Seguimiento de Pokémon: sintaxis de los filtros](pokemon.md#filter-syntax).

## Uso básico { #basic-usage }

=== "Discord"

    ```
    !lure <type> [options...]
    ```

=== "Telegram"

    ```
    /lure <type> [options...]
    ```

## Tipos de cebo { #lure-types }

| Tipo | Nombre |
|------|------|
| `normal` | Módulo cebo normal (estándar) |
| `glacial` | Módulo cebo glacial |
| `mossy` | Módulo cebo musgo |
| `magnetic` | Módulo cebo magnético |
| `rainy` | Módulo cebo lluvioso |
| `sparkly` | Módulo cebo brillante |
| `everything` | Todos los tipos de cebo |

Si indicas varios tipos, se crea **una regla por tipo**, así que cada una aparece por separado en `!tracked` (y se puede eliminar por separado). `everything` es una única regla de «cualquier cebo».

## Ejemplos { #examples }

=== "Discord"

    ```
    !lure glacial                       # Rastrea cebos glaciales
    !lure mossy magnetic                # Rastrea musgo y magnético (dos reglas)
    !lure normal glacial edit           # Normal + glacial; las actualizaciones editan el mensaje
    !lure everything                    # Rastrea todos los tipos de cebo
    !lure glacial d:500                 # Cebos glaciales a menos de 500 m
    !lure mossy area:downtown           # Cebos musgo limitados a un área
    ```

=== "Telegram"

    ```
    /lure glacial
    /lure everything
    /lure glacial d:500
    ```

## Todas las opciones de cebos { #all-lure-options }

| Opción | Descripción | Ejemplo |
|--------|-------------|---------|
| `<lure_type>` | Nombre del tipo de cebo | `glacial` |
| `d:<n>` | Distancia en metros | `d:500` |
| `location:<name>` | Distancia desde una ubicación guardada (requiere `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limita la regla a áreas concretas | `area:downtown` |
| `template:<n>` | Plantilla de la alerta | `template:2` |
| `clean` | Borra automáticamente las alertas caducadas | `clean` |
| `edit` | Las alertas repetidas del mismo cebo editan el mensaje original en lugar de enviar uno nuevo | `edit` |
| `everything` | Todos los tipos de cebo | `everything` |
| `remove` | Elimina el seguimiento | `remove` |

Los formatos antiguos sin dos puntos (`d500`) siguen funcionando.

## Eliminar seguimientos { #removing-tracks }

=== "Discord"

    ```
    !lure remove glacial                # Deja de rastrear cebos glaciales
    !lure remove mossy magnetic         # Elimina ambas reglas
    !lure remove everything             # Elimina todo el seguimiento de cebos
    !lure remove id:12                  # Una regla por su ID (consulta !tracked)
    !untrack lure id:12                 # Igual que !lure remove id:12
    ```

=== "Telegram"

    ```
    /lure remove glacial
    /lure remove everything
    /lure remove id:12
    ```

!!! note "5.4+"
    Eliminar una regla de cebo por su ID (`!lure remove id:N`, `!untrack lure id:N` o eligiendo una regla en el menú `/untrack lure` de Discord) solo funciona desde la 5.4. Las versiones anteriores respondían "No se especificó tipo de cebo", así que en ese caso elimina por tipo de cebo.

Un `!lure remove` a secas se rechaza: indica un tipo de cebo, un ID o `everything`. Consulta [Cómo funciona la eliminación](commands.md#how-removing-works).
