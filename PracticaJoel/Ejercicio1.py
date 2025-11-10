'''


Desarrollar un programa en Python que permita cargar por teclado un texto completo (analizar dos opciones: una es cargar
todo el texto en una variable de tipo cadena de caracteres y recorrerla con un for iterador; y la otra es cargar cada
caracter uno por uno a través de un while). Siempre se supone que el usuario cargará un punto para indicar el final del
texto, y que cada palabra de ese texto está separada de las demás por un espacio en blanco. El programa debe:

a) Determinar cuántas palabras tenían más de 4 letras.

b) Determinar cuántas palabras tenían al menos una vez la letra "x" o la letra "y".

c) Determinar el promedio de letras por palabra en todo el texto.

d) Determinar cuántas palabras contuvieron sólo una vez la expresión "mo".


'''

cont_let = cont_let_total = cont_pal = cont_pal_mascuatro = cont_xy = pal_mo = 0
cont_mo = 0
acum = 0
prom = 0
tiene_xy = False
anterior = ''

texto = 'el mono momoxy toca el xilofon.'

for letra in texto:
    # final de la palabra
    # cabeza
    if letra == ' ' or letra == '.':
        cont_pal += 1
        if cont_let > 4:
            cont_pal_mascuatro += 1
        if tiene_xy:
            cont_xy += 1
        if cont_mo == 1:
            pal_mo += 1
        cont_mo = 0
        tiene_xy = False
        cont_let = 0
    else:
        # dentro de la palabra
        # la panza
        cont_let_total += 1
        cont_let += 1
        if (letra == 'x' or letra == 'X') or (letra == 'y' or letra == 'Y'):
            tiene_xy = True
        if letra == 'o' and anterior == 'm':    # momoxy
            cont_mo += 1

    anterior = letra

prom = round(cont_let_total / cont_pal, 2)
print(cont_pal_mascuatro)
print(cont_xy)
print(prom)
print(pal_mo)
