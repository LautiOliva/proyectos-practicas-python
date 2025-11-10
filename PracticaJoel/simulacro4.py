def esdifito(joel):
    digitos = "0123456789"
    if joel in digitos:
        return True
    return False


def esvocal(car):
    vocales = "aeiouáéíóúAEIOUÁÉÍÓÚ"
    if car in vocales:
        return True
    return False


def principal():
    t = open("entrada.txt", "rt", encoding="utf-8")
    txt = t.read()
    t.close()
    texto = "Usted imagina doscientos videos sobre dioses que aplican sadismo por lo que en un didimio los humanos lo dimos y lo perdimos todo."
    cl = r1 = r2 = r3 = r4 = cd = cm = cv = cdi = 0
    ct = hay_di = False
    hay_d = False
    anterior = " "
    for car in texto:
        if car in " .":
            if cd == 2 and cm == cl - 2:
                r1 += 1
            if ct:
                if r2 == 0:
                    r2 = cl
                else:
                    if cl < r2:
                        r2 = cl
            if cv == cl:
                r3 += 1
            if hay_di is False and cdi == 1:
                r4 += 1

            cl = cd = cm = cv = cdi = 0
            ct = False
            hay_di = False
        else:
            cl += 1
            if cl == 2 or cl == 4:
                if esdifito(car):
                    cd += 1
            elif "A" <= car <= "Z" or car == "Ñ":
                cm += 1

            if car in "tT" and cl == 1:
                ct = True
            if esvocal(car) and car not in "uUúÚ":
                cv += 1

            if cl == 1 and car in "dD":
                hay_d = True
            elif cl == 2 and hay_d and car in "iIíÍ":
                hay_di = True
                hay_d = False
            else:
                if anterior in "dD" and car in "iIíÍ":
                    cdi += 1

        anterior = car

    print("Primer resultado:", r1)
    print("Segundo resultado:", r2)
    print("Tercer resultado:", r3)
    print("Cuarto resultado:", r4)


if __name__ == '__main__':
    principal()
