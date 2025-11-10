from Envio import *


def menu():
    print("\n----- MENU DE OPCIONES -----")
    print("1- Cargar datos del archivo en el registro")
    print("2- Cargar por teclado datos de un nuevo envio")
    print("3- Mostar registros ordenados de menor a mayor por codigo postal con su respectivo pais")
    print("4- Buscar registro por direccion y tipo de envio")
    print("5- Cargar codigo postal para cambiar forma de pago")
    print("6- Mostrar la cantidad de envios por cada tipo de envio")
    print("7- Mostrar importe final acumulado por cada tipo de envio")
    print("8- Mostrar el tipo de envio con mayor importe final acumulado y el porcentaje sobre el total")
    print("9- Mostrar importe final promedio de envios y la cantidad de envios con menor importe al promedio")
    print("10- SALIR")


def orden_men_may(vec):
    n = len(vec)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if vec[i].codigo_postal > vec[j].codigo_postal:
                vec[i], vec[j] = vec[j], vec[i]


def control_data():
    print("\nTIENE DATOS YA CARGADDOS")
    print("DESEA CONTINUAR CON UNA NUEVA CARGA ELIMINANDO EL ACTUAL? PRESIONE 1")
    print("DESEA CANCELAR? PRESIONE 2")
    nuevos_datos = validar_entre("Ingrese 1 o 2: ", 1, 2)
    if nuevos_datos == 1:
        vec = []
        print("\n----- DATOS ANTERIORES ELIMINADOS... AHORA SE CARGARAN LOS NUEVOS -----")
        cargar_datos(vec)
        print("----- SE CARGARON LOS DATOS CON EXITO -----")
    else:
        print('\n----- NO SE ELIMINARON LOS DATOS ------')


def punto_3(vec, rango):
    for i in range(rango):
        print(str(vec[i]) + "\t- País: " + country(vec[i].codigo_postal))


def punto_4(vec, d_envio, t_envio):
    for i in range(len(vec)):
        if d_envio == vec[i].direccion_fisica and t_envio == vec[i].tipo_envio:
            return vec[i]
    return -1


def punto_5(vec, cp):
    for i in range(len(vec)):
        if vec[i].codigo_postal == cp:
            if vec[i].forma_pago == 1:
                vec[i].forma_pago = 2
            else:
                vec[i].forma_pago = 1
            return vec[i]
    return -1


def mostrar_envios(vec):
    for i in range(len(vec)):
        print(f"Envios de tipo {i}: {vec[i]}")


def punto_6(vec, control, vec_cont):
    for i in range(len(vec)):
        n = vec[i].tipo_envio
        if control == "Soft control":
            vec_cont[n] += 1
        else:
            if check_dir(vec[i].direccion_fisica):
                vec_cont[n] += 1
    return vec_cont


def punto_7(vec, control, vec_acum):
    cont = 0
    for i in range(len(vec)):
        n = vec[i].tipo_envio
        destino = country(vec[i].codigo_postal)
        importe = final_amount(vec[i].codigo_postal, destino, vec[i].tipo_envio, vec[i].forma_pago)
        if control == "Soft control":
            cont += 1
            print(cont)
            vec_acum[n] += importe
        else:
            if check_dir(vec[i].direccion_fisica):
                vec_acum[n] += importe

    return vec_acum


def punto_8(vec_acum):
    may = None
    tipo = ''
    total = 0
    for i in range(len(vec_acum)):
        total += vec_acum[i]
        if may is None or vec_acum[i] > may:
            may = vec_acum[i]
            tipo = i
    porcen = (may * 100) // total

    return may, tipo, porcen


def punto_9(vec):
    total = 0
    for i in range(len(vec)):
        destino = country(vec[i].codigo_postal)
        importe = final_amount(vec[i].codigo_postal, destino, vec[i].tipo_envio, vec[i].forma_pago)
        total += importe
    if len(vec) == 0:
        return -1
    else:
        promedio = total // len(vec)
    cant_men_al_prom = buscar_menor(vec, promedio)
    return promedio, cant_men_al_prom


