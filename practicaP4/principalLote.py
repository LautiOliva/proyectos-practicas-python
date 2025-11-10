from Lote import *
import random
import pickle
import os.path


def menu():
    print("---- MENU DE OPCIONES -----")
    print("1- Cargar lotes")
    print("2- Mostrar lotes")
    print("3- Mostar el monto total de los lotes segun la manzana y orientacion")
    print("4- Crear un archivo con numero de lote")
    print("5- Mostrar los datos del archivo y su promedio del monto total de los datos")
    print("0- SALIR")


def validar_mayor_que(mensaje, inf):
    num = int(input(mensaje))

    while num < inf:
        print(f"ERROR... DEBE SER MAYOR A {inf}")
        num = int(input(mensaje))
    return num


def validar_entre(mensaje, inf, sup):
    num = int(input(mensaje))

    while num < inf or num > sup:
        print(f"ERROR... DEBE ESTAR ENTRE {inf} y {sup}")
        num = int(input(mensaje))

    return num


# ----------------------------------------------------------------------------------------------------------------
# PUNTO 1

def cargar_datos(vec, n):
    nombres = "Mica", "Igna", "Lauti", "Ro", "Fabri", "Agus", "Anto", "Sol", "Miguel", "Angel", "Mile"
    apellidos = "Torres", "Oliva", "Ayala", "Romero", "Libedinsky", "Verdun", "Perez", "Tavella", "Nose", "Heredia"
    for i in range(n):
        nombre = random.choice(nombres)
        apellido = random.choice(apellidos)
        nro_manzana = random.randint(1, 35)
        nro_lote = random.randint(1, 20)
        orientacion = random.randint(1, 4)
        superficie = random.randint(10, 30)
        superficie = superficie ** 2
        monto = round(random.uniform(1000, 10000), 2)
        lote = Lote(nombre, apellido, nro_manzana, nro_lote, orientacion, superficie, monto)
        add_in_order(vec, lote)


def add_in_order(v, reg):
    izq, der = 0, len(v) - 1
    pos = 0
    while izq <= der:
        c = (izq + der) // 2
        if v[c].nombre == reg.nombre:
            pos = c
            break
        if reg.nombre < v[c].nombre:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        pos = izq
    v[pos:pos] = [reg]


# ----------------------------------------------------------------------------------------------------------------
# PUNTO 2

def mostrar(vec):
    for i in range(len(vec)):
        print(vec[i])


# ----------------------------------------------------------------------------------------------------------------
# PUNTO 3

def contar_monto_por_manzata_orientacion(vec):
    matriz = [[0] * 4 for i in range(35)]

    for i in range(len(vec)):
        manzana = vec[i].numero_manzana - 1
        orientacion = vec[i].orientacion - 1
        matriz[manzana][orientacion] += vec[i].monto
    return matriz


def mostrar_por_manza_y_orientacion(total, num):
    acum = 0
    for i in range(len(total)):
        for j in range(len(total[i])):
            if i == num - 1:
                acum += total[i][j]
            print(f"El total de la manza {i + 1} con la orientacion {j + 1} es: {total[i][j]}")
    print(f"El total de la manza {num} es: {acum}")


# ----------------------------------------------------------------------------------------------------------------
# PUNTO 4

def crear_archivo_bin(vec, l1, l2):
    m = open("binario.dat", "wb")
    for i in range(len(vec)):
        if l1 <= vec[i].numero_lote <= l2:
            pickle.dump(vec[i], m)
    m.close()


# ----------------------------------------------------------------------------------------------------------------
# PUNTO 5
def mostrar_archivo_bin():
    if not os.path.exists("binario.dat"):
        print("NO EXISTE EL ARCHIVO")
        return
    m = open("binario.dat", "rb")
    tam = os.path.getsize("binario.dat")
    cant = 0
    acum = 0
    while m.tell() < tam:
        lote = pickle.load(m)
        cant += 1
        acum += lote.monto
        print(lote)
    m.close()
    prom = promedio(acum, cant)
    print(f"EL PROMEDIO DE DEL MONTO DE LOS DATOS CARGADOS EN EL ARCHIVO ES: {prom}")


def promedio(total, cant):
    if cant != 0:
        return total / cant
    else:
        return 0


def principal():
    vec = []
    op = -1

    while op != 0:
        menu()
        op = validar_entre("Ingrese una opción: ", 0, 5)

        if op == 0:
            print("FIN DEL PROGRAMA")
        elif op == 1:
            n = validar_mayor_que("Ingrese la cantidad de lotes a cargar: ", 0)
            cargar_datos(vec, n)
            print("DATOS CARGADOS CON ÉXITO")
        elif op in [2, 3, 4] and len(vec) == 0:
            print("Primero debe cargar los datos de los lotes")
        elif op == 2:
            mostrar(vec)
        elif op == 3:
            matriz = contar_monto_por_manzata_orientacion(vec)
            num_manzana = validar_entre("Ingrese el número de manzana que quiere mostrar: ", 1, 35)
            mostrar_por_manza_y_orientacion(matriz, num_manzana)
        elif op == 4:
            l1 = validar_entre("Ingrese el primer número de lote: ", 1, 20)
            l2 = validar_entre("Ingrese el segundo número de lote: ", 1, 20)
            crear_archivo_bin(vec, l1, l2)
            print("ARCHIVO CREADO")
        elif op == 5:
            if os.path.exists("binario.dat"):
                mostrar_archivo_bin()
            else:
                print("Primero debe pasar por las otras opciones")


if __name__ == '__main__':
    principal()
