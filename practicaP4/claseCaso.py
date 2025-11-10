class Caso:
    def __init__(self, numero_identificacion, descripcion, monto, tipo_asunto, tribunal):
        self.numero_identificacion = numero_identificacion
        self.descripcion = descripcion
        self.monto = monto
        self.tipo_asunto = tipo_asunto
        self.tribunal = tribunal

    def __str__(self):
        return (f"Numero de identificacion: {str(self.numero_identificacion)} - Descripcion: {self.descripcion} - "
                f"Monto del caso: {str(self.monto)} - Tipo asunto: {str(self.tipo_asunto)} "
                f"- Tribunal: {str(self.tribunal)}")
