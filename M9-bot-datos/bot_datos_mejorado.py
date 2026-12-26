"""Versión mejorada: datos en español por tema y voz a elegir."""
import asyncio
import os
import random

import discord
import pyttsx3
import requests
from discord.ext import commands

from bot_datos import API_ERROR, speak, voice_lock

API_URL = "https://es.wikipedia.org/api/rest_v1/page/summary/"
# Wikipedia pide que cada programa se identifique
HEADERS = {"User-Agent": "bot-datos-curso/1.0 (proyecto escolar)"}

# Artículos de Wikipedia que se pueden sortear en cada tema
TOPICS = {
    "ciencia": [
        "ADN", "Fotosíntesis", "Tabla_periódica_de_los_elementos",
        "Penicilina", "Célula", "Electricidad", "Vacuna",
    ],
    "historia": [
        "Antiguo_Egipto", "Imperio_incaico", "Revolución_francesa",
        "Imperio_romano", "Cultura_maya", "Imprenta", "Muralla_china",
    ],
    "espacio": [
        "Agujero_negro", "Marte_(planeta)", "Vía_Láctea",
        "Estación_Espacial_Internacional", "Cometa", "Apolo_11", "Luna",
    ],
}
# Nombre que escribe el usuario y género que informa pyttsx3
GENDERS = {"mujer": "Female", "hombre": "Male"}

# La voz suena en la computadora del bot, por eso hay una sola elección
selected_gender = "mujer"

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)


def get_topic_fact(topic):
    """Devuelve (título, resumen) de un artículo del tema, o None."""
    article = random.choice(TOPICS[topic])
    try:
        response = requests.get(
            API_URL + article, headers=HEADERS, timeout=10
        )
        if response.status_code != 200:
            return None
        data = response.json()
    except (requests.RequestException, ValueError):
        return None
    if not data.get("extract"):
        return None
    return data["title"], data["extract"]


def is_spanish(voice):
    return any(lang.startswith("es") for lang in voice.languages)


def find_voice(gender):
    """Busca una voz instalada del género pedido, mejor si es en español."""
    with voice_lock:
        voices = pyttsx3.Engine().getProperty("voices")
    matches = [v for v in voices if v.gender == GENDERS[gender]]
    # False va antes que True: las voces en español quedan primero
    matches.sort(key=lambda v: not is_spanish(v))
    return matches[0] if matches else None


def speak_selected(text):
    voice = find_voice(selected_gender)
    speak(text, voice.id if voice else None)


@bot.event
async def on_ready():
    print(f"Sesión iniciada como {bot.user}")


@bot.command()
async def start(ctx):
    await ctx.send(
        "Hola, soy un bot de datos curiosos en español. "
        "Escribe !help para ver lo que puedo hacer."
    )


@bot.command()
async def fact(ctx, topic=None):
    if topic is None:
        topic = random.choice(list(TOPICS))
    topic = topic.lower()
    if topic not in TOPICS:
        await ctx.send(
            "No conozco ese tema. Elige entre: " + ", ".join(TOPICS) + "."
        )
        return
    result = await asyncio.to_thread(get_topic_fact, topic)
    if result is None:
        await ctx.send(API_ERROR)
        return
    title, text = result
    # Discord admite hasta 2000 caracteres por mensaje
    text = text[:1800]
    await asyncio.gather(
        ctx.send(f"{text}\nFuente: Wikipedia, artículo \"{title}\"."),
        asyncio.to_thread(speak_selected, text),
    )


@bot.command()
async def voice(ctx, gender=""):
    global selected_gender
    gender = gender.lower()
    if gender not in GENDERS:
        await ctx.send("Escribe !voice hombre o !voice mujer.")
        return
    found = await asyncio.to_thread(find_voice, gender)
    if found is None:
        await ctx.send(
            f"Esta computadora no tiene instalada una voz de {gender}. "
            "Se mantiene la voz actual."
        )
        return
    selected_gender = gender
    message = f"Voz de {gender} activada: {found.name}."
    if not is_spanish(found):
        message += (
            " No hay una voz de ese género en español, "
            "así que sonará con acento extranjero."
        )
    await ctx.send(message)


@bot.command(name="help")
async def help_command(ctx):
    await ctx.send(
        "Comandos disponibles:\n"
        "!start - saludo\n"
        "!fact - dato de un tema al azar\n"
        "!fact ciencia | historia | espacio - dato de ese tema\n"
        "!voice hombre | mujer - cambia la voz\n"
        "!help - esta lista"
    )


if __name__ == "__main__":
    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise SystemExit(
            "Define la variable de entorno DISCORD_TOKEN "
            "con el token de tu bot."
        )
    bot.run(token)
