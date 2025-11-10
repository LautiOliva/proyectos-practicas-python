import os.path

from claseProductora import *
import pickle


def menu():
    print("----- MENU DE OPCIONES -----")
    print("1- Cargar peliculas")
    print("2- Mostrar peliculas")
    print("3- Buscar peliculas por nombre y modificar su importe")
    print("4- Crear archivo de peliculas que no tengan pais 10 y con una inversion menor a la que ingrese ")
    print("5- Mostrar los datos del archivo")
    print("6- Buscar pelicula por numero de identificacion")
    print("7- Mostar la cantidad mayores a cero de peliculas por tipo y pais")
    print("0- SALIR")
    print("---------------------------------------------------------------")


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


# -----------------------------------------------------------------------------------------------------------------
# OPCION 1
def carga_datos(vec, cantidad):
    for i in range(cantidad):
        pelicula = peliculas()
        guardar_ordenados(vec, pelicula)


def guardar_ordenados(vec, registro):
    izq, der = 0, len(vec) - 1
    pos = 0
    while izq <= der:
        c = (izq + der) // 2
        if vec[c].titulo == registro.titulo:
            pos = c
            break
        if registro.titulo < vec[c].titulo:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        pos = izq
    vec[pos:pos] = [registro]


# -------------------------------------------------------------------------------------------------------------
# OPCION 2
def mostrar_peliculas(vec):
    for i in range(len(vec)):
        print(vec[i])


# ------------------------------------------------------------------------------------------------------------
# OPCION 3
def buscar_pelicula(vec, nom, importe):
    izq, der = 0, len(vec) - 1
    while izq <= der:
        c = (izq + der) // 2
        if vec[c].titulo == nom:
            vec[c].inversion = importe
            return vec[c]
        if nom < vec[c].titulo:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        return -1


# -----------------------------------------------------------------------------------------------------------
# OPCION 4
def crear_archivo(vec, inversion):
    m = open("peliculas.dat", "wb")

    for i in range(len(vec)):
        if vec[i].numero_pais != 10 and vec[i].inversion < inversion:
            pickle.dump(vec[i], m)

    m.close()


# ---------------------------------------------------------------------------------------------------------
# OPCION 5
def mostrar_archivo():
    if not os.path.exists("peliculas.dat"):
        print("NO EXISTE EL ARCHIVO peliculas.dat")
        return

    m = open("peliculas.dat", "rb")
    tam = os.path.getsize("peliculas.dat")
    while m.tell() < tam:
        pelicula = pickle.load(m)
        print(pelicula)
    m.close()


# ---------------------------------------------------------------------------------------------------------
# OPCION 6
def buscar_pelicula_por_numero_identificacion(vec, num):
    for i in range(len(vec)):
        if vec[i].numero_identificacion == num:
            return vec[i]
    return -1


# ---------------------------------------------------------------------------------------------------------
# OPCION 7
def contar_por_tipo_pais(vec):
    matriz = [[0] * 20 for i in range(10)]

    for i in range(len(vec)):
        fila = vec[i].tipo
        colum = vec[i].numero_pais
        matriz[fila][colum] += 1

    return matriz


def mostrar_mayores_cero_matriz(matriz):
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] != 0:
                print(f"Cantidad por tipo {i} y pais {j} es: {matriz[i][j]}")


def principal():
    op = -1
    vec = []
    while op != 0:
        menu()
        op = validar_entre("Ingrese una opcion: ", 0, 7)
        if op == 1:
            n = validar_mayor_que("Ingrese cuantas peliculas quiere registrar: ", 0)
            carga_datos(vec, n)
            print("Se cargaron las peliculas con exito")
        elif op in [2, 3, 4, 6, 7] and len(vec) == 0:
            print("Primero debe cargar las peliculas")
        elif op == 2:
            mostrar_peliculas(vec)
        elif op == 3:
            nombre = input("Ingrese el nombre de la pelicula a buscar: ")
            importe = float(input("Ingrese el monto para modificar en la pelicula que busca: "))
            res_tres = buscar_pelicula(vec, nombre, importe)
            if res_tres == -1:
                print("NO EXISTE LA PELICULA QUE BUSCA")
            else:
                print(res_tres)
        elif op == 4:
            importe_inversion = int(input("Ingrese el numero de inversion al que tiene que tener la pelicula: "))
            crear_archivo(vec, importe_inversion)
        elif op == 5:
            mostrar_archivo()
        elif op == 6:
            nro_identificacion = int(input("Ingrese el numero de identificacion de la pelicula que busca: "))
            res_seis = buscar_pelicula_por_numero_identificacion(vec, nro_identificacion)
            if res_seis == -1:
                print("NO EIXSTE LA PELICULA QUE BUSCA")
            else:
                print(res_seis)
        elif op == 7:
            matriz = contar_por_tipo_pais(vec)
            mostrar_mayores_cero_matriz(matriz)


if __name__ == '__main__':
    principal()
