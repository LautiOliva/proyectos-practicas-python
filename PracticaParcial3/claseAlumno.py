import random


class Alumno:
    def __init__(self, dni_alum, nombre, apellido, dni_tutor, importe, nivel):
        self.dni_alum = dni_alum
        self.nombre = nombre
        self.apellido = apellido
        self.dni_tutor = dni_tutor
        self.importe = importe
        self.nivel = nivel

    def __str__(self):
        cadena = "- DNI alumno: " + str(self.dni_alum)
        cadena += " - Nombre: " + str(self.nombre)
        cadena += ' - Apellido: ' + str(self.apellido)
        cadena += " - DNI tutor: " + str(self.dni_tutor)
        cadena += " - Importe: " + str(self.importe)
        cadena += " - Nivel: " + str(self.nivel)

        return cadena


def datos_alumno():
    nombres = "juan", 'pedro', 'lautaro', 'jose', 'matias', 'rocio', 'sofia', 'antonella'
    apeliidos = 'torres', 'oliva', 'perez', 'ayala', 'verdun', 'celayes', 'tito'
    dni_alum = random.randint(2500000, 5000000)
    nombre = random.choice(nombres)
    apellido = random.choice(apeliidos)
    dni_tutor = random.randint(1000000, 3000000)
    importe = round(random.uniform(10000, 100000), 2)
    nivel = random.randint(0, 12)

    return Alumno(dni_alum, nombre, apellido, dni_tutor, importe, nivel)
