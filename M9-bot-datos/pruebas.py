"""Pruebas sin red ni sonido: python pruebas.py"""
import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch

import requests

import bot_datos
import bot_datos_mejorado as mejorado

MUJER = SimpleNamespace(
    id="m", name="Sabina", gender="Female", languages=["es-MX"])
HOMBRE = SimpleNamespace(
    id="h", name="David", gender="Male", languages=["en-US"])


def response(status, data=None):
    return MagicMock(status_code=status, **{"json.return_value": data})


def run(command, *args):
    """Ejecuta un comando y devuelve el último mensaje enviado."""
    ctx = AsyncMock()
    asyncio.run(command.callback(ctx, *args))
    return ctx.send.await_args.args[0]


def engine_with(*voices):
    return MagicMock(**{"getProperty.return_value": list(voices)})


def test_basic():
    assert "!fact" in run(bot_datos.start)
    with patch.object(bot_datos, "speak") as speak:
        with patch("requests.get", return_value=response(200, {"text": "x"})):
            assert run(bot_datos.fact) == "x"
        speak.assert_called_once_with("x")
        for bad in (response(500), response(200, {})):
            with patch("requests.get", return_value=bad):
                assert run(bot_datos.fact) == bot_datos.API_ERROR
        with patch("requests.get", side_effect=requests.Timeout):
            assert run(bot_datos.fact) == bot_datos.API_ERROR
        speak.assert_called_once()


def test_speak_uses_english_voice():
    engine = engine_with(MUJER, HOMBRE)
    with patch("pyttsx3.Engine", return_value=engine):
        bot_datos.speak("hello")
    engine.setProperty.assert_called_once_with("voice", "h")
    engine.say.assert_called_once_with("hello")


def test_topics():
    good = response(200, {"title": "Luna", "extract": "Es un satélite."})
    with patch.object(mejorado, "speak") as speak:
        with patch("pyttsx3.Engine", return_value=engine_with(HOMBRE, MUJER)):
            with patch("requests.get", return_value=good):
                assert "Es un satélite." in run(mejorado.fact, "Espacio")
                assert "Es un satélite." in run(mejorado.fact)
            speak.assert_called_with("Es un satélite.", "m")
        assert "No conozco" in run(mejorado.fact, "cocina")
        with patch("requests.get", return_value=response(500)):
            assert run(mejorado.fact, "ciencia") == bot_datos.API_ERROR
        with patch("requests.get", side_effect=requests.Timeout):
            assert run(mejorado.fact, "historia") == bot_datos.API_ERROR
        assert speak.call_count == 2


def test_voice():
    with patch("pyttsx3.Engine", return_value=engine_with(MUJER, HOMBRE)):
        assert "Escribe" in run(mejorado.voice)
        assert "Escribe" in run(mejorado.voice, "robot")
        assert "acento extranjero" in run(mejorado.voice, "Hombre")
        assert mejorado.selected_gender == "hombre"
        assert run(mejorado.voice, "mujer").endswith("Sabina.")
    with patch("pyttsx3.Engine", return_value=engine_with(MUJER)):
        assert "no tiene instalada" in run(mejorado.voice, "hombre")
        assert mejorado.selected_gender == "mujer"
    assert "!voice" in run(mejorado.help_command)


if __name__ == "__main__":
    test_basic()
    test_speak_uses_english_voice()
    test_topics()
    test_voice()
    print("Todas las pruebas pasaron.")
