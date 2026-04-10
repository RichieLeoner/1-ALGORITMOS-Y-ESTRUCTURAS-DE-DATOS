#=====================================
# Hecho por Richie Rosario - 2014-1648
#=====================================

import sqlite3

#===============
# 1. CREAR BASE DE DATOS Y TABLAS
#===============

conexion = sqlite3.connect("Dealer.db")
cursor = conexion.cursor()

# Crear tabla Cliente
cursor.execute("""
CREATE TABLE IF NOT EXISTS Cliente (
    id_cliente INTEGER PRIMARY KEY,
    nombre TEXT,
    apellido TEXT,
    telefono TEXT,
    correo TEXT,
    direccion TEXT
)
""")

# Crear tabla Vehiculo
cursor.execute("""
CREATE TABLE IF NOT EXISTS Vehiculo (
    id_vehiculo INTEGER PRIMARY KEY,
    marca TEXT,
    modelo TEXT,
    año INTEGER,
    color TEXT,
    precio REAL
)
""")

conexion.commit()
conexion.close()

#===============
# 2. INSERTAR 10 REGISTROS EN CADA TABLA
#===============

conexion = sqlite3.connect("Dealer.db")
cursor = conexion.cursor()

# Clientes
clientes = [
    (1, "Juan", "Pérez", "8091234567", "juan@email.com", "Santo Domingo"),
    (2, "Ana", "Gómez", "8092345678", "ana@email.com", "La Vega"),
    (3, "Luis", "Martínez", "8093456789", "luis@email.com", "Santiago"),
    (4, "Laura", "Santos", "8094567890", "laura@email.com", "San Juan"),
    (5, "Carlos", "Ramírez", "8095678901", "carlos@email.com", "Higüey"),
    (6, "Sofía", "Díaz", "8096789012", "sofia@email.com", "Moca"),
    (7, "Pedro", "Almonte", "8097890123", "pedro@email.com", "Bani"),
    (8, "Marta", "Cruz", "8098901234", "marta@email.com", "Mao"),
    (9, "José", "Fernández", "8099012345", "jose@email.com", "Dajabón"),
    (10, "Julia", "López", "8090123456", "julia@email.com", "Jarabacoa")
]
cursor.executemany("INSERT OR IGNORE INTO Cliente VALUES (?, ?, ?, ?, ?, ?)", clientes)

# Vehículos
vehiculos = [
    (1, "Toyota", "Corolla", 2020, "Blanco", 16000),
    (2, "Honda", "Civic", 2019, "Negro", 15500),
    (3, "Kia", "Rio", 2021, "Gris", 14500),
    (4, "Nissan", "Sentra", 2018, "Rojo", 13800),
    (5, "Hyundai", "Elantra", 2022, "Azul", 17000),
    (6, "Chevrolet", "Spark", 2020, "Verde", 12500),
    (7, "Ford", "Focus", 2017, "Plateado", 13200),
    (8, "Mazda", "3", 2019, "Azul", 15000),
    (9, "Volkswagen", "Jetta", 2021, "Blanco", 16800),
    (10, "Suzuki", "Swift", 2020, "Amarillo", 14000)
]
cursor.executemany("INSERT OR IGNORE INTO Vehiculo VALUES (?, ?, ?, ?, ?, ?)", vehiculos)

conexion.commit()
conexion.close()

#===============
# 3. MODIFICAR VALORES DE ALGUNOS REGISTROS
#===============

conexion = sqlite3.connect("Dealer.db")
cursor = conexion.cursor()

# Cliente - Antes
print("ANTES (Cliente ID = 1):")
cursor.execute("SELECT * FROM Cliente WHERE id_cliente = 1")
print(cursor.fetchone())

# Actualizar Cliente
cursor.execute("""
UPDATE Cliente SET
    nombre = 'Juan Carlos',
    telefono = '8291110000',
    correo = 'juancarlos@email.com'
WHERE id_cliente = 1
""")

# Cliente - Después
print("\nDESPUÉS (Cliente ID = 1):")
cursor.execute("SELECT * FROM Cliente WHERE id_cliente = 1")
print(cursor.fetchone())

# Vehículo - Antes
print("\nANTES (Vehiculo ID = 2):")
cursor.execute("SELECT * FROM Vehiculo WHERE id_vehiculo = 2")
print(cursor.fetchone())

# Actualizar Vehículo
cursor.execute("""
UPDATE Vehiculo SET
    color = 'Gris oscuro',
    precio = 14800,
    año = 2021
WHERE id_vehiculo = 2
""")

# Vehículo - Después
print("\nDESPUÉS (Vehiculo ID = 2):")
cursor.execute("SELECT * FROM Vehiculo WHERE id_vehiculo = 2")
print(cursor.fetchone())

conexion.commit()
conexion.close()

#===============
# 4. MOSTRAR TODOS LOS REGISTROS
#===============

conexion = sqlite3.connect("Dealer.db")
cursor = conexion.cursor()

print("\nTODOS LOS CLIENTES:")
for fila in cursor.execute("SELECT * FROM Cliente"):
    print(fila)

print("\nTODOS LOS VEHÍCULOS:")
for fila in cursor.execute("SELECT * FROM Vehiculo"):
    print(fila)

conexion.close()

#===============
# 5. ELIMINAR COLUMNA 'direccion' DE LA TABLA CLIENTE
#===============

conexion = sqlite3.connect("Dealer.db")
cursor = conexion.cursor()

# Mostrar estructura ANTES
print("\nESTRUCTURA ANTES (tabla Cliente):")
for fila in cursor.execute("PRAGMA table_info(Cliente)"):
    print(fila)

# Crear nueva tabla sin la columna 'direccion'
cursor.execute("""
CREATE TABLE IF NOT EXISTS Cliente_nueva (
    id_cliente INTEGER PRIMARY KEY,
    nombre TEXT,
    apellido TEXT,
    telefono TEXT,
    correo TEXT
)
""")

# Copiar datos
cursor.execute("""
INSERT INTO Cliente_nueva (id_cliente, nombre, apellido, telefono, correo)
SELECT id_cliente, nombre, apellido, telefono, correo FROM Cliente
""")

# Eliminar la tabla original
cursor.execute("DROP TABLE Cliente")

# Renombrar nueva tabla
cursor.execute("ALTER TABLE Cliente_nueva RENAME TO Cliente")

# Mostrar estructura DESPUÉS
print("\nESTRUCTURA DESPUÉS (tabla Cliente):")
for fila in cursor.execute("PRAGMA table_info(Cliente)"):
    print(fila)

conexion.commit()
conexion.close()
