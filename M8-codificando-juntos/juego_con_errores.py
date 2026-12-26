# RECONSTRUCCIÓN a partir del enunciado de "¡Codificando juntos!".
# No es el código que se cargó en Live Share (no tengo ese archivo): es una
# versión breve con los mismos fallos que describe la actividad.
# La versión corregida está en adivina_numero.py.
import random


def generate_random():
    # Fallo 1: genera el número, pero no lo devuelve con return.
    random.randint(1, 10)


def greet_player():
    # Fallo 2: el nombre se queda dentro de la función.
    # Fallo 3: acepta un nombre vacío.
    nombre = input("¿Cómo te llamas? ")
    print(f"Hola, {nombre}")


def main():
    greet_player()
    secreto = generate_random()
    for _ in range(3):
        # Fallo 5: si se escribe texto, int() detiene el programa.
        numero = int(input("Adivina el número del 1 al 10: "))
        if numero == secreto:
            print("Ganaste")
            return
    # Fallo 4: falta la f y no se muestra el número.
    print("Perdiste. El número era {secreto}")


if __name__ == "__main__":
    main()
