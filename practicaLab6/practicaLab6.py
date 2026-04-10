# ====================================
# Hechos por: Richie Rosario #2014-1648
# ====================================

# 1. Clase Persona
print("\n1-Persona con cedula")
class Persona:
    def __init__(self, cedula, nombre, apellido, edad, fecha_nacimiento, sexo):
        self.cedula = cedula
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.fecha_nacimiento = fecha_nacimiento
        self.sexo = sexo

    def imprimir_nombre_apellido(self):
        print(f"Nombre completo: {self.nombre} {self.apellido}")

# Crear 3 personas diferentes
persona1 = Persona("12345678", "Juan", "Pérez", 30, "1993-05-15", "M")
persona2 = Persona("87654321", "María", "Gómez", 25, "1998-10-20", "F")
persona3 = Persona("45678912", "Carlos", "López", 40, "1983-02-28", "M")

# Imprimir nombres
persona1.imprimir_nombre_apellido()
persona2.imprimir_nombre_apellido()
persona3.imprimir_nombre_apellido()

# 2. Clase Vehículo
print("\n2-Vehículo")
class Vehiculo:
    def __init__(self, marca, modelo, color, placa):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.placa = placa

    def imprimir_modelo_placa(self):
        print(f"Modelo: {self.modelo}, Placa: {self.placa}")


# Crear 3 vehículos diferentes
vehiculo1 = Vehiculo("Toyota", "Corolla", "Blanco", "ABC123")
vehiculo2 = Vehiculo("Ford", "Mustang", "Rojo", "XYZ789")
vehiculo3 = Vehiculo("Honda", "Civic", "Negro", "DEF456")

# Imprimir modelo y placa
vehiculo1.imprimir_modelo_placa()
vehiculo2.imprimir_modelo_placa()
vehiculo3.imprimir_modelo_placa()

# 3. Clase Animal con herencia
print("\n3-Animal con herencia")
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

# 4. Clase Empleado con herencia
print("\n4-Empleado con herencia")
class Empleado:
    def calcularSalario(self):
        raise NotImplementedError("Este método debe ser implementado por las subclases")


class EmpleadoFijo(Empleado):
    def __init__(self, nombre, sueldo_fijo):
        self.nombre = nombre
        self.sueldo_fijo = sueldo_fijo

    def calcularSalario(self):
        return self.sueldo_fijo


class EmpleadoPorHora(Empleado):
    def __init__(self, nombre, horas_trabajadas, pago_por_hora):
        self.nombre = nombre
        self.horas_trabajadas = horas_trabajadas
        self.pago_por_hora = pago_por_hora

    def calcularSalario(self):
        return self.horas_trabajadas * self.pago_por_hora


# Crear empleados
empleado1 = EmpleadoFijo("Ana García", 2500)
empleado2 = EmpleadoPorHora("Luis Martínez", 40, 15)

# Calcular salarios
print(f"Salario de {empleado1.nombre}: ${empleado1.calcularSalario()}")
print(f"Salario de {empleado2.nombre}: ${empleado2.calcularSalario()}")

# 5. Clase Empleado con encapsulación
print("\n5-Empleado con encapsulación")
class Empleado:
    def __init__(self, nombre, salario):
        self.nombre = nombre
        self.__salario = salario  # Atributo privado

    def imprimir_salario(self):
        print(f"El salario de {self.nombre} es: ${self.__salario}")

    # Getter para salario
    def get_salario(self):
        return self.__salario

    # Setter para salario
    def set_salario(self, nuevo_salario):
        if nuevo_salario > 0:
            self.__salario = nuevo_salario
        else:
            print("Error: El salario debe ser positivo")


# Crear empleado
empleado = Empleado("Pedro Sánchez", 3000)

# Intentar acceder directamente al salario (no se puede)
# print(empleado.__salario)  # Esto daría error

# Usar el método para imprimir el salario
empleado.imprimir_salario()

# Usar getter y setter
print(f"Salario obtenido con getter: {empleado.get_salario()}")
empleado.set_salario(3500)
empleado.imprimir_salario()