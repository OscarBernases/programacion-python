"""
Escribe un programa en Python que realice las siguientes operaciones con cadenas:
 Declara variables con tu nombre, curso y año.
 Muestra un mensaje con str.format().
 Muestra el mismo mensaje usando f-strings.
 Usa un f-string para mostrar el resultado de una operación matemática con dos
números.
"""

nombre = "Óscar Bernases"
curso = "Desarrollo de Aplicaciones Web"
año = 2026

print("Mi nombre es {}, estoy en el curso {} y el año es {}.".format(nombre, curso, año))
print(f"Mi nombre es {nombre}, estoy en el curso {curso} y el año es {año}.")
print(f"El resultado de 5 + 3 es {5 + 3}.")