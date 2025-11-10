# Entrada
ingresar_cantidad_seg = int(input("Ingrese la cantidad de segundos a convertir: "))

# Proceso
# Calculos de conversiones
hora = ingresar_cantidad_seg // 3600
minutos = (ingresar_cantidad_seg // 60) % 60
segundos = ingresar_cantidad_seg % 60
if hora > 24:
    print("Excedido")
else:
    print(str(hora) + ":" + str(minutos) + ":" + str(segundos))
# Proceso inverso 
conversion_horas = int(input("Ingrese la cantidad de horas: "))
conversion_minutos = int(input("Ingrese la cantidad de minutos: "))
conversion_segundos = int(input("Ingrese la cantidad de segundos: "))

# Resultado
calculo_conversion = conversion_horas * 3600 + conversion_minutos * 60 + conversion_segundos
print(calculo_conversion)
