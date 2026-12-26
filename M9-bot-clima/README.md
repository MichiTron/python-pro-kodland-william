# Bot de predicción meteorológica con voz (M9)

Bot de Discord que consulta [wttr.in](https://github.com/chubin/wttr.in) (no
pide registro), envía el tiempo por texto y lo lee en voz alta con `pyttsx3`.

| Archivo | Actividad | Contenido |
|---|---|---|
| `bot_clima.py` | 134687 | `!start` y `!weather <ciudad>` con voz |
| `bot_clima_mejorado.py` | 134689 | Voz más lenta y en español, más datos, `!forecast`, `!help` y manejo de errores |
| `pruebas.py` | - | Pruebas sin red ni sonido |

## Instalación y uso

```powershell
pip install -r requirements.txt
$env:DISCORD_TOKEN = "el token del bot"
python bot_clima_mejorado.py   # o python bot_clima.py
python pruebas.py
```

En el portal de desarrolladores de Discord hay que activar *Message Content
Intent*. La voz suena en los altavoces del equipo donde se ejecuta el bot, no
en el canal de Discord.

## Ejemplo de salida real (26/12/2026)

`!weather Bogotá` con `bot_clima.py`:

```
El tiempo en Bogotá: Lluvia localizada en las cercanías, temperatura +16°C, sensación +16°C, humedad 78%, viento 4km/h.
```

`!weather Santa Marta, Colombia` con `bot_clima_mejorado.py`:

```
El tiempo en Santa Marta, Colombia (país: Colombia): soleado.
Temperatura 29 °C, sensación térmica 31 °C.
Humedad 60 %, viento 11 km/h.
Lluvia: 0.0 mm ahora, 15 % de probabilidad hoy.
Amanece a las 06:13 y atardece a las 17:42.
```

`!forecast Bogotá` (hoy y los dos días siguientes, que es lo que entrega
wttr.in):

```
Pronóstico para Bogotá (país: Colombia):
Hoy 26/12: llovizna ligera irregular, mínima 11 °C, máxima 18 °C, lluvia 51 %.
Mañana 27/12: llovizna ligera irregular, mínima 12 °C, máxima 18 °C, lluvia 67 %.
Pasado mañana 28/12: aguacero ligero, mínima 12 °C, máxima 17 °C, lluvia 74 %.
```

`!weather Ciudadinventadaxyz123` (wttr.in responde con código 500):

```
No encontré la ciudad Ciudadinventadaxyz123. Revisa el nombre.
```

## Ciudades probadas

Bogotá, Madrid, Tokio, Santa Marta y una inexistente. wttr.in no siempre elige
el lugar esperado: "Santa Marta" lo ubica en Belice y "Tokio" en México. Por
eso el bot mejorado muestra el país y conviene escribir
`Santa Marta, Colombia` (o `Tokyo` en inglés).

La caída de la API (error 5xx o más de 15 segundos sin respuesta) se prueba de
forma simulada en `pruebas.py`.
