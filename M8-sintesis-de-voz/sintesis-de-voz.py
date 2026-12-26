import pyttsx3

engine = pyttsx3.init()

# speak() crea un motor nuevo por frase, así que los cambios de voz,
# velocidad y volumen se guardan aquí para aplicarlos cada vez
settings = {
    "rate": engine.getProperty("rate"),
    "volume": engine.getProperty("volume"),
    "voice": engine.getProperty("voice"),
}


def rate(rate):
    print("Old rate:", settings["rate"])

    settings["rate"] = rate

    print("New rate:", settings["rate"])


def volume(volume):
    if not 0 <= volume <= 1:
        print("El volumen va de 0 a 1")
        return

    print("Old volume:", settings["volume"])

    settings["volume"] = volume

    print("New volume:", settings["volume"])


def lis_voices():
    voices = engine.getProperty("voices")

    for index, voice in enumerate(voices):
        print("\nVoice:", index)
        print(" - ID:", voice.id)
        print(" - Name:", voice.name)
        print(" - Languages:", voice.languages)
        print(" - Gender:", voice.gender)
        print(" - Age:", voice.age)


def change_voice(voice_id):
    voices = engine.getProperty("voices")

    if 0 <= voice_id < len(voices):
        settings["voice"] = voices[voice_id].id
        print("Voice changed to:", voices[voice_id].name)
    else:
        print("Invalid voice ID")


def speak(text):
    # En Windows el mismo motor solo dice la primera frase y las demás
    # salen mudas; con uno nuevo cada vez se oyen todas
    new_engine = pyttsx3.Engine()

    for name, value in settings.items():
        new_engine.setProperty(name, value)

    new_engine.say(text)
    new_engine.runAndWait()


while True:

    user_input = input("\nIngrese el texto: ")

    if user_input.lower() == "salir":
        print("Cerrando motor de voz...")
        engine.stop()
        break

    elif user_input.lower() == "voces":
        lis_voices()

    elif user_input.lower().startswith("voz "):
        try:
            voice_id = int(user_input.split()[1])
            change_voice(voice_id)
        except (ValueError, IndexError):
            print("Uso: voz 0")

    elif user_input.lower().startswith("rate "):
        try:
            new_rate = int(user_input.split()[1])
            rate(new_rate)
        except (ValueError, IndexError):
            print("Uso: rate 180")

    elif user_input.lower().startswith("volume "):
        try:
            new_volume = float(user_input.split()[1])
            volume(new_volume)
        except (ValueError, IndexError):
            print("Uso: volume 0.8")

    else:
        speak(user_input)
