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
