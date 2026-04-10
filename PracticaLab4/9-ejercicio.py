# hecho por Richie Rosrio # 2014-1648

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







# sueldo_base = 960000
# años = int(input(" Ingrese los años en la empresa: "))
#
# if años > 15:
#     aumento = 0.20
# elif 5 < años <= 11:
#     aumento = 0.10
# elif 3 < años <= 5:
#     aumento = 0.08
# else:
#     aumento = 0.05
#
# sueldo_final = sueldo_base + (sueldo_base * aumento)
# print("El sueldo final con aumento es:", sueldo_final)
