import random

n = 17000
random.seed(1157)
cont1 = cont2 = cont3 = cont4 = acum1 = acum2 = 0
promedio = porcentaje = 0
men = None
men2 = 0
for i in range(n):
    num = random.randint(1000, 37000)
    print("El primero es: ", num)
    # 1. Determinar cuántos de esos números eran mayores o iguales a 1000 pero menores que 15000, cuál es la
    # suma de los que eran mayores o iguales que 15000 y menores que 30000, y cuántos eran mayores o
    # iguales que 30000.
    if 1000 <= num < 15000:
        cont1 += 1
    elif 15000 <= num < 30000:
        acum1 += num
    else:
        cont2 += 1

    # 2. Determinar el promedio entero de los números generados que eran divisibles por 7 pero no por 3.
    #  Aclaración: NO se pide el promedio redondeado, sino truncado, sin decimales

    if num % 7 == 0 and num % 3 != 0:
        cont3 += 1
        acum2 += num

    # 3. Determinar el menor entre todos los números generados que sean impares
    if num % 2 != 0:
        if men is None:
            men = num
        elif num < men:
            men = num
    # 4. Determinar el porcentaje entero que representa la cantidad de números pares generados sobre la cantidad
    # total de números procesados. Aclaración: NO se pide el porcentaje redondeado, sino truncado, sin
    # decimales. Observación: en el cálculo de este porcentaje, haga primero la multiplicación que corresponda, y
    # luego la división.

    if num % 2 == 0:
        cont4 += 1

if cont3 > 0:
    promedio = acum2 // cont3
if cont4 > 0:
    porcentaje = (cont4 * 100) // n

print("La cantindad de numeros mayores o iguales a 1000 pero menores a 15000 es: ", cont1)
print("La suma de numeros mayores o iguales a 15000 pero menores a 30000 es: ", acum1)
print("La cantindad de numeros mayores o iguales a 30000 es: ", cont2)
print("El promedio de lo numeros divisibles por 7 pero no por 3: ", promedio)
print("El menor de todos los impares es: ", men)
print("El procentaje total es: ", porcentaje, "\b%")

