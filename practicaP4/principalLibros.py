from Libros import *
import random
import pickle
import os.path


def menu():
    print("----- MENU DE OPCIONES -----")
    print("1 -")
    print("2 -")
    print("3 -")
    print("4 -")
    print("5 -")
    print("0 -Salir")
    print("-------------------------------------------")


def validar_mayor_que(mensaje, inf):
    num = int(input(mensaje))

    while num <= inf:
        print(f"ERROR... debe ser mayor a {inf}")
        num = int(input(mensaje))
    return num


def validar_entre(mensaje, inf, sup):
    num = int(input(mensaje))

    while num < inf or num > sup:
        print(f"ERROR... debe estar entre {inf} y {sup}")
        num = int(input(mensaje))
    return num


# ----------------------------------------------------------------------------
# OPCION 1
def cargar_libros(vec, n):
    for i in range(n):
        titulos = "Los juegos del hambre", "Game of thornes", "Spidenman", "Black clover", "Naruto"
        autores = "Pepe", "Juan", "Pedro", "Sofia", "Milena"
        isbn = random.randint(1, 13)
        titulo = random.choice(titulos)
        autor = random.choice(autores)
        idioma = random.randint(1, 5)
        precio_venta = round(random.uniform(1000, 10000), 2)
        reg = Libro(isbn, titulo, autor, idioma, precio_venta)
        guardar_ordenados_menor_mayor(vec, reg)


def guardar_ordenados_menor_mayor(vec, reg):
    izq, der = 0, len(vec) - 1
    pos = 0
    while izq <= der:
        c = (izq + der) // 2
        if vec[c].isbn == reg.isbn:
            pos = c
            break
        if reg.isbn < vec[c].isbn:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        pos = izq
    vec[pos:pos] = [reg]


# ----------------------------------------------------------------------------
# OPCION 2
def mostrar_libros(vec):
    for libro in vec:
        print(libro)


# ----------------------------------------------------------------------------
# OPCION 3
def buscar_libro_por_isbn(vec, isbn):
    izq, der = 0, len(vec) - 1
    while izq <= der:
        c = (izq + der) // 2
        if vec[c].isbn == isbn:
            return vec[c]
        if isbn < vec[c].isbn:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        return -1


def descuento(reg):
    reg.precio_venta -= reg.precio_venta * 0.22
    print(reg)


# ----------------------------------------------------------------------------
# OPCION 4
def crear_archivo(archivo, vec, autor, precio):
    m = open(archivo, "wb")
    for libro in vec:
        if libro.autor == autor and libro.precio_venta < precio:
            pickle.dump(libro, m)
    m.close()


# ----------------------------------------------------------------------------
# OPCION 5
def mostrar_archivo(archivo):
    if not os.path.exists(archivo):
        print(f"NO EXISTE EL ARCHIVO {archivo}")
        return
    m = open(archivo, "rb")
    tam = os.path.getsize(archivo)
    while m.tell() < tam:
        libro = pickle.load(m)
        print(libro)
    m.close()


# ----------------------------------------------------------------------------
def principal():
    fd = "libros.dat"
    vec = []
    op = -1

    while op != 0:
        menu()
        op = validar_entre("Ingrese una opcion: ", 0, 5)
        if op == 0:
            print("FIN DEL PROGRAMA")
        elif op == 1:
            n = validar_mayor_que("Ingrese cuantos libros quiere cargar: ", 0)
            cargar_libros(vec, n)
            print("Libros cargados")
        elif op in [2, 3, 4] and len(vec) == 0:
            print("PRIMERO DEBE CARGAR")
        elif op == 2:
            mostrar_libros(vec)
        elif op == 3:
            isbn_a_buscar = int(input("Ingrese el isbn a buscar: "))
            res = buscar_libro_por_isbn(vec, isbn_a_buscar)
            if res == -1:
                print(f"“No contamos con el libro {isbn_a_buscar} pero no deje de visitar nuestra sección de ofertas!”")
            else:
                print(res)
                if res.cod_idioma == 4:
                    print("PRECIO CON DESCUENTO")
                    descuento(res)
        elif op == 4:
            a = input("Ingrese autor: ")
            b = float(input("Ingrese precio: "))
            crear_archivo(fd, vec, a, b)
            print("SE CREO EL ARCHIVO")
        elif op == 5:
            if os.path.exists(fd):
                mostrar_archivo(fd)
            else:
                print("PRIMERO DEBE CARGAR")


if __name__ == '__main__':
    principal()
