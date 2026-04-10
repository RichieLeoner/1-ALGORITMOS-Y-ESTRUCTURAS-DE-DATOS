# ==========================
# Hechos por: Richie Rosario #2014-1648
# ==========================

# 1. Clase Persona
print("\nPersona con cedula")
class Persona:
    def __init__(self, cedula, nombre, apellido, edad, fecha_nacimiento, sexo):
        self.cedula = cedula
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.fecha_nacimiento = fecha_nacimiento
        self.sexo = sexo

    def imprimir_nombre_apellido(self):
        print(f"Nombre completo: {self.nombre} {self.apellido}")

# Crear 3 personas diferentes
persona1 = Persona("12345678", "Juan", "Pérez", 30, "1993-05-15", "M")
persona2 = Persona("87654321", "María", "Gómez", 25, "1998-10-20", "F")
persona3 = Persona("45678912", "Carlos", "López", 40, "1983-02-28", "M")

# Imprimir nombres
persona1.imprimir_nombre_apellido()
persona2.imprimir_nombre_apellido()
persona3.imprimir_nombre_apellido()