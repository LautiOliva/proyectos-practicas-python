'''
2. Secuencia 1, 2, 3

Desarrollar un programa en Python que permita cargar por teclado una sucesión de números, uno por uno.
Siempre se supone que el usuario cargará un 0(cero) para indicar el final del proceso de carga.
El cero no debe considerarse un dato a procesar. El programa debe:

a) Determinar cuántos de los números ingresados eran divisibles por 4.

b) Determinar el mayor de los números impares ingresados.

c) Determinar cuántas veces se ingresó el primero de los números (cuente al primero).

d) Determinar cuántas veces se ingresó un 1, seguido de un 2, y seguido a su vez de un 3. Por ejemplo: en la sucesión:
3, 6, 1, 2, 3, 7, 8, 2, 3, 1, 2, 3, 0 ocurrió dos veces.
'''


carga = int(input('Cargue un numero: '))
cont_div_cuatro = 0
primer_num = 0
cont_primer_num = 0
secuencia = 0
anterior = 0
band_primer_num = True
secuencia_uno = es_uno = secuencia_dos = False

may = None

while carga != 0:
    if band_primer_num:
        primer_num = carga
        band_primer_num = False
    if carga % 4 == 0:
        cont_div_cuatro += 1
    if carga % 2 == 1:
        if may is None:
            may = carga
        elif carga > may:
            may = carga
    if carga == primer_num:
        cont_primer_num += 1

    if carga == 2 and anterior == 1:
        secuencia_uno = True

    if carga == 3 and secuencia_uno:
        secuencia += 1
        secuencia_uno = False

    anterior = carga
    carga = int(input('Cargue un nuevo numero: '))

print(cont_div_cuatro)
print(may)
print(cont_primer_num)
print(secuencia)

