from soporte import *


def mostrar(vec):
    for i in range(len(vec)):
        print(vec[i])


def punto_uno(vec, num, cont):
    for i in range(len(vec)):
        pos = busqueda(num, vec[i])
        if pos != -1:
            cont[pos] += 1
        else:
            num.append(vec[i])
            cont.append(1)


def busqueda(vec, num):
    for i in range(len(vec)):
        if vec[i] == num:
            return i
    return -1


def busqueda_mayor(vec, vec_cont):
    valor_modal = -1
    may = None
    for i in range(len(vec_cont) - 1):
        if may is None or vec_cont[i] > may or vec_cont[i + 1] > may:
            may = vec_cont[i]
            valor_modal = vec[i]
        if may == vec_cont[i + 1]:
            valor_modal = -1
    return valor_modal


def otra_forma(vec, c):
    for i in range(len(vec)):
        c[vec[i]] += 1


def mostrar_distinto_cero(vec):
    cont = 0
    for i in range(len(vec)):
        if vec[i] != 0:
            cont += 1
    return cont


def val_modal(vec, vec_c):
    valor_modal = -1
    may = None
    for i in range(len(vec_c) - 1):
        if may is None or vec_c[i] > may or vec_c[i + 1] > may:
            may = vec_c[i]
            valor_modal = i
        if may == vec_c[i + 1]:
            valor_modal = 0

    return valor_modal, may


def principal():
    total = 0
    vec_num = []
    vec_cont = []
    c = [0] * 300000
    v = vector_known_range(300000)
    """punto_uno(v, vec_num, vec_cont)
    print("el len es:", len(vec_num))
    valor_modal = busqueda_mayor(vec_num, vec_cont)
    print(vec_num)
    print(vec_cont)
    if valor_modal != -1:
        print("El valor modal es:", valor_modal)
    else:
        print("Valor modal 0")"""
    otra_forma(v, c)
    total = mostrar_distinto_cero(c)
    print(total)
    valor_modal, frecuencia = val_modal(v, c)
    if valor_modal != 0:
        print("El valor modal es:", valor_modal)
    else:
        print("Valor modal 0")

    print("frecuencia:", frecuencia)


if __name__ == '__main__':
    principal()
