def potencias_recursiva(numero, potencia):
    if potencia == 0:
        numero = 1
        return numero
    else:
        total = numero * potencias_recursiva(numero, potencia - 1)
        return total

res = potencias_recursiva(4,5)
print(res)
