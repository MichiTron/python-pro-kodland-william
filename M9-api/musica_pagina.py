import difflib
import re
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache

import requests
from flask import Flask, jsonify, render_template, request

# La clave vive solo en el servidor, en config.py (no se sube a GitHub)
from config import AUDIOMETA_KEY

app = Flask(__name__)

BASE_URL = "https://api.audiometa.io/v1"
HEADERS = {"Authorization": f"Bearer {AUDIOMETA_KEY}"}
ID_RE = re.compile(r"^amart_[A-Za-z0-9]+$")

TIPOS = ("artist", "track", "album")
# Límites de la búsqueda: cada palabra genera varias llamadas a la API
MAX_LETRAS = 60
MAX_PALABRAS = 5
RESULTADOS_A_MOSTRAR = 20
RESULTADOS_POR_VARIANTE = 30
# Parecido entre 0 y 1: desde PARECIDO_BUENO no hace falta corregir;
# por debajo de PARECIDO_MINIMO el resultado se descarta
PARECIDO_BUENO = 0.8
PARECIDO_MINIMO = 0.7


def api_get(ruta, clave=None, timeout=15, **params):
    """Consulta la API. Con `clave` devuelve solo ese campo."""
    respuesta = requests.get(BASE_URL + ruta, params=params,
                             headers=HEADERS, timeout=timeout)
    respuesta.raise_for_status()
    datos = respuesta.json()
    if clave is None:
        return datos
    if clave not in datos:
        # Así lo atiende el mismo manejador que los fallos de red
        raise requests.RequestException(f"Falta '{clave}' en la respuesta")
    return datos[clave]


@lru_cache(maxsize=256)
def _buscar_cache(texto, tipo, limite):
    grupo = api_get("/search", tipo + "s", q=texto, type=tipo, limit=limite)
    if "items" not in grupo:
        raise requests.RequestException("Falta 'items' en la respuesta")
    return tuple(grupo["items"])


def buscar_api(texto, tipo, limite):
    # La misma búsqueda repetida responde al instante gracias a la caché
    return list(_buscar_cache(texto.lower(), tipo, limite))


def parecido(texto, item):
    """Devuelve de 0 a 1 cuánto se parece el nombre al texto buscado."""
    return difflib.SequenceMatcher(
        None, texto.lower(), item["name"].lower()).ratio()


def generar_variantes(texto):
    """Formas parecidas del texto, para tolerar errores al escribir."""
    variantes = {texto}
    for palabra in texto.split()[:MAX_PALABRAS]:
        variantes |= {palabra, palabra + "s"}
        if len(palabra) > 3:
            # Sin las últimas letras, que es donde suele estar el error
            variantes.add(palabra[:max(3, len(palabra) - 3)])
    return variantes


def buscar_parecidos(texto, tipo, iniciales):
    """La API no corrige errores: se prueban variantes y se ordenan."""
    # Pocas llamadas a la vez porque la API limita las peticiones
    with ThreadPoolExecutor(4) as hilos:
        listas = hilos.map(
            lambda variante: buscar_api(
                variante, tipo, RESULTADOS_POR_VARIANTE),
            generar_variantes(texto))
    vistos = {item["id"]: item for lista in listas for item in lista}
    for item in iniciales:
        vistos.setdefault(item["id"], item)

    def puntuar(item):
        return parecido(texto, item)

    buenos = [i for i in vistos.values() if puntuar(i) >= PARECIDO_MINIMO]
    return sorted(buenos, key=puntuar, reverse=True)[:RESULTADOS_A_MOSTRAR]


@app.errorhandler(requests.RequestException)
def api_error(error):
    if getattr(error.response, "status_code", None) == 429:
        return jsonify(error="Demasiadas búsquedas seguidas. Espera unos "
                             "segundos e inténtalo de nuevo."), 429
    return jsonify(error="No se pudo consultar la API de música."), 502


@app.get("/api/buscar")
def buscar():
    texto = request.args.get("q", "").strip()
    tipo = request.args.get("tipo", "artist")
    if not texto or tipo not in TIPOS:
        return jsonify(items=[])
    if len(texto) > MAX_LETRAS:
        return jsonify(error=f"Máximo {MAX_LETRAS} letras."), 400

    items = buscar_api(texto, tipo, RESULTADOS_A_MOSTRAR)
    # Si algún nombre empieza igual o se parece mucho, la API ya acertó
    acerto = any(
        parecido(texto, item) >= PARECIDO_BUENO
        or item["name"].lower().startswith(texto.lower())
        for item in items)
    if acerto:
        return jsonify(items=items)

    aproximados = buscar_parecidos(texto, tipo, items)
    if not aproximados:
        return jsonify(items=items)
    return jsonify(items=aproximados, aproximado=True)


@app.get("/api/artista/<artist_id>")
def artista(artist_id):
    if not ID_RE.match(artist_id):
        return jsonify(error="ID inválido"), 400
    return jsonify(
        artista=api_get(f"/artists/{artist_id}"),
        canciones=api_get(f"/artists/{artist_id}/top-tracks", "tracks"),
    )


# Ruta aparte: la API tarda unos 11 s en los álbumes y no debe frenar la ficha
@app.get("/api/artista/<artist_id>/albumes")
def albumes(artist_id):
    if not ID_RE.match(artist_id):
        return jsonify(error="ID inválido"), 400
    items = api_get(f"/artists/{artist_id}/albums", "items",
                    timeout=40, limit=12)
    return jsonify(items=items)


@app.get("/")
def index():
    return render_template("index.html")


if __name__ == "__main__":
    # Sin debug: el depurador de Flask permite ejecutar código desde el
    # navegador, y no conviene dejarlo activado en un proyecto que se comparte
    app.run(port=5001)
