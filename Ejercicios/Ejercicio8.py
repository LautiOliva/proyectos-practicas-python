# Calcular el descuento y el monto a pagar por un medicamento cualquiera en una farmacia
# (cargar por teclado el precio de ese medicamento)
# sabiendo que todos los medicamentos tienen un descuento del 35%. Mostrar el precio actual
# , el monto del descuento y el monto final a pagar.

precio_medicamento = float(input("Ingrese el precio medicamento: "))

descuento_con_division = (precio_medicamento * 35) / 100
descuento_con_multi = precio_medicamento * 0.35
total = precio_medicamento - descuento_con_multi

print("Precio medicamento: ", precio_medicamento)
print("Descuento: ", descuento_con_division)
print("Descuento dos:", descuento_con_multi)
print("Total: ", total)


