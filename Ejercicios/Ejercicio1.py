# Plantear un script (directamente en el shell de Python) que permita informar, para dos valores a y b el resultado
# de la división a/b y el resto de esa divisón.

a = int(input("Ingrese el primer numero: "))
b = int(input("Ingrese segundo numero: "))

divion = a // b
resto = a % b

print("El resultado de la divion es: ", divion)
print("El resultado de la resto: ", resto)


