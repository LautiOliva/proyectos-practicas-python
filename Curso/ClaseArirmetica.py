class Aritmetica:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def suma(self):
        resultado = self.num1 + self.num2
        print(f"La suma es: {resultado}")

    def resta(self):
        resultado = self.num1 - self.num2
        print(f"La resta es: {resultado}")

    def multiplicar(self):
        res = self.num1 * self.num2
        print(f"La multiplicacion es {res}")
    def division(self):
        if self.num2 == 0:
            res = 0
            print(f"La division es: {res}")
        res = self.num1 / self.num2
        print(f"La division es: {res}")



if __name__ == "__main__":
    objeto1 = Aritmetica(2, 2)
    objeto1.suma()
    objeto1.resta()
    objeto1.multiplicar()
    objeto1.division()
