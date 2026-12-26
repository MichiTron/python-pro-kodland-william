"""Pruebas sin red ni sonido: python pruebas.py"""
import asyncio
from unittest import mock

import requests

import bot_clima
import bot_clima_mejorado as mejorado


def respuesta(texto, codigo=200):
    falsa = requests.Response()
    falsa.status_code = codigo
    falsa._content = texto.encode()
    falsa.encoding = "utf-8"
    return falsa


def probar(obtener_respuesta):
    """Ejecuta !weather y devuelve el texto enviado y lo que diría la voz."""
    ctx = mock.AsyncMock()
    with mock.patch("requests.get", **obtener_respuesta) as pedido:
        with mock.patch("bot_clima.hablar") as voz:
            orden = bot_clima.weather.callback(ctx, ciudad="Santa Marta/")
            asyncio.run(orden)
    assert "Santa%20Marta%2F?m" in pedido.call_args.args[0]
    return ctx.send.call_args.args[0], voz.called


texto, hablo = probar({"return_value": respuesta("Soleado, viento →11km/h")})
assert texto == "El tiempo en Santa Marta/: Soleado, viento 11km/h." and hablo

texto, hablo = probar({"return_value": respuesta("location not found", 500)})
assert texto.startswith("No encontré") and not hablo

for fallo in ({"return_value": respuesta("error", 503)},
              {"side_effect": requests.Timeout}):
    texto, hablo = probar(fallo)
    assert texto.startswith("wttr.in no responde") and not hablo

# !weather moon devuelve un dibujo de la luna, no el tiempo de una ciudad
texto, hablo = probar({"return_value": respuesta("luna\nluna")})
assert texto.startswith("No encontré") and not hablo

ctx = mock.AsyncMock()
asyncio.run(bot_clima.weather.callback(ctx, ciudad="a" * 1990))
assert "muy largo" in ctx.send.call_args.args[0]

assert mejorado.hora_24("05:29 PM") == "17:29"
assert mejorado.hora_24("12:10 AM") == "00:10"
assert mejorado.buscar_voz_espanol([]) is None

falta = mock.Mock(displayed_name="ciudad")
error = mejorado.commands.MissingRequiredArgument(falta)
ctx = mock.AsyncMock()
ctx.command.name = "forecast"
asyncio.run(mejorado.on_command_error(ctx, error))
assert "!forecast Bogotá" in ctx.send.call_args.args[0]

assert {c.name for c in mejorado.bot.commands} == {
    "start", "weather", "forecast", "help"
}
print("Todas las pruebas pasaron.")
