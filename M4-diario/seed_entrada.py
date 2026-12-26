# Crea tu usuario y las entradas del diario (115626 y 115638).
# Uso: python seed_entrada.py
# Se puede repetir: no duplica entradas. Si el correo ya existe, se actualiza
# su contraseña. El correo y la contraseña se piden al ejecutarlo (o se leen
# de DIARIO_EMAIL y DIARIO_PASSWORD) para no dejarlos en el código.
import os
from getpass import getpass

from werkzeug.security import generate_password_hash

from main import app, db, User, Card

ENTRADAS = [
    {
        'title': 'М4L1. Bases de datos',
        'subtitle': 'Diario personal',
        'text': """3.1. ¿Qué es una base de datos?
Una base de datos es un lugar organizado donde un programa guarda información de forma permanente: usuarios, entradas de un diario, productos, etc. A diferencia de una variable, que desaparece al cerrar el programa, los datos de la base de datos siguen ahí. Se organizan en tablas formadas por columnas (los campos) y filas (cada registro). En el curso usamos SQLite, que guarda todo en un único archivo (diary.db).

3.2. ¿Cómo creamos tablas de base de datos?
Con la biblioteca SQLAlchemy cada tabla se describe como una clase de Python. Cada atributo de la clase es una columna:

class Card(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    subtitle = db.Column(db.String(300), nullable=False)
    text = db.Column(db.Text, nullable=False)

Después se crean las tablas en el archivo con db.create_all() dentro del contexto de la aplicación.

3.3. ¿Qué son las clases?
Una clase es un molde que describe cómo es un objeto: qué datos tiene (atributos) y qué puede hacer (métodos). En el proyecto usamos la clase Card como molde de las tarjetas: cada tarjeta concreta es un objeto, por ejemplo Card(title='Hola', subtitle='...', text='...'). SQLAlchemy convierte la clase en una tabla y cada objeto en una fila.

3.4. ¿Cómo conectamos nuestra BD a HTML?
Flask lee los datos con una consulta, por ejemplo cards = Card.query.order_by(Card.id).all(), y los pasa a la plantilla con render_template('index.html', cards=cards). En el HTML, Jinja recorre la lista con un bucle: {% for el in cards %} ... {{ el.title }} ... {% endfor %}. Para guardar, el formulario envía los datos por POST, se crea un objeto Card y se usa db.session.add(card) y db.session.commit().

3.5. Opinión personal
Me gustó ver que un formulario de una página web termina guardando datos de verdad y que luego aparecen en el sitio. Lo más interesante fue que una clase de Python se convierte en una tabla sin escribir SQL. Lo más difícil fue entender el orden: crear el objeto, añadirlo a la sesión y hacer commit. También me gustó abrir el editor de SQLite y ver los cambios reflejados al instante en el sitio.""",  # noqa: E501
    },
    {
        'title': 'Errores',
        'subtitle': 'Errores encontrados y posibles mejoras',
        'text': """Probé el diario en local: registro, inicio de sesión, crear entradas, abrirlas, direcciones que no existen, entradas de otro usuario, formularios vacíos y código HTML en los campos. También lo miré en tamaño de celular.

Errores que encontré y ya corregí:
1. Se podía registrar dos veces el mismo correo. Ahora aparece un aviso.
2. Se podían crear cuentas vacías y entradas con solo espacios. Ahora se validan los campos en el servidor.
3. Las contraseñas se guardaban en texto plano. Ahora se guarda un hash con werkzeug.security.
4. La secret_key estaba escrita en el código de un repositorio público. Ahora se lee de una variable de entorno.
5. Sin iniciar sesión se abrían /index y /create. Ahora llevan a la página de inicio de sesión.
6. En el celular la página de una entrada se veía diminuta, y las palabras muy largas se salían de las tarjetas.
7. En el inicio de sesión y el registro no se veían los bordes de los campos.
8. La primera línea del texto de cada entrada aparecía con una sangría que yo no había escrito.

Lo que ya funcionaba: nadie puede abrir la entrada de otra persona, un número de entrada que no existe da error 404 y el HTML escrito en los campos se muestra como texto, sin ejecutarse.

Ajustes y mejoras posibles:
- Botón para cerrar sesión.
- Poder editar y borrar entradas.
- Guardar y mostrar la fecha de cada entrada.
- Limitar la longitud del título y del subtítulo en el formulario.
- Proteger los formularios contra envíos desde otras páginas (CSRF).
- Mostrar las entradas por páginas cuando haya muchas.""",  # noqa: E501
    },
    {
        'title': 'Público objetivo',
        'subtitle': 'Para el sitio web del portafolio',
        'text': """Proyecto final del módulo: sitio web de portafolio.

1. ¿A qué grupo de edad interesaría? A personas de entre 18 y 45 años: reclutadores, empresas pequeñas, equipos de desarrollo y otros estudiantes de programación.
2. ¿Cambia el atractivo según el género? No. El contenido es técnico y está pensado para cualquier persona interesada en programación, sin distinción de género.
3. ¿En qué idioma estará? En español, porque el público principal es de Colombia y Latinoamérica. Más adelante se podría añadir una versión en inglés.
4. ¿Qué finalidad tiene? Mostrar mis habilidades en Python y los proyectos que he hecho (bot de Discord, calculadora ecológica, generador de memes, diario del programador, clasificador de imágenes, traductor de voz y juego de pronunciación) y permitir que me contacten.

Ideas de contenido: presentación breve, habilidades, filtro de proyectos por habilidad, enlace al código de cada proyecto en GitHub y formulario de contacto.

Resumen: nuestro producto será atractivo para personas de habla hispana de entre 18 y 45 años que busquen un practicante o un miembro de equipo que realice tareas relacionadas con la programación en Python.""",  # noqa: E501
    },
]

email = os.environ.get('DIARIO_EMAIL') or input('Correo para el diario: ')
email = email.strip().lower()
password = os.environ.get('DIARIO_PASSWORD') or getpass('Contraseña: ')
if not email or not password.strip():
    raise SystemExit('El correo y la contraseña no pueden estar vacíos.')

with app.app_context():
    usuario = User.query.filter_by(email=email).first()
    if usuario is None:
        usuario = User(email=email)
        db.session.add(usuario)
    usuario.password = generate_password_hash(password)

    for datos in ENTRADAS:
        ya_existe = Card.query.filter_by(
            user_email=email, title=datos['title']).first()
        if not ya_existe:
            db.session.add(Card(user_email=email, **datos))
    db.session.commit()
    total = Card.query.filter_by(user_email=email).count()
    print('Usuario:', email, '| entradas:', total)
