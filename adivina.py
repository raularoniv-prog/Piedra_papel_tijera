
import random

MINIMO = 1
dificultad = input(" Elige la dificultad:(F,M,D) ")

if dificultad == "F":
    maximo = 10
elif dificultad == "M":
    maximo = 50
elif dificultad == "D":
    maximo = 100
elif dificultad not in "FMD":
    print("ERROR, NO SE ENCONTRO LA DIFICULTAD")
    maximo = 10



numero_azar = random.randint(MINIMO, maximo)
intentos = 0

while True:
    intento_usuario = int(input(f"Introduce un numero [{MINIMO}-{maximo}]: "))
    intentos += 1
    if intento_usuario > numero_azar:
        print("Te has pasado ! El numero es mas pequeño que: " + str
              (intento_usuario))
    elif intento_usuario < numero_azar:
        print("Te has quedado corto ! El numero es mas grande que: " + str
              (intento_usuario))
    else:
        
        break
print("Has acertado! El numero era: " + str(numero_azar))
print(f"Has necesitado {intentos} intentos para acertar el numero")
