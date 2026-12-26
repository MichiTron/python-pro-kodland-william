# Habla Correcto

Tareas: 160520 (Desarrollando el juego), 160522 (refinar y publicar el juego) y
133946 (añadir la síntesis de voz a un proyecto existente).

Juego de pronunciación: se muestra una palabra en español y el jugador debe
decir su traducción al inglés. Se graba la voz, se reconoce (`en-US`) y se
compara en minúsculas con la traducción.

- Niveles: fácil (1 punto), medio (2), difícil (3).
- 3 errores terminan el juego.
- Creatividad: racha de aciertos (cada 3 seguidos suma +2 de bonus) y pista con
  la primera letra que cuesta 1 punto.

## Voz (pyttsx3)

Antes el jugador podía fallar y nunca oír cómo se decía la palabra. Ahora el
juego:

- saluda al empezar;
- después de cada intento pronuncia en inglés la respuesta correcta;
- felicita al acertar y da ánimos al fallar, con una frase al azar;
- anuncia la puntuación final.

La función `hablar(texto, idioma)` busca una voz instalada en ese idioma
(español para los mensajes, inglés para las palabras). Si no hay voz o el motor
falla, el juego sigue solo con texto.

## Traducción

Las 15 palabras del juego son fijas, así que sus traducciones están en el
diccionario `TRADUCCIONES`. Antes se usaba googletrans, que no funciona en
Python 3.13 o superior (importa el módulo `cgi`, que ya no existe).

## Ejecución

```
pip install sounddevice scipy numpy SpeechRecognition pyttsx3
python juego.py
```

Requiere micrófono e internet (para reconocer la voz).

Ejemplo de partida:

```
Se te mostrará una palabra en español: di su traducción al inglés.
Pista (primera letra) cuesta 1 punto. Cada 3 aciertos seguidos ganas +2 de bonus.
Elige nivel (fácil / medio / difícil): fácil

Puntos: 0 | Racha: 0 | Errores: 0/3
Vidas: [ ][ ][ ]

Palabra: GATO
Presiona Enter para hablar o escribe 'p' para pista:
Habla ahora...
Dijiste: cat | Esperado: cat
¡Correcto! ¡Muy bien!
```

Pruebas sin micrófono, sin red y sin sonido:

```
python pruebas.py
```
