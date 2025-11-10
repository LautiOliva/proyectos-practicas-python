import random
from clase import *


def cargar(vec):
    for i in range(len(vec)):
        nombre = "Misael", "Rocio", "Brian", "Joaquin", "Francisco"
        apellidos = "Lares", "Leiva", "Chomik", "Oviedo"
        ide = i + 1
        nom = random.choice(apellidos) + " " + random.choice(nombre)
        arancel = random.randint(15000, 50000)
        codigo = random.randint(0, 9)
        vec[i] = Socio(ide, nom, arancel, codigo)


def mostrar(vec):
    for i in range(len(vec)):
        print(vec[i])


def arancel_mayor_a(vec, p):
    cont = 0
    for i in range(len(vec)):
        if vec[i].arancel > p:
            cont += 1
            print(vec[i])
            print("Cantidad de socios con arancel mayor a ", p, ":", cont)


def buscar_el_mayor_arancel(vec):
    may = None
    for i in range(len(vec)):
        if may is None or vec[i].arancel > may:
            may = vec[i].arancel
    return may


def ordenar_id_menor_mayor(vec):
    for i in range(len(vec - 1)):
        for j in range(i + 1, len(vec)):
            if vec[i].ide > vec[j].ide:
                vec[i], vec[j] = vec[j], vec[i]


def buscar_por_nombre(vec, nom):
    for i in range(len(vec)):
        if vec[i].nombre == nom:
            vec[i].arancel += 100
            return vec[i]
    return None


def validar_mayor_que(mensaje, num):
    pass
