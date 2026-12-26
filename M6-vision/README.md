# M6 - Visión por computador

| Tarea | Archivos | Qué hace |
|---|---|---|
| 115670 Implementar la lógica | `detect_bird.py`, `detectar_ave.ipynb` | `detect_bird(image_path, model_path, labels_path)` devuelve (clase, probabilidad) y recomienda comida |
| 115676 (casa) Más inferencia | `gatos_reales_vs_ia.py`, `.ipynb` | Verificador de fotos para un concurso de gatos: solo acepta fotos reales |
| 115696 (casa) Completa tu script | `verificador_concurso.py`, `.ipynb` | Versión para organizadores: procesa carpetas, umbral, informe CSV |
| 115679 Completar un pedido | `safetyai.py`, `safetyai.ipynb` | SafetyAI: usuarios de la carretera con ImageAI (YOLOv3) y recortes en `objetos/` |
| 115694 / 115695 / 115680 / 115672-115675 | `startup/README.md` | Idea de proyecto, pruebas y resumen de progreso |

El modelo de aves ya está en `modelo_aves/` (`keras_model.h5`, `labels.txt`; clases Paloma, Gorrion, Colibri) y `detect_bird.py` lo usa por defecto.
El modelo de gatos (clases `Real` e `IA`) está en `modelo_gatos/`. También se puede probar en línea: https://teachablemachine.withgoogle.com/models/3uDurdIy7/ `yolov3.pt` no se incluye: se descarga (ver `safetyai.ipynb`).

## Cómo ejecutar

- Instalación para los tres primeros scripts: `pip install tensorflow tf_keras pillow numpy`. `tf_keras` hace falta porque
  TensorFlow 2.16 o posterior no abre por sí solo los `.h5` de Teachable Machine.
- SafetyAI: `pip install imageai torch torchvision opencv-python` y descargar `yolov3.pt` (enlace en `safetyai.ipynb`).
- Colab: abrir el cuaderno, subir el modelo y ejecutar las celdas.
- Local: `python detect_bird.py ave.jpg` (ejecutar desde `M6-vision/`), `python gatos_reales_vs_ia.py gato.jpg`,
  `python verificador_concurso.py fotos/ --umbral 0.85`, `python safetyai.py` (lee `carretera.jpg`).
- `gatos_reales_vs_ia.py` y `verificador_concurso.py` necesitan un modelo con las clases `Real` e `IA`
  (`keras_model.h5` y `labels.txt`). En local se leen de `modelo_gatos/` (el verificador admite `--modelo` y
  `--etiquetas`); en los cuadernos se suben a Colab.

## Público objetivo del verificador (115696)

Organizadores de concursos de fotografía, que reciben cientos de fotos y no pueden revisarlas una a una. Necesitan decidir rápido,
dejar constancia de por qué se rechazó una foto y no descalificar a nadie por un error del modelo.

Funciones añadidas respecto a 115676:

- Procesa una carpeta entera (jpg, jpeg, png, webp, bmp, gif).
- Umbral de confianza configurable (`--umbral`): si el modelo no está seguro, la foto queda en REVISAR para decisión humana.
- Informe `informe.csv` con archivo, clase, probabilidad y decisión.
- Resumen final con el total de fotos aceptadas, rechazadas, por revisar y con error.
- Una foto corrupta no detiene el lote. Un modelo ausente o dañado, etiquetas que no sean `Real` e `IA`, un umbral fuera
  de 0 a 1 o un informe que no se puede escribir detienen el proceso con un mensaje, antes de clasificar nada.

## Modelo de gatos: entrenamiento y resultados (115675)

- Herramienta: Google Teachable Machine, con 60 imágenes por clase y otras 15 por clase para la prueba, que el modelo
  no vio al entrenar.
- Fotos reales: iNaturalist (CC0) y Oxford-IIIT Pet (CC BY-SA 4.0). Imágenes de IA: DiffusionDB (CC0), hechas con
  Stable Diffusion. No se incluyen en el repositorio.
- Aciertos según las épocas: 26 de 30 con 20, 27 y 26 de 30 en dos entrenamientos con 50, y 26 de 30 con 100.
- El modelo guardado (50 épocas) acierta 26 de 30: las 15 de IA y 11 de las 15 reales.
- Con el verificador y su umbral de 0.8, de las 15 fotos reales se aceptan 9, quedan 5 para revisar y se rechaza 1.
  Las 15 de IA se rechazan.
- Límite: las imágenes de IA son de 2022, así que no sirve para juzgar generadores más modernos.
