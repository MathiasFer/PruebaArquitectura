class Usuario:
    def __init__(self, id, nombre, rol, cedula, carrera):
        self.id = id
        self.nombre = nombre
        self.rol = rol
        self.cedula = cedula
        self.carrera = carrera
    
    def es_estudiante(self):
        return self.rol == "estudiante"
    
    def es_admin(self):
        return self.rol == "admin"