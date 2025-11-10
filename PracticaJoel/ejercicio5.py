"""
Se solicita crear un programa que permita ingresar un texto, las palabras se encontraran separadas únicamente por
espacios en blanco y el mismo debe finalizar con un punto. En base a ese texto determinar:

a) Cantidad de palabras que comienzan con consonantes y terminan en vocales

b) Cantidad de palabras que poseen la secuencia ‘li’ a partir de la tercera letra de la palabra

c) Cantidad de palabras con menos de 4 letras y porcentaje que dicha cantidad representa sobre el total del texto
"""
texto = input("Ingrese un texto y finalice con un punto: ")
vocales = 'aeiou'
anterior = ''
es_consonante = secuencia_li = False
cl = cp = cpcv = cli = clmc = 0
porcen = 0

for letra in texto:
    if letra == " " or letra == ".":
        cp += 1
        if anterior in vocales and es_consonante:
            cpcv += 1
        if secuencia_li:
            cli += 1
        if cl < 4:
            clmc += 1

        es_consonante = secuencia_li = False
        cl = 0
    else:
        cl += 1
        if cl == 1:
            if not letra in vocales:
                es_consonante = True
        if cl >= 3:
            if anterior == 'l' and letra == 'i':
                secuencia_li = True

    anterior = letra

if cp != 0:
    porcen = round((clmc * 100) / cp, 2)
print("Cantidad de palabras que comienzan con consonantes y terminan en vocales:", cpcv)
print("Cantidad de palabras que poseen la secuencia ‘li’ a partir de la tercera letra de la palabra:", cli)
print("Cantidad de palabras con menos de 4 letras y porcentaje que dicha cantidad representa sobre el total del texto:", clmc, porcen)

numero = 2

if numero == 1:
    print("hola joel")
if not numero == 1:
    print('chau joel')