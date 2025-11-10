import os.path
from clase import *
import pickle


def menu():
    print("----- MENU DE OPCIONES -----")
    print("1- Crear archivo con todos los datos de los envios")
    print("2- Agregar un nuevo envio al archivo")
    print("3- Mostrar los datos de los envios guardados en el archivo")
    print("4- Buscar si existe un cogido postal en el archivo")
    print("5- Buscar si existe una direccion en el archivo")
    print("6- Mostrar la cantidad de envios por tipo con la forma de pago")
    print("7- Mostar el total de la cantidad de envios por tipo y el total de las formas de pago")
    print("8- Mostrar los datos de los envios mayores al promedio de pago de todos envios guardados")
    print("0- SALIR")


def validar_entre(mensaje, minimo, maximo):
    n = int(input(mensaje))
    while n < minimo or n > maximo:
        n = int(input(f"\nERROR!!! tiene que estar entre {minimo} y {maximo}...." + mensaje))
    return n


# --------------------------------------------------------------------------------------------------------------------
# OPCION 1
def crear_archivo_binario(archivo_txt, archivo_bin):
    # Verificacion si existe el archivo de texto
    if not os.path.exists(archivo_txt):
        print("El archivo", archivo_bin, "no existe")
        return
    # Si existe leer los datos linea por linea
    datos_envio = open(archivo_txt, "rt")
    # Leo las primera dos lineas para no agregarlas
    datos_envio.readline()
    datos_envio.readline()

    # Creo en canal de comunicacion para el archivo binario
    arch_bin = open(archivo_bin, "wb")
    for linea in datos_envio:
        dat = linea.split(",")
        cp = dat[0]
        dire = dat[1]
        tipo = int(dat[2])
        pago = int(dat[3])
        envio = Envio(cp, dire, tipo, pago)
        # Cargo un envio al archivo binario
        pickle.dump(envio, arch_bin)
    datos_envio.close()
    arch_bin.close()


# --------------------------------------------------------------------------------------------------------------------
# OPCION 2
def cargar_envio_nuevo_(archivo_bin):
    # No verifico si el archivo existe porque si no existe lo crea y si existe agrega el nuevo envio al final
    arch = open(archivo_bin, "ab")
    nuevo_cp = input("Ingrse codigo postal: ")
    nueva_dir = input("Ingrese la direccion (finalice con un punto): ")
    if "." in nueva_dir:
        nueva_dir = nueva_dir
    else:
        nueva_dir = nueva_dir + "."
    nuevo_tipo = validar_entre("Ingrese el tipo de envio: ", 0, 6)
    nuevo_pago = validar_entre("Ingrese la forma de pago: ", 1, 2)
    env = Envio(nuevo_cp, nueva_dir, nuevo_tipo, nuevo_pago)
    pickle.dump(env, arch)
    arch.close()


# --------------------------------------------------------------------------------------------------------------------
# OPCION 3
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


def mostrar_archivo_binario(archivo_bin):
    # No verifico si existe el archivo porque apartir de este punto verifique si existe o no en el principal
    print("Listado general de envios...")
    m = open(archivo_bin, "rb")
    t = os.path.getsize(archivo_bin)
    while m.tell() < t:
        env = pickle.load(m)
        pais = country(env.codigo_postal)
        print(env, f"- Pais: {pais}")


# --------------------------------------------------------------------------------------------------------------------
# OPCION 4
def buscar_cp(archivo_bin, cp):
    m = open(archivo_bin, "rb")
    t = os.path.getsize(archivo_bin)
    total_cp = 0
    while m.tell() < t:
        env = pickle.load(m)
        if env.codigo_postal == cp:
            total_cp += 1
            print(env)
    m.close()
    return total_cp


# --------------------------------------------------------------------------------------------------------------------
# OPCION 5
def buscar_dir(archivo_bin, direccion):
    m = open(archivo_bin, "rb")
    t = os.path.getsize(archivo_bin)
    while m.tell() < t:
        env = pickle.load(m)
        if env.direccion_fisica == direccion:
            return env
    m.close()
    return -1


# --------------------------------------------------------------------------------------------------------------------
# OPCION 6
def cant_tipo_pago(archivo_bin):
    # Creo la matriz
    matriz = [[0] * 2 for i in range(7)]
    m = open(archivo_bin, "rb")
    t = os.path.getsize(archivo_bin)
    while m.tell() < t:
        env = pickle.load(m)
        fila = env.tipo_envio
        # Le resto uno porque la forma de pago es 1 y 2 pero para el vec tiene que ser 0 y 1
        colum = env.forma_pago - 1
        matriz[fila][colum] += 1
    m.close()
    return matriz


def mostrar_matriz_conteo(mat):
    for i in range(len(mat)):
        for j in range(len(mat[0])):
            if mat[i][j] != 0:
                # Le sumo uno a la forma de pago ya que le reste uno anterior mente porque si no muestra 0 y 1
                print(f"Forma de pago {j + 1} - Tipo envio {i}: {mat[i][j]} \n")


# --------------------------------------------------------------------------------------------------------------------
# OPCION 7
def total_matriz(matriz, total_tipo, total_pago):
    for f in range(len(matriz)):
        for c in range(len(matriz[f])):
            total_tipo[f] += matriz[f][c]
            total_pago[c] += matriz[f][c]


