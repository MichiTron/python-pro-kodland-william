"""Bot de Discord que envía un dato curioso y lo lee en voz alta."""
import asyncio
import os
import threading

import discord
import pyttsx3
import requests
from discord.ext import commands

API_URL = "https://uselessfacts.jsph.pl/random.json"
API_ERROR = "No pude obtener un dato ahora mismo, intenta más tarde."

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# Solo puede sonar una frase a la vez: si dos personas piden un dato juntas,
# la segunda espera su turno en lugar de provocar un error en pyttsx3
voice_lock = threading.Lock()


def get_fact():
    """Devuelve un dato curioso (en inglés) o None si la API falla."""
    try:
        response = requests.get(API_URL, timeout=10)
        if response.status_code != 200:
            return None
        return response.json().get("text")
    except (requests.RequestException, ValueError):
        return None


def speak(text, voice_id=None):
    """Lee el texto en voz alta. Sin voice_id usa una voz en inglés."""
    with voice_lock:
        # Engine() crea un motor nuevo cada vez. init() puede devolver el
        # anterior, que pertenece a otro hilo y dejaría el bot colgado
        engine = pyttsx3.Engine()
        if voice_id is None:
            # Los datos de la API están en inglés y la voz debe coincidir
            for voice in engine.getProperty("voices"):
                if any(lang.startswith("en") for lang in voice.languages):
                    voice_id = voice.id
                    break
        if voice_id:
            engine.setProperty("voice", voice_id)
        engine.say(text)
        engine.runAndWait()


@bot.event
async def on_ready():
    print(f"Sesión iniciada como {bot.user}")


@bot.command()
async def start(ctx):
    await ctx.send(
        "Hola, soy un bot de datos curiosos. "
        "Escribe !fact para escuchar uno."
    )


@bot.command()
async def fact(ctx):
    # requests y pyttsx3 bloquean; en otro hilo el bot sigue respondiendo
    text = await asyncio.to_thread(get_fact)
    if not text:
        await ctx.send(API_ERROR)
        return
    # gather hace que el mensaje y la voz salgan a la vez
    await asyncio.gather(ctx.send(text), asyncio.to_thread(speak, text))


if __name__ == "__main__":
    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise SystemExit(
            "Define la variable de entorno DISCORD_TOKEN "
            "con el token de tu bot."
        )
    bot.run(token)
