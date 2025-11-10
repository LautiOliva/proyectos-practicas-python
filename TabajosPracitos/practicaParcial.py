import random
random.seed(2753)
num = random.randint(-15000, 15000)
vuelta = acum = num_neg = divisible = porcen = neg_impar = cont_num = menor = may_cinco_impar = neg_prom = prom = 0

primer_menor = True

while vuelta < 30000:
    vuelta += 1
    if num < 0:
        num_neg += 1
    if num >= 5000 and num % 2 != 0:
        may_cinco_impar += 1
    if 0 <= num < 5000:
        acum += num

    if num < 0 and num % 3 == 0 and num % 5 == 0:
        divisible += num
        neg_prom += 1

    if num > 0 and num % 3 == 0 and num % 4 != 0 and primer_menor:
        primer_menor = False
        menor = num
    elif num > 0 and num % 3 == 0 and num % 4 != 0:
        if menor < num:
            menor = menor
        else:
            menor = num

    if num < 0 and num % 2 != 0:
        neg_impar += 1
    num = random.randint(-15000, 15000)

if neg_prom > 0:
    prom = divisible // neg_prom
if vuelta > 0:
    porcen = (neg_impar * 100) // vuelta

print("Cantidad de numeros negativos: ", num_neg)
print("Suma de los numero mayores a cero pero menos a cinco mil: ", acum)
print("Cantidad de numeros mayores o igual a cinco mil y son impares: ", may_cinco_impar)
print("Promedio entre numeros negativos y los divisible por tres y cinco: ", prom)
print("El menor de los numeros mayores a cero y divisible por tres: ", menor)
print("Porcentaje entre numeros negativos impares y el total de los numeros: ", porcen)
