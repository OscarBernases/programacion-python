"""
Escribe un programa en Python que realice las siguientes operaciones con cadenas:
 Declara dos cadenas y únelas con concatenación (+).
 Repite una cadena tres veces con *.
 Compara dos cadenas lexicográficamente e indica cuál es mayor.
 Comprueba si una subcadena pertenece a otra con in.
"""

cadena1 = "Hola"
cadena2 = "Mundo"
cadena_concatenada = cadena1 + " " + cadena2
cadena_repetida = cadena1 * 3
comparacion = "cadena1 es mayor que cadena2" if cadena1 > cadena2 else "cadena2 es mayor que cadena1"
subcadena = "la"
pertenece = subcadena in cadena1

print("Cadena concatenada:", cadena_concatenada)
print("Cadena repetida:", cadena_repetida)
print("Comparación:", comparacion)
print(f"La subcadena '{subcadena}' pertenece a la cadena '{cadena1}': {pertenece}")