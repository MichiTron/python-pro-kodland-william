# Bot de datos curiosos (Módulo 9)

- `bot_datos.py` (tarea 135012, "Un nuevo bot"): responde a `!start` y con
  `!fact` envía un dato de https://uselessfacts.jsph.pl (en inglés) y lo lee
  en voz alta con la función `speak`.
- `bot_datos_mejorado.py` (tarea 135015, "Añadir más funciones al bot"):
  datos en español desde la API de Wikipedia, por tema (ciencia, historia,
  espacio) y con voz de hombre o de mujer.

## Instalación y uso

Probado en Windows con las voces del sistema.

```powershell
pip install -r requirements.txt
$env:DISCORD_TOKEN = "el token de tu bot"
python bot_datos.py            # versión básica
python bot_datos_mejorado.py   # versión mejorada
```

En el portal de Discord hay que activar "Message Content Intent" para el bot.
La voz suena en la computadora donde se ejecuta el programa.

| Comando | Qué hace | Versión |
| --- | --- | --- |
| `!start` | Saludo | ambas |
| `!fact` | Envía un dato y lo dice en voz alta | ambas |
| `!fact ciencia`, `historia` o `espacio` | Dato de ese tema | mejorada |
| `!voice hombre` o `mujer` | Cambia la voz | mejorada |
| `!help` | Lista de comandos | ambas |

Las voces disponibles dependen de Windows. Si la única voz de hombre instalada
está en inglés (Microsoft David), el bot la usa y avisa que sonará con acento.
Si no hay ninguna voz del género pedido, lo dice y mantiene la actual.

## Ejemplo de salida real

Llamando a los comandos con las APIs reales, sin conectar a Discord:

```
> !fact
Sir Isaac Newton was only 23 years old when he discovered the law of
universal gravitation.

> !voice hombre
Voz de hombre activada: Microsoft David Desktop - English (United States).
No hay una voz de ese género en español, así que sonará con acento extranjero.

> !fact ciencia
La tabla periódica de los elementos es una disposición de los elementos
químicos en forma de tabla, ordenados por su número atómico, por su
configuración de electrones y sus propiedades químicas. Este ordenamiento
muestra tendencias periódicas como elementos con comportamiento similar en la
misma columna.
Fuente: Wikipedia, artículo "Tabla periódica de los elementos".

> !fact cocina
No conozco ese tema. Elige entre: ciencia, historia, espacio.
```

Con la API respondiendo con error 500:

```
> !fact
No pude obtener un dato ahora mismo, intenta más tarde.
```

## Pruebas

```powershell
python pruebas.py
```

Simulan Discord, las APIs y la voz, así que no usan red ni hacen ruido.
