class NotificacionInterface:
    def __init__(self):
        self.db = []
    
    def registrar_notificacion(self, notificacion):
        self.db.append(notificacion)