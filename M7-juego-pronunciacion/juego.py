import random

words_by_level = {
    "facil": ["gato", "perro", "manzana", "leche", "sol"],
    "medio": ["banano", "escuela", "amigo", "ventana", "amarillo"],
    "dificil": ["tecnología", "universidad", "información",
                "pronunciación", "imaginación"],
}

# Las palabras del juego son fijas, así que su traducción va escrita aquí:
# no hace falta internet ni otra librería para traducirlas.
TRADUCCIONES = {
    "gato": "cat", "perro": "dog", "manzana": "apple", "leche": "milk",
    "sol": "sun", "banano": "banana", "escuela": "school",
    "amigo": "friend", "ventana": "window", "amarillo": "yellow",
    "tecnología": "technology", "universidad": "university",
    "información": "information", "pronunciación": "pronunciation",
    "imaginación": "imagination",
}

SALUDO = ("Hola, bienvenido a Habla Correcto. "
          "Di en inglés la palabra que veas en pantalla.")
FELICITACIONES = ["¡Muy bien!", "¡Excelente pronunciación!",
                  "¡Así se hace!"]
ANIMOS = ["No te rindas, la próxima sale.", "Casi lo logras, sigue así.",
          "Equivocarse también es aprender."]

PUNTOS_NIVEL = {"facil": 1, "medio": 2, "dificil": 3}
MAX_ERRORES = 3
RACHA_BONUS = 3  # cada 3 aciertos seguidos se suma un bonus
BONUS = 2
COSTO_PISTA = 1
FS = 44100
SEGUNDOS = 4

BANNER = r"""
  _   _       _     _
 | | | | __ _| |__ | | __ _
 | |_| |/ _` | '_ \| |/ _` |
 |  _  | (_| | |_) | | (_| |
 |_| |_|\__,_|_.__/|_|\__,_|
      C O R R E C T O
"""


# ---------- Lógica pura (sin audio ni red) ----------

def calcular_puntos(nivel, racha):
    """Puntos del nivel, más el bonus cuando la racha llega a RACHA_BONUS."""
    puntos = PUNTOS_NIVEL[nivel]
    if racha > 0 and racha % RACHA_BONUS == 0:
        puntos += BONUS
    return puntos


def comparar(reconocido, esperado):
    return reconocido.strip().lower() == esperado.strip().lower()


def aplicar_resultado(estado, acierto, nivel):
    """Actualiza el diccionario estado: puntos, errores y racha."""
    if acierto:
        estado["racha"] += 1
        estado["puntos"] += calcular_puntos(nivel, estado["racha"])
    else:
        estado["racha"] = 0
        estado["errores"] += 1
    return estado


def aplicar_pista(estado):
    """La pista cuesta puntos; nunca baja de 0."""
    estado["puntos"] = max(0, estado["puntos"] - COSTO_PISTA)
    return estado


def juego_terminado(estado):
    return estado["errores"] >= MAX_ERRORES


def traducir(palabra):
    """Traducción al inglés de una palabra del juego."""
    return TRADUCCIONES[palabra]


def elegir_voz(voces, idioma):
    """Id de la primera voz del idioma ("es" o "en"), o None si no hay."""
    for voz in voces:
        if any(codigo.lower().startswith(idioma) for codigo in voz.languages):
            return voz.id
    return None


# ---------- Audio y reconocimiento ----------

def hablar(texto, idioma):
    """Lee el texto en voz alta con una voz instalada de ese idioma."""
    try:
        import pyttsx3
        # El motor se pide aquí dentro: guardarlo entre llamadas puede fallar.
        motor = pyttsx3.Engine()
        voz = elegir_voz(motor.getProperty("voices"), idioma)
        if voz is None:
            return  # sin voz de ese idioma, el juego sigue solo con texto
        motor.setProperty("voice", voz)
        motor.say(texto)
        motor.runAndWait()
    except Exception as e:
        # Cualquier fallo del motor de voz no debe cortar la partida.
        print(f"(No se pudo usar la voz: {e})")


