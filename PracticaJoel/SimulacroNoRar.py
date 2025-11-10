def digit_impar(caracter):
    impares = "13579"

    if caracter in impares:
        return True
    return False


def esvocal(caracter):
    vocales = "aeiouáéíóúAEIOUÁÉÍÓÚ"

    if caracter in vocales:
        return True
    return False


def promedio(acumulador_let, cont_pal):
    prom = 0
    if cont_pal != 0:
        prom = acumulador_let // cont_pal
        return prom
    return prom


def principal():
    t = open("entradasimu.txt", "rt", encoding="utf-8")
    txt = t.read()
    cl = cp = r1 = r4 = cb = cc = cv = cpcv = ca = cm = dvocal = 0
    acum = 0
    primer_caracter = anterior = ""
    r2 = 0
    minus = False
    for carac in txt:
        if carac == " " or carac == ".":
            cp += 1
            if digit_impar(primer_caracter) and minus:
                r1 += 1
            if esvocal(primer_caracter) and cb >= 1:
                if r2 == 0:
                    r2 = cl
                else:
                    if cl > r2:
                        r2 = cl
            if cc > cv and ca == 0 and cm == 0:
                acum += cl
                cpcv += 1
            if dvocal >= 2 and esvocal(anterior):
                r4 += 1

            minus = False
            cl = cb = cc = cv = ca = cm = dvocal = 0
        else:
            cl += 1

            if cl == 1:
                primer_caracter = carac
            if 'a' <= carac <= 'z':
                minus = True
            else:
                minus = False

            if carac in "bB":
                cb += 1

            if not esvocal(carac):
                cc += 1
                if carac == "m" or carac == "M":
                    cm += 1
            else:
                if esvocal(carac):
                    cv += 1
                    if carac in "aAáÁ":
                        ca += 1

            if anterior in "dD" and esvocal(carac):
                dvocal += 1

            anterior = carac

    t.close()
    r3 = promedio(acum, cpcv)
    print("Primer resultado:", r1)
    print("Segundo resultado:", r2)
    print("Tercer resultado:", r3)
    print("Cuarto resultado:", r4)


if __name__ == "__main__":
    principal()
