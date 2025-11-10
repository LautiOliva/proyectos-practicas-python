import random
class Tubo:
    def __init__(self, codigo, diametro, tipo_aplicacion, cant_gramos, ignifugo):
        self.codigo = codigo
        self.diametro = diametro
        self.tipo_aplicacion = tipo_aplicacion
        self.cant_gramos = cant_gramos
        self.ignifugo = ignifugo

    def __str__(self):
        cadena = "-El codigo del producto: " + str(self.codigo)
        cadena += " -Diametro: " + str(self.diametro)
        cadena += " -El tipo de aplicacion: " + str(self.tipo_aplicacion)
        cadena += " -Cantidad en gramos de PVC: " + str(self.cant_gramos)
        cadena += " -Es ignifugo: " + str(self.ignifugo)

        return cadena


def producto():
    codigo = random.randint(1, 10000)
    diametro = round(random.uniform(1, 100), 2)
    tipo_aplicacion = random.randint(1, 20)
    cant_gramos = round(random.uniform(1, 1000))
    ignifugo = random.randint(1, 2)

    return Tubo(codigo, diametro, tipo_aplicacion, cant_gramos, ignifugo)
