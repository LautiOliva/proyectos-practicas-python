import random


class Venta:
    def __init__(self, numero_factura, importe, tipo_factura, apellido, tipo_perfume):
        self.numero_factura = numero_factura
        self.importe = importe
        self.tipo_factura = tipo_factura
        self.apellido = apellido
        self.tipo_perfume = tipo_perfume

    def __str__(self):
        cadena = "- Numero de factura: " + str(self.numero_factura)
        cadena += " - Importe: " + str(self.importe)
        cadena += " - Tipo de factura: " + str(self.tipo_factura)
        cadena += " - Apellido del comprador: " + str(self.apellido)
        cadena += " - Tipo de perfume: " + str(self.tipo_perfume)

        return cadena


def ventas():
    apellidos = "Oliva", "Ayala", "Torres", "Libedinsky", "Romero", "Camargo"
    letras = "A", "B", "C", "E"
    factura = random.randint(1, 199999)
    importe = round(random.uniform(1, 200000), 2)
    tipo_factura = random.choice(letras)
    apellido = random.choice(apellidos)
    tipo_perfume = random.randint(1, 17)

    return Venta(factura, importe, tipo_factura, apellido, tipo_perfume)
