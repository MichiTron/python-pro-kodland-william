import random

# Caracteres que pueden componer la contraseña
caracteres = ("+-/*!&$#?=@abcdefghijklmnopqrstuvwxyz"
              "ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890")

entrada = input("Introduce la longitud de la contraseña: ")
if not entrada.isdecimal() or int(entrada) == 0:
    raise SystemExit("La longitud debe ser un número entero positivo.")
longitud = int(entrada)
contrasena = ""

for i in range(longitud):
    contrasena += random.choice(caracteres)

print(contrasena)
