import random


def generar_enemigo():
  """Genera aleatoriamente los atributos del enemigo y los devuelve."""
  nombres = ["Hydra", "Kraken", "Minotauro", "Gorgona", "Titán"]
  nombre = random.choice(nombres)
  conocimiento = random.randint(1, 10)
  energia = random.randint(1, 5)
  return nombre, conocimiento, energia


def ataque_enemigo(conocimiento, energia):
  """Calcula y devuelve el nivel de magia del enemigo."""
  multiplicador = random.randint(1, 3)
  return (conocimiento * energia) * multiplicador


def mostrar_enemigo(nombre, conocimiento, energia):
  """Muestra en pantalla los valores actuales del enemigo."""
  print(f"[Enemigo: {nombre}] Conocimiento: {conocimiento} | Energía: {energia}")