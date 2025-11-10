import random


class Limpieza:
    def __init__(self, identificacion, servicio, tipo, importe, personal):
        self.identificacion = identificacion
        self.servicio = servicio
        self.tipo = tipo
        self.importe = importe
        self.personal = personal

    def __str__(self):
        cadena = "- Numero de identificacion del trabajo: " + str(self.identificacion)
        cadena += " - Nombre del trabajo: " + str(self.servicio)
        cadena += " - Tipo de trabajo: " + str(self.tipo)
        cadena += " - Importe: " + str(self.importe)
        cadena += " - Cantidad de personal: " + str(self.personal)

        return cadena


def servicio_limpieza():
    identificacion = random.randint(10000, 99999)
    nombre_trabajo = random.randint(1, 100)
    tipo = random.randint(0, 3)
    importe = round(random.uniform(10000, 100000), 2)
    personal = random.randint(1, 100)

    return Limpieza(identificacion, nombre_trabajo, tipo, importe, personal)
