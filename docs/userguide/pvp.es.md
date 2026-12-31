# Seguimiento PVP { #pvp-tracking }

Rastrea Pokémon según su puesto en las ligas PVP (jugador contra jugador). PoracleNG calcula los puestos PVP de la Liga Super, la Liga Ultra y la Liga Pequeña (Little League).

!!! tip "Sintaxis de los filtros"
    Los filtros PVP tienen el formato `key:value`: `great:5`, `ultra:1-10`, `greatcp:1400`. Un solo número con dos puntos (`great:5`) significa «puesto 5 o mejor»; es preferible usar rangos (`great:1-5`) cuando quieras límites explícitos. Consulta [Seguimiento de Pokémon: sintaxis de los filtros](pokemon.md#filter-syntax) para ver todas las convenciones.

## Cómo funcionan los puestos PVP { #how-pvp-ranks-work }

Los puestos PVP se calculan a partir del producto de estadísticas del Pokémon (ATK × DEF × STA) con el límite de PC de la liga. El puesto 1 es la mejor combinación de IV posible para esa liga. **Cuanto más bajo es el número, mejor.**

## Seguimiento PVP básico { #basic-pvp-tracking }

Rastrea Pokémon por su puesto PVP en una liga concreta:

=== "Discord"

    ```
    !track pikachu great:5              # Puestos 1-5 en la Liga Super
    !track pikachu ultra:10             # Puestos 1-10 en la Liga Ultra
    !track pikachu little:5             # Puestos 1-5 en la Liga Pequeña
    ```

=== "Telegram"

    ```
    /track pikachu great:5
    /track pikachu ultra:10
    /track pikachu little:5
    ```

### Rastrear un rango de puestos { #track-a-range-of-ranks }

=== "Discord"

    ```
    !track pikachu great:1-5            # Del puesto 1 al 5 en la Liga Super
    !track pikachu ultra:1-3            # Los 3 mejores de la Liga Ultra
    ```

=== "Telegram"

    ```
    /track pikachu great:1-5
    ```

### Límite del mejor puesto { #best-rank-bound }

`great:5` significa puestos 1–5. Para fijar solo el *mejor* puesto que quieres (por ejemplo, para saltarte los primeros puestos que ya tienes), usa `greathigh:` / `ultrahigh:` / `littlehigh:`:

=== "Discord"

    ```
    !track pikachu greathigh:3 great:20  # Del puesto 3 al 20 en la Liga Super
    ```

=== "Telegram"

    ```
    /track pikachu greathigh:3 great:20
    ```

### Rastrear con PC mínimos { #track-with-minimum-cp }

Asegúrate de que el Pokémon tenga unos PC mínimos para esa liga:

=== "Discord"

    ```
    !track pikachu great:5 greatcp:1400  # Liga Super, puesto 5 o mejor, PC >= 1400
    !track pikachu ultra:10 ultracp:2350 # Liga Ultra, puesto 10 o mejor, PC >= 2350
    ```

=== "Telegram"

    ```
    /track pikachu great:5 greatcp:1400
    ```

### Rastrear todo por puesto PVP { #track-everything-by-pvp-rank }

=== "Discord"

    ```
    !track everything great:1           # Todos los Pokémon de puesto 1 en la Liga Super
    !track everything ultra:5           # Todos los Pokémon entre los 5 mejores de la Liga Ultra
    ```

=== "Telegram"

    ```
    /track everything great:1
    /track everything ultra:5
    ```

### Combinar varias ligas { #combine-multiple-leagues }

Puedes combinar varias ligas en un solo comando (basta con que coincida una de ellas):

=== "Discord"

    ```
    !track pikachu great:1-10 ultra:1-10
    ```

=== "Telegram"

    ```
    /track pikachu great:1-10 ultra:1-10
    ```

### PVP con tope de nivel { #pvp-with-level-cap }

Indica un tope de nivel PVP para los cálculos:

=== "Discord"

    ```
    !track pikachu great:5 cap:50       # Puesto 5 en la Liga Super con tope de nivel 50
    !track pikachu great:5 cap:51       # Con tope de nivel 51 (mejor compañero)
    ```

=== "Telegram"

    ```
    /track pikachu great:5 cap:50
    ```

!!! note
    Los topes de nivel disponibles dependen de la configuración de tu administrador (`[pvp] level_caps`). Usa `cap:0` para aceptar cualquiera de los topes configurados. Si pides un tope que no está configurado, se rechaza y se muestra la lista de topes válidos.

## Puestos de megaevoluciones { #mega-evolution-ranks }

Los puestos PVP se pueden calcular tanto para la forma base de un Pokémon como para su megaevolución. Añade `mega` a una regla PVP para que se tenga en cuenta el puesto de la megaevolución:

=== "Discord"

    ```
    !track charmander+ great:10 mega     # Puesto como cualquier megaevolución (Mega X o Mega Y)
    !track charizard ultra:5 mega:x      # Puesto solo como Mega-Charizard X
    !track charizard ultra:5 mega:y      # Puesto solo como Mega-Charizard Y
    ```

=== "Telegram"

    ```
    /track charmander+ great:10 mega
    /track charizard ultra:5 mega:x
    ```

| Regla | Coincide con |
|------|---------|
| sin `mega` | Solo puestos de la forma base, salvo que tu administrador haya activado `[pvp] include_mega_evolution`; en ese caso también cuentan los puestos de megaevoluciones |
| `mega` | Solo puestos de megaevoluciones / evoluciones temporales (cualquier variante) |
| `mega:x` / `mega:y` | Solo esa variante concreta de megaevolución |

Las palabras clave `mega` siempre tienen prioridad sobre el valor predeterminado `include_mega_evolution` del servidor.

!!! note
    `mega` solo tiene efecto junto con un filtro de liga (`great:`, `ultra:`, `little:` …); en una regla que no sea de PVP se ignora. Si pides `mega:x` / `mega:y` para una especie que no tiene esa megaevolución, la regla se guarda igualmente, pero la respuesta te avisa de que nunca podrá coincidir.

## Límites del servidor { #server-limits }

Los ajustes `[pvp]` de tu administrador limitan lo que puedes rastrear:

- **Peor puesto**: el puesto que pides no puede pasar de `filter_max_rank` (10 en la configuración de ejemplo). Con ese ajuste, `great:100` se guarda como `great:10`.
- **PC mínimos**: a las reglas de liga se les asignan unos PC mínimos de al menos `filter_great_min_cp` / `filter_ultra_min_cp` / `filter_little_min_cp` (1400 / 2350 / 450 en la configuración de ejemplo), aunque indiques un valor más bajo en `greatcp:`, etc.
- **Permisos**: tu administrador puede restringir el seguimiento PVP a determinados usuarios o roles.

## Combinar PVP con otros filtros { #combining-pvp-with-other-filters }

El seguimiento PVP se puede combinar con otras opciones de seguimiento de Pokémon:

=== "Discord"

    ```
    !track pikachu great:5 d:500        # Puesto 5 en la Liga Super, a menos de 500 m
    !track pikachu great:5 clean        # Con borrado automático
    !track pikachu great:5 template:2   # Con una plantilla concreta
    ```

=== "Telegram"

    ```
    /track pikachu great:5 d:500
    ```

## Opciones de PVP { #pvp-options }

| Opción | Descripción | Ejemplo |
|--------|-------------|---------|
| `great:<n>` o `great:<low>-<high>` | Puesto en la Liga Super (1500 PC) | `great:5`, `great:1-5` |
| `ultra:<n>` o `ultra:<low>-<high>` | Puesto en la Liga Ultra (2500 PC) | `ultra:10`, `ultra:1-10` |
| `little:<n>` o `little:<low>-<high>` | Puesto en la Liga Pequeña (500 PC) | `little:5`, `little:1-5` |
| `greathigh:<n>`, `ultrahigh:<n>`, `littlehigh:<n>` | Mejor puesto que aceptas | `greathigh:3` |
| `greatcp:<n>` | PC mínimos para la Liga Super | `greatcp:1400` |
| `ultracp:<n>` | PC mínimos para la Liga Ultra | `ultracp:2350` |
| `littlecp:<n>` | PC mínimos para la Liga Pequeña | `littlecp:450` |
| `cap:<n>` | Tope de nivel PVP | `cap:50`, `cap:51` |
| `mega` | Tiene en cuenta los puestos de megaevoluciones (cualquier variante) | `mega` |
| `mega:x`, `mega:y` | Tiene en cuenta los puestos de una variante concreta de megaevolución | `mega:x` |

Los formatos antiguos sin dos puntos (`great5`, `greatcp1400`, `cap50`) siguen funcionando.

## Cómo son las alertas { #how-alerts-look }

Cuando un Pokémon coincide con tu seguimiento PVP, la alerta incluye:

- El puesto PVP en la liga correspondiente
- Los PC con el límite de la liga
- El porcentaje del producto de estadísticas
- Si el Pokémon puede evolucionar a otro con un buen puesto PVP, también se incluye esa información (si tu administrador ha activado el seguimiento directo de evoluciones)
