# Áreas y ubicaciones { #areas-locations }

Toda alerta necesita al menos una de estas dos cosas: una suscripción a un **área** (una zona delimitada en el mapa por tu administrador) o una **ubicación** (unas coordenadas desde las que se mide la distancia). La mayoría de las reglas de seguimiento usan una u otra; si quieres ir más allá, puedes cambiarlo en cada regla con `area:` o `location:`.

## Áreas { #areas }

Las áreas son zonas geográficas predefinidas por tu administrador. Suscribirte a un área es la forma de decirle a Poracle «quiero alertas en esta zona».

### Listar las áreas disponibles { #list-available-areas }

=== "Discord"

    ```
    !area list
    ```

=== "Telegram"

    ```
    /area list
    ```

Muestra todas las áreas configuradas por el administrador que puedes usar.

### Añadir un área { #add-an-area }

=== "Discord"

    ```
    !area add downtown                  # Añade una sola área
    !area add downtown uptown midtown   # Añade varias
    ```

=== "Telegram"

    ```
    /area add downtown
    /area add downtown uptown midtown
    ```

### Eliminar un área { #remove-an-area }

=== "Discord"

    ```
    !area remove downtown               # Elimina una
    !area remove downtown uptown        # Elimina varias
    ```

=== "Telegram"

    ```
    /area remove downtown
    /area remove downtown uptown
    ```

!!! note
    No existe `!area clear`: `clear` se interpretaría como el nombre de un área. Para quitar todas las áreas, escríbelas todas después de `!area remove`.

Los nombres de área con espacios se pueden escribir con guiones bajos (`!area add city_centre`) o entre comillas (`!area add "city centre"`). Un `!area <names>` a secas, sin subcomando, también añade áreas, así que `!area downtown uptown` es lo mismo que `!area add downtown uptown`.

Es posible que tu administrador limite cuántas áreas puedes elegir (5.4+). Si con las que quieres añadir superas el límite, no se añade ninguna de las nuevas; elimina antes alguna con `!area remove`. El mismo límite se aplica al número de nombres en `area:` dentro de una regla de seguimiento.

### Ver tus áreas { #view-your-areas }

=== "Discord"

    ```
    !area                               # Muestra tus áreas actuales (y cómo se usa)
    !tracked area                       # Solo tus áreas actuales
    !tracked                            # Áreas + todas las reglas + silencios activos
    ```

=== "Telegram"

    ```
    /area
    /tracked area
    /tracked
    ```

### Mostrar áreas en un mapa { #show-areas-on-a-map }

Si el administrador ha configurado un proveedor de mapas estáticos, Poracle puede dibujar tus áreas:

=== "Discord"

    ```
    !area show                          # Un mapa por cada área que hayas elegido
    !area show downtown uptown          # Mapa de áreas concretas
    !area show d500                     # Un círculo de 500 m alrededor de tu ubicación
    !area overview                      # Todas tus áreas en un solo mapa con colores
    !area overview downtown uptown      # Vista general de áreas concretas
    ```

=== "Telegram"

    ```
    /area show
    /area show downtown uptown
    /area show d500
    /area overview
    /area overview downtown uptown
    ```

## Ubicación { #location }

Tu **ubicación predeterminada** es un único punto (latitud/longitud) que usan todas las reglas de seguimiento con filtro de distancia (`d:500` = a menos de 500 metros de tu ubicación predeterminada).

### Establecer tu ubicación predeterminada { #set-your-default-location }

=== "Discord"

    ```
    !location 40.7128,-74.0060          # Por coordenadas
    !location 40.7128, -74.0060         # Puede haber espacios junto a la coma (copiar y pegar de Google Maps)
    !location 10 Downing Street, London # Por dirección (el administrador debe tener configurado un geocodificador)
    ```

=== "Telegram"

    ```
    /location 40.7128,-74.0060
    /location 40.7128, -74.0060
    /location 10 Downing Street, London
    ```

En Telegram también puedes enviar una ubicación desde la aplicación móvil para establecer tu ubicación predeterminada.

### Consultar / borrar { #check-clear }

=== "Discord"

    ```
    !location                           # Muestra tu ubicación predeterminada actual
    !location remove default            # Borra la predeterminada
    ```

=== "Telegram"

    ```
    /location
    /location remove default
    ```

## Ubicaciones con nombre (guardadas) { #named-saved-locations }

Además de la predeterminada, puedes guardar **ubicaciones con nombre** y usarlas en reglas concretas. Es útil si quieres que unas alertas se midan desde casa, otras desde el trabajo y otras desde el apartamento de vacaciones, sin cambiar de perfil.

### Guardar una ubicación con nombre { #save-a-named-location }

=== "Discord"

    ```
    !location add Home 51.5074,-0.1278          # Por coordenadas
    !location add Home Canterbury               # Por dirección (requiere geocodificador)
    !location add "Holiday Home" santa monica   # Los nombres de varias palabras van entre comillas
    ```

=== "Telegram"

    ```
    /location add Home 51.5074,-0.1278
    /location add Home Canterbury
    /location add "Holiday Home" santa monica
    ```

### Listar, mostrar, eliminar { #list-show-remove }

=== "Discord"

    ```
    !location list                              # Predeterminada + todas las guardadas
    !location show Home                         # Coordenadas + dirección de una ubicación guardada
    !location show default                      # ...o de la predeterminada
    !location remove Home                       # La borra (se rechaza si alguna regla la usa)
    ```

