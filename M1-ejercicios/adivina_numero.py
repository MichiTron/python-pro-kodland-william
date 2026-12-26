import random

numero_secreto = random.randint(1, 20)
intentos = 5

for intento in range(1, intentos + 1):
    print("Intento " + str(intento) + ": Adivina el número del 1 al 20: ")
    try:
        numero_usuario = int(input())
    except ValueError:
        # Si se escribe algo que no es un número, se pierde el intento
        # pero el juego no se cierra
        print("Eso no es un número.")
        continue

    if numero_usuario == numero_secreto:
        print("¡Felicidades! Adivinaste el número.")
        break
    elif numero_usuario < numero_secreto:
        print("El número secreto es mayor.")
    else:
        print("El número secreto es menor.")
else:
    # El for terminó sin break: se acabaron los intentos
    print("No quedan más intentos. El número secreto era", numero_secreto)
