def esdigito(carac):
    digitos = "0123456789"

    if carac in digitos:
        return True
    return False


def esconsonante(car):
    # car  = B
    nuevo_car = car.lower()  # b
    if "b" <= nuevo_car <= "z" and car not in "eiou":
        return True
    return False


def principal():
    t = open('entrada.txt', 'rt', encoding='utf-8')
    txt = t.read()
    cl = cp = r1 = r3 = r4 = cd = cm = ca = cn = 0
    anterior = " "
    hay_se = False
    r2 = 0
    for caracter in txt:
        if caracter in " .":
            cp += 1
            if cd == 1 and cm == cl - 1:
                r1 += 1
            if cd >= 1:
                if r2 == 0:
                    r2 = cl
                else:
                    if cl < r2:
                        r2 = cl
            if cn == 2 and ca >= 1:
                r3 += 1
            if hay_se and esconsonante(anterior):
                r4 += 1

            hay_se = False
            cl = cd = cm = ca = cn = 0
        else:
            cl += 1
            if esdigito(caracter):
                cd += 1
            if 'a' <= caracter <= 'z' or caracter == "ñ":
                cm += 1
            if 1 <= cl <= 4 and caracter in "aA":
                ca += 1
            if caracter in "nN":
                cn += 1
            if 1 <= cl <= 2:
                if anterior in "sS" and caracter in "eE":
                    hay_se = True

        anterior = caracter

    t.close()

    print("Primer resultado:", r1)
    print("Segundo resultado:", r2)
    print("Tercer resultado:", r3)
    print("Cuarto resultado:", r4)


if __name__ == "__main__":
    principal()
