"""Genera EstudiaConmigo.pptx y guion.md (actividad 133672).

Uso: python crear_presentacion.py
"""

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

PAPEL = RGBColor(0xFB, 0xF9, 0xF3)
TINTA = RGBColor(0x1D, 0x2A, 0x4D)
RENGLON = RGBColor(0xD9, 0xE4, 0xF0)
MARGEN = RGBColor(0xD6, 0x45, 0x45)
AMARILLO = RGBColor(0xFF, 0xE4, 0x5C)
VERDE = RGBColor(0xC9, 0xEB, 0xB4)
ROSA = RGBColor(0xFF, 0xD0, 0xD6)
CELESTE = RGBColor(0xC8, 0xE4, 0xFA)
BLANCO = RGBColor(0xFF, 0xFF, 0xFF)
GRIS = RGBColor(0x55, 0x5E, 0x75)

LETRA_TITULO = "Segoe Print"
LETRA_TEXTO = "Calibri"
PALABRAS_POR_MINUTO = 130

# Reparto del millón en dólares: (concepto, monto, color)
PRESUPUESTO = [
    ("Equipo: 7 personas, 12 meses", 504_000, AMARILLO),
    ("Servidores y servicios de IA", 150_000, CELESTE),
    ("Lanzamiento y difusión", 136_000, ROSA),
    ("Reserva para imprevistos", 100_000, VERDE),
    ("Pilotos en colegios", 60_000, CELESTE),
    ("Privacidad y asesoría legal", 50_000, ROSA),
]


def caja(hoja, x, y, ancho, alto, relleno, borde=None):
    """Dibuja un rectángulo (medidas en pulgadas)."""
    forma = hoja.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(x), Inches(y),
        Inches(ancho), Inches(alto))
    forma.fill.solid()
    forma.fill.fore_color.rgb = relleno
    if borde:
        forma.line.color.rgb = borde
        forma.line.width = Pt(1.25)
    else:
        forma.line.fill.background()
    forma.shadow.inherit = False
    return forma


def linea(hoja, x1, y1, x2, y2, color, grosor):
    trazo = hoja.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1),
        Inches(x2), Inches(y2))
    trazo.line.color.rgb = color
    trazo.line.width = Pt(grosor)
    trazo.shadow.inherit = False


def resaltar(tramo, color):
    """Aplica el resaltador de PowerPoint, que python-pptx no expone."""
    propiedades = tramo.font._rPr
    marca = propiedades.makeelement(qn("a:highlight"), {})
    tono = marca.makeelement(qn("a:srgbClr"), {"val": str(color)})
    marca.append(tono)
    # El resaltador va después del color y antes del tipo de letra.
    letra = propiedades.find(qn("a:latin"))
    letra.addprevious(marca)


def texto(hoja, x, y, ancho, alto, contenido, tam=20, color=TINTA,
          letra=LETRA_TEXTO, negrita=False, centro=False, medio=False,
          marcado=None):
    """Escribe texto. La parte igual a `marcado` queda resaltada."""
    cuadro = hoja.shapes.add_textbox(
        Inches(x), Inches(y), Inches(ancho), Inches(alto))
    marco = cuadro.text_frame
    marco.word_wrap = True
    marco.margin_left = marco.margin_right = Inches(0.05)
    marco.margin_top = marco.margin_bottom = 0
    if medio:
        marco.vertical_anchor = MSO_ANCHOR.MIDDLE
    for numero, renglon in enumerate(contenido.split("\n")):
        parrafo = marco.paragraphs[0] if numero == 0 else \
            marco.add_paragraph()
        if centro:
            parrafo.alignment = PP_ALIGN.CENTER
        partes = [renglon]
        if marcado and marcado in renglon:
            antes, despues = renglon.split(marcado, 1)
            partes = [antes, marcado, despues]
        for parte in filter(None, partes):
            tramo = parrafo.add_run()
            tramo.text = parte
            tramo.font.size = Pt(tam)
            tramo.font.bold = negrita
            tramo.font.color.rgb = color
            tramo.font.name = letra
            if parte == marcado:
                resaltar(tramo, AMARILLO)


