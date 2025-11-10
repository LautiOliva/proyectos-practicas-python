import random
random.seed(3374)
n = 19000
c1 = c2 = c3 = c4 = 0
acum1 = acum2 = 0
prom = porcen = 0
men = None
for i in range(n):
    num = random.randint(-1000, 15000)

    # 1. Determinar cuántos eran negativos. Además, determinar cuántos eran mayores o iguales a 0 y menores
    # que 12000 pero además eran divisibles por 5. Y finalmente determinar cuánto es la suma de los que eran
    # mayores o iguales a 12000 pero además eran divisibles por 3.

    if num < 0:
        c1 += 1
    elif 12000 > num >= 0 == num % 5:
        c2 += 1
    elif num > 12000 and num % 3 == 0:
        acum1 += num
    # 2. Determinar el promedio entero de todos los números generados que estén entre -200 y 3000 (incluídos
    # ambos). Aclaración: NO se pide el promedio redondeado, sino el promedio truncado, sin decimales.
    if -200 <= num <= 3000:
        c3 += 1
        acum2 += num

    # 3. Determinar el menor entre todos los números generados que no sean negativos y además sean divisibles
    # por 9.

    if num > 0 and num % 9 == 0:
        if men is None:
            men = num
        elif num < men:
            men = num
    # 4. Determinar el porcentaje entero que la cantidad de números generados pares negativos representa sobre
    # la cantidad total de números procesados. Aclaración: NO se pide el porcentaje redondeado, sino truncado,
    # sin decimales. Observación: en el cálculo de este porcentaje, haga primero la multiplicación que
    # corresponda, y luego la división.
    if num % 2 == 0 and num < 0:
        c4 += 1


if c3 > 0:
    prom = acum2 // c3
if c4 > 0:
    porcen= (c4 * 100) // n

print(c1)
print(c2)
print(acum1)
print(prom)
print(men)
print(porcen)