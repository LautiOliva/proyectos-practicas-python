"""
Se pide desarrollar un programa en Python que permita cargar por teclado un texto completo en una variable de tipo
cadena de caracteres. Se supone que el usuario cargará un punto para indicar el final del texto, y que cada palabra de
ese texto está separada de las demás por un espacio en blanco. El programa debe:


a) Determinar cuántas palabras tienen 3, 5 o 7 letras.

b) Determinar la cantidad de palabras con más de tres letras, que tienen una vocal en la tercera letra.

c) Determinar el porcentaje de palabras que tienen sólo una o dos vocales sobre el total de palabras del texto.

d) Determinar la cantidad de palabras que contienen más de una vez la sílaba "pe".
"""

texto = input('Ingrese un texto y finalice con un punto: ')

cl = cp = 0
cont_tres = cont_cinco = cont_siete = cont_pal_vocal = cont_vocal = cont_con_dos_vocal = cont_pe = cont_pal_pe = 0
porcentaje = 0
anterior = ''
es_vocal = una_o_dos_vocal = False
vocales = 'aeiou'
for letra in texto:
    if letra == ' ' or letra == '.':
        cp += 1
        if cl == 3:
            cont_tres += 1
        if cl == 5:
            cont_cinco += 1
        if cl == 7:
            cont_siete += 1
        if cl > 3 and es_vocal:
            cont_pal_vocal += 1
        if cont_vocal == 1 or cont_vocal == 2:
            cont_con_dos_vocal += 1
        if cont_pe > 1:
            cont_pal_pe += 1

        es_vocal = False
        cl = cont_vocal = cont_pe = 0
    else:
        cl += 1
        if cl == 3 and letra in vocales:
            es_vocal = True
        if letra in vocales:
            cont_vocal += 1
        if letra == 'e' and anterior == 'p':
            cont_pe += 1

    anterior = letra

if cp != 0:
    porcentaje = round((cont_con_dos_vocal * 100) / cp, 2)

print("cantidad de palabras tienen 3 letras:", cont_tres)
print("cantidad de palabras tienen 5 letras:", cont_cinco)
print("cantidad de palabras tienen 7 letras:", cont_siete)
print("cantidad de palabras con más de tres letras, que tienen una vocal en la tercera letra:", cont_pal_vocal)
print("porcentaje de palabras que tienen sólo una o dos vocales sobre el total de palabras del texto:", porcentaje)
print("cantidad de palabras que contienen más de una vez la sílaba 'pe':", cont_pal_pe)

