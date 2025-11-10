from clasePerfu import *


def menu():
    print("----- MENU DE OPCIONES -----\n" +
          "1 - Cargar ventas\n" +
          "2 - \n" +
          "3 - \n" +
          "4 - \n" +
          "5 - \n" +
          "0 - SALIR\n" +
          "----------------------------------------------------------")


def validar_mayor_que(inf, mensaje='Ingrese un numero: \n'):
    num = inf
    while num <= inf:
        num = int(input(mensaje))
        if num <= inf:
            print("Error!!! El numero debe ser mayor que", inf)
    return num


def validar_entre(mensaje, sup, inf):
    n = int(input(mensaje))

    while n < sup or n > inf:
        print("ERROR!!!...RANGO NO ACEPTADO... tiene que estar entre " + str(sup), "y " + str(inf))
        n = int(input(mensaje))
    return n


# -----------------------------------------------------------------------------------------------------------
# OPCION 1
def cargar_ventas(vec):
    for i in range(len(vec)):
        vec[i] = ventas()

def mostrar(vec):
    for i in range(len(vec)):
        print(vec[i])


# -----------------------------------------------------------------------------------------------------------
# OPCION 2

def ordenar(vec):
    for i in range(len(vec) - 1):
        for j in range(i + 1, len(vec)):
            if vec[i].apellido < vec[j].apellido:
                vec[i], vec[j] = vec[j], vec[i]


def buscar_ventas(vec, importe, factura):
    for i in range(len(vec)):
        if vec[i].importe > importe and vec[i].tipo_factura != factura:
            print(vec[i])


def mostrar(vec):
    for i in range(len(vec)):
        print(vec[i])


# -----------------------------------------------------------------------------------------------------------
# OPCION 3
def importe_total(vec, tip_perfume):
    acum_vec = [0] * 17
    for i in range(len(vec)):
        acum_vec[vec[i].tipo_perfume - 1] += vec[i].importe
    return acum_vec[tip_perfume]


# -----------------------------------------------------------------------------------------------------------
# OPCION 4
def buscar(vec):
    for i in range(len(vec)):
        if 5 <= vec[i].tipo_perfume <= 12 and vec[i].tipo_factura != "C":
            print(vec[i])


# -----------------------------------------------------------------------------------------------------------
# OPCION 5

def buscar_venta(vec, factura, importe):
    for i in range(len(vec)):
        if vec[i].numero_factura == factura and vec[i].importe < importe:
            return vec[i]
    return -1


def principal():
    op = -1
    vec = []

    while op != 0:
        menu()
        op = validar_entre("Ingrese una opcion: ", 0, 5)
        if op == 1:
            n = validar_mayor_que(0, "Ingrese la cantidad de ventas a cargar: ")
            vec = [None] * n
            cargar_ventas(vec)
            mostrar(vec)
            print("DATOS CARGADOR\n")

        if len(vec) >= 0:
            if op == 2:
                x = int(input("Buscar las ventas con importe mayor a: "))
                t = input("Ingrese el tipo de factura que no quiere mostrar: ")
                ordenar(vec)
                buscar_ventas(vec, x, t)
            elif op == 3:
                z = int(input("Ingrese el tipo de perfume a buscar: "))
                res = importe_total(vec, z - 1)
                print(res)
            elif op == 4:
                if buscar(vec) == -1:
                    print("No existe")
                else:
                    buscar(vec)

            elif op == 5:
                n = int(input("Ingrese el numero de factura que quiere probar: "))
                t = float(input("Ingrese el importe de la factura: "))
                pto_5 = buscar_venta(vec, n, t)
                if pto_5 == -1:
                    print("NO EXISTE")
                else:
                    print(pto_5)

            elif op == 0:
                print("----- FIN DEL PROGRAMA -----")
        else:
            if len(vec) == 0:
                print("----- PRIMERO CARGUE LOS DATOS DE LAS VENTAS -----")


if __name__ == '__main__':
    principal()
