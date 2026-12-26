# Primer programa de síntesis de voz

`sintesis-de-voz.py` es el programa que hice en clase (M9L1) con `pyttsx3`: lee
en voz alta lo que se escribe y tiene comandos para ver las voces y cambiar la
voz, la velocidad y el volumen.

```
pip install pyttsx3
python sintesis-de-voz.py
```

Comandos: `voces`, `voz 0`, `rate 180`, `volume 0.8` y `salir`.

En Windows, con `pyttsx3` 2.99, al principio solo se oía la primera frase porque
se reutilizaba el mismo motor. Ahora se crea uno por frase. La aplicación
completa que salió de este programa está en
[M9-sintesis-voz](../M9-sintesis-voz/).
