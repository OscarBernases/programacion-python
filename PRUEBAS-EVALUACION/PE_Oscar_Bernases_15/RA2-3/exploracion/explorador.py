import random


def calcular_energia(fuerza, conocimiento):
    try:
        aleatorio = random.randint(1, 3)
        energia = fuerza + conocimiento + aleatorio
        return energia
    except ValueError:
        print("Error.")


def calcular_puntos(valor_tesoro, bonus):
    return valor_tesoro + bonus


def mostrar_explorador(nombre, energia, puntos):
    print(f"Nombre: {nombre} | Energia: {energia} | Puntos: {puntos}")
