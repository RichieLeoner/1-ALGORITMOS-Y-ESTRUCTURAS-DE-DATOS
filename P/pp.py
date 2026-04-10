# Python no requiere declarar tipo: asignación directa
nombre = "Ana"           # ✅ Se puede modificar
edad = 25                # ✅ Se puede cambiar por otro tipo
edad = "veinticinco"     # ✅ Python permite cambiar el tipo

# Asignación múltiple
a, b = 1, 2              # ✅ Se pueden asignar múltiples valores
a, b = b, a              # ✅ Intercambiar valores

# Asignación con operador
x = 10
x += 5                   # ✅ Suma 5 a x (x = 15)

# Asignación a lista
lista = [1, 2, 3]
lista[0] = 99            # ✅ Se puede modificar un elemento

# Asignación con desempaquetado
valores = [10, 20, 30]
v1, v2, v3 = valores     # ✅ Desempaquetado válido

# Constantes (por convención, no por restricción del lenguaje)
PI = 3.1416              # ⚠️ Se puede cambiar, pero NO DEBERÍA hacerse
PI = 3                   # ❌ No es error, pero va contra la práctica

# Variable sin asignar
# print(sin_definir)     # ❌ Error: variable no definida

print("Todo OK en Python.")

# Entrada y salida básica
nombre = input("¿Cuál es tu nombre? ")  # ✅ Entrada tipo string
edad = int(input("¿Cuántos años tienes? "))  # ✅ Entrada convertida a int

# Salida usando print y variables
print("Hola,", nombre)  # ✅ Mostrar texto y variable
print("Tienes", edad, "años.")  # ✅ Concatenar distintos tipos

# Asignación simple
pi = 3.14  # ✅ Se puede cambiar
pi = 3     # ✅ Python permite cambiar tipo

# Asignación múltiple
a, b = 5, 10
print("a:", a, "b:", b)

# Asignación compuesta
b += 2  # b = b + 2
print("Nuevo valor de b:", b)

# Estructura básica del programa
# No necesita main(), se ejecuta directamente

# Constante (por convención)
PI = 3.1416  # ⚠️ No se debe modificar (pero Python lo permite)

# Salida final
print("Fin del programa Python.")

# Entrada de datos
edad = int(input("Introduce tu edad: "))

# Estructura condicional básica
if edad < 18:
    print("Eres menor de edad.")  # ✅ Se ejecuta si la condición es verdadera
elif edad == 18:
    print("Tienes exactamente 18 años.")  # ✅ elif evalúa otra condición si la anterior es falsa
else:
    print("Eres mayor de edad.")  # ✅ else se ejecuta si todas las condiciones anteriores fallan

# Puedes anidar condicionales
if edad > 0:
    if edad < 13:
        print("Eres un niño.")
    elif edad < 20:
        print("Eres un adolescente.")
    else:
        print("Eres adulto.")
else:
    print("Edad inválida.")  # ❌ Edad no puede ser negativa (control de error)

# Solo se ejecuta el primer bloque que cumple la condición (no todos)
# El orden de las condiciones importa

print("Fin del bloque condicional.")

# Bucle for: recorrer una lista o rango

print("Bucle for con lista:")
frutas = ["manzana", "banana", "cereza"]
for fruta in frutas:
    print(fruta)  # ✅ Se puede modificar la variable 'fruta' dentro del bucle

print("\nBucle for con rango:")
for i in range(5):  # range(5) genera 0,1,2,3,4
    print(i)       # ✅ i cambia en cada iteración desde 0 hasta 4

# Puedes modificar la variable del ciclo, pero no afecta el rango
for i in range(3):
    print("Antes de modificar:", i)
    i = 100           # ✅ Se puede cambiar localmente, pero no afecta el ciclo
    print("Después de modificar:", i)

# Bucle while: ejecuta mientras la condición sea True

contador = 0
while contador < 5:    # ✅ Se puede cambiar la condición para detener el ciclo
    print("Contador es:", contador)
    contador += 1      # ✅ Modifica el valor para evitar bucle infinito

# Evitar bucles infinitos (condición siempre verdadera)
# while True:
#    print("Esto sería un bucle infinito, cuidado!")  # ❌ Evitar a menos que uses break

print("Fin de los ciclos en Python.")

