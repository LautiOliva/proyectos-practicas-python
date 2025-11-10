from clase import *


def menu():
    print("----- MENU DE OPCIONES -----")
    print("1 - Cargar datos del producto")
    print("2 - Mostrar los datos de todos los tubos ignífugos")
    print("3 - Total de la cantidad por tipo de aplicacion mayor a la que busca")
    print("4 - Buscar por codigo de produccion")
    print("0 - SALIR")


def validar_entre(mensaje, inf, sup):
    num = int(input(mensaje))
    while num < inf or num > sup:
        print("ERROR!!!...Debe estar entre", inf, "y", sup)
        num = int(input(mensaje))
    return num


def validar_mayor_que(mensaje, inf):
    num = int(input(mensaje))
    while num < inf:
        print("ERROR!!!...Debe ser mayor a", inf)
    return num


def mostrar(vec):
    for i in range(len(vec)):
        print(vec[i])


# ----------------------------------------------------------------------
# OPCION 1
def cargar_datos(vec):
    for i in range(len(vec)):
        vec[i] = producto()


# ----------------------------------------------------------------------
# OPCION 2
def ordenar_may_men(vec):
    for i in range(len(vec) - 1):
        for j in range(i + 1, len(vec)):
            if vec[i].diametro < vec[j].diametro:
                vec[i], vec[j] = vec[j], vec[i]


def mostrar_ignifugos(vec):
    ordenar_may_men(vec)
    acum = 0
    cont = 0
    for i in range(len(vec)):
        if vec[i].ignifugo == 1:
            cont += 1
            acum += vec[i].cant_gramos
            print(vec[i])
    prom = promedio(acum, cont)

    print("EL promedio total de la cantidad total usada de PVC es: ", prom)


def promedio(total, cantidad):
    if cantidad == 0:
        return -1
    else:
        prom = total // cantidad
    return prom


# ----------------------------------------------------------------------
# OPCION 3
def cant_por_tipo(vec, cant):
    vec_acum = [0] * 20
    for i in range(len(vec)):
        pos = vec[i].tipo_aplicacion - 1
        vec_acum[pos] += 1

    for j in range(len(vec_acum)):
        if vec_acum[j] > cant:
            print("La cantidad por tipo de aplicacion", j + 1, "es:", vec_acum[j])


# ----------------------------------------------------------------------
# OPCION 4
def buscar_por_cod_prod(vec, codigo):
    for i in range(len(vec)):
        if vec[i].codigo == codigo:
            return vec[i].tipo_aplicacion, vec[i].diametro
    return -1


def principal():
    vec = []

    op = -1

    while op != 0:
        menu()
        op = validar_entre("Ingrese una opcion: ", 0, 4)

        if op == 0:
            print("FIN DEL PROGRAMA")
        elif op == 1:
            n = validar_mayor_que("Ingrese la cantidad de productos que desea cargar: ", 0)
            vec = [None] * n
            cargar_datos(vec)
            print("DATOS CARGADOS\n")

        if len(vec):
            if op == 2:
                print("Los productos ignifugos son:")
                mostrar_ignifugos(vec)
            elif op == 3:
                a = validar_mayor_que("Ingrese para buscar que sean mayor a: ", 0)
                cant_por_tipo(vec, a)
            elif op == 4:
                prod = int(input("Ingrese el codigo de producto a buscar: "))
                tipo, diametro = buscar_por_cod_prod(vec, prod)
                if buscar_por_cod_prod(vec, prod) == -1:
                    print("EL CODIGO INGRESADO NO EXISTE")
                else:
                    print("EL tipo es:", tipo, "y su diametro:", diametro)
        else:
            print("PRIMERO DEBE CARGAR LOS DATOS")


if __name__ == '__main__':
    principal()
