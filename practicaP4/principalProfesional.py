from claseProfesional import *
import pickle


def menu():
    print("----- MENU DE OPCIONES -----")
    print("1- ")
    print("2- ")
    print("3- ")
    print("4- ")
    print("5- ")
    print("6- ")
    print("7- ")
    print("0- SALIR")
    print("----------------------------------------------------------------")


def validar_entre(mensaje, inf, sup):
    num = int(input(mensaje))

    while num < inf or num > sup:
        print(f"ERROR debe estar entre {inf} y {sup}")
        num = int(input(mensaje))
    return num


def validar_mayor_que(mensaje, inf):
    num = int(input(mensaje))
    while num < inf:
        print(f"ERROR debe ser mayor a {inf}")
        num = int(input(mensaje))
    return num


# ------------------------------------------------------------------------------------------------
# OPCION 1
def cargar_datos(vec, cantidad):
    for i in range(cantidad):
        profecional = profecionales()
        gurdar_ordenados(vec, profecional)


def gurdar_ordenados(vec, reg):
    izq, der = 0, len(vec) - 1
    pos = 0
    while izq <= der:
        c = (izq + der) // 2
        if vec[c].dni == reg.dni:
            pos = c
            break
        if reg.dni < vec[c].dni:
            der = c - 1
        else:
            izq = c + 1

    if izq > der:
        pos = izq
    vec[pos:pos] = [reg]


# ------------------------------------------------------------------------------------------------
# OPCION 2
def mostrar(vec):
    for i in vec:
        print(i)


# ------------------------------------------------------------------------------------------------
# OPCION 3
def buscar_por_dni(vec, dni):
    izq, der = 0, len(vec) - 1
    while izq <= der:
        c = (izq + der) // 2
        if vec[c].dni == dni:
            return vec[c]

        if dni < vec[c].dni:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        return -1


def principal():
    op = -1
    vec = []
    while op != 0:
        menu()
        op = validar_entre("Ingrese una opcion: ", 0, 7)
        if op == 1:
            n = validar_mayor_que("Ingrese cuantas peliculas quiere registrar: ", 0)
            cargar_datos(vec, n)
        elif op in [2, 3, 4, 6, 7] and len(vec) == 0:
            print("Primero debe cargar las peliculas")
        elif op == 2:
            mostrar(vec)
        elif op == 3:
            buscar_dni = int(input("Ingrese dni a buscar: "))
            res = buscar_por_dni(vec, buscar_dni)
            if res == -1:
                print("EL DNI NO EXISTE")
            else:
                importe = float(input("Ingrese la cantidad de importe que tiene que tener: "))
                print(res)
                if res.importe < importe:
                    print("Importe desactualizado")


if __name__ == '__main__':
    principal()
