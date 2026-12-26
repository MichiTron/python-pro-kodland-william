"""Pruebas del explorador de música, sin red. Uso: python pruebas_musica.py"""
import sys
import types
from unittest.mock import MagicMock, patch

# config falso para no necesitar la clave real
sys.modules["config"] = types.SimpleNamespace(AUDIOMETA_KEY="prueba")

import requests  # noqa: E402

import musica_pagina as musica  # noqa: E402

QUEEN = {"id": "amart_1", "name": "Queen"}


def api_falsa(datos):
    """Sustituye requests.get por una respuesta fija."""
    respuesta = MagicMock()
    respuesta.json.return_value = datos
    musica._buscar_cache.cache_clear()
    return patch.object(musica.requests, "get", return_value=respuesta)


cliente = musica.app.test_client()

assert cliente.get("/").status_code == 200
for archivo in ("css/style.css", "js/musica.js"):
    assert cliente.get("/static/" + archivo).status_code == 200

# Entradas que no deben llegar a la API
with api_falsa({}) as get:
    assert cliente.get("/api/buscar?q=").json == {"items": []}
    assert cliente.get("/api/buscar?q=a&tipo=x").json == {"items": []}
    assert cliente.get("/api/buscar?q=" + "a" * 61).status_code == 400
    assert cliente.get("/api/artista/malo").status_code == 400
    assert cliente.get("/api/artista/malo/albumes").status_code == 400
    assert not get.called

# Muchas palabras no disparan cientos de llamadas
assert len(musica.generar_variantes("abcd " * 2 + "uno dos tres cuatro")) < 20

# Coincidencia exacta y búsqueda con error de escritura
with api_falsa({"artists": {"items": [QUEEN]}}):
    assert cliente.get("/api/buscar?q=queen").json == {"items": [QUEEN]}
    assert cliente.get("/api/buscar?q=quen").json["items"] == [QUEEN]
    corregida = cliente.get("/api/buscar?q=qun").json
    assert corregida == {"items": [QUEEN], "aproximado": True}

# Ficha y álbumes
with api_falsa({"tracks": [], "items": []}):
    assert cliente.get("/api/artista/amart_1").status_code == 200
    assert cliente.get("/api/artista/amart_1/albumes").json == {"items": []}

# Respuesta sin el campo esperado y fallo de red: mensaje claro, no un 500
with api_falsa({"otra": 1}):
    assert cliente.get("/api/buscar?q=muse").status_code == 502
    assert cliente.get("/api/artista/amart_1/albumes").status_code == 502
with api_falsa({"artists": {}}):
    assert cliente.get("/api/buscar?q=muse").status_code == 502

musica._buscar_cache.cache_clear()
with patch.object(musica.requests, "get",
                  side_effect=requests.ConnectionError):
    respuesta = cliente.get("/api/buscar?q=muse")
    assert respuesta.status_code == 502
    assert "error" in respuesta.json

print("Todas las pruebas pasaron")
