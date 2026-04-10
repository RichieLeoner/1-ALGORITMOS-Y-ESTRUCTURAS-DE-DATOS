# =================== EJERCICIO 1 ===================
# Verificar si dos números son pares o impares

num1 = int(input("Ejercicio 1 - Ingrese el primer número: "))
num2 = int(input("Ingrese el segundo número: "))

if num1 % 2 == 0 and num2 % 2 == 0:
    print("Ambos números son pares.")
elif num1 % 2 != 0 and num2 % 2 != 0:
    print("Ambos números son impares.")
else:
    print("Uno es par y el otro es impar.")

# =================== EJERCICIO 2 ===================
# Verificar si la multiplicación de dos números es igual a un tercero

a = int(input("\nEjercicio 2 - Ingrese el primer número: "))
b = int(input("Ingrese el segundo número: "))
c = int(input("Ingrese el tercer número: "))

if a * b == c:
    print("La multiplicación de los dos primeros es igual al tercero.")
else:
    print("La multiplicación NO es igual al tercero.")

# =================== EJERCICIO 3 ===================
# Verificar si el tercer número es el resto de la división de los dos primeros

x = int(input("\nEjercicio 3 - Ingrese el primer número: "))
y = int(input("Ingrese el segundo número: "))
z = int(input("Ingrese el tercer número: "))

if y != 0 and x % y == z:
    print("El tercer número es el resto de la división de los dos primeros.")
else:
    print("El tercer número NO es el resto de la división.")

# =================== EJERCICIO 4 ===================
# Verificar si la contraseña introducida coincide (sin importar mayúsculas)

contraseña_guardada = "Python123"
contraseña_usuario = input("\nEjercicio 4 - Introduce la contraseña: ")

if contraseña_usuario.lower() == contraseña_guardada.lower():
    print("Contraseña correcta.")
else:
    print("Contraseña incorrecta.")

# =================== EJERCICIO 5 ===================
# Dividir dos números y evitar la división por cero

num1 = float(input("\nEjercicio 5 - Ingrese el numerador: "))
num2 = float(input("Ingrese el denominador: "))

if num2 == 0:
    print("Error: No se puede dividir entre cero.")
else:
    print("El resultado de la división es:", num1 / num2)

# =================== EJERCICIO 6 ===================
# Calcular precio de entrada según la edad

edad = int(input("\nEjercicio 6 - Ingrese su edad: "))

if edad < 5:
    print("Entrada gratuita.")
elif 5 <= edad <= 18:
    print("Debe pagar $300.")
else:
    print("Debe pagar $400.")

# =================== EJERCICIO 7 ===================
# Mostrar menú y validar opción ingresada

print("\nEjercicio 7 - MENÚ\n1. Archivo\n2. Buscar\n3. Salir")
opcion = input("Seleccione una opción (Archivo, Buscar, Salir): ")

if opcion.lower() == "archivo":
    print("Has seleccionado Archivo.")
elif opcion.lower() == "buscar":
    print("Has seleccionado Buscar.")
elif opcion.lower() == "salir":
    print("Has seleccionado Salir.")
else:
    print("Opción no válida.")

# =================== EJERCICIO 8 ===================
# Verificar si dos números del 1 al 5 son primos

def es_primo(n):
    return n in [2, 3, 5]

n1 = int(input("\nEjercicio 8 - Ingrese un número del 1 al 5: "))
n2 = int(input("Ingrese otro número del 1 al 5: "))

if es_primo(n1) and es_primo(n2):
    print("Ambos números son primos.")
else:
    print("Uno o ambos números NO son primos.")

# =================== EJERCICIO 9 ===================
# Calcular sueldo con aumento según años trabajados

sueldo_base = 960000
años = int(input("\nEjercicio 9 - Ingrese los años en la empresa: "))

if años > 15:
    aumento = 0.20
elif 5 < años <= 11:
    aumento = 0.10
elif 3 < años <= 5:
    aumento = 0.08
else:
    aumento = 0.05

sueldo_final = sueldo_base + (sueldo_base * aumento)
print("El sueldo final con aumento es:", sueldo_final)
