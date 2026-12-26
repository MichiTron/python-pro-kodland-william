"""Lector en voz alta: la computadora dice lo que se escribe en la consola."""
import pyttsx3

VELOCIDAD_MINIMA = 80
VELOCIDAD_MAXIMA = 300
SALUDO = "Hola, soy tu lector de voz. Escribe algo y lo leo."
DESPEDIDA = "Hasta luego."
AYUDA = "Comandos: voces, voz N, velocidad N, volumen N, salir"


def crear_motor(ajustes):
    """Devuelve un motor de voz configurado con los ajustes elegidos."""
    # Engine() crea un motor nuevo para cada frase. En Windows, si se
    # reutiliza el mismo (init() puede devolverlo), solo se oye la primera.
    motor = pyttsx3.Engine()
    if ajustes["voz"] is not None:
        motor.setProperty("voice", ajustes["voz"])
    motor.setProperty("rate", ajustes["velocidad"])
    motor.setProperty("volume", ajustes["volumen"])
    return motor


def hablar(texto, ajustes):
    motor = crear_motor(ajustes)
    motor.say(texto)
    motor.runAndWait()


def obtener_voces():
    return pyttsx3.Engine().getProperty("voices")


def listar_voces(voces):
    for numero, voz in enumerate(voces):
        print(f"{numero}: {voz.name}")


def cambiar_voz(valor, ajustes, voces):
    numero = int(valor)
    if not 0 <= numero < len(voces):
        return f"No existe esa voz. Usa un número de 0 a {len(voces) - 1}."
    ajustes["voz"] = voces[numero].id
    return f"Voz cambiada a: {voces[numero].name}"


def cambiar_velocidad(valor, ajustes):
    velocidad = int(valor)
    if not VELOCIDAD_MINIMA <= velocidad <= VELOCIDAD_MAXIMA:
        return (f"La velocidad va de {VELOCIDAD_MINIMA} "
                f"a {VELOCIDAD_MAXIMA}.")
    ajustes["velocidad"] = velocidad
    return f"Velocidad: {velocidad}"


def cambiar_volumen(valor, ajustes):
    volumen = float(valor)
    if not 0.0 <= volumen <= 1.0:
        return "El volumen va de 0.0 a 1.0."
    ajustes["volumen"] = volumen
    return f"Volumen: {volumen}"


def atender(entrada, ajustes, voces):
    """Procesa lo que se escribió. Devuelve False cuando hay que salir."""
    entrada = entrada.strip()
    partes = entrada.lower().split()

    if not entrada:
        print("Escribe algo para que lo lea.")
    elif entrada.lower() == "salir":
        print(DESPEDIDA)
        hablar(DESPEDIDA, ajustes)
        return False
    elif entrada.lower() == "voces":
        listar_voces(voces)
    elif len(partes) == 2 and partes[0] in ("voz", "velocidad", "volumen"):
        comando, valor = partes
        try:
            if comando == "voz":
                print(cambiar_voz(valor, ajustes, voces))
            elif comando == "velocidad":
                print(cambiar_velocidad(valor, ajustes))
            else:
                print(cambiar_volumen(valor, ajustes))
        except ValueError:
            print("Ejemplos: voz 0, velocidad 180, volumen 0.8")
    else:
        hablar(entrada, ajustes)
    return True


def main():
    ajustes = {"voz": None, "velocidad": 200, "volumen": 1.0}
    voces = obtener_voces()
    print(SALUDO)
    print(AYUDA)
    hablar(SALUDO, ajustes)

    seguir = True
    while seguir:
        seguir = atender(input("\nIngresa el texto: "), ajustes, voces)


if __name__ == "__main__":
    main()
