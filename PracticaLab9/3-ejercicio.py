import sqlite3

conexion = sqlite3.connect("Dealer.db")
cursor = conexion.cursor()

print("ANTES de actualizar:")
for fila in cursor.execute("SELECT * FROM Cliente WHERE id = 1"):
    print(fila)

# Actualizar el nombre y correo del cliente con id=1
cursor.execute("UPDATE Cliente SET nombre = 'Ana María', correo = 'ana.maria@gmail.com' WHERE id = 1")

print("\nDESPUÉS de actualizar:")
for fila in cursor.execute("SELECT * FROM Cliente WHERE id = 1"):
    print(fila)

conexion.commit()
conexion.close()
