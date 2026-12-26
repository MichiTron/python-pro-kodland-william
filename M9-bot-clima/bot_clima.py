"""Bot de Discord que dice el tiempo por texto y en voz alta (wttr.in)."""
import asyncio
import os
import threading
from urllib.parse import quote

import discord
import pyttsx3
import requests
from discord.ext import commands

URL_CLIMA = "https://wttr.in/"
# Formato de una línea: %C estado, %t temperatura, %f sensación térmica,
# %h humedad y %w viento
FORMATO = "%C, temperatura %t, sensación %f, humedad %h, viento %w"
ESPERA_MAXIMA = 15  # segundos
# Discord rechaza los mensajes de más de 2000 caracteres
MAX_LETRAS = 100

# El motor de voz no admite dos lecturas a la vez
turno_de_voz = threading.Lock()

intents = discord.Intents.default()
intents.message_content = True
# Sin menciones: el bot repite la ciudad que escriben y no debe servir
# para avisar a @everyone
bot = commands.Bot(
    command_prefix="!",
    intents=intents,
    allowed_mentions=discord.AllowedMentions.none(),
)


def consultar_wttr(ciudad, formato):
    """Pide los datos de una ciudad a wttr.in y devuelve la respuesta."""
    # quote protege espacios, tildes y signos como / o ? dentro de la URL
    respuesta = requests.get(
        URL_CLIMA + quote(ciudad, safe="") + "?m",
        params={"format": formato, "lang": "es"},
        timeout=ESPERA_MAXIMA,
    )
    # wttr.in avisa con este texto (a veces con código 500) si no hay ciudad
    if respuesta.text.startswith("location not found"):
        raise LookupError(ciudad)
    respuesta.raise_for_status()
    return respuesta


def obtener_clima(ciudad):
    texto = consultar_wttr(ciudad, FORMATO).text.strip()
    # Palabras como moon abren una página especial de wttr.in, no una ciudad
    if "\n" in texto:
        raise LookupError(ciudad)
    # Sin las flechas del viento, que la voz no lee bien
    texto = "".join(letra for letra in texto if letra not in "←↑→↓↖↗↘↙")
    return f"El tiempo en {ciudad}: {texto}."


def hablar(texto, ajustar=None):
    """Lee el texto en los altavoces del equipo donde corre el bot."""
    with turno_de_voz:
        # Engine() crea un motor nuevo en cada lectura. init() puede devolver
        # el de antes, que pertenece a otro hilo y dejaría el bot colgado
        motor = pyttsx3.Engine()
        # Se configura aquí para usar el motor en el mismo hilo que lo crea
        if ajustar:
            ajustar(motor)
        motor.say(texto)
        motor.runAndWait()


async def responder(ctx, obtener, ciudad, ajustar=None):
    """Envía el texto que devuelve obtener(ciudad) y lo dice en voz alta."""
    if len(ciudad) > MAX_LETRAS:
        await ctx.send(f"El nombre es muy largo: máximo {MAX_LETRAS} letras.")
        return
    try:
        # requests y pyttsx3 bloquean: en otro hilo el bot sigue respondiendo
        texto = await asyncio.to_thread(obtener, ciudad)
    except LookupError:
        await ctx.send(f"No encontré la ciudad {ciudad}. Revisa el nombre.")
        return
    except requests.RequestException:
        await ctx.send("wttr.in no responde ahora. Inténtalo en un momento.")
        return
    await ctx.send(texto)
    await asyncio.to_thread(hablar, texto, ajustar)


@bot.event
async def on_ready():
    print(f"Sesión iniciada como {bot.user}")


@bot.command()
async def start(ctx):
    await ctx.send(
        "Hola, soy el bot del clima. Escribe !weather y una ciudad, "
        "por ejemplo: !weather Bogotá"
    )


@bot.command()
async def weather(ctx, *, ciudad):
    # El asterisco permite ciudades con espacios, como Santa Marta
    await responder(ctx, obtener_clima, ciudad)


if __name__ == "__main__":
    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise SystemExit("Falta la variable de entorno DISCORD_TOKEN.")
    bot.run(token)
