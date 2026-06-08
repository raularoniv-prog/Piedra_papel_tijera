
import random

movimientos = ["piedra", "papel", "tijera"]



puntos_usuario = 0
puntos_ia = 0

while puntos_usuario < 3 and puntos_ia < 3:

    movimientos_ia = random.choice(movimientos)
    movimiento_usuario = input("Elige tu movimiento: (PIEDRA,PAPEL,TIJERA): ")
     

    if movimiento_usuario.lower() not in movimientos :
        print("El movimiento no esta permitido")
        quit()

    print(f"HAS SACADO: {movimiento_usuario}")
    print(f"EL ORDENADOR HA SACADO:  {movimientos_ia}")


    if movimiento_usuario.lower() == "piedra":
       if movimientos_ia == "piedra":
             print("ENPATE")
       elif movimientos_ia == "papel":
              print("PERDISTE")
              puntos_ia += 1
       elif movimientos_ia == "tijera":
              print("GANASTE")
              puntos_usuario += 1

    elif movimiento_usuario.lower() == "papel":
       if movimientos_ia == "piedra":
             print("GANASTE")
             puntos_usuario += 1
       elif movimientos_ia == "papel":
             print("ENPATE")

       elif movimientos_ia == "tijera":
             print("PERDISTE")
             puntos_ia += 1

    elif movimiento_usuario.lower() == "tijera":
       if movimientos_ia == "piedra":
             print("PERDISTE")
             puntos_ia += 1
             
       elif movimientos_ia == "papel":
             print("GANASTE")
             puntos_usuario += 1
       elif movimientos_ia == "tijera":
             print("ENPATE")

if puntos_usuario > puntos_ia:
    print(f"HAS GANADO LA PARTIDA A LA IA CON UN PUNTAJE DE RESULTADO: {puntos_usuario} - {puntos_ia}")
else:
    print(f"HAS PERDIDO LA PARTIDA CONTRA LA IA CON UN PUNTAJE DE RESULTADO: {puntos_usuario} - {puntos_ia}")
