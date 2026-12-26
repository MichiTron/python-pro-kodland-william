"""Pruebas sin red del bot del clima y de los puntos de las casas."""

import asyncio
import contextlib
import io
import sys
import types
from pathlib import Path
from unittest import mock

import requests

CARPETA = Path(__file__).parent
sys.path.insert(0, str(CARPETA.parent / "M9-api"))
# Módulo falso para no leer el token real de config.py
sys.modules["config"] = types.SimpleNamespace(DISCORD_TOKEN="falso")

import bot_discord_clima as bot  # noqa: E402

LIMA = {
    "name": "Lima",
    "country": "Perú",
    "latitude": -12.04,
    "longitude": -77.03,
}
ACTUAL = {
    "temperature_2m": 21.6,
    "relative_humidity_2m": 80,
    "apparent_temperature": 22.4,
    "precipitation": 0.2,
    "wind_speed_10m": 9.7,
    "weather_code": 3,
}


def ejecutar_comando(*respuestas):
    """Ejecuta $clima con las respuestas de la API dadas, en orden."""
    ctx = mock.AsyncMock()
    falsas = [
        r if isinstance(r, Exception)
        else mock.Mock(json=mock.Mock(return_value=r))
        for r in respuestas
    ]
    with mock.patch.object(requests, "get", side_effect=falsas):
        asyncio.run(bot.clima.callback(ctx, ciudad="Lima"))
    return ctx.send.call_args_list


mensaje, embed = ejecutar_comando({"results": [LIMA]}, {"current": ACTUAL})
assert mensaje.args[0].startswith("El clima en Lima es nublado. ")
assert "22 grados" in mensaje.args[0]
assert mensaje.kwargs == {"tts": True}
assert [c.value for c in embed.kwargs["embed"].fields] == [
    "22 °C", "22 °C", "80%", "10 km/h", "0.2 mm", "Perú", "-12.04, -77.03"
]

[aviso] = ejecutar_comando({})
assert aviso.args[0] == "No encontré la ciudad: Lima"

[aviso] = ejecutar_comando(requests.Timeout())
assert aviso.args[0] == "No se pudo consultar la ubicación."

[aviso] = ejecutar_comando({"results": [LIMA]}, requests.ConnectionError())
assert aviso.args[0] == "No se pudo obtener la información meteorológica."

ctx = mock.AsyncMock()
asyncio.run(bot.clima.callback(ctx, ciudad="a" * 1990))
assert "muy largo" in ctx.send.call_args.args[0]

falta = bot.commands.MissingRequiredArgument(
    mock.Mock(displayed_name="ciudad"))
asyncio.run(bot.on_command_error(ctx, falta))
assert "Falta la ciudad" in ctx.send.call_args.args[0]

with contextlib.redirect_stdout(io.StringIO()) as salida:
    import puntos_casas  # noqa: E402, F401
assert salida.getvalue() == (
    "Puntos de Gryffindor:  63\nPuntos de Slytherin:  30\n"
)

print("Todas las pruebas pasaron")
