# ===============================
#   Hella por: Richie Rosario # 2014-1648
# ===============================

# ===== EJERCICIOS DE BUCLES =====

# 1. Mostrar una palabra 10 veces
palabra = input("1. Escribe una palabra: ")
for i in range(10):
    print(palabra)

# 2. Imprimir palabra carácter por carácter
palabra = input("\n2. Escribe una palabra para mostrar letra por letra:\n ")
for letra in palabra:
    print(letra)

# 3. Cuenta atrás desde un número hasta cero
numero = int(input("\n3. Introduce un número entero positivo: "))
for i in range(numero, -1, -1):
    print(i, end=", " if i > 0 else "\n")

# 4. Triángulo rectángulo con asteriscos
altura = int(input("\n4. Introduce un número para la altura del triángulo:\n "))
for i in range(1, altura + 1):
    print("*" * i)


# ===== EJERCICIOS DE DICCIONARIOS =====

# 1. Información personal en diccionario
print("\n5. Información personal en un diccionario:")
nombre = input("Nombre: ")
edad = input("Edad: ")
direccion = input("Dirección: ")
telefono = input("Teléfono: ")
persona = {"nombre": nombre, "edad": edad, "dirección": direccion, "teléfono": telefono}
print(f"{persona['nombre']} tiene {persona['edad']} años, vive en {persona['dirección']} y su número de teléfono es {persona['teléfono']}.")

# 2. Compra de frutas
print("\n6. Compra de frutas y cálculo de precio:")
frutas = {"plátano": 1.35, "manzana": 0.80, "pera": 0.85, "naranja": 0.70}
fruta = input("¿Qué fruta quieres comprar? ").lower()
kilos = float(input("¿Cuántos kilos quieres? "))
if fruta in frutas:
    total = frutas[fruta] * kilos
    print(f"Total a pagar: ${total:.2f}")
else:
    print("Esta fruta no está en la lista.")

# 3. Créditos de asignaturas
print("\n7. Créditos por asignatura:")
asignaturas = {"Matemáticas": 5, "Física": 4, "Química": 6, "Lengua": 3}
total_creditos = 0
for asignatura, creditos in asignaturas.items():
    print(f"{asignatura} tiene {creditos} créditos.")
    total_creditos += creditos
print(f"Total de créditos del curso: {total_creditos}")

# 4. Diccionario dinámico
print("\n8. Agregar datos a un diccionario dinámico:")
persona = {}
while True:
    clave = input("Introduce el tipo de dato (nombre, edad, etc.) o escribe 'salir' para terminar: \n")
    if clave.lower() == "salir":
        break
    valor = input(f"Introduce el valor para {clave}: ")
    persona[clave] = valor
    print("Diccionario actualizado:", persona)

# 5. Traductor español-inglés

entrada = input("\n9. Ingrese pares de palabras en formato español:inglés, separados por comas: \n")
pares = entrada.split(',')
traductor = {}

for par in pares:
    if ':' in par:
        esp, ing = par.split(':')
        traductor[esp.strip()] = ing.strip()

frase = input("Ingrese una frase en español para traducir: ")
palabras = frase.split()
traduccion = []

for palabra in palabras:
    traduccion.append(traductor.get(palabra, palabra))

print(" ".join(traduccion))

# ===== EJERCICIOS DE LISTAS / ARREGLOS =====

# 6. Arreglo de múltiplos
print("\n10. Arreglo con múltiplos:")
def rellenar_array(tamaño, multiplo):
    return [multiplo * (i + 1) for i in range(tamaño)]

def mostrar_array(arr):
    print("Arreglo:", arr)

tamaño = int(input("Introduce el tamaño del arreglo: "))
multiplo = int(input("Introduce el número base para múltiplos: "))
array = rellenar_array(tamaño, multiplo)
mostrar_array(array)

# 7. Nombres y longitudes
print("\n11. Nombres y sus longitudes:")
tamaño = int(input("¿Cuántos nombres vas a ingresar? "))
nombres = []
longitudes = []
for _ in range(tamaño):
    nombre = input("Introduce un nombre: ")
    nombres.append(nombre)
    longitudes.append(len(nombre))
print("Nombres:", nombres)
print("Longitudes:", longitudes)

# 8. Número más grande en lista
print("\n12. Número más grande en una lista:")
lista_numeros = [int(x) for x in input("Introduce números separados por espacios: ").split()]
mayor = max(lista_numeros)
print("El número más grande es:", mayor)

# 9. Tabla de multiplicar
print("\n13. Tabla de multiplicar:")
numero = int(input("Introduce un número para ver su tabla de multiplicar:\n "))
for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")
