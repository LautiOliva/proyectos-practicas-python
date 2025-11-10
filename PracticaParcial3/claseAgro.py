import random


class Empresa:
    def __init__(self, identificacion, descripcion, tipo, importe, personal):
        self.identificacion = identificacion
        self.descripcion = descripcion
        self.tipo = tipo
        self.importe = importe
        self.personal = personal

    def __str__(self):
        cadena = "-Identificacion del trabajo: " + str(self.identificacion)
        cadena += " -Descripcion del trabajo: " + str(self.descripcion)
        cadena += " -Tipo: " + str(self.tipo)
        cadena += " -Importe por el trabajo: " + str(self.importe)
        cadena += " -Cantidad de personal: " + str(self.personal)

        return cadena


def servicio():
    identificacion = random.randint(1, 1000)
    descripcion = random.randint(1, 10)
    tipo = random.randint(0, 19)
    importe = round(random.uniform(10000, 100000), 2)
    personal = random.randint(1, 100)

    return Empresa(identificacion, descripcion, tipo, importe, personal)
