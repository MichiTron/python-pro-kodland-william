"""Bot de Discord que responde al comando $clima <ciudad>."""

import asyncio

import discord
import requests
from discord.ext import commands

from config import DISCORD_TOKEN

URL_UBICACION = "https://geocoding-api.open-meteo.com/v1/search"
URL_CLIMA = "https://api.open-meteo.com/v1/forecast"
# Sin un límite, una API caída dejaría el comando esperando para siempre
SEGUNDOS_MAXIMOS = 10
# Discord rechaza los mensajes de más de 2000 caracteres
MAX_LETRAS = 100

VARIABLES_CLIMA = (
    "temperature_2m,relative_humidity_2m,apparent_temperature,"
    "precipitation,wind_speed_10m,weather_code"
)

# Códigos meteorológicos (WMO) que devuelve Open-Meteo
ESTADOS = {
    0: "despejado",
    1: "principalmente despejado",
    2: "parcialmente nublado",
    3: "nublado",
    45: "niebla",
    48: "niebla con escarcha",
    51: "llovizna ligera",
    53: "llovizna moderada",
    55: "llovizna intensa",
    61: "lluvia ligera",
    63: "lluvia moderada",
    65: "lluvia intensa",
    71: "nieve ligera",
    73: "nieve moderada",
    75: "nieve intensa",
    80: "chubascos ligeros",
    81: "chubascos moderados",
    82: "chubascos fuertes",
    95: "tormenta",
    96: "tormenta con granizo",
    99: "tormenta fuerte con granizo",
}
ESTADO_DESCONOCIDO = "condición meteorológica desconocida"

# Sin este permiso el bot no puede leer el texto de los comandos
intents = discord.Intents.default()
intents.message_content = True

# Sin menciones: el bot repite la ciudad que escriben y no debe servir
# para avisar a @everyone
bot = commands.Bot(
    command_prefix="$",
    intents=intents,
    allowed_mentions=discord.AllowedMentions.none(),
)


def consultar_api(url, parametros):
    # params codifica los caracteres como & o #, que pegados a la URL
    # cortaban el nombre de la ciudad
    respuesta = requests.get(url, params=parametros, timeout=SEGUNDOS_MAXIMOS)
    respuesta.raise_for_status()
    return respuesta.json()


def buscar_ubicacion(ciudad):
    """Devuelve la primera coincidencia o None si la ciudad no existe."""
    parametros = {
        "name": ciudad,
        "count": 1,
        "language": "es",
        "format": "json",
    }
    resultados = consultar_api(URL_UBICACION, parametros).get("results")
    return resultados[0] if resultados else None


def consultar_clima(latitud, longitud):
    parametros = {
        "latitude": latitud,
        "longitude": longitud,
        "current": VARIABLES_CLIMA,
        "timezone": "auto",
    }
    return consultar_api(URL_CLIMA, parametros)["current"]


def preparar_datos(ubicacion, actual):
    """Reúne y redondea los datos que usan el mensaje y el embed."""
    return {
        "nombre": ubicacion["name"],
        "pais": ubicacion.get("country", "Desconocido"),
        "latitud": ubicacion["latitude"],
        "longitud": ubicacion["longitude"],
        "estado": ESTADOS.get(actual["weather_code"], ESTADO_DESCONOCIDO),
        "temperatura": round(actual["temperature_2m"]),
        "sensacion": round(actual["apparent_temperature"]),
        "humedad": round(actual["relative_humidity_2m"]),
        "viento": round(actual["wind_speed_10m"]),
        # Sin redondear: menos de 1 mm de lluvia se perdería
        "precipitacion": actual["precipitation"],
    }


def crear_mensaje_tts(datos):
    # Unidades escritas con palabras para que la voz las lea bien
    return (
        f"El clima en {datos['nombre']} es {datos['estado']}. "
        f"La temperatura es de {datos['temperatura']} grados. "
        f"La sensación térmica es de {datos['sensacion']} grados. "
        f"La humedad es del {datos['humedad']} por ciento. "
        f"El viento alcanza los {datos['viento']} kilómetros por hora."
    )


def crear_embed(datos):
    embed = discord.Embed(
        title=f"Clima en {datos['nombre']}",
        description=f"Condición actual: **{datos['estado']}**",
        color=discord.Color.blue(),
    )
    coordenadas = f"{datos['latitud']}, {datos['longitud']}"
    campos = [
        ("Temperatura", f"{datos['temperatura']} °C"),
        ("Sensación", f"{datos['sensacion']} °C"),
        ("Humedad", f"{datos['humedad']}%"),
        ("Viento", f"{datos['viento']} km/h"),
        ("Precipitación", f"{datos['precipitacion']} mm"),
        ("País", datos["pais"]),
    ]
    for titulo, valor in campos:
        embed.add_field(name=titulo, value=valor, inline=True)
    embed.add_field(name="Coordenadas", value=coordenadas, inline=False)
    embed.set_footer(
        text="Datos meteorológicos proporcionados por Open-Meteo"
    )
    return embed


@bot.event
async def on_ready():
    print("================================")
    print("Bot conectado correctamente")
    print(f"Nombre: {bot.user}")
    print("================================")


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("Falta la ciudad. Ejemplo: $clima Bogotá")
    elif not isinstance(error, commands.CommandNotFound):
        # El resto de errores se siguen viendo en la consola
        raise error


@bot.command()
async def clima(ctx, *, ciudad):
    if len(ciudad) > MAX_LETRAS:
        await ctx.send(f"El nombre es muy largo: máximo {MAX_LETRAS} letras.")
        return

    # requests bloquea; en otro hilo el bot sigue atendiendo mensajes
    try:
        ubicacion = await asyncio.to_thread(buscar_ubicacion, ciudad)
    except requests.RequestException:
        await ctx.send("No se pudo consultar la ubicación.")
        return

    if ubicacion is None:
        await ctx.send(f"No encontré la ciudad: {ciudad}")
        return

    try:
        actual = await asyncio.to_thread(
            consultar_clima, ubicacion["latitude"], ubicacion["longitude"]
        )
    except requests.RequestException:
        await ctx.send("No se pudo obtener la información meteorológica.")
        return

    datos = preparar_datos(ubicacion, actual)
    await ctx.send(crear_mensaje_tts(datos), tts=True)
    await ctx.send(embed=crear_embed(datos))


if __name__ == "__main__":
    bot.run(DISCORD_TOKEN)
