from claseCaso import *
import os.path
import pickle


def menu():
    print("------------ MENU DE OPCIONES ------------")
    print("1- Cargaos los datos desde el archivo de texto")
    print("2- Mostrar los casos que sean diferentes al tribunal a ingresar")
    print("3- Buscar si existe un caso con descripcion a ingresar")
    print("4- Crear archivo con los casos tipo de asunto 3 o 4 y con un monto menor a ingresar")
    print("5- Mostrar los casos que se guardaron en el archivo")
    print("0- Salir")
    print("--------------------------------------------------------------------")


def validar_mayor_que(mensaje, inf):
    num = int(input(mensaje))

    while num <= inf:
        print(f"ERROR.... Debe ser mayor a {inf}")
        num = int(input(mensaje))
    return num


def validar_entre(mensaje, inf, sup):
    num = int(input(mensaje))

    while num < inf or num > sup:
        print(f"ERROR... Debe estar entre {inf} y {sup}")
        num = int(input(mensaje))
    return num


# -------------------------------------------------------------------------------------------
# OPCION 1
def cargar_casos(archivo, vec):
    if not os.path.exists(archivo):
        print(f"EL ARCHIVO {archivo} NO EXISTE")
        return
    m = open(archivo, "rt")

    for casos in m:
        caso = casos.split(",")

        nro_identificacion = int(caso[0])
        descripcion = caso[1]
        monto = round(float(caso[2]), 2)
        tipo_asunto = int(caso[3])
        tribunal = int(caso[4])
        reg = Caso(nro_identificacion, descripcion, monto, tipo_asunto, tribunal)
        guardar_ordenados(vec, reg)
    m.close()


def guardar_ordenados(vec, reg):
    izq, der = 0, len(vec) - 1
    pos = 0

    while izq <= der:
        c = (izq + der) // 2
        if vec[c].numero_identificacion == reg.numero_identificacion:
            pos = c
            break
        if reg.numero_identificacion < vec[c].numero_identificacion:
            der = c - 1
        else:
            izq = c + 1

    if izq > der:
        pos = izq
    vec[pos:pos] = [reg]


# -------------------------------------------------------------------------------------------
# OPCION 2
def mostrar_casos_por_tribunal(vec, tribunal):
    for caso in vec:
        if caso.tribunal != tribunal:
            print(caso)


# -------------------------------------------------------------------------------------------
# OPCION 3
def buscar_por_descrpcion(vec, descrpcion):
    for caso in vec:
        if caso.descripcion == descrpcion:
            return caso
    return -1


# -------------------------------------------------------------------------------------------
# OPCION 4
def crear_archivo(archivo, vec, monto):
    m = open(archivo, "wb")

    for caso in vec:
        if (caso.tipo_asunto == 3 or caso.tipo_asunto == 4) and caso.monto < monto:
            pickle.dump(caso, m)
    m.close()


# -------------------------------------------------------------------------------------------
# OPCION 5
def mostrar_archivo_casos(archivo):
    if not os.path.exists(archivo):
        print(f"ERROR EL ARCHIVO {archivo} NO EXISTE")
        return
    m = open(archivo, "rb")
    tam = os.path.getsize(archivo)
    cant = 0
    while m.tell() < tam:
        cant += 1
        caso = pickle.load(m)
        print(caso)
    print(f"La cantidad de casos cargados fueron {cant}")


# -------------------------------------------------------------------------------------------

def principal():
    ft = "casos.csv"
    fd = "casos.dat"
    vec = []
    op = - 1
    while op != 0:
        menu()
        op = validar_entre("Ingrese un opcion: ", 0, 5)
        if op == 0:
            print("FIN DEL PROGRAMA")
        elif op == 1:
            cargar_casos(ft, vec)
            print("CASOS CARGADOS")
        elif op in [2, 3, 4] and len(vec) == 0:
            print("PRIMERO DEBE CARGAR LOS CASOS")
        elif op == 2:
            t = int(input("Ingrese el tribunal que no quiere mostrar: "))
            mostrar_casos_por_tribunal(vec, t)
        elif op == 3:
            des = input("Ingrese la descripcion que esta buscando: ")
            existe = buscar_por_descrpcion(vec, des)
            if existe == -1:
                print(f"El caso con la descrpcion {des} no existe")
            else:
                print(existe)
        elif op == 4:
            monto_caso = float(input("Ingrese el monto para cargar los casos con menor monto al ingresado: "))
            crear_archivo(fd, vec, monto_caso)
            print("ARCHIVO CREADO")
        elif op == 5:
            if os.path.exists(fd):
                mostrar_archivo_casos(fd)
            else:
                print("Primero debe cargar los casos")


if __name__ == '__main__':
    principal()
