# Adivina el número con ambientación de fantasía: un dragón guarda un número
# y solo se abre su cueva a quien lo adivine.
import random

INTENTOS = 3
LARGO_MAXIMO_NOMBRE = 15


def anunciar(mensaje):
    # La línea en blanco separa los mensajes importantes del resto.
    print(f"\n{mensaje}")


def pedir_numero(pregunta):
    # Devuelve None si lo escrito no es un número entero, sin romper el juego.
    try:
        return int(input(pregunta))
    except ValueError:
        return None


def greet_player():
    # Repite la pregunta hasta tener un nombre de 1 a 15 caracteres.
    nombre = input("\n¿Cómo te llamas, aventurero? ").strip()
    while not 1 <= len(nombre) <= LARGO_MAXIMO_NOMBRE:
        anunciar(f"El pergamino solo admite nombres de 1 a "
                 f"{LARGO_MAXIMO_NOMBRE} caracteres.")
        nombre = input("¿Cómo te llamas? ").strip()
    anunciar(f"Bienvenido a la cueva del dragón, {nombre}.")
    return nombre


def elegir_rango():
    # El jugador decide entre qué números esconde el dragón su secreto.
    while True:
        anunciar("Elige el tamaño del tesoro (por ejemplo, de 1 a 20).")
        minimo = pedir_numero("Número más pequeño: ")
        maximo = pedir_numero("Número más grande: ")
        if minimo is not None and maximo is not None and minimo < maximo:
            return minimo, maximo
        anunciar("Ese rango no sirve: escribe dos números enteros y que "
                 "el segundo sea mayor que el primero.")


def generate_random(minimo, maximo):
    # El return es lo que permite usar el número fuera de la función.
    return random.randint(minimo, maximo)


def jugar_ronda(secreto, minimo, maximo):
    # Devuelve en qué intento se acertó, o 0 si no se acertó.
    anunciar(f"El dragón esconde un número del {minimo} al {maximo}. "
             f"Tienes {INTENTOS} intentos.")
    quedan = INTENTOS
    while quedan > 0:
        numero = pedir_numero("\nTu número: ")
        # Un texto o un número fuera del rango no gasta intento.
        if numero is None or not minimo <= numero <= maximo:
            anunciar(f"El dragón no entiende. Escribe un número del "
                     f"{minimo} al {maximo}.")
        else:
            quedan -= 1
            if numero == secreto:
                print(f"Intentos que te quedan: {quedan}")
                return INTENTOS - quedan
            pista = "más grande" if secreto > numero else "más pequeño"
            anunciar(f"El dragón gruñe: mi número es {pista}.")
        print(f"Intentos que te quedan: {quedan}")
    return 0


def mostrar_resultado(nombre, secreto, intento):
    if intento == 0:
        anunciar(f"{nombre}, el dragón gana esta vez. "
                 f"El número secreto era {secreto}.")
        return
    anunciar(f"¡Victoria, {nombre}! Has abierto la cueva del tesoro.")
    # Bonificación para quien acierta a la primera.
    if intento == 1:
        anunciar("¡A la primera! El dragón revisa sus escamas por si le has "
                 "leído la mente y te nombra Gran Adivino del Reino.")


def quiere_volver_a_jugar():
    respuesta = ""
    while respuesta not in ("s", "n"):
        respuesta = input("\n¿Otra aventura? (s/n): ").strip().lower()
    return respuesta == "s"


def main():
    nombre = greet_player()
    jugando = True
    while jugando:
        minimo, maximo = elegir_rango()
        secreto = generate_random(minimo, maximo)
        intento = jugar_ronda(secreto, minimo, maximo)
        mostrar_resultado(nombre, secreto, intento)
        jugando = quiere_volver_a_jugar()
    anunciar(f"Hasta la próxima, {nombre}. Que los dragones te sean leves.")


if __name__ == "__main__":
    main()
