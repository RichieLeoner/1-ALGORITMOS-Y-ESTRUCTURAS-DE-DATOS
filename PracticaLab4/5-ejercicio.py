# hecho por Richie Rosrio # 2014-1648

# =================== EJERCICIO 5 ===================
# Dividir dos números y evitar la división por cero

num1 = float(input("\nEjercicio 5 - Ingrese el numerador: "))
num2 = float(input("Ingrese el denominador: "))

if num2 == 0:
    print("Error: No se puede dividir entre cero.")
else:
    print("El resultado de la división es:", num1 / num2)

