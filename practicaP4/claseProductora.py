import random


class Pelicula:
    def __init__(self, numero_identificacion, titulo, inversion, tipo, numero_pais):
        self.numero_identificacion = numero_identificacion
        self.titulo = titulo
        self.inversion = inversion
        self.tipo = tipo
        self.numero_pais = numero_pais

    def __str__(self):
        cadena = "- Numero de identificion: " + str(self.numero_identificacion)
        cadena += " - Titulo de la pelicula: " + self.titulo
        cadena += " -Importe de la inversion: " + str(self.inversion)
        cadena += " - Tipo de pelicula: " + str(self.tipo)
        cadena += " - Numero del pais: " + str(self.numero_pais)

        return cadena


def peliculas():
    titulos = ("Spiderman", "Los hombre de negro", "Transformers", "Batman", "Hercules", "Rapidos y furiosos",
               "Busqueda implacable", "Anabelle", "El conjuro", "La monja", "Actividad para normal", "Que paso ayer",
               "Proyecto X")
    nro_identificacion = random.randint(1, 10000)
    titulo = random.choice(titulos)
    importe = round(random.uniform(100000, 3000000), 2)
    tipo = random.randint(0, 9)
    pais = random.randint(0, 19)

    return Pelicula(nro_identificacion, titulo, importe, tipo, pais)
