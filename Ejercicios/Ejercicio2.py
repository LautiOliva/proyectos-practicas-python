# Un binomio al cuadrado(suma) es igual al cuadrado del primer término
# , más el doble producto del primero por el segundo más el cuadrado del segundo.

num1 = int(input("Ingrese el primer numero: "))
num2 = int(input("Ingrese el segundo numero: "))

cuadrado_de_binomio = (num1 ** 2) + (2 * num1 * num2) + (num2 ** 2)

print(cuadrado_de_binomio)