"""Pruebas del bot sin red ni conexión a Discord: python pruebas.py"""
import asyncio
from unittest.mock import AsyncMock

import bot
from bot_logic import gen_pass, roll_dice


def respuesta(comando, *args, **kwargs):
    """Ejecuta un comando con un ctx falso y devuelve los mensajes enviados."""
    ctx = AsyncMock()
    asyncio.run(comando.callback(ctx, *args, **kwargs))
    return [llamada.args[0] for llamada in ctx.send.await_args_list]


assert len(gen_pass(12)) == 12
assert len(roll_dice("3d6")) == 3
assert respuesta(bot.add, 2, 3) == [5]
clave = respuesta(bot.password, 12)[0]
assert len(clave) == 14 and clave[0] == clave[-1] == "`"
assert respuesta(bot.heh, 3) == ["hehehe"]
assert len(respuesta(bot.heh, 1000)[0]) == 2000
for malo in (-1, 0, 1001):
    assert "entre 1 y 1000" in respuesta(bot.heh, malo)[0]
assert "1 o más" in respuesta(bot.repeat, -2)[0]
assert respuesta(bot.repeat, 9, content="a") == ["a"] * 5
assert "Formato inválido" in respuesta(bot.roll, "5")[0]
print("Todas las pruebas pasaron.")
