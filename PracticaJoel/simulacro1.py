def es_vocal(caracter):
    vocales = "aeiouAEIOUáéíóúÁÉÍÓÚ"
    if caracter in vocales:
        return True
    return False

def promedio(cont_pal_rye, cont_let):
    prom = 0
    if cont_let != 0:
        prom = cont_pal_rye // cont_let

    return prom


def primer_item(cont_let, cont_vocal):
    resultado = 0
    if cont_let == 6 and 1 <= cont_vocal <= 2:
        resultado += 1

    return resultado


def principal():
    t = open("entrada.txt", "rt", encoding="utf-8")
    txt = t.read()
    texto = txt.lower()
    #texto = "El fino aspecto de ese joven Faustino y el fieltro que usa lo llevan a la fisura."
    cl = cp = cv = r1 = cr = ce = crye = r3 = cfi = r4 = 0
    acum_let = 0
    primer_let = ""
    anterior = ""
    condicion = False
    for caracter in texto:
        if caracter == " " or caracter == ".":
            cp += 1
            r1 += primer_item(cl, cv)
            if ce >= 1 and cr == 1:
                acum_let += cl
                crye += 1
            if es_vocal(primer_let) and es_vocal(anterior):
                if primer_let != anterior:
                    r3 += 1
            if condicion:
                r4 += 1

            cl = cv = ce = cr = cfi = 0
            condicion = False
            primer_let = ""
        else:
            cl += 1
            if es_vocal(caracter):
                cv += 1
            if caracter == "e" or caracter == "é":
                ce += 1
            if caracter == "r":
                cr += 1
            if cl == 1:
                primer_let = caracter
            if caracter == "i" and anterior == "f":
                cfi += 1
            if cfi == 1 and (caracter == "n" or caracter == "t"):
                condicion = True

            anterior = caracter

    t.close()
    r2 = promedio(acum_let, crye)
    print("Primer resultado:", r1)
    print("Segundo resultado:", r2)
    print("Tercer resultado:", r3)
    print("Cuarto resultado:", r4)


if __name__ == "__main__":
    principal()