def buscar_menor(vec, numero):
    cont_cant_men = 0
    for i in range(len(vec)):
        destino = country(vec[i].codigo_postal)
        importe = final_amount(vec[i].codigo_postal, destino, vec[i].tipo_envio, vec[i].forma_pago)
        if importe < numero:
            cont_cant_men += 1
    return cont_cant_men


def validar_entre(mensaje, minimo, maximo):
    n = int(input(mensaje))
    while n < minimo or n > maximo:
        n = int(input("\nERROR!!! " + mensaje))
    return n


def mostrar(vec):
    for i in range(len(vec)):
        print(vec[i])


def country(cp):
    n = len(cp)
    if n < 4 or n > 9:
        return "Otro"

    # ¿es Argentina?
    if n == 8:
        if cp[0].isalpha() and cp[0] not in 'IO' and cp[1:5].isdigit() and cp[5:8].isalpha():
            return "Argentina"
        else:
            return "Otro"

    # ¿es Brasil?
    if n == 9:
        if cp[0:5].isdigit() and cp[5] == '-' and cp[6:9].isdigit():
            return "Brasil"
        else:
            return "Otro"

    if cp.isdigit():
        # ¿es Bolivia?
        if n == 4:
            return "Bolivia"

        # ¿es Chile?
        if n == 7:
            return "Chile"

        # ¿es Paraguay?
        if n == 6:
            return "Paraguay"

        # ¿es Uruguay?
        if n == 5:
            return "Uruguay"

    # ...si nada fue cierto, entonces sea lo que sea, es otro...
    return "Otro"


def check_dir(direccion):
    cl = cd = 0
    td = False
    ant = " "
    for car in direccion:
        if car in " .":
            # fin de palabra...
            # un flag si la palabra tenia todos sus caracteres digitos...
            if cl == cd:
                td = True

            # resetear variables de uso parcial...
            cl = cd = 0
            ant = " "

        else:
            # en la panza de la palabra...
            # contar la cantidad de caracteres de la palabra actual...
            cl += 1

            # si el caracter no es digito ni letra, la direccion no es valida... salir con False...
            if not car.isdigit() and not car.isalpha():
                return False

            # si hay dos mayusculas seguidas, la direccion no es valida... salir con False...
            if ant.isupper() and car.isupper():
                return False

            # contar digitos para saber si hay alguna palabra compuesta solo por digitos...
            if car.isdigit():
                cd += 1

            ant = car

    # si llegamos acá, es porque no había dos mayusculas seguidas y no habia caracteres raros...
    # ... por lo tanto, habria que salir con True a menos que no hubiese una palabra con todos digitos...
    return td


def final_amount(cp, destino, tipo, pago):
    # determinación del importe inicial a pagar.
    importes = (1100, 1800, 2450, 8300, 10900, 14300, 17900)
    monto = importes[tipo]

    if destino == "Argentina":
        inicial = monto
    else:
        if destino == "Bolivia" or destino == "Paraguay" or (destino == "Uruguay" and cp[0] == "1"):
            inicial = int(monto * 1.20)
        elif destino == "Chile" or (destino == "Uruguay" and cp[0] != "1"):
            inicial = int(monto * 1.25)
        elif destino == "Brasil":
            if cp[0] == "8" or cp[0] == "9":
                inicial = int(monto * 1.20)
            else:
                if cp[0] == "0" or cp[0] == "1" or cp[0] == "2" or cp[0] == "3":
                    inicial = int(monto * 1.25)
                else:
                    inicial = int(monto * 1.30)
        else:
            inicial = int(monto * 1.50)

    # determinación del valor final del ticket a pagar.
    # asumimos que es pago en tarjeta...
    final = inicial

    # ... y si no lo fuese, la siguiente será cierta y cambiará el valor...
    if pago == 1:
        final = int(0.9 * inicial)

    return final


