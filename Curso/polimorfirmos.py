class Animal():
    def hacer_ruido(self):
        print("Puedo hacer un sonido")


class Perro(Animal):
    def hacer_ruido(self):
        print("Puedo ladrar")


class Gato(Animal):
    def hacer_ruido(self):
        print("Puedo maullar")


def hacer_sonido_animal(animal):  # Funcion polimorfica duck typing
    animal.hacer_sonido()


print("POLIMORFISMO")
print("Clase animal: ")
animal1 = Animal()
animal1.hacer_ruido()

print("\nClase hija perro: ")
perro1 = Perro()
perro1.hacer_ruido()

print("\nClase hija gato: ")
gato1 = Gato()
gato1.hacer_ruido()
