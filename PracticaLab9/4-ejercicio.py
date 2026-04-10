import sqlite3

conexion = sqlite3.connect("Dealer.db")
cursor = conexion.cursor()

print("📋 Tabla Cliente:")
for fila in cursor.execute("SELECT * FROM Cliente"):
    print(fila)

print("\n🚗 Tabla Vehiculo:")
for fila in cursor.execute("SELECT * FROM Vehiculo"):
    print(fila)

conexion.close()
