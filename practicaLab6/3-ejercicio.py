# 3. Clase Animal con herencia
print("\nAnimal con herencia")
class Animal:
    def __init__(self, nombre, edad, raza):
        self.nombre = nombre
        self.edad = edad
        self.raza = raza

class Perro(Animal):
    def __init__(self, nombre, edad, raza, tamaño):
        super().__init__(nombre, edad, raza)
        self.tamaño = tamaño

    def ladrar(self):
        print(f"{self.nombre} dice: ¡Guau guau!")

class Gato(Animal):
    def __init__(self, nombre, edad, raza, color_pelo):
        super().__init__(nombre, edad, raza)
        self.color_pelo = color_pelo

    def maullar(self):
        print(f"{self.nombre} dice: ¡Miau miau!")

class Pajaro(Animal):
    def __init__(self, nombre, edad, raza, tipo_plumaje):
        super().__init__(nombre, edad, raza)
        self.tipo_plumaje = tipo_plumaje

    def cantar(self):
        print(f"{self.nombre} dice: ¡Pío pío!")

# Crear 3 animales diferentes
perro = Perro("Max", 5, "Labrador", "Grande")
gato = Gato("Luna", 3, "Siamés", "Blanco")
pajaro = Pajaro("Piolín", 2, "Canario", "Amarillo")

# Acciones de los animales
perro.ladrar()
gato.maullar()
pajaro.cantar()