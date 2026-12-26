# Módulo 9: APIs

## Bot del clima para Discord

`bot_discord_clima.py` responde al comando `$clima <ciudad>` con un mensaje de
voz (TTS) y una ficha con temperatura, sensación térmica, humedad, viento,
precipitación, país y coordenadas. Los datos salen de
[Open-Meteo](https://open-meteo.com/), que no pide clave. Es el proyecto que se
refactorizó en la actividad 135997 (ver
[M9-refactorizacion](../M9-refactorizacion/)).

### Instalación

```
pip install discord.py requests
```

Copiar `config.example.py` como `config.py` y escribir el token del bot. Ese
archivo está en `.gitignore` y no se sube al repositorio. En el portal de
desarrolladores de Discord hay que activar "Message Content Intent".

### Uso

```
python bot_discord_clima.py
```

En Discord:

```
$clima Lima
```

Ejemplo de respuesta (los valores cambian con el tiempo):

```
El clima en Lima es llovizna ligera. La temperatura es de 27 grados. La
sensación térmica es de 31 grados. La humedad es del 75 por ciento. El viento
alcanza los 14 kilómetros por hora.
```

## Explorador de música

`musica_pagina.py` es una página hecha con Flask para buscar artistas,
canciones y álbumes con la API de AudioMeta, incluso si el nombre tiene un
error al escribirlo. La página está en `templates/` y `static/`. Es el proyecto
revisado y mejorado en las actividades 132066 y 132069 (ver
[M8-revision-codigo](../M8-revision-codigo/)).

```
pip install flask requests
python musica_pagina.py
```

Abrir http://127.0.0.1:5001. Necesita la clave `AUDIOMETA_KEY` en `config.py`.
Las pruebas no usan red ni la clave: `python pruebas_musica.py`.

## Aplicación del clima

`clima_pagina.py` es una ventana hecha con Tkinter que muestra el tiempo de
una ciudad con los datos de [wttr.in](https://wttr.in).

```
pip install requests
python clima_pagina.py
```
