def esdigitopar(car):
    digitos = "2468"

    if car in digitos:
        return True
    return False


def esdigito(car):
    digitos = "0123456789"
    if car in digitos:
        return True
    return False


def esletra(car):
    nuevo_car = car.lower()

    if "a" <= nuevo_car <= "z" or nuevo_car == "ñ":
        return True
    return False


def esvocal(car):
    vocales = "aeiouáéíóúAEIOUÁÉÍÓU"
    if car in vocales:
        return True
    return False


def porcentaje(con_pal_cv, cont_pal):
    porcen = 0
    if cont_pal != 0:
        porcen = (con_pal_cv * 100) // cont_pal
        return porcen
    return porcen


def principal():
    t = open("entrada.txt", "rt", encoding="utf-8")
    txt = t.read()
    # texto = "Los tucumanos tumbaron al ritmo de 2tu y quedaron en el atium."
    cl = r1 = r2 = r4 = cd = cll = cp = cv = cc = cpv = cdd = 0
    hay_b = hay_tu = False
    anterior = " "
    for i in txt:
        if i in " .":
            cp += 1
            if cl > 2 and cll == 2 and cd == cl - 2:
                r1 += 1
            if cl > 3:
                if r2 == 0:
                    r2 = cl
                else:
                    if cl < r2:
                        r2 = cl
            if cv > cc:
                cpv += 1

            if hay_tu and hay_b is False and cdd == 0:
                r4 += 1

            hay_tu = hay_b = False
            cl = cd = cll = cv = cc = cdd = 0
        else:
            cl += 1

            if 1 <= cl <= 2:
                if esletra(i):
                    cll += 1
            elif esdigitopar(i):
                cd += 1

            if esvocal(i):
                cv += 1
            else:
                cc += 1

            if i in "uU" and anterior in 'tT':
                hay_tu = True
            if i in "bB":
                hay_b = True
            if esdigito(i):
                cdd += 1

        anterior = i

    t.close()
    r3 = porcentaje(cpv, cp)
    print("Primer resultado:", r1)
    print("Segundo resultado:", r2)
    print("Tercer resultado:", r3)
    print("Cuarto resultado:", r4)


if __name__ == "__main__":
    principal()
