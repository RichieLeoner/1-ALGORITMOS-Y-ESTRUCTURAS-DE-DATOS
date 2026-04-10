# hecho por Richie Rosrio # 2014-1648

# =================== EJERCICIO 8 ===================
# Verificar si dos números del 1 al 5 son primos
# Lista de números primos del 1 al 5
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



#
#     # Verificar si dos números del 1 al 5 son primos
#
#
# def es_primo(n):
#     return n in [2, 3, 5]
#
#
# n1 = int(input("\nEjercicio 8 - Ingrese un número del 1 al 5: "))
# n2 = int(input("Ingrese otro número del 1 al 5: "))
#
# if es_primo(n1) and es_primo(n2):
#     print("Ambos números son primos.")
# else:
#     print("Uno o ambos números NO son primos.")
