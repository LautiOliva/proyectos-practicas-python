# Leer dos números y calcular:
#
# La suma de sus cuadrados.
# El promedio de sus cubos.

num1 = float(input("Ingrese el primer numero: "))
num2 = float(input("Ingrese el segundo numero: "))

suma_cuadrados = (num1 ** 2) + (num2 ** 2)
promedio_cubos = ((num1 ** 3) + (num2 ** 3)) / 2

print("SUMA DE LOS CUADRAROS: ", suma_cuadrados)
print("PROMEDIO DE CUBOS: ", promedio_cubos)

