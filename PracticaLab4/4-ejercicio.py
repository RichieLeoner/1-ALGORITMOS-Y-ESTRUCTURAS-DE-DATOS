# hecho por Richie Rosrio # 2014-1648

# =================== EJERCICIO 4 ===================
# Verificar si la contraseña introducida coincide (sin importar mayúsculas)

contraseña_guardada = "Python123"
contraseña_usuario = input("\nEjercicio 4 - Introduce la contraseña: ")

if contraseña_usuario.lower() == contraseña_guardada.lower():
    print("Contraseña correcta.")
else:
    print("Contraseña incorrecta.")

