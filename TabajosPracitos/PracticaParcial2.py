import random

random.seed(49)
cont_multi_cinco = cont_multi_siete = cont_multi_nueve = pares = cont_numeros = may = 0
primer_digito = True

for i in range(20000):
    num = random.randint(1, 45000)
    cont_numeros += 1
    ultimo = num % 10
    if num % 5 == 0:
        cont_multi_cinco += 1

    if num % 7 == 0:
        cont_multi_siete += 1

    if num % 9 == 0:
        cont_multi_nueve += 1

    if 5 <= ultimo <= 8 and primer_digito:
        primer_digito = False
        may = num
    elif 5 <= ultimo <= 8:
        if num > may:
            may = num

    if num % 2 == 0 and num < 15000:
        pares += 1
porcentaje = 0
if pares > 0:
    porcentaje = (pares * 100) // cont_numeros
else:
    porcentaje = porcentaje

print("Multiplo de cinco", cont_multi_cinco)
print("Multiplo de siete", cont_multi_siete)
print("Multiplo de nueve", cont_multi_nueve)
print("mayor", may)
print("pares", pares)
print("porncetaje", porcentaje)
