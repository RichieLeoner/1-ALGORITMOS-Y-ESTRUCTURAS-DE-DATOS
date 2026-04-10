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

