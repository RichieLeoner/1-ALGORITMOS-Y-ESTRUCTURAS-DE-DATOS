# hecho por Richie Rosrio # 2014-1648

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

edad = int(input("\nEjercicio 6 - Ingrese la edad del cliente: "))

if edad < 5:
    precio = 0
elif 5 <= edad <= 18:
    precio = 300
else:
    precio = 400

print(f"El precio de la entrada es: ${precio}")

# =================== EJERCICIO 7 ===================
# Mostrar menú y validar opción ingresada

print("\nEjercicio 7 - MENÚ de opción\n1. Archivo\n2. Buscar\n3. Salir")
opcion = input("Seleccione una opción: ")

if opcion == "1":
    print("Ha seleccionado Archivo")
elif opcion == "2":
    print("Ha seleccionado Buscar")
elif opcion == "3":
    print("Ha seleccionado Salir")
else:
    print("Opción no válida. Por favor seleccione 1, 2 o 3.")


# =================== EJERCICIO 8 ===================
# Verificar si dos números del 1 al 5 son primos

primos = [2, 3, 5]

# Pedir los dos números
n1 = int(input("\nEjercicio 8 - Ingrese el primer número (1-5): "))
n2 = int(input("Ingrese el segundo número (1-5): "))

# Validar rango y verificar si son primos
if 1 <= n1 <= 5 and 1 <= n2 <= 5:
    if n1 in primos and n2 in primos:
        print("Ambos números son primos.")
    elif n1 in primos:
        print(f"Solo {n1} es primo.")
    elif n2 in primos:
        print(f"Solo {n2} es primo.")
    else:
        print("Ninguno de los dos es primo.")
else:
    print("Error: los números deben estar entre 1 y 5.")

# =================== EJERCICIO 9 ===================
# Calcular sueldo con aumento según años trabajados
""" 
Este programa calcula el sueldo anual de un trabajador basado en su antigüedad
en la empresa, aplicando diferentes porcentajes de aumento según los años de servicio.
"""
sueldo_base = 960000
antiguedad = int(input("\nEjercicio 9 -Ingrese los años de antigüedad en la empresa: "))

if antiguedad > 15:
    aumento = 0.20
elif 5 < antiguedad <= 11:
    aumento = 0.10
elif 3 < antiguedad <= 5:
    aumento = 0.08
else:
    aumento = 0.05

sueldo_final = sueldo_base * (1 + aumento)
print(f"Su sueldo anual es: ${sueldo_final:,.2f}")

