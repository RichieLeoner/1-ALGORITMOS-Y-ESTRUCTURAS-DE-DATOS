#=====================================
# Hecho por Richie Rosario # 2014-1648
#=====================================

import sqlite3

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
