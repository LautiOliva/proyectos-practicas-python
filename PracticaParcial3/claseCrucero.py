import random


class Pasaje:
    def __init__(self, pasaporte, nombre, cod_destino, cod_clase, monto):
        self.pasaporte = pasaporte
        self.nombre = nombre
        self.cod_destino = cod_destino
        self.cod_clase = cod_clase
        self.monto = monto

    def __str__(self):
        cadena = "- El pasaporte es: " + self.pasaporte
        cadena += " - Nombre completo del pasajero: " + self.nombre
        cadena += " - Codigo de destino: " + str(self.cod_destino)
        cadena += " - Codigo de la clase: " + str(self.cod_clase)
        cadena += " - Monto del pasaje: " + str(self.monto)

        return cadena


def venta_pasaje():
    nombres = 'igna', 'mica', 'joel', 'rocio', 'lauti', 'pedro', 'juan', 'sofia', 'sol', 'qsy'
    apellidos = 'romero', 'libensky', 'oliva', 'torres', 'camargo', 'ayala'
    pasaportes = 'italiano', 'español', 'cordobe', 'chino', 'japones'

    pasaporte = random.choice(pasaportes)
    nombre = random.choice(nombres) + ' ' + random.choice(apellidos)
    codigo_destino = random.randint(100, 103)
    codigo_clase = random.randint(1, 10)
    monto = round(random.uniform(1000, 10000), 2)

    return Pasaje(pasaporte, nombre, codigo_destino, codigo_clase, monto)
