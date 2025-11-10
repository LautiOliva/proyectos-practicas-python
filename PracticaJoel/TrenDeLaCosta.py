


def principal():
    print('-------------------- MENU DE OPCIONES --------------------')
    print('\t----- INGRESE UNA OPCCION -----')

    print('1- Mostrar los datos cargados')
    print('2- Cuántos pasajeros en total subieron en el viaje de ida, y cuántos en el viaje de vuelta ')
    print('3- En qué estación subió la mayor cantidad de pasajeros, durante el viaje de ida')
    print(
        '4- En cuántas estaciones del viaje de vuelta no subieron pasajeros, y qué porcentaje representan sobre el total de estaciones')
    print(
        '5- Mostrar las estaciones en las que la cantidad de pasajeros del viaje de ida fue mayor a la del viaje de vuelta')
    op = 0

    while op != 5:
        op = int(input("Ingrese una opcion: "))
        if op < 1 or op > 5:
            print('opcion incorrecta.... elija otra opcion')
            op = int(input("Ingrese una opcion: "))

principal()


