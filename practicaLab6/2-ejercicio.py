# 2. Clase Vehículo
print("\nVehículo")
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