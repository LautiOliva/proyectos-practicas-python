import random
class Empleo:
    def __init__(self, numero_identificacion, descripcion, monto_pagar, ciudad, tipo):
        self.numero_identificacion = numero_identificacion
        self.descripcion = descripcion
        self.monto_pagar = monto_pagar
        self.cuidad = ciudad
        self.tipo = tipo

    def __str__(self):
        cadena = "- Numero de identificacion: " + str(self.numero_identificacion)
        cadena += " - Descripcion del empleo: " + self.descripcion
        cadena += " - Monto a pagar del empleo: " + str(self.monto_pagar)
        cadena += " - Ciudad en donde se ofrece el empleo: " + str(self.cuidad)
        cadena += " - Tipo de empleo: " + str(self.tipo)

        return cadena

