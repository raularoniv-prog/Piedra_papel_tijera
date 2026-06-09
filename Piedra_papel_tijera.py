
import random

movimientos = ["piedra", "papel", "tijera"]

puntos_usuario = 0
puntos_ia = 0

while puntos_usuario < 3 and puntos_ia < 3:
      movimientos_ia = random.choice(movimientos)
      movimiento_usuario = input("Elige tu movimiento: (PIEDRA,PAPEL,TIJERA): ")
      movimiento_usuario = movimiento_usuario.strip().lower()

      if movimiento_usuario not in movimientos:
            print("El movimiento no esta permitido. Usa piedra, papel o tijera.")
            raise SystemExit

      print(f"HAS SACADO: {movimiento_usuario}")
      print(f"EL ORDENADOR HA SACADO:  {movimientos_ia}")

      if movimiento_usuario == "piedra":
            if movimientos_ia == "piedra":
                  print("EMPATE")
            elif movimientos_ia == "papel":
                  print("PERDISTE")
                  puntos_ia += 1
            elif movimientos_ia == "tijera":
                  print("GANASTE")
                  puntos_usuario += 1

      elif movimiento_usuario == "papel":
            if movimientos_ia == "piedra":
                  print("GANASTE")
                  puntos_usuario += 1
            elif movimientos_ia == "papel":
                  print("EMPATE")
            elif movimientos_ia == "tijera":
                  print("PERDISTE")
                  puntos_ia += 1

      elif movimiento_usuario == "tijera":
            if movimientos_ia == "piedra":
                  print("PERDISTE")
                  puntos_ia += 1
            elif movimientos_ia == "papel":
                  print("GANASTE")
                  puntos_usuario += 1
            elif movimientos_ia == "tijera":
                  print("EMPATE")

if puntos_usuario > puntos_ia:
      print(f"HAS GANADO LA PARTIDA A LA IA CON UN PUNTAJE DE RESULTADO: {puntos_usuario} - {puntos_ia}")
else:
      print(f"HAS PERDIDO LA PARTIDA CONTRA LA IA CON UN PUNTAJE DE RESULTADO: {puntos_usuario} - {puntos_ia}")

