from claseEmpleo import *
import os.path
import pickle


def menu():
    print("----- MENU DE OPCIONES ------")
    print("1- Cargar empleos")
    print("2- Mostrar empleos con cuidad entre 0 y 10")
    print("3- Contar empleos por cuidad y tipo")
    print("4- Crear archivo con los empleos mayores al monto a ingresar y por cuidad menores de 15")
    print("5- Mostrar archivo")
    print("0- SALIR")
    print("----------------------------------------------------------")


def validar_entre(mensaje, inf, sup):
    num = int(input(mensaje))
    while num < inf or num > sup:
        print(f"ERROR DEBE ESTAR EN {inf} Y {sup}")
        num = int(input(mensaje))
    return num


def valida_mayor_que(mensaje, inf):
    num = int(input(mensaje))
    while num < inf:
        print(f"ERROR DEBE SER MAYOR A {inf}")
        num = int(input(mensaje))
    return num


# ----------------------------------------------------------------------------------
# OPCION 1
def cargar_empleos(vec, n):
    if not os.path.exists("empleos.csv"):
        print("EL ARCHIVO empleos.csv no existe")
        return
    m = open("empleos.csv", "rt")
    for i in range(n):
        empleos = m.readline()
        empleo = empleos.split(",")
        if empleos == "":
            break

        nro_identificacion = int(empleo[0])
        descripcion = empleo[1]
        monto = round(float(empleo[2]), 2)
        cuidad_empleo = int(empleo[3])
        tipo = int(empleo[4])
        reg = Empleo(nro_identificacion, descripcion, monto, cuidad_empleo, tipo)
        gurdar_ordenados_menor_mayor(vec, reg)
    m.close()


def gurdar_ordenados_menor_mayor(vec, reg):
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


# ----------------------------------------------------------------------------------
# OPCION 2
def mostar_por_cuidad(vec):
    for i in range(len(vec)):
        if 0 <= vec[i].cuidad <= 10:
            print(vec[i])


# ----------------------------------------------------------------------------------
# OPCION 3
def contar_por_cuidad_tipo(vec):
    matriz = [[0] * 20 for i in range(30)]

    for i in range(len(vec)):
        fila = vec[i].cuidad
        colum = vec[i].tipo

        matriz[fila][colum] += 1

    return matriz


def mostar_mat(mat, rango_inf, rango_sup):
    for i in range(len(mat)):
        for j in range(len(mat[i])):
            if mat[i][j] < rango_inf or mat[i][j] > rango_sup:
                print(f"CUIDAD :{i} - TIPO: {j}: {mat[i][j]}")


# ----------------------------------------------------------------------------------
# OPCION 4
def crear_archivo(vec, monto):
    m = open("empleos.dat", "wb")

    for i in range(len(vec)):
        if vec[i].monto_pagar > monto and vec[i].tipo < 15:
            pickle.dump(vec[i], m)
    m.close()


# ----------------------------------------------------------------------------------
# OPCION 5
def mostar_archivo():
    if not os.path.exists("empleos.dat"):
        print("NO EXISTE EL ARCHIVO empleos.dat")
        return
    m = open("empleos.dat", "rb")
    tam = os.path.getsize("empleos.dat")
    cant = 0
    while m.tell() < tam:
        cant += 1
        empleo = pickle.load(m)
        print(empleo)
    print(f"La cantidad de empleos cargados en el archivo es {cant}")


# ----------------------------------------------------------------------------------
def principal():
    vec = []
    op = -1
    while op != 0:
        menu()
        op = validar_entre("Ingrese una opcion: ", 0, 5)
        if op == 0:
            print("FIN DEL PROGRAMA")
        elif op == 1:
            n = valida_mayor_que("Ingrese cuantos empelos quiere cargar: ", 0)
            cargar_empleos(vec, n)
            print("SE REGISTRARON LOS EMPLEOS")
        elif op in [2, 3, 4] and len(vec) == 0:
            print("PRIMERO DEBE INGRESAR LA OPCION 1")
        elif op == 2:
            mostar_por_cuidad(vec)
        elif op == 3:
            matriz = contar_por_cuidad_tipo(vec)
            a = int(input("Ingrese el primero numero del rango que quiere mostrar: "))
            b = int(input("Ingrese el segundo numero del rango que quiere mostrar: "))
            mostar_mat(matriz, a, b)
        elif op == 4:
            monto_empleo = int(input("Ingrese el monto que tiene que tenes los empleos: "))
            crear_archivo(vec, monto_empleo)
            print("ARCHIVO CREADO")
        elif op == 5:
            if os.path.exists("empleos.dat"):
                mostar_archivo()
            else:
                print("PRIMERO DEBE CARGAR LOS EMPLEOS")


if __name__ == '__main__':
    principal()
