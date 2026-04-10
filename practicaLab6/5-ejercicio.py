# 5. Clase Empleado con encapsulación
print("\nEmpleado con encapsulación")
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