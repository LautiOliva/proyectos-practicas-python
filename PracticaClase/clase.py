class Socio:
    def __init__(self, ide, nombre, arancel, codigo_deporte):
        self.ide = ide
        self.nombre = nombre
        self.arancel = arancel
        self.codigo_deporte = codigo_deporte


    def __str__(self):
        cadena = "- ID: " + str(self.ide)
        cadena += " -Nombre: " + str(self.nombre)
        cadena += " -Arancel: " + str(self.arancel)
        cadena += " -Codigo de deporte: " + str(self.codigo_deporte)
        cadena += " - " + descripcion_deporte(self.codigo_deporte)

        return cadena


def descripcion_deporte(codigo):
    if 0 <= codigo <= 9:
        deportes = ("Futbol", "Basquet", "Danza", "Rugby", "Voley", "Natacion", "Hockey", "Baseball", "Tenis", "Hamball")
        return deportes[codigo]
    else:
        return "Codigo no valido"
