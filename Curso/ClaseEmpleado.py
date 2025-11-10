class Empleado:
    contador_empleados = 0

    def __init__(self, nombre, departamento):
        Empleado.contador_empleados += 1
        self.nombre = nombre
        self.departamento = departamento

    @classmethod
    def obtener_total_empleado(cls):
        return cls.contador_empleados
