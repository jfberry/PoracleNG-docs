# Seguimiento de combates Max { #max-battle-tracking }

Rastrea combates Max (Dinamax / Gigamax).

!!! tip "Sintaxis de los filtros"
    Los filtros tienen el formato `key:value`: `level:5`, `d:500`, `area:downtown`. Los formatos antiguos `level5` / `d500` siguen funcionando. Consulta [Seguimiento de Pokémon: sintaxis de los filtros](pokemon.md#filter-syntax).

## Uso básico { #basic-usage }

Rastrear por nivel:

=== "Discord"

    ```
    !maxbattle level:5
    !maxbattle level:1-3
    ```

=== "Telegram"

    ```
    /maxbattle level:5
    ```

| Nivel | Batalla |
|-------|--------|
| 1–4 | Combate Max de 1–4 estrellas |
| 5 | Combate Max legendario |
| 7 | Batalla Gigamax |
| 8 | Batalla Gigamax legendaria |

Rastrear los combates Max de todos los niveles:

```
!maxbattle everything
```

`everything` crea una única regla de «todos los niveles» (se guarda como nivel 90; `!tracked` la muestra como todos los niveles).

Rastrear un Pokémon concreto:

```
!maxbattle charizard
!maxbattle snorlax
```

Las reglas de Pokémon coinciden con ese Pokémon en cualquier nivel de batalla.

## Filtro Gigamax { #gigantamax-filter }

Para recibir solo alertas de las variantes Gigamax, añade `gmax`:

```
!maxbattle level:5 gmax
!maxbattle charizard gmax
```

## Opciones de filtro { #filtering-options }

### Por distancia / áreas { #by-distance-areas }

```
!maxbattle level:5 d:500
!maxbattle everything d:1000
!maxbattle level:5 d:1000 location:Work
!maxbattle level:5 area:downtown
```

### Por forma { #by-form }

```
!maxbattle toxtricity form:low_key
```

Un nombre de forma desconocido se rechaza con un error. Usa `!info <pokemon> forms` para ver los nombres válidos.

### Por movimiento { #by-move }

```
!maxbattle everything move:flamethrower
!maxbattle charizard move:blast_burn
```

Si el bot no reconoce el nombre del movimiento, lo rechaza con "Unknown move: …" (5.4+); las versiones anteriores lo interpretaban como «cualquier movimiento».

### Tipo y generación { #type-and-generation }

Los nombres de tipo y `gen:` solo **acotan una lista de Pokémon que hayas indicado**; no son filtros independientes:

```
!maxbattle charmander+ squirtle+ fire    # Solo los de tipo fuego (línea de Charmander)
!maxbattle bulbasaur+ machop+ gen:1      # Ambas familias son de 1.ª generación, así que se mantienen las dos
```

Si no indicas ningún Pokémon, no hay nada que acotar, así que en 5.4+ `!maxbattle fire`, `!maxbattle everything gen:1` y `!maxbattle level:5 fire` se rechazan con "Generation and type filters only narrow named pokemon for max battles…" y no se guarda nada. (Las versiones anteriores ignoraban el filtro junto a `everything` o `level:` y rastreaban todos los combates Max).

## Todas las opciones de combates Max { #all-max-battle-options }

| Opción | Descripción | Ejemplo |
|--------|-------------|---------|
| `<pokemon>` | Pokémon concreto (cualquier nivel); el sufijo `+` añade las evoluciones | `charizard` |
| `level:<n>` / `level:<n>-<m>` | Nivel de combate Max o rango de niveles | `level:5` |
| `everything` | Todos los niveles (una única regla de nivel 90) | `everything` |
| `gmax` | Solo la variante Gigamax | `gmax` |
| `form:<name>` | Filtro de forma (solo con Pokémon indicados) | `form:low_key` |
| `move:<name>` | Filtra por movimiento | `move:flamethrower` |
| `gen:<n>` | Acota los Pokémon indicados a una generación | `gen:1` |
| `<type>` | Acota los Pokémon indicados a un tipo | `fire` |
| `d:<n>` | Distancia en metros | `d:500` |
| `location:<name>` | Distancia desde una ubicación guardada (requiere `d:`) | `location:Home` |
| `area:<name>[,<name>]` | Limita la regla a áreas concretas | `area:downtown` |
| `template:<n>` | Plantilla de la alerta | `template:2` |
| `clean` | Borra automáticamente la alerta cuando caduca el combate Max | `clean` |
| `remove` | Elimina el seguimiento | `remove` |

Los formatos antiguos sin dos puntos (`level5`, `d500`, `gen1`) siguen funcionando. `edit` no se acepta en `!maxbattle`.

## Eliminar seguimientos { #removing-tracking }

Elimina el seguimiento de un Pokémon, un nivel, una sola regla o todo:

```
!maxbattle remove charizard          # Todas las reglas de Charizard (todas las formas)
!maxbattle remove level:5            # Tu regla de nivel 5
!maxbattle remove level:1-3          # Reglas de nivel para los niveles 1 a 3
!maxbattle remove id:12              # Una regla por su ID (consulta !tracked)
!maxbattle remove everything         # Todo el seguimiento de combates Max
!untrack maxbattle id:12             # Igual que !maxbattle remove id:12
```

`remove level:` solo elimina reglas por nivel; las reglas de Pokémon se eliminan indicando el Pokémon. `form:` no se acepta al eliminar (la eliminación afecta a toda la especie); elimina la regla de una sola forma por su ID. `gen:` y los tipos acotan los Pokémon que indiques, o `everything`. Un `!maxbattle remove` a secas se rechaza. Consulta [Cómo funciona la eliminación](commands.md#how-removing-works).

!!! note "5.4+"
    En versiones anteriores, `!maxbattle remove level:5` respondía 👌 pero no eliminaba nada; las reglas de nivel solo se podían eliminar por ID o con `everything`.

## Ejemplos { #examples }

```
!maxbattle level:5                     # Todos los combates Max de nivel 5
!maxbattle everything d:500            # Todos los niveles a menos de 500 m
!maxbattle charizard gmax              # Solo Charizard Gigamax
!maxbattle level:7 d:1000 clean        # Batallas Gigamax a menos de 1 km, con borrado automático
```
