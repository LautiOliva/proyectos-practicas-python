class Aritmetica:
    def __init__(self, num1, num2):
        self._num1 = num1
        self._num2 = num2

    def suma(self):
        resultado = self._num1 + self._num2
        print(f"La suma es: {resultado}")

    def resta(self):
        resultado = self._num1 - self._num2
        print(f"La resta es: {resultado}")

    def multiplicar(self):
        res = self._num1 * self._num2
        print(f"La multiplicacion es {res}")

    def division(self):
        if self._num2 == 0:
            res = 0
            print(f"La division es: {res}")
        res = self._num1 / self._num2
        print(f"La division es: {res}")

    @property
    def operando1(self):
        return self.operando1

    @operando1.setter
    def operando1(self, operando1):
        self.operando1 = operando1

    @property
    def operando2(self):
        return self.operando2

    @operando2.setter
    def operando2(self, operando2):
        self.operando2 = operando2


if __name__ == "__main__":
    objeto1 = Aritmetica(2, 2)
    objeto1.suma()
    objeto1.resta()
    objeto1.multiplicar()
    objeto1.division()
