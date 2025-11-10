import random


class Profesional:
    def __init__(self, dni, nombre, importe, afiliacion, tipo_trabajo):
        self.dni = dni
        self.nombre = nombre
        self.importe = importe
        self.afiliacion = afiliacion
        self.tipo_trabajo = tipo_trabajo

    def __str__(self):
        cadena = "- DNI: " + str(self.dni)
        cadena += " - Nombre: " + self.nombre
        cadena += " -Importe que abona: " + str(self.importe)
        cadena += " - Tipo de afiliacon: " + str(self.afiliacion)
        cadena += " - Tipo de trabajo: " + str(self.tipo_trabajo)
        return cadena


def profecionales():
    nombres = "mica", "lauti", "igna", "jose", "ro"
    dni = random.randint(25000000, 50000000)
    nombre = random.choice(nombres)
    impote = round(random.uniform(10000, 30000), 2)
    afiliacion = random.randint(0, 4)
    trabajo = random.randint(0, 14)

    return Profesional(dni, nombre, impote, afiliacion, trabajo)
