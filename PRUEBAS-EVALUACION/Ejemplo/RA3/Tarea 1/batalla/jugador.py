import random


def ataque_jugador(conocimiento, energia):
  """Calcula y devuelve el nivel de magia del jugador."""
  multiplicador = random.randint(1, 3)
  return (conocimiento * energia) * multiplicador


def mostrar_jugador(nombre, conocimiento, energia):
  """Muestra en pantalla los valores actuales del jugador."""
  print(f"[Jugador: {nombre}] Conocimiento: {conocimiento} | Energía: {energia}")