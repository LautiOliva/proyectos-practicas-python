from funciones import *


def principal():
    print("----- MENU DE OPCIONES -----")
    print("\t--- SELECCIONE UNA OPCION ---")

    print("1- Cargar datos")
    print("2- Mostrar aranceles")
    print("3- Mostrar el mayor arancel que se abona en el club")
    print("4- Mostrar todos los datos ordenados de id de menor a mayor")
    print("5- Determinar si el nombre de un socio es igual al ingresado")
    print("6- ")
    print("7- ")
    print("8- Salir")

    op = -1
    vec = []
    bandera = False
    while op != 8:
        op = int(input("Ingrese una opcion: "))

        if op == 8:
            print("-------- FIN --------")
        elif op == 1:
            tam = int(input("Ingrese la cantidad a cargar: "))
            vec = [None] * tam
            cargar(vec)
            mostrar(vec)
            bandera = True
        elif not bandera:
            print("No se ingresaron datos")
        else:
            if op == 2:
                p = int(input("Ingrese el arancel a buscar: "))
                arancel_mayor_a(vec, p)
            elif op == 3:
                may = buscar_el_mayor_arancel(vec)
                print("El mayor arancel es de:", may)
            elif op == 4:
                ordenar_id_menor_mayor(vec)
                mostrar(vec)
            elif op == 5:
                x = input("Ingrese el nombre del socio que busca: ")
                res = buscar_por_nombre(vec, x)
                if res is None:
                    print("El socio no existe")
                else:
                    print("Actualizacion exitosa")
                    print(res)
            elif op == 6:
                pass
            elif op == 7:
                pass


if __name__ == "__main__":
    principal()
