def convertir_segundos(segundos):
    horas = segundos // 3600
    minutos = (segundos % 3600) // 60
    segundos_restantes = segundos % 60
    return horas, minutos, segundos_restantes


def main():
    for i in range(1, 5):
        segundos = int(input(f"Cantidad {i} de segundos: "))

        horas, minutos, segundos_restantes = convertir_segundos(segundos)

        if horas <= 24:
            print(f"Tiempo transcurrido: {horas}:{minutos}:{segundos_restantes}")
        else:
            print("Excedido")


if __name__ == "__main__":
    main()

def convertir_a_segundos(horas, minutos, segundos):
    return horas * 3600 + minutos * 60 + segundos

def main():
    horas = int(input("Horas: "))
    minutos = int(input("Minutos: "))
    segundos = int(input("Segundos: "))

    total_segundos = convertir_a_segundos(horas, minutos, segundos)
    print(f"Total de segundos: {total_segundos}")

if __name__ == "__main__":
    main()