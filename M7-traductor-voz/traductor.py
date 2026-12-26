import sounddevice as sd
from scipy.io.wavfile import write
import speech_recognition as sr
from googletrans import Translator

FS = 44100  # frecuencia de muestreo
SEGUNDOS = 5

print("Habla ahora...")
try:
    audio = sd.rec(int(SEGUNDOS * FS), samplerate=FS, channels=1, dtype="int16")
    sd.wait()
except sd.PortAudioError:
    raise SystemExit("No se encontró un micrófono. Conéctalo e intenta de nuevo.")
write("output.wav", FS, audio)
print("Grabación completa, ahora reconociendo...")

recognizer = sr.Recognizer()
with sr.AudioFile("output.wav") as source:
    audio_data = recognizer.record(source)

try:
    text = recognizer.recognize_google(audio_data, language="es")
    print("Dijiste:", text)

    try:
        translated = Translator().translate(text, dest="en")
        print("Traducción al inglés:", translated.text)
    except Exception:  # googletrans no define sus propios errores
        print("No se pudo traducir: revisa tu conexión a internet.")
except sr.UnknownValueError:
    print("No se pudo entender el audio.")
except sr.RequestError as e:
    print(f"Error al conectar con el servicio de reconocimiento: {e}")
