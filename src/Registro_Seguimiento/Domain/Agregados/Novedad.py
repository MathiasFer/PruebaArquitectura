class Novedad:
    def __init__(self, id, ticket, usuario, lab, maquina, tipo, descripcion, estado, prioridad, admin, admin_nombre, fecha):
        self.id = id
        self.ticket = ticket
        self.usuario = usuario
        self.lab = lab
        self.maquina = maquina
        self.tipo = tipo
        self.descripcion = descripcion
        self.estado = estado
        self.prioridad = prioridad
        self.admin = admin
        self.admin_nombre = admin_nombre
        self.fecha = fecha
    
    def es_abierto(self):
        return self.estado == "ABIERTA"
    
    def es_cerrado(self):
        return self.estado == "CERRADA"
    
