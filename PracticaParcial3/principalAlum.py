from claseAlumno import *


def menu():
    print("------ MENU DE OPCIONES ------")

    print("1- Cargar los datos de los n alumnos.")
    print("2-  Mostrar todos los datos de todos los alumnos, en un listado ordenado de menor a mayor según "
          "el apellido del alumno.")
    print("3- determine la cantidad de alumnos que cursan en cada nivel ")
    print("4- Determinar el monto total que debe abonar el Tutor con número de DNI igual a x")
    print("5- Buscar un alumno con el dni y sumarle el 10% al importe ")
    print("0 - SALIR")


def validar_entre(mensaje, inf, sup):
    num = int(input(mensaje))

    while num < inf or num > sup:
        print("ERROR!!!")
        num = int(input(mensaje))
    return num


def validar_mayor_que(mensaje, inf):
    num = int(input(mensaje))

    while num < num:
        print("ERROR TIENE QUE SER MAYOR A", inf)
        num = int(input(mensaje))
    return num


# ---------------------------------------------------------------------------------------------------------------------
# OPCION 1
def cargar_datos(vec):
    for i in range(len(vec)):
        vec[i] = datos_alumno()


# ---------------------------------------------------------------------------------------------------------------------
# OPCION 2

def ordenar_may_men(vec):
    for i in range(len(vec) - 1):
        for j in range(i + 1, len(vec)):
            if vec[i].apellido > vec[j].apellido:
                vec[i], vec[j] = vec[j], vec[i]


def mostrar(vec):
    for i in range(len(vec)):
        print(vec[i])


# ---------------------------------------------------------------------------------------------------------------------
# OPCION 3
def cant_alum_por_nivel(vec, cont):
    for i in range(len(vec)):
        pos = vec[i].nivel  # 1 - 14  0 - 13
        cont[pos] += 1

    for j in range(len(cont)):
        if cont[j] > 0:
            print("La cantidad de alumnos del nivel ", j, "es: ", cont[j])


# ---------------------------------------------------------------------------------------------------------------------
# OPCION 4

def buscar_por_dni(vec, dni):
    acum = 0
    for i in range(len(vec)):
        if vec[i].dni_tutor == dni:
            acum += vec[i].importe

    return acum


# ---------------------------------------------------------------------------------------------------------------------
# OPCION 5

def cambio_importe_por_dni(vec, dni):
    for i in range(len(vec)):
        if vec[i].dni_alum == dni:
            vec[i].importe = round(vec[i].importe * 1.10, 2)
            return vec[i]
    return -1


def principal():
    vec = []

    op = -1

    while op != 0:
        menu()
        op = validar_entre("Ingrese una opcion: ", 0, 5)

        if op == 0:
            print("----- FIN DEL PROGRAMA -----")
        elif op == 1:
            n = validar_mayor_que("Ingrese cuantos alumnos desea cargar: ", 0)
            vec = [None] * n
            cargar_datos(vec)
        if len(vec) != 0:
            if op == 2:
                ordenar_may_men(vec)
                mostrar(vec)
            elif op == 3:
                vec_cont = [0] * 13
                cant_alum_por_nivel(vec, vec_cont)
            elif op == 4:
                x = validar_mayor_que("Ingrese el dni del tutor: ", 1000000)
                pto_cuatro = buscar_por_dni(vec, x)
                print("El monto total que tiene que abonar es: ", pto_cuatro)
            elif op == 5:
                dni_alumno = validar_mayor_que("Ingrese el DNI del alumno que busca: ", 2500000)
                pto_cinco = cambio_importe_por_dni(vec, dni_alumno)

                if pto_cinco == -1:
                    print("NO EXISTE ESE ALUMNO CON EL DNI QUE INGRESO")
                else:
                    print(pto_cinco)

        else:
            print("PRIMERO DEBE CARGAR LOS DATOS DE LOS ALUMNOS")


if __name__ == '__main__':
    principal()
