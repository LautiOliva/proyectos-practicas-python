def validar_timestamp(linea):
    # linea = linea.lower()
    control = None
    es_h = es_hc = es_s = es_sc = False
    for letra in linea:
        if letra == " " or letra == ".":
            if es_hc and control is None:
                control = "Hard Control"
            else:
                if es_sc and control is None:
                    control = "Soft Control"

            es_hc = False
            es_sc = False
        else:
            if es_h and (letra == "c" or letra == "C"):
                es_hc = True
            else:
                if letra == "h" or letra == "H":
                    es_h = True
                else:
                    es_h = False
            if es_s and (letra == "c" or letra == "C"):
                es_sc = True
            else:
                if letra == "s" or letra == "S":
                    es_s = True
                else:
                    es_s = False

    return control


def principal():
    texto = open("envios25.txt", "rt", encoding="'utf-8'")
    lineas = texto.readlines()
    control = ""

    for linea in lineas:
        control = validar_timestamp(linea)
        print(linea)

    texto.close()
    print(' (r1) - Tipo de control de direcciones:', control)
    # print(' (r2) - Cantidad de envios con direccion valida:', cedvalid)
    # print(' (r3) - Cantidad de envios con direccion no valida:', cedinvalid)
    # print(' (r4) - Total acumulado de importes finales:', imp_acu_total)
    # print(' (r5) - Cantidad de cartas simples:', ccs)
    # print(' (r6) - Cantidad de cartas certificadas:', ccc)
    # print(' (r7) - Cantidad de cartas expresas:', cce)
    # print(' (r8) - Tipo de carta con mayor cantidad de envios:', tipo_mayor)
    # print(' (r9) - Codigo postal del primer envio del archivo:', primer_cp)
    # print('(r10) - Cantidad de veces que entro ese primero:', cant_primer_cp)
    # print('(r11) - Importe menor pagado por envios a Brasil:', menimp)
    # print('(r12) - Codigo postal del envio a Brasil con importe menor:', mencp)
    # print('(r13) - Porcentaje de envios al exterior sobre el total:', porc)
    # print('(r14) - Importe final promedio de los envios Buenos Aires:', prom)


principal()
