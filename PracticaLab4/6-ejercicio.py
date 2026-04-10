# hecho por Richie Rosrio # 2014-1648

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