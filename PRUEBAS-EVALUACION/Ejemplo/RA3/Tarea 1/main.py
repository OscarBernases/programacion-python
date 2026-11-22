from batalla import enemigo, jugador


print("=== BATALLA DE MAGIA ===")

nombre_jugador = input("Nombre del jugador: ")

conocimiento_jugador = int(input("Conocimiento (1-10): "))
while conocimiento_jugador < 1 or conocimiento_jugador > 10:
    print("Error: el conocimiento debe estar entre 1 y 10.")
    conocimiento_jugador = int(input("Conocimiento (1-10): "))

energia_jugador = int(input("Energía inicial (1-5): "))
while energia_jugador < 1 or energia_jugador > 5:
    print("Error: la energía inicial debe estar entre 1 y 5.")
    energia_jugador = int(input("Energía inicial (1-5): "))

nombre_enemigo, conocimiento_enemigo, energia_enemigo = (enemigo.generar_enemigo())

for ronda in range(1, 4):
    print(f"\n--- Ronda {ronda} ---")
    jugador.mostrar_jugador(nombre_jugador, conocimiento_jugador, energia_jugador)
    enemigo.mostrar_enemigo(nombre_enemigo, conocimiento_enemigo, energia_enemigo)

    magia_jugador = jugador.ataque_jugador(conocimiento_jugador, energia_jugador)
    magia_enemigo = enemigo.ataque_enemigo(conocimiento_enemigo, energia_enemigo)

    print(f"Magia de {nombre_jugador}: {magia_jugador}")
    print(f"Magia de {nombre_enemigo}: {magia_enemigo}")

    if magia_jugador < magia_enemigo:
      energia_jugador -= 1
      print(f"{nombre_jugador} pierde 1 punto de energía.")
    elif magia_enemigo < magia_jugador:
      energia_enemigo -= 1
      print(f"{nombre_enemigo} pierde 1 punto de energía.")
    else:
      print("Empate en esta ronda.")

print("\n=== RESULTADO FINAL ===")

if energia_jugador > energia_enemigo:
    print(f"Gana {nombre_jugador}.")
elif energia_enemigo > energia_jugador:
    print(f"Gana {nombre_enemigo}.")
else:
    print("Empate.")