"""
Escribe un programa en Python que realice las siguientes operaciones con cadenas:
 Convierte un número entero, un número decimal y un booleano en cadenas
(str()).
 Convierte una cadena en entero y en decimal (int(), float()).
 Crea una cadena cruda (r"...") que contenga caracteres especiales y muéstrala.
"""


numero_entero = 42
numero_decimal = 3.14
booleano = True

cadena_entero = str(numero_entero)
cadena_decimal = str(numero_decimal)
cadena_booleano = str(booleano)

print(f"Entero como cadena: {cadena_entero}")
print(f"Decimal como cadena: {cadena_decimal}")
print(f"Booleano como cadena: {cadena_booleano}")

cadena_numerica = "123"
cadena_decimal_cadena = "45.67"

numero_desde_cadena = int(cadena_numerica)
decimal_desde_cadena = float(cadena_decimal_cadena)

print(f"Cadena como entero: {numero_desde_cadena}")
print(f"Cadena como decimal: {decimal_desde_cadena}")

cadena_cruda = r"Esta es una cadena cruda con caracteres especiales: \n \t \\"
print(cadena_cruda)