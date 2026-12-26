# Codificando juntos (tarea 133671)

Juego "adivina el número" con ambientación de fantasía: un dragón esconde un
número y tienes tres intentos para descubrirlo.

El código que se carga en clase por Live Share no lo tengo, así que
`juego_con_errores.py` es una reconstrucción a partir de los fallos del
enunciado y `adivina_numero.py` es la versión corregida con las 15 tareas.

## Uso

Solo necesita Python, sin instalar nada.

```
python adivina_numero.py
python pruebas.py
```

## Ejemplo de salida

```
¿Cómo te llamas, aventurero? Ana

Bienvenido a la cueva del dragón, Ana.

Elige el tamaño del tesoro (por ejemplo, de 1 a 20).
Número más pequeño: 1
Número más grande: 20

El dragón esconde un número del 1 al 20. Tienes 3 intentos.

Tu número: hola

El dragón no entiende. Escribe un número del 1 al 20.
Intentos que te quedan: 3

Tu número: 10

El dragón gruñe: mi número es más grande.
Intentos que te quedan: 2
```

## Las 15 tareas

| N.º | Tarea | Dónde se resuelve |
|---|---|---|
| 1 | Devolver el número aleatorio con `return` | `generate_random` |
| 2 | Usar el nombre en saludo y despedida | `greet_player` lo devuelve a `main` |
| 3 | Repetir si el nombre está vacío | `while` de `greet_player` |
| 4 | Mostrar el número secreto al perder | `mostrar_resultado` |
| 5 | No romperse con texto | `pedir_numero` |
| 6 | Elegir el rango | `elegir_rango` |
| 7 | Informar los intentos restantes | `jugar_ronda` |
| 8 | Volver a jugar o terminar | `quiere_volver_a_jugar` y `main` |
| 9 | Nombre de 1 a 15 caracteres | `greet_player` |
| 10 | Comentarios explicativos | Todo `adivina_numero.py` |
| 11 | Mensajes claros y con líneas en blanco | `anunciar` |
| 12 | Una función por tarea | Todo `adivina_numero.py` |
| 13 | Ambientación de fantasía | Textos de todas las funciones |
| 14 | Felicitación con el nombre | `mostrar_resultado` |
| 15 | Bonificación al acertar a la primera | `mostrar_resultado` |

Además, el dragón da la pista "más grande" o "más pequeño" tras cada fallo.