def hoja_de_cuaderno(presentacion, titulo=None, marcado=None):
    """Crea una diapositiva con renglones, margen rojo y título."""
    hoja = presentacion.slides.add_slide(presentacion.slide_layouts[6])
    fondo = hoja.background.fill
    fondo.solid()
    fondo.fore_color.rgb = PAPEL
    for paso in range(13):
        y = 1.55 + paso * 0.47
        linea(hoja, 0, y, 13.333, y, RENGLON, 0.75)
    linea(hoja, 0.78, 0, 0.78, 7.5, MARGEN, 1.5)
    for y in (1.0, 3.6, 6.2):
        agujero = hoja.shapes.add_shape(
            MSO_SHAPE.OVAL, Inches(0.22), Inches(y),
            Inches(0.32), Inches(0.32))
        agujero.fill.solid()
        agujero.fill.fore_color.rgb = RENGLON
        agujero.line.fill.background()
        agujero.shadow.inherit = False
    if titulo:
        texto(hoja, 1.05, 0.35, 11.8, 0.9, titulo, 32, letra=LETRA_TITULO,
              negrita=True, marcado=marcado)
    return hoja


def ficha(hoja, x, y, ancho, alto, color):
    """Ficha de estudio: tarjeta blanca con franja de color arriba."""
    caja(hoja, x, y, ancho, alto, BLANCO, RENGLON)
    caja(hoja, x, y, ancho, 0.14, color)


def portada(p):
    hoja = hoja_de_cuaderno(p)
    texto(hoja, 1.15, 1.35, 8, 1.2, "EstudiaConmigo", 60,
          letra=LETRA_TITULO, negrita=True, marcado="Conmigo")
    texto(hoja, 1.2, 3.0, 6.6, 1.5,
          "De la foto del cuaderno\nal repaso listo", 34)
    texto(hoja, 1.2, 5.9, 8, 0.5,
          "La aplicación que propongo  |  William Rueda", 20, GRIS)
    ficha(hoja, 8.75, 1.9, 3.5, 2.2, ROSA)
    texto(hoja, 8.9, 2.4, 3.2, 1.4, "¿Qué es la\nfotosíntesis?", 26,
          letra=LETRA_TITULO, centro=True, medio=True)
    ficha(hoja, 9.35, 4.35, 3.5, 1.8, VERDE)
    texto(hoja, 9.5, 4.8, 3.2, 1.1, "Examen: viernes\nrepasar hoy", 24,
          letra=LETRA_TITULO, centro=True, medio=True)


def idea(p):
    hoja = hoja_de_cuaderno(
        p, "Apuntes hay muchos; tiempo para repasarlos, poco",
        "tiempo para repasarlos")
    texto(hoja, 1.15, 1.75, 11, 0.5,
          "Por qué elijo esta idea: ataca un problema de cada semana "
          "en el colegio.", 24)
    pasos = [("Resumen", "lo esencial\ndel apunte", AMARILLO),
             ("Tarjetas", "para repasar\nen ratos libres", VERDE),
             ("Cuestionario", "para saber si\nde verdad entendí", ROSA),
             ("Plan de estudio", "según la fecha\ndel examen", CELESTE)]
    for i, (nombre, detalle, color) in enumerate(pasos):
        x = 1.15 + i * 2.95
        ficha(hoja, x, 2.85, 2.7, 2.5, color)
        texto(hoja, x, 3.3, 2.7, 0.6, nombre, 24, letra=LETRA_TITULO,
              negrita=True, centro=True)
        texto(hoja, x, 4.2, 2.7, 0.9, detalle, 22, centro=True)
    texto(hoja, 1.15, 5.95, 11, 0.5,
          "Entra una foto o un audio de clase; salen estas cuatro ayudas.",
          22, GRIS)


