# Desarrolle un programa para convertir una medida dada en pies a sus equivalentes en:
# yardas
# pulgadas
# centímetros
# metros
# Sabiendo que: 1 pie = 12 pulgadas, 1 yarda = 3 pies,  1 pulgada = 2.54 centímetros, 1 metro = 100 centímetros.

pies = float(input("Medidas en pies: "))

pulgadas = pies * (12 / 1)
yardas = pies * (1/3)
centimetros = pies * (12 / 1) * (2.54 / 1)
metros = pies * (12 / 1) * (2.54 / 1) * (1 / 100)

print(pulgadas)
print(yardas)
print(centimetros)
print(metros)
