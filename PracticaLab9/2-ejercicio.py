import sqlite3

conexion = sqlite3.connect("Dealer.db")
cursor = conexion.cursor()

# Insertar registros en Cliente
clientes = [
    ("Ana", "Pérez", "001-1234567-8", "ana@gmail.com", "8091234567"),
    ("Luis", "Gómez", "002-9876543-2", "luis@hotmail.com", "8097654321"),
    ("María", "López", "003-1112233-4", "maria@gmail.com", "8092223344"),
    ("Pedro", "Martínez", "004-4445566-7", "pedro@yahoo.com", "8294445566"),
    ("Lucía", "Fernández", "005-8889999-0", "lucia@hotmail.com", "8498889990"),
    ("Carlos", "Rodríguez", "006-7778889-1", "carlos@gmail.com", "8497778891"),
    ("Sofía", "Jiménez", "007-3334445-6", "sofia@gmail.com", "8093334455"),
    ("Andrés", "Santos", "008-6667778-9", "andres@gmail.com", "8296667789"),
    ("Camila", "Reyes", "009-9990001-2", "camila@hotmail.com", "8499990001"),
    ("Juan", "Cruz", "010-5556667-3", "juan@yahoo.com", "8295556673")
]
cursor.executemany("INSERT INTO Cliente (nombre, apellido, cedula, correo, telefono) VALUES (?, ?, ?, ?, ?)", clientes)

# Insertar registros en Vehiculo
vehiculos = [
    ("Toyota", "Corolla", 2015, "Rojo", 650000),
    ("Honda", "Civic", 2018, "Negro", 720000),
    ("Hyundai", "Elantra", 2017, "Blanco", 690000),
    ("Kia", "Rio", 2020, "Gris", 750000),
    ("Chevrolet", "Spark", 2016, "Azul", 480000),
    ("Ford", "Focus", 2019, "Plata", 710000),
    ("Nissan", "Versa", 2018, "Rojo", 680000),
    ("Mazda", "3", 2021, "Negro", 820000),
    ("Volkswagen", "Jetta", 2019, "Blanco", 790000),
    ("BMW", "320i", 2022, "Negro", 1200000)
]
cursor.executemany("INSERT INTO Vehiculo (marca, modelo, año, color, precio) VALUES (?, ?, ?, ?, ?)", vehiculos)

conexion.commit()
conexion.close()
print("Registros insertados correctamente.")
