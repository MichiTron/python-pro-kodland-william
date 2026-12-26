"""M6-vision 115676 - Verificador de fotos para un concurso de gatos.
Solo se aceptan fotos reales; las generadas por IA se rechazan.
Modelo de Teachable Machine con 2 clases: "Real" e "IA"."""
import os

import numpy as np
from PIL import Image, ImageOps

CLASES = {"Real", "IA"}
_modelos = {}  # caché por ruta para no recargar el modelo en cada foto


def cargar(model_path, labels_path):
    """Devuelve (modelo, clases). Falla si falta algo o no son Real e IA."""
    for ruta in (model_path, labels_path):
        if not os.path.isfile(ruta):
            raise FileNotFoundError(f"No existe el archivo: {ruta}")

    # Cada línea es "0 Real"; también se acepta solo "Real"
    with open(labels_path, "r", encoding="utf-8") as f:
        clases = [linea.split()[-1] for linea in f if linea.strip()]
    if len(clases) != 2 or set(clases) != CLASES:
        raise ValueError(f"{labels_path} debe tener las clases Real e IA")

    if model_path not in _modelos:
        # TensorFlow 2.16+ necesita tf_keras para abrir los .h5 de
        # Teachable Machine. El import va aquí porque TensorFlow es pesado.
        try:
            from tf_keras.models import load_model
        except ImportError:
            from keras.models import load_model

        _modelos[model_path] = load_model(model_path, compile=False)
    return _modelos[model_path], clases


def get_class(image_path, model_path, labels_path):
    """Devuelve (clase, probabilidad) de la foto."""
    if not os.path.isfile(image_path):
        raise FileNotFoundError(f"No existe el archivo: {image_path}")
    modelo, clases = cargar(model_path, labels_path)

    image = Image.open(image_path)
    # De una animación solo se miraría el primer cuadro: no se acepta
    if getattr(image, "n_frames", 1) > 1:
        raise ValueError("la imagen es animada; envía una foto fija")
    # La foto se gira según sus datos EXIF y lo transparente se ve blanco
    image = ImageOps.exif_transpose(image).convert("RGBA")
    fondo = Image.new("RGBA", image.size, "white")
    image = Image.alpha_composite(fondo, image).convert("RGB")

    image = ImageOps.fit(image, (224, 224), Image.Resampling.LANCZOS)
    data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)
    data[0] = (np.asarray(image).astype(np.float32) / 127.5) - 1

    prediction = modelo.predict(data)
    if len(prediction[0]) != len(clases):
        raise ValueError("El modelo no tiene dos clases (Real e IA)")
    index = int(np.argmax(prediction))
    return clases[index], float(prediction[0][index])


def verificar_foto(image_path, model_path="keras_model.h5",
                   labels_path="labels.txt"):
    """Mensaje para el participante según la clase detectada."""
    try:
        clase, prob = get_class(image_path, model_path, labels_path)
    except FileNotFoundError as error:
        return f"Error: {error}"
    except Exception as error:  # imagen corrupta o modelo inválido
        return f"Error al procesar la foto: {error}"

    if clase == "Real":
        return f"Foto ACEPTADA: parece una fotografía real ({prob:.1%})."
    return (f"Foto RECHAZADA: parece generada por IA ({prob:.1%}). "
            "El concurso solo admite fotos reales.")


if __name__ == "__main__":
    import sys

    foto = sys.argv[1] if len(sys.argv) > 1 else "gato.jpg"
    print(verificar_foto(foto, "modelo_gatos/keras_model.h5",
                         "modelo_gatos/labels.txt"))
