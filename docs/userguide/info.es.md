# Información y consultas { #info-lookups }

`!info` busca datos de Pokémon, de objetos y del estado actual del juego. No necesitas tener ningún seguimiento: son consultas de solo lectura que puedes hacer en cualquier momento para planificar tus reglas de seguimiento.

## Datos de un Pokémon { #pokemon-details }

=== "Discord"

    ```
    !info pikachu                       # Por nombre
    !info 25                            # ...o por número de Pokédex
    !info vulpix form:alola             # Una forma concreta
    !info pikachu forms                 # Lista completa de formas
    !info pikachu costumes              # Disfraces de Pikachu vistos recientemente
    ```

=== "Telegram"

    ```
    /info pikachu
    /info 25
    /info vulpix form:alola
    /info pikachu forms
    ```

Devuelve las estadísticas base, la generación, los tipos (con la potenciación por clima y las ventajas y debilidades de tipo), la cadena evolutiva y los PC con 100 % de IV en los niveles 15, 20, 25, 40, 50 y 51. Si tu servidor tiene datos, también muestra la tasa de shiny observada y estas secciones:

| Sección | Qué muestra |
|---------|---------------|
| Recently-seen forms | Formas de esta especie vistas en apariciones recientes |
| Recently-seen raid forms | Formas vistas recientemente en jefes de incursión |
| Recently-seen costumes | Disfraces vistos recientemente en apariciones |
| Recently-seen raid costumes | Disfraces vistos recientemente en jefes de incursión |
| Formas disponibles | Todas las formas de los datos del juego (las 10 primeras; usa `!info <pokemon> forms` para verlas todas) |

Cada entrada aparece lista para copiar y pegar en un seguimiento, por ejemplo `vulpix form:alola` o `pikachu costume:holiday_2016`, así que puedes usarla directamente en `!track` o `!raid`.

Si tu idioma no es el inglés, en 5.4+ el prefijo de forma traducido funciona en `!info <pokemon> form:…` igual que `form:` (por ejemplo, `forme:` en francés).

`!info <pokemon> forms` muestra sin recortar las listas de formas recientes y de todas las formas; `!info <pokemon> costumes` muestra todos los disfraces vistos recientemente en esa especie (apariciones e incursiones juntas).

## Disfraces { #costumes }

=== "Discord"

    ```
    !info costumes                      # Todos los disfraces conocidos: ID — nombre
    ```

=== "Telegram"

    ```
    /info costumes
    ```

Usa el ID o el nombre con `costume:`; por ejemplo, `!track pikachu costume:5`. El disfraz `0` (sin disfraz) no aparece en la lista, pero se puede usar como `costume:0`.

## Movimientos { #moves }

=== "Discord"

    ```
    !info moves                         # Lista todos los movimientos y sus ID
    ```

=== "Telegram"

    ```
    /info moves
    ```

Es útil para encontrar el valor correcto de `move:` al crear un seguimiento; por ejemplo, `!raid mewtwo move:psystrike`.

## Objetos { #items }

=== "Discord"

    ```
    !info items                         # Lista todos los objetos que reconoce el bot
    ```

=== "Telegram"

    ```
    /info items
    ```

La lista muestra el **nombre exacto que debes usar** en `!quest <item>` (cambiando los espacios por guiones bajos: `golden_razz_berry`, `silver_pinap_berry`).

## Clima actual { #current-weather }

=== "Discord"

    ```
    !info weather                       # Clima en tu ubicación
    !info weather 51.50,-0.12           # Clima en unas coordenadas concretas
    ```

=== "Telegram"

    ```
    /info weather
    /info weather 51.50,-0.12
    ```

Muestra el clima actual del juego en la celda meteorológica S2 de tu `!location` (o de las coordenadas que indiques), los tipos que potencia y, cuando está disponible, el pronóstico para la próxima hora.

## Plantillas disponibles { #available-templates }

=== "Discord"

    ```
    !info templates                     # Números de plantilla DTS cargados en este servidor
    ```

=== "Telegram"

    ```
    /info templates
    ```

La lista te indica qué valores de `template:N` puedes usar en tus reglas de seguimiento; por ejemplo, si `!info templates` muestra `1, 2, dark`, entonces `!track pikachu template:dark` es válido.

## Categorías de rareza { #rarity-tiers }

=== "Discord"

    ```
    !info rarity                        # Desglose por categoría: de común a ultra raro
    ```

=== "Telegram"

    ```
    /info rarity
    ```

Muestra qué especies hay en cada categoría de rareza. Combínalo con los filtros `rarity:`; por ejemplo, `!track everything rarity:4-5` para rastrear todo lo muy raro o ultra raro.

## Tasas de shiny { #shiny-rates }

=== "Discord"

    ```
    !info shiny                         # Tasas de shiny observadas por especie
    ```

=== "Telegram"

    ```
    /info shiny
    ```

Se basan en una muestra y son propias de cada servidor: las tasas reflejan lo que ha observado el escáner de *tu* servidor, no las tasas base del juego.

## Consultas de administrador { #admin-lookups }

Los administradores también tienen:

| Comando | Descripción |
|---------|-------------|
| `!info dts` | Resumen de las plantillas DTS cargadas por tipo y plataforma |
| `!info translate <word>` | Depura una traducción: búsqueda directa/inversa de la clave de una palabra |

`!info poracle` e `!info config` han pasado a ser `!poracle-admin status` y `!poracle-admin config`; los formatos antiguos solo muestran una indicación hacia el comando nuevo.

## Relacionado { #related }

- [Seguimiento de Pokémon](pokemon.md): `!track` usa todo lo que devuelve `!info`.
- [Misiones](quests.md): `!info items` es la lista de referencia de los nombres para `!quest <item>`.
- [`!tracked`](commands.md#registration-status): consulta tus reglas de seguimiento activas.
