from claseAgro import *


def menu():
    print("----- MENU DE OPCIONES -----")

    print("1 - Cargar el arreglo pedido con los datos de los n trabajos.")
    print("2 - Mostrar todos los datos de todos los trabajos cuya cantidad de personal sea mayor a 3, "
          "en un listado ordenado de mayor a menor según los números de identificación de esos trabajos. ")
    print("3 - Determinar y mostrar la cantidad de trabajos que se ofrecen de cada tipo")
    print("4 - Mostrar los datos de todos los trabajos cuyo importe a cobrar sea mayor al importe "
          "promedio de todos los trabajos del arreglo")
    print("5 - Buscar por identificacion y tipo")
    print("0 - SALIR")


def validar_mayor_que(mensaje, inf):
    num = int(input(mensaje))

    while num < inf:
        print("ERROR... TIENE QUE SER MAYOR A", inf)
        num = int(input(mensaje))
    return num


def validar_entre(mensaje, inf, sup):
    num = int(input(mensaje))

    while num < inf or num > sup:
        print("ERROR!!!")
        num = int(input(mensaje))
    return num


# ---------------------------------------------------------------------------------------------------------------
# OPCION 1

def cargar_datos(vec):
    for i in range(len(vec)):
        vec[i] = servicio()


# ---------------------------------------------------------------------------------------------------------------
# OPCION 2

def ordenar_may_men(vec):
    for i in range(len(vec) - 1):
        for j in range(i + 1, len(vec)):
            if vec[i].identificacion < vec[j].identificacion:
                vec[i], vec[j] = vec[j], vec[i]


def mostrar_personal_tip_tres(vec):
    acum = 0
    for i in range(len(vec)):
        if vec[i].personal > 3:
            print(vec[i])
            acum += vec[i].importe

    return acum


# ---------------------------------------------------------------------------------------------------------------
# OPCION 3

def cant_por_tipo(vec, contador):
    for i in range(len(vec)):
        pos = vec[i].tipo
        contador[pos] += 1
    for j in range(len(contador)):
        if contador[j] > 0:
            print("La cantidad por tipo ", j, "es:", contador[j])


# ---------------------------------------------------------------------------------------------------------------
# OPCION 4
def datos_may_prom(vec):
    cont = 0
    for i in range(len(vec)):
        cont += vec[i].importe

    prom = promedio(cont, len(vec))
    for j in range(len(vec)):
        if vec[j].importe > prom:
            print(vec[j])


def promedio(total, cant):
    prom = 0
    if cant == 0:
        print("No se puede dividir por cero")
    else:
        prom = total / cant
    return prom


# ---------------------------------------------------------------------------------------------------------------
# OPCION 4
def buscar_por_identi_tipo(vec, num, tipo):
    for i in range(len(vec)):
        if vec[i].identificacion == num and vec[i].tipo == tipo:
            return vec[i]
    return -1


def principal():
    vec = []
    op = -1

    while op != 0:
        menu()
        op = validar_entre("Ingrese una opcion: ", 0, 5)

        if op == 0:
            print("---- FIN DEL PROGRAMA ----")

        elif op == 1:
            n = validar_mayor_que("Ingrese cuantos datos quiere cargar: ", 0)
            vec = [None] * n
            cargar_datos(vec)

        if len(vec) != 0:
            if op == 2:
                ordenar_may_men(vec)
                total = mostrar_personal_tip_tres(vec)
                print("El total es:", total)
            elif op == 3:
                vec_cont = [0] * 20
                cant_por_tipo(vec, vec_cont)
            elif op == 4:
                datos_may_prom(vec)
            elif op == 5:
                num = int(input("Ingrese el numero de identificacion que quiere buscar: "))
                t = int(input("Ingrese el tipo que quiere buscar: "))
                pto_cinco = buscar_por_identi_tipo(vec, num, t)
                if pto_cinco == -1:
                    print("NO EXISTE UN REGISTO CON EL NUMERO DE IDENTIFICACION Y TIPO QUE INGRESO")
                else:
                    print(pto_cinco)
        else:
            print("PRIMERO CARGUE LOS DATOS")


if __name__ == '__main__':
    principal()