def equipo(p):
    hoja = hoja_de_cuaderno(p, "Siete personas, cada una con un encargo",
                            "Siete personas")
    roles = [("Product Owner", "escucha a profesores y estudiantes", ROSA),
             ("Scrum Master", "quita bloqueos", ROSA),
             ("Backend Flask", "fotos, datos y rutas", AMARILLO),
             ("Backend de lenguaje", "resúmenes y preguntas", AMARILLO),
             ("Visión por ordenador", "lee la letra a mano", CELESTE),
             ("Frontend y móvil", "pantallas en el celular", CELESTE),
             ("Diseñador UX", "que se use sin explicación", VERDE)]
    for i, (rol, encargo, color) in enumerate(roles):
        fila, columna = divmod(i, 4)
        # La segunda fila tiene tres fichas y queda centrada.
        x = 1.1 + columna * 2.98 + fila * 1.49
        y = 1.85 + fila * 2.55
        ficha(hoja, x, y, 2.78, 2.15, color)
        texto(hoja, x + 0.1, y + 0.4, 2.58, 0.75, rol, 22,
              negrita=True, centro=True, medio=True)
        texto(hoja, x + 0.15, y + 1.2, 2.48, 0.75, encargo, 20, GRIS,
              centro=True)


def primero(p):
    hoja = hoja_de_cuaderno(
        p, "Primero: de una foto a resumen y preguntas",
        "Primero")
    pasos = ["Subo la foto\ndel apunte", "La app lee\nel texto",
             "Genera un\nresumen", "Me hace\n5 preguntas"]
    for i, paso in enumerate(pasos):
        x = 1.15 + i * 3.0
        ficha(hoja, x, 2.05, 2.4, 2.0, AMARILLO)
        texto(hoja, x, 2.3, 2.4, 1.6, paso, 24, negrita=True,
              centro=True, medio=True)
        if i < 3:
            flecha = hoja.shapes.add_shape(
                MSO_SHAPE.RIGHT_ARROW, Inches(x + 2.48), Inches(2.86),
                Inches(0.45), Inches(0.38))
            flecha.fill.solid()
            flecha.fill.fore_color.rgb = TINTA
            flecha.line.fill.background()
            flecha.shadow.inherit = False
    texto(hoja, 1.15, 4.7, 11, 0.6, "Después, en este orden:", 26,
          letra=LETRA_TITULO)
    for i, (extra, color) in enumerate([
            ("Tarjetas de repaso", VERDE),
            ("Plan según los exámenes", CELESTE),
            ("Apuntes en audio", ROSA)]):
        x = 1.15 + i * 3.95
        caja(hoja, x, 5.55, 3.55, 0.8, color)
        texto(hoja, x, 5.55, 3.55, 0.8, f"{i + 1}. {extra}", 22,
              centro=True, medio=True)


def plazos(p):
    hoja = hoja_de_cuaderno(p, "Un año de trabajo, en cuatro tramos",
                            "cuatro tramos")
    tramos = [("Meses 1 a 3", "Foto, texto,\nresumen y\npreguntas", AMARILLO),
              ("Meses 4 a 6", "Tarjetas, plan\nde estudio\ny audio", VERDE),
              ("Meses 7 a 9", "Piloto en\ncolegios y\narreglos", CELESTE),
              ("Meses 10 a 12", "Lanzamiento\nal público", ROSA)]
    for i, (meses, trabajo, color) in enumerate(tramos):
        x = 1.15 + i * 2.95
        caja(hoja, x, 1.75, 2.85, 0.7, color)
        texto(hoja, x, 1.75, 2.85, 0.7, meses, 22, negrita=True,
              centro=True, medio=True)
        texto(hoja, x, 2.75, 2.85, 1.5, trabajo, 24, centro=True)
    ficha(hoja, 1.15, 4.65, 11.7, 2.15, TINTA)
    texto(hoja, 1.45, 4.95, 11, 0.5, "Herramientas", 24,
          letra=LETRA_TITULO, negrita=True)
    texto(hoja, 1.45, 5.6, 11.2, 1.0,
          "Python, Flask, Jinja, HTML y CSS, base de datos, requests hacia "
          "servicios de IA\n(lectura de texto y lenguaje), reconocimiento de "
          "voz, flake8, Git y GitHub.", 21)


