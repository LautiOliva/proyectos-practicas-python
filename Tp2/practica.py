def comprobar(n1, n2):
    if n1 > n2:
        return n1


def test():
    n1 = int(input('Ingrese un número: '))
    n2 = int(input('Ingrese otro: '))
    r = comprobar(n1, n2)
    print('El mayor es:', r)


# script principal
test()