# Seguimiento de misiones { #quest-tracking }

Rastrea las misiones (tareas de investigación de campo) por sus recompensas: encuentros con Pokémon, objetos, polvo estelar, Pokémonedas, megaenergía y caramelos.

!!! tip "Sintaxis de los filtros"
    Los filtros tienen el formato `key:value`: `d:500`, `area:downtown`, `template:2`, `stardust:1000`, `energy:charizard`. Los formatos antiguos `d500` / `stardust500` se siguen aceptando. Los nombres de objetos de varias palabras se pueden escribir con espacios o guiones bajos: `rare candy`, `golden_razz_berry`. Consulta [Seguimiento de Pokémon: sintaxis de los filtros](pokemon.md#filter-syntax).

## Recompensas de encuentros con Pokémon { #pokemon-encounter-rewards }

=== "Discord"

    ```
    !quest spinda                       # Misiones que dan un Spinda
    !quest pikachu                      # Misiones que dan un Pikachu
    !quest everything                   # Todas las recompensas de misiones
    !quest pikachu charmander d:500     # Cualquiera de los dos Pokémon, a menos de 500 m
    !quest vulpix form:alola            # Solo encuentros con Vulpix de Alola
    !quest all_pokemon                  # Todas las recompensas de encuentro con Pokémon
    ```

=== "Telegram"

    ```
    /quest spinda
    /quest everything
    ```

### Misiones con posible shiny { #shiny-eligible-quests }

=== "Discord"

    ```
    !quest shiny spinda                 # Misiones de Spinda (puede salir shiny)
    ```

=== "Telegram"

    ```
    /quest shiny spinda
    ```

`all_pokemon` (y `all_items`, más abajo) se deben escribir con guion bajo. Junto con `everything`, son opciones masivas: si el administrador configura `everything_flag_permissions = "deny"`, solo los administradores pueden usarlas.

## Recompensas de polvo estelar { #stardust-rewards }

=== "Discord"

    ```
    !quest stardust                     # Cualquier recompensa de polvo estelar
    !quest stardust:500                 # Recompensa de polvo estelar >= 500
    !quest stardust:1000                # Recompensa de polvo estelar >= 1000
    ```

=== "Telegram"

    ```
    /quest stardust
    /quest stardust:500
    ```

## Recompensas de Pokémonedas { #pokecoin-rewards }

=== "Discord"

    ```
    !quest pokecoins                    # Cualquier recompensa de Pokémonedas
    !quest pokecoins:10                 # Recompensa de Pokémonedas >= 10
    ```

=== "Telegram"

    ```
    /quest pokecoins
    /quest pokecoins:10
    ```

## Recompensas de megaenergía { #mega-energy-rewards }

=== "Discord"

    ```
    !quest energy                       # Todas las recompensas de megaenergía
    !quest energy:charizard             # Solo megaenergía de Charizard
    !quest energy:blastoise             # Megaenergía de Blastoise
    !quest energy:charizard amount:50   # Megaenergía de Charizard, 50 o más
    ```

=== "Telegram"

    ```
    /quest energy
    /quest energy:charizard
    ```

## Recompensas de caramelos { #candy-rewards }

=== "Discord"

    ```
    !quest candy                        # Todas las recompensas de caramelos
    !quest candy:pikachu                # Solo caramelos de Pikachu
    !quest candy:lapras                 # Caramelos de Lapras
    !quest candy amount:3               # Cualquier recompensa de 3 caramelos o más
    ```

=== "Telegram"

    ```
    /quest candy
    /quest candy:pikachu
    ```

## Recompensas de objetos { #item-rewards }

Rastrea objetos concretos como recompensa. Los nombres de varias palabras funcionan con espacios o guiones bajos:

=== "Discord"

    ```
    !quest rare_candy                   # Recompensas de Caramelo Raro
    !quest silver pinap berry           # Baya Pinia Plateada
    !quest golden_razz_berry            # Baya Frambu Dorada
    !quest rare_candy amount:3          # 3 Caramelos Raros o más
    !quest all_items                    # Todas las recompensas de objetos
    ```

=== "Telegram"

    ```
    /quest rare_candy
    /quest silver_pinap_berry
    ```

Usa `!info items` para ver todos los nombres de objetos que reconoce el bot.

Cada recompensa que indiques en un mismo comando se convierte en su propia regla, así que puedes mezclar tipos:

```
!quest stardust pikachu pokecoins       # Tres reglas: polvo estelar, encuentros con Pikachu, Pokémonedas
!quest energy:charizard spinda          # Megaenergía de Charizard + encuentros con Spinda
!quest energy candy pikachu             # Megaenergía de Pikachu + caramelos de Pikachu (sin regla de encuentro con Pikachu)
```

Un `energy` o `candy` a secas se aplica a los Pokémon indicados en el mismo comando, así que esos Pokémon no se convierten además en reglas de encuentro; usa `energy:<pokemon>` / `candy:<pokemon>` si quieres ambas cosas. `everything` ya abarca todos los tipos de recompensa, por lo que se ignora cualquier otra cosa que indiques a su lado.

Puedes indicar varios objetos en un mismo comando y cada uno se convierte en su propia regla. Si una palabra no es una recompensa conocida, el bot te avisa y no se guarda nada:

```
!quest fast_tm charged_tm rare_candy
```

`amount:<n>` fija una cantidad mínima para las recompensas de objetos, caramelos y megaenergía (y funciona como `stardust:<n>` / `pokecoins:<n>` con esas palabras clave). Se aplica a todas las recompensas del comando que tengan cantidad y se ignora en los encuentros con Pokémon. Solo se rechaza cuando los encuentros con Pokémon son la única recompensa indicada (`!quest pikachu amount:5`).

!!! note "5.4+"
    Antes de la 5.4 solo se reconocía un objeto por comando, y un comando con varios tipos de recompensa conservaba únicamente el primero (polvo estelar y, a continuación, Pokémonedas, energía, caramelos, Pokémon, objeto) y descartaba el resto sin avisar: `!quest stardust pikachu` solo rastreaba polvo estelar.

## Distancia y áreas { #distance-and-areas }

=== "Discord"

    ```
    !quest pikachu d:500                # Recompensa de Pikachu a menos de 500 m
    !quest rare_candy area:city_centre  # Misiones de Caramelo Raro en un área
    !quest pikachu d:500 location:Work  # A menos de 500 m de la ubicación guardada "Work"
    ```

=== "Telegram"

    ```
    /quest pikachu d:500
    /quest rare_candy area:city_centre
    ```

Consulta [Áreas y ubicaciones](areas.md#per-rule-overrides) para ver todas las normas de `area:` / `location:`.

## Todas las opciones de misiones { #all-quest-options }

| Opción | Descripción | Ejemplo |
|--------|-------------|---------|
| `<pokemon>` | Misión que da un encuentro con un Pokémon | `spinda` |
| `form:<name>` | Forma del Pokémon del encuentro | `form:alola` |
| `all_pokemon` | Todas las recompensas de encuentro con Pokémon | `all_pokemon` |
| `stardust` / `stardust:<n>` | Recompensa de polvo estelar (cualquiera o cantidad mínima) | `stardust:500` |
| `pokecoins` / `pokecoins:<n>` | Recompensa de Pokémonedas (cualquiera o cantidad mínima) | `pokecoins:10` |
| `energy` / `energy:<pokemon>` | Megaenergía (toda o la de un Pokémon concreto) | `energy:charizard` |
| `candy` / `candy:<pokemon>` | Caramelos (todos o los de un Pokémon concreto) | `candy:lapras` |
| `<item_name>` | Objeto concreto como recompensa | `rare_candy` |
| `all_items` | Todas las recompensas de objetos | `all_items` |
| `amount:<n>` | Cantidad mínima (objetos, caramelos, megaenergía) | `amount:3` |
| `shiny` | Encuentros con posible shiny | `shiny` |
| `d:<n>` | Distancia en metros | `d:500` |
| `location:<name>` | Distancia desde una ubicación guardada (requiere `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limita la regla a áreas concretas | `area:downtown` |
| `template:<n>` | Plantilla de la alerta | `template:2` |
| `clean` | Borra automáticamente las alertas caducadas | `clean` |
| `summary` | Guarda las coincidencias en cola para entregarlas agrupadas según un horario | `summary` |
| `everything` | Todas las recompensas de misiones (Pokémon, polvo estelar, Pokémonedas, energía, caramelos, objetos) | `everything` |
| `remove` | Elimina el seguimiento | `remove` |

`edit` no se acepta en `!quest`.

Los formatos antiguos sin dos puntos (`stardust500`, `pokecoins10`, `energycharizard`, `candypikachu`, `d500`) siguen funcionando.

## Entrega agrupada en resumen { #buffered-summary-delivery }

En lugar de recibir un mensaje por cada misión que coincide, puedes activar la **entrega en resumen** para una regla: las misiones que coinciden se guardan en memoria y se envían en mensajes agrupados según el horario que elijas (por ejemplo, un resumen a las 07:30 cada mañana entre semana, agrupado por recompensa).

Añade `summary` a cualquier regla de `!quest`:

=== "Discord"

    ```
    !quest pikachu summary              # Misiones de Pikachu, entrega en resumen
    !quest rare_candy summary           # Misiones de Caramelo Raro, entrega en resumen
    !quest stardust:1000 summary        # Polvo estelar >= 1000, entrega en resumen
    ```

=== "Telegram"

    ```
    /quest pikachu summary
    /quest rare_candy summary
    ```

`!tracked` muestra `summary` junto a cada regla que lo usa.

Un mensaje agrupado reúne en un solo embed todas las Poképaradas con la misma recompensa, con un mapa estático que las muestra todas con marcadores. Los grupos grandes se dividen automáticamente en varios mensajes para no superar los límites de los embeds de Discord.

Programa cuándo se envían esos mensajes agrupados, o vacía la cola cuando quieras, con el [comando `!summary`](summaries.md). Sin un horario, las misiones que coinciden se acumulan, pero no se envían hasta que ejecutes `!summary quest now` o establezcas una hora de entrega.

!!! note
    Por ahora, la entrega en resumen solo está disponible para el seguimiento de **misiones**. Es posible que otros tipos de alerta (incursiones, invasiones, etc.) la admitan en futuras versiones.

## Eliminar seguimientos { #removing-tracks }

=== "Discord"

    ```
    !quest remove spinda                # Deja de rastrear misiones de Spinda
    !quest remove stardust              # Deja de rastrear misiones de polvo estelar
    !quest remove all_items             # Todas las reglas de recompensa de objetos
    !quest remove all_pokemon           # Todas las reglas de recompensa de Pokémon
    !quest remove pokecoins             # Deja de rastrear misiones de Pokémonedas
    !quest remove pikachu summary       # Solo la regla de Pikachu en modo resumen
    !quest remove everything            # Elimina todo el seguimiento de misiones
    !quest remove id:12                 # Una regla por su ID (consulta !tracked)
    !untrack quest id:12                # Igual que !quest remove id:12
    ```

=== "Telegram"

    ```
    /quest remove spinda
    /quest remove everything
    /quest remove id:12
    ```

Puedes indicar varias recompensas a la vez, igual que al añadirlas: `!quest remove stardust pikachu` elimina ambas reglas (5.4+). `summary` limita la eliminación a las reglas en modo resumen, pero necesita ir acompañado de una recompensa o de `everything`.

Un `!quest remove` a secas se rechaza: indica una recompensa, un ID o `everything`. Consulta [Cómo funciona la eliminación](commands.md#how-removing-works). `form:` no se acepta al eliminar (la eliminación afecta a toda la especie): elimina la regla de una sola forma por su ID. Un `!untrack id:12` normal elimina una regla *de Pokémon*, no una de misiones.
