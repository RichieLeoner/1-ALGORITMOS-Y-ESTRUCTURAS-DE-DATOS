import sqlite3

# 1. Crear base de datos y las tablas Cliente y Vehiculo
conexion = sqlite3.connect("Dealer.db")
cursor = conexion.cursor()

# Eliminar tablas si ya existen
cursor.execute("DROP TABLE IF EXISTS Cliente")
cursor.execute("DROP TABLE IF EXISTS Vehiculo")

# Crear tabla Cliente (6 campos)
cursor.execute("""
CREATE TABLE Cliente (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    apellido TEXT,
    cedula TEXT UNIQUE,
    correo TEXT,
    telefono TEXT
)
""")

# Crear tabla Vehiculo (6 campos)
cursor.execute("""
CREATE TABLE Vehiculo (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    marca TEXT,
    modelo TEXT,
    año INTEGER,
    color TEXT,
    precio REAL
)
""")

# 2. Insertar 10 registros en cada tabla
clientes = [
    ("Juan", "Perez", "001", "juan@mail.com", "8091234567"),
    ("Ana", "Santos", "002", "ana@mail.com", "8092345678"),
    ("Luis", "Ramirez", "003", "luis@mail.com", "8093456789"),
    ("Maria", "Lopez", "004", "maria@mail.com", "8094567890"),
    ("Carlos", "Diaz", "005", "carlos@mail.com", "8095678901"),
    ("Laura", "Jimenez", "006", "laura@mail.com", "8096789012"),
    ("Pedro", "Gomez", "007", "pedro@mail.com", "8097890123"),
    ("Julia", "Fernandez", "008", "julia@mail.com", "8098901234"),
    ("Jose", "Martinez", "009", "jose@mail.com", "8099012345"),
    ("Sofia", "Morales", "010", "sofia@mail.com", "8090123456")
]

vehiculos = [
    ("Toyota", "Corolla", 2020, "Blanco", 15000.00),
    ("Honda", "Civic", 2019, "Negro", 14000.00),
    ("Hyundai", "Elantra", 2021, "Azul", 16000.00),
    ("Kia", "Rio", 2018, "Rojo", 13000.00),
    ("Mazda", "3", 2022, "Gris", 17000.00),
    ("Nissan", "Sentra", 2019, "Blanco", 14500.00),
    ("Ford", "Focus", 2020, "Plata", 15500.00),
    ("Chevrolet", "Spark", 2017, "Verde", 12000.00),
    ("Volkswagen", "Jetta", 2021, "Azul", 16500.00),
    ("Suzuki", "Swift", 2022, "Amarillo", 17500.00)
]

cursor.executemany("INSERT INTO Cliente (nombre, apellido, cedula, correo, telefono) VALUES (?, ?, ?, ?, ?)", clientes)
cursor.executemany("INSERT INTO Vehiculo (marca, modelo, año, color, precio) VALUES (?, ?, ?, ?, ?)", vehiculos)

# 3. Actualizar el correo del cliente con cedula '005'
cursor.execute("UPDATE Cliente SET correo = 'nuevo@mail.com' WHERE cedula = '005'")

# 4. Mostrar todos los registros después de la actualización
print("CLIENTES:")
for fila in cursor.execute("SELECT * FROM Cliente"):
    print(fila)

print("\nVEHICULOS:")
for fila in cursor.execute("SELECT * FROM Vehiculo"):
    print(fila)

# 5. Eliminar una columna (por ejemplo 'telefono') requiere crear nueva tabla
cursor.execute("ALTER TABLE Cliente RENAME TO ClienteViejo")
cursor.execute("""
CREATE TABLE Cliente (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    apellido TEXT,
    cedula TEXT UNIQUE,
    correo TEXT
)
""")

cursor.execute("""
INSERT INTO Cliente (id, nombre, apellido, cedula, correo)
SELECT id, nombre, apellido, cedula, correo FROM ClienteViejo
""")

cursor.execute("DROP TABLE ClienteViejo")

print("\nCLIENTES después de eliminar columna 'telefono':")
for fila in cursor.execute("SELECT * FROM Cliente"):
    print(fila)

conexion.commit()
conexion.close()
