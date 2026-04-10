import sqlite3

conexion = sqlite3.connect("Dealer.db")
cursor = conexion.cursor()

print("ANTES de eliminar la columna 'correo':")
cursor.execute("PRAGMA table_info(Cliente)")
for col in cursor.fetchall():
    print(col)

# Renombrar tabla original
cursor.execute("ALTER TABLE Cliente RENAME TO Cliente_old")

# Crear nueva tabla sin la columna 'correo'
cursor.execute("""
CREATE TABLE Cliente (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    apellido TEXT NOT NULL,
    cedula TEXT UNIQUE,
    telefono TEXT
)
""")

# Copiar datos excepto 'correo'
cursor.execute("""
INSERT INTO Cliente (id, nombre, apellido, cedula, telefono)
SELECT id, nombre, apellido, cedula, telefono FROM Cliente_old
""")

# Eliminar tabla original
cursor.execute("DROP TABLE Cliente_old")

print("\nDESPUÉS de eliminar la columna 'correo':")
cursor.execute("PRAGMA table_info(Cliente)")
for col in cursor.fetchall():
    print(col)

conexion.commit()
conexion.close()
