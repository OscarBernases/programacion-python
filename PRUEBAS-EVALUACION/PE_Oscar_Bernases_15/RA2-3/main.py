from exploracion import explorador, isla


def main():

    BONUS = 5
    puntos_jugador = 0

    # DATOS DEL JUGADOR
    nombre_jugador = input("Introduce el nombre de tu jugador: ")

    fuerza_jugador = int(input("Fuerza (1-10): "))
    while fuerza_jugador < 1 or fuerza_jugador > 10:
        print("Error: La fuerza debe estar entre 1 y 10.")
        fuerza_jugador = int(input("Fuerza (1-10): "))

    conocimiento_jugador = int(input("Conocimiento (1-5): "))
    while conocimiento_jugador < 1 or conocimiento_jugador > 5:
        print("Error: el conocimiento debe estar entre 1 y 5.")
        conocimiento_jugador = int(input("Conocimiento (1-5): "))

    # CALCULO ENERGIA Y MOSTRAR EXPLORADOR
    energia_jugador = explorador.calcular_energia(fuerza_jugador, conocimiento_jugador)
    explorador.mostrar_explorador(nombre_jugador, energia_jugador, puntos_jugador)

    energia_inicial = energia_jugador

    # JUEGO
    for jornada in range(1, 5):
        print(f"\n--- Jornada {jornada} ---")
        jugada = isla.generar_evento(energia_jugador)

        if jugada == 1:
            print("¡Has encontrado un tesoro!")
            valor_tesoro = isla.valor_tesoro(energia_jugador)
            print(f"Valor del tesoro: {valor_tesoro} puntos")

            if energia_jugador >= 10:
                valor_total = explorador.calcular_puntos(valor_tesoro, BONUS)
                print(f"Bonificación: {BONUS} puntos")

            else:
                valor_total = explorador.calcular_puntos(valor_tesoro, 0)

            puntos_jugador += valor_total
            print(f"Puntos obtenidos: {valor_total} puntos")
            print(f"Energia: {energia_jugador}")
            print(f"Puntos acumulados: {puntos_jugador}")

        elif jugada == 2:
            if (energia_jugador - 2) >= 0:
                energia_jugador -= 2
            elif (energia_jugador - 2) < 0:
                energia_jugador = 0

            print("¡Has caido en una trampa!")
            print("Pierdes 2 puntos de energia.")
            print(f"Energia: {energia_jugador}")
            print(f"Puntos acumulados: {puntos_jugador}")

        else:
            print("¡Has encontrado un lugar de descanso!")
            if (energia_jugador + 2) <= energia_inicial:
                energia_jugador += 2
                print("Recuperas 2 puntos de energia.")
            else:
                print("No recuperas energia debido a que supera a la energia inicial.")

            print(f"Energia: {energia_jugador}")
            print(f"Puntos acumulados: {puntos_jugador}")

    print("\n--- RESULTADO FINAL ---")
    if puntos_jugador >= 30:
        print("¡EXPLORADOR LEGENDARIO!")
    elif puntos_jugador >= 15:
        print("¡BUENA EXPEDICIÓN!")
    else:
        print("¡SIGUE EXPLORANDO!")


if __name__ == "__main__":
    main()
