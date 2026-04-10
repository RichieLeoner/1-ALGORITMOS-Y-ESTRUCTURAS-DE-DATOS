import sqlite3

# Conectar a la base de datos Dealer.db
conexion = sqlite3.connect("Dealer.db")
cursor = conexion.cursor()

# ========================
# CAMBIOS EN TABLA CLIENTE
# ========================

print(" ANTES (Cliente ID = 1):")
cursor.execute("SELECT * FROM Cliente WHERE id_cliente = 1")
print(cursor.fetchone())

# Actualizar varios campos del cliente con ID 1
cursor.execute("""
UPDATE Cliente
SET nombre = 'Juan Carlos',
    telefono = '8291110000',
    correo = 'juancarlos@email.com'
WHERE id_cliente = 1
""")

print("\n DESPUÉS (Cliente ID = 1):")
cursor.execute("SELECT * FROM Cliente WHERE id_cliente = 1")
print(cursor.fetchone())

# ========================
# CAMBIOS EN TABLA VEHICULO
# ========================

print("\n ANTES (Vehiculo ID = 2):")
cursor.execute("SELECT * FROM Vehiculo WHERE id_vehiculo = 2")
print(cursor.fetchone())

# Actualizar varios campos del vehículo con ID 2
cursor.execute("""
UPDATE Vehiculo
SET color = 'Gris oscuro',
    precio = 14800,
    año = 2021
WHERE id_vehiculo = 2
""")

print("\n DESPUÉS (Vehiculo ID = 2):")
cursor.execute("SELECT * FROM Vehiculo WHERE id_vehiculo = 2")
print(cursor.fetchone())

# ========================
# Guardar cambios y cerrar conexión
# ========================

conexion.commit()
conexion.close()
