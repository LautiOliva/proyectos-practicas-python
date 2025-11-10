def esdigito(carac):
    digitos = "0123456789"
    if carac in digitos:
        return True
    return False


def esvocal(carac):
    vocales = "aeiouAEIOUáéíóúÁÉÍÓÚ"
    if carac in vocales:
        return True
    return False


def porcentaje(cont_pal_vocal, cont_pal):
    porcen = 0

    if cont_pal != 0:
        porcen = (cont_pal_vocal * 100) // cont_pal
        return porcen
    return porcen


def principal():
    t = open("entrada.txt", "rt", encoding="utf-8")
    txt = t.read()
    texto = ("Desde el delantal y las ataderas adiestradas se ve el adelanto de las dietas saludables por lo que "
             "atenderte con el especialista de apellido Deutedet es lo mejor.")
    cp = cl = cc = r1 = cpdvd = cv = r3 = r4 = 0
    es_digito = es_vocal = hay_t = hay_de = False
    anterior = ""

    for caracter in texto:
        if caracter in " .":
            cp += 1
            if es_digito and cc >= 2:
                r1 += 1
            if esdigito(anterior) and es_vocal:
                cpdvd += 1
            if cl >= 4 and cv == 3:
                r3 += 1
            if hay_de and hay_t:
                r4 += 1
            es_digito = es_vocal = hay_de = hay_t = False
            cl = cc = cv = 0
        else:
            cl += 1
            if cl == 2 or cl == 3:
                if esdigito(caracter):
                    es_digito = True
            if cl >= 4:
                if not esvocal(caracter):
                    cc += 1
            if esvocal(caracter):
                es_vocal = True
            if cl == 1 or cl == 2 or cl == 3:
                if esvocal(caracter):
                    cv += 1
            if anterior in "dD" and caracter in "eE":
                hay_de = True
            if hay_de and caracter in "tT":
                hay_t = True
        anterior = caracter

    r2 = porcentaje(cpdvd, cp)
    t.close()
    print("Primer resultado:", r1)
    print("Segundo resultado:", r2)
    print("Tercer resultado:", r3)
    print("Cuarto resultado:", r4)


if __name__ == "__main__":
    principal()
