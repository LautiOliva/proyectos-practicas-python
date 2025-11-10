def factorial(numero):
    if numero == 0 or numero == 1:
        return 1
    else:
        total = numero * factorial(numero - 1)
        return total


resultado = factorial(3)

print(resultado)
