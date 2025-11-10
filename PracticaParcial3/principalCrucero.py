from claseCrucero import *


def menu():
    print("----- MENU DE OPCIONES -----")
    print("1 - ")
    print("2 - ")
    print("3 - ")
    print("4 - ")
    print("5 - ")
    print("0 - SALIR")


def validar_entre(mensaje, inf, sup):
    op = int(input(mensaje))
    while op < inf or op > sup:
        print("Error!!!")
        op = int(input(mensaje))

    return op


def mayor_que(mensaje, sup):
    num = int(input(mensaje))

    while num < sup:
        print("Error!!! Cargue de vuelta el numero")
        num = int(input(mensaje))
    return num


def mostrar_vec(vec):
    for i in range(len(vec)):
        print(vec[i])


# ---------------------------------------------------------------------------
# PUNTO 1
def cargar_datos(vec):
    for i in range(len(vec)):
        vec[i] = venta_pasaje()


# ---------------------------------------------------------------------------
# PUNTO 2

def ordenar_vec_may_men(vec):
    for i in range(len(vec) - 1):
        for j in range(i + 1, len(vec)):
            if vec[i].monto < vec[j].monto:
                vec[i], vec[j] = vec[j], vec[i]


def destino(vec):
    destinos = 'Bahamas', 'Bermudas', 'Puerto Rico', 'República Dominicana'
    for i in range(len(vec)):
        pos = vec[i].cod_destino - 100
        vec[i].cod_destino = destinos[pos]


# ---------------------------------------------------------------------------
# PUNTO 3

def recaudacion_por_clase(vec, vec_acum):
    for i in range(len(vec)):
        pos = vec[i].cod_clase - 1
        vec_acum[pos] += vec[i].monto

    mostrar_may(vec_acum)


def mostrar_may(vec_acum):
    for i in range(len(vec_acum)):
        if vec_acum[i] > 0:
            print("La recaudacion de la clase", (i + 1), "fue de:", vec_acum[i])


def clase_mayor_monto(vec_acum):
    pos = 0
    may = None
    for i in range(len(vec_acum)):
        if may is None or vec_acum[i] > may:
            may = vec_acum[i]
            pos = i

    return pos + 1


# ---------------------------------------------------------------------------
# PUNTO 4
def promedio_clase_3(vec):
    acum = 0
    cont = 0
    for i in range(len(vec)):
        if vec[i].cod_clase == 3:
            acum += vec[i].monto
            cont += 1

    return promedio(acum, cont)


def promedio(acum, cont):
    if cont != 0:
        prom = acum / cont
        return prom
    else:
        return -1


def clase_3(vec):
    prom = promedio_clase_3(vec)
    for i in range(len(vec)):
        if vec[i].cod_clase == 3 and vec[i].monto >= prom:
            print(vec[i])


# ---------------------------------------------------------------------------
# PUNTO 5
def mostrar_por_pasaporte(vec, pasaporte):
    for i in range(len(vec)):
        if vec[i].pasaporte == pasaporte:
            return "Pasajero " + vec[i].nombre + " ,por favor concurrir a atencion al clinte"
        else:
            return "No existe ese pasaporte"


def principal():
    vec = []
    op = -1

    while op != 0:
        menu()
        op = validar_entre("Ingrese un opcion: ", 0, 5)

        if op == 0:
            print("------ FIN DEL PROGRAMA ------")
        if op == 1:
            n = mayor_que("Ingrse cuantos pasajes desea cargar: ", 0)
            vec = [None] * n
            cargar_datos(vec)
            mostrar_vec(vec)
        if len(vec) != 0:
            if op == 2:
                ordenar_vec_may_men(vec)
                destino(vec)
                mostrar_vec(vec)
            elif op == 3:
                vec_acum = [0] * 10
                recaudacion_por_clase(vec, vec_acum)
                may = clase_mayor_monto(vec_acum)
                print("La clase con mayor monto fue la clase:", may)
            elif op == 4:
                clase_3(vec)
            elif op == 5:
                pasport = input("Ingrese el pasaporte que desea buscar: ")
                res_5 = mostrar_por_pasaporte(vec, pasport)
                print(res_5)
        else:
            print("\nPrimero debe cargar los pasajes\n")


if __name__ == '__main__':
    principal()