=== "Telegram"

    ```
    /location list
    /location show Home
    /location remove Home
    ```

Poracle se niega a borrar una ubicación guardada mientras alguna regla de seguimiento la use; el mensaje de error indica qué reglas son para que puedas editarlas antes.

## Ajustes por regla { #per-rule-overrides }

Las palabras clave `location:` y `area:` permiten que una regla de seguimiento concreta ignore tus valores predeterminados.

Todos los comandos de seguimiento (`!track`, `!raid`, `!egg`, `!quest`, `!incident`, `!lure`, `!nest`, `!gym`, `!fort`, `!maxbattle`) permiten cambiar en cada regla el filtro de área/ubicación predeterminado.

### `location:<name>` { #locationname }

Usa una ubicación guardada como punto central para medir la distancia en esta regla. Requiere `d:` en la misma regla.

=== "Discord"

    ```
    !track pikachu d:500 location:Home          # A menos de 500 m de "Home" en vez de la predeterminada
    !raid level:5 d:1000 location:Work          # Incursiones de nivel 5 a menos de 1 km de "Work"
    ```

=== "Telegram"

    ```
    /track pikachu d:500 location:Home
    /raid level:5 d:1000 location:Work
    ```

### `area:<name>[,<name>...]` { #areanamename }

Limita esta regla a una o más áreas concretas, en lugar de las que hayas elegido con `!area add`. Tienen que ser áreas que puedas elegir (las mismas que aparecen en `!area list`). Repetir un área (`area:london area:paris,london`) no causa problemas: cada área se guarda una sola vez.

=== "Discord"

    ```
    !track pikachu area:london,paris            # Esta regla solo se aplica en London o Paris
    !quest rare_candy area:city_centre          # Misiones de Caramelo Raro, solo en el área city_centre
    ```

=== "Telegram"

    ```
    /track pikachu area:london,paris
    /quest rare_candy area:city_centre
    ```

### Combinaciones incompatibles { #mutual-exclusion-rules }

Estas opciones se combinan siguiendo normas estrictas:

| Combinación | ¿Válida? |
|---|---|
| `d:` solo (usa tu ubicación predeterminada) | sí |
| `d:` + `location:<name>` (distancia desde la ubicación guardada) | sí |
| `area:<name>` solo (limita la regla a esas áreas) | sí |
| `d:` + `area:` | **se rechaza**: los filtros de distancia y de área son incompatibles |
| `area:` + `location:` | **se rechaza**: o una u otra |
| `location:` solo (sin `d:`) | **se rechaza**: `location:` requiere `d:` |

Si el administrador ha configurado `default_distance`, se aplica a las reglas que no tienen `d:`, pero nunca a las que tienen `area:`, así que la incompatibilidad entre distancia y área no hace que se rechacen las reglas con `area:`.

### Ver los ajustes en `!tracked` { #seeing-the-overrides-on-tracked }

`!tracked` muestra `@ <label>` e `in <areas>` junto a cada regla que usa estos ajustes:

```
!track pikachu d:500 location:Home
    → on !tracked:  pikachu  d:500 @ Home

!track pikachu area:london,paris
    → on !tracked:  pikachu  in london,paris
```

## Cómo se combinan áreas, ubicación y distancia { #how-areas-location-and-distance-interact }

Si no hay ajustes propios, el bot elige uno de estos tres modos para cada regla:

| Regla | Modo |
|---|---|
| Tiene `d:<n>` | Distancia desde tu **ubicación predeterminada** |
| No tiene `d:` ni `area:` | Se aplica en cualquier área que hayas añadido con `!area add` |
| Tiene `area:<name>` | Se aplica solo en esa área (ignora tus áreas predeterminadas) |
| Tiene `d:<n> location:<name>` | Distancia desde la **ubicación guardada** en lugar de la predeterminada |

Puedes mezclar modos entre reglas: por ejemplo, un grupo de reglas por distancia desde casa y otro limitado a un área concreta, todo en el mismo perfil.

### Ejemplo: configuración combinada { #example-combined-setup }

=== "Discord"

    ```
    !area add downtown                          # Área predeterminada para las reglas por área
    !location 40.7128,-74.0060                  # Ubicación predeterminada para las reglas por distancia
    !location add Work 40.7580,-73.9855         # Guarda una segunda ubicación

    !track pikachu iv:90                         # Pikachu con IV del 90 % o más en downtown
    !track pikachu iv:100 d:500                  # Pikachu perfecto a menos de 500 m de la predeterminada
    !track gible iv:100 d:1000 location:Work     # Gible perfecto a menos de 1 km de Work
    !raid level:5 area:financial_district        # Incursiones de nivel 5 limitadas a un área
    ```

=== "Telegram"

    ```
    /area add downtown
    /location 40.7128,-74.0060
    /location add Work 40.7580,-73.9855

    /track pikachu iv:90
    /track pikachu iv:100 d:500
    /track gible iv:100 d:1000 location:Work
    /raid level:5 area:financial_district
    ```

## API REST { #rest-api }

Las ubicaciones guardadas y los ajustes por regla también están disponibles por HTTP: consulta el documento [`API.md`](https://github.com/jfberry/PoracleNG/blob/main/API.md) del repositorio de PoracleNG para ver todos los endpoints (`GET /api/humans/{id}/locations`, `POST /api/humans/{id}/locations/add`, `POST /api/humans/{id}/locations/{label}/delete`).
