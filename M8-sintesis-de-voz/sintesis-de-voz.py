
import pyttsx3

engine = pyttsx3.init()


def rate(rate):
    print("Old rate:", engine.getProperty("rate"))

    engine.setProperty("rate", rate)

    print("New rate:", engine.getProperty("rate"))



def volume(volume):
    print("Old volume:", engine.getProperty("volume"))

    engine.setProperty("volume", volume)

    print("New volume:", engine.getProperty("volume"))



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
        engine.setProperty("voice", voices[voice_id].id)
        print("Voice changed to:", voices[voice_id].name)
    else:
        print("Invalid voice ID")


def speak(text):
    engine.say(text)
    engine.runAndWait()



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
