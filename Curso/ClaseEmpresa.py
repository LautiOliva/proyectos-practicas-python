from ClaseEmpleado import *


class Empresa:
    def __init__(self, nombre):
        self.nombre = nombre
        self.empleados = []

    def contratar_empleado(self, nombre, departamento):
        empleado = Empleado(nombre, departamento)
        self.empleados.append(empleado)

    def obtener_numero_empleodos_departamento(self, departamento):
        contador_empleado_departamento = 0
        for empleado in self.empleados:
            if empleado.departamento == departamento:
                contador_empleado_departamento += 1
        return contador_empleado_departamento


if __name__ == "__main__":
    pass
