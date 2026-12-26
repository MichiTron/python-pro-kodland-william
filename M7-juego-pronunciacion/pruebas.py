"""Pruebas sin micrófono, sin red y sin sonido: python pruebas.py"""
from unittest.mock import MagicMock, patch

import juego


def voz(ident, codigo):
    return MagicMock(id=ident, languages=[codigo])


def probar_voces():
    voces = [voz("sabina", "es-MX"), voz("zira", "en-US")]
    assert juego.elegir_voz(voces, "es") == "sabina"
    assert juego.elegir_voz(voces, "en") == "zira"
    assert juego.elegir_voz(voces[:1], "en") is None
    assert juego.elegir_voz([], "es") is None


def probar_sin_motor():
    """Si pyttsx3 falla, hablar() avisa y no lanza ningún error."""
    with patch("pyttsx3.Engine", side_effect=RuntimeError("sin motor")):
        juego.hablar("hola", "es")


def probar_partida():
    """Un acierto con pista, un fallo técnico y tres errores."""
    teclas = ["fácil", "p", "", "", "", ""]
    oido = ["cat", None, "dog", "dog", "dog"]
    with patch("builtins.input", side_effect=teclas), \
            patch("juego.random.choice", side_effect=lambda x: x[0]), \
            patch("juego.grabar_audio"), \
            patch("juego.reconocer", side_effect=oido), \
            patch("juego.hablar") as hablar:
        juego.jugar()
    dicho = [llamada.args for llamada in hablar.call_args_list]
    assert dicho[0] == (juego.SALUDO, "es")
    assert dicho[1][0].startswith(juego.FELICITACIONES[0])
    assert dicho[3][0].startswith(juego.ANIMOS[0])
    assert dicho.count(("cat", "en")) == 4  # una vez por intento
    # 1 punto por el acierto; la pista se cobró antes, con 0 puntos
    assert dicho[-1] == ("Puntuación final: 1", "es")


if __name__ == "__main__":
    juego.autotest()
    probar_voces()
    probar_sin_motor()
    probar_partida()
    print("pruebas ok")
