# Síntesis de voz y controles vocales

Tarea de casa 133674. Lista de aplicaciones y situaciones donde la voz es
imprescindible o da una gran ventaja.

- Síntesis de voz: el programa convierte texto en voz (habla).
- Control por voz: el programa reconoce lo que dice la persona y actúa.

Datos consultados en diciembre de 2026.

## Imprescindible

Sin la voz, estas personas no podrían hacer la tarea o les costaría muchísimo.

### 1. Personas ciegas usando el computador

- Ejemplo real: [NVDA](https://www.nvaccess.org/about-nvda/), lector de
  pantalla gratuito y de código abierto para Windows.
- Voz: síntesis.
- Por qué ayuda: lee en voz alta lo que hay en pantalla (navegador, correo,
  documentos) y tiene voces en más de 50 idiomas. La OMS calcula que
  [al menos 2200 millones de personas](https://www.who.int/news-room/fact-sheets/detail/blindness-and-visual-impairment)
  tienen alguna deficiencia visual, aunque no todas necesitan un lector.

### 2. Personas ciegas o con baja visión fuera del computador

- Ejemplo real: [Seeing AI](https://www.seeingai.com/), app gratuita para
  iOS y Android.
- Voz: síntesis.
- Por qué ayuda: con la cámara lee textos, describe fotos e identifica
  productos y lo narra en voz alta.

### 3. Personas con movilidad reducida

- Ejemplos reales:
  [Acceso por voz de Windows 11](https://support.microsoft.com/en-us/topic/get-started-with-voice-access-bd2aa2dc-46c2-486c-93ae-3d75f7d053a4)
  y [Control por voz del iPhone](https://support.apple.com/guide/iphone/use-voice-control-iph2c21a3c88/ios).
- Voz: control.
- Por qué ayuda: permiten manejar el equipo y dictar sin usar las manos, y
  pueden funcionar sin internet después de descargar lo necesario. El
  [W3C](https://www.w3.org/WAI/perspective-videos/voice/) señala que el
  reconocimiento de voz sirve a quien no puede usar teclado o ratón, tiene una
  lesión por esfuerzo repetitivo o un brazo lastimado.

### 4. Personas que no pueden hablar (comunicación aumentativa)

- Ejemplo real:
  [Proloquo2Go](https://www.assistiveware.com/products/proloquo2go), app de
  comunicación con símbolos, disponible también en español.
- Voz: síntesis.
- Por qué ayuda: la persona elige símbolos y el dispositivo dice la frase por
  ella. Admite pulsadores para quien no puede tocar la pantalla con precisión.

## Gran ventaja

Se puede hacer sin voz, pero con voz es más seguro, rápido o cómodo.

### 5. Navegar mientras se conduce

- Ejemplo real:
  [Gemini en Google Maps](https://support.google.com/maps/answer/6041199)
  (Android).
- Voz: ambos.
- Por qué ayuda: la app da las indicaciones hablando y el conductor puede
  pedir una parada, evitar peajes o preguntar la hora de llegada sin tocar el
  teléfono.

### 6. Cocinar con las manos ocupadas

- Ejemplo real:
  [temporizadores de Alexa](https://www.amazon.com/gp/help/customer/display.html?nodeId=GVM2K9GDQKVHBLR4).
- Voz: control.
- Por qué ayuda: se crean, pausan, consultan y cancelan temporizadores sin
  lavarse las manos. Algunos comandos dependen del idioma y del país.

### 7. Hablar con alguien que usa otro idioma

- Ejemplo real:
  [traducción en directo de Google Translate](https://support.google.com/translate/answer/6142474).
- Voz: ambos.
- Por qué ayuda: escucha a cada persona y reproduce la traducción en voz alta,
  así se conversa por turnos sin escribir.

## Ideas para los proyectos del curso

Los dos primeros ya los programé después, en el módulo 9. El tercero sigue
siendo una idea.

### 8. Bot del clima

- Proyecto: `M9-bot-clima/`, comando `!weather <ciudad>`.
- Voz: síntesis.
- Idea: que el pronóstico se escuche con `pyttsx3` a la vez que llega el
  mensaje, útil para quien no ve bien o está haciendo otra cosa.

### 9. Juego "Habla Correcto"

- Proyecto: `M7-juego-pronunciacion/`.
- Voz: ambos. El juego reconoce lo que dice el jugador con
  `SpeechRecognition` y responde con `pyttsx3`.
- Idea: pronunciar la palabra correcta en inglés después de cada intento,
  para escuchar cómo suena y no quedarse solo con el error.

### 10. EstudiaConmigo

- Proyecto: idea de app de la tarea de Agile (`M8-agile/`), que convierte
  apuntes en resúmenes y cuestionarios.
- Voz: ambos.
- Idea: leer el resumen en voz alta para repasar en el bus y responder el
  cuestionario hablando.

## Límites y riesgos

- Ruido y acentos: con ruido de fondo, varias personas hablando o una
  pronunciación poco común, el reconocimiento se equivoca. Conviene mostrar lo
  que se entendió y dejar siempre otra forma de hacerlo (teclado, botones).
- Privacidad: el micrófono puede captar conversaciones ajenas y muchos
  servicios procesan el audio en internet. "Habla Correcto", por ejemplo, usa
  `recognize_google`, que envía la grabación a Google. Los datos sensibles no
  se deberían decir en voz alta.
- Suplantación de voz: la [FTC advierte](https://consumer.ftc.gov/consumer-alerts/2023/03/scammers-use-ai-enhance-their-family-emergency-schemes)
  que con un audio corto se puede clonar la voz de un familiar para pedir
  dinero. Hay que colgar y llamarle a un número que ya se conozca.
- La voz sintética puede pronunciar mal nombres o palabras de otro idioma.

## Fuentes

- [NV Access: About NVDA](https://www.nvaccess.org/about-nvda/)
- [OMS: Blindness and vision impairment](https://www.who.int/news-room/fact-sheets/detail/blindness-and-visual-impairment)
- [Seeing AI](https://www.seeingai.com/)
- [Microsoft: Get started with voice access](https://support.microsoft.com/en-us/topic/get-started-with-voice-access-bd2aa2dc-46c2-486c-93ae-3d75f7d053a4)
- [Apple: Use Voice Control on iPhone](https://support.apple.com/guide/iphone/use-voice-control-iph2c21a3c88/ios)
- [W3C WAI: Speech Recognition](https://www.w3.org/WAI/perspective-videos/voice/)
- [AssistiveWare: Proloquo2Go](https://www.assistiveware.com/products/proloquo2go)
- [Google Maps: Gemini while navigating](https://support.google.com/maps/answer/6041199)
- [Amazon: Use Timers with Alexa](https://www.amazon.com/gp/help/customer/display.html?nodeId=GVM2K9GDQKVHBLR4)
- [Google Translate: live translate](https://support.google.com/translate/answer/6142474)
- [FTC: AI and family emergency schemes](https://consumer.ftc.gov/consumer-alerts/2023/03/scammers-use-ai-enhance-their-family-emergency-schemes)
