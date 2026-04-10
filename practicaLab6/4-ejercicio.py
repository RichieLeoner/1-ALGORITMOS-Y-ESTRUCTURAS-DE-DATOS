# 4. Clase Empleado con herencia
print("\n Empleado con herencia")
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