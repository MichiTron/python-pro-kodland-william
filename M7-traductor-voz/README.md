# Traductor de voz

Tareas: 160512 (Agregar traducción de texto) y 160514 (seleccionar el idioma de traducción).

- `traductor.py`: graba 5 s, reconoce el español y traduce al inglés.
- `traductor_idiomas.py`: imprime los idiomas soportados, pide el código de idioma (lo valida),
  traduce y permite repetir sin reiniciar (salir con `n`).

## Ejecución

`googletrans 4.0.0-rc1` importa el módulo `cgi`, que Python 3.13 eliminó; el paquete `legacy-cgi` lo repone.
No instalar un `googletrans` más nuevo: desde la 4.0.2 `translate` es asíncrono y estos scripts no funcionan.

```
pip install sounddevice scipy numpy SpeechRecognition googletrans==4.0.0-rc1
```

Solo con Python 3.13 o posterior:

```
pip install legacy-cgi
```

Después, cualquiera de los dos programas:

```
python traductor.py
python traductor_idiomas.py
```

Requiere micrófono y conexión a internet.