def grabar_audio(archivo="output.wav"):
    import sounddevice as sd
    from scipy.io.wavfile import write
    print("Habla ahora...")
    try:
        audio = sd.rec(int(SEGUNDOS * FS), samplerate=FS, channels=1,
                       dtype="int16")
        sd.wait()
    except sd.PortAudioError:
        raise SystemExit(
            "No se encontró un micrófono. Conéctalo e intenta de nuevo.")
    write(archivo, FS, audio)
    return archivo


def reconocer(archivo):
    """Devuelve el texto en inglés reconocido, o None si falla."""
    import speech_recognition as sr
    recognizer = sr.Recognizer()
    with sr.AudioFile(archivo) as source:
        audio_data = recognizer.record(source)
    try:
        texto = recognizer.recognize_google(audio_data, language="en-US")
        return texto.lower()
    except sr.UnknownValueError:
        print("No se entendió el audio.")
    except sr.RequestError as e:
        print(f"Error del servicio de reconocimiento: {e}")
    return None


# ---------- Interfaz ----------

def elegir_nivel():
    while True:
        nivel = input("Elige nivel (fácil / medio / difícil): ")
        nivel = nivel.strip().lower()
        nivel = nivel.replace("á", "a").replace("í", "i")  # con o sin tilde
        if nivel in words_by_level:
            return nivel
        print("Nivel no válido.")


def mostrar_estado(estado):
    print(f"\nPuntos: {estado['puntos']} | Racha: {estado['racha']} | "
          f"Errores: {estado['errores']}/{MAX_ERRORES}")
    libres = MAX_ERRORES - estado["errores"]
    print("Vidas: " + "[X]" * estado["errores"] + "[ ]" * libres)


def jugar():
    print(BANNER)
    print("Se te mostrará una palabra en español: "
          "di su traducción al inglés.")
    print(f"Pista (primera letra) cuesta {COSTO_PISTA} punto. "
          f"Cada {RACHA_BONUS} aciertos seguidos ganas +{BONUS} de bonus.")
    hablar(SALUDO, "es")
    nivel = elegir_nivel()
    estado = {"puntos": 0, "errores": 0, "racha": 0}

    while not juego_terminado(estado):
        mostrar_estado(estado)
        palabra = random.choice(words_by_level[nivel])
        print(f"\nPalabra: {palabra.upper()}")
        esperado = traducir(palabra)

        tecla = input("Presiona Enter para hablar o escribe 'p' para pista: ")
        if tecla.strip().lower() == "p":
            aplicar_pista(estado)
            print(f"Pista: empieza con '{esperado[0]}' (-{COSTO_PISTA} punto)")

        reconocido = reconocer(grabar_audio())
        if reconocido is None:
            continue  # fallo técnico: no cuenta como error
        print(f"Dijiste: {reconocido} | Esperado: {esperado}")

        acierto = comparar(reconocido, esperado)
        aplicar_resultado(estado, acierto, nivel)
        mensaje = random.choice(FELICITACIONES if acierto else ANIMOS)
        print(f"{'¡Correcto!' if acierto else 'Incorrecto.'} {mensaje}")
        hablar(f"{mensaje} La respuesta correcta es:", "es")
        hablar(esperado, "en")

    print("\n=== FIN DEL JUEGO ===")
    final = f"Puntuación final: {estado['puntos']}"
    print(final)
    hablar(final, "es")


def autotest():
    e = {"puntos": 0, "errores": 0, "racha": 0}
    for _ in range(3):
        aplicar_resultado(e, True, "dificil")
    assert e["puntos"] == 3 + 3 + (3 + BONUS) and e["racha"] == 3
    aplicar_resultado(e, False, "dificil")
    assert e["racha"] == 0 and e["errores"] == 1 and not juego_terminado(e)
    aplicar_pista(e)
    assert e["puntos"] == 11 - COSTO_PISTA
    aplicar_resultado(e, False, "facil")
    aplicar_resultado(e, False, "facil")
    assert juego_terminado(e)
    assert comparar(" Apple ", "apple") and not comparar("pear", "apple")
    assert aplicar_pista({"puntos": 0})["puntos"] == 0
    for palabras in words_by_level.values():
        for palabra in palabras:
            assert traducir(palabra).isalpha()
    print("autotest ok")


if __name__ == "__main__":
    jugar()
