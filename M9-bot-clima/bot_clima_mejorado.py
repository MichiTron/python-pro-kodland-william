"""Versión mejorada del bot del clima: voz ajustada y más datos."""
import os
from datetime import datetime

import discord
from discord.ext import commands

from bot_clima import consultar_wttr, responder, start

VELOCIDAD = 150  # palabras por minuto; la normal de pyttsx3 es 200
VOLUMEN = 0.9  # entre 0.0 y 1.0
DIAS = ["Hoy", "Mañana", "Pasado mañana"]

intents = discord.Intents.default()
intents.message_content = True
# help_command=None para escribir nuestro propio !help en español
bot = commands.Bot(
    command_prefix="!",
    intents=intents,
    help_command=None,
    allowed_mentions=discord.AllowedMentions.none(),
)
# El saludo es el mismo de la primera versión
bot.add_command(start)


def buscar_voz_espanol(voces):
    """Devuelve el id de una voz en español, o None si no hay ninguna."""
    for voz in voces:
        idiomas = " ".join(str(idioma) for idioma in voz.languages)
        datos = f"{voz.name} {idiomas}".lower()
        if "spanish" in datos or "es-" in datos or "es_" in datos:
            return voz.id
    return None


def ajustar_voz(motor):
    motor.setProperty("rate", VELOCIDAD)
    motor.setProperty("volume", VOLUMEN)
    voz = buscar_voz_espanol(motor.getProperty("voices"))
    if voz:
        motor.setProperty("voice", voz)


def descripcion(datos):
    return datos["lang_es"][0]["value"].strip().lower()


def probabilidad_lluvia(dia):
    """La mayor probabilidad de lluvia entre todas las horas del día."""
    return max(int(hora["chanceofrain"]) for hora in dia["hourly"])


def hora_24(texto):
    """Convierte '05:29 PM' en '17:29'."""
    return datetime.strptime(texto, "%I:%M %p").strftime("%H:%M")


def pedir_datos(ciudad):
    return consultar_wttr(ciudad, "j1").json()


def lugar(ciudad, datos):
    # Se muestra el país porque wttr.in puede elegir otro sitio con el mismo
    # nombre: "Tokio" lo encuentra en México y "Santa Marta" en Belice
    pais = datos["nearest_area"][0]["country"][0]["value"]
    return f"{ciudad} (país: {pais})"


def clima_actual(ciudad):
    datos = pedir_datos(ciudad)
    ahora = datos["current_condition"][0]
    hoy = datos["weather"][0]
    sol = hoy["astronomy"][0]
    return (
        f"El tiempo en {lugar(ciudad, datos)}: {descripcion(ahora)}.\n"
        f"Temperatura {ahora['temp_C']} °C, "
        f"sensación térmica {ahora['FeelsLikeC']} °C.\n"
        f"Humedad {ahora['humidity']} %, "
        f"viento {ahora['windspeedKmph']} km/h.\n"
        f"Lluvia: {ahora['precipMM']} mm ahora, "
        f"{probabilidad_lluvia(hoy)} % de probabilidad hoy.\n"
        f"Amanece a las {hora_24(sol['sunrise'])} "
        f"y atardece a las {hora_24(sol['sunset'])}."
    )


def pronostico(ciudad):
    datos = pedir_datos(ciudad)
    lineas = [f"Pronóstico para {lugar(ciudad, datos)}:"]
    for nombre, dia in zip(DIAS, datos["weather"]):
        fecha = datetime.strptime(dia["date"], "%Y-%m-%d")
        # hourly va de 3 en 3 horas: la posición 4 es el mediodía
        mediodia = dia["hourly"][4]
        lineas.append(
            f"{nombre} {fecha:%d/%m}: {descripcion(mediodia)}, "
            f"mínima {dia['mintempC']} °C, máxima {dia['maxtempC']} °C, "
            f"lluvia {probabilidad_lluvia(dia)} %."
        )
    return "\n".join(lineas)


@bot.event
async def on_ready():
    print(f"Sesión iniciada como {bot.user}")


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(
            f"Falta la ciudad. Ejemplo: !{ctx.command.name} Bogotá"
        )
    elif isinstance(error, commands.CommandNotFound):
        await ctx.send("No conozco ese comando. Escribe !help.")
    else:
        # El resto de errores se siguen viendo en la consola
        raise error


@bot.command()
async def weather(ctx, *, ciudad):
    await responder(ctx, clima_actual, ciudad, ajustar_voz)


@bot.command()
async def forecast(ctx, *, ciudad):
    await responder(ctx, pronostico, ciudad, ajustar_voz)


@bot.command(name="help")
async def ayuda(ctx):
    await ctx.send(
        "Comandos disponibles:\n"
        "!start - saludo del bot\n"
        "!weather <ciudad> - el tiempo de ahora\n"
        "!forecast <ciudad> - pronóstico de 3 días\n"
        "!help - esta lista\n"
        "Si sale otro país, escríbelo: !weather Santa Marta, Colombia"
    )


if __name__ == "__main__":
    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise SystemExit("Falta la variable de entorno DISCORD_TOKEN.")
    bot.run(token)
