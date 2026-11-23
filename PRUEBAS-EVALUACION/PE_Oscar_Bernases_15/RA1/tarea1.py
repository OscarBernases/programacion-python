nombre_conductor = input("Introduce el nombre del conductor: ")
kilometros = float(input("Introduce los kilómetros recorridos: "))
numero_ocupantes = int(input("Introduce el número de ocupantes del vehiculo: "))

CONSUMO_100KM = 6.5
PRECIO_LITRO = 1.60
DESCUENTO = 0.1  # 10%

litros = round(kilometros / 100 * CONSUMO_100KM, 2)

coste = litros * PRECIO_LITRO

coste_descuento = round(coste - (coste * DESCUENTO), 2)

tipo_nombre = type(nombre_conductor)
tipo_kilometros = type(kilometros)
tipo_ocupantes = type(numero_ocupantes)

instancia_nombre = isinstance(nombre_conductor, str)
instancia_kilometros = isinstance(kilometros, float)
instancia_ocupantes = isinstance(numero_ocupantes, int)

sonCorrectas = (
    instancia_nombre is True
    and instancia_kilometros is True
    and instancia_ocupantes is True
)

print(f"Son las instancias correctas: {sonCorrectas}")

print(f"Tipo de dato de {nombre_conductor}: {tipo_nombre}")
print(f"Tipo de dato de {kilometros}: {tipo_kilometros}")
print(f"Tipo de dato de {numero_ocupantes}: {tipo_ocupantes}")

print(" --- RESUMEN DEL VIAJE --- ")
print(f"Nombre del conductor: {nombre_conductor}")
print(f"Número de ocupantes del vehiculo: {numero_ocupantes} ocupantes")
print(f"Kilometros realizados: {kilometros} kilometros.")
print(f"Combustible consumido: {litros} litros.")
print(f"Coste total:  {coste} euros.")
print(f"Coste con descuento:  {coste_descuento} euros.")
