# Perfiles { #profiles }

Los perfiles te permiten guardar distintos conjuntos de suscripciones de seguimiento y cambiar de uno a otro. Por ejemplo, puedes tener un perfil para casa y otro para el trabajo, con áreas y reglas de seguimiento diferentes.

## Cómo funcionan los perfiles { #how-profiles-work }

- Cada perfil tiene sus propias áreas, ubicación y suscripciones de seguimiento
- Puedes crear varios perfiles con nombre
- Al cambiar de perfil, cambian las reglas de seguimiento activas
- El perfil 1 es el predeterminado: todos los usuarios empiezan en él y no se puede borrar

!!! note "5.4+: el perfil 0 ha desaparecido"
    Las versiones anteriores creaban algunos usuarios (mediante `!poracle`, la sincronización de roles, `!channel add` o `!webhook add`) en un «perfil 0» oculto. Desde la 5.4, los usuarios nuevos siempre empiezan en el perfil 1, y la actualización pasa los usuarios existentes y sus reglas del perfil 0 al perfil 1.

## Gestionar los perfiles { #managing-profiles }

### Listar tus perfiles { #list-your-profiles }

=== "Discord"

    ```
    !profile                            # Lista los perfiles (y cómo se usa)
    !profile list
    ```

=== "Telegram"

    ```
    /profile
    /profile list
    ```

El perfil activo está marcado con `*`. De cada perfil se muestran las áreas, la ubicación y la programación del cambio automático, y al final la zona horaria con la que se evalúa la programación.

### Crear un perfil { #create-a-profile }

=== "Discord"

    ```
    !profile add work                   # Crea un perfil llamado "work"
    !profile add holiday home           # Los nombres pueden contener espacios
    ```

=== "Telegram"

    ```
    /profile add work
    ```

El perfil nuevo recibe el número libre más bajo. Crear un perfil **no** hace que cambies a él.

### Cambiar de perfil { #switch-profile }

=== "Discord"

    ```
    !profile 2                          # Cambia por número
    !profile work                       # Cambia por nombre
    !profile switch work                # Lo mismo, de forma explícita
    ```

=== "Telegram"

    ```
    /profile 2
    /profile work
    ```

Si cambias a un perfil que no existe, el bot responde "Perfil no encontrado"; créalo antes con `!profile add`.

### Copiar el seguimiento a otros perfiles { #copy-tracking-to-other-profiles }

Copia todas las reglas de seguimiento de tu perfil **actual** a otros perfiles, por nombre o por número:

=== "Discord"

    ```
    !profile copyto work                # Copia el seguimiento del perfil actual a "work"
    !profile copyto 3                   # ...al perfil 3
    !profile copyto work weekend        # ...a varios perfiles
    !profile copyto all                 # ...a todos los demás perfiles
    ```

=== "Telegram"

    ```
    /profile copyto work
    /profile copyto 3
    /profile copyto all
    ```

!!! warning
    `copyto` **sustituye** el seguimiento de los perfiles de destino: primero se borran las reglas que tuvieran. Los destinos se buscan por nombre de perfil (sin distinguir mayúsculas y minúsculas) o por número; si varios perfiles tienen el mismo nombre, se copia a todos ellos. El bot te avisa de los destinos desconocidos y de si has incluido tu perfil actual.

!!! note "5.4+"
    Antes de la 5.4, `copyto` solo buscaba por nombre, así que fallaban `!profile copyto 3` y cualquier opción elegida en el autocompletado de `/profile copyto` en Discord (que envía el número de perfil).

### Borrar un perfil { #delete-a-profile }

=== "Discord"

    ```
    !profile remove 3                   # Por número
    !profile delete work                # Por nombre (delete = remove)
    ```

=== "Telegram"

    ```
    /profile remove 3
    ```

El perfil 1 no se puede borrar.

## Cambio automático { #auto-switching }

Los perfiles pueden cambiar automáticamente según el día de la semana y la hora. El bot activa el perfil correspondiente a cada hora programada y lo deja activo hasta que llega otra hora programada.

### Establecer las horas { #setting-times }

`!profile settime` (alias `!profile hours`) establece la programación de tu perfil **actual**:

=== "Discord"

    ```
    !profile settime mon09:00 tue18:30 weekday09:00 weekend10:00
    !profile settime every08:00          # Cambia a este perfil a las 08:00 todos los días
    !profile settime mon09:00,fri17:30   # También se pueden separar con comas
    !profile cleartime                   # Elimina la programación de este perfil
    ```

=== "Telegram"

    ```
    /profile settime mon09:00 weekday09:00 weekend10:00
    /profile settime every08:00
    /profile cleartime
    ```

Las horas marcan **cuándo se activa este perfil**. Indica tantas como quieras (separadas por espacios o comas): sustituyen cualquier programación que tuviera este perfil. Si alguna no es válida, no se guarda nada y la respuesta indica cuál es.

### Formato de las horas { #time-spec-grammar }

```
[day[:]]HH[:MM]                  single time       e.g. mon09:00, mon:9, 8:30
[day[:]]HH[:MM]-HH[:MM][/step]   range + step      e.g. weekday:9-17/2, mon07:30-18:00
```

- El prefijo de día es opcional: si no lo pones, la hora se aplica todos los días.
- Un rango se activa a la hora de inicio y después cada `step` horas (1 de forma predeterminada, 23 como máximo) hasta la hora de fin, incluida. `weekday:9-17/2` se activa a las 09:00, 11:00, 13:00, 15:00 y 17:00 de lunes a viernes.
- Los rangos no pueden pasar de medianoche (la hora de fin tiene que ser posterior a la de inicio).

### Prefijos de día { #day-prefixes }

| Prefijo | Días |
|---|---|
| `mon` `tue` `wed` `thu` `fri` `sat` `sun` | Un solo día |
| `weekday` | De lunes a viernes |
| `weekend` | Sábado y domingo |
| `every` (o `everyday`) | Los siete días |

Los prefijos en inglés se aceptan siempre; los traducidos a tu idioma también funcionan.

### Zona horaria { #timezone }

Las programaciones se evalúan en la zona horaria de tu **ubicación** (`!location`). Si no has establecido ninguna, se usa el `default_timezone` del administrador y, en su defecto, la hora local del servidor. `!profile list` muestra qué zona horaria se aplica y qué hora es allí.

!!! tip
    `!summary quest settime` usa este mismo formato de horas para los [resúmenes de alertas programados](summaries.md#setting-a-delivery-schedule).

## Ejemplo: configuración para casa y trabajo { #example-home-and-work-setup }

=== "Discord"

    ```
    # El perfil 1 es el predeterminado: úsalo para casa
    !profile 1
    !location 40.7128,-74.0060
    !area add queens brooklyn
    !track pikachu iv90

    # Crea y configura un perfil de trabajo (perfil 2)
    !profile add work
    !profile work
    !location 40.7580,-73.9855
    !area add manhattan
    !track pikachu iv100 d500

    # Cambia de uno a otro
    !profile 1                          # Usa la configuración de casa
    !profile 2                          # Usa la configuración del trabajo
    ```
