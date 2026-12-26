# Síntesis de voz con pyttsx3

Tareas 133943 (programa de síntesis de voz) y 133945 (funciones avanzadas de
pyttsx3). Parten del programa hecho en clase,
`../M8-sintesis-de-voz/sintesis-de-voz.py`.

## Archivos

- `lector_voz.py`: la aplicación. Lee en voz alta lo que se escribe, saluda al
  empezar y se despide. Sirve para quien no puede o no quiere leer la pantalla,
  o para que la computadora diga algo en lugar de la persona.
- `experimentos_voz.py`: compara voces, velocidades y volúmenes, prueba los
  eventos de la biblioteca y guarda audio con `save_to_file`.
- `pruebas.py`: comprueba los comandos del lector sin producir sonido.

## Instalación y uso

```
pip install -r requirements.txt
python lector_voz.py
python experimentos_voz.py
python pruebas.py
```

Comandos del lector: `voces`, `voz N`, `velocidad N` (80 a 300), `volumen N`
(0.0 a 1.0) y `salir`. Cualquier otro texto se lee en voz alta.

```
Ingresa el texto: voz 2
Voz cambiada a: Microsoft David Desktop - English (United States)

Ingresa el texto: volumen 7
El volumen va de 0.0 a 1.0.
```

## Resultados de los experimentos

Medidos en Windows 11, Python 3.14 y pyttsx3 2.99. Otro equipo puede tener
otras voces.

Voces: Sabina (es-MX, femenina), Zira (en-US, femenina), David (en-US,
masculina) y Hortense (fr-FR, femenina).

Duración del wav con la misma frase y la voz Sabina:

| Velocidad | Duración |
|---|---|
| 100 | 5.82 s |
| 200 | 3.02 s |
| 300 | 1.95 s |

Pico de la onda del wav (máximo posible: 32767):

| Volumen | Pico |
|---|---|
| 0.2 | 2352 |
| 0.6 | 7439 |
| 1.0 | 23527 |

Eventos: al hablar con `say` llegaron `started-utterance` (1),
`finished-utterance` (1) y `started-word` (11 avisos para 10 palabras, porque
el primero llega al empezar el audio y no trae palabra). Al guardar con
`save_to_file` no llegó ninguno de los tres.

## Problemas encontrados

- Reutilizando el mismo motor solo se oía la primera frase: las siguientes
  terminaban en menos de 0.1 s. Por eso `crear_motor` pide uno nuevo cada vez.
- Con el motor compartido el programa también se quedaba colgado al combinar
  `say` y `save_to_file`.
- El tono (`pitch`) no se puede cambiar con las voces de Windows (SAPI5).
