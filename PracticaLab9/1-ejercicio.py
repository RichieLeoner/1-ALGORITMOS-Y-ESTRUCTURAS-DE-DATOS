import sqlite3

conexion = sqlite3.connect("Dealer.db")
cursor = conexion.cursor()

# Reiniciar tablas (para evitar errores si ya existen)
cursor.execute("DROP TABLE IF EXISTS Cliente")
cursor.execute("DROP TABLE IF EXISTS Vehiculo")

# Crear tabla Cliente
cursor.execute("""
CREATE TABLE IF NOT EXISTS Cliente (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    apellido TEXT NOT NULL,
    cedula TEXT UNIQUE,
    correo TEXT,
    telefono TEXT
)
""")

# Crear tabla Vehiculo
cursor.execute("""
CREATE TABLE IF NOT EXISTS Vehiculo (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    marca TEXT NOT NULL,
    modelo TEXT,
    año INTEGER,
    color TEXT,
    precio REAL
)
""")

conexion.commit()
conexion.close()
print("Tablas creadas correctamente.")
