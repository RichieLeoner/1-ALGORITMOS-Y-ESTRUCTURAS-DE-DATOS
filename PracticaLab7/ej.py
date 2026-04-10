#=====================================
# Hecho por Richie Rosario - 2014-1648
# PRACTICA LABORATORIO 7 - BASE DE DATOS CON PYTHON Y SQLITE
#=====================================

"""
IMPORTANTE:
Este archivo contiene los ejercicios del 1 al 5 de forma secuencial.
PARA EVITAR ERRORES, cada ejercicio debe ejecutarse de forma INDIVIDUAL,
es decir, seleccionando y corriendo por separado cada bloque (del 1 al 5).
No se recomienda ejecutar todo el archivo a la vez, ya que puede dar errores
por duplicación de datos o estructura ya existente en la base de datos.
"""

#=========================================
# 1-Ejercicio CREAR BASE DE DATOS Y TABLAS
#=========================================

import sqlite3                       # para podes ejecutas

# Conectar o crear base de datos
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

# Crear tabla Vehículo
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

#================================================
# 2-Ejercicio INSERTAR 10 REGISTROS EN CADA TABLA
#================================================
import sqlite3

conexion = sqlite3.connect("Dealer.db")
cursor = conexion.cursor()

# Insertar clientes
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
cursor.executemany("INSERT INTO Cliente VALUES (?, ?, ?, ?, ?, ?)", clientes)

# Insertar vehículos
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
cursor.executemany("INSERT INTO Vehiculo VALUES (?, ?, ?, ?, ?, ?)", vehiculos)

conexion.commit()
conexion.close()

#===================================================
# 3-Ejercicio MODIFICAR VALORES DE ALGUNOS REGISTROS
#===================================================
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

#========================================
# 4-Ejercicio MOSTRAR TODOS LOS REGISTROS
#========================================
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

#=============================================================
# 5-Ejercicio ELIMINAR COLUMNA 'direccion' DE LA TABLA CLIENTE
#=============================================================
import sqlite3

conexion = sqlite3.connect("Dealer.db")
cursor = conexion.cursor()

# ==========================================
# 1. MOSTRAR ANTES (con la columna 'direccion')
print(" ANTES (tabla Cliente):")
for fila in cursor.execute("PRAGMA table_info(Cliente)"):
    print(fila)
print("\nDatos:")
for fila in cursor.execute("SELECT * FROM Cliente LIMIT 1"):
    print(fila)

# ==========================================
# 2. CREAR nueva tabla sin la columna 'direccion'
cursor.execute("""
CREATE TABLE IF NOT EXISTS Cliente_nueva (
    id_cliente INTEGER PRIMARY KEY,
    nombre TEXT,
    apellido TEXT,
    telefono TEXT,
    correo TEXT
)
""")

# 3. COPIAR datos desde la tabla vieja a la nueva
cursor.execute("""
INSERT INTO Cliente_nueva (id_cliente, nombre, apellido, telefono, correo)
SELECT id_cliente, nombre, apellido, telefono, correo FROM Cliente
""")

# 4. BORRAR la tabla original
cursor.execute("DROP TABLE Cliente")

# 5. RENOMBRAR la tabla nueva
cursor.execute("ALTER TABLE Cliente_nueva RENAME TO Cliente")

# ==========================================
# 6. MOSTRAR DESPUÉS (sin la columna 'direccion')
print("\n DESPUÉS (tabla Cliente):")
for fila in cursor.execute("PRAGMA table_info(Cliente)"):
    print(fila)
print("\nDatos:")
for fila in cursor.execute("SELECT * FROM Cliente LIMIT 1"):
    print(fila)

# ==========================================
conexion.commit()
conexion.close()
