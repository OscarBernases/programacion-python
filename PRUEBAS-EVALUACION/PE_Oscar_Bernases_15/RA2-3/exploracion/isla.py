import random


def generar_evento(energia):
    aleatorio = random.randint(1, 5)
    if energia < 10:
        if aleatorio == 1:
            return 1
        elif aleatorio == 2 or aleatorio == 3:
            return 2
        else:
            return 3
    else:
        if aleatorio < 4:
            return 1
        elif aleatorio > 4:
            return 3
        else:
            return 2


def valor_tesoro(energia):
    aleatorio = random.randint(1, 5)
    return energia + aleatorio