def sprint(p):
    hoja = hoja_de_cuaderno(p, "El primer sprint dura dos semanas",
                            "dos semanas")
    dias = ["Lun", "Mar", "Mié", "Jue", "Vie"]
    semanas = [["Planning y\npantallas", "Subir\nla foto",
                "Leer el\ntexto", "Corregir\nel texto",
                "Probar con\n10 fotos"],
               ["Resumen", "5 preguntas", "Errores y\ncelular",
                "Pruebas con\nestudiantes", "Review y\nretro"]]
    for c, dia in enumerate(dias):
        texto(hoja, 2.75 + c * 2.04, 1.55, 1.94, 0.45, dia, 22,
              negrita=True, centro=True)
    for f, semana in enumerate(semanas):
        y = 2.15 + f * 1.7
        texto(hoja, 0.95, y, 1.7, 1.5, f"Semana {f + 1}", 22,
              letra=LETRA_TITULO, negrita=True, medio=True)
        for c, tarea in enumerate(semana):
            x = 2.75 + c * 2.04
            ficha(hoja, x, y, 1.94, 1.5, AMARILLO if f == 0 else VERDE)
            texto(hoja, x, y + 0.14, 1.94, 1.36, tarea, 20,
                  centro=True, medio=True)
    texto(hoja, 1.15, 5.85, 11.5, 0.9,
          "Resultado: una foto de apuntes entrega un resumen y 5 preguntas.",
          26, negrita=True, marcado="un resumen y 5 preguntas")


def presupuesto(p):
    hoja = hoja_de_cuaderno(
        p, "El millón paga un año y guarda una reserva",
        "guarda una reserva")
    for i, (concepto, monto, color) in enumerate(PRESUPUESTO):
        y = 1.65 + i * 0.73
        texto(hoja, 1.05, y, 4.5, 0.55, concepto, 22, medio=True)
        ancho = 5.0 * monto / PRESUPUESTO[0][1]
        caja(hoja, 5.7, y + 0.04, ancho, 0.47, color, TINTA)
        cifra = f"{monto:,}".replace(",", " ")
        texto(hoja, 5.8 + ancho, y, 1.5, 0.55, cifra, 22,
              negrita=True, medio=True)
    texto(hoja, 1.05, 6.2, 11.8, 0.9,
          "Total: USD 1 000 000. Supuesto: cada persona cuesta en promedio "
          "USD 6 000 al mes\n(504 000 = 7 personas x 12 meses x 6 000). "
          "Son estimaciones mías.", 20, GRIS)


