'''
Desarrollar un programa en Python que permita cargar por teclado un texto. Siempre se supone que usuario cargará un
punto para indicar el final del texto, y que cada palabra de ese texto está separada de las demás por un
espacio en blanco. El programa debe determinar:

a) La cantidad de palabras que comienzan con la expresión "pa" y termina con la letra "n"

c) La cantidad de palabras que presentan mas de dos vocales a partir de la tercera letra de la palabra

d) El porcentaje que representa la cantidad de palabras del punto anterior respecto de la cantidad de total
    de palabras del texto

e) Cantidad de palabras de mas de 5 letras
'''

texto = input('Ingrese un texto: ')

vocales = 'aeiou'
cl = cp = cp_cinco = cont_pa = let_vocal = pal_dos_vocal = 0
porcentaje = 0
hay_p = hay_a = False
anterior = ''


for let in texto:
    if let == ' ' or let == '.':
        cp += 1
        if cl > 5:
            cp_cinco += 1
        if hay_p and hay_a and anterior == "n":
            cont_pa += 1
        if let_vocal >= 2:
            pal_dos_vocal += 1

        hay_p = hay_a = False
        cl = 0
    else:
        cl += 1
        if cl == 1 and let == 'p':
            hay_p = True
        if cl == 2 and let == "a":
            hay_a = True
        if cl >= 3:
            if let in vocales:
                let_vocal += 1

    anterior = let
if cp != 0:
    porcentaje = (pal_dos_vocal * 100) // cp
print('palabras con mas de cinco letras:', cp_cinco)
print('contador de palabras que comienzan con pa y terminan con n:', cont_pa)
print('palabras con dos o mas vocales:', pal_dos_vocal)
print('El porcentaje es:', porcentaje, '\b%')


