# Despliegue en PythonAnywhere

Publica el diario en `https://TU_USUARIO.pythonanywhere.com`. En todo lo que
sigue, el único cambio es `TU_USUARIO` por tu nombre de usuario.

## 1. Cuenta

Crea una cuenta gratuita (plan "Beginner") en https://www.pythonanywhere.com

## 2. Código, dependencias y datos

En la pestaña **Consoles** abre una consola **Bash** y ejecuta:

```bash
git clone https://github.com/MichiTron/python-pro-kodland-william.git
cd ~/python-pro-kodland-william/M4-diario
pip3.13 install --user -r requirements.txt
python3.13 -c "import secrets; print(secrets.token_hex(32))" > ~/secret_key.txt
python3.13 seed_entrada.py
```

El último comando pide el correo y la contraseña con los que entrarás al diario
(la contraseña no se ve al escribirla) y crea las entradas. Repetirlo no las
duplica; si repites el correo, solo cambia la contraseña.

## 3. Aplicación web

1. Pestaña **Web**, botón **Add a new web app**.
2. Elige **Manual configuration** y **Python 3.13**.
3. En la sección **Code**, abre el enlace del archivo WSGI, borra su contenido,
   pega lo siguiente y guarda:

```python
import os
import sys

USUARIO = 'TU_USUARIO'

sys.path.insert(0, f'/home/{USUARIO}/python-pro-kodland-william/M4-diario')

# La clave vive fuera del repositorio, en un archivo de tu cuenta
with open(f'/home/{USUARIO}/secret_key.txt') as archivo:
    os.environ['SECRET_KEY'] = archivo.read().strip()

# PythonAnywhere busca una variable llamada "application"
from main import app as application  # noqa: E402
```

4. Vuelve a la pestaña **Web**, pulsa **Reload** y abre
   `https://TU_USUARIO.pythonanywhere.com`

La base de datos se crea sola en `M4-diario/instance/diary.db`.

## Si algo falla

- Revisa el **Error log** de la pestaña Web.
- Si no aparece Python 3.13, en **Account**, pestaña **System Image**, cambia a
  la imagen más reciente.
- Para actualizar el código:
  `cd ~/python-pro-kodland-william && git pull`, y luego **Reload**.
- La cuenta gratuita desactiva la web pasado un tiempo: la pestaña **Web**
  muestra la fecha y el botón para prolongarla.
