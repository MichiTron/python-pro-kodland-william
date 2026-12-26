"""Experimentos con las funciones avanzadas de pyttsx3."""
import array
import os
import tempfile
import wave

from lector_voz import crear_motor, hablar, obtener_voces

FRASE = "Hola, esta es una prueba de la síntesis de voz."
VELOCIDADES = [100, 200, 300]
VOLUMENES = [0.2, 0.6, 1.0]
EVENTOS = ["started-utterance", "started-word", "finished-utterance"]


def elegir_voz_espanol(voces):
    """Devuelve el id de la primera voz en español, o None si no hay."""
    for voz in voces:
        if any(idioma.startswith("es") for idioma in voz.languages):
            return voz.id
    return None


def guardar_audio(texto, ruta, ajustes):
    motor = crear_motor(ajustes)
    motor.save_to_file(texto, ruta)
    motor.runAndWait()


def medir_audio(ruta):
    """Devuelve los segundos que dura un wav y su pico de volumen."""
    with wave.open(ruta) as audio:
        cuadros = audio.getnframes()
        segundos = cuadros / audio.getframerate()
        muestras = array.array("h", audio.readframes(cuadros))
    return segundos, max(abs(muestra) for muestra in muestras)


def comparar_voces(voces, ajustes):
    print("\n1. Voces instaladas")
    for voz in voces:
        print(f"- {voz.name} {voz.languages} {voz.gender}")
        hablar(FRASE, {**ajustes, "voz": voz.id})


def probar_velocidades(carpeta, ajustes):
    print("\n2. Velocidades")
    for velocidad in VELOCIDADES:
        nuevos = {**ajustes, "velocidad": velocidad}
        ruta = os.path.join(carpeta, f"velocidad_{velocidad}.wav")
        hablar(f"Velocidad {velocidad}. {FRASE}", nuevos)
        guardar_audio(FRASE, ruta, nuevos)
        segundos, _ = medir_audio(ruta)
        print(f"- velocidad {velocidad}: {segundos:.2f} segundos de audio")


def probar_volumenes(carpeta, ajustes):
    print("\n3. Volúmenes")
    for volumen in VOLUMENES:
        nuevos = {**ajustes, "volumen": volumen}
        ruta = os.path.join(carpeta, f"volumen_{volumen}.wav")
        hablar(f"Volumen {volumen}. {FRASE}", nuevos)
        guardar_audio(FRASE, ruta, nuevos)
        _, pico = medir_audio(ruta)
        print(f"- volumen {volumen}: pico de la onda {pico} de 32767")


def contar_eventos(ajustes, ruta=None):
    """Cuenta los avisos al hablar o, si hay ruta, al guardar en archivo."""
    motor = crear_motor(ajustes)
    cuenta = {evento: 0 for evento in EVENTOS}
    for evento in EVENTOS:
        # evento=evento fija el nombre; sin eso todos contarían en el último.
        # **datos recibe lo que mande pyttsx3, que cambia según el evento.
        def anotar(evento=evento, **datos):
            cuenta[evento] += 1
            if evento == "started-word" and isinstance(datos["name"], str):
                print(f"  palabra: {datos['name']}")

        motor.connect(evento, anotar)

    if ruta is None:
        motor.say(FRASE)
    else:
        motor.save_to_file(FRASE, ruta)
    motor.runAndWait()
    return cuenta


def probar_eventos(carpeta, ajustes):
    print("\n4. Eventos al hablar")
    print(contar_eventos(ajustes))
    print("Eventos al guardar en un archivo")
    ruta = os.path.join(carpeta, "eventos.wav")
    print(contar_eventos(ajustes, ruta))


def main():
    voces = obtener_voces()
    ajustes = {
        "voz": elegir_voz_espanol(voces),
        "velocidad": 200,
        "volumen": 1.0,
    }
    # Los audios van a una carpeta temporal para no llenar el repositorio.
    carpeta = tempfile.mkdtemp(prefix="experimentos_voz_")

    comparar_voces(voces, ajustes)
    probar_velocidades(carpeta, ajustes)
    probar_volumenes(carpeta, ajustes)
    probar_eventos(carpeta, ajustes)
    print(f"\nLos archivos wav quedaron en: {carpeta}")


if __name__ == "__main__":
    main()
