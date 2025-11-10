import random
random.seed(973)
n = 14000
cont1 = cont2 = cont3 = cont4 = cont5 = 0
acum1 = 0
may = None
for i in range(n):
    num = random.randint(100, 21100)

    # 1. Determinar cuántos eran menores o iguales que 11000, cuántos eran mayores que 11000 pero menores
    # que 17000 y además eran divisibles por 3 y por 8 al mismo tiempo, y cuántos eran mayores o iguales que
    # 17000.

    if num <= 11000:
        cont1 += 1
    elif 11000 < num < 17000 and num % 3 == 0 and num % 8 == 0:
        cont2 += 1
    elif num >= 17000:
        cont3 += 1

    # 2. Determinar el promedio entero de todos los números generados que sean divisibles por 9 pero que sean
    # también menores o iguales a 15000. Aclaración: NO se pide el promedio redondeado, sino el promedio
    # truncado, sin decimales

    if num % 9 == 0 and num <= 15000:
        cont4 += 1
        acum1 += num

    # 3. Determinar el mayor entre todos los números generados cuyo valor esté entre 1000 y 14000 (includos
    # ambos).

    if 1000 <= num <= 14000:
        if may is None:
            may = num
        elif num > may:
            may = num

    # 4. Determinar el porcentaje entero que la cantidad de números divisibles por 6 representa sobre la cantidad
    # total de números. Aclaración: NO se pide el porcentaje redondeado, sino truncado, sin decimales.
    # Observación: en el cálculo de este porcentaje, haga primero la multiplicación que corresponda, y luego la
    # división.
    if num % 6 == 0:
        cont5 += 1

promedio = 0
porcentaje = 0
if cont4 > 0:
    promedio = acum1 // cont4
if cont5 > 0:
    porcentaje = (cont5 * 100) // n

print(cont1)
print(cont2)
print(cont3)
print(promedio)
print(may)
print(porcentaje)

