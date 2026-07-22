
class EstadoTicket:
    def __init__(self, estado):
        self.estado = estado

    def es_abierto(self):
        return self.estado == "ABIERTA"

    def es_cerrado(self):
        return self.estado == "CERRADA"