def principal():
    control = "Hard control"
    vec = []
    vec_acum = []
    primera_pasada = True
    op = -1

    while op != 10:
        menu()
        op = validar_entre("\nINGRESE UNA OPCION: ", 0, 10)

        if op == 10:
            print("----- FIN DEL PROGRAMA -----")

        elif op == 1:
            if primera_pasada is True:
                vec = []
                control = cargar_datos(vec)
                primera_pasada = False
                print("\n----- SE CARGARON LOS DATOS CON EXITO -----")
            elif len(vec) != 0:
                control_data()

        elif op == 2:
            print("----- CARGUE UN ENVIO NUEVO -----")
            nuevo_cp = input("Ingrese el CODIGO POSTAL: ")
            nueva_dire = input("Ingrese el DIRECCION: ")
            nuevo_tipo = validar_entre("Ingrese el TIPO DE CARTA: ", 0, 6)
            forma_pago = validar_entre("Ingrese el FORMA DE PAGO: ", 1, 2)

            if len(vec) != 0:
                print("\n----- CARGA EL ENVIO AL REGISTRO YA EXISTENTE")
                vec.append(Envio(nuevo_cp, nueva_dire, nuevo_tipo, forma_pago))
            else:
                print("\n----- CARGA UN REGISTRO NUEVO ------")
                vec = [Envio(nuevo_cp, nueva_dire, nuevo_tipo, forma_pago)]
        elif len(vec) == 0:
            print("\nNO TIENE DATOS CARGADOS EN EL REGISTRO")
        else:
            if op == 3:
                orden_men_may(vec)
                m = validar_entre("Ingrese la cant. de regitros que desea mostrar (0- para mostrar todos, "
                                  "Usted tiene " + str(len(vec)) + " registros): ", 0, len(vec))
                if m == 0:
                    punto_3(vec, len(vec))
                else:
                    punto_3(vec, m)
            # PREGUNTAR SI PASAMOS LA DIRECCION A MINUSUCLA PORQUE TODASS LAS DIRE EMPIEZAN CON MAYUSCULA.
            elif op == 4:
                d = input("Ingrese la direccion del envio que quiere buscar: ")
                d = d + "."
                e = validar_entre("Ingrese el tipo de envio (0-6): ", 0, 6)
                res = punto_4(vec, d, e)
                if res == -1:
                    print("\nRegistro no encontrado")
                else:
                    print("\nRegistro encontrado")
                    print(res)
            elif op == 5:
                p = input("Ingrese codigo postal a buscar: ")
                cambio = punto_5(vec, p)
                if cambio == -1:
                    print("No existe el codigo postal...")
                else:
                    print("Su codigo postal fue encontrado...\n", cambio)
            elif op == 6:
                vec_conteo = [0] * 7
                resultado_6 = punto_6(vec, control, vec_conteo)
                print("La cantidad de envios por cada tipo de envio es: ")
                mostrar_envios(resultado_6)
            elif op == 7:
                print(control)
                vec_acum = [0] * 7
                resultado_7 = punto_7(vec, control, vec_acum)
                print("Importe final por cada tipo de envio \n")
                mostrar_envios(resultado_7)
            elif op == 8:
                # No mostrar el valor del mayor.. solo el indice
                if len(vec_acum) == 0:
                    print("\nNo TIENE DATOS CARGADOS.... PRIMERO PASE POR LA OPCION 7 Y CARGUR LOS IMPORTES FINALES")
                else:
                    mayor, tipo, porcentaje = punto_8(vec_acum)
                    print(f"El tipo con mayor importe es {tipo} con un total {mayor} y su porcentaje sobbre el total"
                          f"es: {porcentaje}")
            elif op == 9:
                prom, cant_men = punto_9(vec)
                print(f"El importe final promedio por envío es {prom} y en total hay {cant_men} envios con importe "
                      f"final menor al promedio")


if __name__ == '__main__':
    principal()
