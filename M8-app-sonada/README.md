# M8 - La aplicación soñada: EstudiaConmigo

App para estudiantes de colegio que convierte los apuntes de clase en resúmenes, tarjetas de repaso,
cuestionarios y un plan de estudio según las fechas de los exámenes.

![Vista general de la presentación](vista-general.png)

| Actividad | Archivo |
|---|---|
| 131592, Una misión secreta (equipo) | [equipo.md](equipo.md) |
| 132070, Otra misión secreta (sprint) | [sprint.md](sprint.md) |
| 133672, La aplicación soñada | [EstudiaConmigo.pptx](EstudiaConmigo.pptx), [EstudiaConmigo.pdf](EstudiaConmigo.pdf) y [guion.md](guion.md) |

## Volver a generar la presentación

```
pip install python-pptx
python crear_presentacion.py
```

Salida:

```
7 diapositivas, 452 palabras, 3:28
```

El script crea `EstudiaConmigo.pptx` (con las notas del orador) y `guion.md`, y falla si el reparto del
presupuesto no suma un millón o si la exposición pasa de 5 minutos. El PDF se exporta desde PowerPoint.
