def menu():
    print("1- Agregar nuevo producto")
    print("2- Mostrar inventario")
    print("3- Buscar producto por ID")
    print("4- Salir")


def validar_entre(inf, sup, mensaje):
    num = int(input(mensaje))
    while num < inf or num > sup:
        print(f"ERROR...\nDebe estar entre {inf} y {sup}")
        num = int(input(mensaje))
    return num


def agregar_inventario(vec):
    id = int(input("Ingrede ID: "))
    nombre = input("Ingrese el nombre: ")
    precio = float(input("Ingrese el precio: "))
    cantidad = int(input("Ingrese la cantidad: "))
    nuevo_producto = {"ID": id, "nombre": nombre, "precio: ": precio, "cantidad": cantidad}
    vec.append(nuevo_producto)


def mostrar_inventario(vec):
    for prod in vec:
        print(prod)


def buscar_por_id(vec):
    buscar = int(input("Ingrese el ID que esta buscando: "))
    for prod in vec:

        if prod.get('ID') == buscar:
            print("El id existe")
        else:
            print("El id no existe")


def principal():
    vec = []
    op = -1
    while op != 4:
        menu()
        op = validar_entre(1, 4, "Ingrese una opcion: ")
        if op == 1:
            agregar_inventario(vec)
        elif op == 2:
            mostrar_inventario(vec)
        elif op == 3:
            buscar_por_id(vec)


if __name__ == "__main__":
    principal()