# Definir una función simple sin parámetros
def saludar():
    print("¡Hola! Esta es una función simple.")
    # ✅ Puedes modificar el cuerpo para cambiar qué hace la función

# Llamar la función
saludar()

# Función con parámetros
def sumar(a, b):
    resultado = a + b   # ✅ Puedes modificar cómo usar los parámetros
    return resultado    # ✅ Retorna el resultado, se puede cambiar el valor retornado

# Usar la función y guardar resultado
suma = sumar(5, 3)
print("La suma es:", suma)

# Parámetros con valor por defecto
def repetir_mensaje(mensaje="Hola", veces=2):
    for i in range(veces):
        print(mensaje)   # ✅ Puedes modificar mensaje y cuántas veces se repite

repetir_mensaje()               # Usa valores por defecto
repetir_mensaje("Adiós", 3)    # Usa valores dados

# Función que no retorna nada (retorna None por defecto)
def sin_retorno():
    print("No retorno valor alguno")

resultado = sin_retorno()
print("Valor retornado:", resultado)  # Muestra None

# Función con múltiples retornos (tupla)
def operaciones(a, b):
    suma = a + b
    resta = a - b
    return suma, resta     # ✅ Retorna una tupla con dos valores

s, r = operaciones(10, 4)
print("Suma:", s, "Resta:", r)

# Importante: Las funciones deben definirse antes de ser llamadas

# Puedes modificar la definición, parámetros y el cuerpo, pero el nombre debe ser único

# Listas: colecciones ordenadas y modificables
lista = [1, 2, 3]
print("Lista original:", lista)
lista.append(4)           # ✅ Puedes agregar elementos
lista[0] = 10             # ✅ Puedes modificar elementos por índice
print("Lista modificada:", lista)

# Tuplas: colecciones ordenadas e inmutables
tupla = (1, 2, 3)
print("Tupla:", tupla)
# tupla[0] = 10  # ❌ No puedes modificar una tupla (error)

# Sets (conjuntos): colecciones no ordenadas y sin duplicados
conjunto = {1, 2, 3, 2}
print("Conjunto:", conjunto)  # El 2 repetido no aparece dos veces
conjunto.add(4)               # ✅ Puedes agregar elementos
conjunto.remove(1)            # ✅ Puedes eliminar elementos
print("Conjunto modificado:", conjunto)

# Diccionarios: colecciones clave-valor, ordenadas (Python 3.7+)
diccionario = {"nombre": "Ana", "edad": 25}
print("Diccionario:", diccionario)
diccionario["edad"] = 26     # ✅ Modificar valor por clave
diccionario["ciudad"] = "RD" # ✅ Agregar nueva clave-valor
print("Diccionario modificado:", diccionario)


# Clase: plantilla o molde para crear objetos
class Persona:
    def __init__(self, nombre, edad):   # Constructor: inicializa atributos
        self.nombre = nombre             # Atributo público
        self.__edad = edad               # Atributo privado (__ para encapsular)

    # Método público: acceder a atributo privado (Encapsulamiento)
    def get_edad(self):
        return self.__edad

    # Método público: modificar atributo privado
    def set_edad(self, nueva_edad):
        if nueva_edad > 0:
            self.__edad = nueva_edad

    # Método que muestra datos (Abstracción)
    def mostrar_info(self):
        print(f"Nombre: {self.nombre}, Edad: {self.__edad}")

# Herencia: clase Estudiante hereda de Persona
class Estudiante(Persona):
    def __init__(self, nombre, edad, carrera):
        super().__init__(nombre, edad)  # Llama al constructor padre
        self.carrera = carrera            # Atributo específico

    # Polimorfismo: sobrescribir método mostrar_info
    def mostrar_info(self):
        print(f"Estudiante: {self.nombre}, Edad: {self.get_edad()}, Carrera: {self.carrera}")

# Crear objetos (instancias)
persona1 = Persona("Ana", 30)
persona1.mostrar_info()

estudiante1 = Estudiante("Luis", 20, "Ingeniería")
estudiante1.mostrar_info()

# Encapsulamiento: acceso directo no permitido
# print(persona1.__edad)  # ❌ Error: atributo privado
print(persona1.get_edad())  # ✅ Correcto: acceder con método getter
