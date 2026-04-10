# Hecho por: Richie Rosrio # 2014-1648

# Ejercicio 1: Pedir nombre y saludar
# Tema: Entrada de datos, impresión de texto
nombre = input("1. ¿Cuál es tu nombre? ")
print(f"¡Hola {nombre}!")

# Ejercicio 2: Perímetro y área de rectángulo con lados 4 y 6
# Tema: Variables, operaciones matemáticas
lado1 = 4
lado2 = 6
perimetro_rect_fijo = 2 * (lado1 + lado2)
area_rect_fijo = lado1 * lado2
print("\n2. Rectángulo con lados 4 y 6:")
print(f"Perímetro: {perimetro_rect_fijo} metros")
print(f"Área: {area_rect_fijo} metros cuadrados")

# Ejercicio 3: Mostrar una cadena almacenada
# Tema: Variables de texto
mensaje = "¡Programación Python – Inteligencia Artificial!"
print("\n3. Mensaje guardado:")
print(mensaje)

# Ejercicio 4: Cuadrado - Perímetro y área con valor ingresado
# Tema: Entrada de datos, operaciones
lado_cuadrado = float(input("\n4. Introduce el lado del cuadrado: "))
perimetro_cuadrado = 4 * lado_cuadrado
area_cuadrado = lado_cuadrado ** 2
print(f"Perímetro: {perimetro_cuadrado}")
print(f"Área: {area_cuadrado}")

# Ejercicio 5: Rectángulo - Perímetro y área con lados ingresadoss
# Tema: Entrada de datos, operaciones
ladoA = float(input("\n5. Introduce el primer lado del rectángulo: "))
ladoB = float(input("Introduce el segundo lado del rectángulo: "))
perimetro_rect_user = 2 * (ladoA + ladoB)
area_rect_user = ladoA * ladoB
print(f"Perímetro: {perimetro_rect_user}")
print(f"Área: {area_rect_user}")

# Ejercicio 6: Residue de una división
# Tema: Operadores aritméticos (módulo)
num1 = int(input("\n6. Introduce el primer número: "))
num2 = int(input("Introduce el segundo número: "))
residuo = num1 % num2
print(f"El residuo de {num1} dividido entre {num2} es: {residuo}")

# Ejercicio 7: Área de un triángulo
# Tema: Fórmula geométrica, entrada de datos
base = float(input("\n7. Introduce la base del triángulo: "))
altura = float(input("Introduce la altura del triángulo: "))
area_triangulo = (base * altura) / 2
print(f"Área del triángulo: {area_triangulo}")
