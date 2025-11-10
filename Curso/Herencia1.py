class Animal:
    def comer(self):
        print("Como muchas veces al dia")

    def dormir(self):
        print("Duermo muchas horas")


class Perro(Animal):
    def hacer_ruido(self):
        print("Puedo ladrar")

    # Sobreescritura del metodo dormir de la clase padre
    def dormir(self):
        print("Duermo 15 horas al dia")


# Programa principal

print("Clase padre")
animarl1 = Animal()
animarl1.comer()
animarl1.dormir()

print("\nClase hija")
perro1 = Perro()
perro1.comer()
perro1.dormir()
perro1.hacer_ruido()
