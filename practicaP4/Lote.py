class Lote:
    def __init__(self, nombre, apellido, numero_manzana, numero_lote, orientacion, superficie, monto):
        self.nombre = nombre
        self.apellido = apellido
        self.numero_manzana = numero_manzana
        self.numero_lote = numero_lote
        self.orientacion = orientacion
        self.superficie = superficie
        self.monto = monto

    def __str__(self):
        cadena = "{:<38}".format("- Nombre y apellido: " + self.nombre + " " + self.apellido)
        cadena += "{:<28}".format("- Numero de manzana: " + str(self.numero_manzana))
        cadena += "{:<35}".format("- Numero de manzana del lote: " + str(self.numero_lote))
        cadena += "{:<35}".format("- Orientacion del terreno: " + orientacion_lote(self.orientacion))
        cadena += "- Monto que se vendio el lote: " + str(self.monto)

        return cadena


def orientacion_lote(numero):
    orientaciones = "Norte", "Sur", "Este", "Oste"
    orientacion = orientaciones[numero - 1]
    return orientacion
