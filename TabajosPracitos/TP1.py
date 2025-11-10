cp = input("Ingrese el código postal del lugar de destino: ")
direccion = input("Dirección del lugar de destino: ")
tipo = int(input("Tipo de envío (id entre 0 y 6): "))
pago = int(input("Forma de pago (1: efectivo - 2: tarjeta): "))

num = "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"
letras = ("a", "b", "c", "d", "e", "f", "g", "h", "j", "k", "l", "m", "n", "p", "q", "r", "s", "t", "u", "v", "w", "x",
          "y", "z")
cpl = len(cp)
cp = cp.lower()
destino = " "
region = " "
ciudad = " "
provincia = "No aplica"
inicial = 0
final = 0

# BUSQUEDA DE PAISES
if cpl == 8:
    if (cp[0] in letras and (cp[1] in num and cp[2] in num and cp[3] in num and cp[4] in num)
            and (cp[-3] in letras and cp[-2] in letras and cp[-1] in letras)):
        destino = "Argentina"
        if cp[0] == "a":
            provincia = "Salta"
        elif cp[0] == "b":
            provincia = "Provincia de Buenos Aires"
        elif cp[0] == "c":
            provincia = "Ciudad Autónoma de Buenos Aires"
        elif cp[0] == "d":
            provincia = "San Luis"
        elif cp[0] == "e":
            provincia = "Entre Ríos"
        elif cp[0] == "f":
            provincia = "La Rioja"
        elif cp[0] == "g":
            provincia = "Santiago del Estero"
        elif cp[0] == "h":
            provincia = "Chaco"
        elif cp[0] == "j":
            provincia = "San Juan"
        elif cp[0] == "k":
            provincia = "Catamarca"
        elif cp[0] == "l":
            provincia = "La Pampa"
        elif cp[0] == "m":
            provincia = "Mendoza"
        elif cp[0] == "n":
            provincia = "Misiones"
        elif cp[0] == "p":
            provincia = "Formosa"
        elif cp[0] == "q":
            provincia = "Neuquén"
        elif cp[0] == "r":
            provincia = "Río Negro"
        elif cp[0] == "s":
            provincia = "Santa Fe"
        elif cp[0] == "t":
            provincia = "Tucumán"
        elif cp[0] == "u":
            provincia = "Chubut"
        elif cp[0] == "v":
            provincia = "Tierra del Fuego"
        elif cp[0] == "w":
            provincia = "Corrientes"
        elif cp[0] == "x":
            provincia = "Córdoba"
        elif cp[0] == "y":
            provincia = "Jujuy"
        elif cp[0] == "z":
            provincia = "Santa Cruz"
        else:
            provincia = "No aplica"
elif cpl == 4:
    if cp[0] in num and cp[1] in num and cp[2] in num and cp[3] in num:
        destino = "Bolivia"
elif cpl == 9:
    if cp[0] in num and cp[1] in num and cp[2] in num and cp[3] in num and cp[4] in num:
        if cp[5] == "-":
            if cp[6] in num and cp[7] in num and cp[8] in num:
                destino = "Brasil"
                region = cp[0]
elif cpl == 7:
    if (cp[0] in num and cp[1] in num and cp[2] in num and cp[3] in num
            and cp[4] in num and cp[5] in num and cp[6] in num):
        destino = "Chile"
elif cpl == 6:
    if cp[0] in num and cp[1] in num and cp[2] in num and cp[3] in num and cp[4] in num and cp[5] in num:
        destino = "Paraguay"
elif cpl == 5:
    if cp[0] in num and cp[1] in num and cp[2] in num and cp[3] in num and cp[4]:
        destino = "Uruguay"
        if cp[0] == "1":
            ciudad = "Montevideo"

if not (destino == "Argentina" or destino == "Bolivia" or destino == "Chile" or destino == "Paraguay" or
        destino == "Uruguay" or destino == "Brasil"):
    destino = "Otro"

# CARTAS
if tipo == 0:
    inicial = 1100
elif tipo == 1:
    inicial = 1800
elif tipo == 2:
    inicial = 2450
elif tipo == 3:
    inicial = 8300
elif tipo == 4:
    inicial = 10900
elif tipo == 5:
    inicial = 14300
else:
    inicial = 17900

# AUMENTO SEGUN PAIS Y TIPO DE CARTA
if destino == "Argentina" and (tipo == 0 or tipo == 1 or tipo == 2 or tipo == 3 or tipo == 4 or tipo == 5 or tipo == 6):
    inicial = inicial
elif ((destino == "Bolivia" or destino == "Paraguay" or ciudad == "Montevideo" or region == '8' or region == '9')
      and (tipo == 0 or tipo == 1 or tipo == 2 or tipo == 3 or tipo == 4 or tipo == 5 or tipo == 6)):
    inicial = round(inicial + (inicial * 0.20))
elif ((region == '0' or region == '1' or region == '2' or region == '3' or destino == "Chile" or destino == "Uruguay")
      and (tipo == 0 or tipo == 1 or tipo == 2 or tipo == 3 or tipo == 4 or tipo == 5 or tipo == 6)):
    inicial = round(inicial + (inicial * 0.25))
elif ((region == '4' or region == '5' or region == '6' or region == '7') and
      (tipo == 0 or tipo == 1 or tipo == 2 or tipo == 3 or tipo == 4 or tipo == 5 or tipo == 6)):
    inicial = round(inicial + (inicial * 0.30))
elif destino == "Otro" and (tipo == 0 or tipo == 1 or tipo == 2 or tipo == 3 or tipo == 4 or tipo == 5 or tipo == 6):
    inicial = round(inicial + (inicial * 0.50))

if pago == 1:
    final = round(inicial - (inicial * 0.10))
else:
    final = round(inicial)

# RESULTADO
print("País de destino del envío:", destino)
print("Provincia destino:", provincia)
print("Importe inicial a pagar:", inicial)
print("Importe final a pagar:", final)