# 1. Sumar todos los números de una lista
def sumar_lista(lista):
    suma = sum(lista)
    print("Suma total:", suma)

sumar_lista([2, 4, 6, 8])

# 2. Multiplicar todos los números de una lista
def multiplicar_lista(lista):
    resultado = 1
    for num in lista:
        resultado *= num
    print("Multiplicación total:", resultado)

multiplicar_lista([2, 3, 4])

# 3. Imprimir una cadena al revés
def cadena_al_reves(cadena):
    print("Cadena al revés:", cadena[::-1])

cadena_al_reves("Hola Mundo")

# Hecho por Richie Rosario #2014-168