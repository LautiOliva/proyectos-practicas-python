def esvocal(caracter):
    vocales = "aeiouáéíóú"
    if caracter in vocales:
        return True
    return False


def esdigito(caracter):
    digitos = "0123456789"
    if caracter in digitos:
        return True
    return False

def promedio(acum, cont_pal):
    prom = 0
    if cont_pal != 0:
        prom = acum // cont_pal
    return prom

def principal():
    t = open("entrada.txt", "rt", encoding="utf-8")
    txt = t.read()
    #txt = "El fino aspecto de ese joven Faustino y el fieltro que usa lo llevan a la fisura."
    texto = txt.lower()
    cl = cp = cv = cd = r1 = cr = ce = cler = r3 = cfi = cn = ct = r4 = 0
    acum = 0
    anterior = mi_letra = ""
    for caracter in texto:
        if caracter == " " or caracter == ".":
            cp += 1
            if cl == 6 and 1 <= cv <= 2 and cd >= 1:
                r1 += 1
            if cr == 1 and ce >= 2:
                acum += cl
                cler += 1
            if esvocal(mi_letra) and esvocal(anterior):
                if mi_letra != anterior:
                    r3 += 1
            if cfi >= 1 and (cn == 1 or ct == 1):
                r4 += 1
            cl = cv = cd = cr = ce = cfi = cn = ct = 0
            mi_letra = ""
        else:
            cl += 1
            if esvocal(caracter):
                cv += 1
            if esdigito(caracter):
                cd += 1
            if caracter == "r":
                cr += 1
            if caracter in "eé":
                ce += 1
            if cl == 1:
                mi_letra = caracter
            if caracter == "i" and anterior == "f":
                cfi += 1
            if caracter == 'n':
                cn += 1
            if caracter == "t":
                ct += 1

        anterior = caracter





    t.close()
    r2 = promedio(acum, cler)
    print("Primer resultado:", r1)
    print("Segundo resultado:", r2)
    print("Tercer resultado:", r3)
    print("Cuarto resultado:", r4)


if __name__ == "__main__":
    principal()