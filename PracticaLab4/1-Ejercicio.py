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

