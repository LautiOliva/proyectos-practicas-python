def imprimir_detalle_persona(**kwargs):
    print("\nValores recibidos: ")
    for llave, valor in kwargs.items():
        print(f"{llave}: {valor}")

def funcion_recursiva(numero):
    #Caso base
    if numero == 1:
        print(numero, end=" ")
    else:
        funcion_recursiva(numero - 1)
        print(numero, end=" ")

"""imprimir_detalle_persona(nombre='Lautaro', edad=25, cuidad='Cordoba')
imprimir_detalle_persona(nombre='Rocio', edad=22, cuidad="Cordoba", puesto='Cajera')"""
