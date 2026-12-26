# Pruebas sin teclado ni azar: se simulan input() y random.randint().
import io
from contextlib import redirect_stdout
from unittest.mock import patch

import adivina_numero


def jugar(entradas, secretos=(7,)):
    # Devuelve todo lo que el juego habría mostrado en pantalla.
    pantalla = io.StringIO()
    with patch("builtins.input", side_effect=entradas) as teclado, \
            patch("random.randint", side_effect=secretos), \
            redirect_stdout(pantalla):
        adivina_numero.main()
    # Si sobran o faltan respuestas, el juego no hizo lo esperado.
    assert teclado.call_count == len(entradas)
    return pantalla.getvalue()


# Victoria a la primera
salida = jugar(["Ana", "1", "20", "7", "n"])
assert "¡Victoria, Ana!" in salida
assert "¡A la primera!" in salida
assert "Intentos que te quedan: 2" in salida
assert "Hasta la próxima, Ana" in salida

# Victoria en el tercer intento, sin bonificación
salida = jugar(["Ana", "1", "20", "3", "12", "7", "n"])
assert "es más grande" in salida and "es más pequeño" in salida
assert "¡Victoria, Ana!" in salida
assert "Intentos que te quedan: 0" in salida
assert "¡A la primera!" not in salida

# Derrota: se muestra el número secreto
salida = jugar(["Ana", "1", "20", "1", "2", "3", "n"])
assert "El número secreto era 7." in salida
assert "¡Victoria" not in salida

# Nombre vacío, solo espacios y demasiado largo; 15 caracteres sí vale
salida = jugar(["", "   ", "x" * 16, "x" * 15, "1", "20", "7", "n"])
assert salida.count("nombres de 1 a 15 caracteres") == 3
assert f"Bienvenido a la cueva del dragón, {'x' * 15}." in salida

# Texto o número fuera de rango: no se rompe ni gasta intentos
salida = jugar(["Ana", "1", "20", "hola", "99", "1", "2", "7", "n"])
assert salida.count("El dragón no entiende") == 2
assert salida.count("Intentos que te quedan: 3") == 2
assert "¡Victoria, Ana!" in salida

# Rango inválido: texto, al revés y de un solo número
salida = jugar(["Ana", "a", "20", "20", "1", "5", "5",
                "1", "20", "7", "n"])
assert salida.count("Ese rango no sirve") == 3

# Volver a jugar: otro rango, otro número y respuesta rara ignorada
salida = jugar(["Ana", "1", "20", "7", "quizá", "S",
                "1", "50", "42", "n"], secretos=(7, 42))
assert salida.count("¡Victoria, Ana!") == 2
assert "del 1 al 50" in salida

print("Todas las pruebas pasaron.")
