from claseLimpieza import *


def menu():
    print("------ MENU DE OPCIONES ------")
    print("1 - Cargar el arreglo pedido con los datos de los n trabajos.")
    print("2 -  Mostrar todos los datos de todos los trabajos, en un listado ordenado de mayor a menor según los "
          "importes a cobrar.")
    print("3 - Determinar y mostrar los datos del trabajo que tenga la mayor cantidad de personal afectado")
    print("4 - Determinar si existe un trabajo cuya descripción sea igual a d, siendo d un valor que se carga "
          "por teclado")
    print("5 - Determinar y mostrar la cantidad de trabajos por tipo.")
    print("6 - SALIR")


def validar_entre(mensaje, sup, inf):
    num = int(input(mensaje))

    while num < sup or num > inf:
        print("ERROR!!!")
        num = int(input(mensaje))

    return num


def validar_mayor_que(mensaje, inf):
    num = int(input(mensaje))

    while num < inf:
        print("EL NUMUERO TIENE QUE SER MAYOR A", inf)
        num = int(input(mensaje))

    return num


# ----------------------------------------------------------------------------------------------------------------------
# OPCION 1
def cargar_servicios(vec):
    for i in range(len(vec)):
        vec[i] = servicio_limpieza()


# ----------------------------------------------------------------------------------------------------------------------
# OPCION 2
def ordenar_mayor_menor(vec):
    for i in range(len(vec) - 1):
        for j in range(i + 1, len(vec)):
            if vec[i].importe < vec[j].importe:
                vec[i], vec[j] = vec[j], vec[i]


def mostrar(vec):
    for i in range(len(vec)):
        print(vec[i])


# ----------------------------------------------------------------------------------------------------------------------
# OPCION 3

def serv_con_mayor_personal(vec):
    pos = ''
    may = None
    for i in range(len(vec)):
        if may is None or vec[i].personal > may:
            may = vec[i].personal
            pos = vec[i]
    return pos


# ----------------------------------------------------------------------------------------------------------------------
# OPCION 4
def buscar_nombre(vec, d):
    for i in range(len(vec)):
        if vec[i].servicio == d:
            return vec[i]
    return -1


# ----------------------------------------------------------------------------------------------------------------------
# OPCION 5
def acumular_por_tipo(vec, acum):
    for i in range(len(vec)):
        pos = vec[i].tipo
        acum[pos] += 1


def mostrar_por_tipo(vec):
    for i in range(len(vec)):
        print("La cantidad de tipo", i, "es: ", vec[i])


def principal():
    vec = []
    op = -1
    while op != 6:
        menu()
        op = validar_entre("Ingrese una opcion: ", 1, 6)

        if op == 6:
            print("------ FIN DEL PROGRAMA ------")

        elif op == 1:
            n = validar_mayor_que("Ingrese la cantidad de servicios que desea cargar: ", 0)
            vec = [None] * n
            cargar_servicios(vec)

        if len(vec) != 0:
            if op == 2:
                ordenar_mayor_menor(vec)
                mostrar(vec)
            elif op == 3:
                pto_3 = serv_con_mayor_personal(vec)
                print(pto_3)
            elif op == 4:
                d = int(input("Ingrese la descripcion del trabajo que desea buscar (1 al 100): "))
                pto_4 = buscar_nombre(vec, d)
                if pto_4 == -1:
                    print("NO EXISTE ESA DESCRIPCION")
                else:
                    print(pto_4)
            elif op == 5:
                vec_acum = [0] * 4
                acumular_por_tipo(vec, vec_acum)
                mostrar_por_tipo(vec_acum)

        else:
            print("Primero cargue cuantos servicios desea cargar")


if __name__ == '__main__':
    principal()