# Cada diapositiva con lo que se dice al exponerla.
DIAPOSITIVAS = [
    (portada,
     "Hola, soy William. Si Google me diera un millón de dólares para "
     "crear cualquier aplicación, haría EstudiaConmigo: una app para "
     "estudiantes de colegio que convierte los apuntes de clase en "
     "material de repaso. En menos de cinco minutos cuento por qué, con "
     "quién, qué va primero y cómo se gastaría el dinero."),
    (idea,
     "Elijo esta idea porque conozco el problema: tomamos apuntes toda la "
     "semana y muchas veces los abrimos la noche antes del examen. Con "
     "la app tomas una foto del cuaderno o grabas un audio y recibes un "
     "resumen, tarjetas para repasar y un cuestionario. Además arma un "
     "plan de estudio con las fechas de los exámenes, para repartir el "
     "trabajo en varios días."),
    (equipo,
     "Para construirla necesito siete personas. El Product Owner habla con "
     "profesores y estudiantes y decide qué va primero. El Scrum Master "
     "organiza las reuniones y quita los bloqueos. Hay dos "
     "desarrolladores de Python: uno hace el servidor con Flask y otro "
     "genera los resúmenes y las preguntas. Una persona experta en visión "
     "por ordenador se encarga de leer la letra a mano. Otra construye las "
     "pantallas para el celular, y el diseñador UX cuida que cualquiera la "
     "use sin instrucciones."),
    (primero,
     "No todo se hace al mismo tiempo. Primero va lo esencial: subir una "
     "foto, leer su texto, resumirlo y hacer cinco preguntas. Si eso no "
     "funciona bien, lo demás no sirve. Cuando funcione, agrego las "
     "tarjetas de repaso, después el plan según los exámenes y al final "
     "los apuntes en audio, que necesitan reconocimiento de voz."),
    (plazos,
     "El proyecto dura un año. En los primeros tres meses sale la función "
     "principal. Del cuarto al sexto llegan las tarjetas, el plan y el "
     "audio. Del séptimo al noveno la prueban algunos colegios y "
     "corregimos lo que falle. En el último trimestre se lanza al público. "
     "Las herramientas parten de lo que he aprendido: Python, Flask, "
     "HTML, una base de datos y GitHub, conectados con servicios de "
     "inteligencia artificial."),
    (sprint,
     "Trabajamos en sprints de dos semanas. En la primera diseñamos las "
     "pantallas, subimos la foto, leemos el texto, dejamos corregirlo y "
     "lo probamos con diez fotos. En la segunda hacemos el resumen y las "
     "preguntas, tratamos los errores, la probamos con estudiantes y "
     "cerramos con review y retrospectiva. Al terminar ya hay algo que se "
     "puede usar y mostrar."),
    (presupuesto,
     "La mitad del millón, un poco más, paga al equipo durante un año. "
     "Después vienen los servidores y la inteligencia artificial, y el "
     "lanzamiento. Aparto cien mil para imprevistos. El resto es para los "
     "pilotos en colegios y para proteger los datos, algo clave porque "
     "muchos usuarios serán menores de edad. Estas cifras son "
     "estimaciones y se revisarían en cada sprint. En resumen: menos "
     "tiempo ordenando apuntes y más tiempo entendiéndolos. Gracias."),
]


def reloj(segundos):
    return f"{int(segundos // 60)}:{int(segundos % 60):02d}"


def crear():
    assert sum(monto for _, monto, _ in PRESUPUESTO) == 1_000_000
    presentacion = Presentation()
    presentacion.slide_width = Inches(13.333)
    presentacion.slide_height = Inches(7.5)
    guion = ["# Guion de la exposición", ""]
    segundos = 0
    for numero, (dibujar, dicho) in enumerate(DIAPOSITIVAS, start=1):
        dibujar(presentacion)
        inicio = segundos
        segundos += len(dicho.split()) * 60 / PALABRAS_POR_MINUTO
        tiempo = f"{reloj(inicio)} a {reloj(segundos)}"
        hoja = presentacion.slides[numero - 1]
        hoja.notes_slide.notes_text_frame.text = f"[{tiempo}] {dicho}"
        guion += [f"## Diapositiva {numero} ({tiempo})", "", dicho, ""]
    palabras = sum(len(dicho.split()) for _, dicho in DIAPOSITIVAS)
    assert segundos < 300, "La exposición pasa de 5 minutos"
    guion.append(f"Total: {palabras} palabras, {reloj(segundos)} a "
                 f"{PALABRAS_POR_MINUTO} palabras por minuto.")
    presentacion.save("EstudiaConmigo.pptx")
    with open("guion.md", "w", encoding="utf-8") as archivo:
        archivo.write("\n".join(guion) + "\n")
    print(f"{len(DIAPOSITIVAS)} diapositivas, {palabras} palabras, "
          f"{reloj(segundos)}")


if __name__ == "__main__":
    crear()
