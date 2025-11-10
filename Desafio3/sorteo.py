import random

nombres = 'mica', 'lean', 'agus', 'joel', 'igna', 'lauti'
grupo = []


sin_carga = True
for i in range(len(nombres)):
    nombre = random.choice(nombres)
    if sin_carga:
        grupo.append(nombre)
        sin_carga = False
    else:
        if nombre in grupo:
            pass
        else:
            if len(grupo) != 3:
                grupo.append(nombre)
            else:
                break

print(grupo)
