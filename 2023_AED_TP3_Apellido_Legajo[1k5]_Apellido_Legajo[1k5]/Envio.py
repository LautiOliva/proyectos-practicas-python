class Envio:
    def __init__(self, codigo_postal, direccion_fisica, tipo_envio, forma_pago):
        self.codigo_postal = codigo_postal
        self.direccion_fisica = direccion_fisica
        self.tipo_envio = tipo_envio
        self.forma_pago = forma_pago

    def __str__(self):
        cadena = "- El codigo postal: " + str(self.codigo_postal)
        cadena += "\t- Direccion fisica: " + str(self.direccion_fisica)
        cadena += "\t- Tipo de envio: " + str(self.tipo_envio)
        cadena += "\t-Forma pago: " + str(self.forma_pago)

        return cadena


def cargar_datos(vec):
    control = "Soft control"
    t = open("envios-tp3.txt", "rt", encoding="UTF-8")
    linea = t.readline()
    if "HC" in linea:
        control = "Hard control"
    while True:
        linea = t.readline()
        if linea == '':
            break

        if linea[-1] == "\n":
            linea = linea[0:-1]
        cp = cp_sin_espacios(linea[0:9])
        direccion = dire_sin_espacios(linea[9:29])
        tipo = int(linea[29])
        pago = int(linea[30])
        datos = Envio(cp, direccion, tipo, pago)
        vec.append(datos)
    t.close()

    return control


def cp_sin_espacios(cp):
    nuevo_cp = ""
    for i in cp:
        if i != " ":
            nuevo_cp += str(i)

    return nuevo_cp


def dire_sin_espacios(direccion):
    nueva_dire = ''
    for i in direccion:
        nueva_dire += str(i)
        if i == ".":
            return nueva_dire



