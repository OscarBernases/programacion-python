class Animal:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def saludar(self):
        print(
            f"Soy un {self.especie}, mi nombre es {self.nombre} y tengo {self.edad} años."
        )

    def cumplir_anios(self):
        self.edad = self.edad + 1


def main():
    animal1 = Animal("Kuma", "perro", 1)
    animal2 = Animal("Jose", "gato", 3)

    animal1.saludar()
    animal2.saludar()

    animal1.cumplir_anios()
    animal1.saludar()


main()