def mostrar_con_mensaje(mensaje, vec):
    for i in range(len(vec)):
        # Uso en len de 7 para ver que vector estoy queriendo mostrar, si el de envio o de forma de pago
        if len(vec) == 7:
            print(mensaje, i, "es:", vec[i])
        else:
            print(mensaje, i + 1, "es:", vec[i])


# --------------------------------------------------------------------------------------------------------------------
# OPCION 8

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


def promedio(total, cantidad):
    if cantidad != 0:
        return total / cantidad
    else:
        return -1


def promedio_importe(archivo_bin):
    # En esta funcion calculo el promedio con los datos del envio
    total = 0
    cant = 0
    m = open(archivo_bin, "rb")
    t = os.path.getsize(archivo_bin)
    while m.tell() < t:
        cant += 1
        env = pickle.load(m)
        total += final_amount(env.codigo_postal, env.direccion_fisica, env.tipo_envio, env.forma_pago)
    m.close()
    if cant != 0:
        return promedio(total, cant)
    else:
        return 0


def guardar_mayor_al_promedio(archivo_bin, vec):
    # Guardo cuanto es el promedio
    prom = promedio_importe(archivo_bin)
    # Abro canal de comunicacion pero solo leyendo los datos
    # No verifico si existe el archivo porque en principal pregunte si no existe no puede continuar con las otras op
    m = open(archivo_bin, "rb")
    t = os.path.getsize(archivo_bin)
    totales = 0
    while m.tell() < t:
        env = pickle.load(m)
        importe = final_amount(env.codigo_postal, env.direccion_fisica, env.tipo_envio, env.forma_pago)
        if importe > prom:
            # Agrego en el vector y cuanto cuandos envios hay mayores el promedio
            totales += 1
            vec.append(env)
    ordenar_menor_mayor_por_cp(vec)


def ordenar_menor_mayor_por_cp(v):
    n = len(v)
    h = 1
    while h <= n // 9:
        h = 3 * h + 1
    while h > 0:
        for j in range(h, n):
            y = v[j]
            k = j - h
            while k >= 0 and y.codigo_postal < v[k].codigo_postal:
                v[k + h] = v[k]
                k -= h
            v[k + h] = y
        h //= 3


def mostrar(vec):
    for i in range(len(vec)):
        print(vec[i])


# --------------------------------------------------------------------------------------------------------------------
def principal():
    ft = "envios-tp4.csv"
    fb = "envios-tp4.dat"
    matriz_generada = False
    total_tipo_pago = 0
    op = -1
    while op != 0:
        menu()
        op = validar_entre("Ingrese una opcion: ", 0, 8)
        if op == 0:
            print("\nFIN DEL PROGRAMA")

        if op == 1:
            if not os.path.exists(fb):
                # si no existe lo creo
                crear_archivo_binario(ft, fb)
                print("ARCHIVO CREADO\n")
            else:
                print("\nYA EXISTE UN ARCHIVO!!! Desea crear uno nuevo? ")
                eleccion = validar_entre("SI DESEA CREAR UNO NUEVO INGRESE 1...\nPARA CANCELAR INGRESE 2...\n"
                                         "ELIJA UNA OPCION: ", 1, 2)
                if eleccion == 1:
                    crear_archivo_binario(ft, fb)
                    print("SE CREO EL ARCHIVO NUEVO\n")
                else:
                    print("SE CANCELO LA OPERACION\n")

        elif op == 2:
            cargar_envio_nuevo_(fb)
            print("DATOS CARGADOS CON EXITO\n")
        # Pregunto si el archivo existe, si existe puede continuar con las otras op, si no que creee el archivo
        # Por eso en las funciones de los puntos que siguen no pregunto si el archivo existe
        if os.path.exists(fb):
            if op == 3:
                mostrar_archivo_binario(fb)
            elif op == 4:
                cp_busqueda = input("Ingrese el codigo postal a buscar: ")
                total = buscar_cp(fb, cp_busqueda)
                print(f"Total de envios con el mismo codigo postal: {total}\n")
            elif op == 5:
                direccion_busqueda = input("Ingrese la direecion a buscar (finalizar con punto): ")
                existe = buscar_dir(fb, direccion_busqueda)
                if existe == -1:
                    print(f"La direccion {direccion_busqueda} no existe")
                else:
                    print(existe, "\n")
            elif op == 6:
                total_tipo_pago = cant_tipo_pago(fb)
                mostrar_matriz_conteo(total_tipo_pago)
                matriz_generada = True
            elif op == 7:
                vec_tipo = [0] * 7
                vec_pago = [0] * 2
                if matriz_generada is True:
                    total_matriz(total_tipo_pago, vec_tipo, vec_pago)
                    mostrar_con_mensaje("La cantidad por tipo", vec_tipo)
                    mostrar_con_mensaje("La cantidad por forma de pago", vec_pago)
                else:
                    print("PRIMERO DEBE PASAR POR LA OPCION 6")

            elif op == 8:
                vec_resg = []
                guardar_mayor_al_promedio(fb, vec_resg)
                mostrar(vec_resg)
        else:
            print("PRIMERO DEBE CREAR EL ARCHIVO")


if __name__ == '__main__':
    principal()
