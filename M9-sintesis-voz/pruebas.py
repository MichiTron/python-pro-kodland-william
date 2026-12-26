"""Pruebas de los comandos del lector. No producen sonido."""
from types import SimpleNamespace
from unittest.mock import patch

import lector_voz

VOCES = [SimpleNamespace(id="a", name="A"), SimpleNamespace(id="b", name="B")]


def probar():
    ajustes = {"voz": None, "velocidad": 200, "volumen": 1.0}

    with patch("lector_voz.hablar") as hablar, patch("builtins.print"):
        for entrada in ["voz 1", "VELOCIDAD 150", "volumen 0.5"]:
            assert lector_voz.atender(entrada, ajustes, VOCES)
        assert ajustes == {"voz": "b", "velocidad": 150, "volumen": 0.5}

        # Valores fuera de rango o mal escritos no cambian nada.
        malas = ["voz 2", "voz -1", "velocidad 5000", "velocidad rapido",
                 "volumen 80", "volumen -0.1", "volumen nan", "", "   "]
        for entrada in malas:
            assert lector_voz.atender(entrada, ajustes, VOCES)
        assert ajustes == {"voz": "b", "velocidad": 150, "volumen": 0.5}
        hablar.assert_not_called()

        assert lector_voz.atender("buenos días a todos", ajustes, VOCES)
        hablar.assert_called_with("buenos días a todos", ajustes)

        assert not lector_voz.atender(" Salir ", ajustes, VOCES)
        hablar.assert_called_with(lector_voz.DESPEDIDA, ajustes)

    print("Pruebas correctas")


if __name__ == "__main__":
    probar()
