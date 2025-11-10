class Envio:
    def __init__(self, codigo_postal, direccion_fisica, tipo_envio, forma_pago):
        self.codigo_postal = codigo_postal
        self.direccion_fisica = direccion_fisica
        self.tipo_envio = tipo_envio
        self.forma_pago = forma_pago

    def __str__(self):
        cadena = "{:<35}".format("- El codigo postal: " + str(self.codigo_postal))
        cadena += "{:<45}".format("- Direccion fisica: " + str(self.direccion_fisica))
        cadena += "{:<25}".format("- Tipo de envio: " + str(self.tipo_envio))
        cadena += "{:<20}".format("- Forma pago: " + str(self.forma_pago))

        return cadena


