# Módulo 9: refactorización de código

Refactorizar es mejorar cómo está escrito un programa sin cambiar lo que hace.

## Actividad 135995: refactorización del código

Archivo: [puntos_casas.py](puntos_casas.py)

```
python puntos_casas.py
```

Salida, idéntica carácter por carácter a la del código original:

```
Puntos de Gryffindor:  63
Puntos de Slytherin:  30
```

| Problema encontrado | Arreglo |
| --- | --- |
| Sangría de 2 espacios | 4 espacios |
| Funciones sin líneas en blanco entre ellas | Bloques separados |
| `sort_students` no ordenaba nada | `mostrar_puntos_casas` |
| `calc_points(a, b, c)` obligaba a rellenar con ceros | `sum()` |
| `a`, `b`, `c` no decían qué eran | Nombres con significado |
| Puntos sueltos dentro de la función | Constante `PUNTOS_POR_CASA` |
| Un cálculo y un `print` repetidos por casa | Un bucle en la función |

flake8 antes: 12 avisos (10 E111, 1 E302, 1 E305). Después: ninguno.

## Actividad 135997: mejora de un proyecto

Proyecto elegido: el bot del clima,
[M9-api/bot_discord_clima.py](../M9-api/bot_discord_clima.py).

| Medida | Antes | Después |
| --- | --- | --- |
| Líneas del archivo | 412 | 177 |
| Funciones | 2 | 8 |
| Función más larga (`clima`) | 364 líneas | 23 líneas |
| Avisos de flake8 | 27 (E303) | 0 |

Las medidas son del momento de la refactorización. Después se añadieron un
aviso cuando falta la ciudad y un límite de letras.

- La ciudad se envía con `params`. Antes iba pegada a la URL y los caracteres
  `&` y `#` la cortaban: `Paris#x` mostraba el clima de Paris. Los espacios y
  las tildes ya funcionaban.
- Las peticiones tienen `timeout` y un fallo de red responde con un mensaje.
- Las consultas van en otro hilo para no bloquear el bot.
- El único cambio visible buscado es que se quitaron los emojis (regla del
  proyecto). Además, los casos que antes fallaban ahora responden con un
  mensaje.

## Pruebas

No usan red ni el token real:

```
python pruebas.py
uvx flake8 . ../M9-api/bot_discord_clima.py
```
