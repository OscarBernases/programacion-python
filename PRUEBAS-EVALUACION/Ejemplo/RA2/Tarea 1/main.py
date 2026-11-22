import random

vidasJugador = 3
puntosJugador = 0
nivelJugador = 1
MAX_VIDAS = 3

while vidasJugador > 0:
  
  print(f"\nVidas: {vidasJugador}/{MAX_VIDAS} | Nivel: {nivelJugador} | Puntos: {puntosJugador}")
  ataque = input("Elige un ataque (fuerza, precision, riesgo): ").lower()

  match ataque:
    case "fuerza":
      cartaJugador = random.randrange(5, 10)
      cartaOrdenador = random.randrange(3, 10)
    case "precision":
      cartaJugador = random.randrange(3, 8)
      cartaOrdenador = random.randrange(2, 9)
    case "riesgo":
      cartaJugador = random.randrange(1, 10)
      cartaOrdenador = random.randrange(1, 8)
    case _:
      print("Esta opción no existe. Inténtalo de nuevo.")
      continue

  if cartaJugador > cartaOrdenador:
    print(f"Ha ganado el jugador con una carta de {cartaJugador} a la carta del ordenador de {cartaOrdenador}")
    puntosJugador += 1

    # Cada 3 puntos: sube de nivel y recupera 1 vida (máximo 3)
    if puntosJugador % 3 == 0:
      nivelJugador += 1
      print(f"¡Subes al nivel {nivelJugador}!")
      if vidasJugador < MAX_VIDAS:
        vidasJugador += 1
        print(f"¡Has recuperado 1 vida! Vidas actuales: {vidasJugador}")
      else:
        print("Ya tienes 3 vidas.")

  elif cartaJugador < cartaOrdenador:
    print(f"Ha ganado el ordenador con una carta de {cartaOrdenador} a la carta del jugador de {cartaJugador}")
    vidasJugador -= 1
  else:
    print(f"¡Empate! Ambos sacasteis un {cartaJugador}.")

print("\nEstadísticas finales:")
print(f" - Puntuación final: {puntosJugador}")
print(f" - Nivel alcanzado: {nivelJugador}")