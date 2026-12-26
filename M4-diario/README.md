# M4 - El diario del programador

Aplicación Flask + SQLAlchemy (SQLite) con registro, inicio de sesión y
entradas por usuario.

Tareas que resuelve:

- 155771 Conectar la base de datos al sitio web (Tarea #2)
- 115631 Autorización de usuarios (`autorizacion_solucion.py` es solo la
  función de login que se pega en el editor de la tarea)
- 115632 Personalizar el diario (nueva paleta en `static/css/style.css`)
- 115626 Primera entrada del diario (`seed_entrada.py`)
- 115638 Entradas "Errores" y "Público objetivo" (`seed_entrada.py`)
- Despliegue: ver `wsgi_pythonanywhere.md`

## Ejecutar

```
pip install -r requirements.txt
python seed_entrada.py
python main.py
```

`seed_entrada.py` es opcional: pide un correo y una contraseña, crea ese
usuario y carga las entradas. Después abre http://127.0.0.1:5000

La base de datos `instance/diary.db` se crea sola al arrancar y no se sube a
Git. Las contraseñas se guardan como hash. Si tienes una base de datos de una
versión anterior, sus contraseñas en texto plano ya no sirven: vuelve a
ejecutar `seed_entrada.py` con tu correo para asignar una nueva.

## Probar

```
python pruebas.py
```

Salida: `Todas las pruebas pasaron`
