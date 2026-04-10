import sqlite3

conexion = sqlite3.connect("Dealer.db")
cursor = conexion.cursor()

print("Registros de Cliente:")
for fila in cursor.execute("SELECT * FROM Cliente"):
    print(fila)

print("\nRegistros de Vehículo:")
for fila in cursor.execute("SELECT * FROM Vehiculo"):
    print(fila)

conexion.close()
