"""Muestra los puntos de Gryffindor y Slytherin."""

# Los puntos van agrupados por casa para que añadir un alumno o una casa
# no obligue a cambiar el cálculo ni a rellenar con ceros.
PUNTOS_POR_CASA = {
    "Gryffindor": {"Harry": 20, "Hermione": 25, "Ron": 18},
    "Slytherin": {"Draco": 30},
}


def mostrar_puntos_casas():
    for casa, puntos_alumnos in PUNTOS_POR_CASA.items():
        total = sum(puntos_alumnos.values())
        # La coma de print añade un segundo espacio. La salida original
        # lo tenía, así que se mantiene. Sin f-string porque el editor de
        # Kodland no lo admite.
        print("Puntos de " + casa + ": ", total)


mostrar_puntos_casas()
