# hecho por Richie Rosrio # 2014-1648

# =================== EJERCICIO 3 ===================
# Verificar si el tercer número es el resto de la división de los dos primeros

x = int(input("\nEjercicio 3 - Ingrese el primer número: "))
y = int(input("Ingrese el segundo número: "))
z = int(input("Ingrese el tercer número: "))

if y != 0 and x % y == z:
    print("El tercer número es el resto de la división de los dos primeros.")
else:
    print("El tercer número NO es el resto de la división.")

